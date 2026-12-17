"""Counterexample-guided inference loop (CEGIS).

    proposal (LLM) -> subset validation -> translatability to PL/pgSQL
      -> replay against ALL observations -> counterexamples -> ...

When a candidate explains everything, it is asked to simplify it and the
shortest program that still explains everything is kept (minimum description length).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Protocol

from ..generate.plpgsql import TranspileError, transpile
from ..ir import DSLError, Handler, parse
from ..model import Observation, ProcInfo
from . import dossier
from .verifier import verify


class Proposer(Protocol):
    def propose(self, messages: list[dict]) -> str: ...


class AnthropicProposer:
    """LLM proposer via the Anthropic API (requires ANTHROPIC_API_KEY)."""

    def __init__(self, model: str, max_tokens: int = 16000):
        import anthropic
        self.client = anthropic.Anthropic()
        self.model = model
        self.max_tokens = max_tokens

    def propose(self, messages: list[dict]) -> str:
        r = self.client.messages.create(model=self.model, max_tokens=self.max_tokens,
                                        system=SYSTEM, messages=messages)
        return "".join(b.text for b in r.content if getattr(b, "type", "") == "text")


class ScriptedProposer:
    """Returns predefined responses (tests and demos without an API)."""

    def __init__(self, responses: list[str]):
        self.responses = list(responses)
        self.seen: list[list[dict]] = []

    def propose(self, messages: list[dict]) -> str:
        self.seen.append(list(messages))
        if not self.responses:
            raise RuntimeError("ScriptedProposer has no responses left")
        return self.responses.pop(0)


SYSTEM = (
    "You are a behavior inference engine. You reconstruct the logic of an obfuscated PL/SQL "
    "procedure from observations of its execution (traced SQL, before/after state, "
    "outputs). Always reply with a single ```python block containing the complete handler "
    "function. Prefer the simplest program that explains ALL observations; business "
    "constants must come from the observations, and logic that reads parameter tables "
    "must read them, not hardcode their values."
)

CODE_RE = re.compile(r"```(?:python)?\n(.*?)```", re.S)


def extract_code(text: str) -> str | None:
    blocks = CODE_RE.findall(text)
    return blocks[-1].strip() if blocks else None


@dataclass
class Attempt:
    iteration: int
    source: str | None
    passed: int
    total: int
    size: int | None
    feedback: str


@dataclass
class Result:
    best: Handler | None
    attempts: list[Attempt] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.best is not None


def feedback_for(h_src: str, proc: ProcInfo, obs: list[Observation], max_cex: int = 4):
    """Validates a candidate. Returns (handler|None, passed, feedback text)."""
    try:
        h = parse(h_src)
    except DSLError as e:
        return None, 0, f"The handler is not valid:\n{e}"
    try:
        transpile(h, proc)
    except TranspileError as e:
        return None, 0, f"The handler cannot be translated to PL/pgSQL: {e}"
    rep = verify(h, proc, obs)
    if rep.ok:
        return h, rep.passed, f"Explains all {rep.total} observations."
    lines = [f"Explains {rep.passed} of {rep.total} observations. Counterexamples:"]
    for m in rep.mismatches[:max_cex]:
        lines.append("")
        lines.append(dossier.render_observation(m.obs, proc))
        lines.append("  DIFFERENCE: " + "\n  ".join(m.reasons))
    if len(rep.mismatches) > max_cex:
        lines.append(f"\n(... {len(rep.mismatches) - max_cex} more counterexamples)")
    return h, rep.passed, "\n".join(lines)


def infer(proc: ProcInfo, obs: list[Observation], proposer: Proposer, max_iters: int = 8,
          simplify_rounds: int = 2, log=print) -> Result:
    messages = [{"role": "user", "content": dossier.build(proc, obs)
                 + "\n\nWrite the handler that reproduces this behavior."}]
    res = Result(best=None)
    best_size = None
    simplify_left = simplify_rounds
    for it in range(1, max_iters + 1):
        reply = proposer.propose(messages)
        messages.append({"role": "assistant", "content": reply})
        src = extract_code(reply)
        if src is None:
            fb, h, passed = "I could not find a ```python block with the handler.", None, 0
        else:
            h, passed, fb = feedback_for(src, proc, obs)
        ok = h is not None and passed == len(obs)
        res.attempts.append(Attempt(it, src, passed, len(obs), h.size if h else None, fb.splitlines()[0]))
        log(f"  iter {it}: {passed}/{len(obs)}" + (f" size={h.size}" if h else ""))
        if ok and (best_size is None or h.size < best_size):
            res.best, best_size = h, h.size
        if ok:
            if simplify_left == 0:
                break
            simplify_left -= 1
            messages.append({"role": "user", "content":
                             f"Correct: explains all {len(obs)} observations (size {h.size} nodes). "
                             "Can you simplify it without losing any? Return the complete handler."})
        else:
            messages.append({"role": "user", "content": fb + "\n\nFix the handler."})
    return res

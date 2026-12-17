"""Bucle de inferencia guiado por contraejemplos (CEGIS).

    propuesta (LLM) -> validación de subconjunto -> traducibilidad a PL/pgSQL
      -> reproducción contra TODAS las observaciones -> contraejemplos -> ...

Cuando un candidato explica todo, se pide simplificarlo y se conserva el
programa más corto que sigue explicando todo (longitud de descripción mínima).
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
    """Proponente LLM vía API de Anthropic (requiere ANTHROPIC_API_KEY)."""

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
    """Devuelve respuestas predefinidas (tests y demos sin API)."""

    def __init__(self, responses: list[str]):
        self.responses = list(responses)
        self.seen: list[list[dict]] = []

    def propose(self, messages: list[dict]) -> str:
        self.seen.append(list(messages))
        if not self.responses:
            raise RuntimeError("ScriptedProposer sin respuestas")
        return self.responses.pop(0)


SYSTEM = (
    "Eres un motor de inferencia de comportamiento. Reconstruyes la lógica de un procedimiento "
    "PL/SQL ofuscado a partir de observaciones de su ejecución (SQL trazado, estado antes/después, "
    "outputs). Responde siempre con un único bloque ```python que contenga la función handler "
    "completa. Prefiere el programa más simple que explique TODAS las observaciones; las "
    "constantes de negocio deben salir de las observaciones, y la lógica que lee tablas de "
    "parámetros debe leerlas, no hardcodear sus valores."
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
    """Valida un candidato. Devuelve (handler|None, passed, texto de feedback)."""
    try:
        h = parse(h_src)
    except DSLError as e:
        return None, 0, f"El handler no es válido:\n{e}"
    try:
        transpile(h, proc)
    except TranspileError as e:
        return None, 0, f"El handler no se puede traducir a PL/pgSQL: {e}"
    rep = verify(h, proc, obs)
    if rep.ok:
        return h, rep.passed, f"Explica las {rep.total} observaciones."
    lines = [f"Explica {rep.passed} de {rep.total} observaciones. Contraejemplos:"]
    for m in rep.mismatches[:max_cex]:
        lines.append("")
        lines.append(dossier.render_observation(m.obs, proc))
        lines.append("  DIFERENCIA: " + "\n  ".join(m.reasons))
    if len(rep.mismatches) > max_cex:
        lines.append(f"\n(... {len(rep.mismatches) - max_cex} contraejemplos más)")
    return h, rep.passed, "\n".join(lines)


def infer(proc: ProcInfo, obs: list[Observation], proposer: Proposer, max_iters: int = 8,
          simplify_rounds: int = 2, log=print) -> Result:
    messages = [{"role": "user", "content": dossier.build(proc, obs)
                 + "\n\nEscribe el handler que reproduzca este comportamiento."}]
    res = Result(best=None)
    best_size = None
    simplify_left = simplify_rounds
    for it in range(1, max_iters + 1):
        reply = proposer.propose(messages)
        messages.append({"role": "assistant", "content": reply})
        src = extract_code(reply)
        if src is None:
            fb, h, passed = "No encontré un bloque ```python con el handler.", None, 0
        else:
            h, passed, fb = feedback_for(src, proc, obs)
        ok = h is not None and passed == len(obs)
        res.attempts.append(Attempt(it, src, passed, len(obs), h.size if h else None, fb.splitlines()[0]))
        log(f"  iter {it}: {passed}/{len(obs)}" + (f" tamaño={h.size}" if h else ""))
        if ok and (best_size is None or h.size < best_size):
            res.best, best_size = h, h.size
        if ok:
            if simplify_left == 0:
                break
            simplify_left -= 1
            messages.append({"role": "user", "content":
                             f"Correcto: explica las {len(obs)} observaciones (tamaño {h.size} nodos). "
                             "¿Puedes simplificarlo sin perder ninguna? Devuelve el handler completo."})
        else:
            messages.append({"role": "user", "content": fb + "\n\nCorrige el handler."})
    return res

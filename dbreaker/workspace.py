"""Estructura en disco de una corrida: runs/<proc>/{proc.json, train, probes, holdout, ...}."""
from __future__ import annotations

import json
from pathlib import Path

from .config import settings
from .model import Observation, ObservationStore, ProcInfo


class Workspace:
    def __init__(self, root: str | Path | None = None):
        self.root = Path(root or settings.workdir)

    def dir(self, proc: str) -> Path:
        d = self.root / proc
        d.mkdir(parents=True, exist_ok=True)
        return d

    def save_proc(self, info: ProcInfo) -> None:
        (self.dir(info.name) / "proc.json").write_text(json.dumps(info.to_json(), indent=2))

    def proc(self, name: str) -> ProcInfo:
        return ProcInfo.from_json(json.loads((self.dir(name) / "proc.json").read_text()))

    def store(self, proc: str, kind: str) -> ObservationStore:
        return ObservationStore(self.dir(proc) / f"{kind}.jsonl.gz")

    def training(self, proc: str) -> list[Observation]:
        """Todo lo que el motor de inferencia puede ver: tráfico + sondas propias."""
        return self.store(proc, "traffic").load() + self.store(proc, "probes").load()

    def handler_path(self, proc: str) -> Path:
        return self.dir(proc) / "handler.py"

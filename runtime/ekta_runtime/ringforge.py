"""RINGFORGE: resumable, evidence-led recursive repository exploration primitives.

The controller is deliberately stage-agnostic: domain stages are registered by the
caller. A ring closes only after every task is complete and an independent observer
confirms the closure predicate. File inspection streams bytes without loading whole
files into memory.
"""
from __future__ import annotations

import hashlib
import json
import os
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Callable, Iterable, Protocol


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class ByteScanResult:
    path: str
    size_bytes: int
    bytes_observed: int
    sha256: str
    byte_histogram: dict[str, int]
    chunk_size: int

    @property
    def complete(self) -> bool:
        return self.size_bytes == self.bytes_observed


def scan_file_bytes(
    path: str | Path,
    *,
    chunk_size: int = 1024 * 1024,
    on_byte: Callable[[int, int], None] | None = None,
) -> ByteScanResult:
    """Stream a file and visit every byte exactly once (offset, value).

    Memory use is O(chunk_size + 256); file contents are never retained.
    """
    if chunk_size < 1:
        raise ValueError("chunk_size must be positive")
    source = Path(path)
    digest = hashlib.sha256()
    histogram: Counter[int] = Counter()
    observed = 0
    with source.open("rb") as stream:
        while True:
            block = stream.read(chunk_size)
            if not block:
                break
            digest.update(block)
            for value in block:
                if on_byte is not None:
                    on_byte(observed, value)
                histogram[value] += 1
                observed += 1
    return ByteScanResult(
        path=str(source),
        size_bytes=source.stat().st_size,
        bytes_observed=observed,
        sha256=digest.hexdigest(),
        byte_histogram={f"{key:02x}": histogram[key] for key in sorted(histogram)},
        chunk_size=chunk_size,
    )


@dataclass
class RingTask:
    task_id: str
    stage_id: str
    payload: dict = field(default_factory=dict)
    status: TaskStatus = TaskStatus.PENDING
    attempts: int = 0
    result_ref: str | None = None
    blocker: str | None = None


@dataclass(frozen=True)
class StageOutcome:
    status: TaskStatus
    result_ref: str | None = None
    blocker: str | None = None
    discovered_tasks: tuple[RingTask, ...] = ()


class StageHandler(Protocol):
    def __call__(self, task: RingTask) -> StageOutcome: ...


@dataclass(frozen=True)
class RingClosure:
    closed: bool
    task_count: int
    completed_count: int
    pending_count: int
    blocked_count: int
    reason: str


@dataclass
class RingState:
    ring_id: str
    cycle: int = 0
    tasks: list[RingTask] = field(default_factory=list)
    closed: bool = False
    closure: RingClosure | None = None


class EvidenceJournal:
    """Append-only JSONL event journal; each record is flushed and fsynced."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, event_type: str, data: dict) -> None:
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "data": data,
        }
        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())


class RingObserver:
    """Independent closure evaluator; never treats an empty queue alone as proof."""

    def evaluate(self, state: RingState) -> RingClosure:
        total = len(state.tasks)
        completed = sum(task.status is TaskStatus.COMPLETED for task in state.tasks)
        pending = sum(task.status in {TaskStatus.PENDING, TaskStatus.RUNNING} for task in state.tasks)
        blocked = sum(task.status is TaskStatus.BLOCKED for task in state.tasks)
        closed = total > 0 and completed == total and pending == 0 and blocked == 0
        reason = (
            "ALL_TASKS_COMPLETED" if closed else
            "BLOCKED_TASKS_REMAIN" if blocked else
            "PENDING_OR_RUNNING_TASKS_REMAIN" if pending else
            "NO_TASKS_REGISTERED"
        )
        return RingClosure(closed, total, completed, pending, blocked, reason)


class RingController:
    """Runs registered tasks until observer-certified closure or a safe stop."""

    def __init__(
        self,
        *,
        handlers: dict[str, StageHandler],
        observer: RingObserver | None = None,
        journal: EvidenceJournal | None = None,
        max_task_executions: int = 100_000,
    ):
        if max_task_executions < 1:
            raise ValueError("max_task_executions must be positive")
        self.handlers = handlers
        self.observer = observer or RingObserver()
        self.journal = journal
        self.max_task_executions = max_task_executions

    def run(self, state: RingState) -> RingClosure:
        if state.closed:
            raise ValueError("ring is already closed")
        executions = 0
        state.cycle += 1
        self._record("ring_cycle_started", {"ring_id": state.ring_id, "cycle": state.cycle})
        while True:
            task = next((item for item in state.tasks if item.status is TaskStatus.PENDING), None)
            if task is None:
                closure = self.observer.evaluate(state)
                state.closure = closure
                if closure.closed:
                    state.closed = True
                    self._record("ring_closed", {"ring_id": state.ring_id, **asdict(closure)})
                else:
                    self._record("ring_not_closed", {"ring_id": state.ring_id, **asdict(closure)})
                return closure

            if executions >= self.max_task_executions:
                self._record("execution_budget_exhausted", {"ring_id": state.ring_id, "budget": self.max_task_executions})
                return self.observer.evaluate(state)

            handler = self.handlers.get(task.stage_id)
            if handler is None:
                task.status = TaskStatus.BLOCKED
                task.blocker = f"NO_HANDLER_REGISTERED:{task.stage_id}"
                self._record("task_blocked", asdict(task))
                continue

            task.status = TaskStatus.RUNNING
            task.attempts += 1
            executions += 1
            self._record("task_started", asdict(task))
            try:
                outcome = handler(task)
            except Exception as exc:  # stage failure is recorded, not silently retried forever
                task.status = TaskStatus.BLOCKED
                task.blocker = f"{type(exc).__name__}:{exc}"
                self._record("task_failed", asdict(task))
                continue

            if outcome.status not in {TaskStatus.COMPLETED, TaskStatus.BLOCKED}:
                task.status = TaskStatus.BLOCKED
                task.blocker = f"INVALID_STAGE_TERMINAL_STATUS:{outcome.status}"
                self._record("task_failed", asdict(task))
                continue

            task.status = outcome.status
            task.result_ref = outcome.result_ref
            task.blocker = outcome.blocker
            self._record("task_finished", {
                "task_id": task.task_id,
                "stage_id": task.stage_id,
                "status": task.status.value,
                "result_ref": task.result_ref,
                "blocker": task.blocker,
            })
            for discovered in outcome.discovered_tasks:
                if any(existing.task_id == discovered.task_id for existing in state.tasks):
                    task.status = TaskStatus.BLOCKED
                    task.blocker = f"DUPLICATE_TASK_ID_DISCOVERED:{discovered.task_id}"
                    discovered.status = TaskStatus.BLOCKED
                    discovered.blocker = "DUPLICATE_TASK_ID"
                    self._record("task_rejected", asdict(discovered))
                    self._record("task_blocked", asdict(task))
                else:
                    state.tasks.append(discovered)
                    self._record("task_discovered", asdict(discovered))

    def _record(self, event_type: str, data: dict) -> None:
        if self.journal is not None:
            self.journal.append(event_type, data)


def walk_files(root: str | Path) -> Iterable[Path]:
    """Deterministic filesystem traversal; symlinks are not followed."""
    base = Path(root).resolve()
    for current, dirs, names in os.walk(base, followlinks=False):
        dirs[:] = sorted(name for name in dirs if not (Path(current) / name).is_symlink())
        for name in sorted(names):
            candidate = Path(current) / name
            if not candidate.is_symlink() and candidate.is_file():
                yield candidate

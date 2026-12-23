from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from ekta_runtime.ringforge import (
    EvidenceJournal,
    RingController,
    RingObserver,
    RingState,
    RingTask,
    StageOutcome,
    TaskStatus,
    scan_file_bytes,
    walk_files,
)


class RingForgeTests(unittest.TestCase):
    def test_byte_scan_visits_every_byte_in_order_and_hashes_stream(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.bin"
            payload = bytes([0, 1, 255, 0, 128])
            path.write_bytes(payload)
            observed = []
            result = scan_file_bytes(path, chunk_size=2, on_byte=lambda offset, value: observed.append((offset, value)))
            self.assertEqual(observed, list(enumerate(payload)))
            self.assertEqual(result.bytes_observed, len(payload))
            self.assertTrue(result.complete)
            self.assertEqual(result.sha256, hashlib.sha256(payload).hexdigest())
            self.assertEqual(result.byte_histogram["00"], 2)

    def test_byte_scan_rejects_non_positive_chunk_size(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample"
            path.write_bytes(b"x")
            with self.assertRaises(ValueError):
                scan_file_bytes(path, chunk_size=0)

    def test_controller_closes_only_after_all_tasks_complete(self):
        state = RingState("RING-01", tasks=[RingTask("T1", "inspect"), RingTask("T2", "inspect")])
        controller = RingController(handlers={"inspect": lambda task: StageOutcome(TaskStatus.COMPLETED)})
        closure = controller.run(state)
        self.assertTrue(closure.closed)
        self.assertTrue(state.closed)
        self.assertEqual(closure.completed_count, 2)

    def test_discovered_tasks_extend_current_ring_before_closure(self):
        state = RingState("RING-02", tasks=[RingTask("T1", "discover")])
        def discover(task):
            if task.task_id == "T1":
                return StageOutcome(TaskStatus.COMPLETED, discovered_tasks=(RingTask("T2", "inspect"),))
            return StageOutcome(TaskStatus.COMPLETED)
        closure = RingController(handlers={"discover": discover, "inspect": lambda task: StageOutcome(TaskStatus.COMPLETED)}).run(state)
        self.assertTrue(closure.closed)
        self.assertEqual(closure.task_count, 2)

    def test_missing_handler_blocks_ring_and_prevents_false_closure(self):
        state = RingState("RING-03", tasks=[RingTask("T1", "unregistered")])
        closure = RingController(handlers={}).run(state)
        self.assertFalse(closure.closed)
        self.assertEqual(closure.blocked_count, 1)
        self.assertFalse(state.closed)

    def test_stage_exception_is_recorded_as_blocked_not_infinite_retry(self):
        state = RingState("RING-04", tasks=[RingTask("T1", "broken")])
        def fail(task):
            raise RuntimeError("fixture failure")
        closure = RingController(handlers={"broken": fail}).run(state)
        self.assertEqual(closure.blocked_count, 1)
        self.assertEqual(state.tasks[0].attempts, 1)

    def test_duplicate_discovered_task_id_is_rejected(self):
        state = RingState("RING-05", tasks=[RingTask("T1", "discover")])
        def discover(task):
            return StageOutcome(TaskStatus.COMPLETED, discovered_tasks=(RingTask("T1", "inspect"),))
        closure = RingController(handlers={"discover": discover}).run(state)
        self.assertFalse(closure.closed)
        self.assertEqual(closure.blocked_count, 1)

    def test_journal_is_append_only_jsonl(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = EvidenceJournal(Path(directory) / "events.jsonl")
            journal.append("started", {"ring_id": "R1"})
            journal.append("finished", {"ring_id": "R1"})
            self.assertEqual(len(journal.path.read_text(encoding="utf-8").splitlines()), 2)

    def test_walk_files_is_deterministic_and_does_not_follow_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "b").write_bytes(b"b")
            (root / "a").write_bytes(b"a")
            (root / "link").symlink_to(root / "a")
            self.assertEqual([p.name for p in walk_files(root)], ["a", "b"])


if __name__ == "__main__":
    unittest.main()

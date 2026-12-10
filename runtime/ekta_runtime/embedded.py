"""Read-only HES embedded board/lab catalog and bounded behavioral GPIO demo."""
from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, ValidationError


class EmbeddedDataError(ValueError):
    """Raised when an HES embedded catalog is invalid or unavailable."""


class EmbeddedWorkbench:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.data_root = self.root / "data" / "hes"
        self.schema_root = self.root / "schemas"
        self.boards = self._load_catalog("boards.json", "hes-board.schema.json", "board_id")
        self.experiments = self._load_catalog("experiments.json", "hes-experiment.schema.json", "experiment_id")
        self.boards_by_id = {item["board_id"]: item for item in self.boards}
        self.experiments_by_id = {item["experiment_id"]: item for item in self.experiments}
        for experiment in self.experiments:
            unknown = set(experiment.get("board_ids", [])) - set(self.boards_by_id)
            if unknown:
                raise EmbeddedDataError(
                    f"{experiment['experiment_id']} references unknown boards: {', '.join(sorted(unknown))}"
                )

    def _load_catalog(self, filename: str, schema_name: str, id_key: str) -> list[dict[str, Any]]:
        data_path = (self.data_root / filename).resolve()
        schema_path = (self.schema_root / schema_name).resolve()
        if not data_path.is_relative_to(self.data_root.resolve()) or not data_path.is_file():
            raise EmbeddedDataError(f"Missing or unsafe HES catalog: {filename}")
        if not schema_path.is_relative_to(self.schema_root.resolve()) or not schema_path.is_file():
            raise EmbeddedDataError(f"Missing or unsafe HES schema: {schema_name}")
        try:
            records = json.loads(data_path.read_text(encoding="utf-8"))
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValidationError) as exc:
            raise EmbeddedDataError(f"Unable to load HES catalog {filename}: {exc}") from exc
        if not isinstance(records, list):
            raise EmbeddedDataError(f"HES catalog must be a JSON array: {filename}")
        validator = Draft202012Validator(schema)
        seen: set[str] = set()
        for index, record in enumerate(records):
            errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
            if errors:
                detail = "; ".join(error.message for error in errors[:4])
                raise EmbeddedDataError(f"{filename}[{index}] is invalid: {detail}")
            record_id = record[id_key]
            if record_id in seen:
                raise EmbeddedDataError(f"Duplicate HES identifier: {record_id}")
            seen.add(record_id)
        return records

    def overview(self) -> dict[str, Any]:
        return {
            "subsystem": "HES Embedded Workbench",
            "maturity": "IMPLEMENTED_CATALOG_AND_BEHAVIORAL_GPIO_DEMO",
            "board_count": len(self.boards),
            "experiment_count": len(self.experiments),
            "simulation": {"mode": "behavioral", "operations": ["digital_gpio_output"], "physical_io_enabled": False},
            "firmware": {"compile_enabled": False, "flash_enabled": False},
            "notice": "Reference data and behavioral demonstration only; not an electrical simulator or hardware connection.",
        }

    def list_boards(self) -> list[dict[str, Any]]:
        return copy.deepcopy(self.boards)

    def get_board(self, board_id: str) -> dict[str, Any] | None:
        item = self.boards_by_id.get(board_id)
        return copy.deepcopy(item) if item else None

    def list_experiments(self, category: str | None = None) -> list[dict[str, Any]]:
        items = self.experiments
        if category:
            items = [item for item in items if item["category"] == category]
        return copy.deepcopy(items)

    def get_experiment(self, experiment_id: str) -> dict[str, Any] | None:
        item = self.experiments_by_id.get(experiment_id)
        return copy.deepcopy(item) if item else None

    def simulate_gpio_output(self, board_id: str, pin_name: str, value: int) -> dict[str, Any]:
        if value not in (0, 1):
            raise ValueError("GPIO output value must be 0 or 1")
        board = self.boards_by_id.get(board_id)
        if board is None:
            raise KeyError("Unknown board profile")
        pin = next((item for item in board["pins"] if item["name"] == pin_name), None)
        if pin is None:
            raise KeyError("Pin is not present in this board profile")
        if not pin.get("digital_output", False) or pin.get("input_only", False):
            raise ValueError(f"{pin_name} is not a digital output on this reference profile")
        warnings = []
        if "strapping" in pin.get("role", "").lower() or "strapping" in pin.get("notes", "").lower():
            warnings.append("Strapping pin: external circuitry may affect boot behavior.")
        return {
            "board_id": board_id,
            "pin": pin_name,
            "mode": "OUTPUT",
            "logical_value": value,
            "modeled_voltage_v": round(board["logic_voltage_v"] * value, 3),
            "logic_voltage_v": board["logic_voltage_v"],
            "execution_mode": "BEHAVIORAL_DEMO",
            "physical_hardware_accessed": False,
            "warnings": warnings,
            "limitations": ["No current, loading, timing, transient, contention or thermal model is evaluated."]
        }

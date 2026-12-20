"""Local EPF host service. Install fastapi uvicorn pyserial.
Run: uvicorn epf_host:app --host 127.0.0.1 --port 8765
Loopback only; hardware integration tests NOT RUN.
"""
import json
import os
import threading
import uuid
from typing import Any
import serial
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from pydantic import BaseModel, Field

PORT = os.environ.get("EPF_SERIAL_PORT", "")
BAUD = int(os.environ.get("EPF_SERIAL_BAUD", "115200"))
MAX_LINE = 512
ALLOWED = {
    "RP2040:GP2": {"PIN.READ", "PIN.WRITE"},
    "RP2040:GP3": {"PIN.READ"},
    "RP2040:GP26": {"PIN.READ"},
    "RP2040:GP15": {"PIN.WRITE"},
}
lock = threading.Lock()
app = FastAPI(title="EKTA EPF-01 Host", version="0.1.0")

class Command(BaseModel):
    operation: str = Field(min_length=1, max_length=40)
    target: str | None = Field(default=None, max_length=64)
    parameters: dict[str, Any] = Field(default_factory=dict)

def exchange(payload: dict) -> dict:
    if not PORT:
        raise HTTPException(503, "EPF_SERIAL_PORT is not configured")
    wire = (json.dumps(payload, separators=(",", ":")) + "\n").encode()
    if len(wire) > MAX_LINE:
        raise HTTPException(413, "request too large")
    try:
        with lock:
            with serial.Serial(PORT, BAUD, timeout=1.0, write_timeout=1.0) as link:
                link.reset_input_buffer()
                link.write(wire)
                line = link.readline(MAX_LINE + 1)
        if not line or len(line) > MAX_LINE:
            raise HTTPException(504, "device timeout or oversized response")
        response = json.loads(line.decode("utf-8"))
        if response.get("version") != 1:
            raise HTTPException(502, "unsupported protocol version")
        return response
    except HTTPException:
        raise
    except (serial.SerialException, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise HTTPException(502, f"device communication failed: {type(exc).__name__}")

@app.get("/health")
def health():
    return {"service": "epf-host", "status": "ready", "hardware_test": "NOT_RUN"}

@app.get("/device/info")
def device_info():
    return exchange({"version": 1, "request_id": str(uuid.uuid4()),
        "device": "EPF-01", "operation": "DEVICE.INFO",
        "target": None, "parameters": {}})

@app.get("/device/pins")
def list_pins():
    return exchange({"version": 1, "request_id": str(uuid.uuid4()),
        "device": "EPF-01", "operation": "PIN.LIST",
        "target": None, "parameters": {}})

@app.post("/command")
def command(cmd: Command):
    if cmd.operation not in {"DEVICE.STATUS", "PIN.READ", "PIN.WRITE", "AVR.PING", "SYSTEM.SAFE"}:
        raise HTTPException(403, "operation not allowed")
    if cmd.operation in {"PIN.READ", "PIN.WRITE"}:
        if not cmd.target or cmd.operation not in ALLOWED.get(cmd.target, set()):
            raise HTTPException(403, "target/operation not allowlisted")
    if cmd.operation == "PIN.WRITE":
        if cmd.target == "RP2040:GP2" and cmd.parameters.get("value") not in (0, 1, False, True):
            raise HTTPException(422, "value must be 0 or 1")
        if cmd.target == "RP2040:GP15":
            value = cmd.parameters.get("duty_u16")
            if not isinstance(value, int) or not 0 <= value <= 65535:
                raise HTTPException(422, "duty_u16 must be 0..65535")
    payload = {"version": 1, "request_id": str(uuid.uuid4()),
        "device": "EPF-01", "operation": cmd.operation,
        "target": cmd.target, "parameters": cmd.parameters}
    result = exchange(payload)
    if not result.get("ok"):
        raise HTTPException(502, {"device_error": result.get("error")})
    return result


# Shared browser UI; desktop wrapper opens this same local interface.
STATIC_DIR = Path(__file__).parent / "static"
if STATIC_DIR.is_dir():
    app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="ui")

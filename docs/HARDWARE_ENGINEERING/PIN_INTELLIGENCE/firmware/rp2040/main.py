"""EPF-01A RP2040 bring-up firmware.
Known Pico-class fixture only. Unknown-target probing is prohibited.
USB serial JSON-lines prototype. Hardware test status: NOT RUN.
"""
from machine import Pin, ADC, PWM, UART
import json
import sys
import time

DEVICE_ID = "EPF-01"
PROTOCOL_VERSION = 1

led = Pin(2, Pin.OUT, value=0)
button = Pin(3, Pin.IN, Pin.PULL_UP)
adc0 = ADC(0)  # Pico GP26 / ADC0
pwm0 = PWM(Pin(15))
pwm0.freq(1000)
pwm0.duty_u16(0)
# GP4 TX -> AVR PD0/RXD; GP5 RX <- AVR PD1/TXD.
# Direct UART requires compatible 3.3 V logic.
avr_uart = UART(1, baudrate=9600, tx=Pin(4), rx=Pin(5), timeout=20)

PIN_CAPABILITIES = {
    "RP2040:GP2": {"mode": "output", "caps": ["GPIO"], "ops": ["READ", "WRITE"]},
    "RP2040:GP3": {"mode": "input", "caps": ["GPIO"], "ops": ["READ"]},
    "RP2040:GP26": {"mode": "analog", "caps": ["ADC"], "ops": ["READ"]},
    "RP2040:GP15": {"mode": "pwm", "caps": ["PWM"], "ops": ["WRITE"]},
}

def safe_state():
    led.value(0)
    pwm0.duty_u16(0)

def reply(request_id, ok, result=None, error=None):
    return {"version": PROTOCOL_VERSION, "request_id": request_id,
            "ok": ok, "result": result, "error": error}

def execute(msg):
    if not isinstance(msg, dict):
        raise ValueError("BAD_REQUEST")
    if msg.get("version") != PROTOCOL_VERSION:
        raise ValueError("BAD_VERSION")
    op = msg.get("operation")
    target = msg.get("target")
    params = msg.get("parameters", {})
    if not isinstance(params, dict):
        raise ValueError("BAD_REQUEST")

    if op == "DEVICE.INFO":
        return {"device": DEVICE_ID, "firmware": "0.1.0-prototype",
                "controller": "RP2040", "hardware_test": "NOT_RUN"}
    if op == "DEVICE.STATUS":
        return {"device": DEVICE_ID, "pins": {
            "RP2040:GP2": led.value(),
            "RP2040:GP3": button.value(),
            "RP2040:GP26": adc0.read_u16()},
            "avr_uart_pending": avr_uart.any()}
    if op == "PIN.LIST":
        return PIN_CAPABILITIES
    if op == "PIN.READ":
        if target == "RP2040:GP2":
            return {"value": led.value()}
        if target == "RP2040:GP3":
            return {"value": button.value()}
        if target == "RP2040:GP26":
            return {"value": adc0.read_u16()}
        raise ValueError("UNKNOWN_TARGET")
    if op == "PIN.WRITE":
        if target == "RP2040:GP2":
            value = params.get("value")
            if value not in (0, 1, False, True):
                raise ValueError("OUT_OF_RANGE")
            led.value(int(value))
            return {"written": int(value)}
        if target == "RP2040:GP15":
            value = params.get("duty_u16")
            if not isinstance(value, int) or not 0 <= value <= 65535:
                raise ValueError("OUT_OF_RANGE")
            pwm0.duty_u16(value)
            return {"duty_u16": value, "frequency_hz": 1000}
        raise ValueError("OP_NOT_ALLOWED")
    if op == "AVR.PING":
        avr_uart.write(b"PING\n")
        deadline = time.ticks_add(time.ticks_ms(), 250)
        received = b""
        while time.ticks_diff(deadline, time.ticks_ms()) > 0:
            if avr_uart.any():
                received += avr_uart.read()
                if b"AVR:OK" in received:
                    return {"reply": "AVR:OK"}
            time.sleep_ms(5)
        raise ValueError("TIMEOUT")
    if op == "SYSTEM.SAFE":
        safe_state()
        return {"safe": True}
    raise ValueError("NOT_IMPLEMENTED")

def emit(obj):
    sys.stdout.write(json.dumps(obj) + "\n")

def main():
    safe_state()
    emit(reply(None, True, {"boot": "ready", "device": DEVICE_ID}))
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                time.sleep_ms(10)
                continue
            if len(line) > 512:
                safe_state()
                emit(reply(None, False, error="BAD_REQUEST"))
                continue
            try:
                msg = json.loads(line)
                rid = msg.get("request_id") if isinstance(msg, dict) else None
                emit(reply(rid, True, result=execute(msg)))
            except Exception as exc:
                safe_state()
                emit(reply(None, False, error=str(exc) or "DEVICE_FAULT"))
        except KeyboardInterrupt:
            safe_state()
            break
        except Exception:
            safe_state()
            time.sleep_ms(50)

if __name__ == "__main__":
    main()

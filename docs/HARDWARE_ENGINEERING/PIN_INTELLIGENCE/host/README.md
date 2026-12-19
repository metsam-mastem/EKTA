# EPF Host Service and User Interfaces

## Install

~~~bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
~~~

Set the serial port for the RP2040 USB CDC interface:

~~~bash
export EPF_SERIAL_PORT=/dev/ttyACM0
export EPF_SERIAL_BAUD=115200
uvicorn epf_host:app --host 127.0.0.1 --port 8765
~~~

Windows example: set EPF_SERIAL_PORT=COM5 before launching.

Open the browser workbench at http://127.0.0.1:8765/ and the API docs at http://127.0.0.1:8765/docs.

## Desktop mode

The desktop shell reuses the same local web application. Start the host service first. Optionally install pywebview, then run:

~~~bash
python desktop.py
~~~

If pywebview is not installed, the launcher opens the same local UI in the default browser. A packaged desktop installer is not part of this prototype.

## Limitations

- The service opens the serial port for each request; production should use a managed device session and reconnect state machine.
- RP2040 USB CDC baud is virtual/host-dependent; confirm behavior on the selected board and firmware.
- No persistent database, user authentication or multi-device arbitration is implemented.
- The service binds to loopback only. Do not expose it on a LAN without authentication, authorization, CSRF/CORS policy and threat review.
- No physical hardware test or end-to-end integration test has been performed.

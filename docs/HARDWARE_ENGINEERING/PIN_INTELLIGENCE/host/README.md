# EPF Host Service Prototype

Install dependencies with pip install -r requirements.txt. Set EPF_SERIAL_PORT to the RP2040 USB CDC serial port and optionally EPF_SERIAL_BAUD (default 115200). Start from this directory:

~~~bash
uvicorn epf_host:app --host 127.0.0.1 --port 8765
~~~

Open http://127.0.0.1:8765/docs.

The service binds to loopback only. Do not expose it on a LAN without authentication, authorization, CSRF/CORS policy and threat review. It opens serial per request; production requires a managed device session and reconnect state machine. No persistent database or browser UI exists in this initial slice. USB CDC baud may be virtual/host-dependent; verify on the selected board and firmware. Hardware tests NOT RUN.

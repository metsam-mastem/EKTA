# EKTA Companion — Installation, Autorun & User Guide

**Status:** Documentation and opt-in installer scripts added. Interface: runtime/web/ekta-companion.html. Mascot: runtime/web/ekta-mascot.svg.

## What this provides
The Companion is a lightweight front door for the existing EKTA runtime. It does not replace the Atlas explorer or create a second knowledge store. It reads existing API endpoints and links to current tools. Agent controls are explanatory/plan-only; this release does not execute agent tasks.

## Start manually
Linux/macOS: run ./scripts/start.sh from the repository root.
Windows PowerShell: run .\\scripts\\start.ps1 from the repository root.

Open Companion at http://127.0.0.1:8000/assets/ekta-companion.html. Open EKTA World at http://127.0.0.1:8000/world. Existing Atlas: http://127.0.0.1:8000/. Health: /health. API docs: /docs.

## Optional user-level autorun
Autorun is opt-in. Linux: run sh scripts/install-autostart.sh and confirm. It creates a systemd user service, not a system-wide service. Remove with systemctl --user disable --now ekta.service; rm ~/.config/systemd/user/ekta.service; systemctl --user daemon-reload.

Windows: run powershell -ExecutionPolicy Bypass -File .\\scripts\\install-autostart.ps1 and type YES. It creates a Scheduled Task for the current user at logon. Remove with Unregister-ScheduledTask -TaskName 'EKTA Local Runtime' -Confirm:$false.

Linux user lingering may be required to start before interactive login; EKTA does not enable lingering. Windows task behavior depends on user logon and local policy.

## Companion controls
Explore knowledge searches the existing lexical search endpoint. Atlas, Workspace, Embedded, EID and CESA links open existing tools. In EKTA World, KAI explains the selected region and can search the canonical knowledge index. Type a topic in the KAI field and submit; result links open the corresponding concept or document API record. The KAI agent mode is explicitly PLAN ONLY: it can explain the agent architecture but does not launch agents, execute code, or mutate the repository.

## Stop and troubleshoot
Stop a manually started runtime with Ctrl+C. For systemd: systemctl --user status ekta.service; systemctl --user stop ekta.service; journalctl --user -u ekta.service -n 100 --no-pager. If port 8000 is occupied, stop the other process or change port consistently in launcher/service and browser URL.

## Security
Launchers bind to loopback (127.0.0.1). Do not expose the unauthenticated development runtime publicly. No credentials are stored in the browser or repository. USB, serial, GPIO, shell, publishing and autonomous agent execution are not enabled.

## Verification
The docs and scripts are added. Cross-platform autorun validation, accessibility checks and clean-machine installation checks remain NOT RUN. Do not call this feature VALIDATED until those checks pass.

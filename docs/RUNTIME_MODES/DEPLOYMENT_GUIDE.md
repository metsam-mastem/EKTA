# EKTA Runtime Modes — Deployment and Launch Guide

## 1. Current documented setup

The current user installation guide supports Windows, Linux and macOS with Python 3.11+ and a modern browser. Git is recommended. First-time setup normally installs dependencies through pip, so internet is ordinarily required unless dependencies have been pre-provisioned.

The documented scripts are:
- Windows: `powershell -ExecutionPolicy Bypass -File scripts/start.ps1`
- Linux/macOS: `sh scripts/start.sh`

The default local service is `127.0.0.1:8000`. Useful routes include `/`, `/health`, `/workspace`, `/jbr/` and `/docs`, subject to the checked-out version.

## 2. Local installation

```bash
git clone https://github.com/metsam-mastem/EKTA.git
cd EKTA
python3 --version
sh scripts/start.sh
```

Open `http://127.0.0.1:8000`. Keep the terminal running. Stop with Ctrl+C.

Windows PowerShell:

```powershell
git clone https://github.com/metsam-mastem/EKTA.git
cd EKTA
powershell -ExecutionPolicy Bypass -File scripts/start.ps1
```

For reproducible deployment, record the Git commit, Python version and dependency lock/hash. A fully offline dependency bundle is not currently claimed by the setup documentation.

## 3. Android / Termux experimental path

JBR is documented as an Android-installable PWA companion served by the existing EKTA Runtime. It is not a native Android browser or standalone local model host.

A Termux Python installation is an experimental path only:
1. Install Python and Git from a trusted Termux distribution.
2. Clone the repository.
3. Create a virtual environment.
4. Attempt dependency installation.
5. Run the existing Uvicorn command.
6. verify browser access and process stability.
7. record failures and resource metrics.

Example commands (not a certified Android installer):

```bash
pkg update
pkg install python git
git clone https://github.com/metsam-mastem/EKTA.git
cd EKTA
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m uvicorn ekta_runtime.api:app --app-dir runtime --host 127.0.0.1 --port 8000
```

Do not assume all Python dependencies support Android. The route is `NOT_RUN` until tested on a named device/build.

## 4. Offline provisioning target

A future offline installer should include:
- pinned Python runtime or documented compatible interpreter;
- platform-specific wheels and hashes;
- dependency manifest/lock;
- EKTA source at an exact commit;
- schema and static assets;
- optional model packages kept separate;
- license and SBOM records;
- integrity verification;
- install, upgrade, rollback and uninstall procedures.

Do not build an offline installer by copying a virtual environment across operating systems or architectures.

## 5. Launcher targets

| Launcher | Target | Current status |
|---|---|---|
| CLI scripts | Windows/Linux/macOS | Existing documented scripts |
| Desktop shortcut/service | Desktop OS | Proposed |
| Android Termux launcher | Android | Experimental, not certified |
| Native Android package | Android | Not implemented in current baseline |
| Container profile | Linux/server | Candidate; not an official supported deployment |
| Server service manager | Linux | Proposed; hardening required |

## 6. Private remote access

A private overlay network can connect an authorized client to a host, but it does not fix missing application authentication. The current Runtime documentation warns against binding to `0.0.0.0` or public interfaces.

Before remote use, implement application identity, authorization, TLS policy, CSRF defenses, request limits, rate limits, audit logging, secret management and threat-model review. A network overlay such as Tailscale is a transport option, not a substitute for application security.

## 7. Upgrade and backup

- Check `git status` before updating.
- Preserve local changes in a branch or backup.
- Update using fast-forward-only Git pulls where possible.
- Reinstall dependencies when manifests change.
- Back up canonical Git history separately from Workspace ZIP snapshots.
- Test restore in an isolated path before replacing active data.

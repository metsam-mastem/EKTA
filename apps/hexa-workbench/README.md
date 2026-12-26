# HEXA Browser Workbench Prototype

This is a static HTML prototype for the resource-health control surface.

## Run

Open `index.html` in a supported Chromium-based browser, or serve this directory from localhost/HTTPS. The File System Access API is browser- and secure-context-dependent.

## Current behavior

- Starts without requiring any external resource.
- Lets the user grant read access to selected directories.
- Stores directory handles in IndexedDB where supported.
- Rechecks permission and directory reachability at startup and every 60 seconds.
- Displays persistent global degradation state and per-resource status.
- Exports a JSON health snapshot.
- Removing an entry removes only the local registry record; it does not delete source files.

## Limitations

- This prototype only registers directory roots; it does not yet resolve individual files against a manifest.
- Browser support and persistent handle permissions vary.
- Browser JavaScript cannot monitor arbitrary OS mount events or access unselected paths.
- Native desktop, Android SAF/Termux and Linux mount adapters are not included yet.
- No end-to-end browser, removable-volume or security test has been run. See `projects/hexa-workbench/STATUS.md`.

import { cp, mkdir, writeFile } from "node:fs/promises";
const root = new URL("../", import.meta.url);
const out = new URL("../www/", import.meta.url);
await mkdir(out, { recursive: true });
for (const name of ["index.html", "app.js", "sw.js", "manifest.webmanifest", "icon.svg"]) {
  await cp(new URL(name, root), new URL(name, out));
}

// Bundle HEXA into the existing PWA/Capacitor shell; do not create a second PWA runtime.
const hexaOut = new URL("hexa/", out);
await mkdir(hexaOut, { recursive: true });
await cp(new URL("../../hexa-workbench/index.html", import.meta.url), new URL("index.html", hexaOut));
await writeFile(
  new URL("runtime-mode.json", hexaOut),
  JSON.stringify({ mode: "standalone-pwa", resource_access: "browser-granted-only", runtime_api: false }) + "\\n",
  "utf8"
);
console.log("Prepared Repository Platform and HEXA web assets in www/");

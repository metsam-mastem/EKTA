import { cp, mkdir } from "node:fs/promises";
const root = new URL("../", import.meta.url);
const out = new URL("../www/", import.meta.url);
await mkdir(out, { recursive: true });
for (const name of ["index.html", "app.js", "sw.js", "manifest.webmanifest", "icon.svg"]) {
  await cp(new URL(name, root), new URL(name, out));
}
console.log("Prepared Capacitor web assets in www/");

import { readFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { spawnSync } from 'node:child_process';
const root=dirname(dirname(fileURLToPath(import.meta.url)));
const must=['README.md','docs/PHILOSOPHY.md','docs/ARCHITECTURE.md','docs/SECURITY.md','docs/DATA-MODEL.md','docs/ROADMAP.md','docs/QA.md','app/index.html','app/app.js','app/style.css','app/sw.js','app/manifest.webmanifest','web-v2/index.html','web-v2/app.js','web-v2/style.css','web-v2/sw.js','schemas/claim.schema.json'];
const missing=must.filter(p=>!existsSync(join(root,p)));
if(missing.length) throw new Error('Missing required project files: '+missing.join(', '));
for(const f of ['app/app.js','app/sw.js','web-v2/app.js','web-v2/sw.js']){const r=spawnSync(process.execPath,['--check',join(root,f)],{encoding:'utf8'});if(r.status!==0)throw new Error('Syntax error in '+f+': '+r.stderr)}
for(const f of ['app/manifest.webmanifest','web-v2/manifest.webmanifest','schemas/claim.schema.json'])JSON.parse(readFileSync(join(root,f),'utf8'));
const sw=readFileSync(join(root,'app/sw.js'),'utf8');
if(!sw.includes("u.pathname.includes('/api/')"))throw new Error('Owner service worker must bypass API paths');
const html=readFileSync(join(root,'app/index.html'),'utf8');
if(!html.includes('manifest.webmanifest'))throw new Error('Owner app manifest is not linked');
console.log('MIV checks PASS: required files, JavaScript syntax, JSON, manifest link, API cache exclusion');

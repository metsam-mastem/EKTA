import { readFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { createWorkflowEngine } from '../engine/core/workflow-engine.js';
import { chooseExecutionLane, LANE } from '../engine/core/task-router.js';
import { classifyDevice, getExecutionBudget, canRunLocalModel, DEVICE_TIER } from '../engine/core/device-policy.js';
import { detectRuntimeCapabilities } from '../engine/adapters/runtime-capabilities.js';
import { searchProfiles, buildPublicDirectoryRecord } from '../engine/social/directory.js';
const root=dirname(dirname(fileURLToPath(import.meta.url)));
const must=[
'README.md','docs/DEVICE-BASELINE.md','docs/OPEN-SOURCE-ATLAS.md','docs/PHILOSOPHY.md','docs/ARCHITECTURE.md','docs/SECURITY.md','docs/DATA-MODEL.md','docs/ROADMAP.md','docs/QA.md',
'owner-sw.js','app/index.html','app/app.js','app/style.css','app/sw.js','app/manifest.webmanifest','app/claims.html','app/claims-ui.js','app/claims-ui.css','engine/identity/claims.js','server/local_api.py','server/index_public.py','server/test_local_api.py','server/README.md','docs/LOCAL-API-AND-CREDENTIAL-ATLAS.md',
'web-v2/index.html','web-v2/app.js','web-v2/style.css','web-v2/sw.js','schemas/claim.schema.json','schemas/json-resume.schema.json','schemas/social-profile.schema.json','network/manifest.webmanifest','schemas/THIRD-PARTY-NOTICES.md','docs/PROFESSIONAL-NETWORK.md','docs/SOCIAL-SOURCES.md','docs/NETWORK-IMPLEMENTATION-STATUS.md','docs/PROJECT-STATUS.md','docs/BACKUP-RESTORE.md',
'network/index.html','network/network.js','network/network.css','network/manifest.webmanifest','network/icon.svg','miv-sw.js','engine/social/directory.js','engine/social/directory.test.mjs','engine/social/relationships.js','engine/social/relationships.test.mjs','engine/social/indexeddb-network-store.js','engine/social/backup.js','engine/social/backup.test.mjs','engine/README.md','engine/adapters/indexeddb-journal.js','engine/adapters/runtime-capabilities.js','engine/core/device-policy.js','engine/core/task-router.js','engine/core/workflow-engine.js','engine/ui/index.html','engine/ui/app.js','engine/ui/style.css'];
const missing=must.filter(p=>!existsSync(join(root,p)));
if(missing.length) throw new Error('Missing required project files: '+missing.join(', '));
const jsFiles=['owner-sw.js','app/app.js','app/sw.js','app/claims-ui.js','engine/identity/claims.js','web-v2/app.js','web-v2/sw.js','engine/adapters/indexeddb-journal.js','engine/adapters/runtime-capabilities.js','engine/core/device-policy.js','engine/core/task-router.js','engine/core/workflow-engine.js','engine/ui/app.js'];
for(const f of jsFiles){const r=spawnSync(process.execPath,['--check',join(root,f)],{encoding:'utf8'});if(r.status!==0) throw new Error('Syntax error in '+f+': '+r.stderr);}
for(const f of ['app/manifest.webmanifest','web-v2/manifest.webmanifest','schemas/claim.schema.json','schemas/json-resume.schema.json']) JSON.parse(readFileSync(join(root,f),'utf8'));
const sw=readFileSync(join(root,'owner-sw.js'),'utf8');
const ownerSwRequirements=['url.pathname.includes("/api/")','CORE.some(path => url.pathname.endsWith(path.replace','const appRoot = new URL("./app/", self.location.href).pathname'];
if(ownerSwRequirements.some(fragment=>!sw.includes(fragment))) throw new Error('Owner service worker must bypass APIs, cache allowlisted assets and serve the offline app start URL');
for(const asset of ['./app/claims.html','./app/claims-ui.js','./app/claims-ui.css','./engine/identity/claims.js']) if(!sw.includes(asset)) throw new Error('Root owner service worker must precache '+asset);
const apiSource=readFileSync(join(root,'server/local_api.py'),'utf8');
const indexSource=readFileSync(join(root,'server/index_public.py'),'utf8');
if(!indexSource.includes('MAX_INPUT_BYTES')||!indexSource.includes('visibility')) throw new Error('Public index importer must bound input and filter by visibility');
for(const asset of ['/app/index.html','/app/app.js','/app/style.css','/app/manifest.webmanifest','/app/claims.html','/app/claims-ui.js','/app/claims-ui.css','/owner-sw.js','/engine/identity/claims.js']) if(!apiSource.includes(asset)) throw new Error('Local server static allowlist is missing '+asset);
const networkSw=readFileSync(join(root,'miv-sw.js'),'utf8');
if(!networkSw.includes('STATIC_PATHS')||!networkSw.includes('/api/')) throw new Error('Network service worker must cache only static assets and bypass API paths');
const networkApp=readFileSync(join(root,'network/network.js'),'utf8');
if(!networkApp.includes('scope: "../"')) throw new Error('Network PWA must register its service worker at project scope');
const html=readFileSync(join(root,'app/index.html'),'utf8');
if(!html.includes('manifest.webmanifest')||!html.includes('./claims.html')) throw new Error('Owner app manifest or claims workspace link is missing');
const privateRoute=chooseExecutionLane({type:'external.research',sensitive:true},{localModel:true,remoteModel:true});
if(privateRoute.lane!==LANE.LOCAL_MODEL) throw new Error('Sensitive task was not routed away from remote inference');
const events=[],engine=createWorkflowEngine({onEvent:event=>events.push(event)});
const run=await engine.run({id:'ci-smoke',name:'CI smoke',input:2,steps:[{id:'double',label:'Double',run:async value=>value*2},{id:'add',label:'Add one',run:async value=>value+1}]});
if(run.result!==5||run.progress!==100||run.state!=='SUCCEEDED') throw new Error('Workflow result/state mismatch');
if(!events.some(event=>event.type==='step.completed')||!events.some(event=>event.type==='job.completed')) throw new Error('Workflow events were not emitted');
if(events.at(-1).progress!==100) throw new Error('Final progress must be 100 percent');
const runtimeHints=await detectRuntimeCapabilities({navigatorRef:{deviceMemory:4,hardwareConcurrency:8,userAgent:'Android',onLine:false},storageRef:{estimate:async()=>({quota:1000,usage:250})}});
if(runtimeHints.platform!=='android'||runtimeHints.online!==false||runtimeHints.storage.usageBytes!==250) throw new Error('Runtime capability detection failed');
const phoneTier=classifyDevice({memoryGiB:4,logicalCores:8,platform:'android'});
if(phoneTier!==DEVICE_TIER.MOBILE_BASELINE) throw new Error('Conservative mobile tier classification failed');
const phoneBudget=getExecutionBudget({memoryGiB:4,logicalCores:8,platform:'android'});
if(phoneBudget.allowLocalModel||canRunLocalModel({budget:phoneBudget,modelInstalled:true,userOptIn:true,estimatedPeakMemoryGiB:0.5})) throw new Error('Baseline mobile device must not run a local LLM');
const workstationBudget=getExecutionBudget({memoryGiB:32,logicalCores:16,platform:'linux'});
if(!canRunLocalModel({budget:workstationBudget,modelInstalled:true,userOptIn:true,estimatedPeakMemoryGiB:1.5})) throw new Error('Explicitly enabled model should be allowed on a suitable workstation');
const persisted=[],fakeJournal={async createJob(job){persisted.push({kind:'job',...job});},async appendEvent(event){persisted.push({kind:'event',...event});},async updateJob(id,patch){persisted.push({kind:'update',id,...patch});}};
const durableEngine=createWorkflowEngine({journal:fakeJournal});
const durableRun=await durableEngine.run({id:'journal-smoke',name:'Journal smoke',input:'private-input',steps:[{id:'one',run:value=>value+'-processed'}]});
if(durableRun.result!=='private-input-processed') throw new Error('Journal-backed workflow result mismatch');
if(!persisted.some(item=>item.kind==='event'&&item.type==='job.completed')) throw new Error('Journal-backed workflow did not persist completion event');
if(persisted.some(item=>JSON.stringify(item).includes('private-input'))) throw new Error('Workflow journal must not persist raw task input');
const unknown=chooseExecutionLane({type:'unregistered.task'});
if(unknown.lane!==LANE.HUMAN||!unknown.requiresApproval) throw new Error('Unknown tasks must require human review');
let releaseStep;const waiting=new Promise(resolve=>{releaseStep=resolve;});const cancelEvents=[],cancellable=createWorkflowEngine({onEvent:event=>cancelEvents.push(event)});
const pending=cancellable.run({id:'cancel-smoke',input:0,steps:[{id:'wait',run:async(_value,{signal})=>new Promise((resolve,reject)=>{const onAbort=()=>reject(new Error('aborted'));signal.addEventListener('abort',onAbort,{once:true});waiting.then(resolve);})}]});
await Promise.resolve();if(!cancellable.cancel('cancel-smoke')) throw new Error('Active workflow could not be cancelled');releaseStep(1);
try{await pending;throw new Error('Cancelled workflow unexpectedly succeeded');}catch(error){if(error.message==='Cancelled workflow unexpectedly succeeded') throw error;}
if(!cancelEvents.some(event=>event.type==='job.cancelled')) throw new Error('Cancellation event was not emitted');
const pythonTests=spawnSync('python3',['-m','unittest','discover','-s',join(root,'server'),'-p','test_*.py'],{encoding:'utf8',cwd:root});
if(pythonTests.status!==0) throw new Error('MIV local API tests failed: '+pythonTests.stdout+'\\n'+pythonTests.stderr);
console.log('MIV checks PASS: files, JS syntax, JSON, service-worker API exclusion, claims workspace, deterministic routing, workflow execution, journal persistence, device policy, progress events and local API tests');

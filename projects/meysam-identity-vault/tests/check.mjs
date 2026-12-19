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
  'README.md','docs/DEVICE-BASELINE.md','docs/OPEN-SOURCE-ATLAS.md','docs/PHILOSOPHY.md','docs/ARCHITECTURE.md','docs/SECURITY.md',
  'docs/DATA-MODEL.md','docs/ROADMAP.md','docs/QA.md',
  'app/index.html','app/app.js','app/style.css','app/sw.js','app/manifest.webmanifest',
  'web-v2/index.html','web-v2/app.js','web-v2/style.css','web-v2/sw.js',
  'schemas/claim.schema.json','schemas/json-resume.schema.json','schemas/social-profile.schema.json','network/manifest.webmanifest','schemas/THIRD-PARTY-NOTICES.md','schemas/social-profile.schema.json',
  'docs/PROFESSIONAL-NETWORK.md','docs/SOCIAL-SOURCES.md','docs/NETWORK-IMPLEMENTATION-STATUS.md','docs/PROJECT-STATUS.md','docs/BACKUP-RESTORE.md',
  'network/index.html','network/network.js','network/network.css','network/manifest.webmanifest','network/icon.svg','miv-sw.js',
  'engine/social/directory.js','engine/social/directory.test.mjs','engine/social/relationships.js','engine/social/relationships.test.mjs','engine/social/indexeddb-network-store.js','engine/social/backup.js','engine/social/backup.test.mjs',
  'engine/README.md','engine/adapters/indexeddb-journal.js','engine/adapters/runtime-capabilities.js','engine/social/directory.js','engine/social/directory.test.mjs','engine/social/relationships.js','engine/social/relationships.test.mjs','engine/social/indexeddb-network-store.js','engine/social/backup.js','engine/social/backup.test.mjs','network/network.js','miv-sw.js','engine/core/device-policy.js','engine/core/task-router.js','engine/core/workflow-engine.js',
  'engine/ui/index.html','engine/ui/app.js','engine/ui/style.css'
];
const missing=must.filter(p=>!existsSync(join(root,p)));
if(missing.length) throw new Error('Missing required project files: '+missing.join(', '));

const jsFiles=[
  'app/app.js','app/sw.js','web-v2/app.js','web-v2/sw.js',
  'engine/adapters/indexeddb-journal.js','engine/adapters/runtime-capabilities.js','engine/core/device-policy.js','engine/core/task-router.js','engine/core/workflow-engine.js','engine/ui/app.js',
  'engine/social/directory.js','engine/social/directory.test.mjs','engine/social/relationships.js','engine/social/relationships.test.mjs','engine/social/indexeddb-network-store.js','engine/social/backup.js','engine/social/backup.test.mjs','network/network.js','miv-sw.js'
];
for(const f of jsFiles){
  const r=spawnSync(process.execPath,['--check',join(root,f)],{encoding:'utf8'});
  if(r.status!==0) throw new Error('Syntax error in '+f+': '+r.stderr);
}
for(const f of ['app/manifest.webmanifest','web-v2/manifest.webmanifest','schemas/claim.schema.json','schemas/json-resume.schema.json','schemas/social-profile.schema.json','network/manifest.webmanifest'])
  JSON.parse(readFileSync(join(root,f),'utf8'));

const sw=readFileSync(join(root,'app/sw.js'),'utf8');
if(!sw.includes("u.pathname.includes('/api/')")) throw new Error('Owner service worker must bypass API paths');
const networkSw=readFileSync(join(root,'miv-sw.js'),'utf8');
if(!networkSw.includes('STATIC_PATHS') || !networkSw.includes('/api/')) throw new Error('Network service worker must cache only static assets and bypass API paths');
const html=readFileSync(join(root,'app/index.html'),'utf8');
if(!html.includes('manifest.webmanifest')) throw new Error('Owner app manifest is not linked');

const privateRoute=chooseExecutionLane({type:'external.research',sensitive:true},{localModel:true,remoteModel:true});
if(privateRoute.lane!==LANE.LOCAL_MODEL) throw new Error('Sensitive task was not routed away from remote inference');
const events=[];
const engine=createWorkflowEngine({onEvent:event=>events.push(event)});
const run=await engine.run({id:'ci-smoke',name:'CI smoke',input:2,steps:[
  {id:'double',label:'Double',run:async value=>value*2},
  {id:'add',label:'Add one',run:async value=>value+1}
]});
if(run.result!==5 || run.progress!==100 || run.state!=='SUCCEEDED') throw new Error('Workflow result/state mismatch');
if(!events.some(event=>event.type==='step.completed') || !events.some(event=>event.type==='job.completed'))
  throw new Error('Workflow events were not emitted');
if(events.at(-1).progress!==100) throw new Error('Final progress must be 100 percent');

const runtimeHints=await detectRuntimeCapabilities({
  navigatorRef:{deviceMemory:4,hardwareConcurrency:8,userAgent:'Android',onLine:false},
  storageRef:{estimate:async()=>({quota:1000,usage:250})}
});
if(runtimeHints.platform!=='android' || runtimeHints.online!==false || runtimeHints.storage.usageBytes!==250)
  throw new Error('Runtime capability detection failed');

const phoneTier=classifyDevice({memoryGiB:4,logicalCores:8,platform:'android'});
if(phoneTier!==DEVICE_TIER.MOBILE_BASELINE) throw new Error('Conservative mobile tier classification failed');
const phoneBudget=getExecutionBudget({memoryGiB:4,logicalCores:8,platform:'android'});
if(phoneBudget.allowLocalModel || canRunLocalModel({budget:phoneBudget,modelInstalled:true,userOptIn:true,estimatedPeakMemoryGiB:0.5}))
  throw new Error('Baseline mobile device must not run a local LLM');
const workstationBudget=getExecutionBudget({memoryGiB:32,logicalCores:16,platform:'linux'});
if(!canRunLocalModel({budget:workstationBudget,modelInstalled:true,userOptIn:true,estimatedPeakMemoryGiB:1.5}))
  throw new Error('Explicitly enabled model should be allowed on a suitable workstation');

const persisted=[];
const fakeJournal={
  async createJob(job){persisted.push({kind:'job',...job});},
  async appendEvent(event){persisted.push({kind:'event',...event});},
  async updateJob(id,patch){persisted.push({kind:'update',id,...patch});}
};
const durableEngine=createWorkflowEngine({journal:fakeJournal});
const durableRun=await durableEngine.run({id:'journal-smoke',name:'Journal smoke',input:'private-input',steps:[
  {id:'one',run:value=>value+'-processed'}
]});
if(durableRun.result!=='private-input-processed') throw new Error('Journal-backed workflow result mismatch');
if(!persisted.some(item=>item.kind==='event' && item.type==='job.completed'))
  throw new Error('Journal-backed workflow did not persist completion event');
if(persisted.some(item=>JSON.stringify(item).includes('private-input')))
  throw new Error('Workflow journal must not persist raw task input');

const unknown=chooseExecutionLane({type:'unregistered.task'});
if(unknown.lane!==LANE.HUMAN || !unknown.requiresApproval)
  throw new Error('Unknown tasks must require human review');

let releaseStep;
const waiting=new Promise(resolve=>{releaseStep=resolve;});
const cancelEvents=[];
const cancellable=createWorkflowEngine({onEvent:event=>cancelEvents.push(event)});
const pending=cancellable.run({id:'cancel-smoke',input:0,steps:[
  {id:'wait',run:async(_value,{signal})=>new Promise((resolve,reject)=>{
    const onAbort=()=>reject(new Error('aborted'));
    signal.addEventListener('abort',onAbort,{once:true});
    waiting.then(resolve);
  })}
]});
await Promise.resolve();
if(!cancellable.cancel('cancel-smoke')) throw new Error('Active workflow could not be cancelled');
releaseStep(1);
try { await pending; throw new Error('Cancelled workflow unexpectedly succeeded'); }
catch(error) { if(error.message==='Cancelled workflow unexpectedly succeeded') throw error; }
if(!cancelEvents.some(event=>event.type==='job.cancelled'))
  throw new Error('Cancellation event was not emitted');


const directory = [
  { id: 'miv:person-001', handle: 'meysam.dev', displayName: 'Meysam', headline: 'Systems Engineer', skills: ['Embedded', 'AI'], visibility: 'public' },
  { id: 'miv:person-002', handle: 'private.user', displayName: 'Private User', visibility: 'private' }
];
if (searchProfiles(directory, 'miv:person-001')[0]?.handle !== 'meysam.dev') throw new Error('Exact MIV ID search failed');
if (searchProfiles(directory, '@meysam')[0]?.id !== 'miv:person-001') throw new Error('Handle search failed');
if (searchProfiles(directory, 'private.user').length !== 0) throw new Error('Private profile leaked into public directory');
const publicProjection = buildPublicDirectoryRecord({ ...directory[0], email: 'secret@example.invalid', phone: '+000000000' });
if ('email' in publicProjection || 'phone' in publicProjection) throw new Error('Private contact data leaked into public projection');
for (const testFile of ['engine/social/directory.test.mjs','engine/social/relationships.test.mjs','engine/social/backup.test.mjs']) {
  const socialTest = spawnSync(process.execPath, [join(root, testFile)], { encoding: 'utf8' });
  if (socialTest.status !== 0) throw new Error(testFile + ' failed: ' + socialTest.stderr);
}

console.log('MIV checks PASS: files, JS syntax, JSON, service-worker API exclusion, deterministic routing, workflow execution, journal persistence, device policy and progress events');

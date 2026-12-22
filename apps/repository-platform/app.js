const DB="ekta-repository-platform",VERSION=1,STORE="files",META="meta";
const $=id=>document.getElementById(id);let db,inventory=[],stacks=[],remote=null;
const fmt=n=>n<1024?n+" B":n<1048576?(n/1024).toFixed(1)+" KB":(n/1048576).toFixed(1)+" MB";
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function openDB(){return new Promise((resolve,reject)=>{const r=indexedDB.open(DB,VERSION);r.onupgradeneeded=()=>{const d=r.result;if(!d.objectStoreNames.contains(STORE))d.createObjectStore(STORE,{keyPath:"path"});if(!d.objectStoreNames.contains(META))d.createObjectStore(META,{keyPath:"key"});};r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});}
function tx(store,mode="readonly"){return db.transaction(store,mode).objectStore(store);}
function allFiles(){return new Promise((resolve,reject)=>{const r=tx(STORE).getAll();r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});}
function put(store,value){return new Promise((resolve,reject)=>{const r=tx(store,"readwrite").put(value);r.onsuccess=()=>resolve();r.onerror=()=>reject(r.error);});}
function getMeta(key){return new Promise(resolve=>{const r=tx(META).get(key);r.onsuccess=()=>resolve(r.result?.value);r.onerror=()=>resolve(null);});}
function log(s){$("importLog").textContent+=s+"\n";$("importLog").scrollTop=$("importLog").scrollHeight;}
function detectStacks(files){const names=new Set(files.map(x=>x.path.toLowerCase()));const rules=[
["python","Python","pyproject.toml","requirements.txt","setup.py"],["node","Node.js","package.json","pnpm-lock.yaml","yarn.lock"],["rust","Rust","cargo.toml"],["go","Go","go.mod"],["android","Android / Gradle","settings.gradle","settings.gradle.kts","build.gradle","build.gradle.kts"],["flutter","Flutter","pubspec.yaml"],["web","Web / PWA","manifest.webmanifest","vite.config.js","vite.config.ts"],["dotnet",".NET","*.csproj","*.sln"],["container","Containers","dockerfile","compose.yaml","docker-compose.yml"],["github-actions","GitHub Actions",".github/workflows"] ,["data","Data / Knowledge","*.json","*.yml","*.yaml"]];
return rules.map(([id,label,...markers])=>{const hits=files.filter(f=>markers.some(m=>m.startsWith("*")?f.path.toLowerCase().endsWith(m.slice(1)):f.path.toLowerCase().endsWith("/"+m)||f.path.toLowerCase()===m||f.path.toLowerCase().includes("/"+m+"/")));return {id,label,count:hits.length,examples:hits.slice(0,6).map(x=>x.path),status:hits.length?"DISCOVERED":"NOT_FOUND"};}).filter(x=>x.count);}
async function probeRuntime(){
 const status=$("runtimeStatus"),caps=$("runtimeCapabilities");
 try{
  const health=await fetch("/health",{headers:{Accept:"application/json"}});
  if(!health.ok)throw Error("HTTP "+health.status);
  const info=await health.json();
  if(info.runtime!=="ekta")throw Error("پاسخ متعلق به EKTA Runtime نیست");
  status.textContent="متصل · "+(info.version||"");
  try{
   const r=await fetch("/api/v1/ueil/capabilities",{headers:{Accept:"application/json"}});
   if(r.ok){const data=await r.json();const count=Array.isArray(data)?data.length:Array.isArray(data.items)?data.items.length:Array.isArray(data.capabilities)?data.capabilities.length:null;caps.textContent=count===null?"API قابلیت‌ها در دسترس است.":count+" قابلیت از رجیستری UEIL قابل مشاهده است.";}
   else caps.textContent="Runtime متصل است؛ رجیستری UEIL پاسخ نداد.";
  }catch{caps.textContent="Runtime متصل است؛ رجیستری UEIL فعلاً قابل دسترسی نیست.";}
 }catch(e){status.textContent="متصل نیست";caps.textContent="برای اتصال یکپارچه، اپ را از مسیر /platform/ در EKTA Runtime باز کن. اجرای استاتیک فقط حالت مستقل PWA را فراهم می‌کند.";}
}
async function refresh(){inventory=await allFiles();stacks=detectStacks(inventory);$("fileCount").textContent=inventory.length;$("stackCount").textContent=stacks.length;$("bytesCount").textContent=fmt(inventory.reduce((n,x)=>n+x.size,0));$("sourceCount").textContent=inventory.length?1:0;$("recent").textContent=inventory.length?("آخرین فضای واردشده: "+(await getMeta("root"))+" · "+inventory.length+" فایل"):"هنوز منبعی وارد نشده است.";
$("health").innerHTML="<div class='item'><span>پایگاه داده محلی</span><b>فعال</b></div><div class='item'><span>حالت آفلاین</span><b>آماده</b></div><div class='item'><span>اجرای کد واردشده</span><b>غیرفعال</b></div><div class='item'><span>همگام‌سازی نوشتنی</span><b>موجود نیست</b></div>";
$("stacksList").innerHTML=stacks.length?stacks.map(s=>"<article class='stack'><h3>"+esc(s.label)+" <span class='tag'>"+s.count+" نشانه</span></h3><span class='muted'>"+esc(s.status)+" · "+esc(s.id)+"</span><div>"+s.examples.map(e=>"<div class='item'><code>"+esc(e)+"</code></div>").join("")+"</div></article>").join(""):"<p>هنوز پشته‌ای کشف نشده؛ ابتدا سورس را وارد کن.</p>";}
async function readZip(file){
 if(typeof DecompressionStream==="undefined")throw Error("این مرورگر API فشرده‌گشایی امن ZIP را پشتیبانی نمی‌کند؛ ZIP را روی دسکتاپ استخراج و پوشه را وارد کن.");
 const bytes=new Uint8Array(await file.arrayBuffer()),view=new DataView(bytes.buffer);
 const u16=(p)=>view.getUint16(p,true),u32=(p)=>view.getUint32(p,true);
 let eocd=-1;for(let p=bytes.length-22;p>=Math.max(0,bytes.length-65557);p--){if(u32(p)===0x06054b50&&p+22+u16(p+20)===bytes.length){eocd=p;break;}}
 if(eocd<0)throw Error("ساختار ZIP معتبر نیست (EOCD پیدا نشد).");
 if(u16(eocd+4)!==0||u16(eocd+6)!==0||u16(eocd+8)!==u16(eocd+10))throw Error("ZIP چندبخشی پشتیبانی نمی‌شود.");
 const count=u16(eocd+10),centralSize=u32(eocd+12),centralOffset=u32(eocd+16);
 if(count===0xffff||centralSize===0xffffffff||centralOffset===0xffffffff)throw Error("ZIP64 در این نسخه پشتیبانی نمی‌شود.");
 if(count>100000||centralOffset+centralSize>eocd)throw Error("فهرست ZIP خارج از محدوده یا بیش از حد بزرگ است.");
 const decoder=new TextDecoder("utf-8",{fatal:false}),entries=[],seen=new Set();let p=centralOffset,total=0;
 for(let i=0;i<count;i++){
  if(p+46>bytes.length||u32(p)!==0x02014b50)throw Error("فهرست مرکزی ZIP خراب است.");
  const madeBy=bytes[p+5],flags=u16(p+8),method=u16(p+10),crc=u32(p+16),compressed=u32(p+20),uncompressed=u32(p+24),nameLen=u16(p+28),extraLen=u16(p+30),commentLen=u16(p+32),external=u32(p+38),local=u32(p+42);
  if(flags&0x41)throw Error("ZIP رمزگذاری‌شده پشتیبانی نمی‌شود.");
  if(method!==0&&method!==8)throw Error("روش فشرده‌سازی ZIP پشتیبانی نمی‌شود: "+method);
  if(compressed===0xffffffff||uncompressed===0xffffffff||local===0xffffffff)throw Error("ZIP64 پشتیبانی نمی‌شود.");
  const end=p+46+nameLen+extraLen+commentLen;if(end>bytes.length)throw Error("رکورد ZIP ناقص است.");
  const name=decoder.decode(bytes.slice(p+46,p+46+nameLen)).replace(/\\/g,"/");
  p=end;if(!name||name.endsWith("/"))continue;
  if(name.startsWith("/")||/^[a-zA-Z]:/.test(name)||name.split("/").some(part=>part===".."||part==="."||part==="")||name.includes(String.fromCharCode(0)))throw Error("مسیر ناامن در ZIP رد شد.");
  const unixMode=madeBy===3?(external>>>16)&0xf000:0;if(unixMode===0xa000)throw Error("لینک نمادین در ZIP مجاز نیست.");
  if(uncompressed>134217728)throw Error("فایل بزرگ‌تر از سقف 128 MiB است: "+name);
  total+=uncompressed;if(total>536870912)throw Error("حجم بازشده ZIP از سقف 512 MiB بیشتر است.");
  if((compressed===0&&uncompressed>0)||(compressed>0&&uncompressed/compressed>200))throw Error("نسبت فشرده‌سازی مشکوک است: "+name);
  if(local+30>centralOffset||u32(local)!==0x04034b50)throw Error("هدر فایل ZIP خراب است: "+name);
  const localFlags=u16(local+6),localMethod=u16(local+8),localNameLen=u16(local+26),localExtraLen=u16(local+28),localName=decoder.decode(bytes.slice(local+30,local+30+localNameLen)).replace(/\\/g,"/");
  if(localFlags!==flags||localMethod!==method||localName!==name)throw Error("هدر محلی و فهرست ZIP هم‌خوان نیست: "+name);
  const dataStart=local+30+localNameLen+localExtraLen,dataEnd=dataStart+compressed;if(dataEnd>centralOffset)throw Error("داده فایل خارج از محدوده است: "+name);
  let raw=bytes.slice(dataStart,dataEnd);
  if(method===8){const stream=new Blob([raw]).stream().pipeThrough(new DecompressionStream("deflate-raw"));raw=new Uint8Array(await new Response(stream).arrayBuffer());}
  if(raw.length!==uncompressed)throw Error("اندازه فایل پس از بازکردن سازگار نیست: "+name);
  if(crc32(raw)!==crc)throw Error("CRC فایل ZIP معتبر نیست: "+name);
  entries.push({path:name,name:name.split("/").pop(),size:raw.length,type:"application/octet-stream",lastModified:file.lastModified,blob:new Blob([raw])});
 }
 return entries;
}
function crc32(data){let crc=0xffffffff;for(const byte of data){crc^=byte;for(let k=0;k<8;k++)crc=(crc>>>1)^((crc&1)?0xedb88320:0);}return (crc^0xffffffff)>>>0;}
async function importEntries(entries,root){
 if(!entries.length)throw Error("هیچ فایل قابل واردسازی در منبع پیدا نشد.");
 $("importLog").textContent="";$("importProgress").textContent="در حال ورود "+entries.length+" فایل…";log("Source: "+root);
 let done=0,bytes=0;for(const entry of entries){try{await put(STORE,entry);done++;bytes+=entry.size;if(done%100===0){$("importProgress").textContent=done+" / "+entries.length+" · "+fmt(bytes);}}catch(e){log("ERROR "+entry.path+": "+e.message);$("importProgress").textContent="ذخیره‌سازی متوقف شد؛ احتمالاً سهمیه مرورگر پر شده است.";break;}}
 await put(META,{key:"root",value:root});await put(META,{key:"importedAt",value:new Date().toISOString()});log("Stored "+done+" files · "+fmt(bytes));$("importProgress").textContent="ورود تمام شد: "+done+" فایل · "+fmt(bytes);await refresh();
}
async function importZip(file){try{$("importProgress").textContent="در حال بررسی و بازکردن ZIP…";const entries=await readZip(file);await importEntries(entries,file.name);}catch(e){$("importProgress").textContent="ورود ZIP ناموفق: "+e.message;log("ZIP ERROR: "+e.message);}}
async function importFolder(files){if(!files.length)return;const root=(files[0].webkitRelativePath||files[0].name).split("/")[0];$("importLog").textContent="";$("importProgress").textContent="در حال ورود "+files.length+" فایل…";log("Root: "+root);
let done=0,bytes=0;for(const f of files){const rel=f.webkitRelativePath||f.name;const path=rel.includes("/")?rel.slice(rel.indexOf("/")+1):rel;if(!path)continue;try{await put(STORE,{path, name:f.name,size:f.size,type:f.type,lastModified:f.lastModified,blob:f});done++;bytes+=f.size;if(done%100===0){$("importProgress").textContent=done+" / "+files.length+" · "+fmt(bytes);}}catch(e){log("ERROR "+path+": "+e.message);$("importProgress").textContent="ذخیره‌سازی متوقف شد؛ احتمالاً سهمیه مرورگر پر شده است.";break;}}
await put(META,{key:"root",value:root});await put(META,{key:"importedAt",value:new Date().toISOString()});log("Stored "+done+" files · "+fmt(bytes));$("importProgress").textContent="ورود تمام شد: "+done+" فایل · "+fmt(bytes);await refresh();}
function tab(name){document.querySelectorAll("main>section").forEach(s=>s.classList.toggle("hidden",s.id!==name));document.querySelectorAll(".tab").forEach(b=>b.setAttribute("aria-selected",String(b.dataset.tab===name)));}
document.querySelectorAll(".tab").forEach(b=>b.addEventListener("click",()=>tab(b.dataset.tab)));document.querySelectorAll("[data-goto]").forEach(b=>b.addEventListener("click",()=>tab(b.dataset.goto)));
$("folderInput").addEventListener("change",e=>importFolder([...e.target.files]));
$("filesInput").addEventListener("change",e=>importFolder([...e.target.files]));
$("zipInput").addEventListener("change",e=>{const file=e.target.files?.[0];if(file)importZip(file);e.target.value="";});
$("connectRepo").addEventListener("click",async()=>{const repo=$("repoName").value.trim();if(!/^[\w.-]+\/[\w.-]+$/.test(repo)){ $("remoteResult").textContent="فرمت باید owner/repository باشد.";return;}$("remoteResult").textContent="در حال خواندن GitHub…";try{const r=await fetch("https://api.github.com/repos/"+repo);if(!r.ok)throw Error("GitHub HTTP "+r.status);const data=await r.json();const t=await fetch("https://api.github.com/repos/"+repo+"/git/trees/"+data.default_branch+"?recursive=1");if(!t.ok)throw Error("Tree HTTP "+t.status);const tree=await t.json();remote={repo,branch:data.default_branch,sha:tree.sha,files:tree.tree||[]};$("remoteResult").innerHTML="<b>"+esc(data.full_name)+"</b><div class='item'><span>شاخه</span><code>"+esc(data.default_branch)+"</code></div><div class='item'><span>تعداد مسیرها</span><b>"+remote.files.length+"</b></div><div class='item'><span>Commit tree</span><code>"+esc(tree.sha.slice(0,12))+"</code></div><p>اتصال خواندنی موفق؛ سورس دانلود یا اجرا نشده است.</p>";}catch(e){$("remoteResult").textContent="اتصال ناموفق: "+e.message+" · حالت محلی همچنان فعال است."; }});
window.addEventListener("online",()=>{$("network").textContent="آنلاین";});window.addEventListener("offline",()=>{$("network").textContent="آفلاین · داده محلی فعال";});
if("serviceWorker" in navigator)navigator.serviceWorker.register("./sw.js").catch(()=>{});
try{db=await openDB();$("network").textContent=navigator.onLine?"آنلاین":"آفلاین · داده محلی فعال";await refresh();await probeRuntime();}catch(e){$("health").textContent="خطای پایگاه داده: "+e.message;}

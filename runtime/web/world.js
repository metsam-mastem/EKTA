(()=>{"use strict";
const $=id=>document.getElementById(id),canvas=$("world-canvas"),ctx=canvas.getContext("2d");
const state={manifest:null,overview:null,taxonomy:null,graph:null,selected:"nexus",player:{x:4,y:4},zoom:1,offset:{x:0,y:0},keys:new Set(),lastMove:0,toastTimer:null,missions:new Set(JSON.parse(localStorage.getItem("ekta-world-missions")||"[]")),dpr:1,kaiState:"idle"};
const colors={hub:"#347a72",library:"#547a88",engineering:"#7a728f",lab:"#397d83",observatory:"#566f9d",graph:"#4b7f76",hall:"#98764d",studio:"#8c6385",agents:"#547f89",factory:"#7a8053",archive:"#82735b",creative:"#98705f"};
const statusFa={implemented:"متصل به قابلیت موجود",partial:"اتصال محدود",proposed:"در حال طراحی"};
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
function kaiSet(mode,message){
 state.kaiState=mode;
 const labels={idle:"آماده کاوش",thinking:"در حال بررسی",researching:"در حال جست‌وجوی دانش",guide:"راهنمای منطقه",blocked:"نیازمند قابلیت بیشتر"};
 const avatar=$("kai-avatar");if(avatar)avatar.dataset.state=mode;
 const label=$("kai-state");if(label)label.textContent="حالت: "+(labels[mode]||labels.idle);
 const msg=$("kai-message");if(msg&&message)msg.textContent=message;
}
function kaiGuide(){
 const r=state.manifest?.regions.find(x=>x.id===state.selected);if(!r)return;
 const status=statusFa[r.status]||r.status;
 const hint=r.status==="proposed"?"این منطقه هنوز پیشنهادی است؛ می‌توانیم مستندات و نیازمندی‌هایش را طراحی کنیم، اما قابلیت اجرایی آن را فعال فرض نمی‌کنیم.":r.id==="electronics"?"این منطقه به آزمایشگاه Embedded متصل است؛ برای قطعات و بردها از EID و HES استفاده کن.":r.id==="graph"?"اینجا گراف روابط دانش قرار دارد؛ می‌توانی پیوند مفاهیم و اسناد را از API گراف بررسی کنی.":r.id==="library"?"از جست‌وجوی Atlas برای پیدا کردن مفاهیم canonical، اسناد و taxonomy استفاده کن.":r.id==="agents"?"ناحیه ایجنت‌ها فعلاً برای مشاهده معماری و برنامه‌ریزی است؛ اجرای خودکار عامل‌ها هنوز فعال نیست.":"این منطقه بخشی از نقشه EKTA است. وضعیت آن: "+status+"؛ برای ورود از دکمه منطقه استفاده کن.";
 kaiSet("guide",r.fa+" — "+hint);
}
async function kaiAsk(query){
 const q=String(query||"").trim();if(!q)return;
 kaiSet("thinking","دارم درخواستت را بررسی می‌کنم…");
 const results=$("kai-results");results.hidden=true;results.replaceChildren();
 const normalized=q.toLowerCase();
 if(/راهنما|کجا|منطقه|این بخش|این قسمت/.test(q)){kaiGuide();return}
 if(/ایجنت|agent|خودکار|اتوماسیون/.test(normalized)){
  kaiSet("blocked","می‌توانم معماری، نقش‌ها و یک برنامه قابل بازبینی برای ایجنت‌ها آماده کنم؛ اما در این نسخه اجرای واقعی Agent Orchestrator فعال نیست. سیاست فعلی PLAN ONLY است.");
  return;
 }
 try{
  kaiSet("researching","در حال جست‌وجو در نمایه واقعی EKTA…");
  const data=await getJSON("/api/v1/search?q="+encodeURIComponent(q)+"&limit=6");
  const items=data.results||[];
  if(!items.length){kaiSet("idle","در نمایه فعلی نتیجه‌ای پیدا نکردم. می‌توانی عبارت را کوتاه‌تر یا با شناسه/کلیدواژه انگلیسی امتحان کنی.");return}
  results.hidden=false;
  results.innerHTML=items.map(item=>'<a class="kai-result" href="'+(item.kind==="concept"?"/api/v1/concepts/":"/api/v1/documents/")+encodeURIComponent(item.id)+'" target="_blank" rel="noopener"><b>'+escapeHTML(item.title||item.id)+'</b><small>'+escapeHTML(item.id||"")+" · "+escapeHTML(item.kind||"")+'</small></a>').join("");
  kaiSet("idle",items.length+" نتیجه از نمایه EKTA پیدا شد. عنوان‌ها و شناسه‌ها را باز کن تا رکورد اصلی را ببینی.");
 }catch(error){kaiSet("blocked","اتصال به جست‌وجوی EKTA برقرار نشد: "+error.message)}
}
function toast(message){const el=$("toast");el.textContent=message;el.classList.add("show");clearTimeout(state.toastTimer);state.toastTimer=setTimeout(()=>el.classList.remove("show"),1900)}
async function getJSON(path){const r=await fetch(path,{headers:{Accept:"application/json"}});if(!r.ok)throw new Error(path+" · "+r.status);return r.json()}
async function boot(){
 try{
  const [manifest,overview,taxonomy,graph,worldState]=await Promise.all([getJSON("/api/v1/world/manifest"),getJSON("/api/v1/overview"),getJSON("/api/v1/taxonomy"),getJSON("/api/v1/graph"),getJSON("/api/v1/world/state")]);
  state.manifest=manifest;state.overview=overview;state.taxonomy=taxonomy;state.graph=graph;state.worldState=worldState;
  $("runtime-dot").classList.add("online");$("runtime-label").textContent="متصل به EKTA Runtime";$("api-state").textContent="متصل";$("sync-label").textContent="داده زنده";
  $("stat-concepts").textContent=overview.concept_count??"—";$("stat-documents").textContent=overview.document_count??"—";$("stat-territories").textContent=overview.territory_count??"—";$("stat-edges").textContent=graph.summary?.edge_count??"—";
  $("region-count").textContent=manifest.regions.length;$("map-state").textContent="LIVE";renderSystems(worldState.systems);selectArea(state.selected);resize();requestAnimationFrame(frame);
 }catch(error){$("runtime-label").textContent="حالت آفلاین / اتصال ناموفق";$("api-state").textContent="قطع";$("map-state").textContent="OFFLINE";toast("داده زنده در دسترس نیست؛ نقشه محلی بارگذاری نشد.");console.error(error)}
}
function renderSystems(systems){
 const host=$("system-grid");host.replaceChildren();
 const labels={atlas:"دانشنامه",graph:"گراف دانش",electronics:"پرونده‌های سخت‌افزار",embedded:"آزمایشگاه تعبیه‌شده",archive:"آرشیو اسناد"};
 systems.forEach(system=>{
  const row=document.createElement("div");row.className="system-row";
  const dot=document.createElement("i");dot.className="system-dot "+(system.status==="ready"?"ready":"degraded");
  const name=document.createElement("span");name.textContent=labels[system.id]||system.label;
  const metric=document.createElement("b");metric.textContent=Object.entries(system.metrics||{}).map(([k,v])=>v+" "+({concepts:"مفهوم",documents:"سند",territories:"قلمرو",nodes:"گره",edges:"پیوند",cases:"پرونده",boards:"برد",experiments:"آزمایش"})[k]||k).join(" · ")||"بدون داده";
  row.append(dot,name,metric);host.append(row);
 });
}
function iso(x,y,z=0){const t=state.manifest.tile;return{x:(x-y)*t.width/2,y:(x+y)*t.height/2-z}}
function center(){const p=iso(4.5,4.2);return{x:canvas.clientWidth/2-p.x*state.zoom,y:canvas.clientHeight/2-p.y*state.zoom+15}}
function resize(){const rect=canvas.getBoundingClientRect();state.dpr=Math.min(window.devicePixelRatio||1,2);canvas.width=Math.max(1,Math.floor(rect.width*state.dpr));canvas.height=Math.max(1,Math.floor(rect.height*state.dpr));ctx.setTransform(state.dpr,0,0,state.dpr,0,0)}
function polygon(points,fill,stroke){ctx.beginPath();points.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.closePath();ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=1;ctx.stroke()}}
function diamond(x,y,w,h,fill,stroke){polygon([{x:x,y:y-h/2},{x:x+w/2,y:y},{x:x,y:y+h/2},{x:x-w/2,y:y}],fill,stroke)}
function roundRect(x,y,w,h,r,fill,stroke){ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.stroke()}}
function worldPoint(x,y,z=0){const p=iso(x,y,z),c=center();return{x:p.x*state.zoom+c.x+state.offset.x,y:p.y*state.zoom+c.y+state.offset.y}}
function drawTile(x,y,kind){const p=worldPoint(x,y);const w=state.manifest.tile.width*state.zoom,h=state.manifest.tile.height*state.zoom;const tint=(x+y)%2?"#28443e":"#2d4a40";diamond(p.x,p.y,w,h,tint,"#42665a");if(kind==="water")diamond(p.x,p.y,w*.94,h*.9,"#244c5a","#376575");}
function drawWorld(){const m=state.manifest;for(let y=0;y<m.world.rows;y++)for(let x=0;x<m.world.columns;x++){drawTile(x,y,(x<1||y<0)?"water":"land")}
 // riverside rim and paths
 m.paths.forEach(([a,b])=>{const A=m.regions.find(r=>r.id===a),B=m.regions.find(r=>r.id===b);if(!A||!B)return;const p=worldPoint(A.x,A.y),q=worldPoint(B.x,B.y);ctx.beginPath();ctx.moveTo(p.x,p.y+5*state.zoom);ctx.lineTo(q.x,q.y+5*state.zoom);ctx.strokeStyle="#b59c6c";ctx.globalAlpha=.26;ctx.lineWidth=5*state.zoom;ctx.setLineDash([5*state.zoom,5*state.zoom]);ctx.stroke();ctx.setLineDash([]);ctx.globalAlpha=1});
 // small trees
 for(let y=0;y<m.world.rows;y++)for(let x=0;x<m.world.columns;x++)if((x*7+y*11)%9===2&&!m.regions.some(r=>Math.abs(r.x-x)<1&&Math.abs(r.y-y)<1)){const p=worldPoint(x,y);drawTree(p.x-15*state.zoom,p.y-7*state.zoom)}
 m.regions.slice().sort((a,b)=>(a.x+a.y)-(b.x+b.y)).forEach(drawBuilding);
 drawPlayer();
}
function drawTree(x,y){const s=state.zoom;polygon([{x:x-5*s,y:y},{x:x,y:y-18*s},{x:x+6*s,y:y}], "#604c38");diamond(x,y-17*s,23*s,18*s,"#3e795f","#5d9b70");diamond(x-5*s,y-24*s,16*s,13*s,"#4d8b67")}
function drawBuilding(r){const p=worldPoint(r.x,r.y),s=state.zoom,w=43*s,h=23*s,selected=r.id===state.selected,c=colors[r.kind]||"#527c78";
 diamond(p.x,p.y+5*s,74*s,37*s,selected?"#597f72":"#38594f",selected?"#c5edc7":"#55756a");
 // building side and roof, isometric pixel blocks
 polygon([{x:p.x-20*s,y:p.y-7*s},{x:p.x,y:p.y-18*s},{x:p.x+20*s,y:p.y-7*s},{x:p.x+20*s,y:p.y+19*s},{x:p.x,y:p.y+30*s},{x:p.x-20*s,y:p.y+19*s}], "#263d45","#6a8a86");
 polygon([{x:p.x-20*s,y:p.y-7*s},{x:p.x,y:p.y-19*s},{x:p.x,y:p.y+7*s},{x:p.x-20*s,y:p.y+19*s}], c);
 polygon([{x:p.x,y:p.y-19*s},{x:p.x+20*s,y:p.y-7*s},{x:p.x+20*s,y:p.y+19*s},{x:p.x,y:p.y+7*s}], shade(c,-24));
 polygon([{x:p.x-25*s,y:p.y-19*s},{x:p.x,y:p.y-34*s},{x:p.x+25*s,y:p.y-19*s},{x:p.x,y:p.y-4*s}], shade(c,22),"#9bbab0");
 // windows
 for(let i=0;i<2;i++){const wx=p.x+(-12+i*12)*s;roundRect(wx-2*s,p.y+1*s,5*s,8*s,1*s,"#d4dca3")}
 roundRect(p.x-4*s,p.y+10*s,8*s,12*s,1*s,"#17252b");
 // label
 ctx.font="bold "+(10*s)+"px system-ui";ctx.textAlign="center";ctx.textBaseline="middle";roundRect(p.x-48*s,p.y-56*s,96*s,19*s,5*s,selected?"#d4f4e8":"#15262b",selected?"#8bdcc1":"#3e5b61");ctx.fillStyle=selected?"#17332d":"#dce9e7";ctx.fillText(r.fa,p.x,p.y-46*s);
 ctx.font=(12*s)+"px system-ui";ctx.fillStyle="#efffef";ctx.fillText(r.glyph,p.x,p.y-15*s);
 if(r.status==="proposed"){ctx.fillStyle="#e4bd70";ctx.fillRect(p.x+18*s,p.y-31*s,5*s,5*s)}
}
function shade(hex,amt){const n=parseInt(hex.slice(1),16),r=clamp((n>>16)+amt,0,255),g=clamp(((n>>8)&255)+amt,0,255),b=clamp((n&255)+amt,0,255);return"#"+(1<<24|r<<16|g<<8|b).toString(16).slice(1)}
function drawPlayer(){const p=worldPoint(state.player.x,state.player.y,0),s=state.zoom;ctx.fillStyle="#0007";ctx.beginPath();ctx.ellipse(p.x,p.y+9*s,11*s,5*s,0,0,Math.PI*2);ctx.fill(); // robot backpack
 roundRect(p.x-10*s,p.y-18*s,7*s,13*s,2*s,"#4e8b88","#a6e2cf");roundRect(p.x-6*s,p.y-29*s,13*s,13*s,2*s,"#d7c6a2","#fff0c8");roundRect(p.x-5*s,p.y-26*s,11*s,7*s,2*s,"#345f66");ctx.fillStyle="#a5f2d5";ctx.fillRect(p.x-2*s,p.y-24*s,2*s,2*s);ctx.fillRect(p.x+3*s,p.y-24*s,2*s,2*s);roundRect(p.x-8*s,p.y-16*s,16*s,12*s,3*s,"#547f8c","#a7d6d2");ctx.fillStyle="#e8c27d";ctx.fillRect(p.x-6*s,p.y-4*s,4*s,7*s);ctx.fillRect(p.x+2*s,p.y-4*s,4*s,7*s)}
function frame(){if(!state.manifest)return;const now=performance.now();if(now-state.lastMove>115){let dx=0,dy=0;if(state.keys.has("ArrowUp")||state.keys.has("w")){dx-=1;dy-=1}else if(state.keys.has("ArrowDown")||state.keys.has("s")){dx+=1;dy+=1}else if(state.keys.has("ArrowLeft")||state.keys.has("a")){dx-=1;dy+=1}else if(state.keys.has("ArrowRight")||state.keys.has("d")){dx+=1;dy-=1}if(dx||dy){state.player.x=clamp(state.player.x+dx,0,state.manifest.world.columns-1);state.player.y=clamp(state.player.y+dy,0,state.manifest.world.rows-1);state.lastMove=now;checkNearby()}}
 ctx.clearRect(0,0,canvas.clientWidth,canvas.clientHeight);drawWorld();requestAnimationFrame(frame)}
function checkNearby(){const r=nearestArea();if(r&&Math.abs(r.x-state.player.x)+Math.abs(r.y-state.player.y)<=1){selectArea(r.id,false)}}
function nearestArea(){return state.manifest.regions.reduce((best,r)=>{const d=Math.abs(r.x-state.player.x)+Math.abs(r.y-state.player.y);return !best||d<best.d?{...r,d}:best},null)}
function selectArea(id,announce=true){const r=state.manifest.regions.find(x=>x.id===id);if(!r)return;state.selected=id;$("area-title").textContent=r.name;$("area-description").textContent=r.summary;$("area-status").textContent=statusFa[r.status]||r.status;$("area-status").className="status-pill "+(r.status==="proposed"?"proposed":"");$("enter-area").textContent=r.status==="proposed"?"مشاهده طرح منطقه ↗":"ورود به منطقه ↗";document.querySelectorAll("[data-mission]").forEach(el=>{el.checked=state.missions.has(el.dataset.mission)});$("mission-count").textContent=state.missions.size+" / 3";if(announce)toast("منطقه انتخاب شد: "+r.fa);kaiSet("guide","منطقه "+r.fa+" انتخاب شد. برای شناخت قابلیت‌ها و وضعیت آن، راهنمای منطقه را بزن.");if(state.manifest)drawWorld()}
function interact(){const r=state.manifest.regions.find(x=>x.id===state.selected);if(!r)return;if(r.status==="proposed"){toast("این منطقه در نقشه است؛ قابلیت آن هنوز پیاده‌سازی نشده است.");return}if(r.id==="electronics"){location.href="/embedded";return}if(r.id==="archive"||r.id==="factory"||r.id==="studio"||r.id==="observatory"||r.id==="decision"||r.id==="agents"){location.href=r.route;return}if(r.id==="graph"){$("search-drawer").hidden=false;$("world-search-query").value="graph";$("world-search-form").requestSubmit();return}location.href=r.route}
function canvasPosition(event){const rect=canvas.getBoundingClientRect();return{x:event.clientX-rect.left,y:event.clientY-rect.top}}
function hitTest(pos){let best=null;for(const r of state.manifest.regions){const p=worldPoint(r.x,r.y);const d=Math.hypot(pos.x-p.x,pos.y-(p.y-5*state.zoom));if(d<55*state.zoom&&(!best||d<best.d))best={id:r.id,d}}return best}
canvas.addEventListener("pointerdown",e=>{const hit=hitTest(canvasPosition(e));if(hit){const r=state.manifest.regions.find(x=>x.id===hit.id);state.player.x=r.x;state.player.y=r.y;selectArea(r.id)}});
window.addEventListener("keydown",e=>{const key=e.key.toLowerCase();const active=document.activeElement;const typing=active&&(["INPUT","TEXTAREA","SELECT"].includes(active.tagName)||active.isContentEditable);if(!typing&&["arrowup","arrowdown","arrowleft","arrowright","w","a","s","d"].includes(key)){e.preventDefault();state.keys.add(key)}if(!typing&&key==="e")interact();if(key==="escape")$("search-drawer").hidden=true});
window.addEventListener("keyup",e=>state.keys.delete(e.key.toLowerCase()));window.addEventListener("blur",()=>state.keys.clear());
$("kai-guide").addEventListener("click",kaiGuide);$("kai-form").addEventListener("submit",e=>{e.preventDefault();const input=$("kai-input");kaiAsk(input.value);input.value="";});$("enter-area").addEventListener("click",interact);$("search-area").addEventListener("click",()=>{$("search-drawer").hidden=false;$("world-search-query").focus()});$("close-search").addEventListener("click",()=>$("search-drawer").hidden=true);
$("world-search-form").addEventListener("submit",async e=>{e.preventDefault();const q=$("world-search-query").value.trim();if(!q)return;const out=$("search-results");out.textContent="در حال جست‌وجو…";try{const data=await getJSON("/api/v1/search?q="+encodeURIComponent(q)+"&limit=8");if(!data.results?.length){out.textContent="نتیجه‌ای در نمایه فعلی پیدا نشد.";return}out.innerHTML=data.results.map(item=>'<article class="result-item"><b>'+escapeHTML(item.title||item.id)+'</b><small>'+escapeHTML(item.id||"")+" · "+escapeHTML(item.kind||"")+'</small><small>'+escapeHTML(item.excerpt||item.summary||"")+'</small><a href="'+(item.kind==="concept"?"/api/v1/concepts/":"/api/v1/documents/")+encodeURIComponent(item.id)+'" target="_blank" rel="noopener">مشاهده رکورد API ↗</a></article>').join("")}catch(err){out.textContent="خطا در جست‌وجو: "+err.message}});
function escapeHTML(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
document.querySelectorAll("[data-mission]").forEach(el=>{el.checked=state.missions.has(el.dataset.mission);el.addEventListener("change",()=>{if(el.checked){state.missions.add(el.dataset.mission);const r=state.manifest.regions.find(x=>x.id===el.dataset.mission);if(r){state.player.x=r.x;state.player.y=r.y;selectArea(r.id)}toast("ماموریت کاوش ثبت شد.")}else state.missions.delete(el.dataset.mission);localStorage.setItem("ekta-world-missions",JSON.stringify([...state.missions]));$("mission-count").textContent=state.missions.size+" / 3"})});
$("zoom-in").addEventListener("click",()=>{state.zoom=clamp(state.zoom*1.12,.65,1.65)});$("zoom-out").addEventListener("click",()=>{state.zoom=clamp(state.zoom/1.12,.65,1.65)});$("reset-view").addEventListener("click",()=>{state.zoom=1;state.offset={x:0,y:0};state.player={...state.manifest.spawn}});
$("help-button").addEventListener("click",()=>toast("حرکت: WASD یا کلیدهای جهت‌دار · انتخاب: لمس/کلیک · تعامل: E"));
window.addEventListener("resize",resize);
boot();
})();
(function(){
"use strict";
var API="https://api.github.com";
var STORAGE_KEY="ekta.workbench.repositories.v1";
var DEFAULT_REPO={id:"metsam-mastem/EKTA",owner:"metsam-mastem",name:"EKTA",full_name:"metsam-mastem/EKTA",html_url:"https://github.com/metsam-mastem/EKTA",description:"Engineering Knowledge & Techniques Atlas",default_branch:"main",private:false};
var repositories=loadSaved();
var activeId=DEFAULT_REPO.id;
var activeMeta=null;
var treeItems=[];
var selectedPath="";
var $=function(id){return document.getElementById(id);};
function loadSaved(){try{var parsed=JSON.parse(localStorage.getItem(STORAGE_KEY)||"[]");return [DEFAULT_REPO].concat(parsed.filter(function(r){return r&&r.full_name&&r.full_name!==DEFAULT_REPO.full_name;}));}catch(e){return [DEFAULT_REPO];}}
function saveSaved(){try{localStorage.setItem(STORAGE_KEY,JSON.stringify(repositories.filter(function(r){return r.full_name!==DEFAULT_REPO.full_name;})));}catch(e){}}
function escapeText(value){return String(value==null?"":value);}
function setText(id,value){$(id).textContent=escapeText(value);}
function apiHeaders(){return {"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"};}
function repoFromUrl(raw){
  var value=String(raw||"").trim();
  var match=value.match(/^(?:https?:\/\/)?(?:www\.)?github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+?)(?:\.git)?\/?$/i);
  if(!match) throw new Error("لطفاً آدرس عمومی معتبر GitHub را وارد کن؛ نمونه: https://github.com/owner/repository");
  return {owner:match[1],name:match[2],full_name:match[1]+"/"+match[2]};
}
async function githubGet(path){
  var response=await fetch(API+path,{headers:apiHeaders()});
  if(!response.ok){
    var message="GitHub API: "+response.status;
    try{var body=await response.json();if(body.message)message=body.message;}catch(e){}
    throw new Error(message);
  }
  return response.json();
}
function renderRepoList(){
  var host=$("repo-list");host.textContent="";
  repositories.forEach(function(repo){
    var button=document.createElement("button");button.className="repo-entry"+(repo.full_name===activeId?" active":"");button.type="button";
    var dot=document.createElement("span");dot.className="repo-dot";
    var title=document.createElement("span");title.textContent=repo.name;
    var owner=document.createElement("span");owner.className="repo-owner";owner.textContent=repo.owner;
    button.append(dot,title,owner);button.addEventListener("click",function(){selectRepository(repo.full_name);});host.appendChild(button);
  });
  setText("repository-count",repositories.length);
}
function showError(message){$("connect-error").textContent=message;}
function showTree(items){
  treeItems=items.filter(function(item){return item.type==="blob"||item.type==="tree";});
  renderTree();
}
function renderTree(){
  var host=$("file-tree");host.textContent="";
  var filter=$("file-filter").value.trim().toLowerCase();
  var visible=treeItems.filter(function(item){return !filter||item.path.toLowerCase().includes(filter);}).slice(0,500);
  if(!visible.length){var empty=document.createElement("div");empty.className="empty-state";empty.textContent="فایلی مطابق جست‌وجو پیدا نشد.";host.appendChild(empty);return;}
  visible.forEach(function(item){
    var button=document.createElement("button");button.type="button";button.className="tree-row "+(item.type==="tree"?"directory":"file")+(item.path===selectedPath?" active":"");
    var icon=document.createElement("span");icon.className="tree-icon "+(item.type==="tree"?"tree-dir":"");icon.textContent=item.type==="tree"?"▸":"◇";
    var path=document.createElement("span");path.className="tree-path";path.textContent=item.path;
    button.append(icon,path);
    if(item.type==="blob")button.addEventListener("click",function(){openFile(item);});
    else button.addEventListener("click",function(){var input=$("file-filter");input.value=item.path+"/";renderTree();});
    host.appendChild(button);
  });
  if(treeItems.length>500){var note=document.createElement("div");note.className="empty-state";note.textContent="نمایش به ۵۰۰ مورد محدود شده است؛ برای یافتن فایل از فیلتر استفاده کن.";host.appendChild(note);}
}
async function loadRepository(repo){
  setText("active-repo-name",repo.full_name);setText("active-repo-description",repo.description||"بدون توضیحات");
  setText("repo-branch","⎇ "+(repo.default_branch||"default"));
  setText("repo-language",repo.language||"Public GitHub");
  setText("repo-updated",repo.updated_at?"به‌روزرسانی: "+new Date(repo.updated_at).toLocaleDateString():"اتصال به API عمومی");
  $("open-repo-github").href=repo.html_url||("https://github.com/"+repo.full_name);
  $("file-tree").textContent="در حال دریافت ساختار مخزن…";
  $("file-preview").textContent="";
  var welcome=document.createElement("div");welcome.className="preview-welcome";welcome.textContent="یک فایل را از فهرست انتخاب کن."; $("file-preview").appendChild(welcome);
  try{
    var meta=await githubGet("/repos/"+encodeURIComponent(repo.owner)+"/"+encodeURIComponent(repo.name));
    activeMeta=meta;
    repo.description=meta.description||"";repo.default_branch=meta.default_branch;repo.html_url=meta.html_url;repo.language=meta.language;repo.updated_at=meta.updated_at;
    saveSaved();renderRepoList();
    setText("active-repo-description",meta.description||"بدون توضیحات");
    setText("repo-branch","⎇ "+meta.default_branch);
    setText("repo-language",meta.language||"زبان اصلی مشخص نشده");
    setText("repo-updated","آخرین تغییر: "+new Date(meta.updated_at).toLocaleDateString());
    var tree=await githubGet("/repos/"+encodeURIComponent(repo.owner)+"/"+encodeURIComponent(repo.name)+"/git/trees/"+encodeURIComponent(meta.default_branch)+"?recursive=1");
    showTree(tree.tree||[]);
    if(tree.truncated){var warning=document.createElement("div");warning.className="empty-state";warning.textContent="درخت مخزن بزرگ است؛ GitHub بخشی از نتایج را کوتاه کرده است."; $("file-tree").appendChild(warning);}
  }catch(error){
    $("file-tree").textContent="";
    var message=document.createElement("div");message.className="empty-state";message.textContent="اتصال ناموفق: "+error.message;$("file-tree").appendChild(message);
  }
}
async function openFile(item){
  if(item.size&&item.size>300000){setText("preview-title",item.path);$("file-preview").textContent="این فایل برای نمایش مستقیم بزرگ است. آن را در GitHub باز کن.";return;}
  selectedPath=item.path;renderTree();setText("preview-title",item.path);setText("preview-kind","READ ONLY");
  $("file-preview").textContent="در حال بارگذاری فایل…";
  try{
    var meta=await githubGet("/repos/"+encodeURIComponent(activeMeta.owner.login)+"/"+encodeURIComponent(activeMeta.name)+"/contents/"+item.path.split("/").map(encodeURIComponent).join("/")+"?ref="+encodeURIComponent(activeMeta.default_branch));
    if(meta.encoding!=="base64"||!meta.content)throw new Error("این فایل متنی قابل نمایش نیست.");
    var binary=atob(meta.content.replace(/\s/g,""));var bytes=new Uint8Array(binary.length);
    for(var i=0;i<binary.length;i++)bytes[i]=binary.charCodeAt(i);
    var content=new TextDecoder("utf-8",{fatal:false}).decode(bytes);
    var pre=document.createElement("pre");pre.textContent=content;
    $("file-preview").textContent="";$("file-preview").appendChild(pre);
  }catch(error){$("file-preview").textContent="خطا در خواندن فایل: "+error.message;}
}
async function selectRepository(fullName){
  var repo=repositories.find(function(item){return item.full_name===fullName;});if(!repo)return;
  activeId=fullName;selectedPath="";$("file-filter").value="";renderRepoList();await loadRepository(repo);
}
async function connectRepository(){
  showError("");
  try{
    var parsed=repoFromUrl($("repo-url").value);
    if(repositories.some(function(r){return r.full_name.toLowerCase()===parsed.full_name.toLowerCase();})){
      $("add-dialog").close();await selectRepository(parsed.full_name);return;
    }
    var meta=await githubGet("/repos/"+encodeURIComponent(parsed.owner)+"/"+encodeURIComponent(parsed.name));
    if(meta.private)throw new Error("این نسخه فقط مخازن عمومی را پشتیبانی می‌کند.");
    var repo={id:meta.full_name,owner:meta.owner.login,name:meta.name,full_name:meta.full_name,html_url:meta.html_url,description:meta.description||"",default_branch:meta.default_branch,language:meta.language,updated_at:meta.updated_at,private:false};
    repositories.push(repo);saveSaved();renderRepoList();$("add-dialog").close();$("repo-url").value="";await selectRepository(repo.full_name);
  }catch(error){showError(error.message||"اتصال مخزن ناموفق بود.");}
}
async function loadRuntime(){
  try{
    var health=await fetch("/health").then(function(r){if(!r.ok)throw new Error("offline");return r.json();});
    $("runtime-status").textContent="Runtime متصل";$("runtime-status").previousElementSibling.classList.add("ready");
    setText("runtime-value","ONLINE");setText("runtime-version","EKTA Runtime "+health.version);
    var overview=await fetch("/api/v1/overview").then(function(r){if(!r.ok)throw new Error("overview");return r.json();});
    setText("concept-count",overview.concept_count);setText("document-count",overview.document_count);
  }catch(error){$("runtime-status").textContent="Runtime در دسترس نیست";setText("runtime-value","OFFLINE");setText("runtime-version","این صفحه از فایل‌های وب بارگذاری شده است");}
}
function openDialog(){$("add-dialog").showModal();$("repo-url").focus();}
$("open-add").addEventListener("click",openDialog);$("add-repo-shortcut").addEventListener("click",openDialog);
$("cancel-add").addEventListener("click",function(){$("add-dialog").close();});
$("connect-repo").addEventListener("click",connectRepository);
$("repo-url").addEventListener("keydown",function(event){if(event.key==="Enter"){event.preventDefault();connectRepository();}});
$("refresh-repo").addEventListener("click",function(){selectRepository(activeId);});
$("file-filter").addEventListener("input",renderTree);
renderRepoList();loadRuntime();selectRepository(activeId);
})();
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");

const elements = new Map();
function element(id) {
  if (!elements.has(id)) elements.set(id, {
    id, textContent: "", onclick: null, dataset: {},
    listeners: {}, classList: { add(){}, remove(){}, contains(){return false;} },
    addEventListener(type, fn){ (this.listeners[type] ||= []).push(fn); },
    setPointerCapture(){},
    getContext(){ return context; }
  });
  return elements.get(id);
}
const context = {
  fillStyle: "", font: "", imageSmoothingEnabled: false,
  fillRect(){}, fillText(){}, save(){}, restore(){}, translate(){}
};
const callbacks = [];
const store = new Map();
class AudioContextStub {
  constructor(){ this.currentTime=0; this.state="running"; this.destination={}; }
  resume(){ this.state="running"; }
  createOscillator(){ return {frequency:{value:0},connect(){},start(){},stop(){},type:"square"}; }
  createGain(){ return {gain:{setValueAtTime(){},exponentialRampToValueAtTime(){}},connect(){}}; }
}
const listeners = {};
const sandbox = {
  console, Math, Set, Map, JSON, Number, String, Object, Array,
  document: {
    getElementById: element,
    querySelectorAll(){ return []; }
  },
  window: {
    AudioContext: AudioContextStub,
    addEventListener(type, fn){ (listeners[type] ||= []).push(fn); }
  },
  navigator: { getGamepads(){ return []; } },
  localStorage: {
    getItem(k){ return store.has(k) ? store.get(k) : null; },
    setItem(k,v){ store.set(k,String(v)); }
  },
  requestAnimationFrame(fn){ callbacks.push(fn); },
  setTimeout(){ return 1; },
  alert(){},
};
const html = fs.readFileSync("apps/ekta-world-retro/index.html","utf8");
const match = html.match(/<script>([\s\S]*?)<\/script>/);
assert.ok(match, "inline game script exists");
vm.runInNewContext(match[1], sandbox, {timeout: 2000});
assert.equal(typeof element("start").onclick, "function");
element("start").onclick();
let t=0;
for(let i=0;i<180;i++){
  const cb=callbacks.shift();
  assert.ok(cb, "animation frame scheduled");
  t += 17;
  cb(t);
}
assert.match(element("score").textContent, /^SCORE \d{6}$/);
assert.match(element("life").textContent, /♥/);
element("save").onclick();
assert.ok(store.has("ekta-world-retro-save-v1"), "checkpoint persisted");
element("quit").onclick();
element("continue").onclick();
for(let i=0;i<60;i++){
  const cb=callbacks.shift();
  assert.ok(cb);
  t += 17;
  cb(t);
}
console.log("Headless browser-contract smoke passed: boot, 60Hz loop, HUD, save and continue.");

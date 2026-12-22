const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");

const elements = new Map();
function element(id) {
  if (!elements.has(id)) elements.set(id, {
    id, textContent: "", onclick: null, dataset: {},
    listeners: {}, classList: (()=>{const classes=new Set();return {add(...names){names.forEach(n=>classes.add(n))},remove(...names){names.forEach(n=>classes.delete(n))},toggle(name,force){if(force===undefined)force=!classes.has(name);if(force)classes.add(name);else classes.delete(name);return force},contains(name){return classes.has(name)}}})(),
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
const gamepads = [];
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
    __EKTA_TEST__: true,
    AudioContext: AudioContextStub,
    addEventListener(type, fn){ (listeners[type] ||= []).push(fn); }
  },
  navigator: { getGamepads(){ return gamepads; } },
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
const hooks = sandbox.window.__EKTA_TEST_HOOKS__;
assert.ok(hooks, "test hooks exposed only in test mode");
const p = hooks.player;
hooks.platforms.splice(0, hooks.platforms.length, {x:50,y:100,w:40,h:10});
// Landing from above resolves to the platform top.
Object.assign(p,{x:55,y:80,vx:0,vy:5,w:12,h:17,ground:false});
hooks.movePlayer();
assert.equal(p.y,83);
assert.equal(p.ground,true);
assert.equal(p.vy,0);
// Jumping into the underside resolves below the platform.
Object.assign(p,{x:55,y:111,vx:0,vy:-5,ground:false});
hooks.movePlayer();
assert.equal(p.y,110);
assert.equal(p.vy,0);
// Horizontal movement cannot tunnel through a platform side.
Object.assign(p,{x:38,y:96,vx:5,vy:0,ground:false});
hooks.movePlayer();
assert.equal(p.x,38);
assert.equal(p.vx,0);
// World boundaries clamp position and velocity.
Object.assign(p,{x:307,y:40,vx:5,vy:0,ground:false});
hooks.movePlayer();
assert.equal(p.x,308);
assert.equal(p.vx,0);
Object.assign(p,{x:1,y:40,vx:-5,vy:0,ground:false});
hooks.movePlayer();
assert.equal(p.x,0);
assert.equal(p.vx,0);
// Coyote-time jump is accepted, but a jump without ground/grace is rejected.
Object.assign(p,{ground:false,coyote:4,vy:0});
hooks.jump();
assert.equal(p.vy,-4.25);
assert.equal(p.coyote,0);
Object.assign(p,{ground:false,coyote:0,vy:0});
hooks.jump();
assert.equal(p.vy,0);
// Jump buffer remains eligible for all eight update opportunities.
Object.assign(p,{ground:false,coyote:0,buffer:0,vy:0});
hooks.pressed.add("KeyX");
hooks.processJumpInput();
hooks.pressed.clear();
assert.equal(p.buffer,7);
for(let i=0;i<6;i++)hooks.processJumpInput();
assert.equal(p.buffer,1);
p.ground=true;
hooks.processJumpInput();
assert.equal(p.vy,-4.25);
assert.equal(p.buffer,0);
// Coyote grace accepts the sixth frame and expires after it.
Object.assign(p,{ground:false,coyote:6,buffer:0,vy:0});
for(let i=0;i<5;i++)hooks.processJumpInput();
assert.equal(p.coyote,1);
p.buffer=1;
hooks.processJumpInput();
assert.equal(p.vy,-4.25);
Object.assign(p,{ground:false,coyote:6,buffer:0,vy:0});
for(let i=0;i<6;i++)hooks.processJumpInput();
assert.equal(p.coyote,0);
p.buffer=1;
hooks.processJumpInput();
assert.equal(p.vy,0);
// Corrupt or unsupported checkpoint records are ignored safely.
store.set("ekta-world-retro-save-v1", JSON.stringify({version:99,stage:2,score:12,hp:3}));
assert.equal(hooks.readSave(),null);
store.set("ekta-world-retro-save-v1", JSON.stringify({version:1,stage:9,score:12,hp:3}));
assert.equal(hooks.readSave(),null);
store.set("ekta-world-retro-save-v1", JSON.stringify({version:1,stage:1,score:1200,hp:2}));
assert.deepEqual(JSON.parse(JSON.stringify(hooks.readSave())),{version:1,stage:1,score:1200,hp:2});
// A stage transition clears stale movement/combat timers but preserves health.
Object.assign(p,{ground:true,face:-1,inv:12,attack:8,coyote:5,buffer:4,hp:2});
hooks.loadLevel(1);
assert.equal(p.ground,false);
assert.equal(p.face,1);
assert.equal(p.inv,0);
assert.equal(p.attack,0);
assert.equal(p.coyote,0);
assert.equal(p.buffer,0);
assert.equal(p.hp,2);
hooks.loadLevel(0);
// Standard gamepad Start starts from title and resumes from pause on edge.
gamepads[0]={axes:[0],buttons:Array.from({length:16},()=>({pressed:false}))};
gamepads[0].buttons[9].pressed=true;
hooks.pollGamepad();
assert.equal(hooks.getMode(),"play");
gamepads[0].buttons[9].pressed=false;
hooks.pollGamepad();
hooks.setMode("pause");
gamepads[0].buttons[9].pressed=true;
hooks.pollGamepad();
assert.equal(hooks.getMode(),"play");
assert.equal(element("pause").classList.contains("hidden"),true);
gamepads[0].buttons[9].pressed=false;
hooks.pollGamepad();
hooks.setMode("title");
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

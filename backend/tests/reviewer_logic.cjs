// UI state-logic test using a tiny DOM double. This is NOT browser verification.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const template = fs.readFileSync(process.argv[2], 'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
class Element {
  constructor(tag='div'){this.tag=tag;this.children=[];this.textContent='';this.disabled=false;this.value='';}
  append(...items){this.children.push(...items);}
  replaceChildren(...items){this.children=items;}
  showModal(){this.open=true;}
  close(){this.open=false;}
  click(){if(!this.disabled)this.onclick?.();}
}
function setup(packet,saved=null){
 const elements=new Map();const memory=new Map();
 if(saved)memory.set('casework-review:'+packet.packet_id,JSON.stringify(saved));
 const document={getElementById(id){if(!elements.has(id))elements.set(id,new Element());return elements.get(id);},createElement(tag){return new Element(tag);}};
 const context=vm.createContext({document,localStorage:{getItem:key=>memory.get(key)||null,setItem:(key,value)=>memory.set(key,value)},Date,console,Blob,URL,setTimeout});
 vm.runInContext(template.replace('/*__PACKET__*/null',JSON.stringify(packet)),context);
 const getState=()=>JSON.parse(vm.runInContext('JSON.stringify(state)',context));
 const button=i=>elements.get('cases').children[i].children.find(x=>x.tag==='button');
 return {elements,context,getState,button};
}
const a=setup(input.metadata);
a.elements.get('start').click();
for(let i=0;i<4;i++)a.button(i).click();
assert.equal(a.getState().conditions['5'].chosen.length,3);
assert.equal(a.getState().conditions['5'].opened.length,0);
a.elements.get('finish').click();
assert.equal(a.getState().conditions['5'].finished_at,null);
const b=setup(input.hydrated,a.getState());
for(let i=0;i<3;i++){b.button(i).click();b.elements.get('close').click();}
assert.equal(b.getState().conditions['5'].opened.length,3);
assert.equal(b.button(3).disabled,true);
assert.equal(b.elements.get('analysis').children.some(x=>x.textContent==='Synthetic interpretation.'),false);
b.elements.get('finish').click();
assert.ok(b.getState().conditions['5'].finished_at);
b.button(0).click();
const controls=b.elements.get('rating').children.flatMap(e=>e.children);
assert.ok(controls.every(e=>e.disabled));
assert.equal(b.elements.get('observations').disabled,true);
assert.equal(b.getState().conditions['5'].opened.length,3);
const valid=b.getState();
assert.equal(setup(input.hydrated,valid).getState().conditions['5'].opened.length,3);
const stale=JSON.parse(JSON.stringify(input.hydrated));
stale.candidates[0].opinion.text_sha256='changed-opinion';
const rejected=setup(stale,valid);
assert.equal(rejected.getState().conditions['5'].opened.length,0);
assert.match(rejected.elements.get('message').textContent,/cannot be restored/);
// External after-budget audit records cannot survive a changed explanation.
valid.conditions['5'].ratings['synthetic-1'].explanation_sha256='old-explanation';
assert.equal(setup(input.hydrated,valid).getState().conditions['5'].opened.length,0);
console.log('Passed reviewer accounting, hydration, cap, missing-text finish guard, locked judgments, stale-text rejection, and hidden-explanation checks (DOM double only).');

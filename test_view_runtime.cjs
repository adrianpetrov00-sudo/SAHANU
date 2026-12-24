// SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
// Test the actual generated JS against an instrumented canvas/DOM; no browser rendering claim.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8'),js=html.split('<script>')[1].split('</script>')[0];
let elements={},dots=[],arcs=[],events={};
const ctx={fillRect(){dots=[];arcs=[]},beginPath(){},moveTo(){},lineTo(){},stroke(){},arc(...v){arcs.push(v)},fill(){dots.push(arcs[arcs.length-1])},fillText(){}};
for(const id of ['title','encoding','view','frame','state','mode','yaw','pitch','save','info','legend'])
 elements[id]={value:0,textContent:'',disabled:false,options:[],addEventListener:(ev,cb)=>events[id]=cb};
Object.assign(elements.view,{width:900,height:630,getContext:()=>ctx});
elements.mode.value='xy';elements.yaw.value=35;elements.pitch.value=25;
vm.runInNewContext(js,{document:{getElementById:id=>elements[id]},Math,JSON,console});
assert.equal(dots.length,2);
assert.equal(elements.state.textContent,'fixture A');
const first=JSON.stringify(dots);
elements.frame.value=1;events.frame();assert.equal(elements.state.textContent,'fixture B');assert.notEqual(JSON.stringify(dots),first);
elements.mode.value='3d';events.mode();let before=JSON.stringify(dots);elements.yaw.value=80;events.yaw();assert.notEqual(JSON.stringify(dots),before);
elements.mode.value='xz';events.mode();assert.equal(dots.length,2);assert.ok(dots.every(p=>Number.isFinite(p[0])&&Number.isFinite(p[1])));
console.log('PASS: initial draw, state change, 3D rotation, XZ view with finite point coordinates');

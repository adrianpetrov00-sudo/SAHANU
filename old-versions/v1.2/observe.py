# Copyright (c) 2026 Petrov Adrian-Marian. AGPL-3.0-only, with the terms in NOTICE.md. See LICENSE.
"""Optional portable observer for NEW computed datasets, without any scene generator.

write_view(path, frames, axes, title, encoding)
frames: list of {"label": str, "points": [[x,y] or [x,y,z], ...],
                 "edges": [[i,j], ...] (optional),
                 "values": [scalar, ...] (optional)}.
All geometry must come from the investigator's calculations. Use a meaningful
projection/slice first if the actual model has other dimensionality. Values are
colored across the whole expedition's range. No data is generated here.
"""
import json
from pathlib import Path
from math import isfinite

def finite_display(v):
    return type(v) in (int,float) and (type(v) is not int or abs(v)<=2**53-1) and isfinite(v)

def prepare(frames, axes, title, encoding):
    if len(axes) not in (2,3) or len(set(axes)) != len(axes) or not all(isinstance(a,str) and a.strip() for a in axes):
        raise ValueError("Provide two or three distinct axis labels, including units if relevant")
    if not isinstance(encoding,str) or not encoding.strip():
        raise ValueError("Explain the relationship from computed model to coordinates")
    if not isinstance(title,str) or not title.strip() or not frames:
        raise ValueError("Provide a title and at least one calculated frame")
    clean=[]
    all_values=[]
    lo=[float("inf")]*len(axes); hi=[-float("inf")]*len(axes)
    for f in frames:
        if not isinstance(f["label"],str) or not f["label"].strip():
            raise ValueError("Label each frame's model state")
        points=[]
        for row in f["points"]:
            if len(row)!=len(axes) or any(not finite_display(v) for v in row):
                raise ValueError("Use finite coordinates in supplied axes; preserve missing data separately")
            p=list(row)
            points.append(p)
            lo=[min(a,b) for a,b in zip(lo,p)];hi=[max(a,b) for a,b in zip(hi,p)]
        edges=f.get("edges",[])
        if any(len(edge)!=2 or any(type(i) is not int or i<0 or i>=len(points) for i in edge) for edge in edges):
            raise ValueError("Edges must reference actual point identities in this frame")
        vals=f.get("values")
        if vals is not None:
            if len(vals)!=len(points) or any(not finite_display(v) for v in vals):
                raise ValueError("Scalar values must be finite and aligned with points")
            all_values.extend(vals)
        clean.append(dict(label=f["label"],points=points,edges=edges,values=vals))
    if any(not isfinite(x) for x in lo+hi):
        raise ValueError("No computed points")
    span=max(b-a for a,b in zip(lo,hi))
    if not isfinite(span):
        raise ValueError("Choose an explicit bounded projection for enormous coordinates")
    if all_values and not isfinite(max(all_values)-min(all_values)):
        raise ValueError("Choose a bounded scalar encoding")
    return dict(title=title,encoding=encoding,frames=clean,axes=list(axes),lo=lo,hi=hi,
                span=span or 1,value_range=[min(all_values),max(all_values)] if all_values else None)

def write_view(path, frames, axes, title, encoding):
    data=prepare(frames,axes,title,encoding)
    # Script-safe JSON; labels are rendered through textContent.
    payload=json.dumps(data,ensure_ascii=True,allow_nan=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    page=HTML.replace("/*DATA*/",payload)
    out=Path(path)
    out.write_text(page,encoding="utf-8")
    return out

HTML=r"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SAHANU observation</title>
<style>body{background:#0d1523;color:#e3edf8;font:16px/1.5 system-ui;margin:0}main{max-width:980px;margin:auto;padding:20px}h1{font-size:clamp(22px,4vw,36px);margin:0}p{color:#b4c9d8;overflow-wrap:anywhere}canvas{width:100%;height:auto;display:block;background:#09101c;border:1px solid #293c55;border-radius:12px;touch-action:none}label{display:inline-flex;align-items:center;gap:8px;margin:6px 12px 6px 0}button,select{background:#1b2a40;color:#e3edf8;border:1px solid #40516a;border-radius:6px;padding:8px}input{max-width:40vw}#state{font-weight:600}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:13px}</style>
<main><h1 id="title"></h1><p id="encoding"></p><canvas id="view" width="900" height="630" aria-label="Computed observation"></canvas>
<label>State <input type="range" id="frame" min="0" value="0" step="1"></label><output id="state"></output><br>
<label>View <select id="mode"><option value="xy">Axes 1–2</option><option value="xz">Axes 1–3</option><option value="yz">Axes 2–3</option><option value="3d">Rotate 3D</option></select></label>
<label>Azimuth <input id="yaw" type="range" min="-180" max="180" value="35"></label><label>Elevation <input id="pitch" type="range" min="-90" max="90" value="25"></label><button id="save">Export computed data</button>
<p id="info"></p><p id="legend"></p></main>
<script>
"use strict";
const d=/*DATA*/, $=s=>document.getElementById(s), c=$("view"), g=c.getContext("2d"), W=c.width,H=c.height;
$("title").textContent=d.title;$("encoding").textContent=d.encoding;$("frame").max=d.frames.length-1;
if(d.axes.length===2){Array.from($("mode").options).slice(1).forEach(o=>o.remove());$("yaw").disabled=true;$("pitch").disabled=true}
const mid=d.lo.map((v,i)=>v+(d.hi[i]-v)/2), scale=Math.min(W-140,H-140)/d.span*.79;
function view(p,mode){const q=p.map((v,i)=>v-mid[i]);let [x,y,z=0]=q;
 if(mode==="xz")return [x,z,y];if(mode==="yz")return [y,z,x];if(mode!=="3d")return [x,y,z];
 const a=+$("yaw").value*Math.PI/180,b=+$("pitch").value*Math.PI/180;
 const X=x*Math.cos(a)-z*Math.sin(a),Z=x*Math.sin(a)+z*Math.cos(a);
 return [X,y*Math.cos(b)-Z*Math.sin(b),y*Math.sin(b)+Z*Math.cos(b)]}
function screen(p){return [W/2+p[0]*scale,H/2-p[1]*scale,p[2]]}
function draw(){const f=d.frames[+$("frame").value],mode=$("mode").value, pt=f.points.map(p=>screen(view(p,mode)));
 g.fillStyle="#09101c";g.fillRect(0,0,W,H);g.strokeStyle="#26394e";g.lineWidth=1;
 for(let j=1;j<10;j++){g.beginPath();g.moveTo(W*j/10,0);g.lineTo(W*j/10,H);g.stroke();g.beginPath();g.moveTo(0,H*j/10);g.lineTo(W,H*j/10);g.stroke()}
 g.strokeStyle="#507b9e";g.lineWidth=1.5;for(const [i,j] of f.edges){g.beginPath();g.moveTo(pt[i][0],pt[i][1]);g.lineTo(pt[j][0],pt[j][1]);g.stroke()}
 let order=pt.map((_,i)=>i).sort((a,b)=>pt[a][2]-pt[b][2]);for(const i of order){const [x,y]=pt[i];let color="#8ce7e1";
 if(f.values!==null){let [lo,hi]=d.value_range;let t=hi===lo?.5:(f.values[i]-lo)/(hi-lo);color="hsl("+(220-200*t)+",85%,65%)"}
 g.fillStyle=color;g.beginPath();g.arc(x,y,Math.max(1.3,Math.min(5,150/Math.sqrt(pt.length||1))),0,2*Math.PI);g.fill()}
 g.fillStyle="#dbe9f5";g.font="16px system-ui";let ab=mode==="xz"?[0,2]:mode==="yz"?[1,2]:[0,1];
 g.fillText(mode==="3d"?"Orthographic 3D camera":d.axes[ab[0]]+" / "+d.axes[ab[1]],20,28);
 $("state").textContent=f.label;$("info").textContent=f.points.length+" computed points · "+f.edges.length+" edges · fixed scale across states · source ranges "+d.axes.map((a,i)=>a+" ["+d.lo[i]+", "+d.hi[i]+"]").join(" | ");
 $("legend").textContent=d.value_range?"Scalar color: blue (minimum "+d.value_range[0]+") to orange (maximum "+d.value_range[1]+").":"Point color is display styling."}
for(const id of ["frame","mode","yaw","pitch"])$(id).addEventListener("input",draw);
$("save").onclick=()=>{const b=new Blob([JSON.stringify(d,null,2)],{type:"application/json"}),u=URL.createObjectURL(b),a=document.createElement("a");a.href=u;a.download="sahanu-observation.json";a.click();URL.revokeObjectURL(u)};
draw();
</script></html>"""

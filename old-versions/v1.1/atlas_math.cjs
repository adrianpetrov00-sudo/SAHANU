const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=__dirname,html=fs.readFileSync(path.join(root,'SAHANU-Open-Atlas.html'),'utf8'),js=html.split('<script>')[1].split('</script>')[0];
const slice=(a,b)=>{const i=js.indexOf(a),j=js.indexOf(b,i);assert(i>=0&&j>i);return js.slice(i,j)};
const reference=fs.readFileSync(path.join(__dirname,'original-newton-reference.js.txt'),'utf8');
const original=vm.runInNewContext(reference+`\nlet mode='newton';({sample:(x,y)=>newton([-1,0,0,0,0,1],x,y,65),color})`);
const updated=vm.runInNewContext(slice('function parse(','let P=')+slice('function polynomialCode(','let blocked=')+slice('const pal=','function build(')+`\nlet mode='newton',P=[-1,0,0,0,0,1];({sample:(x,y)=>newton(P,x,y,65),color,addr,unaddr,encode,decode,realAtlas,polynomialCode,descriptor})`);
let count=0;for(let j=0;j<360;j++)for(let i=0;i<480;i++){const x=(i/479-.5)*3.3,y=(.5-j/359)*3.3*.75,a=original.sample(x,y),b=updated.sample(x,y);assert.equal(JSON.stringify(a),JSON.stringify(b));assert.equal(JSON.stringify(original.color(a)),JSON.stringify(updated.color(b)));count++}
for(let n=0n;n<20000n;n++){assert.equal(updated.encode(updated.decode(n)),n);assert.equal(updated.addr(...updated.unaddr(n)),n)}
const huge=[10n**60n,-17n,23n];assert.equal(updated.unaddr(updated.addr(...huge)).map(String).join(','),huge.map(String).join(','));
assert.equal(updated.realAtlas(updated.decode(0n),3,5),3);assert.equal(updated.polynomialCode(0n).join(','),'-1,0,0,0,0,1');
console.log(JSON.stringify({exactNewtonSamplesAndRGB:count,realAddressAndExpressionRoundtrips:20000,largeAddressRoundtrip:true,originChecks:true},null,2));

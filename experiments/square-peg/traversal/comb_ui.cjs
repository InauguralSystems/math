// Execute the offline illustration without browser dependencies.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname,'Comb.html'),'utf8');
const items = Object.fromEntries([...html.matchAll(/ id="([a-zA-Z]+)"/g)].map(m=>[m[1],{
  setAttribute(k,v){this[k]=v;}
}]));
items.x.value='240';
const ctx = vm.createContext({document:{getElementById:id=>items[id]}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
for(const j of [1,2]) {
  items[j===1?'one':'two'].onclick();
  assert.equal(items.answer.textContent,'Same w at join '+j);
  for(let q=205;q<=295;q++){
    items.x.value=String(q);
    items.x.oninput();
    const {r,items:[a,b]}=vm.runInContext('data('+(q/100)+',join)',ctx);
    assert(r>0&&r<1);
    for (const m of [a,b]){
      assert(Math.abs(m.t+99+j)<1e-9);
      assert(Math.abs(m.r-(j===1?r:2))<1e-9);
      for (const [index,[x,y]] of [m.a,m.b,m.R,m.S].entries()) {
        assert(0<y&&y<120&&1<x&&x<9);
        const clearance=Math.abs(x-Math.round(x))-1e-8*(6000-y);
        if(index<2) assert(Math.abs(clearance)<1e-12);
        else assert(clearance>0);
      }
    }
    assert(Math.hypot(a.b[0]-b.b[0],a.b[1]-b.b[1])>1);
    for(const id of ['a','b','trace','readA','readB'])assert(items[id].innerHTML&&!/NaN|Infinity|undefined/.test(items[id].innerHTML));
  }
}
console.log('Comb view passed both joins at all 91 observer settings.');

// The static view in the proof note uses the same example as the slider.
items.x.value='240';
items.two.onclick();
const pair=vm.runInContext('data(2.4,2).items',ctx);
const jump=Math.hypot(pair[0].b[0]-pair[1].b[0],pair[0].b[1]-pair[1].b[1]);
assert(jump>101.0247 && jump<101.0249);
const scene=(x,id,name,label,color)=>{
  const clip='clip'+id, size=id==='trace'?'360 190':'380 204';
  return `<g transform="translate(${x},90)">
  <text x="14" y="28" font-size="18" font-weight="bold" fill="${color}">${name}</text>
  <svg x="0" y="41" width="340" height="184" viewBox="0 0 ${size}" overflow="hidden">
    <defs><clipPath id="${clip}"><rect width="380" height="204"/></clipPath></defs>
    <g clip-path="url(#${clip})">${items[id].innerHTML}</g>
  </svg>
  <text x="14" y="258" font-size="16">${label}</text></g>`;
};
const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1110 422" width="1110" height="422" font-family="DejaVu Sans,sans-serif" fill="#142d3c">
<title>Comb polygon, second join at z = 2.4 + 12i</title>
<rect width="1110" height="422" fill="#f5f8f6"/>
<text x="35" y="42" font-size="26" font-weight="bold">One reading, two physical chords</text>
<text x="35" y="72" font-size="17">At z = 2.4 + 12i, both bases give w = 2 − 101i. The endpoint Q moves ${jump.toFixed(4)} units.</text>
<path d="M375 104v252M734 104v252M35 369h1040" stroke="#ccd9d9"/>
${scene(21,'a','A   Between notches','Side length '+pair[0].len.toFixed(5),'#006862')}
${scene(381,'b','B   Along one wall','Side length '+pair[1].len.toFixed(5),'#ae421d')}
${scene(741,'trace','Normalized readings','Join of A and B at t = −101','#142d3c')}
<text x="35" y="399" font-size="15">Each square is centered and scaled separately. Gray lines mark narrow notches. The graph uses different axis scales.</text>
</svg>\n`;
const file=path.join(__dirname,'Comb_join.svg');
if(process.argv.includes('--write')) fs.writeFileSync(file,svg);
else assert.equal(fs.readFileSync(file,'utf8'),svg,'Run node comb_ui.cjs --write to update the figure.');

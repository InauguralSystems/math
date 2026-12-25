const sharp=process.env.RENDER ? require('sharp') : null,assert=require('node:assert/strict'),fs=require('fs');
const src=fs.readFileSync("Square_Peg_Degree.html","utf8")
class El{
 constructor(){this.att={};this.style={};this.innerHTML=''}
 setAttribute(k,v){this.att[k]=v}
 addEventListener(k,f){this[k]=f}
}
const e=Object.fromEntries([...src.matchAll(/id="(\w+)"/g)].map(m=>[m[1],new El()]));
e.gap.value='315';
const buttons=[...src.matchAll(/data-gap="(\d+)"/g)].map(m=>({dataset:{gap:m[1]}}))
global.document={getElementById:id=>{assert(e[id],id);return e[id]},querySelectorAll:q=>buttons}
eval(src.split('<script>')[1].split('</script>')[0])
const render=(tag,w,h,suffix)=>{
 let s=src.split('<svg id="'+tag+'"')[1].split('</svg>')[0];
 s='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" font-family="DejaVu Sans" '+s+'</svg>';
 s=s.replace('id="curve"','id="curve" d="'+e.curve.att.d+'"').replace('id="changing">','id="changing">'+e.changing.innerHTML).replace('id="secure">','id="secure">'+e.secure.innerHTML).replace('</svg>',e[tag].innerHTML+'</svg>');
 if(sharp) return sharp(Buffer.from(s)).flatten({background:'#ffffff'}).png().toFile(''+tag+suffix+'.png')
}
async function run(){
 assert.equal(e.read.textContent,'0.315')
 await render('view',480,438,'')
 await render('timeview',350,96,'')
 await render('circle',210,210,'')
 for (let b of buttons){b.onclick();assert.equal(e.read.textContent,(+b.dataset.gap/1000).toFixed(3))}
 for(let j=0;j<=500;j++){
 e.gap.value=''+j;e.gap.input()
 assert.equal(e.read.textContent,(j/1000).toFixed(3))
 assert(!e.changing.innerHTML.includes('NaN'))
 assert(Math.abs(+e.r.textContent-(j/1000)*(1+Math.PI/(4*Math.hypot(1,Math.PI/(2*Math.log(2))))))<5.1e-6)
 if(!j)assert(e.status.textContent.includes('collapsed'))
 const pts=e.changing.innerHTML.match(/points="([^"]+)"/)[1].split(" ").map(t=>t.split(',').map(Number))
 let d=pts.map(([x,y],k)=>Math.hypot(x-pts[(k+1)%4][0],y-pts[(k+1)%4][1]))
 assert(Math.max(...d)-Math.min(...d)<1e-9)
 }
 await render('view',320,292,'2')
 e.toggle.onclick();assert.equal(e.secure.style.display,'none')
 e.toggle.onclick();assert.equal(e.secure.style.display,'')
 for(let j=0;j<4;j++){e.cycle.onclick();assert(e.sign.textContent.includes(j%2?'+1':'−1'))}
 console.log('Passed 501 steps, buttons, toggle, relabel, SVG checks')
}
run()

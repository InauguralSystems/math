const sharp=process.env.RENDER ? require('sharp') : null,fs=require('fs'), assert=require('node:assert/strict');
class El {
 constructor(){this.a={};this.children=[];this.dataset={}}
 setAttribute(n,v){this.a[n]=v}
 set innerHTML(s){this.children=[];this.s=s}
 get innerHTML(){return this.s}
 appendChild(b){this.children.push(b)}
}
let src=fs.readFileSync('Square_Peg_Diagonals.html','utf-8')
let el=Object.fromEntries(Array.from(src.matchAll(/id="(\w+)"/g),m=>[m[1],new El()]));
let b=Array.from({length:3},(_,i)=>{let e=new El();e.dataset.case=i;return e});
global.document={getElementById:x=>el[x],querySelectorAll:s=>b,createElement:()=>new El()};
eval(src.split('<script>')[1].split('</script>')[0]);
let cases=0;
async function snapshot(k){
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="600" height="365" font-family="DejaVu Sans">'+el.plot.innerHTML+'</svg>';
 assert(!svg.match(/NaN|undefined/));console.log(k,el.stat.textContent,el.outcome.textContent)
 if(sharp) await sharp(Buffer.from(svg)).flatten({background:'#fff'}).png().toFile('diag'+k+'.png')
}
async function go(){
 for(let i=0;i<3;i++){
 b[i].onclick();await snapshot('main'+i)
 for(let [j,p] of el.presets.children.entries()){p.onclick();await snapshot(''+i+j);if(i===1)assert.equal(el.outcome.textContent,['3 selected squares','1 circle hits O','2 selected squares','2 circles hit O','0 selected squares'][j])}
 for(let j=0;j<=1000;j++){el.slider.value=j;el.slider.oninput();assert(!el.plot.innerHTML.match(/NaN|undefined|Infinity/));cases++}
 }
 console.log(cases)
}
go()

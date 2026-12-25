const sharp=process.env.RENDER ? require('sharp') : null,assert=require('node:assert/strict'),fs=require('fs');
const src=fs.readFileSync("Square_Peg_Parity.html","utf8")
class El{constructor(){this.att={};this.innerHTML='';this.dataset={}}
 setAttribute(k,v){this.att[k]=v}}
const e=Object.fromEntries([...src.matchAll(/id="(\w+)"/g)].map(m=>[m[1],new El()]));
const keys=['off','mode']
const all=Object.fromEntries(keys.map(k=>['[data-'+k+']',[0,1,2].map(j=>{let b=new El;b.dataset[k]=''+j;return b})]))
global.document={getElementById:id=>{assert(e[id],id);return e[id]},querySelectorAll:q=>all[q]}
eval(src.split('<script>')[1].split('</script>')[0])
async function run(){
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  all['[data-mode]'][i].onclick()
  all['[data-off]'][j].onclick()
  assert(e.chart.innerHTML && !e.chart.innerHTML.match(/NaN|undefined/))
  assert.equal(e.outcome.textContent,i===1?'The loop hits an exact square':j===1?'Even parity':'An odd group survives')
  let s='<svg xmlns="http://www.w3.org/2000/svg" width="488" height="322" font-family="DejaVu Sans">'+e.chart.innerHTML+'</svg>'
  assert.equal((s.match(/<circle/g)||[]).length,i===1?(j===0?1:3):0)
  if(sharp) await sharp(Buffer.from(s)).flatten({background:'#fff'}).png().toFile('odd'+i+j+'.png')
 }
 console.log('Passed all nine settings')
}
run()

// Test the embedded script in Node with a minimal document.
const fs=require('fs'),assert=require('node:assert/strict');
const record={},read=id=>record[id]??(record[id]={value:0,setAttribute(k,v){this[k]=v}});
global.document={getElementById:read};
const source=fs.readFileSync('One_Bit.html','utf8');
let count=0;
eval(source.split('<script>')[1].split('</script>')[0]);
for(let i=0;i<3;i++) for(let j=0;j<14;j++)for(let b=0;b<2;b++){
 read('cross').value=i;read('magn').value=j;read(b?'c':'m').onclick();
 assert.equal(read('disks').textContent,j<13?['2 / 0 / 0','1 / 1 / 0','1 / 0 / 1'][i]:'0 / 0 / 0');
 assert.equal(read('m')['aria-pressed'],String(!b));
 for(let id of ['whole','detail']){
  let s=read(id).innerHTML; assert(!/NaN|undefined|Infinity/.test(s));count++;
  if(process.argv.includes('--images') && i===2 && j===0 && !b){
   let svg='<svg xmlns="http://www.w3.org/2000/svg" width="450" height="290">'+s+'</svg>';
   require('sharp')(Buffer.from(svg)).flatten({background:'#f6f8f6'}).png().toFile('oneBit-'+id+'.png');
  }
 }
}
read('reset').onclick();
assert.equal(read('disks').textContent,'1 / 0 / 1');
console.log('Checked',count/2,'interface states plus reset');

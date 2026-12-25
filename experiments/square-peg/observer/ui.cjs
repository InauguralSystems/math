const fs=require('fs'),assert=require('assert');
const obj={n:{value:'1'},position:{value:0}};
global.document={getElementById:id=>obj[id]??(obj[id]={})};
function save(id,file,w,h){
 let xml='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+obj[id].innerHTML+'</svg>';
 assert(!/NaN|undefined|Infinity/.test(xml));
 if(process.env.RENDER)require('sharp')(Buffer.from(xml)).flatten({background:'#f5f8f7'}).png().toFile(file+'.png');
}
eval(fs.readFileSync('Square_Observer.html','utf8').split('<script>')[1].split('</script>')[0]);
save('roof','roof',760,295);save('probe','probe',480,408);save('bands','bands',480,300);
obj.toggle.onclick();obj.toggle.onclick();
let loss=0;for(let i=0;i<20;i++)for(let j=0;j<25;j++){
 obj.case.value=i;obj.pick.value=j;obj.pick.onchange();
 assert(!/NaN|undefined|Infinity/.test(obj.probe.innerHTML));
 if(obj.diagnosis.textContent.includes('fails'))loss++;
 if(!obj.ex.disabled)obj.ex.onclick();
}
assert.equal(loss,82);obj.failure.onclick();console.log(obj.row.textContent,obj.diagnosis.textContent);obj.many.onclick();console.log(obj.row.textContent);
for(let n of [1,4,8,16,32,64]){
 obj.n.value=n;obj.n.onchange();obj.deep.onclick();assert(obj.story.textContent.includes('outside'));obj.peak.onclick();assert(obj.story.textContent.includes('covers'));
 console.log(n,obj.gap.textContent);
 assert(!/NaN|undefined|Infinity/.test(obj.roof.innerHTML));
}
save('roof','roof64',760,295);
console.log('500 grid states and six polygon sizes passed.')

let fs=require('fs'),assert=require('assert');
const obj={mode:{value:1},len:{value:60}};
global.document={getElementById:id=>obj[id]??(obj[id]={})};
eval(fs.readFileSync('Four_Crossings.html','utf8').split('<script>')[1].split('</script>')[0]);
obj.check.onclick();console.log(obj.result.textContent);
assert(obj.result.textContent.includes('320 '));
for(let i=1;i<=3;i++)for(let j=30;j<=80;j++){
 obj.mode.value=i;obj.len.value=j;obj.len.oninput();
 let s=obj.graph.innerHTML;
 assert(!/NaN|Infinity|undefined/.test(s));
 assert.equal(obj.status.className=='status',j>=60&&i!=3);
}
obj.less.onclick();console.log(obj.detail.textContent);obj.reset.onclick();console.log(obj.detail.textContent);

"""Compare both implementations with a small mock document in Node.js."""
from test_cells import solve, check
import numpy as np
from subprocess import check_output
import json
src="""const fs=require("fs"),assert=require('node:assert/strict');
const ids={},read=id=>ids[id]??(ids[id]={value:100,setAttribute(){}});
global.document={getElementById:read};
const src=fs.readFileSync("Spiral_Squares.html","utf-8");
"""
src+="""eval(src.split('<script>')[1].split('</script>')[0]+
`for (const i of [50,100,500,1000]){
 read('scale').value=i;resize();
 for(let j of [-1,1]){
  branch=j;
  for(let m=0;m<9;m++){
   if (m<8) lines.forEach((id,r)=>{let h=read(id);h.value=(m&(1<<r))?h.max:h.min});
   else resize();
   show();let k=lines.map(id=>+read(id).value)
   let {t,side,err}=solve(k,i,j);
   console.log(JSON.stringify([i,j,k,t,side,err]))
  }
 }
}`)"""
out=check_output(['node','-e',src],text=True).splitlines()
assert len(out)==72
mx=0
for line in out:
 n,br,k,t,side,err=json.loads(line)
 k=np.array(k).reshape(-1,1)
 tp=solve(k,n,br)
 x=abs(tp[:,0]-np.array(t)).max()
 mx=max(mx,x)
 assert x<1e-9
 assert abs(check(tp,k,n,br)[0]-side)<1e-10
print(len(out),'samples matched. Maximum turn difference',mx)

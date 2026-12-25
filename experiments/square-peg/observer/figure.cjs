// Generate a vector diagram of the seven-sided polygon. Optional Sharp rasterization.
const fs=require('fs');
const teal='#006d64',ink='#143646',red='#b74c20';
const f=x=>80+150*(x+3),g=y=>460-150*y;
const pt=(x,y)=>f(x)+','+g(y);
const l=4783/5800,t=1203/725,r=24/25,xc=l+t/2;
const text=(x,y,s,size,col=ink,weight=500,where='start')=>'<text x="'+x+'" y="'+y+'" fill="'+col+'" font-size="'+size+'" font-weight="'+weight+'" text-anchor="'+where+'">'+s+'</text>';
let pic='<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="625" viewBox="0 0 1240 625" font-family="DejaVu Sans"><rect width="1240" height="625" fill="#f5f6f1"/>';
pic+=text(62,63,'One polygon, two observer positions',39,ink,700);
pic+=text(63,105,'The orange square is the only one with all four vertices on the boundary.',24);
pic+='<polygon points="'+[[-3,0],[-3,3/4],[0,2],[5949/7250,9617/5800],[2,401/200],[21/5,607/1400],[21/5,0]].map(a=>pt(...a)).join(' ')+'" stroke="'+ink+'" stroke-width="5" fill="#e5eeea" stroke-linejoin="round"/>';
pic+='<circle cx="'+f(0)+'" cy="'+g(r)+'" r="'+150*r+'" fill="#b9e5d9" stroke="'+teal+'" stroke-width="3"/>';
pic+='<circle cx="'+f(xc)+'" cy="'+g(t/2)+'" r="'+t*150/Math.SQRT2+'" stroke-dasharray="10 7" stroke="'+red+'" stroke-width="3" fill="#f6d5af" fill-opacity=".30"/>';
pic+='<rect x="'+f(l)+'" y="'+g(t)+'" width="'+150*t+'" height="'+150*t+'" fill="#f6c293" fill-opacity=".5" stroke="'+red+'" stroke-width="4"/>';
for(let i of [0,1])for(let j of [0,1])pic+='<circle cx="'+f(l+t*i)+'" cy="'+g(j*t)+'" r="7" fill="'+red+'"/>';
pic+='<path d="M'+pt(0,r)+' H'+f(1)+'" fill="none" stroke="'+ink+'" stroke-width="2" stroke-dasharray="4 4"/>';
for(let j of [0,1]){
 pic+='<circle cx="'+f(j)+'" cy="'+g(r)+'" r="19" fill="'+ink+'" stroke="white" stroke-width="3"/>';
 pic+=text(f(j),g(r)+7,j?'B':'A',20,'white',700,'middle');
}
pic+=text(62,552,'A    Center of the largest disk',26,teal,700);
pic+=text(62,591,'Outside the dashed circumcircle',23);
pic+=text(650,552,'B    One unit to the right',26,red,700);
pic+=text(650,591,'Inside the same circumcircle',23);
pic+='</svg>';
fs.writeFileSync('Observer_Pair.svg',pic);
if(process.env.RENDER)require('sharp')(Buffer.from(pic)).png().toFile('Observer_Pair.png');

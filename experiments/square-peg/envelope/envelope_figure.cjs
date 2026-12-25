const fs=require('fs');
const teal='#006859',ink='#123443',red='#a0451c';
const f=x=>80+150*(x+3),g=y=>468-150*y;
const pt=(x,y)=>f(x)+','+g(y);
const text=(x,y,s,size,col=ink,weight=500,where='start')=>'<text x="'+x+'" y="'+y+'" fill="'+col+'" font-size="'+size+'" font-weight="'+weight+'" text-anchor="'+where+'">'+s+'</text>';
const rat=s=>{let [n,d]=s.split('/');return +n/(d?+d:1)};
let pic='<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="619" viewBox="0 0 1240 619" font-family="DejaVu Sans"><rect width="1240" height="619" fill="#f6f7f3"/>';
pic+=text(64,60,'A region the chords cannot reach',39,ink,700);
pic+=text(64,107,'Blue-gray bounds show possible coverage inside the polygon. Green is excluded.',24);
const p=[[-3,0],[-3,3/4],[0,2],[5949/7250,9617/5800],[2,401/200],[21/5,607/1400],[21/5,0]].map(a=>pt(...a)).join(' ');
pic+='<defs><clipPath id="body"><polygon points="'+p+'"/></clipPath></defs><polygon points="'+p+'" fill="#fff"/><g clip-path="url(#body)">';
let rows=fs.readFileSync('Envelope_Boxes.csv','utf-8').trim().split(/\r?\n/).slice(1).map(l=>l.split(',').map(rat)).filter(a=>a[0]===1/2000);
for(let [e,i,j,k,l,x,r,y,t] of rows){
 pic+='<rect x="'+f(x)+'" y="'+g(t)+'" width="'+(r-x)*150+'" height="'+(t-y)*150+'" fill="#c8d8e2"/>';
}
pic+='</g><polygon points="'+p+'" stroke="'+ink+'" stroke-width="4.5" fill="none" stroke-linejoin="round"/>';
pic+='<rect x="'+f(.85)+'" y="'+g(1.15)+'" width="165" height="165" fill="#99e0c8" stroke="'+teal+'" stroke-width="3"/>';
pic+='<path d="M'+pt(-312/300125,120024/60025)+' L'+pt(3/3125,0)+'" stroke="'+red+'" stroke-width="4"/>';
for(let j of [0,1]){
 let x=j?1:0;
 pic+='<circle cx="'+f(x)+'" cy="'+g(.96)+'" r="18" fill="'+(j?teal:red)+'" stroke="white" stroke-width="3"/>';
 pic+=text(f(x),g(.96)+7,j?'B':'A',20,'white',700,'middle');
}
pic+=text(f(1.4),g(.5),'Excluded',22,teal,700,'middle');
pic+=text(64,534,'A   An eligible chord crosses here',25,red,700);
pic+=text(64,575,'This observer gives no conclusion.',22);
pic+=text(640,534,'B   No eligible chord crosses here',25,teal,700);
pic+=text(640,575,'One missed point forces a square.',22);
pic+='</svg>';fs.writeFileSync('Envelope_Map.svg',pic);
if(process.env.RENDER)require('sharp')(Buffer.from(pic)).png().toFile('Envelope_Map.png');

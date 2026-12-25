"""Draw the matched experiment, using the final level's exact witnesses."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle
import numpy as np
from fractions import Fraction
from pathlib import Path
import json,csv
base=Path('results')
name='teeth-2-512'
q=next(q for q in json.loads((base/'inputs.json').read_text()) if q['id']==name)
p=np.array(q['xy'])/q['scale']
W=json.loads((base/'witnesses.json').read_text())[name]
meas=[r for r in csv.DictReader((base/'certified.csv').open()) if r['id'].startswith('teeth-2-')]
def points(method):
    k=int(next(r['index'] for r in meas if r['id']==name and r['method']==method))
    return np.array([p[i]+float(Fraction(t))*(p[(i+1)%len(p)]-p[i]) for i,t in W[k]])
red='#BD442C';teal='#007569';ink='#192C40';muted='#506378';gray='#D7E1E8'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'xtick.color':muted,'ytick.color':muted})
fig=plt.figure(figsize=(10.2,8.35),facecolor='white')
def lab(x,y,s,size=11,color=ink,weight='normal',**kw):
    fig.text(x,y,s,fontsize=size,color=color,weight=weight,**kw)
lab(.056,.947,'SQUARE PEG EXPERIMENT     /     SAWTOOTH SERIES 2',10,teal,'bold')
lab(.055,.891,'The tracker switched to a tiny square',23,ink,'bold')
lab(.056,.852,'Both squares touch the same 512-edge boundary at all four corners.',12,muted)
def closed(a):
    return np.vstack([a,a[0]]).T
small=points('previous_history');big=points('certified'); center=small.mean(0)
ax=fig.add_axes([.051,.469,.633,.352]);ax.axis('off');ax.set_aspect('equal')
ax.set(xlim=(-1.01,1.01),ylim=(-.39,.54))
ax.fill(*closed(p),facecolor='#F1F5F8',edgecolor=ink,linewidth=.95)
ax.fill(*closed(big),facecolor='#C7ECE6',edgecolor=teal,linewidth=2.2,zorder=3)
ax.scatter(*big.T,s=26,c=teal,zorder=4)
ax.plot(*closed(small),color=red,lw=1.4)
ax.add_patch(Circle(center,.071,edgecolor=red,lw=1.3,facecolor='none'))
ax.text(*big.mean(0),'99.9%',ha='center',va='center',color=teal,fontsize=17,weight='bold',zorder=5)
bx=fig.add_axes([.721,.532,.226,.266]);bx.set_aspect('equal');wx=.023
bx.set(xlim=(center[0]-wx,center[0]+wx),ylim=(center[1]-wx,center[1]+wx))
bx.fill(*closed(p),facecolor='#F1F5F8',edgecolor=ink,linewidth=1.2)
bx.fill(*closed(small),color=red,alpha=.15)
bx.plot(*closed(small),color=red,linewidth=2.3)
bx.scatter(*small.T,s=31,c=red,zorder=5)
bx.set_xticks([]);bx.set_yticks([])
for spine in bx.spines.values():spine.set_color(gray)
lab(.834,.495,'1.8%   /   enlarged detail',10,red,'bold',ha='center')
lab(.057,.425,'Square diagonal as a share of the largest at each resolution',13,ink,'bold')
cx=fig.add_axes([.112,.133,.674,.245])
cx.set_ylim(-4,105);cx.set_xlim(-.16,4.2)
cx.set_xticks(range(5),['32','64','128','256','512'])
cx.set_yticks([0,25,50,75,100],[f'{i}%' for i in [0,25,50,75,100]])
cx.tick_params(axis='both',length=0,labelsize=10,pad=8)
cx.spines[:].set_visible(False);cx.grid(axis='y',color=gray,lw=.9)
for m,color in [('certified',teal),('previous_history',red)]:
    h=[100*float(r['ratio']) for r in meas if r['method']==m]
    start=0 if m=='certified' else 2
    cx.plot(range(start,5),h[start:],lw=2.7,color=color,marker='o',ms=6,clip_on=False)
    cx.text(4.19,h[4]-1 if m=='certified' else h[4]+3,('With size check' if m=='certified' else 'History alone'),color=color,weight='bold',fontsize=10.5,va='center')
    if m=='previous_history':
        cx.text(3.16,h[3]+8,'3.2%',color=red,fontsize=10,weight='bold',ha='center')
cx.plot([0,1,2],h[:3],c=ink,lw=2.7,marker='o',ms=6,zorder=4)
cx.text(.9,75,'Same initial choices',fontsize=10,ha='center',color=ink)
lab(.446,.064,'Number of boundary edges',10,muted,ha='center')
lab(.057,.019,'The size check triggered once at 256 edges. Its replacement square guided the search at 512 edges.',10,muted)
fig.savefig('Square_Peg_Failure.png',dpi=185,facecolor='white')

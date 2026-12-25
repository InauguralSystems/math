"""Draw the verified perimeter example and the changing maximum gap."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from fractions import Fraction as Q
import csv
with open('other/perimeter.csv') as f: rows=list(csv.DictReader(f))
navy='#162E42';muted='#475F73';teal='#007562';red='#BD472E';gold='#9E6200';gray='#D7E4EA'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':navy,'xtick.color':muted,'ytick.color':muted})
fig=plt.figure(figsize=(10,8.2),facecolor='white')
def label(x,y,s,size=11,color=navy,wt='normal',**kw):
    fig.text(x,y,s,fontsize=size,color=color,weight=wt,**kw)
label(.06,.948,'SQUARE PEG   /   TRAVERSAL EXPERIMENT',10,teal,'bold')
label(.059,.891,'One boundary, three ways to time a lap',22,navy,'bold')
label(.06,.848,'The large square survives every refinement. The measured gap depends on the clock.',11.4,muted)
ax=fig.add_axes([.06,.473,.285,.33])
ax.axis('off');ax.set_aspect('equal')
ax.set_xlim(-.04,1.04);ax.set_ylim(-.06,1.02)
ax.fill([0,1,0],[0,0,1],color='#F0F5F8')
ax.plot([.25,1,0,0,.125],[0,0,1,0,0],color=navy,lw=1.65)
xs=np.linspace(.125,.25,513);ys=np.zeros_like(xs);ys[1::2]=-1/32
ax.fill([0,0,.5,.5],[0,.5,.5,0],c='#C9EFE7')
ax.plot([0,.5,.5,0,0],[0,0,.5,.5,0],lw=2.6,c=teal)
ax.plot([0,.5],[0,.5],color=teal,lw=1.3,linestyle='--')
ax.scatter([0,0,.5,.5],[0,.5,.5,0],s=38,color=teal,zorder=6)
ax.plot(xs,ys,color=red,lw=.76,zorder=7)
ax.text(.255,.11,'½',ha='center',va='center',fontsize=14,color=teal,weight='bold')
label(.06,.442,'Triangle with 256 teeth',10.5,red,'bold')
label(.397,.753,'What changes on the bottom edge?',14,navy,'bold')
label(.397,.7,'Between x = ⅛ and x = ¼, each refinement',11,muted)
label(.397,.665,'quadruples the tooth count and halves the height.',11,muted)
label(.397,.600,'99.68%',19,red,'bold')
label(.397,.559,'of the final lap goes to that short stretch when time',11,muted)
label(.397,.525,'follows the new perimeter. The original triangle gives',11,muted)
label(.397,.491,'the stretch just 3.66% of a lap.',11,muted)
label(.06,.375,'Maximum opposite-corner gap across all squares',13,navy,'bold')
cx=fig.add_axes([.121,.123,.796,.215])
cx.spines[:].set_visible(False)
cx.set_xlim(-.1,6.1);cx.set_ylim(-.018,.542)
cx.set_xticks(range(7),['256','1,024','4,096','16,384','65,536','262,144','1,048,576'])
cx.set_yticks([0,.125,.25,.375,.5],['0','0.125','0.250','0.375','0.500'])
cx.tick_params(length=0,pad=7,labelsize=10)
cx.grid(axis='y',color=gray,lw=1)
for key,color,sym,sty in [('fixed_clock_Hmax',teal,'o','-'),('equal_edge_Hmax',gold,'s','--'),('arclength_Hmax',red,'o','-')]:
    y=[float(Q(r[key])) for r in rows]
    cx.plot(range(7),y,lw=2.15,color=color,ls=sty,marker=sym,ms=5 if sym=='o' else 6,mec=color,mfc='white' if sym=='s' else color)
cx.text(3,.414,'Fixed triangle clock     0.5000',ha='center',weight='bold',color=teal,fontsize=10.5)
cx.text(2.14,.229,'Equal time per edge',color=gold,fontsize=10.4,weight='bold')
cx.text(2.14,.155,'Time by arclength',color=red,fontsize=10.4,weight='bold')
cx.text(5.97,.083,'Both below 0.004',ha='right',fontsize=10.3,color=navy,weight='bold')
label(.51,.053,'Number of teeth',10.6,muted,ha='center')
label(.51,.015,'The gap is measured as a fraction of a lap. Its largest possible value is 0.5.',10,muted,ha='center')
fig.savefig('Square_Peg_Clocks.png',dpi=190)

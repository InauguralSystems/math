"""Offline replay. Acceptance uses the candidate and projected widths only."""
from analyse import *
import itertools
def main():
    W=json.loads((R/'witnesses.json').read_text())
    directions=[(1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)]
    limits={}; d2={}; max2={}
    for c in json.loads((R/'inputs.json').read_text()):
        name=c['id']; data=polygon(c)
        limits[name]={}
        widths=[]
        for j,(a,b) in enumerate(directions,1):
            v=[a*x+b*y for x,y in c['xy']]
            widths.append(Q(2*(max(v)-min(v))**2,(a*a+b*b)*c['scale']**2))
            if j in [1,2,4,8]:limits[name][j]=min(widths)
        d2[name]=[certificate(w,data)[1][0] for w in W[name]]
        max2[name]=max(d2[name])
        assert max2[name]<=min(widths)
    probes=list(csv.DictReader((R/'seed_sweep.csv').open()))
    live=[x for x in csv.DictReader((R/'first.csv').open()) if x['method']=='previous_history']
    rows=[]
    for source,events in [('history',live),('seeds',probes)]:
        for p in events:
            name=p['id'];idx=int(p['index'] if source=='history' else p['first_index'])
            d=d2[name][idx]
            row=dict(source=source,id=name,seed_index=p.get('seed_index',''),start_large=p.get('start_large',''),index=idx,large=int(4*d>=max2[name]))
            for j,u in limits[name].items():row['certified_'+str(j)]=int(4*d>=u)
            rows.append(row)
    write('bounds.csv',rows)
    for label,test in [('tracker',lambda r:r['source']=='history'),('all seeds',lambda r:r['source']=='seeds'),('large seeds',lambda r:r['start_large']=='1')]:
        sample=[r for r in rows if test(r)]
        print(label,len(sample),'large',sum(r['large'] for r in sample),'certified 1,2,4,8',*[sum(r['certified_'+str(j)] for r in sample) for j in [1,2,4,8]])
        assert all(r['large'] or not r['certified_8'] for r in sample)
if __name__=='__main__':main()

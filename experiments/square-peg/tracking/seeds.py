"""Exploratory one-refinement stress test. Each known previous square gets one vote."""
from analyse import *
def prepare():
    W=json.loads((R/'witnesses.json').read_text())
    with (R/'seeds.txt').open('w') as out:
        prev=None
        for c in json.loads((R/'inputs.json').read_text()):
            if c['level']==1:
                print(0,file=out)
            else:
                rows=W[prev['id']]
                print(len(rows),file=out)
                n=len(prev['xy'])
                for w in rows:
                    print(' '.join(repr(float((i+Q(t))/n)) for i,t in w),file=out)
            prev=c

def assess():
    W=json.loads((R/'witnesses.json').read_text())
    last={}
    rows=[]
    for c in json.loads((R/'inputs.json').read_text()):
        name=c['id'];data=polygon(c)
        ordered=[location([str(v) for pair in sq for v in pair]) for sq in W[name]]
        values={w:measure(w,data) for w in ordered}
        last[name]=(ordered,values,max(t[0] for t in values.values()),prev if c['level']>1 else None)
        prev=name
    restart={r['id']:int(r['index']) for r in csv.DictReader((R/'first.csv').open()) if r['method']=='history'}
    for row in (R/'probe.txt').read_text().splitlines():
        name,idx,pairs,*out=row.split()
        key=location(out)
        cur,vals,dmax,old=last[name]
        prior,pvalues,pm,_=last[old]
        prev=prior[int(idx)]
        prevd,prevh,_=pvalues[prev]
        d,h,_=vals[key]
        flag=2*h<prevh
        backup=cur[restart[name]]
        outkey=backup if flag and vals[backup][1]>h else key
        diag=vals[outkey][0]
        rows.append(dict(id=name,seed_index=int(idx),prior_id=old,start_large=int(4*prevd>=pm),
            start_ratio=math.sqrt(prevd/pm),prior_gap=float(prevh),first_index=cur.index(key),gap=float(h),
            ratio=math.sqrt(d/dmax),first_pairs=pairs,flag=int(flag),small=int(4*d<dmax),
            final_index=cur.index(outkey),final_small=int(4*diag<dmax),final_ratio=math.sqrt(diag/dmax)))
    write('seed_sweep.csv',rows)
    assert len(rows)==sum(len(last[p][0]) for k,(_,_,_,p) in last.items() if p)
    for subset in [rows,[p for p in rows if p['start_large']]]:
        print('Cases',len(subset),'flags, small, flagged small, final small, new losses, min %.5f'%min(p['final_ratio'] for p in subset),
            *[sum(p[k] for p in subset) for k in ('flag','small')],sum(p['flag']*p['small'] for p in subset),sum(p['final_small'] for p in subset),sum(p['final_small']*(1-p['small']) for p in subset))
if __name__=='__main__':
    import sys
    if 'prepare' in sys.argv:prepare()
    else:assess()

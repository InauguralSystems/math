"""Validate measured first hits against exact witnesses and the size threshold."""
from analyse import *
def main():
    W=json.loads((R/'witnesses.json').read_text())
    old={r['id']:r for r in csv.DictReader((R/'first.csv').open()) if r['method']=='previous_history'}
    samples=defaultdict(list)
    for row in (R/'certified_raw.txt').read_text().splitlines():
        name,m,r,pairs,extra,ns,ok,*key=row.split()
        samples[name,int(m)].append((int(ns)/1e6,int(pairs),int(extra),int(ok),location(key)))
    results=[]
    for c in json.loads((R/'inputs.json').read_text()):
        name=c['id'];data=polygon(c)
        width=Q(min(max(z)-min(z) for z in zip(*c['xy'])),c['scale'])
        ordered=[location([str(v) for pair in w for v in pair]) for w in W[name]]
        biggest=max(certificate(w,data)[1][0] for w in W[name])
        for m in [0,1]:
            t=samples[name,m]
            assert len(t)==10 and len({v[1:] for v in t})==1
            ms,pairs,extra,ok,key=t[0]
            j=ordered.index(key)
            d2=certificate(W[name][j],data)[1][0]
            assert m==ok and (not m or 4*d2>=2*width**2>=biggest)
            if m==0:assert j==int(old[name]['index']) and pairs==int(old[name]['pairs'])
            results.append(dict(id=name,method=['previous_history','certified'][m],pairs=pairs,restart_pairs=extra,
                    median_ms=st.median(v[0] for v in t),index=j,ratio=math.sqrt(d2/biggest),certified=ok))
    write('certified.csv',results)
    for m in ('previous_history','certified'):
        group=[r for r in results if r['method']==m]
        print(m,len(group),sum(r['pairs'] for r in group),sum(r['median_ms'] for r in group),min(r['ratio'] for r in group),[(r['id'],r['restart_pairs']) for r in group if r['restart_pairs']])
if __name__=='__main__':main()

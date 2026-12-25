from pathlib import Path
import math,csv,json,statistics as st
from collections import defaultdict
from fractions import Fraction as Q
from collect import location,R
from audit import polygon,certificate
def distance(t,u):
    d=abs(t-u)
    return min(d,1-d)
def measure(row,data):
    _,(d2,gap,order)=certificate([(i,str(t)) for i,t in row],data)
    n=len(data[0])
    times=[((i+t)/n)**4 for i,t in row]
    warp=max(distance(times[j],times[j+2]) for j in (0,1))
    return [d2,gap,warp]
def write(name,rows):
    with (R/name).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)

def main():
    cases=json.loads((R/'inputs.json').read_text())
    W=json.loads((R/'witnesses.json').read_text())
    samples=defaultdict(list)
    for row in ((R/'runs.txt').read_text()+(R/'retained.txt').read_text()).splitlines():
        name,mode,r,pairs,solves,nodes,ns,*coords=row.split()
        samples[name,int(mode)].append((int(ns)/1e6,int(pairs),int(solves),int(nodes),location(coords)))
    curves=[];result=[]
    names=['random','geometry','history','warped','previous_history','previous_geometry','guarded']
    modes=list(range(max(m for k,m in samples)+1))
    for case in cases:
        name=case['id']; f=case['family'];n=len(case['xy']);data=polygon(case)
        diam2=max((x-u)**2+(y-v)**2 for x,y in case['xy'] for u,v in case['xy'])
        diameter=math.sqrt(diam2)/case['scale']
        rows=[tuple((i,Q(q)) for i,q in w) for w in W[name]]
        measurements={w:measure(w,data) for w in rows}
        def best(j):
            return max(range(len(rows)),key=lambda k:measurements[rows[k]][j])
        big,hbig,wb=map(best,range(3))
        small=min(range(len(rows)),key=lambda k:measurements[rows[k]][0])
        def diag(k):
            return math.sqrt(measurements[rows[k]][0])
        base=dict(id=name,family=f,series=case['series'],level=case['level'],edges=n)
        curves.append(dict(**base,squares=len(rows),diameter=diameter,max_diag=diag(big),min_diag=diag(small),
                    max_relative=diag(big)/diameter,min_relative=diag(small)/diameter,
                    max_gap=float(measurements[rows[hbig]][1]),gap_of_smallest=float(measurements[rows[small]][1]),
                    max_gap_diam_ratio=diag(hbig)/diag(big),warp_opt_diam_ratio=diag(wb)/diag(big),
                    big_index=big,small_index=small,gap_index=hbig,warp_index=wb))
        for mode in modes:
            group=samples[name,mode]
            assert len(group)==7 and len({t[1:] for t in group})==1
            _,count,solves,visits,key=group[0]
            d2,gap,warp=measurements[key]
            eligible=n*(n+1)//2
            result.append(dict(**base,method=names[mode],pairs=count,pair_fraction=count/eligible,
               within_1pct=int(100*count<=eligible),nodes=visits,solves=solves,ms=st.median(t[0] for t in group),
               index=rows.index(key),first_diag=math.sqrt(d2),fraction_of_largest=math.sqrt(d2)/diag(big),
               got_largest=int(d2==measurements[rows[big]][0]),gap=float(gap),warp_gap=float(warp)))
    write('curves.csv',curves);write('first.csv',result)
    summ=[]
    for fam in list(dict.fromkeys(p['family'] for p in curves))+['all']:
        cc=[p for p in curves if fam=='all' or p['family']==fam]
        print(fam,len(cc),sum(p['squares'] for p in cc),'smallest of maxima, min gap, worst gap quality at max',*[round(min(p[key] for p in cc),4) for key in ('max_relative','max_gap','max_gap_diam_ratio')])
        for mode in modes:
            rows=[p for p in result if p['method']==names[mode] and (fam=='all' or p['family']==fam)]
            def med(k):return st.median(p[k] for p in rows)
            row=dict(family=fam,method=names[mode],cases=len(rows),median_pairs=med('pairs'),median_solves=med('solves'),
                within_1pct=sum(p['within_1pct'] for p in rows),largest=sum(p['got_largest'] for p in rows),
                worst_fraction=min(p['fraction_of_largest'] for p in rows),median_fraction=med('fraction_of_largest'),
                med_ms=med('ms'),total_pairs=sum(p['pairs'] for p in rows),sum_ms=sum(p['ms'] for p in rows))
            summ.append(row)
            print(row['method'],*[round(v,4) for v in list(row.values())[3:]])
    write('summary.csv',summ)
if __name__=='__main__':main()

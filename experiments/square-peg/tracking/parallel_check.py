import audit,multiprocessing,json,sys
from pathlib import Path
def one(args):
    case,hit=args
    return audit.check(case,hit,0)
if __name__=='__main__':
    r=Path('results')
    cases=json.loads((r/'inputs.json').read_text())
    h=json.loads((r/'witnesses.json').read_text())
    assert len(cases)==len(h)
    with multiprocessing.Pool(4) as pool:
        out=pool.map(one,[(c,h[c['id']]) for c in cases],chunksize=1)
    (r/'audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(cases),'polygons and',sum(x['count'] for x in out),'squares.')

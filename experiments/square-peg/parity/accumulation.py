"""Optional numerical illustration. The proof of infinitude is analytic, in the HTML."""
from mpmath import mp
import csv

if not __debug__:
    raise RuntimeError("Run without -O so all checks are enabled.")

mp.dps=110
i=mp.j
c=mp.pi/(2*mp.log(2))
g=1+i*c
q=(1-i)/2

def phase(z):
    return mp.arg(z)-c*mp.log(abs(z))

def run():
    last=None
    with open('accumulation.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['k','d','C_angle','side','ratio_d','residual_max'])
        for k in range(1,11):
            ref=2*k*mp.pi
            t=mp.exp((mp.arg(i*g)-ref)/c)/abs(g)
            d=mp.findroot(lambda h:phase(i*mp.sinh(g*h))-ref,(t*.98,t*1.02))
            m=-mp.log(abs(mp.cosh(g*d)))
            A=i*mp.exp(g*m)*mp.sinh(g*d)
            B=q*mp.exp(g*(m-d))
            C=mp.exp(g*m)*mp.cosh(g*d)
            D=i*q*mp.exp(g*(m+d))
            assert 0<abs(A)<abs(B)<abs(D)<1 and 0<mp.arg(C)<mp.pi/2
            residual=max(abs(A-B+C-D),abs(B-D-i*(A-C)),abs(abs(C)-1),
                         abs(A-mp.exp(g*mp.log(abs(A)))),
                         abs(B-mp.exp(g*mp.log(abs(B)))),
                         abs(D-i*mp.exp(g*mp.log(abs(D)))))
            assert residual<mp.mpf('1e-96')
            w.writerow([k,mp.nstr(d,26),mp.nstr(mp.arg(C),26),mp.nstr(abs(B-A),26),mp.nstr(d/last,22) if last is not None else '',mp.nstr(residual,6)])
            last=d
    print('Checked ten illustrative roots. All residuals below 1e-96 at 110-digit precision.')
if __name__=='__main__': run()

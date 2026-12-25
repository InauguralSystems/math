import math as m,cmath as cm,itertools as it
from scipy.optimize import brentq
pi=m.pi
c=pi/(2*m.log(2))
def z(r):return r*cm.exp(1j*c*m.log(r))
def phase(w):return (cm.phase(w)-c*m.log(abs(w)))%(2*pi)
for j,k,l in it.product(range(2),repeat=3):
 A=(1j)**j
 def q(t):
  C=(1j)**k *z(m.exp(t))
  D=((1-1j)*A+(1+1j)*C)/2
  B=((1+1j)*A+(1-1j)*C)/2
  return A,B,C,D
 def f(t):
  D=q(t)[-1]
  if D==0:return 1
  y=D / ((1j)**l *z(abs(D)))
  return y.imag
 prev=-9.1
 for i in range(-9000,9001):
  t=i*.001
  if f(prev)==0 or f(prev)*f(t)<0:
   r=brentq(f,prev,t)
   _,B,C,D=q(r)
   if abs(B)<1e-8 or abs(D)<1e-8: continue
   if abs(D-(1j)**l*z(abs(D)))<1e-6 and abs(A-B)>1e-6 and abs(B)/max(1,abs(D),abs(C))>1:
    print(j,k,l, 'C,b,d', *(round(abs(v),8) for v in [C,B,D]),'angle',phase(B),'allow',abs(B)/max(1,abs(D),abs(C)),A,B,C,D)
  prev=t

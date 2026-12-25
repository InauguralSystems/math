import numpy as np
from scipy.optimize import differential_evolution
def g(x):return np.maximum(2-abs(x)*5/12,2.005-np.maximum((2-x)*5/17,(x-2)*5/7))
def margin(P):
 x,y=P
 return np.minimum(np.minimum(3+x,4.2-x),np.minimum(y,g(x)-y))
def opt(x,y,alpha):
 O=np.array([x,y])[:,None]
 def obj(v):
  z,a,b=v.reshape(3,-1)
  A=O+a*np.array([np.cos(z),np.sin(z)])
  D=O+b*np.array([np.cos(z+alpha),np.sin(z+alpha)])
  J=np.array([D[1]-A[1],A[0]-D[0]])
  return -np.minimum.reduce([-margin(A),-margin(D),margin(A+J),margin(D+J)])
 r=differential_evolution(obj,[(0,6.2831853072),(.05,8),(.05,8)],vectorized=True,updating='deferred',seed=120,polish=False,maxiter=170,popsize=45)
 return -r.fun,r.x
if __name__=='__main__':
 for x in [0,1,1.65,2]:
  for al in [135,155,175,180,185,205,225]:
   m,v=opt(x,.96,al*np.pi/180)
   print(x,al,round(m,6),v)

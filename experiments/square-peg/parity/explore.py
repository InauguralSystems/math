import numpy as np
c=np.pi/(2*np.log(2));l=np.hypot(c,1);T=2*l+np.pi/2;p=l/T
def curve(t):
 t=t%1
 r=np.minimum(t,1-t)/p
 v=r*np.exp(1j*c*np.log(np.maximum(1e-100,r)))
 return np.where(t<p,v,np.where(t>1-p,1j*v,np.exp(1j*T*(t-p))))
def f(v):
 r=abs(v)
 return np.maximum(r-1,r*(1/np.sqrt(2)-np.cos(np.angle(v)-c*np.log(np.maximum(1e-100,r))-np.pi/4)))
def G(t,dt):
 a,b=curve(t),curve(t+dt)
 return f(a+1j*(b-a))+1j*f(b+1j*(b-a))
def w(z):
 return round(np.angle(np.roll(z,-1)/z).sum()/(2*np.pi))
if __name__=='__main__':
 t=np.arange(2**16)/2**16
 for d in np.arange(.26,.36,.002):
  g=G(t,d)
  print('%7.4f %2d %.7f %.7f'%(d,w(g),np.min(abs(g)),t[np.argmin(abs(g))]))

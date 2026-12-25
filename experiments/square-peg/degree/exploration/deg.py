from probe import *
def altclassify(data,minr=.7,show=True):
 x,_,sc,edges=data
 groups=inspect(data,False,minr)
 n=len(x)
 ill=[(set(g),list(coord(l,data) for l in g)) for g in groups]
 A=np.array([[1,-1,1,-1],[-1j,1,1j,-1]],complex)
 H=np.r_[[.32855,-.7472,.65023,.32736]]
 signed=[]
 for k,(g,zs) in enumerate(ill):
  if min(min(map(abs,v)) for v in zs)==0:
   if show: print('family 0')
   continue
  count=0
  ct=0
  for l in g:
   order=list(l)
   zz=coord(order,data)
   cn=sum(zz)/4
   angles=[(np.angle((p-cn)/(zz[0]-cn))+.5)%(2*np.pi) for p in zz]
   order=[order[k] for k in np.argsort(angles)]
   from itertools import product
   for choice in product(*[[(r,t)]+([] if t else [(r-1,1)]) for r,t in order]):
    dz=[complex(*edges[r][2])/sc for r,t in choice]
    Z=A*np.array(dz).reshape(1,4)
    M=np.array([Z[0].real,Z[0].imag,Z[1].real,Z[1].imag])
    det=np.linalg.det(M)
    if abs(det)<1e-8: continue
    sol=np.linalg.solve(M,H)
    if all((t>0 or y>0) and (t<1 or y<0) for y,(r,t) in zip(sol,choice)):
     count+=round(np.sign(det));ct+=1
  if show: print('group', k, 'size',len(g), 'degree',count,'ct',ct,'first',np.round(zs[0],3))
  signed.append((k,count,ct))
 return groups,signed
if __name__=='__main__':
 for a in [1,.75,1.25]:
   print('a',a)
   altclassify(get([a*(1+1j)],N=14))

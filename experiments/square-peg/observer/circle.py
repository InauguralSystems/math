"""Integer check of the alternating four crossing boxes."""
from itertools import permutations,product
def phi(a,b,c,d):
    z,w=a+c-b-d,1j*(b-a)-(d-a)
    return [int(v) for v in [z.real,z.imag,w.real,w.imag]]
def matrix(v):
    return list(zip(*(phi(*(v[j] if j==i else 0 for j in range(4))) for i in range(4))))
def det(T):
    from math import prod
    return sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))*prod(T[i][p[i]] for i in range(4)) for p in permutations(range(4)))
u=[1j**j*(-(-1)**j+3j) for j in range(4)]
T=matrix(u)
N=matrix([1j*z for z in u])
print('det(T)',det(T))
R=[[7,-5,25,-35],[5,-7,35,-25],[25,-35,7,-5],[35,-25,5,-7]]
assert abs(det(T))==96
for i,j in product(range(4),repeat=2):
    assert sum(T[i][k]*R[k][j] for k in range(4))==24*N[i][j]
for s in product((-1,1),repeat=4):
    y=[sum(a*b for a,b in zip(r,s)) for r in R]
    assert max(map(abs,y))<=72
    if max(map(abs,y))==72:print('extreme',s,y)
print('All 16 transverse extremes checked.')

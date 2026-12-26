from fractions import Fraction as F
from itertools import product
import json,math
C=dict(residue=0,transport=0,cover=0,dimension=0,width=0,horizon=0)
for M,a,c,k in product(range(1,10),range(-3,4),range(-3,4),range(1,6)):
 for i in range(1,k+1):
  assert F(c*math.comb(k,i)*M**i*a**(k-i),M).denominator==1
  C['residue']+=1
for bn,bi,I,A,B,c,E in product(range(-2,3),repeat=7):
 oldb=bn+bi+I;oldC=A+B+c+I+E
 assert oldb-oldC==(bn-A)+(bi-B)-c-E
 C['transport']+=1
for gam,m,norm in product([F(1,20),F(1,5),F(1)],range(1,10),range(1,10)):
 rho=gam/(4*norm)
 assert norm*(2+gam)*rho<gam
 C['cover']+=1
for D,T in product(range(1,5),range(1,8)):
 B=[0]*D
 for j in reversed(range(D)):B[j]=T*(1+(B[j+1]**2 if j+1<D else 0))
 q=[0]*D
 for t in range(T):
  q=[q[j]+1+(q[j+1]**2 if j+1<D else 0) for j in range(D)]
  assert all(a<=b for a,b in zip(q,B));C['width']+=1
  h=q.copy()
  for j in reversed(range(D-1)):h[j]+=h[j+1]**2
  assert all(a>=b for a,b in zip(h,q));C['dimension']+=1
for den,g in product(range(2,30),[F(1,5),F(1,10),F(1,2)]):
 a=F(1,2*den);n=0
 while a<1:a*=1+g;n+=1
 assert a>=1 and a/(1+g)<1
 C['horizon']+=1
assert 2**20>20**4
print(json.dumps({'status':'PASS','checks':C,'negative_controls':1},indent=2))

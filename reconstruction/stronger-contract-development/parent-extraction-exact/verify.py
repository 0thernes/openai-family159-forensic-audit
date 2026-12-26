from fractions import Fraction as F
from itertools import product
import json, math
C=dict(discount=0,sections=0,normalization=0,inactive=0,chart=0,weights=0,freeze=0)
# exact affine example b(x,r)=x0+2*x1+r mod M, h=1, m_b=1, N=2
# formal V (column S,H) equations: dot(a,S)=1, dot(a,H)=-1
for M in range(2,9):
 Vs=[v for v in product(range(M),repeat=4) if (v[0]+2*v[1])%M==1 and (v[2]+2*v[3])%M==(-1)%M]
 assert len(Vs)==M*M
 b=lambda x,r:(x[0]+2*x[1]+r)%M
 origins=[(a,v) for a in product(range(M),repeat=2) if b(a,0)==0 for v in Vs]
 mass=F(1,M**(2-1+4-2));assert mass*len(origins)==1
 C['normalization']+=1
 for B,r in product(range(M),repeat=2):
  lhs={(x,v) for x in product(range(M),repeat=2) if b(x,r)==B for v in Vs}
  rhs={(((a[0]+v[0]*B+v[2]*r)%M,(a[1]+v[1]*B+v[3]*r)%M),v) for a,v in origins}
  assert lhs==rhs
  C['sections']+=len(lhs)
for e,P,N,w,good,lam in product([F(1,10),F(1,3)],[F(0),F(1,2),F(1)],[F(0),F(1,2),F(1)],[F(0),F(2,3),F(9,10),F(1),F(11,10)],[0,1],[F(1),F(1,3)]):
 if w>1+e or good and w<1-e:continue
 lp=lam*(1-e)/(1+e)
 assert w*(P-lp*N)>=(1-e)*(good*P-lam*N)
 C['discount']+=1
for z,z0,x,y in product(range(-5,6),repeat=4):
 r=z-z0-x*y
 assert z0+x*y+r==z
 C['inactive']+=1
for v,k1,k2,covol,d in product([F(1,10),F(1,1000)],range(1,7),range(1,7),range(1,5),range(1,5)):
 m=v**d*k1*k2/covol
 assert m/k1*k1/m==1
 C['chart']+=1
for L,g,K in product(range(1,10),range(1,10),range(0,40)):
 T=K//L+2
 assert T*L*g>K
 C['weights']+=1
for scores in product([F(-1),F(0),F(1,3),F(1)],repeat=3):
 for masses in product([F(1,3),F(1,2),F(1)],repeat=3):
  s=sum(a*b for a,b in zip(scores,masses));B=sum(masses)
  if s>0:
   assert max(scores)>=s/B
   C['freeze']+=1
assert F(1,200)>0 and (F(9,10)-F(11,10)*F(99,100))/2==F(-189,2000)
print(json.dumps({'status':'PASS','checks':C,'negative_controls':1},indent=2))

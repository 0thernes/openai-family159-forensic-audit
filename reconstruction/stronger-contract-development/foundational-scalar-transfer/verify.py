from itertools import product,combinations
from fractions import Fraction as F
from math import comb
import json
C=dict(prime=0,anova=0,marginal=0,conditional=0,transport=0)
for l,a in [(2,1),(2,2),(3,1),(3,2),(5,1)]:
 q=l**a
 for xi in range(1,q):
  order=q//__import__('math').gcd(q,xi)
  assert F(sum(xi*v%q==0 for v in range(q)),q)==F(1,order)<=F(1,l)
  C['prime']+=1
bits=list(product(range(2),repeat=3));subs=[s for k in range(4) for s in combinations(range(3),k)]
for vals in product([0,1],repeat=8):
 def avg(S,x):return F(sum(v for u,v in zip(bits,vals) if all(u[i]==x[i] for i in S)),2**(3-len(S)))
 def proj(S,x):return sum((-1)**(len(S)-len(T))*avg(T,x) for k in range(len(S)+1) for T in combinations(S,k))
 P={S:[proj(S,x) for x in bits] for S in subs}
 assert all(sum(P[S][j] for S in subs)==v for j,v in enumerate(vals))
 for S,T in product(subs,repeat=2):
  if S!=T:assert sum(a*b for a,b in zip(P[S],P[T]))==0;C['anova']+=1
 for b in range(3):
  mass=F(sum(vals),8);pt=[sum(P[S][j] for S in subs if len(S)<=b) for j in range(8)]
  A=F(sum(x*x for x in pt),8)
  assert A==F(sum(x*y for x,y in zip(pt,vals)),8) and A<=2*mass
  C['marginal']+=1
# exact reference mass conditional on inside coordinates, all inside projections recover indicator coupling
for X,Y in product(range(2),repeat=2):
 f=[int(x==X) for x in range(2)];g=[int(y==Y) for y in range(2)]
 a,b=F(sum(f),2),F(sum(g),2)
 direct=F(sum(u*v for u,v in zip(f,g)),2)
 assert a*b+F(sum((u-a)*(v-b) for u,v in zip(f,g)),2)==direct
 C['conditional']+=1
for M0,d0,k,D0 in product(range(1,8),repeat=4):
 M1=M0*k
 for alpha in range(1,4):
  c=F(1,D0)*F(M1,M0*d0)**alpha
  assert (D0*d0**3)%c.denominator==0
  C['transport']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

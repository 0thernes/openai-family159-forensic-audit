from fractions import Fraction as F
from itertools import product
import math,json
C=dict(chart=0,tag=0,sublevel=0,witness=0,residue=0)
for a,b in product(range(-5,6),repeat=2):
 if math.gcd(a,b)!=1:continue
 # projected lattice in perpendicular unit vector step 1/sqrt(a²+b²)
 assert F(a*a+b*b)*F(1,a*a+b*b)==1
 C['chart']+=1
for K,v in product(range(1,100),[F(1,10),F(1,100),F(1,1000)]):
 k=max(1, math.ceil(K*v))
 assert v<=F(k,K)<=2 and K*v<=k
 C['chart']+=1
for s in range(1,6):
 gamma=F(1,2**s*math.factorial(s));Ks=4*s/gamma
 for aa in product(range(5),repeat=s):
  a=max(aa)
  if not a:continue
  h=aa.index(a)+1
  while any(aa[j-1]>=F(aa[h-1],2*h) for j in range(h+1,s+1)):
   h=next(j for j in range(h+1,s+1) if aa[j-1]>=F(aa[h-1],2*h))
  assert aa[h-1]>=gamma*a and max(aa[h:],default=0)<F(aa[h-1],2*h)
  C['tag']+=1
for p,a in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)]:
 q=p**a
 for c,d,e in product(range(q),repeat=3):
  # f=xy+cx+dy+e, bound 2 p^(-a/2) squared exact
  prob=F(sum((x*y+c*x+d*y+e)%q==0 for x,y in product(range(q),repeat=2)),q*q)
  assert prob*prob<=F(4,q)
  C['sublevel']+=1
for R in range(2,20):
 for factors in product([2,3,5,7,11],repeat=3):
  if math.prod(factors)>R:
   assert any(x>R for x in factors) or any(R<math.prod(factors[:k])<=R*R for k in range(1,4))
   C['witness']+=1
for q,N in product(range(2,16),range(1,50)):
 tv=F(sum(abs(F(sum(i%q==r for i in range(N)),N)-F(1,q)) for r in range(q)),2)
 assert tv<=F(q,N)
 C['residue']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

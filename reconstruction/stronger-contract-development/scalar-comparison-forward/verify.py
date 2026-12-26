from itertools import product,combinations
from fractions import Fraction as F
import math,json
C=dict(incidence=0,normalization=0,flags=0,forward=0,threshold=0)
for q,d in product(range(2,9),range(1,4)):
 for x in product(range(q),repeat=d):
  assert F(sum(q**d*(x==b) for b in product(range(q),repeat=d)),q**d)==1
  C['incidence']+=1
for v,w,k1,k2,c in product([F(1,10),F(1,100)],range(1,5),range(1,8),range(1,8),range(1,5)):
 m=v**w*k1*k2/c
 assert v**w/c/m*k1==F(1,k2)
 C['normalization']+=1
pr=[2,3,5,7,11,13,17]
for bits in product([0,1],repeat=len(pr)):
 B=[p for p,b in zip(pr,bits) if b];P=math.prod(B)
 for T in range(2,51):
  trunc=sum((-1)**len(s) for k in range(len(B)+1) for s in combinations(B,k) if math.prod(s)<=T)
  exact=int(P==1)
  if P<=T:assert trunc==exact
  else:
   assert abs(trunc-exact)<=1+T
   assert any(p>T for p in B) or any(T<math.prod(s)<=T*T for k in range(len(B)+1) for s in combinations(B,k))
  C['flags']+=1
for D in range(1,21):
 for e in [F(1,1000),F(1,10000)]:
  a=F(1,3);t=1-D*e
  for j in range(D):t=(1-e)*t-e
  s=a*t
  for j in range(D):s=(1-e)*s-e*a
  assert s>=a*(1-5*D*e)
  C['forward']+=1
for Y in product([F(0),F(1,4),F(1,2),F(3,4),F(1)],repeat=4):
 a=F(1,2);eta=F(1,8);mean=sum(Y)/4
 if mean>=(1-eta)*a:
  assert F(sum(y>=(1-2*eta)*a for y in Y),4)>=eta*a
  C['threshold']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

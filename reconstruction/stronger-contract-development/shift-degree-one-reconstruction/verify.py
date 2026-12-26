from fractions import Fraction as F
from itertools import product
import json,math
C=dict(moment=0,positivity=0,drc=0,peel=0,jensen=0,round=0)
# normalized rational cyclic arrays; arbitrary signed controls
N=3; S=(0,1)
for A in product(range(-1,2),repeat=N):
 corr=lambda t: F(sum(A[(x+t)%N]*A[x] for x in range(N)),N)
 for j in range(1,5):
  lhs=sum(corr(a-b)**j for a,b in product(S,repeat=2))/len(S)**2
  rhs=sum(F(sum(math.prod(A[(s-t)%N] for t in ts) for s in S),len(S))**2 for ts in product(range(N),repeat=j))/N**j
  assert lhs==rhs and lhs>=0
  C['positivity']+=1
 for B in product(range(-1,2),repeat=N):
  conv=lambda t:F(sum(A[x]*B[(t-x)%N] for x in range(N)),N)
  cb=lambda t:F(sum(B[(x+t)%N]*B[x] for x in range(N)),N)
  for j in [1,2]:
   lhs=sum(conv(a+b)**(2*j) for a,b in product(S,repeat=2))/len(S)**2
   aa=sum(corr(a-b)**(2*j) for a,b in product(S,repeat=2))/len(S)**2
   bb=sum(cb(a-b)**(2*j) for a,b in product(S,repeat=2))/len(S)**2
   assert lhs*lhs<=aa*bb
   C['moment']+=1
for Q in product(range(3),repeat=N):
 for a,b in product(range(N),repeat=2):
  M=2
  pair=F(sum(Q[(t+a)%N]*Q[(t+b)%N] for t in range(N)),N*M*M)
  for q in [1,2,3]:
   exact=sum(math.prod(F(Q[(t+a)%N]*Q[(t+b)%N],M*M) for t in ts) for ts in product(range(N),repeat=q))/N**q
   assert exact==pair**q
   C['drc']+=1
# perfect fourth-powers enable integer/rational potential exact
for r in range(1,7):
 for s in range(r+1,10):
  u=F(s**4); rem=F(r**4); b=F(1,64); u1=(u-rem)/b;K=u1/u
  if K>=16:
   # exact theta inequality after raising positive quantities to fourth power
   assert F(s-r)**4>=F(1,4)**4*K**3*b**4*u1
   C['peel']+=1
for x in range(0,11):
 assert F(1+x*x,2)-x==F((x*x-1)**2,2*(1+x)**2)
 C['jensen']+=1
for a,b in product([F(0),F(1,4),F(1,2),F(3,4),F(1)],repeat=2):
 if 2*a+b<=1:
  for l in [F(1,2),F(3,4),F(9,10)]:
   assert a+l*b<=max(F(1,2),l)
   C['round']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

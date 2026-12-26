from fractions import Fraction as F
from itertools import product
import math,json
C=dict(clear=0,unique=0,potential=0,discount=0,rank=0)
for a,c,r,k in product(range(1,9),range(-5,6),range(-3,4),range(1,5)):
 for j in range(1,k+1):
  assert F(c*math.comb(k,j)*r**(k-j)*a**j,a).denominator==1
  C['clear']+=1
for i in range(-4,5):
 for j in range(-3,4):
  for r in [F(-1,3),F(-1,4),F(0),F(1,3)]:
   if i!=j:assert not(-F(1,4)<=r+i-j<=F(1,4))
   C['unique']+=1
for dims in product(range(5),repeat=4):
 for h in range(4):
  if not dims[h]:continue
  after=list(dims);after[h]-=1
  if h:after[h-1]+=1
  assert sum(after)<=sum(dims) and sum((i+1)*v for i,v in enumerate(after))<sum((i+1)*v for i,v in enumerate(dims))
  C['potential']+=1
for s in range(1,12):
 for t in [F(1,10*s),F(1,2*s)]:
  assert (1-t)**(s+1)>=1-(s+1)*t
  C['discount']+=1
for d0,d,D in product(range(10),range(10),range(10)):
 if D<=d:
  assert d0+(d-D)+D==d0+d
  C['rank']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

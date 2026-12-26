from fractions import Fraction as F
from itertools import product
import math,json
C=dict(telescope=0,kernel=0,deficit=0,crt=0,gap=0)
for xs in product([F(0),F(1,2),F(1),F(2)],repeat=4):
 for c in [F(1),F(3,2)]:
  assert math.prod(xs)-c**len(xs)==sum(c**i*(x-c)*math.prod(xs[i+1:]) for i,x in enumerate(xs))
  C['telescope']+=1
for u,v in product([F(0),F(1,3),F(1),F(2)],repeat=2):
 for b in [F(0),F(1,2),F(1)]:
  # evaluate rational square-root-free expectation by cancelling cross sign terms
  assert (1+b*(u-1))*(1+b*(v-1))+b*(1-b)*(u-1)*(v-1)==1-b+b*u*v
  assert (1+b*(u-1))*(1+b*(v-1))-b*(1-b)*(u-1)*(v-1)==1+b*(u+v-2)+(2*b*b-b)*(u-1)*(v-1)
  C['kernel']+=2
 assert F(3,8)+F(3,8)*u+F(3,8)*v-F(1,8)*u*v==1+F(1,4)*(u+v-2)-F(1,8)*(u-1)*(v-1)
 C['kernel']+=1
for t in [F(i,100) for i in range(1,100)]:
 assert F(9,8)*(1-t/18)-F(1,8)*(1-t)==1+t/16
 C['deficit']+=1
for N in [35,77,143]:
 for i,j in [(1,2),(1,3),(2,3)]:
  assert len({((x+i*d)%N,(x+j*d)%N) for x,d in product(range(N),repeat=2)})==N*N
  C['crt']+=N*N
for s in range(1,20):
 for t in [F(1,100),F(1,2*s)]:
  assert (1-t)**s>=1-s*t
  C['gap']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

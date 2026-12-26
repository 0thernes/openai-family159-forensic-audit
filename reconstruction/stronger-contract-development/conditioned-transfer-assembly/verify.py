from itertools import product
from fractions import Fraction as F
import json,math
C=dict(slot=0,prune=0,telescope=0,budget=0)
for M,b in product(range(1,10),range(1,10)):
 q=16*M*b
 # two admissible local residuals with |r-r'|<=2/q, y,y' in (-1/4,1/4)
 for a,c in product(range(-2,3),repeat=2):
  for y,z in product([F(-1,5),F(0),F(1,5)],repeat=2):
   diff=M*b*F(a-c,2*q)-y+z
   assert abs(diff)<1
   if diff.denominator==1:assert diff==0
   C['slot']+=1
for delta,P,N,lam in product([F(1,10),F(1,4),F(1,2)],[F(0),F(1),F(2)],[F(0),F(1),F(2)],[F(1),F(1,2)]):
 for a,b in product([1-delta,1+delta],repeat=2):
  S=a*P-lam*b*N
  assert P-lam*(1-delta)/(1+delta)*N>=S/(1+delta)
  C['prune']+=1
for A,B in product(product([F(1),F(2),F(3)],repeat=3),repeat=2):
 eta=max(abs(a-b) for a,b in zip(A,B));M=max(*A,*B)
 assert abs(math.prod(A)-math.prod(B))<=3*M*M*eta
 C['telescope']+=1
for p,c in product(range(2,5),range(2,4)):
 # log-exponent envelope recurrence, test smaller depth to avoid giant integers
 x=p+2
 for n in range(1,4):
  x=(x+2)**c
  assert x<=(p+2)**((2*c)**n)
  C['budget']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))

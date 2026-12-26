from fractions import Fraction as F
from itertools import product
import json
C=dict(surplus=0,accum=0,regular_constants=0,overlap=0)
# Exact sorted atomic sweep, rational masses and lengths. Compare explicit bad interval pieces by midpoint in each affine region.
for masses in product([F(0),F(1,3),F(1),F(5,2)],repeat=4):
 positions=[F(1,2),F(1),F(7,4),F(5,2)]
 aa,bb=F(0),F(3)
 for slope in [F(1,2),F(1),F(7,3),F(7)]:
  prev=bb;R=F(0);length=F(0)
  for z,m in reversed(list(zip(positions,masses))):
   gap=prev-z; pos=min(gap,R/slope); length+=pos; R=max(F(0),R-slope*gap)+m;prev=z
  gap=prev-aa;length+=min(gap,R/slope);R=max(F(0),R-slope*gap)
  assert slope*length+R==sum(masses) and slope*length<=sum(masses)
  C['surplus']+=1
  # Direct piecewise union: each atom-free gap, endpoint candidate constants fixed.
  direct=F(0); endpoints=[aa]+positions+[bb]
  for lo,hi in zip(endpoints,endpoints[1:]):
   intercepts=[sum(m for z0,m in zip(positions,masses) if lo<z0<=z)-slope*z for z in positions if z>=hi]
   if intercepts:
    cut=-max(intercepts)/slope
    direct+=max(F(0),hi-max(lo,cut))
  assert direct==length
  C['accum']+=1
assert F(121,288)==F(1,2)*F(11,12)**2 and F(4)*F(288,121)<10 and 10**2<2**7
# Bernoulli lower and upper binomial <= exp(7/12)<2 independently upper bound via rational sum.
for D in range(1,40):
 for a in [F(0),F(1,24*D),F(1,12*D)]:
  assert (1-a)**(7*D)>=1-12*D*a
  assert (1+a)**(7*D)<=1+12*D*a
  C['regular_constants']+=1
# finite overlap identity for uniform set and translations; exact L1 normalization.
for N in range(2,8):
 for mask in product([0,1],repeat=N):
  if not any(mask):continue
  m=sum(mask)
  for z in range(N):
   overlap=sum(mask[i] and mask[(i-z)%N] for i in range(N))
   tv=sum(abs(F(mask[i],m)-F(mask[(i-z)%N],m)) for i in range(N))
   assert tv==2*(1-F(overlap,m));C['overlap']+=1
print(json.dumps({'status':'PASS','checks':C,'proof_scope':'exact finite tests; analytic regularity existence is in README'},indent=2))

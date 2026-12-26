from fractions import Fraction as F
import random,itertools,json
from math import prod,ceil
rng=random.Random(159);checks=dict(cube_count=0,grid_basis=0,horizontal_residual=0,square_lattice=0,square_quotient=0,adjoint_bound=0,overlap=0,separation=0)
def bch(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2]+F(a[0]*b[1]-a[1]*b[0],2))
def neg(a):return tuple(-x for x in a)
for T,j in itertools.product(range(1,8),range(1,5)):
 # Count via min/max possible cube offsets (= sum positive and negative increments), exact.
 C=sum(max(0,T-sum(abs(h) for h in hs)) for hs in itertools.product(range(-T+1,T),repeat=j));c=F(1,2*(4*j)**j);assert c*T**(j+1)<=C<=T**(j+1);checks['cube_count']+=1
for _ in range(500):
 l=2*rng.randrange(1,8);q=rng.randrange(1,8);p=rng.randrange(1,8);A=F(p,q);Ai=1/A;L=l*A.denominator*Ai.denominator;x=L*rng.randrange(-50,51);assert (A*x)%l==0;v=F(rng.randrange(-20,21),l)*Ai;assert (L*v)%1==0;checks['grid_basis']+=1
 # Horizontal split nearest grid, arbitrary large integer/rational numerator, no vertical correction.
 t=tuple(F(rng.randrange(-100000,100001),rng.randrange(1,8)) for i in range(2));m=tuple(l*round(x/l) for x in t);e=tuple(x-y for x,y in zip(t,m));assert all(z%l==0 for z in m) and all(abs(z)<=F(l,2) for z in e)
 # Shifted path has t+b in horizontal direction; subtract ε and γ using exact BCH.
 b=tuple(F(rng.randrange(-10,11)) for i in range(3));gshift=(b[0]+t[0],b[1]+t[1],F(rng.randrange(-20,21)));u=bch(bch(neg(e+(0,)),gshift),neg(m+(0,)));assert u[:2]==b[:2];checks['horizontal_residual']+=1
 # H coordinates X=(x,y,z), Y=(0,0,r); quotient kills diagonal z; use arbitrary deep lattice squares.
 a=tuple(l*rng.randrange(-5,6) for i in range(4));b=tuple(l*rng.randrange(-5,6) for i in range(4));A1,A2=(a[0],a[1],a[2]+a[3]),a[:3];B1,B2=(b[0],b[1],b[2]+b[3]),b[:3];C1,C2=bch(A1,B1),bch(A2,B2);out=C2+(C1[2]-C2[2],);assert C1[:2]==C2[:2] and all(v%l==0 for v in out);checks['square_lattice']+=1
 assert out[0]==a[0]+b[0] and out[1]==a[1]+b[1] and out[3]==a[3]+b[3];checks['square_quotient']+=1
 # Ad_e acts by z -> z+e_x y-e_y x. Bound with L1 norm ≤1+l (coarser KdL).
 v=tuple(F(rng.randrange(-20,21)) for i in range(3));ad=(v[0],v[1],v[2]+e[0]*v[1]-e[1]*v[0]);assert sum(map(abs,ad))<=(1+l)*sum(map(abs,v));checks['adjoint_bound']+=1
 # Separation: rational nonzero annihilator image at least reciprocal common denominator.
 d0=rng.randrange(1,20);b=F(rng.randrange(-20,21),d0);a=-b;ifalse=abs(a)<F(1,d0)
 if ifalse:assert b==0
 checks['separation']+=1
# Overlap identity exact for random bounded real f on 1D intervals.
for _ in range(100):
 T=rng.randrange(2,20);f=[F(rng.randrange(-9,10),9) for i in range(T)];rho=abs(sum(f)/T);total=F(0)
 for h in range(1-T,T):
  total+=sum(f[t]*f[t+h] for t in range(T) if 0<=t+h<T)/T**2
 assert total==rho**2;checks['overlap']+=1
print(json.dumps(dict(checks=checks,total=sum(checks.values())),indent=2))

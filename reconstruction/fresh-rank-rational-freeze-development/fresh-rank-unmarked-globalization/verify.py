from fractions import Fraction as F
from pathlib import Path
import subprocess,random,hashlib,json,math
ROOT=Path(__file__).parent
repo=__import__("os").environ["FAMILY159_UPSTREAM"]
pin='3344da59991ed94f9ba711217b29c1d760badfa6'
source='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/07-lifting.tex'
blob=subprocess.check_output(['git','-C',repo,'show',pin+':'+source])
assert b'lifting:candidate-globalization' in blob and b'lifting:candidate-major' in blob
rng=random.Random(15974); checks=0
for _ in range(1000):
 d=rng.randrange(1,7); q=rng.randrange(1,50); x=rng.randrange(-100,101); c=[F(rng.randrange(-99,100),rng.randrange(1,30)) for j in range(d+1)]
 # translated polynomial coefficients by binomial theorem; degree-d top unaffected apart from scale.
 cc=[sum((c[k]*math.comb(k,j)*x**(k-j)*q**j for k in range(j,d+1)),F(0)) for j in range(d+1)]
 assert cc[d]==c[d]*q**d
 t=rng.randrange(-100,101); assert sum(cc[j]*t**j for j in range(d+1))==sum(c[j]*(x+q*t)**j for j in range(d+1)); checks+=2
 r=[rng.randrange(-100,101) for j in range(d+1)]; u=rng.randrange(-99,100); v=u+q*rng.randrange(-100,101)
 assert (sum(r[j]*u**j for j in range(d+1))-sum(r[j]*v**j for j in range(d+1)))%q==0; checks+=1
 H=rng.randrange(2,200); delta=F(rng.randrange(1,101),101); T=delta*H/q
 B=rng.randrange(1,100); slow=F(B,1)/T**d
 assert slow/q**d*H**d==B/delta**d; checks+=1
 # Heisenberg exponential coordinates, pure grade-two updates add; grade-one unchanged.
 def mul(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2]+F(a[0]*b[1]-a[1]*b[0],2))
 def inv(a): return tuple(-z for z in a)
 E,Z,R=[tuple(F(rng.randrange(-20,21),rng.randrange(1,12)) for _ in range(3)) for k in range(3)]
 s,t=F(rng.randrange(-20,21),7),F(rng.randrange(-20,21),11)
 old=mul(mul(inv(E),Z),inv(R)); new=mul(mul(inv(mul(E,(0,0,s))),Z),inv(mul((0,0,t),R)))
 assert new[:2]==old[:2] and new[2]==old[2]-s-t; checks+=1
result={'source_commit':pin,'source_file':source,'source_sha256':hashlib.sha256(blob).hexdigest(),'checks':checks,'scope':'ordinary major recovery algebra and unmarked-globalization specialization; conditional analytic, no Lean'}
(ROOT/'result.json').write_bytes((json.dumps(result,indent=2)+'\n').encode('utf-8'))
print(json.dumps(result))

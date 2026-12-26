import hashlib,itertools as it,json,random,subprocess
from fractions import Fraction as F
from pathlib import Path
repo=__import__("os").environ["FAMILY159_UPSTREAM"]
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"sections/01-setup.tex":"9d6af736019f72b0504b97381a9037450e53b5b0","foundations/05-constrained.tex":"fe92f7a4d7314aa72a89c2df67fcb805828333e5","foundations/06-transfer.tex":"bf4341fc5a6d74a7d92b0b5feb92b7024aa78082","foundations/07-lifting.tex":"481d05ad8a9f7d255c59d6125e1ba4b758295556","foundations/05-sampling.tex":"349ce4df8f73ef04e8ea500733e77416df897231"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159);checks=0
def prod(xs):
 n=1
 for x in xs:n*=x
 return n
for H in range(1,101):
 for k in range(-H-1,H+1):
  assert F(len(set(range(H))^set(range(k,k+H))),H)==2*min(F(1),F(abs(k),H));checks+=1
# finite collision for any nonzero direction and integer equation: condition all but one
for _ in range(3000):
 ell=rng.randrange(1,6);d=[rng.randrange(-6,7) for j in range(ell)]
 if not any(d):d[0]=1
 j=next(i for i,v in enumerate(d) if v)
 vs=[rng.randrange(-10,11) for i in range(ell)]
 assert sum(1 for t in range(-10,11) if sum(x*y for i,(x,y) in enumerate(zip(vs,d)) if i!=j)+t*d[j]==0)<=1;checks+=1
# source lattice row mask and root projection, independent enumeration small M
for M in range(2,8):
 for _ in range(40):
  q=2;ell=2;t0=[rng.randrange(M) for j in range(ell)]
  D=[[rng.randrange(M) for j in range(ell)] for i in range(q)]
  mids=list(it.product(range(M),repeat=ell))
  diff={tuple(sum(a*b for a,b in zip(row,v))%M for row in D) for v in mids}
  full={( (x+sum(a*b for a,b in zip(v,t0)))%M,)+tuple(sum(a*b for a,b in zip(row,v))%M for row in D) for x in range(M) for v in mids}
  assert full=={(x,)+v for x in range(M) for v in diff};checks+=1
  K=[w for w in it.product(range(M),repeat=q) if all(sum(a*b for a,b in zip(w,y))%M==0 for y in diff)]
  assert len(K)*len(diff)==M**q;checks+=1
  for v in it.product(range(M),repeat=q):
   phases=[sum(a*b for a,b in zip(w,v))%M for w in K]
   if v in diff:assert set(phases)=={0}
   else:
    s=set(phases);assert len(s)>1 and len({phases.count(x) for x in s})==1
   checks+=1
# exact site-frequency factorization on root/diffs and prescribed modulus
for _ in range(3000):
 q=rng.randrange(1,8);root=rng.randrange(-100,101);dx=[rng.randrange(-100,101) for j in range(q)]
 coeff=[F(rng.randrange(-100,101),rng.randrange(1,99)) for j in range(q+1)]
 lhs=coeff[0]*root+sum(x*y for x,y in zip(coeff[1:],dx))
 rhs=(coeff[0]-sum(coeff[1:]))*root+sum(x*(root+y) for x,y in zip(coeff[1:],dx))
 assert lhs==rhs;checks+=1
# gain fixed discounts and path fractions
for _ in range(2000):
 a=F(rng.randrange(1,100),100);xi0=F(rng.randrange(1,20),100)
 c=xi0/16;tau=xi0/16;xi=xi0/2
 assert (1-tau)*(1+xi0)*(1-c)>1+xi
 sigma=c*a
 assert F(7,8)*sigma-sigma/2>=sigma/4
 lam=(1-tau)*(1+xi0)*(1-c)*a;eps=tau/(2*(1-tau))
 assert (1+eps)*lam<=(1+xi0)*(1-c)*a;checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS finite unconditioned sampling/algebra controls, no Lean"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)

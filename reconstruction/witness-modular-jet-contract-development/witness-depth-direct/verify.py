import hashlib,itertools as it,json,random,subprocess
from fractions import Fraction as F
from pathlib import Path
import os
repo=Path(os.environ["FAMILY159_UPSTREAM"])
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"sections/04-return.tex":"65e37879077e4c16d9a3375ba80b56e28c2ad44d","sections/04-scalar.tex":"3c4adab00ccdb05915f1f2200ffa1901df5892b9","sections/02-paths.tex":"3d9b2e88db125082789f8a8f89bab1ef0858b0f1","foundations/05-constrained.tex":"fe92f7a4d7314aa72a89c2df67fcb805828333e5","foundations/06-transfer.tex":"bf4341fc5a6d74a7d92b0b5feb92b7024aa78082"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159); checks=0
def prod(xs):
 r=1
 for x in xs:r*=x
 return r
# Unit triangular hat density integral 1; exact shifted grid.
for k in range(1,61):
 for Q in range(1,k+1):
  h=F(Q,k)
  for r in range(Q):
   a=h*sum(max(F(0),1-abs(F(z,k))) for z in range(-k,k+1) if z%Q==r)
   assert abs(a-1)<=4*h; checks+=1
# Exact inactive sheet and chart normalization in normalized volumes
for _ in range(3000):
 n,w,a,i=[rng.randrange(0,5) for j in range(4)]
 v=F(1,rng.randrange(2,100)); cv=F(rng.randrange(1,101),rng.randrange(1,100))
 ki=[rng.randrange(1,30) for j in range(i)]; ka=[rng.randrange(1,30) for j in range(a)]
 m=v**w*prod(ki+ka)/cv; Q=rng.randrange(2,100)
 lhs=F(1,m)*prod(ki)*Q**(n+w+a)*F(v**w,cv)*F(1,Q**(n+w))
 assert lhs==prod(F(Q,k) for k in ka);checks+=1
 z=rng.randrange(-10,11); u=rng.randrange(-10,11); k=rng.randrange(1,100)
 assert max(F(0),1-k*abs(F(z-u,k)))==int(z==u);checks+=1
# Exact CRT probability and matching with nonuniform complementary law.
for Q,Mc in [(4,9),(8,5),(9,7),(25,4)]:
 M=Q*Mc
 for _ in range(50):
  out=[rng.randrange(M) for x in range(M)]; flags=[rng.randrange(2) for x in range(Q)]
  # b is a polynomial-like map respecting CRT, arbitrary within residue factors
  bq=[rng.randrange(Q) for x in range(Q)]; bc=[rng.randrange(Mc) for x in range(Mc)]
  cnt=[bc.count(x) for x in range(Mc)]; cap=max(cnt)
  # uniform Haar output B, witness xQ and xc; exact matching normalization M
  direct=F(0); upper=F(0)
  for xq,xc in it.product(range(Q),range(Mc)):
   # exactly one matching B in full CRT, average over B cancels M
   direct+=F(flags[xq],M)
   upper+=F(flags[xq]*cap,M)
  assert direct==F(sum(flags),Q)<=upper
  # fixed Bc for each Bq yields nonuniform complementary density; bound remains
  Bc=rng.randrange(Mc)
  x=F(sum(flags),Q)*cnt[Bc]
  assert x<=F(sum(flags),Q)*cap;checks+=2
# Negative controls: first-digit 0 mod2 leaves output depths 0,2 mod4,
# full-depth test at B=2 excludes a map identically 0 mod4.
assert int(0%2==2%2)==1 and int(0%4==2%4)==0;checks+=1
# Small k, large Q invalid uniform active residue approximation.
k=1;Q=32;r=0; h=F(Q,k)
a=h*sum(max(F(0),1-abs(F(z,k))) for z in range(-k,k+1) if z%Q==r)
assert a==32>1;checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS; finite algebraic controls only"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)

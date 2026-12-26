from pathlib import Path
from fractions import Fraction as F
import json,hashlib,subprocess,itertools,random,math,argparse
if not __debug__: raise RuntimeError('Run with Python assertions enabled')
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description='Recheck exact pinned sources and stronger finite reset controls')
ap.add_argument('--upstream',required=True,type=Path)
ap.add_argument('--output',required=True,type=Path)
a=ap.parse_args();repo=a.upstream.resolve();O=a.output.resolve();O.mkdir(parents=True,exist_ok=False)
original=json.loads((P/'ORIGINAL-RESULT.json').read_text(encoding='utf8'))
pin='3344da59991ed94f9ba711217b29c1d760badfa6'
pre='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
lean='lean/OAI/Combinatorics/Progressions/'
files=[pre+'sections/01-setup.tex',pre+'sections/08-iteration.tex',lean+'Dynamics/PatchIterationBudget.lean',lean+'Dynamics/ResourceControlledPatchReset.lean',lean+'Polynomial/SlicedPolynomialPatchReset.lean',lean+'Polynomial/PolynomialProductReset.lean',lean+'Polynomial/PolynomialPatchDensityIncrement.lean',lean+'Sampling/ScoredPatchDensityStep.lean',lean+'Estimates/UniformRelativePatchSource.lean',lean+'Probability/DensityBoundFromInvariant.lean',lean+'Probability/RelativeSourceDensityParameter.lean',lean+'Estimates/AmplificationFinalCostGrowth.lean']
pins=[]
expected={r["path"]:r for r in original["sources"]}
assert len(files)==len(expected)==12 and set(files)==set(expected) and original["source_commit"]==pin
for rel in files:
 raw=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+rel]);blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+rel],text=True).strip()
 r=dict(path=rel,blob=blob,sha256=hashlib.sha256(raw).hexdigest())
 assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob
 assert r==expected[rel],(rel,r,expected[rel])
 pins.append(r)
def phi(r,m):
 t=F(min(r,m-r),m)
 return max(F(0),1-8*t)
def support(r,m):return 8*min(r,m-r)<=m
def unit(m):
 f=[support(r,m)for r in range(m)];a=[phi(r,m)for r in range(m)]
 assert all(v==0 or u for u,v in zip(f,a))
 den=F(sum(f),m);avg=sum(a)/m;score=sum((F(int(u))-F(1,2))*v for u,v in zip(f,a))/m
 assert den<=F(5,16) and avg>=F(1,32) and score==avg/2>=F(1,64)
 return f,den,avg,score
checks=[]
# Independent exhaustive proper APs for small M, using exact +1/-1 score increments.
for M in (17,19,23,31):
 f,den,avg,score=unit(M);N=M*M;best=0;tested=0
 for q in range(1,N):
  for a in range(q):
   vals=[1 if f[n%M] else -1 for n in range(a,N,q)]
   pref=[0]
   for v in vals:pref.append(pref[-1]+v)
   for i,v in enumerate(pref[:-1]):
    for j in range(i+1,len(pref)):
     tested+=1
     if pref[j]>v:
      ell=j-i;best=max(best,ell)
      assert ell<=M if q%M==0 else ell<M
 assert best==M,(M,best)
 assert sum(1 for n in range(0,N,M) if f[n%M])==M
 checks.append(dict(M=M,N=N,density=str(den),patch_mean=str(avg),score=str(score),max_elevated_AP=best,APs_tested=tested))
# CRT product controls: enumerate all residues of fixed Q for rank2, independent product expectation.
rank=[]
for primes in [(17,19),(19,23),(17,23,31)]:
 M=min(primes);Q=math.prod(primes);N=Q*M;weights=[];masks=[]
 for m in primes:
  f,den,avg,score=unit(m);weights.append([phi(r,m)for r in range(m)]);masks.append(f)
 total=F(0);count=0
 for n in range(Q):
  a=math.prod(w[n%m] for w,m in zip(weights,primes));f=all(w[n%m]for w,m in zip(masks,primes))
  assert a==0 or f;total+=a;count+=f
 mean=total/Q;assert mean==math.prod(sum(w)/m for w,m in zip(weights,primes))
 den=F(count,Q);assert den==math.prod(F(sum(w),m)for w,m in zip(masks,primes))
 rank.append(dict(primes=primes,N=N,period=Q,score=str(mean/2),density=str(den),length_bound=str(F(16*max(primes),3))))
# Independent simultaneous-Dirichlet controls by exact pigeonhole on Q^d+1 residues.
rng=random.Random(20261226);dc=0
for d in range(1,5):
 for Q in range(2,8):
  for _ in range(5):
   al=[F(rng.randrange(1,100),rng.randrange(101,200))for j in range(d)]
   seen={};found=False
   for q in range(Q**d+1):
    v=tuple(int((q*x-(q*x).__floor__())*Q)for x in al)
    if v in seen:
     q0=q-seen[v];assert 0<q0<=Q**d
     assert all(min(q0*x-(q0*x).__floor__(),(q0*x).__ceil__()-q0*x)<=F(1,Q)for x in al)
     found=True;break
    seen[v]=q
   assert found;dc+=1
# Triangular recurrence: exact downward envelopes, random fixed degree-bound additions.
rc=0
for D in range(1,5):
 for p in (2,3,5,11):
  T=2*p;d0=[rng.randrange(0,5)for _ in range(D)];q0=[rng.randrange(1,5)for _ in range(D)]
  def add(i,above):return (2+p+sum(above))**2
  B=d0.copy()
  for i in range(D-1,-1,-1):B[i]+=T*add(i,B[i+1:])
  def wadd(i,above):return (2+p+sum(B)+sum(above))**2
  V=q0.copy()
  for i in range(D-1,-1,-1):V[i]+=T*wadd(i,V[i+1:])
  d=d0.copy();q=q0.copy()
  for _ in range(T):
   d=[x+add(i,d[i+1:])for i,x in enumerate(d)]
   q=[x+wadd(i,q[i+1:])for i,x in enumerate(q)]
   assert all(x<=y for x,y in zip(d,B)) and all(x<=y for x,y in zip(q,V));rc+=1
out=dict(status='PASS',source_commit=pin,sources=pins,rank1_exact=checks,rank_d_CRT=rank,dirichlet_exact_controls=dc,triangular_recurrence_round_controls=rc,scope='arbitrary scored independent linear patches; analytic sharp reset-power obstruction; conditional arithmetic refinements, not new AP-free density theorem or manuscript refutation')
assert json.loads(json.dumps(out))==original,'recomputed original finite outputs differ'
out['strengthened_checks']={'source_object_pins':12,'recomputed_git_blob_sha1':12,'every_elevated_AP_at_most_M':True,'coprime_step_elevated_AP_strictly_below_M':True,'explicit_witness_at_M':True,'exact_maximum_M':True,'original_semantic_receipt_match':True}
(O/'REPLAY-RESULT.json').write_bytes((json.dumps(out,indent=2)+chr(10)).encode());print(json.dumps({k:v for k,v in out.items()if k!='sources'}))

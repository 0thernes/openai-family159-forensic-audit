from pathlib import Path
import hashlib,json,subprocess,argparse,random,itertools as I,math
from fractions import Fraction as F
from collections import Counter
P=Path(__file__).resolve().parent;h=lambda b:hashlib.sha256(b).hexdigest();a=argparse.ArgumentParser();a.add_argument('--upstream',type=Path);a.add_argument('--compare',action='store_true');o=a.parse_args()
commit='3344da59991ed94f9ba711217b29c1d760badfa6';prefix='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/'
source_files={'02-symbols.tex':'b0ea107a7cd6a88f173fde51296a0da61323f626','07-lifting.tex':'481d05ad8a9f7d255c59d6125e1ba4b758295556','03-shift.tex':'cf323f16b8c15b541fc5636854d1368b79bfa885'};sr={}
if o.upstream:
 for n,blob in source_files.items():
  key=commit+':'+prefix+n;assert subprocess.check_output(['git','-C',str(o.upstream),'rev-parse',key]).decode().strip()==blob;b=subprocess.check_output(['git','-C',str(o.upstream),'show',key]);sr[n]={'blob':blob,'sha256':h(b)}
  if n=='07-lifting.tex':
   lines=b.decode().splitlines();assert 'rational kernel map' in lines[688] and 'Choose a source lattice' in lines[708] and 'right-lattice residues' in lines[761]
else:
 sr=json.loads((P/'original-result.json').read_bytes())['source_blobs']
prior={'rational-quotient-metric':'e67f752836c8337c1de867de70c0230cf091edc7d6c891ce1b20639f5aa91ed7','nonabelian-rational-freeze-explicit':'2dce6c342c250e29f1c8b06a2cd0d7071d847fa1743111ff4fd1584d7bebf481','nonabelian-rational-freeze-explicit-independent-review':'a83b7f45cd10f78923b20f5fae8c13ff4f81bc7f0f9a94de79a775c16fc9e6e4','globalization-exact-projection':'2cd9b7e186d0fae40dae80115739d158d2122d9fa3785bd7bf003c355156f47c','general-stepdrop-square-uniformity':'3e62f1573ef96ffce9b7d1f7113bb420f3d640f9edaa35cadc9acdffc8fc61c5'}
members=0 # Historical predecessor digests retained as metadata only.
rng=random.Random(125159);counts=Counter()
def profiles(s,B,C,L,qs,uniform=False):
 Q=lambda x:qs[0]**x if uniform else math.prod(qs[j-1]**(x//j)for j in range(1,s+1))
 D={i:L*(B*C*L)**(s-i)*Q(s-i)for i in range(1,s+1)};M=L**s*B**s*C**(s-1)*Q(s)
 for i in range(1,s+1):
  kk=B*C**(i-1)*Q(i);assert M%(D[i]*kk)==0;counts['period_divisibility']+=1
  for k in range(i,s+1):
   assert D[i]%D[k]==0
   for r in range(1,k-i+1):
    for js in I.product(range(1,s+1),repeat=r):
     if sum(js)>k-i:continue
     assert (D[i]//D[k])%(math.factorial(r)*C**r*math.prod(qs[j-1]for j in js))==0
     assert (D[i]//D[k])%(math.factorial(r)*C**r*L**r)==0;counts['adjoint_word_divisibility']+=2
 for r in range(2,s+1):
  for js in I.product(range(1,s+1),repeat=r):
   for k in range(sum(js),s+1):
    assert math.prod(D[j]for j in js)%(D[k]*B*C**(r-1))==0;counts['BCH_word_divisibility']+=1
 return D,M
for s in range(1,7):
 for _ in range(4):
  B=math.factorial(s)**2; C=rng.randrange(1,6);L=rng.randrange(1,6);qs=tuple(rng.randrange(1,9)for _ in range(s));profiles(s,B,C,L,qs);profiles(s,B,C,L,(qs[0],)*s,True)
def zero(n):return [[F(0)for _ in range(n)]for _ in range(n)]
def eye(n):return [[F(i==j)for j in range(n)]for i in range(n)]
def add(A,B):return [[a+b for a,b in zip(x,y)]for x,y in zip(A,B)]
def scale(A,c):return [[a*c for a in row]for row in A]
def mul(A,B):
 n=len(A);R=zero(n)
 for i in range(n):
  for k in range(i,n):
   if A[i][k]:
    for j in range(k,n):
     if B[k][j]:R[i][j]+=A[i][k]*B[k][j]
 return R
def power(A,k):
 R=eye(len(A))
 for _ in range(k):R=mul(R,A)
 return R
def exp(A):return sumM([scale(power(A,k),F(1,math.factorial(k)))for k in range(len(A))])
def log(A):
 N=add(A,scale(eye(len(A)),-1));return sumM([scale(power(N,k),F((-1)**(k+1),k))for k in range(1,len(A))])
def sumM(xs):
 R=zero(len(xs[0]))
 for x in xs:R=add(R,x)
 return R
def inv(A):
 n=len(A);R=eye(n)
 for h in range(1,n):
  for i in range(n-h):
   j=i+h;R[i][j]=-sum(A[i][k]*R[k][j]for k in range(i+1,j+1))
 return R
def conj(g,A):return mul(mul(g,A),inv(g))
def randomN(s,den=lambda gap:1,mul_by=lambda gap:1):
 A=zero(s+1)
 for i in range(s+1):
  for j in range(i+1,s+1):A[i][j]=F(rng.randrange(-25,26)*mul_by(j-i),den(j-i))
 return A
def exact_grid(A,D,C=1):return all((A[i][j]*C/D[j-i]).denominator==1 for i in range(len(A))for j in range(i+1,len(A)))
def integer(A):return all(x.denominator==1 for row in A for x in row)
for s in range(1,5):
 C=3;L=C*math.factorial(s);B=math.factorial(s)**(s+2);q=tuple(range(2,s+2));D,M=profiles(s,B,C,L,q)
 for _ in range(12):
  Y=randomN(s,lambda g:C,lambda g:D[g]);Y2=randomN(s,lambda g:C,lambda g:D[g]);X=randomN(s,lambda g:C*q[g-1]);g=exp(X);delta=exp(Y);delta2=exp(Y2)
  assert integer(delta) and integer(delta2) and exact_grid(log(mul(delta,delta2)),D,C);counts['general_BCH_matrix_controls']+=1
  for A in(g,inv(g),add(eye(s+1),randomN(s))):assert exact_grid(log(conj(A,delta)),D,C);counts['general_conjugation_matrix_controls']+=1
  Z=[randomN(s,lambda g:C*q[g-1])for _ in range(3)]
  r=lambda t:exp(sumM([scale(Z[i],t**i)for i in range(3)]))
  x=r(-3);y=r(-3+2*M)
  assert exact_grid(log(mul(inv(x),y)),D,C) and exact_grid(log(mul(y,inv(x))),D,C);counts['general_period_matrix_controls']+=2
# Exact matrix-entry K theorem: independent integer operations, rational moves, and all finite difference certificates.
def E(n,i,j,u):
 A=eye(n);A[i][j]=u;return A
for s,q in I.product(range(1,6),(2,3,5)):
 D={i:q**(s-i)for i in range(1,s+1)};n=s+1;assert sum((s-i)*(s+1-i)for i in range(1,s+1))==s*(s*s-1)//3
 for _ in range(20):
  Y=add(eye(n),randomN(s,mul_by=lambda g:D[g]));Z=add(eye(n),randomN(s,mul_by=lambda g:D[g]));g=add(eye(n),randomN(s,lambda h:q));
  for W in(mul(Y,Z),inv(Y),conj(g,Y),conj(inv(g),Y)):assert exact_grid(W,D);counts['UT_normal_product_controls']+=1
  A0=randomN(s,lambda g:q);A1=randomN(s,lambda g:q);r=lambda t:add(eye(n),add(A0,scale(A1,t)))
  x=r(-4);y=r(-4+q**s);assert exact_grid(mul(inv(x),y),D)and exact_grid(mul(y,inv(x)),D);counts['UT_two_sided_period_controls']+=2
  for i,j in I.combinations(range(n),2):
   A=randomN(s);r=i+(s-j); val=F(0)
   for bits in I.product((0,1),repeat=r):
    gl=eye(n);gri=eye(n)
    for k in range(i):gl=mul(gl,E(n,k,k+1,F(bits[k],q)))
    for k in range(j,s):gri=mul(gri,E(n,k,k+1,F(bits[i+k-j],q)))
    val+=(-1)**(r-sum(bits))*sum(gl[0][u]*A[u][v]*gri[v][s] for u in range(i+1) for v in range(j,s+1));counts['UT_mixed_difference_evaluations']+=1
   assert val==A[i][j]/q**r;counts['UT_mixed_difference_identities']+=1
 # Sharp horizontal orbit period: exact minimal divisor, actual matrix membership for lower candidates.
 for m in range(1,min(q**s,100)+1):
  assert exact_grid(E(n,0,1,F(m,q)),D)==(m%q**s==0);counts['UT_sharp_period_controls']+=1
out={'status':'PASS','source_commit':commit,'source_blobs':sr,'prior_manifests':prior,'prior_members':members,'exact_controls':dict(counts),'scope':'General source-type rational filtration cover and both residue periods; exact maximal lattice in universal matrix UT model only; no actual sampler or full stronger theorem, no Lean.'}
expected=json.loads((P/'original-result.json').read_bytes());expected['prior_members']=0
assert out==expected
out['source_verified']=bool(o.upstream)
print(json.dumps(out,indent=2))

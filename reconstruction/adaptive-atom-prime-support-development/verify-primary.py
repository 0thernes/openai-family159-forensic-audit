from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter
import argparse,json,hashlib,subprocess,math,random
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
pa=argparse.ArgumentParser();pa.add_argument('--upstream');pa.add_argument('--compare',action='store_true');a=pa.parse_args()
pins=json.loads((P/'source-pins.json').read_bytes())
if a.upstream:
    key=pins['commit']+':'+pins['source'];raw=subprocess.check_output(['git','-C',a.upstream,'show',key]);assert H(raw)==pins['sha256']
    assert subprocess.check_output(['git','-C',a.upstream,'rev-parse',key]).decode().strip()==pins['blob']
    for anchor in (b'\\label{cube:forecast}',b'\\label{cube:model-comparison}',b'\\label{cube:slot-recovery}',b'every finite prime collection',b'its integral against $R_i$ uses only its'):
        assert anchor in raw
# Predecessor manifests are archived metadata only; no private packet copies required.
def val(n,p):
    i=0
    while n%p==0:n//=p;i+=1
    return i
def divs(n):return [x for x in range(1,n+1) if n%x==0]
def allowed(M,D,x):return list(range(x%math.gcd(M,D),M,math.gcd(M,D)))
fiber=0
for p,A,e,x in product((2,3,5),range(1,5),range(6),range(5)):
    M=p**A;u=allowed(M,p**e,x)
    for b in range(A+1):
        q=p**b;v=allowed(q,p**e,x)
        z=Counter(t%q for t in u)
        assert set(z)==set(v) and set(z.values())=={p**(max(A-e,0)-max(b-e,0))}
        fiber+=len(v)
# Exact conditional polynomial-output probability, vector dimension2, two long params.
def law(M,D,offset,z):
    a=allowed(M,D,offset);b=allowed(M,D,offset+z)
    out=Counter(((x*x+y*z+2*x*y)%M,(y*y-x*z+y+1)%M) for x in a for y in b)
    den=len(a)*len(b);return {u:F(v,den) for u,v in out.items()}
def marginal(d,q):
    out=Counter()
    for u,v in d.items():out[tuple(x%q for x in u)]+=v
    return dict(out)
def atom(u,q,z,j):
    x,y=u
    return F(((x+2*y+z+j*j)%max(1,q))-q//2,max(1,q))
cases=projection=scores=flattened=0
for N,qs,D,z,off in product((12,18,24,36),((1,),(2,3),(2,4,3),(3,6),(4,9),(1,2,3,4,6)),(1,2,3,6),(0,1,2),(0,1)):
    if any(N%q for q in qs):continue
    M=math.lcm(*qs);assert N%M==0
    full=law(N,D,off,z);ad=law(M,D,off,z)
    assert marginal(full,M)==ad;projection+=len(ad)
    for j,q in enumerate(qs):
        d=law(q,D,off,z)
        assert marginal(full,q)==d==marginal(ad,q);projection+=len(d)
        x=sum(v*atom(tuple(t%q for t in u),q,z,j) for u,v in full.items())
        y=sum(v*atom(tuple(t%q for t in u),q,z,j) for u,v in ad.items())
        zz=sum(v*atom(u,q,z,j) for u,v in d.items())
        assert x==y==zz;flattened+=1
    # Arbitrary signed mixture of atom components, with conditional smooth weight.
    for w in (F(-2,3),F(3,7),F(1)):
        def h(u):return w*(z+1)*sum(F((-1)**j,j+1)*atom(tuple(t%q for t in u),q,z,j) for j,q in enumerate(qs))
        assert sum(v*h(u) for u,v in full.items())==sum(v*h(u) for u,v in ad.items());scores+=1
    cases+=1
# Same inactive coordinate: conditional mass cannot be replaced by independent marginals.
N=6
L0=law(N,N,0,0);L1=law(N,N,0,1)
assert L0!=L1
u=next(iter(L0));assert L0.get(u,0)!=L1.get(u,0)
correct=(L0.get(u,0)+0*L1.get(u,0))/2
wrong=(L0.get(u,0)+L1.get(u,0))/4
assert correct!=wrong
# Need common atom modulus even when every individual score is nonpositive.
def h(x,y):return F(-2,5)+F((1 if x==0 else -1)+(1 if y==0 else -1),4)
assert h(0,0)==F(1,10) and max(abs(h(x,y)) for x in range(2) for y in range(3))<=1
assert sum(h(0,y) for y in range(3))/3==F(-7,30)
assert sum(h(x,0) for x in range(2))/2==F(-3,20)
# Conditional Fourier projection on a multidimensional quotient: characters
# factoring through M have the same exact root-of-unity exponent after reduction.
chars=0
for N in (12,18,24,36):
    for M in divs(N):
        for x,k in product(range(N),range(M)):
            assert F((k*(N//M)*x)%N,N)==F((k*(x%M))%M,M);chars+=1
# Cap the joined conductor by actual support and compare all exact integer budgets.
rng=random.Random(159)
budget=strict=saturate=0
for _ in range(3000):
    ps=(2,3,5,7);A=[rng.randrange(0,7) for p in ps];N=math.prod(p**a for p,a in zip(ps,A))
    use=[[rng.randrange(a+1) for a in A] for _ in range(rng.randrange(1,8))]
    M=math.lcm(*(math.prod(p**a for p,a in zip(ps,aa)) for aa in use));assert N%M==0
    r=[min(val(M,p),rng.randrange(0,8)) for p in ps];m=math.prod(p**a for p,a in zip(ps,r))
    assert M%m==0 and m<=M<=N and M<=math.prod(math.prod(p**a for p,a in zip(ps,aa)) for aa in use)
    strict+=M<N;saturate+=M==N;budget+=1
assert strict and saturate
out={'source_pin_checked':bool(a.upstream),'prime_fiber_checks':fiber,'polynomial_conditional_cases':cases,'polynomial_marginal_points':projection,'flattened_component_checks':flattened,'signed_score_checks':scores,'character_factorization_checks':chars,'exact_budget_checks':budget,'strict_atom_support_savings':strict,'saturated_atom_support':saturate,'negative_controls':2,'scope':'adaptive conditioned modulus support, no complete source theorem'}
if a.compare:
    expected=json.loads((P/'original-result.json').read_bytes());expected['source_pin_checked']=bool(a.upstream);assert out==expected
print(json.dumps(out,indent=2))

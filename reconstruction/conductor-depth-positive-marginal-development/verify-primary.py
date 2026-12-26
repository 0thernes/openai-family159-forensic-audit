from pathlib import Path
from fractions import Fraction as F
from itertools import product
import argparse,json,hashlib,subprocess,math,random
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
pa=argparse.ArgumentParser();pa.add_argument('--upstream',default=None);pa.add_argument('--compare',action='store_true');a=pa.parse_args()
pins=json.loads((P/'source-pins.json').read_bytes());source_checked=False
if a.upstream:
    r=a.upstream;key=pins['commit']+':'+pins['source'];assert subprocess.check_output(['git','-C',r,'rev-parse',key]).decode().strip()==pins['blob'];raw=subprocess.check_output(['git','-C',r,'show',key]);assert H(raw)==pins['sha256'];source_checked=True
    assert all(z in raw for z in (b'\\label{cube:modular-fourier-decay}',b'\\label{cube:model-comparison}',b'\\label{cube:slot-recovery}'))
# Predecessor manifests are archival metadata only; no private packet copies required.
# Integer Ramanujan sums for prime-power cyclic group: one coefficient per exact-order character.
def ram(p,a,x):
    if x%p**a==0:return (p-1)*p**(a-1)
    if x%p**(a-1)==0:return -p**(a-1)
    return 0
def density(p,A,x,offset,sign):
    return 1+sum(F(sign*(-1)**j,p**(3*j+1))*ram(p,j,x-offset) for j in range(1,A+1))
def ceilpow(p,Z):
    j=0;v=1
    while v<Z:j+=1;v*=p
    return j
# Exact local density with m=1,P=3,E=4; independent conditional z and charge parameters.
local=0;proj=0;scenarios=0;crt_checks=0;score_checks=0;strict=0
for specs in [((2,6,0,0),(3,5,0,0)),((2,7,1,0),(3,4,0,1)),((3,6,0,0),(5,4,0,0)),((2,8,0,0),),((5,5,0,0),)]:
    k=len(specs);D0=math.prod(p**b for p,A,b,e in specs);D=math.prod(p**e for p,A,b,e in specs);cap=2**k*(D0*D)**4;B=1;s0=F(1,2);Z=4*k*cap*B/s0
    rr=[min(A,2*(b+e)+ceilpow(p,Z)) for p,A,b,e in specs];strict+=sum(r<A for r,(_,A,_,_) in zip(rr,specs))
    M=math.prod(p**r for r,(p,A,b,e) in zip(rr,specs));assert M<=(D0*D)**2*Z**k*math.prod(p for p,_,_,_ in specs)
    tables=[]
    for z in (0,1):
        ls=[]
        for r,(p,A,b,e) in zip(rr,specs):
            N=p**A;Q=p**r;offset=z+1;sign=(-1)**z;full=[density(p,A,x,offset,sign) for x in range(N)];low=[density(p,r,x,offset,sign) for x in range(Q)]
            assert min(full)>0 and min(low)>0 and sum(full)==N and sum(low)==Q
            assert max(full)<=2*p**(4*(b+e)) and max(low)<=2*p**(4*(b+e))
            for x in range(Q):assert sum(full[i] for i in range(x,N,Q))/((N)//Q)==low[x];proj+=1
            error=max(abs(v-low[x%Q]) for x,v in enumerate(full));assert error<=2*p**(4*(b+e))*F(1,p**(2*(r+1))) if r<A else error==0
            if r<A:assert error<=F(2,Z)
            local+=len(full);ls.append((full,low,N,Q))
        tables.append(ls)
    # CRT product normalized, test full output points across prescribed cap. For z conditional law, exact marginalized product identity.
    rng=random.Random(159+scenarios)
    nprod=math.prod(a[2] for a in tables[0]);samples=list(range(nprod)) if nprod<=6000 else [rng.randrange(nprod) for _ in range(3000)]
    for x in samples:
        Avals=[];Bvals=[]
        for ls in tables:
            v=math.prod(full[x%N] for full,low,N,Q in ls);w=math.prod(low[x%Q] for full,low,N,Q in ls);assert abs(v-w)<=s0/(2*B);crt_checks+=1;Avals.append(v);Bvals.append(w)
        # arbitrary nonnegative inactive weights including zero and correlations through fixed z.
        w=F((x%5),5);mixed=w*Avals[0]+(1-w)*Avals[1];marg=w*Bvals[0]+(1-w)*Bvals[1];t=F((x%7)-3,3);assert abs(t)<=1 and abs(t*(mixed-marg))<=s0/2;score_checks+=1
    # constant f-lambda=1/2, T=1 and uniform z independent of output => true mass exactly one, score 1/2.
    for ls in tables:
        assert math.prod(sum(full)/N for full,low,N,Q in ls)==1 and math.prod(sum(low)/Q for full,low,N,Q in ls)==1
    scenarios+=1
assert strict>0
# Signed order<=3 truncation of delta on Z/6 at x=1: order1 term1, order2 char -1, order3 two chars sum -1 => -1.
assert 1+ram(2,1,1)+ram(3,1,1)==-1
# True probability marginal of delta on Z/4 to Z/2; lift back makes density2 at residue2 while original is zero.
delta=[4,0,0,0];marg=[F(delta[i%2]+delta[i%2+2],2) for i in range(4)];assert marg==[2,0,2,0] and delta[2]==0<marg[2]
# Arithmetically validate conductor budget across wide arbitrary tested depths and charge choices, no giant residue enumeration.
count=0
for p,A,b,e,E,d,Z in product((2,3,5,13),(1,5,10,100),(0,1,3),(0,1),(3,7,23),(2,3,6),(F(4),F(19,2),F(103))):
    c=(E+d-1)//d;j=ceilpow(p,Z);r=min(A,c*(b+e)+j);assert p**r<=p**(c*(b+e))*p*Z
    if r<A:assert F(2)*F(p)**(E*(b+e)-d*(r+1))<=F(2,Z)
    count+=1
out={'source_checked':source_checked,'scenarios':scenarios,'strict_depth_compressions':strict,'local_density_points':local,'exact_marginal_fibers':proj,'crt_conditional_comparisons':crt_checks,'score_comparisons':score_checks,'conductor_budget_controls':count,'negative_controls':2,'scope':'source-conditioned local retained modulus refinement, no integrated theorem'}
if a.compare:
    expected=json.loads((P/'original-result.json').read_bytes());expected['source_checked']=source_checked;assert out==expected
print(json.dumps(out,indent=2,sort_keys=True))

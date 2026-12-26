from pathlib import Path
from fractions import Fraction as F
from itertools import product
import argparse,hashlib,subprocess,json,math
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
pa=argparse.ArgumentParser();pa.add_argument('--upstream');pa.add_argument('--compare',action='store_true');args=pa.parse_args()
pins=json.loads((P/'source-pins.json').read_bytes())
if args.upstream:
 key=pins['commit']+':'+pins['source'];raw=subprocess.check_output(['git','-C',args.upstream,'show',key])
 assert H(raw)==pins['sha256'] and subprocess.check_output(['git','-C',args.upstream,'rev-parse',key]).decode().strip()==pins['blob']
 for a in pins['anchors']:assert ('{'+a+'}').encode()in raw
members=0 # Public offline replay does not carry private predecessor packet bytes.
def weights(s):
 f=math.factorial(s);Fs=sum(math.factorial(h-1) for h in range(1,s+1));Ws=sum(2**(h-1)*math.factorial(h-1)for h in range(1,s+1));return f,Fs,Ws
def depths(a,e,b):
 # direct individual candidate maximum, represent T as integer at common denominator
 s=len(a);D=2**(s-1);t=0
 for h,v in enumerate(a,1):
  k=max((e,*a[h:]));B=v-h*k
  if B>b:
   assert 0<=k<v and B<=max(a)-k
   t=max(t,B*2**(s-h))
 return F(t,D)
def env(s,e,b,t):
 return math.factorial(s)*e+sum(math.factorial(h-1)*max(b,math.floor(2**(h-1)*t))for h in range(1,s+1))
profiles=0;nontrivial=0;strict=0
for s in range(1,6):
 f,Fs,Ws=weights(s)
 for a in product(range(7),repeat=s):
  for e,b in product(range(4),repeat=2):
   T=depths(a,e,b);assert max(a)<=env(s,e,b,T)
   assert T>=max(F(0),F(max(a)-f*e-Fs*b,Ws))
   if T>0:nontrivial+=1
   if max(a)<env(s,e,b,T):strict+=1
   profiles+=1
# Construct abstract sharp depth arrays and independently enumerate all small profiles.
sharp=0
for s,e,b,k in product(range(1,8),range(4),range(4),range(33)):
 t=F(k,8);M=e;aa=[]
 for h in range(s,0,-1):
  ah=h*M+max(b,math.floor(2**(h-1)*t));aa.append(ah);M=max(M,ah)
 a=tuple(reversed(aa));assert max(a)==env(s,e,b,t) and depths(a,e,b)<=t;sharp+=1
small_opt=0
for s,e,b,k in product(range(1,4),range(2),range(2),range(5)):
 t=F(k,4);B=env(s,e,b,t)
 # full bounded box optimizer (source depth only; cap B is proven invariant).
 best=max(max(a)for a in product(range(B+1),repeat=s)if depths(a,e,b)<=t)
 assert best==B;small_opt+=1
# Improved prefactor and exception count across exact varying dimensions.
table=[];constants=0
for s in range(1,17):
 fact,Fs,Ws=weights(s)
 assert Ws<2**(2*s)*fact and Fs<=fact
 assert F(Fs,Ws)<=F(2*s,2**s) and F(fact,Ws)<=F(2*s,2**s)
 for m in (1,2,5,10,100,1000):
  old=2**(2*s)*fact*(m+2);new=Ws*(m+2)
  Jold=2**s*(old+m+10);Jnew=2**s*(new+m+10);assert Jnew<Jold
  constants+=1
  if m==10 and s<=6:table.append({'s':s,'W_s':Ws,'F_s':Fs,'old_factor':2**(2*s)*fact,'C_old':old,'C_new':new,'J_old':Jold,'J_new':Jnew})
# Exact prime-power tail reserve; integer P chosen as m+d, as in target m+2.
def ceil_log(z,p):
 r=0;v=1
 while v<z:r+=1;v*=p
 return r
ceil=lambda a,b:(a+b-1)//b
tails=0;active=0;capped=0
for s,p,m,d,b,e,A,Z in product(range(1,5),(2,3,5),(1,4),(2,3),range(3),range(3),range(9),(F(1),F(7,3),F(19),F(199))):
 fact,Fs,Ws=weights(s);Eb=(m+d)*Fs;Ee=(m+d)*fact
 L=p**(Eb*b+Ee*e);r=min(A,ceil(Eb,d)*b+ceil(Ee,d)*e+ceil_log(Z,p))
 actual=F(L)*sum(F(1,p**(d*i))for i in range(r+1,A+1))
 assert actual<=2/Z
 if r==A:capped+=1;assert actual==0
 else:active+=1;assert F(L,p**(d*r))<=1/Z
 tails+=1
# Nontrivial bad-depth cutoff: excluding B_h=b is required.
assert depths((2,),0,2)==0 and depths((3,),0,2)==3
# Higher tags of depth 4 block degree-one depth 4, but degree-two usable.
assert depths((4,4),0,0)==2
# A positive e can make every tag unusable.
assert depths((1,1),1,0)==0
out={'source_blob':pins['blob'],'source_verified':bool(args.upstream),'predecessor_members':members,'profile_cases':profiles,'positive_T_cases':nontrivial,'strict_envelope_cases':strict,'constructed_sharp_depth_vectors':sharp,'small_exhaustive_optima':small_opt,'constant_controls':constants,'exception_block_table_m10':table,'conductor_tail_controls':tails,'uncapped_active':active,'capped':capped,'negative_boundary_controls':3,'scope':'actual source modular rank/CRT hypotheses retained; sharp depth-only envelope, not Fourier sharpness or full source theorem/Lean'}
if args.compare:
 expected=json.loads((P/'original-result.json').read_bytes());expected['source_verified']=bool(args.upstream);expected['predecessor_members']=0;assert out==expected
print(json.dumps(out,indent=2))

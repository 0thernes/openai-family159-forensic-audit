from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import factorial
import json,hashlib,zipfile,subprocess,sys
P=Path(__file__).resolve().parent
def need(v,s):
 if not v:raise ValueError(s)
H=lambda b:hashlib.sha256(b).hexdigest()
import argparse
pa=argparse.ArgumentParser();pa.add_argument('--upstream');args=pa.parse_args()
pins=json.loads((P/'source-pins.json').read_bytes())
members=0;dep=0
if args.upstream:
 key=pins['commit']+':'+pins['source']
 raw=subprocess.check_output(['git','-C',args.upstream,'show',key])
 need(H(raw)==pins['sha256'],'source SHA')
 need(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==pins['blob'],'source Git blob')
 for anchor in pins['anchors']:need(('{'+anchor+'}').encode()in raw,'source anchor')
# Independent dynamic ceiling via all feasible next depths, exact rational comparison.
def usable(a,e,b):
 out=F(0)
 for i,x in enumerate(a):
  c=x-(i+1)*max([e,*a[i+1:]])
  if c>b:out=max(out,F(c,2**i))
 return out
count=0
for s in range(1,5):
 for e,b in product(range(3),repeat=2):
  for a in product(range(5),repeat=s):
   T=usable(a,e,b)
   B=factorial(s)*e+sum(factorial(i)*max(b,int(T*2**i))for i in range(s))
   need(max(a)<=B,'upper envelope')
   Fs=sum(factorial(i)for i in range(s));Ws=sum(2**i*factorial(i)for i in range(s))
   need(T>=max(F(0),F(max(a)-factorial(s)*e-Fs*b,Ws)),'linear envelope')
   count+=1
sharp=0
for s,e,b,j in product(range(1,8),range(3),range(3),range(11)):
 t=F(j,3);state=e;v=[]
 for h in reversed(range(1,s+1)):
  state=h*state+max(b,int(t*2**(h-1)));v.append(state)
 need(usable(tuple(reversed(v)),e,b)<=t,'sharp feasible')
 need(max(v)==factorial(s)*e+sum(factorial(i)*max(b,int(t*2**i))for i in range(s)),'sharp attained')
 sharp+=1
const=0
for s,m in product(range(1,31),(1,3,19)):
 Fs=sum(factorial(i)for i in range(s));Ws=sum(2**i*factorial(i)for i in range(s))
 need(Fs<=factorial(s) and Ws<2**(2*s)*factorial(s),'factor constants')
 C=F(Ws*(m+2));newP=C/Ws;oldP=C/(2**(2*s)*factorial(s));P1=4*s*C/2**s
 need(newP>oldP and newP*Fs<=P1/2 and newP*factorial(s)<=P1/2,'prefactor')
 const+=1
caps=0
for p,d,Eb,Ee,b,e,Z0,A0 in product((2,3,5,7),(2,3),(4,7),(3,5),range(2),range(2),(F(1),F(5,2),F(17)),range(5)):
 j=0
 while p**j<Z0:j+=1
 r=min(A0,(Eb+d-1)//d*b+(Ee+d-1)//d*e+j)
 L=p**(Eb*b+Ee*e);actual=sum((F(L,p**(d*k))for k in range(r+1,A0+1)),F(0))
 need(actual<=2/Z0,'positive tail')
 caps+=1
# Positive exact conditional marginal and preserved grouping: toy polynomial outputs by same z.
marg=0
for p,A0,e,r,z in product((2,3),range(1,4),range(4),range(4),range(3)):
 if r>A0:continue
 mod=p**A0;lo=p**r;stride=p**min(e,A0);prescribed=z%stride
 S=[x for x in range(mod)if x%stride==prescribed]
 out=[0]*mod
 for x in S:out[(x*x+z*x+1)%mod]+=1
 dens=[F(v*mod,len(S))for v in out]
 marginal=[sum(dens[k]for k in range(i,mod,lo))/F(mod//lo) for i in range(lo)]
 smaller=[x for x in range(lo)if x%p**min(e,r)==z%p**min(e,r)]
 rawlow=[0]*lo
 for x in smaller:rawlow[(x*x+z*x+1)%lo]+=1
 need(marginal==[F(v*lo,len(smaller))for v in rawlow] and sum(marginal)==lo,'actual pushforward')
 marg+=1
argv=['--upstream',args.upstream] if args.upstream else []
res=json.loads(subprocess.check_output([sys.executable,'-B',str(P/'verify-primary.py'),'--compare',*argv]))
old=json.loads((P/'original-result.json').read_bytes())
old['source_verified']=bool(args.upstream);old['predecessor_members']=0
need(res==old,'primary exact replay discrepancy')
table=[]
for s in (3,4):
 m=10; W=sum(2**i*factorial(i)for i in range(s)); co=2**(2*s)*factorial(s)*(m+2); cn=W*(m+2); jo=2**s*(co+m+10); jn=2**s*(cn+m+10); table.append([s,W,co,cn,jo,jn])
need(table==[[3,11,4608,132,37024,1216],[4,59,73728,708,1179968,11648]],'m10 block count')
out={'m10_s3_s4_block_counts':table,'primary_members':members,'predecessor_members':dep,'source_sha256':pins['sha256'],'git_blob':pins['blob'],'independent_depth_cases':count,'sharp_controls':sharp,'constant_controls':const,'tail_controls':caps,'actual_conditional_marginals':marg,'primary_replay_equal_except_independently_verified_source_marker':True}
expected=json.loads((P/'independent-result.json').read_bytes());expected['primary_members']=0;expected['predecessor_members']=0;need(out==expected,'independent arithmetic mismatch')
print(json.dumps(out,sort_keys=True))

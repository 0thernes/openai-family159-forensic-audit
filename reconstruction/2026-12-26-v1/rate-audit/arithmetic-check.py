import argparse
from fractions import Fraction
from pathlib import Path
import json
def ck(ok,msg):
 if not ok:raise ValueError(msg)
def nthceil(p,t):
 a,b=0,p+1
 while a+1<b:
  m=(a+b)//2
  if m**t>=p:b=m
  else:a=m
 return b
# Exact selected amplification level for integer p: K^(4j)<=p<K^(4(j+1)).
amp=[]
for K in (3,4,8):
 for p in (2,20,81,256,4096,10000):
  j=0
  while K**(4*(j+1))<=p:j+=1
  ck(K**(4*j)<=p<K**(4*(j+1)),'floor level')
  lower=4**(K**j)
  R=(p+2)
  for _ in range(j):R=(R+2)**K
  ck(R>=(p+2)**(K**j),'recurrence lower')
  amp.append((K,p,j,R.bit_length(),lower.bit_length()))
# Abstract reset countermodel: actual p_i decline at least ceil(p_i^(1/8)),
# log side X_i shrinks by 1/8. Initial X polynomial in p; resource floor even 1.
reset=[]
for r in (8,16,32,64,128):
 p0=r**8
 for a in (2,4,8):
  X=Fraction(p0**a);p=p0;t=0
  while X>=1 and p>2:
   X/=8;p-=nthceil(p,8);t+=1
  ck(X<1 and p>p0//2,'abstract reset ends at high parameter')
  reset.append({'startParameter':p0,'logLengthPolynomialDegree':a,'availableSteps':t,'remainingParameter':p,'remainingShare':str(Fraction(p,p0))})
# K=2^m makes β and η exact rationals. Existing β fixed; abstract proposed β interval.
rates=[]
for m in (2,3,4,8):
 nu=Fraction(1,4*m);beta=1-nu/2;eta=1/beta-1
 proposed=1-nu+nu/4
 ck(proposed<beta and proposed>1-nu and proposed>Fraction(1,4),'potential budget')
 rates.append({'K':2**m,'nu':str(nu),'betaLiteral':str(beta),'etaLiteral':str(eta),'betaProposed':str(proposed),'etaProposed':str(1/proposed-1),'scope':'parameters only; no external Lean proof modification'})
# Exact integer comparison for M03 floor-log cutoffs at low q.
cut=[]
for q in range(1,6):
 e=2**(2*q+3);T=2**e
 # Binary log floors use bit_length.
 f=lambda n:(n.bit_length()-1).bit_length()-1
 ck(f(T-1)==2*(q+1) and f(T)==2*(q+1)+1,'sharp floor threshold')
 cut.append({'q':q,'powerOf2':e,'FBefore':f(T-1),'FAt':f(T)})
out={'amplificationControls':amp,'abstractResetCountermodels':reset,'exactRateExamples':rates,'M03FloorControls':cut,'scope':'independent elementary arithmetic checks, not replay external proof or quantitative extraction'}
ap=argparse.ArgumentParser(description='Independent exact arithmetic controls');ap.add_argument('--output',required=True,type=Path);a=ap.parse_args();O=a.output.resolve();O.mkdir(parents=True,exist_ok=False);(O/'arithmetic-replay.json').write_text(json.dumps(out,indent=2)+'\n','utf8')
print(len(amp),len(reset),len(rates),len(cut))

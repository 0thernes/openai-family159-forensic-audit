import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def check_manifest():
 seen=set()
 for row in (P/'SHA256SUMS').read_text(encoding='utf8').splitlines():
  h,n=row.split('  ',1);assert n not in seen and sha((P/n).read_bytes())==h,n;seen.add(n)
 assert seen=={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x.name!='SHA256SUMS'}
def run():
 arg=argparse.ArgumentParser();arg.add_argument('--upstream',type=Path);a=arg.parse_args()
 check_manifest()
 source=json.loads((P/'SOURCE-PROVENANCE.json').read_text(encoding='utf8'))
 receipt=json.loads((P/'REPLAY-RECEIPT.json').read_text(encoding='utf8'))
 env=os.environ.copy()
 if a.upstream:env['FAMILY159_UPSTREAM']=str(a.upstream.resolve())
 done=[]; skipped=[]
 source_linked={'rational-quotient-metric','fourier-removal-explicit','scalar-stepdrop-direct'}
 for name,entry in source.items():
  for f,d in entry['included'].items():assert sha((P/name/f).read_bytes())==d['sha256'],(name,f)
 for name in receipt['exact_replay']:
  if name in source_linked and not a.upstream:skipped.append(name);continue
  r=json.loads(subprocess.check_output([sys.executable,'-B',str(P/name/'verify.py')],cwd=P/name,env=env))
  assert r==json.loads((P/name/'result.json').read_text(encoding='utf8')),name
  done.append(name)
 print(json.dumps({'status':'PASS','packet_manifests':len(source),'exact_replays':done,'source_linked_not_run':skipped,'scope':'bytes, exact finite controls and selected object integrity only'},indent=2))
if __name__=='__main__':run()

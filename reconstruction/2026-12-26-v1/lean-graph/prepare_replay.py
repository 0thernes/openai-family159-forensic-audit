from pathlib import Path
from hashlib import sha256
import json,subprocess,argparse
ap=argparse.ArgumentParser(description='Prepare exact upstream replay without modifying source checkout');ap.add_argument('--upstream',required=True,type=Path);ap.add_argument('--graph-dir',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);a=ap.parse_args();R=a.upstream.resolve();P=a.graph_dir.resolve()
A=json.loads((P/'graph-3344da59.json').read_bytes());B=json.loads((P/'graph-adc7f124.json').read_bytes())
assert A['files']==B['files'] and A['roots_topological_order']==B['roots_topological_order']
rev=A['commit']; out=a.output.resolve()
assert not out.exists()
out.mkdir(parents=True,exist_ok=False)
# All actual source imports in this closure are Mathlib. Package projection is independently authored.
assert all(n.split('.')[0]=='Mathlib' for n in A['external_import_names'])
p=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def get(oid):
 p.stdin.write((oid+'\n').encode());p.stdin.flush()
 hdr=p.stdout.readline().decode().split();assert hdr[0]==oid and hdr[1]=='blob'
 data=p.stdout.read(int(hdr[2]));assert len(data)==int(hdr[2]) and p.stdout.read(1)==b'\n';return data
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
try:
 for m,v in A['files'].items():
  q=(out/v['path'][5:]).resolve();assert q.is_relative_to(out.resolve())
  data=get(v['git_blob']);assert sha256(data).hexdigest()==v['sha256']
  q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
finally:p.stdin.close();p.stdout.close();assert p.wait()==0
(out/'LICENSE.upstream').write_bytes(git('show',rev+':LICENSE'))
(out/'lean-toolchain').write_bytes(git('show',rev+':lean/lean-toolchain'))
# Keep exactly the pinned Mathlib dependency. No upstream source declarations modified.
lake='''import Lake
open Lake DSL
package Family159Replay where
  version := v!"0.1.0"
  fixedToolchain := true
  leanOptions := #[⟨`autoImplicit, false⟩]
require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "d13f23b723b8a846827a245b89c10fc7d3f11612"
lean_lib OAI
lean_lib ComparatorChallenges
'''
(out/'lakefile.lean').write_bytes(lake.encode('utf8'))
(out/'AuditConclusions.lean').write_bytes('''import OAI.Combinatorics.Progressions.Results.Conclusions
#check OAI.Erdos3.manuscriptQuantitativeDensityTheorem
#check OAI.Erdos3.manuscriptReciprocalProgressionTheorem
#print axioms OAI.Erdos3.manuscriptQuantitativeDensityTheorem
#print axioms OAI.Erdos3.manuscriptReciprocalProgressionTheorem
'''.encode('utf8'))
files=sorted(q for q in out.rglob('*') if q.is_file())
m=''.join(sha256(q.read_bytes()).hexdigest()+'  '+q.relative_to(out).as_posix()+'\n' for q in files)
(out/'SOURCE_SHA256SUMS').write_bytes(m.encode())
receipt={'source_commit':rev,'comparison_commit':B['commit'],'same_lexical_closure':True,'upstream_source_modules':len(A['files']),'source_bytes':A['closure_bytes'],'external_dependency':'mathlib4 d13f23b723b8a846827a245b89c10fc7d3f11612','files':len(files),'manifest_sha256':sha256(m.encode()).hexdigest(),'scope':'Prepared immutable source replay subset, not a completed build. Upstream challenge file deliberately contains a placeholder, excluded from source proof audit. AuditConclusions imports actual upstream proof and prints both named theorem axioms; no new proof of upstream claim.'}
(out/'PREPARED_REPLAY_RECEIPT.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode());print(json.dumps(receipt))

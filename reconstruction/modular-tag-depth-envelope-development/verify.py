from pathlib import Path
import argparse,hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
pa=argparse.ArgumentParser();pa.add_argument('--upstream');a=pa.parse_args()
seen=set()
for line in (P/'SHA256SUMS').read_text(encoding='ascii').splitlines():
 h,n=line.split('  ',1);q=(P/n).resolve();assert q.is_relative_to(P) and n not in seen and H(q.read_bytes())==h;seen.add(n)
assert seen=={f.relative_to(P).as_posix() for f in P.rglob('*') if f.is_file() and f.name!='SHA256SUMS'}
prov=json.loads((P/'SOURCE-PROVENANCE.json').read_bytes());assert len(prov)==2
for row in prov.values():
 for f,v in row['included'].items():assert H((P/f).read_bytes())==v['sha256'] and row['original_members'][v['original_name']]==v['original_sha256']
argv=['--upstream',a.upstream] if a.upstream else []
raw=subprocess.check_output([sys.executable,'-B',str(P/'verify-independent.py'),*argv]);out=json.loads(raw)
assert out['independent_depth_cases']==7020 and out['sharp_controls']==693 and out['tail_controls']==1920
assert out['actual_conditional_marginals']==216 and out['m10_s3_s4_block_counts']==[[3,11,4608,132,37024,1216],[4,59,73728,708,1179968,11648]]
print('PASS modular tag-depth original + independent exact arithmetic;', 'exact Git source object checked' if a.upstream else 'source pin metadata only; no Lean')

from pathlib import Path
import hashlib,json,subprocess,sys
p=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
seen=set()
for row in (p/'SHA256SUMS').read_text().splitlines():
 a,n=row.split('  ',1);assert n not in seen and h((p/n).read_bytes())==a,n;seen.add(n)
assert seen=={x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='SHA256SUMS'}
result=json.loads(subprocess.check_output([sys.executable,'-B',str(p/'controls.py')],cwd=p))
expected=json.loads((p/'general-stepdrop-square-uniformity/result.json').read_text())
assert result['checks']==expected['checks'] and result['total']==expected['total']==3128
print('PASS: 3128 exact structural controls and manifest, not integrated C1-C8 proof')

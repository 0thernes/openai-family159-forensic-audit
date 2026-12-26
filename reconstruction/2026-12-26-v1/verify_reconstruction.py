"""Offline integrity/status verification. No Lean invocation or upstream checkout access."""
from pathlib import Path
from hashlib import sha256
import json
import csv

ROOT = Path(__file__).resolve().parent

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8-sig'))

def main():
    raw = (ROOT/'SHA256SUMS').read_bytes()
    paths = sorted(q for q in ROOT.rglob('*') if q.is_file() and q.name != 'SHA256SUMS')
    expect = ''.join(f'{digest(q)}  {q.relative_to(ROOT).as_posix()}\n' for q in paths).encode()
    require(raw == expect, 'incomplete or stale companion manifest')
    provenance = load('SOURCE_PROVENANCE.json')
    require(len(provenance)==23 and len({r['path'] for r in provenance})==23,'source provenance count')
    for r in provenance:
        require(digest(ROOT/r['path'])==r['public_sha256'],r['path'])
    A = load('lean-graph/graph-3344da59.json')
    B = load('lean-graph/graph-adc7f124.json')
    require(A['commit']=='3344da59991ed94f9ba711217b29c1d760badfa6' and
            B['commit']=='adc7f1241b42e322a6451854ab7e4b4c146bf78a','source pins')
    require(A['files']==B['files'] and A['roots_topological_order']==B['roots_topological_order'],'graph divergence')
    roots=A['roots_topological_order']
    require(len(A['files'])==4775 and len(roots['OAI.Combinatorics.Progressions.Main'])==4774 and
            len(roots['OAI.Combinatorics.Progressions.Results.Conclusions'])==4136 and
            len(roots['ComparatorChallenges.ErdosReciprocal'])==1,'root counts')
    R=load('lean-replay-review/review.json')
    require(R['sha256_match_count']==4136 and R['source_bytes']==52171954 and R['lexical_trust_flags']==[],'source review')
    require(len(R['challenge_definitions'])==3 and all(r['exact_whitespace_normalized_match'] is True
            for r in R['challenge_definitions'].values()) and R['challenge_contains_sorry'] is True,'challenge scope')
    M=load('manuscript-map/reference-index.json')
    require(len(M['labels'])==316 and len(M['references'])==777 and M['unresolved']==[],'manuscript reference map')
    with (ROOT/'manuscript-map/theorem-environments.csv').open(encoding='utf-8-sig',newline='') as f:
        require(len(list(csv.DictReader(f)))==124,'manuscript theorem environment map')
    S=load('rate-audit/source-receipt.json')
    require(S['count']==25 and all(r['sameAsPrior'] for r in S['sources']),'rate source pin')
    QA=load('manuscript-map/pdf-qa.json')
    require(QA['pages']==7 and QA['out_of_bounds_spans']==[] and QA['overfull_hboxes']==0 and
            digest(ROOT/'manuscript-map/Family159-Manuscript-Map.pdf')==QA['pdf_sha256'],'PDF receipt')
    P=load('PORTABLE-REPLAY-RECEIPT.json')
    require(P['status']=='PASS' and P['prepared_files']==4779 and P['prepared_receipt_bytes_equal'] is True and
            P['prepared_source_manifest_sha256']==load('lean-graph/prepared-replay.json')['manifest_sha256'] and
            len(P['artifacts'])==8,'portable replay scope')
    for r in P['artifacts']:
        require(r['replayed_normalized_bytes_equal'] is True and digest(ROOT/r['artifact'])==r['sha256'],r['artifact'])
    require('No Lean build' in P['scope'] and 'not a completed build' in load('lean-graph/prepared-replay.json')['scope'],'premature promotion')
    print(f'Verified {len(paths)} companion members, source pins and recorded scope. No Lean run.')

if __name__=='__main__':
    main()
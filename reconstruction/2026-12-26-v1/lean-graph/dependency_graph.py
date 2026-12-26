from pathlib import Path
from collections import Counter,deque
from hashlib import sha256
import json,re,subprocess,sys,argparse
sys.setrecursionlimit(50000)
ap=argparse.ArgumentParser(description='Compute exact import closures from pinned upstream Git objects');ap.add_argument('--upstream',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);a=ap.parse_args();R=a.upstream.resolve();P=a.output.resolve();P.mkdir(parents=True,exist_ok=False)
REVS=('3344da59991ed94f9ba711217b29c1d760badfa6','adc7f1241b42e322a6451854ab7e4b4c146bf78a')
ROOTS=('OAI.Combinatorics.Progressions.Main','OAI.Combinatorics.Progressions.Results.Conclusions','ComparatorChallenges.ErdosReciprocal')
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
def tree(rev):
    out={}
    for entry in git('ls-tree','-rz',rev,'--','lean/').split(b'\0'):
        if not entry:continue
        h,p=entry.split(b'\t',1); meta=h.decode().split(); name=p.decode()
        if name.endswith('.lean') and meta[1]=='blob':
            out[name[5:-5].replace('/','.')]=(name,meta[2])
    return out
def strip_comments(src):
    # Preserve strings and line breaks. Only import command extraction; not elaboration.
    out=[];i=0;depth=0;quoted=False;escaped=False
    while i<len(src):
        c=src[i]; pair=src[i:i+2]
        if depth:
            if pair=='/-':depth+=1;i+=2;continue
            if pair=='-/':depth-=1;i+=2;continue
            if c=='\n':out.append(c)
            i+=1;continue
        if quoted:
            out.append(c)
            if escaped:escaped=False
            elif c=='\\':escaped=True
            elif c=='"':quoted=False
            i+=1;continue
        if pair=='/-':depth=1;i+=2;continue
        if pair=='--':
            n=src.find('\n',i)
            if n<0: break
            i=n;continue
        if c=='"':quoted=True
        out.append(c);i+=1
    assert depth==0
    return ''.join(out)
def parse(src):
    s=strip_comments(src)
    rows=[]
    for line in s.splitlines():
        m=re.match(r'^\s*(?:(?:public|private|meta)\s+)*import\s+(.+)$',line)
        if not m:continue
        rhs=m.group(1).strip()
        if rhs.startswith('all '):rhs=rhs[4:]
        # Lean imports are bare dotted module identifiers here. Fail on unexpected syntax.
        for n in rhs.split():
            assert re.fullmatch(r'[\w.\u0080-\uffff]+',n),(line,n)
            rows.append(n)
    return rows
def batch():
    return subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def raw(p,oid):
    p.stdin.write((oid+'\n').encode());p.stdin.flush()
    hdr=p.stdout.readline().decode().split();assert hdr[0]==oid and hdr[1]=='blob',hdr
    data=p.stdout.read(int(hdr[2]));assert p.stdout.read(1)==b'\n';return data
def graph(rev):
    modules=tree(rev); q=deque(ROOTS); seen={}; ext=set()
    p=batch()
    try:
        while q:
            n=q.popleft()
            if n in seen:continue
            if n not in modules:ext.add(n);continue
            path,oid=modules[n];b=raw(p,oid);s=b.decode('utf-8-sig')
            deps=parse(s)
            seen[n]={'path':path,'git_blob':oid,'sha256':sha256(b).hexdigest(),'bytes':len(b),'lines':len(s.splitlines()),'imports':deps}
            q.extend(deps)
    finally:p.stdin.close();p.stdout.close();assert p.wait()==0
    # Distinct roots closures, topological dependency order and cycle detection.
    def closure(root):
        done=set(); an=set(); order=[]
        def dfs(n):
            if n not in seen or n in done:return
            assert n not in an,'cycle '+n
            an.add(n)
            for d in seen[n]['imports']:dfs(d)
            an.remove(n);done.add(n);order.append(n)
        dfs(root);return order
    result={'commit':rev,'roots':ROOTS,'source_tree_lean_modules':len(modules),'closure_nodes':len(seen),'closure_edges':sum(len(v['imports']) for v in seen.values()),'closure_bytes':sum(v['bytes'] for v in seen.values()),'external_import_names':sorted(ext),'roots_topological_order':{r:closure(r) for r in ROOTS},'files':{k:seen[k] for k in sorted(seen)},'scope':'Lexical dependency closure from immutable Git blobs; not Lean elaboration, axiom audit or independent proof.'}
    return result
for rev in REVS:
    a=graph(rev);(P/f'graph-{rev[:8]}.json').write_bytes((json.dumps(a,ensure_ascii=False,indent=2)+'\n').encode())
    print(rev,a['closure_nodes'],a['closure_edges'],a['closure_bytes'],len(a['external_import_names']),{k:len(v) for k,v in a['roots_topological_order'].items()})
    print('external',a['external_import_names'][:20])

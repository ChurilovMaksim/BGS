#!/usr/bin/env python3
"""Conservative lexical supplement for a fresh Lake --wfail build.
Not a Lean parser or adversarial proof checker. Retains strings intentionally.
"""
from pathlib import Path
import argparse,hashlib,json,re,subprocess
TOKEN = re.compile(r'(?<![\w\'])\b(?:sorry|admit|sorryAx)\b(?![\w\'])|\bwarn\s*\.\s*sorry\b|\bwarningAsError\b|\bdebug\s*\.\s*skipKernelTC\b')
# Keep exact byte positions in decoded UTF-8 text; mask comments only.
def mask_comments(s: str) -> str:
    out=list(s); i=0; n=len(s)
    def mask(start,end):
        for j in range(start,end):
            if out[j]!='\n':out[j]=' '
    while i<n:
        if s.startswith('/-',i):
            start=i;i+=2;depth=1
            while i<n and depth:
                if s.startswith('/-',i):depth+=1;i+=2
                elif s.startswith('-/',i):depth-=1;i+=2
                else:i+=1
            if depth:raise ValueError('unterminated nested block comment')
            mask(start,i)
        elif s.startswith('--',i):
            start=i;end=s.find('\n',i);i=n if end<0 else end;mask(start,i)
        elif s[i]=='«':
            end=s.find('»',i+1)
            if end<0:raise ValueError('unterminated quoted identifier')
            i=end+1
        elif s[i]=='r' and (i==0 or not (s[i-1].isalnum() or s[i-1] in "_'")) and (m:=re.match(r'r(#+)"',s[i:])):
            close='"'+m.group(1);end=s.find(close,i+len(m.group(0)))
            if end<0:raise ValueError('unterminated raw string')
            i=end+len(close)
        elif s[i]=='"':
            i+=1
            while i<n:
                if s[i]=='\\':i+=2
                elif s[i]=='"':i+=1;break
                else:i+=1
            else:raise ValueError('unterminated string')
        elif s[i]=="'" and (i==0 or not (s[i-1].isalnum() or s[i-1] in "_'")) and (m:=re.match(r"'(?:\\[^'\n]+|[^'\n\\])'",s[i:])):
            i+=len(m.group(0))
        else:i+=1
    return ''.join(out)

def violations(s):
    v=mask_comments(s)
    return [{'line':s.count('\n',0,m.start())+1,'token':m.group(0)} for m in TOKEN.finditer(v)]

def run(root,head):
    def git(*args):return subprocess.check_output(['git','-C',str(root),*args])
    current=git('rev-parse','HEAD').decode().strip()
    if head!=current:raise ValueError('wrong checkout HEAD')
    paths=sorted(p for p in git('ls-tree','-r','--name-only',head,'formalization').decode().splitlines() if p=='formalization/Bgs.lean' or p.startswith('formalization/Bgs/') and p.endswith('.lean'))
    if not paths:raise ValueError('no active source paths')
    actual={str(p.relative_to(root)) for p in (root/'formalization/Bgs').rglob('*.lean')}|{'formalization/Bgs.lean'}
    if actual!=set(paths):raise ValueError('active source roster drift')
    rows=[]
    for p in paths:
        b=git('show',head+':'+p)
        if (root/p).read_bytes()!=b:raise ValueError('source drift '+p)
        rows.append(dict(path=p,sha256=hashlib.sha256(b).hexdigest(),forbidden=violations(b.decode())))
    return dict(schema='bgs-source-warnings-guard-v1',scope='lexical supplement only: strings conservatively retained, no adversarial macro security',head=head,tree=git('rev-parse','HEAD^{tree}').decode().strip(),source_count=len(rows),rows=rows,status='FAIL' if any(x['forbidden'] for x in rows) else 'PASS')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--head',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=run(a.root.resolve(),a.head);a.output.write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n'); print(r['status'],r['source_count']);raise SystemExit(0 if r['status']=='PASS' else 1)

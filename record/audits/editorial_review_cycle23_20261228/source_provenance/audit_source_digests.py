#!/usr/bin/env python3
"""Independent audit of explicit full-length historical SHA citations in maintained mathematical sources.
A hash hit establishes provenance only, never a proof. Unknown references remain unknown.
"""
from pathlib import Path
import argparse, re,hashlib,collections,json,subprocess
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);a=p.parse_args()
root=a.repo.resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
files=collections.defaultdict(list)
tracked=subprocess.check_output(['git','-C',str(root),'ls-files','-z']).decode().split('\0')
evidence=collections.defaultdict(list)
for rel in tracked:
 if rel.startswith('evidence/') and rel.endswith('.md'):evidence[Path(rel).name].append(rel)
for q in (root/'mathematics').rglob('*.md'): files[q.name].append(q)
pat=re.compile(r'`([^\x60\n]+\.md)`(?:\s*(?:\(|\*\*))*\s*(?:SHA(?:256)?\s*)?`?([0-9a-f]{64})\b',re.I)
out=[]
for p in sorted((root/'mathematics').rglob('*.md')):
 try:s=p.read_text()
 except UnicodeDecodeError:continue
 for m in pat.finditer(s):
  x=Path(m[1]).name
  if len(files[x])!=1:continue
  q=files[x][0];rel=str(q.relative_to(root));b=q.read_bytes();cur=sha(b);target=m[2].lower()
  hit=None
  for candidate in [('current',b)]:
   if sha(candidate[1])==target:hit=candidate[0];break
  if not hit:
   ls=b.splitlines(keepends=True)
   # Remove only one complete explicitly marked registry paragraph, including a separating blank.
   for i,line in enumerate(ls[:12]):
    if not line.startswith((b'**Registry:**', b'**Companion to BGS-TRACE-')):continue
    for start,end in ((j,k) for j in range(max(0,i-3),i+1) for k in range(i+1,min(len(ls),i+4)+1)):
     if start<0 or end>len(ls):continue
     removed=ls[start:end]
     if any(x.strip() and not x.startswith((b'**Registry:**',b'**Companion to BGS-TRACE-')) for x in removed):continue
     if sha(b''.join(ls[:start]+ls[end:]))==target:hit=f'current minus inserted Registry/Companion paragraph lines {start+1}-{end}';break
   # Direct historical exact object or same verified header removal from that version.
  if not hit:
   commits=subprocess.check_output(['git','-C',str(root),'log','--format=%H','--',rel],text=True).splitlines()
   for c in commits:
    try:v=subprocess.check_output(['git','-C',str(root),'show',c+':'+rel],stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:continue
    if sha(v)==target:hit='git object '+c;break
    ls=v.splitlines(keepends=True)
    for i,line in enumerate(ls[:12]):
     if not line.startswith((b'**Registry:**', b'**Companion to BGS-TRACE-')):continue
     for start,end in ((j,k) for j in range(max(0,i-3),i+1) for k in range(i+1,min(len(ls),i+4)+1)):
      if start<0 or end>len(ls):continue
      if any(x.strip() and not x.startswith((b'**Registry:**',b'**Companion to BGS-TRACE-')) for x in ls[start:end]):continue
      if sha(b''.join(ls[:start]+ls[end:]))==target:hit=f'git object {c} minus inserted Registry/Companion paragraph lines {start+1}-{end}';break
     if hit:break
    if hit:break
  if not hit:
   for e in evidence.get(x,[])+evidence.get(x[:-3]+'.original.md',[]):
    if sha((root/e).read_bytes())==target:hit='tracked exact historical evidence '+e;break
  out.append({'citing_source':str(p.relative_to(root)),'cited_source':rel,'line':s.count('\n',0,m.start())+1,'submitted_sha256':target,'tracked_sha256':cur,'recovery':hit})
res={'scope':'explicit adjacent full 64-hex citations to unique maintained mathematical Markdown basenames only; no proof inference','rows':out,'counts':dict(collections.Counter('matched' if x['recovery'] else 'unresolved' for x in out))}
print(json.dumps(res,indent=2,ensure_ascii=False))

import collections,json
from pathlib import Path
p=Path('/workspace/shared/bgs-cycle54-build-20261229/BGS_unified.toc')
def groups(s,i):
 out=[]
 while i<len(s):
  while i<len(s) and s[i].isspace():i+=1
  if i>=len(s) or s[i]!='{':break
  j=i+1;depth=1
  while depth and j<len(s):
   if s[j]=='{' and s[j-1]!='\\':depth+=1
   if s[j]=='}' and s[j-1]!='\\':depth-=1
   j+=1
  if depth:raise ValueError(s)
  out.append(s[i+1:j-1]);i=j
 return out
rows=[]
for l in p.read_text().splitlines():
 if not l.startswith('\\contentsline'):continue
 g=groups(l,len('\\contentsline'))
 if len(g)!=4:raise ValueError(l[:100])
 kind,title,page,anchor=g;n=None
 if title.startswith('\\numberline '):
  x=groups(title,len('\\numberline '));n=x[0]
  title=title[len('\\numberline {')+len(n)+1:]
 rows.append({'kind':kind,'num':n,'title':title,'page':page,'anchor':anchor})
sections=[x for x in rows if x['kind']=='section' and x['num']]
by=collections.defaultdict(list)
for x in sections:by[x['title']].append(x)
dups={k:v for k,v in by.items() if len(v)>1}
if [int(x['num']) for x in sections]!=list(range(1,len(sections)+1)):raise ValueError('section order')
print('actual toc rows',len(rows),'sections',len(sections),'parts',sum(x['kind']=='part' for x in rows),'duplicate numbered exact titles',len(dups))
print('unnum section entries',[(x['title'],x['page']) for x in rows if x['kind']=='section' and not x['num']])
Path('compiled-toc-audit.json').write_text(json.dumps({'rows':rows,'duplicates':dups},indent=2)+'\n')

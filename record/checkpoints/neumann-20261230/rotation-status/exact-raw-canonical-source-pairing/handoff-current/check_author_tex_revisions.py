"""Independent raw comparison; no source or renderer edits."""
from pathlib import Path
import hashlib,re,json
w=Path(__file__).parent.parent;hs=lambda b:hashlib.sha256(b).hexdigest();r=[]
for a,b,n,d in [('10159950','0a35533c',302,5),('c6c12342','e12638aa',92,4),('c6e29205','18f74c46',124,5)]:
 f=next(p for p in (w/'spectral62').glob('*_canonical.md') if hs(p.read_bytes()).startswith(b));o=f.with_name(f.name.replace('_canonical.md','.md'));s=o.read_bytes();t=f.read_bytes();assert hs(s).startswith(a) and all(k not in s for k in [b'$$',b'\\$',b'`',b'\\(',b'\\)']);sp=re.split(br'(\\\[.*?\\\])',s,flags=re.S);out=[];events=[]
 for seg in sp:
  if seg.startswith(b'\\['):assert b'$' not in seg;out.append(seg);events.append(('display',seg[2:-2]));continue
  parts=seg.split(b'$');assert len(parts)%2==1;out.append(b''.join(b'\\('+x+b'\\)' if i%2 else x for i,x in enumerate(parts)));events.extend(('inline' if i%2 else 'prose',x) for i,x in enumerate(parts))
 assert b''.join(out)==t and b'$' not in t and n==sum(k=='inline' for k,v in events) and d==sum(k=='display' for k,v in events)
 trace=b''.join(k.encode()+b':'+str(len(v)).encode()+b':'+v for k,v in events);r.append(dict(original=o.name,canonical=f.name,old=hs(s),new=hs(t),prose_inline_display=n+d+(len(events)-n-d),inline=n,display=d,ordered_bytes_sha256=hs(trace)))
(w/'handoff-current/author_tex_revisions_replay.json').write_text(json.dumps({'scope':'Raw serialization only, exact byte reconstruction and token boundaries; no scientific revision, renderer or registry change.','revisions':r},indent=2)+'\n');print(r)

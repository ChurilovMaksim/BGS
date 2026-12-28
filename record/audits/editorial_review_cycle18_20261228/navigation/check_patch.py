from pathlib import Path,PurePosixPath
import re,subprocess,hashlib,posixpath,urllib.parse
BASE="38085828ee93d071bfcbce21436b2eaa0853af6c"
ROOT=Path("/tmp/bgs-audit-integrate")
D=Path(__file__).parent
def git(*args):
 return subprocess.check_output(["git","-C",str(ROOT),*args])
tracked=set(git("ls-tree","-r","--name-only",BASE).decode().splitlines())
def file_at(f):
 p=D/"new"/f
 return p.read_text() if p.is_file() else git("show",BASE+":"+f).decode()
for p in sorted((D/"old").rglob("*")):
 if not p.is_file(): continue
 f=str(p.relative_to(D/"old")); old=p.read_bytes(); new=(D/"new"/f).read_bytes()
 assert old==git("show",BASE+":"+f)
 print(f, "old",hashlib.sha256(old).hexdigest(),"new",hashlib.sha256(new).hexdigest())
 def generated(s):
  return re.findall(rb"<!-- BEGIN GENERATED:.*?<!-- END GENERATED:.*?-->",s,re.S)
 assert generated(old)==generated(new),f
links=0; anchors=0; issues=[]
for p in sorted((D/"new").rglob("*")):
 if not p.is_file():continue
 f=str(p.relative_to(D/"new"))
 for href in re.findall(r"\]\(([^)]+)\)",p.read_text()):
  url=urllib.parse.urlsplit(href)
  if url.scheme or url.netloc: continue
  path=urllib.parse.unquote(url.path)
  target=posixpath.normpath(posixpath.join(posixpath.dirname(f),path)) if path else f
  if target not in tracked and not any(x.startswith(target+"/") for x in tracked):
   issues.append((f,href,target));continue
  links+=1
  if url.fragment and target.endswith(".md"):
   frag=urllib.parse.unquote(url.fragment)
   text=file_at(target)
   explicit=set(re.findall(r'\bid=["\']([^"\']+)["\']',text))
   slug=lambda s: re.sub(r"[^\w\- ]","",s.lower()).replace(" ","-")
   headings={slug(h) for h in re.findall(r"^#{1,6}\s+(.+?)\s*$",text,re.M)}
   if frag in explicit or frag in headings: anchors+=1
   else: print("FRAGMENT manual review",f,href)
assert not issues,issues
print("PASS exact input hashes; unchanged generated blocks; local Markdown links",links,"matched explicit/heading fragments",anchors)

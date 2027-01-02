#!/usr/bin/env python3
"""Rehydrate exactly this receipt's published inputs, without running any code from those inputs. Run only in a fresh scratch directory."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import os,subprocess as S,sys
repo=Path(sys.argv[1]).resolve();H='3720f6c5f8ad6e00b72905ecd887189618a182ed';M='fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e';R='record/checkpoints/hilbert-20270102'
for x in ['1241','1243','scan','older','stable-80.zip']:
 if Path(x).exists():raise RuntimeError('use empty workspace: '+x)
for r in (H,M):S.run(['git','-C',str(repo),'cat-file','-e',r+'^{commit}'],check=True)
data=S.check_output(['git','-C',str(repo),'ls-tree','-r','-z',H+':'+R]);
for line in data.rstrip(b'\0').split(b'\0'):
 meta,path=line.split(b'\t',1);p=PurePosixPath(path.decode());mode,t,oid=meta.decode().split();
 if mode!='100644' or t!='blob' or p.is_absolute() or '..' in p.parts:raise RuntimeError('unexpected tree entry')
 filename=p.name;zipfile=filename.endswith('.zip');ispart=filename.startswith('jan2-provisional-80.zip.part-');targets=[]
 if not zipfile and not ispart:targets.append(Path('scan')/p)
 if p.parts[0] in ('turn-1241','turn-1243'):targets.append(Path(p.parts[0].removeprefix('turn-')).joinpath(*p.parts[1:]))
 elif zipfile:targets.append(Path('older')/filename)
 if not targets:continue
 b=S.check_output(['git','-C',str(repo),'cat-file','blob',oid]);
 for f in targets:f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
a=b''.join(Path('1243/jan2-provisional-80.zip.part-0'+str(i)).read_bytes() for i in [0,1]);
if sha256(a).hexdigest()!='1be0414761d52fc0c604cc7ef0c2580506a831283d7c102b0deac42a2a785441':raise RuntimeError('wrong reassembled bytes')
Path('stable-80.zip').write_bytes(a)

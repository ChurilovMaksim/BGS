#!/usr/bin/env python3
"""Replay provided scientific files, with exact inputs and a fresh private staging tree per test."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory


def require(value, message):
    if not value:
        raise ValueError(message)


def safe(s):
    p=PurePosixPath(s);require(isinstance(s,str) and not p.is_absolute() and '..' not in p.parts and str(p)==s and len(p.parts)>0 and '\\' not in s, 'unsafe packet path');return p


def fields(data):
    # Only deterministic discrete control inventories; finite floating output
    # is tested by the frozen programs' own tolerances, not exact host bytes.
    return {k:v for k,v in data.items() if k in ('checks','counts','negative','controls','result','status','source','sources','source_sha256','total','native_marked_traces','wrong_one_sided_marked_traces','pair_weights','intersecting_budget','quartic_budget','complete_completions','nonempty_gap_shapes','combined')}


def run(root, manifest, selected=None):
    cat=json.loads(Path(manifest).read_bytes()); require(cat.get('schema')=='bgs-raw-program-packet-v1','wrong packet schema'); root=Path(root).resolve()
    archives=cat.get('raw_utf8',{}); files={}
    for tgt,b in cat['stage'].items():
        safe(tgt);p=root/safe(b['source']);require(p.resolve().is_relative_to(root),'source outside root');source=p.read_bytes();require(sha256(source).hexdigest()==b['source_sha256'],'tracked source mismatch '+tgt)
        content=archives[tgt].encode('utf-8') if tgt in archives else source
        if tgt in archives:
            normalized=b'\n'.join(x.rstrip(b' \t') for x in content.split(b'\n')).rstrip(b'\n')+b'\n'
            require(normalized==source,'historical and maintained text differ beyond whitespace '+tgt)
        require(sha256(content).hexdigest()==b['raw_sha256'],'frozen bytes mismatch '+tgt); files[tgt]=content
    programs=cat['programs'];require(set(archives)<=set(files) and len(programs)>0,'incomplete declared packet'); selected=list(programs) if selected is None else list(selected);require(set(selected)<=set(programs) and len(selected)==len(set(selected)),'unknown or duplicate program')
    out={}
    for tag in selected:
        z=programs[tag];file=z['path'];require(file in files,'missing input program '+tag);content=files[file]
        if 'replacement' in z:
            op=z['replacement']; old=op['before'].encode();new=op['after'].encode();require(old.endswith(b'\n') and new.endswith(b'\n') and content.count(old)==1,'ambiguous scientific repair '+tag);content=content.replace(old,new)
        require(sha256(content).hexdigest()==z['executed_sha256'],'executed code mismatch '+tag)
        with TemporaryDirectory(prefix='bgs-program-packet-') as name:
            directory=Path(name)
            for k,raw in files.items():
                f=directory/safe(k);f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(content if k==file else raw)
            env=dict(os.environ);env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1');p=subprocess.run([sys.executable,'-I','-B',str(directory/safe(file))],cwd=directory,env=env,capture_output=True,timeout=240)
            require(p.returncode==0,tag+' failed: '+p.stderr.decode(errors='replace')[-1000:]); j=json.loads(p.stdout)
        require(isinstance(j,dict) and z['inventory'] and fields(j)==z['inventory'],'wrong control inventory '+tag);out[tag]={'role':z['role'],'executed_sha256':z['executed_sha256'],'status':'PASS'}
    return out

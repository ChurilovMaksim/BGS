#!/usr/bin/env python3
"""Lossless transport for a compiled PDF larger than the Git connector limit.
Validate all data before publishing a reconstructed file. No PDF transformation.
"""
import argparse,hashlib,json,os,tempfile
from pathlib import Path

def verify_parts(root:Path,receipt:dict,output:Path|None=None)->tuple[str,int]:
    root=root.resolve();base=(root/'manuscript'/'artifacts').resolve();parts=receipt.get('pdf_parts')
    if receipt.get('artifact_storage')!='exact_byte_parts_v1' or not isinstance(parts,list) or not parts:
        raise ValueError('missing exact byte-parts manifest')
    combined=hashlib.sha256();total=0;seen=set();tmp=None;stream=None
    try:
        if output is not None:
            output=output.resolve();output.parent.mkdir(parents=True,exist_ok=True)
            if output==root/'manuscript/BGS_unified.pdf':raise ValueError('choose an explicit separate reconstructed output; do not overwrite historical checked-in PDF')
            stream=tempfile.NamedTemporaryFile(dir=output.parent,prefix='.bgs-pdf-',delete=False);tmp=Path(stream.name)
        for part in parts:
            rel=part.get('path');size=part.get('bytes');expected=part.get('sha256')
            if not isinstance(rel,str) or P_is_absolute(rel) or type(size) is not int or size<=0 or not isinstance(expected,str) or len(expected)!=64:raise ValueError('invalid part metadata')
            p=(root/rel).resolve()
            if not p.is_relative_to(base) or p in seen or not p.is_file():raise ValueError('unsafe, missing or repeated part '+rel)
            seen.add(p);h=hashlib.sha256();n=0
            with p.open('rb') as f:
                while block:=f.read(1<<20):
                    total+=len(block);n+=len(block);h.update(block);combined.update(block)
                    if stream:stream.write(block)
            if n!=size or h.hexdigest()!=expected:raise ValueError('corrupt PDF part '+rel)
        if total!=receipt.get('pdf_bytes') or combined.hexdigest()!=receipt.get('pdf_sha256'):raise ValueError('reconstructed PDF hash or length mismatch')
        if stream:
            stream.flush();stream.close();os.replace(tmp,output);tmp=None
        return combined.hexdigest(),total
    finally:
        if stream and not stream.closed:stream.close()
        if tmp:tmp.unlink(missing_ok=True)

def P_is_absolute(s:str)->bool:return Path(s).is_absolute()

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--output',type=Path);a=p.parse_args();receipt=json.loads((a.root/'manuscript/current_snapshot.json').read_text());h,n=verify_parts(a.root,receipt,a.output);print(f'PASS exact PDF {n} bytes SHA-256 {h}')
if __name__=='__main__':main()

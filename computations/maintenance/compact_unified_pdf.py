#!/usr/bin/env python3
"""Lossless optional PDF packaging, with content and visual equality checks.

Use after the ordinary canonical TeX build. Dependencies (only for this
optional packaging step): PyMuPDF 1.26.6 and zopfli 0.2.3.post1. No font or image
resampling, no text changes, and no scientific source changes.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse, hashlib, json, os, tempfile
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('--receipt',type=Path,required=True);p.add_argument('--validate-existing',action='store_true');a=p.parse_args()
    import fitz
    assert a.source.resolve()!=a.output.resolve()
    if not a.validate_existing:
        import zopfli.zlib
        with tempfile.TemporaryDirectory(prefix='bgs-pdf-pack-') as td:
            middle=Path(td)/'streams.pdf'
            with fitz.open(a.source) as d:
                xrefs=sorted({x for page in d for x in page.get_contents()})
                for x in xrefs:
                    raw=d.xref_stream_raw(x);data=d.xref_stream(x);z=zopfli.zlib.compress(data,numiterations=3)
                    if len(z)<len(raw):
                        d.update_stream(x,z,compress=False);d.xref_set_key(x,'Filter','/FlateDecode');assert d.xref_stream(x)==data
                d.save(middle,garbage=3,use_objstms=1,deflate=False,no_new_id=True)
            with fitz.open(middle) as d:d.save(a.output,garbage=4,deflate=True,deflate_fonts=True,use_objstms=1,no_new_id=True,compression_effort=100)
    with fitz.open(a.source) as A,fitz.open(a.output) as B:
        assert len(A)==len(B) and A.get_toc(simple=True)==B.get_toc(simple=True)
        N=len(A);h=hashlib.sha256();samples=set([0,1,N-1,N-2]+[round((N-1)*i/24) for i in range(25)])
        def links(p):return [{k:v for k,v in x.items() if k not in ('xref','id')} for x in p.get_links()]
        for i in range(N):
            x,y=A[i],B[i];assert x.rect==y.rect and x.rotation==y.rotation and x.get_text()==y.get_text() and links(x)==links(y),(i,'page/text/link')
            c,d=x.read_contents(),y.read_contents();assert c==d,(i,'decompressed page stream');h.update(hashlib.sha256(c).digest())
            if i in samples:assert x.get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False).samples==y.get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False).samples,(i,'pixel render')
    digest=lambda p: hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
    result={'status':'PASS','pages':N,'same_decompressed_page_streams_sha256':h.hexdigest(),'same_text_geometry_links_outline':True,'exact_render_samples':sorted(samples),'raw_sha256':digest(a.source),'packed_sha256':digest(a.output),'raw_bytes':a.source.stat().st_size,'packed_bytes':a.output.stat().st_size,'pymupdf':fitz.VersionBind,'zopfli_version':'0.2.3.post1','algorithm':'page stream DEFLATE recompression (3 iterations), compressed PDF object streams and exact validation'}
    a.receipt.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()

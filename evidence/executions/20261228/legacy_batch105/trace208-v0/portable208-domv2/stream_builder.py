#!/usr/bin/env python3
"""Produce bounded-memory source transform of hash-pinned cert49_build.py.
Only output storage and diagnostic norms are changed; mathematical blocks,
Arb precision, conversion and scalar bounds are byte-identical source text.
Requires separate resource clearance for full V runs.
"""
if not __debug__: raise RuntimeError('optimized interpreter forbidden')
import argparse,hashlib
from pathlib import Path
PIN='2b5d693fe60da8f56e5e5e78dcf9a08bbbd84dd649212055831971b7bb363610'
def transform(src):
    if hashlib.sha256(src.encode()).hexdigest()!=PIN:raise RuntimeError('original source mismatch')
    replacements=[
      ('import sys, json, time, math','import sys, json, time, math, mmap'),
      ('    Amid=np.zeros((D,D),complex); Arad=np.zeros((D,D))', '''    # Newly created files are zero-filled by mmap semantics, no full heap arrays.
    Amid=np.lib.format.open_memmap(outp+f'_b{b}_mid.npy',mode='w+',dtype=np.complex128,shape=(D,D))
    Arad=np.lib.format.open_memmap(outp+f'_b{b}_rad.npy',mode='w+',dtype=np.float64,shape=(D,D))'''),
      ('''    np.save(outp+f'_b{b}_mid.npy',Amid); np.save(outp+f'_b{b}_rad.npy',Arad)
    radF=float(np.sqrt((Arad**2).sum())*(1+1e-10))
    res['sectors'][str(b)]=dict(rad_fro=radF,mid_fro=float(np.linalg.norm(Amid)),secs=round(time.time()-t1,1))''','''        # All written rectangles completed for this output core c2. Flush and
        # discard mapped pages only after durable writes (on Linux MAP_SHARED).
        Amid.flush(); Arad.flush()
        Amid._mmap.madvise(mmap.MADV_DONTNEED); Arad._mmap.madvise(mmap.MADV_DONTNEED)
    # Recompute diagnostic norms in bounded positive row slabs. For radii,
    # 1e-10 is the old factor, but not a certified D^2 sequential-sum bound;
    # use explicit conservative arithmetic guard, exactly as rest_dyadic.py.
    # Both diagnostics are independently recomputed in the certificate, and
    # neither is used to establish enclosure of individual entries.
    rsq=0.; msq=0.
    for i in range(0,D,64):
        r=Arad[i:i+64]; a=Amid[i:i+64]
        if not np.isfinite(r).all() or (r<0).any() or not np.isfinite(a).all():
            raise RuntimeError('nonfinite midpoint or invalid entrywise radius')
        rsq += float(np.sum(r*r)); msq += float(np.sum(a.real*a.real+a.imag*a.imag))
        if not math.isfinite(rsq) or not math.isfinite(msq) or min(rsq,msq)<0:
            raise RuntimeError('nonfinite or negative diagnostic square sum')
        del r,a
        Amid._mmap.madvise(mmap.MADV_DONTNEED); Arad._mmap.madvise(mmap.MADV_DONTNEED)
    k=2*D*D+2*D+10
    if k*U>=.5: raise RuntimeError('dimension exceeds roundoff guard')
    # Use exact input doubles in Arb; the gamma bound and subnormal allowance
    # are the same as the independently reviewed rest_dyadic norm scans.
    uu=arb(2)**-53; gam_k=k*uu/(1-k*uu)
    def upper_norm(s):
        v=(arb(s)/(1-gam_k)+arb(64)*D*D*arb(2)**-1022).sqrt()
        w=math.nextafter(float(v.upper()),math.inf)
        if not math.isfinite(w) or w<0: raise RuntimeError('invalid diagnostic norm')
        return w
    radF=upper_norm(rsq); midF=upper_norm(msq)
    Amid.flush(); Arad.flush(); del Amid,Arad
    res['sectors'][str(b)]=dict(rad_fro=radF,mid_fro=midF,secs=round(time.time()-t1,1))''')]
    for old,new in replacements:
        if src.count(old)!=1:raise RuntimeError('transform anchor count mismatch')
        src=src.replace(old,new)
    return src

def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if a.output.exists():raise RuntimeError('refuse overwrite')
    src=transform(a.source.read_text());compile(src,str(a.output),'exec');a.output.write_text(src)
    print('streamed builder SHA256',hashlib.sha256(src.encode()).hexdigest())
if __name__=='__main__':main()

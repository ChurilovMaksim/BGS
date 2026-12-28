#!/usr/bin/env python3
"""Memory-bounded arbitrary addition-chain fresh rest contour verifier.
Usage: rest_anchors.py prefix sector R comma_separated_powers output.json
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run without -O/-OO/PYTHONOPTIMIZE.")
import rest_dyadic as r
import sys,json,tempfile,os
from pathlib import Path
import numpy as np
from flint import arb
def main():
    pre,b,Rstr,planstr,out=sys.argv[1:6]; b=int(b);R=arb(Rstr)
    P=list(map(int,planstr.split(',')))
    if P!=sorted(set(P)) or P[0]!=1 or not R>0:raise RuntimeError('strict sorted plan starting at1 with R>0 required')
    pairs={}
    for k in P[1:]:
        cand=[(a,k-a) for a in P if 0<a<=k-a<k and k-a in P]
        if not cand:raise RuntimeError('plan not addition chain')
        # Prefer balanced products when both available.
        pairs[k]=max(cand)
    refs={k:sum(k in pair for pair in pairs.values()) for k in P}
    pm=pre+f'_b{b}_mid.npy';pr=pre+f'_b{b}_rad.npy'
    source=np.load(pm,mmap_mode='r');rad=np.load(pr,mmap_mode='r')
    if source.dtype!=np.complex128 or rad.dtype!=np.float64 or source.shape!=rad.shape:raise RuntimeError('invalid data format')
    d=source.shape[0]; info=json.load(open(pre+'.json'));pad=1+arb(2)**-40
    ds=[r.exact(info[k])*pad for k in ('delta1','delta2','Delta','Xnorm')]
    if d>10000 or any(not v>=0 for v in ds):raise RuntimeError('invalid metadata')
    epsA=r.radius_frob(rad);del rad
    pert=sum(ds[:3],epsA); X=ds[3]; gc=arb(2).sqrt()*r.gamma(2*d+2)
    fs,sp=r.norms(source); del source
    meta={1:(arb(0),fs,sp)}; anchors={1:sp}; logs=[]; done=None
    with tempfile.TemporaryDirectory(prefix='bgs-powers-',dir=os.environ.get('BGS_MATRIX_SCRATCH')) as td:
        files={1:pm}
        for k in P:
            if k>1:
                a,c=pairs[k]
                ea,fa,sa=meta[a]; ec,fc,sc=meta[c]
                A=np.load(files[a],mmap_mode='r')
                B=A if a==c else np.load(files[c],mmap_mode='r')
                # off-diagonal product relation, no normality assumed.
                e=sa*ec+sc*ea+ea*ec+gc*fa*fc+arb(64)*d*d*r.TINY
                stream=os.environ.get("BGS_STREAM_GEMM")=="1"
                fn=str(Path(td)/f"Y{k}.npy")
                if stream:
                    from dom_anchored import stream_product
                    M=stream_product(A,B,fn)
                else:M=A@B
                del A,B
                f,s=r.norms(M)
                if k==max(P) and os.environ.get("BGS_FINAL_GRAM")=="1":
                    from dom_anchored import gram_norm
                    s=arb.min(s,gram_norm(M,f,gc,arb(64)*d*d*r.TINY))
                meta[k]=(e,f,s);anchors[k]=s+e
                # Save only powers needed later; norm metadata alone for inference.
                for z in set((a,c)):
                    refs[z]-=1
                    if refs[z]==0 and z!=1:os.unlink(files.pop(z))
                if refs[k]>0:
                    if not stream:np.save(fn,M)
                    files[k]=fn
                del M
                if stream and refs[k]==0:os.unlink(fn)
            N=r.inferred(anchors,k)
            best=None
            for p in range(1,k+1):
                C=r.full_bound(N,p,R,X,pert)
                if C and (best is None or C[0].upper()<best[0].upper()):best=C+(p,)
            e,f,s=meta[k]; log=dict(k=k,pair=pairs.get(k),error=e.str(25,radius=True),Fro=f.str(25,radius=True),spectral=s.str(25,radius=True),anchor=anchors[k].str(25,radius=True))
            if best:
                log.update(p=best[3],F_upper=r.upper(best[0]),F_str=best[0].str(25,radius=True))
                if best[0]<1:done=best
            print(json.dumps(log),flush=True);logs.append(log)
            if done:break
    res=dict(version="rest-addition-chain-v1",prefix=pre,sector=b,D=d,R=Rstr,certified=done is not None,epsA=epsA.str(25,radius=True),
             pert=pert.str(25,radius=True),Xnorm=X.str(25,radius=True),source_hash=r.sha(pm),radius_hash=r.sha(pr),build_hash=r.sha(pre+'.json'),proof_code_sha256={name:r.sha(Path(__file__).resolve().parent/name) for name in ("rest_anchors.py","rest_dyadic.py","dom_anchored.py")},numpy=np.__version__,python=sys.version,plan=P,logs=logs)
    if done:res.update(p=done[3],F_R2=r.upper(done[0]),F_R2_str=done[0].str(25,radius=True))
    with open(out,'w') as fh:json.dump(res,fh,indent=1)
    if not done:raise RuntimeError('No strict enclosure; run sequential fallback')
if __name__=='__main__':main()

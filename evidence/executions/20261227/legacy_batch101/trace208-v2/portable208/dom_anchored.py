#!/usr/bin/env python3
"""Candidate memory-bounded rank-one deflation + addition-chain contour.
Adaptation of tracked rig_spec.py v4; no archive powers. Needs independent review.
Usage: prefix sector outer_R disc_r comma_chain output.json
"""
if not __debug__:raise RuntimeError("Verification requires assertions; run without -O/-OO/PYTHONOPTIMIZE.")
import rest_dyadic as r
import sys,json,tempfile,os,math
from pathlib import Path
import numpy as np
import scipy.sparse.linalg as ssl
from flint import arb,acb
def vecnorm(v):
    f=float(np.sum(v.real*v.real+v.imag*v.imag,dtype=np.float64));n=v.size
    return (r.exact(f)/(1-r.gamma(2*n+10))+arb(64)*n*r.TINY).sqrt()
def blockfro_square(M):
    if not np.isfinite(M).all():raise RuntimeError('nonfinite residual')
    return float(np.sum(M.real*M.real+M.imag*M.imag,dtype=np.float64))
def discard_pages(M):
    import mmap
    obj=getattr(M,'_mmap',None)
    if obj is not None and hasattr(obj,'madvise'):
        try: obj.madvise(mmap.MADV_DONTNEED)
        except (OSError,ValueError):pass
def stream_product(A,B,path,rows=256):
    """One long input B mapped, bounded output/left slabs; same dotwise bound."""
    d=A.shape[0];M=np.lib.format.open_memmap(path,mode='w+',dtype='complex128',shape=(d,d))
    for i in range(0,d,rows):
        j=min(i+rows,d)
        np.matmul(A[i:j],B,out=M[i:j])
        # Flush and release output map pages; keep B cached for next slab.
        M.flush();discard_pages(M)
        if A is not B:discard_pages(A)
    discard_pages(B)
    return M
def gram_norm(M,f,gc,tiny):
    """Blockwise Gram matrix Frobenius bound; no full G resident."""
    d=M.shape[0];total=0.
    for i in range(0,d,32):
        G=M[:,i:i+32].conj().T@M
        total+=blockfro_square(G)
    F=(r.exact(total)/(1-r.gamma(2*d*d+2*d+10))+arb(64)*d*d*r.TINY).sqrt()
    return (F+gc*f**2+tiny).sqrt()
def main():
    pre,b,Rstr,R1str,planstr,out=sys.argv[1:7];b=int(b);R=arb(Rstr);R1=arb(R1str)
    plan=list(map(int,planstr.split(',')))
    if plan!=sorted(set(plan)) or plan[0]!=1 or not (R>0 and R1>0):raise RuntimeError('invalid plan')
    pairs={}
    for k in plan[1:]:
        cd=[(a,k-a) for a in plan if 0<a<=k-a<k and k-a in plan]
        if not cd:raise RuntimeError('invalid addition chain')
        pairs[k]=max(cd)
    refs={k:sum(k in z for z in pairs.values()) for k in plan}
    pm=pre+f'_b{b}_mid.npy';pr=pre+f'_b{b}_rad.npy'
    A=np.load(pm,mmap_mode='r'); rad=np.load(pr,mmap_mode='r')
    D=A.shape[0]; info=json.load(open(pre+'.json'))
    if A.shape!=(D,D) or A.dtype!=np.complex128 or rad.shape!=A.shape or rad.dtype!=np.float64 or D>10000:raise RuntimeError('invalid data')
    epsA=r.radius_frob(rad);del rad
    fA,sA=r.norms(A)
    gc=arb(2).sqrt()*r.gamma(2*D+2);tiny=arb(64)*D*D*r.TINY
    pad=1+arb(2)**-40
    data=[r.exact(info[k])*pad for k in ('delta1','delta2','Delta','Xnorm')]
    if any(not v>=0 for v in data):raise RuntimeError('negative analytic bound')
    pert=sum(data[:3],epsA);X=data[3]
    # ARPACK only chooses a reflector: residual test later proves exact similarity.
    # No LU or permutation copy; pick the phase of first coordinate (or 1 if zero).
    ev,vv=ssl.eigs(A,k=min(6,D-2),which='LM',tol=1e-13,maxiter=10000)
    idx=np.argmax(abs(ev));v=vv[:,idx];v/=np.linalg.norm(v)
    al=(-v[0]/abs(v[0])) if abs(v[0]) else -1.
    w=v.copy();w[0]-=al
    nw=sum((r.exact(t.real)**2+r.exact(t.imag)**2 for t in w),arb(0))
    tau=2.0/float(np.vdot(w,w).real);ta=r.exact(tau)
    dev=abs(ta*nw-2)
    if not dev<1:raise RuntimeError('reflector invertibility not verified')
    Hn=arb.max(arb(1),abs(1-ta*nw));Hin=arb.max(arb(1),1/(1-dev));kap=Hn*Hin
    nwF=nw.sqrt()
    with tempfile.TemporaryDirectory(prefix='bgs-dom-',dir=os.environ.get('BGS_MATRIX_SCRATCH')) as td:
        # Allocate exact stored binary midpoint B row-wise on disk.
        bfile=str(Path(td)/'B.npy');B=np.lib.format.open_memmap(bfile,mode='w+',dtype='complex128',shape=(D,D))
        u1=A@w;u2=w.conj()@A;beta=np.vdot(w,u1)
        for i in range(0,D,32):
            j=min(i+32,D)
            B[i:j]=A[i:j]-tau*np.outer(w[i:j],u2)-tau*np.outer(u1[i:j],w.conj())+(tau*tau*beta)*np.outer(w[i:j],w.conj())
        B.flush();fB,sB=r.norms(B)
        Bw=B@w;u2F=vecnorm(u2);BwF=vecnorm(Bw)
        # Exact source residual H A−B H, use streamed row blocks instead of storing full HA,BH.
        total=0.
        for i in range(0,D,32):
            j=min(i+32,D)
            HA=A[i:j]-tau*np.outer(w[i:j],u2)
            BH=B[i:j]-tau*np.outer(Bw[i:j],w.conj())
            total+=blockfro_square(HA-BH)
        Efl=(r.exact(total)/(1-r.gamma(2*D*D+2*D+10))+arb(64)*D*D*r.TINY).sqrt()
        # Original v4 error bound, plus conservative tiny absolute term.
        errE=ta*nwF*(gc*fA*nwF)+ta*nwF*(gc*fB*nwF)+8*r.U*(fA+ta*nwF*u2F+fB+ta*BwF*nwF)+tiny
        epsH=(Efl+errE)*Hin
        b11=complex(B[0,0]);ab=abs(acb(r.exact(b11.real),r.exact(b11.imag)))
        b12=B[0,1:].copy();b21=vecnorm(B[1:,0])
        if not ab-R1>R:raise RuntimeError('disc not separated')
        Yfile=str(Path(td)/'Y.npy');Y=np.lib.format.open_memmap(Yfile,mode='w+',dtype='complex128',shape=(D-1,D-1))
        for i in range(0,D-1,32):Y[i:i+32]=B[i+1:i+33,1:]
        Y.flush();del B,A;os.unlink(bfile)
        pertT=pert+kap*(epsH+b21)
        f,s=r.norms(Y)
        # Sequential row vector powers cost O(p D²), no dense powers.
        row=b12.copy();rn=[vecnorm(row)];el=[arb(0)]
        for j in range(1,max(plan)+1):
            el.append(gc*rn[-1]*f+tiny);row=row@Y;rn.append(vecnorm(row))
        del Y
        files={1:Yfile};meta={1:(arb(0),f,s)};anchors={1:s};logs=[];done=None
        print(json.dumps(dict(stage='deflation',D=D,b11=str(b11),epsH=r.upper(epsH),b21=r.upper(b21),kap=r.upper(kap),pertT=r.upper(pertT))),flush=True)
        for k in plan:
            if k>1:
                a,c=pairs[k];ea,fa,sa=meta[a];ec,fc,sc=meta[c]
                A=np.load(files[a],mmap_mode='r');B=A if a==c else np.load(files[c],mmap_mode='r')
                e=sa*ec+sc*ea+ea*ec+gc*fa*fc+tiny
                stream=os.environ.get("BGS_STREAM_GEMM")=="1"
                fn=str(Path(td)/f"Y{k}.npy")
                M=stream_product(A,B,fn) if stream else A@B
                del A,B
                f,s=r.norms(M)
                if k==max(plan) and os.environ.get("BGS_FINAL_GRAM")=="1":
                    s=arb.min(s,gram_norm(M,f,gc,tiny))
                meta[k]=(e,f,s);anchors[k]=s+e
                for z in set((a,c)):
                    refs[z]-=1
                    if refs[z]==0 and z!=1:os.unlink(files.pop(z))
                if refs[k]>0:
                    if not stream:np.save(fn,M)
                    files[k]=fn
                del M
                if stream and refs[k]==0:os.unlink(fn)
            N=r.inferred(anchors,k)
            rows=[rn[j]+sum((el[i]*N[j-i] for i in range(1,j+1)),arb(0)) for j in range(k+1)]
            best=None
            for p in range(1,k+1):
                vals=[]
                for z,dist in ((R,ab-R),(ab-R1,R1)):
                    t=N[p]/z**p
                    if not t<1:break
                    sy=sum((N[j]/z**(j+1) for j in range(p)),arb(0))/(1-t)
                    sb=sum((rows[j]/z**(j+1) for j in range(p)),arb(0))/(1-t)
                    rc=(1+sb)/dist+sy
                    vals.append(pertT*((kap*rc+1/z)*(1+X/z)+1/z))
                if len(vals)==2:
                    sc=arb.max(vals[0],vals[1]); candidate=(sc,p,*vals)
                    if best is None or sc.upper()<best[0].upper():best=candidate
            e,f,s=meta[k]
            item=dict(k=k,pair=pairs.get(k),err=e.str(25,radius=True),anchor=anchors[k].str(25,radius=True))
            if best:item.update(order=best[1],F_R2=r.upper(best[2]),F_R1=r.upper(best[3]))
            print(json.dumps(item),flush=True);logs.append(item)
            if best and best[0]<1:done=best;break
        result=dict(version='dom-anchor-candidate-v1',prefix=pre,sector=b,D=D,R=Rstr,r1=R1str,plan=plan,
                    b11_re=b11.real,b11_im=b11.imag,b21=b21.str(25,radius=True),epsH=epsH.str(25,radius=True),kappa=kap.str(25,radius=True),
                    pertT=pertT.str(25,radius=True),epsA=epsA.str(25,radius=True),source_hash=r.sha(pm),radius_hash=r.sha(pr),build_hash=r.sha(pre+'.json'),
                    logs=logs,certified=done is not None)
        if done:result.update(p=done[1],F_R2_str=done[2].str(25,radius=True),F_R1_str=done[3].str(25,radius=True),mu_abs_lower=math.nextafter(float((ab-R1).lower()),-math.inf),mu_abs_upper=r.upper(ab+R1))
        json.dump(result,open(out,'w'),indent=1)
        if not done:raise RuntimeError('no strict certificate; original fallback or reviewed Gram refinement required')
if __name__=='__main__':main()

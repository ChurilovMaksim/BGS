#!/usr/bin/env python3
"""Fresh rest contour verifier, same analytic truncation and classical-zgemm premise.
No archival power bounds used. Run sequentially, one matrix at a time.
Usage: rest_dyadic.py prefix sector R max_power output.json
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import os
# Default conservative worker pool, may explicitly set BGS_BLAS_THREADS before start.
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key]=os.environ.get('BGS_BLAS_THREADS','2')
import sys, json, math, hashlib, time
import numpy as np
from flint import arb,ctx
ctx.prec=128
U=arb(2)**-53
TINY=arb(2)**-1022
def exact(x):
    x=float(x)
    if not math.isfinite(x):raise RuntimeError('nonfinite binary64')
    return arb(x)
def upper(x):return math.nextafter(float(x.upper()),math.inf)
def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        while True:
            c=f.read(1<<20)
            if not c:break
            h.update(c)
    return h.hexdigest()
def gamma(k):
    t=k*U
    if not t<1:raise RuntimeError('rounding bound invalid')
    return t/(1-t)
def norms(A):
    """Fresh bounds on Frobenius and spectral norms, chunked memory;
    uses classical positive sum and IEEE elementary binary64 ops, no hypot/BLAS reduction."""
    d=A.shape[0]
    if A.shape!=(d,d) or d>10000:raise RuntimeError('size outside certified rounding budget')
    cs=np.zeros(d,dtype=np.float64); rowmax=0.; square=0.
    for i in range(0,d,64):
        M=A[i:i+64]
        if not np.isfinite(M).all():raise RuntimeError('nonfinite matrix entry')
        sq=M.real*M.real+M.imag*M.imag
        if not np.isfinite(sq).all():raise RuntimeError('nonfinite square')
        square += float(np.sum(sq,dtype=np.float64))
        ab=np.sqrt(sq)
        rowmax=max(rowmax,float(np.max(np.sum(ab,axis=1,dtype=np.float64))))
        cs+=np.sum(ab,axis=0,dtype=np.float64)
    # At most 2d²+2d+10 positive arithmetic operations on any sum;
    # all positive sums allow relative error inverse; tiny accounts for subnormal loss.
    g=gamma(2*d*d+2*d+10)
    rel=1/(1-g)
    f=(exact(square)*rel+arb(64)*d*d*TINY).sqrt()
    # Per modulus, sqrt(underestimated sum of squares) error ≤ 4 sqrt(tiny)
    # plus relative error in elementary arithmetic; summing d terms and
    # row/column reductions costs ≤ same rel (conservative global count).
    # use square of rel to separately cover modulus and sums.
    n1=exact(np.max(cs))*rel**2+arb(64)*d*TINY.sqrt()
    ni=exact(rowmax)*rel**2+arb(64)*d*TINY.sqrt()
    return f,arb.min(f,(n1*ni).sqrt())
def radius_frob(A):
    n=A.size
    if n>10**8:raise RuntimeError('radius entries outside bound')
    s=0.
    for i in range(0,A.shape[0],64):
        B=A[i:i+64]
        if not np.isfinite(B).all() or (B<0).any():raise RuntimeError('invalid entry radius')
        sq=B*B
        if not np.isfinite(sq).all():raise RuntimeError('nonfinite radius square')
        s+=float(np.sum(sq,dtype=np.float64))
    return (exact(s)/(1-gamma(2*n+2*A.shape[0]+10))+arb(64)*n*TINY).sqrt()
def inferred(anchors,p):
    """Submultiplicative upper bounds for every exponent to p.
    Positive Arb minima preserve upper bounds even if balls overlap."""
    N=[arb(1)]
    for j in range(1,p+1):
        opts=([anchors[j]] if j in anchors else [])+[N[i]*N[j-i] for i in range(1,j)]
        if not opts:raise RuntimeError('unit anchor missing')
        z=opts[0]
        for v in opts[1:]:z=arb.min(z,v)
        N.append(z)
    return N
def full_bound(N,p,R,X,pert):
    t=N[p]/R**p
    if not t<1:return None
    SY=sum((N[j]/R**(j+1) for j in range(p)),arb(0))/(1-t)
    full=(SY+1/R)*(1+X/R)+1/R
    return pert*full,t,SY
def main():
    pre,b,Rstr,maxp,out=sys.argv[1:6]
    R=arb(Rstr);maxp=int(maxp);b=int(b)
    if not R>0 or maxp<1 or maxp&(maxp-1):raise RuntimeError('positive radius and dyadic max_power required')
    info=json.load(open(pre+'.json'))
    pm=pre+f'_b{b}_mid.npy'; pr=pre+f'_b{b}_rad.npy'
    A=np.load(pm,mmap_mode='r'); Ar=np.load(pr,mmap_mode='r')
    if A.dtype!=np.complex128 or Ar.dtype!=np.float64 or A.shape!=Ar.shape:raise RuntimeError('unexpected matrix data format')
    d=A.shape[0]
    if d>10000:raise RuntimeError('certified dimension budget exceeded')
    # Entrywise radius matrix is bound on difference between exact core and stored midpoint.
    epsA=radius_frob(Ar); del Ar
    pad=1+arb(2)**-40
    ds=[exact(info[k])*pad for k in ('delta1','delta2','Delta','Xnorm')]
    if any(not v>=0 for v in ds):raise RuntimeError('invalid analytic truncation metadata')
    pert=sum(ds[:3],epsA); X=ds[3]
    gc=arb(2).sqrt()*gamma(2*d+2)
    # Absolute nonnormal/subnormal rounding allowance per product's Frobenius:
    # at most O(d) elementary dot operations per entry, propagated by <2;
    # d x d Frobenius gives another factor d. Covers gradual underflow or FTZ
    # provided no DAZ, and the error of any subnormal result <= smallest normal.
    # Ordinary gradual-underflow IEEE semantics are required for the norm scans as well.
    tinyAE=arb(64)*d*d*TINY
    err=arb(0); k=1; M=A
    f,s=norms(M); anchors={1:s}; logs=[]; success=None
    start=time.monotonic()
    while True:
        # Norm of true core midpoint power Y^k, not norm of perturbed full operator.
        anchors[k]=s+err
        N=inferred(anchors,k)
        best=None
        for order in range(1,k+1):
            Z=full_bound(N,order,R,X,pert)
            if Z is not None and (best is None or Z[0].upper()<best[0].upper()):best=Z+(order,)
        log=dict(k=k,error=err.str(25,radius=True),fro=f.str(25,radius=True),
                 midpoint_spectral=s.str(25,radius=True),anchor=anchors[k].str(25,radius=True),elapsed=time.monotonic()-start)
        if best:
            log.update(order=best[3],F_upper=upper(best[0]),F_str=best[0].str(25,radius=True),contraction=best[1].str(25,radius=True))
            if best[0]<1:success=best
        logs.append(log); print(json.dumps(log),flush=True)
        if success or k==maxp:break
        # Exact algebra: M²−Y^(2k)= M E + E M − E², E=M−Y^k.
        # Local rounded product error ≤ gc ||M||_F² + absolute subnormal allowance.
        newerr=2*s*err+err**2+gc*f**2+tinyAE
        # Only two dense matrices live at once, norm scans are 64 rows.
        Mnew=M@M
        del M
        if k==1:del A
        M=Mnew; del Mnew
        err=newerr;k*=2;f,s=norms(M)
    result=dict(version='rest-dyadic-v1',prefix=pre,sector=b,D=d,R=Rstr,max_power=maxp,
                certified=success is not None,epsA=epsA.str(25,radius=True),pert=pert.str(25,radius=True),
                Xnorm=X.str(25,radius=True),gc=gc.str(25,radius=True),logs=logs,
                provenance=dict(code_sha256=sha(__file__),build_json_sha256=sha(pre+'.json'),mid_sha256=sha(pm),rad_sha256=sha(pr),
                                numpy=np.__version__,python=sys.version,blas_threads=os.environ['OPENBLAS_NUM_THREADS']))
    if success:result.update(F_R2_str=success[0].str(25,radius=True),F_R2=upper(success[0]),p=success[3])
    with open(out,'w') as fh:json.dump(result,fh,indent=1)
    if not success:raise RuntimeError('no strict contour certificate at requested anchors; use original sequential verifier')
if __name__=='__main__':main()

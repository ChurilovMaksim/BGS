#!/usr/bin/env python3
"""Finite native Weyl-cover covariance, exterior trace, and fixed-point check."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from itertools import product
from math import gcd
from pathlib import Path

import mpmath as mp
import numpy as np


T=np.array([[3,2],[4,3]],dtype=np.int64)
R=T.T
I=np.eye(2,dtype=np.int64)
J=np.array([[0,-1],[1,0]],dtype=np.int64)
assert np.array_equal(T@J@R,J)
R4={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}
CG={}
for k,l in product(range(-9,10),(-1,0,1)):
    if l:
        a=(-1)**(k%2)*R4.get(k,0)
        c=-3*a,-4*l*a
    else:
        c=(2000*(abs(k)==7)+100*R4.get(k,0)-400*(k==0),
           -5*(R4.get(k-1,0)-R4.get(k+1,0)))
    if c!=(0,0):
        CG[k,l]=c
assert len(CG)==32

def e(a):
    return np.exp(2j*np.pi*np.remainder(a,1))

def maxerr(a,b):
    return float(np.max(np.abs(a-b)))

def labels(N):
    return np.array(tuple(product(range(N),repeat=2)),dtype=np.int64)

def W(N,v):
    a,b=map(int,v)
    j=np.arange(N,dtype=np.int64)
    A=np.zeros((N,N),dtype=complex)
    A[j,(j+b)%N]=e(((2*a*j+a*b)%(2*N))/(2*N))
    return A

def M(N):
    q=np.arange(N,dtype=np.int64)
    j,l=q[:,None],q[None,:]
    return e(((-pow(8,-1,N)*(3*j*j-2*j*l+3*l*l))%N)/N)/np.sqrt(N)

def adj(a):
    return np.swapaxes(a.conj(),-1,-2)

def cocycle(N,m,t,x):
    x=np.asarray(x,float).reshape((-1,2))
    freq=np.array(tuple(CG),dtype=np.int64)
    coeff=np.array([complex(*CG[tuple(v)])/4000 for v in freq])
    mats=np.array([W(N,v) for v in freq])
    bare=M(N)
    res=np.broadcast_to(np.eye(N,dtype=complex),(len(x),N,N)).copy()
    for _ in range(m):
        A=np.einsum("pg,g,gij->pij",e(x@freq.T),coeff,mats,optimize=True)
        assert maxerr(A,adj(A))<3e-13
        vals,vecs=np.linalg.eigh(A)
        kick=(vecs*np.exp(1j*N*t*vals)[:,None,:])@adj(vecs)
        res=res@kick@bare
        x=np.remainder(x@R.T,1)
    return res

def projective_covariance(N,m,t,points):
    hs=labels(N)
    rp=np.linalg.matrix_power(R,m)
    ux=cocycle(N,m,t,points)
    lhs=cocycle(N,m,t,(points[:,None,:]+hs[None,:,:]/N).reshape(-1,2))
    L=np.array([W(N,J@h) for h in hs])
    B=np.array([W(N,J@rp@h) for h in hs])
    rhs=(L[None,:,:,:]@ux[:,None,:,:]@adj(B)[None,:,:,:]).reshape(lhs.shape)
    raw=maxerr(lhs,rhs)
    assert raw<4e-11
    return raw

def sector_trace(N,r,ux):
    """Fiber diagonal in each actual equivariant Fourier sector."""
    vs=labels(N)
    w=np.array([W(N,v) for v in vs])
    diag=np.sum(w[None,:,:,:].conj()*(ux[:,None,:,:]@w[None,:,:,:]@adj(ux)[:,None,:,:]),axis=(-2,-1))/N
    if r==1:
        return diag
    assert r==2
    agg=np.zeros_like(diag)
    for i,v in enumerate(vs):
        for j,z in enumerate(vs):
            a,b=(v+z)%N
            agg[:,a*N+b]+=diag[:,i]*diag[:,j]
    return agg

def twist_trace(N,r,ux):
    h=labels(N)
    ww=np.array([W(N,J@v) for v in h])
    return np.abs(np.einsum("pij,hji->ph",ux,ww,optimize=True))**(2*r)

def weighted_integrand(N,m,r,t,x,a):
    A=np.linalg.matrix_power(R,m)-I
    ux=cocycle(N,m,t,x)
    sect=sector_trace(N,r,ux)
    twist=twist_trace(N,r,ux)
    # First check all compatible Fourier sectors, separately.
    lab=labels(N)
    inv=e(-lab@lab.T/N)/(N*N)
    sector_err=maxerr(sect,twist@inv.T)
    z=x@A.T+np.asarray(a,float)/N
    freq=np.array(((-7,1),(-1,0),(0,0),(1,3),(4,-4),(5,2),(10,9)),dtype=np.int64)
    wei=np.array((1/8,-.25j,1,1/3,.1-.07j,-1/7,1/9))
    k=(freq%N)@np.array([N,1])
    direct=np.sum(e(z@freq.T)*wei[None,:]*sect[:,k],axis=1)
    de=np.einsum("pg,g,hg->ph",e(z@freq.T),wei,e(-lab@freq.T/N),optimize=True)
    by_deck=np.sum(de*twist,axis=1)/(N*N)
    ext_err=maxerr(direct,by_deck)
    assert sector_err<4e-10 and ext_err<4e-10
    return dict(all_fiber_sectors=N*N,tensor_power=r,exterior_frequencies=len(freq),
                max_sector_error=sector_err,max_weighted_exterior_error=ext_err)

def det_adj(A):
    a,b=A[0];c,d=A[1]
    det=int(a*d-b*c)
    B=np.array([[d,-b],[-c,a]],dtype=np.int64)*np.sign(det)
    assert np.array_equal(A@B,abs(det)*I)
    return abs(det),B

def zero_fixed(A):
    D,B=det_adj(A)
    out=set()
    for v in product(range(D),repeat=2):
        out.add(tuple(B@np.array(v)%D))
        if len(out)==D:
            break
    assert len(out)==D
    vals=np.array(sorted(out),dtype=np.int64)
    assert not np.any(vals@A.T%D)
    return vals

def fixed_check(N,m,t,a_num,P):
    A=np.linalg.matrix_power(R,m)-I
    D,B=det_adj(A)
    base0=zero_fixed(A)
    Rhs=np.array(a_num,dtype=np.int64)
    den=D*P
    theta=(P*base0-(B@Rhs)[None,:])%den
    HH=labels(N)
    # Method 1: lift every affine fixed base theta through the N^2 cover.
    lift=theta[:,None,:]+den*HH[None,:,:]
    Hraw=lift@A.T+D*Rhs[None,None,:]
    assert not np.any(Hraw%den)
    h=(Hraw//den)%N
    bare_keys={(tuple(x),tuple(w)) for x,w in zip(lift.reshape(-1,2),h.reshape(-1,2))}
    assert len(bare_keys)==D*N*N
    # Method 2: solve A x=(h-a)/N mod 1 separately for each h.
    xs=(P*N*base0[None,:,:]+((P*HH-Rhs)@B.T)[:,None,:])%(N*den)
    hh=np.broadcast_to(HH[:,None,:],xs.shape)
    other={(tuple(x),tuple(w)) for x,w in zip(xs.reshape(-1,2),hh.reshape(-1,2))}
    assert other==bare_keys
    ux=cocycle(N,m,t,lift.reshape(-1,2)/(N*den))
    ww=np.array([W(N,J@v) for v in h.reshape(-1,2)])
    a=np.abs(np.einsum("pij,pji->p",ux,ww))**2
    a=a.reshape((D,N*N))
    maximum=maxerr(a,a[:,[0]])
    assert maximum<3e-9
    # Re-evaluate the independent sector-major list and test both tensor powers.
    vv=cocycle(N,m,t,xs.reshape(-1,2)/(N*den))
    ww2=np.array([W(N,J@v) for v in hh.reshape(-1,2)])
    b=np.abs(np.einsum("pij,pji->p",vv,ww2))**2
    outcomes={}
    for r in (1,2):
        fixed=float(np.mean(a[:,0]**r))
        averaged=float(np.mean(b**r))
        assert abs(fixed-averaged)<5e-8
        outcomes[str(r)]=dict(base_fixed_value=fixed,cover_sector_average=averaged,
                              absolute_difference=abs(fixed-averaged))
    return dict(N=N,clock=m,kick=t,affine_base_twist=list(a_num),twist_denominator=P,
                determinant=D,gcd_N_determinant=gcd(N,D),base_fixed_count=D,
                cover_fixed_lifts=D*N*N,max_lift_difference=maximum,values=outcomes)

def sharp_cutoff_limit():
    N,m,r,t=3,1,2,.079
    A=R-I
    num,P=(1,2),5
    a=np.array(num)/P
    fixed=fixed_check(N,m,t,num,P)["values"][str(r)]["base_fixed_value"]
    ngrid=768
    q=np.arange(ngrid)/ngrid
    xx=np.stack(np.meshgrid(q,q,indexing="ij"),axis=-1).reshape(-1,2)
    H=labels(N)
    b=np.concatenate([twist_trace(N,r,cocycle(N,m,t,xx[j:j+16384]))
                      for j in range(0,len(xx),16384)])
    coeff=np.fft.fft2(b.reshape((ngrid,ngrid,N*N)),axes=(0,1))/(ngrid*ngrid)
    outcomes=[]
    for K in (1,2,4,8,12,16,24,32,48,64):
        kk=np.array(tuple(product(range(-K,K+1),repeat=2)),dtype=np.int64)
        where=(-kk@A)%ngrid
        total=np.sum(coeff[where[:,0],where[:,1],:]*e(kk@(a[None,:]-H).T/N))/(N*N)
        assert abs(total.imag)<3e-11
        outcomes.append(dict(K=K,value=float(total.real),absolute_fixed_error=abs(float(total.real)-fixed)))
    assert outcomes[-1]["absolute_fixed_error"]<1e-7,outcomes
    return dict(N=N,clock=m,tensor_power=r,kick=t,grid_side=ngrid,fixed_value=fixed,cutoffs=outcomes)

def literal_high_precision():
    mp.mp.dps=112
    N=7
    A=R@R@R-I
    D,B=det_adj(A)
    fixed=zero_fixed(A)[D//3]
    x=[mp.mpf(int(v))/(D*N) for v in fixed]
    h=((A@fixed)//D)%N
    a=np.array([1,-2]);hp=(h+A@a)%N
    xx=[y+mp.mpf(int(v))/N for y,v in zip(x,a)]
    def we(v):
        k,c=map(int,v); out=mp.matrix(N)
        for j in range(N):
            out[j,(j+c)%N]=mp.exp(mp.pi*1j*((2*k*j+k*c)%(2*N))/N)
        return out
    bare=mp.matrix([[mp.exp(2j*mp.pi*((-pow(8,-1,N)*(3*j*j-2*j*l+3*l*l))%N)/N)/mp.sqrt(N)
                     for l in range(N)] for j in range(N)])
    modes=[(v,mp.mpc(*cg)/4000,we(v)) for v,cg in CG.items()]
    def co(yy,t):
        out=mp.eye(N)
        for _ in range(3):
            g=mp.matrix(N)
            for (k,c),p,w in modes:
                g+= (p*mp.exp(2j*mp.pi*(k*yy[0]+c*yy[1])))*w
            out=out*mp.expm(1j*N*t*g)*bare
            yy=[3*yy[0]+4*yy[1],2*yy[0]+3*yy[1]]
        return out
    t=mp.mpf("1e-80")
    u=co(x,t); up=co(xx,t); un=bare**3
    d=mp.norm(u-un)
    assert d>mp.mpf("1e-84")
    tr=lambda f: sum(f[i,i] for i in range(N))
    a=abs(tr(u*we(J@h)))**2
    b=abs(tr(up*we(J@hp)))**2
    er=abs(a-b)
    assert er<mp.mpf("1e-100")
    return dict(N=N,clock=3,determinant=D,prec_digits=mp.mp.dps,kick="1e-80",
                cocycle_distance_from_bare=mp.nstr(d,10),deck_trace_rebase_error=mp.nstr(er,10))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    argv=parser.parse_args()
    points=np.array([[0.0,0.0],[np.sqrt(2)/5,np.sqrt(3)/7],
                     [1/13,-2/17],[np.sqrt(5)/3,-np.sqrt(7)/4],[.2341,.5213]])
    finite=[]
    for N,m in ((3,2),(7,3),(9,2)):
        t=.079
        finite.append(dict(N=N,clock=m,kick=t,cover_check_points=len(points),
                           max_raw_cocycle_deck_error=projective_covariance(N,m,t,points),
                           weighted_trace=[weighted_integrand(N,m,r,t,points,(.2,.4))
                                           for r in (1,2)]))
    rows=[fixed_check(3,1,.079,(0,0),1),fixed_check(7,3,.079,(0,0),1),
          fixed_check(7,3,.079,(1,2),5)]
    assert rows[-1]["gcd_N_determinant"]==7
    rec=dict(status="pass",scope="actual finite cocycle; amplified double precision and literal high precision",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             finite_exterior=finite,fixed_point_tests=rows,
             sharp_fourier_cutoff=sharp_cutoff_limit(),literal_high_precision=literal_high_precision())
    data=json.dumps(rec,sort_keys=True,indent=2)+"\n"
    if argv.out:
        argv.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()

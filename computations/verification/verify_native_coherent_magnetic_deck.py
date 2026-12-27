#!/usr/bin/env python3
"""Independent raw coordinate cosets vs unreduced scalar closed magnetic paths.
Pass the path to a BGS checkout (default: ./BGS). Float controls only, not a proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
from itertools import product
from pathlib import Path
import math,sys
import numpy as np
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'computations/verification'))
from replay_native_fgr_coordinate_audit import W,Mmat,anative
from replay_native_fgr_exact_cyclotomic_probe import scores
co=scores(); coeff={u:complex(*v)/4000 for u,v in co.items()}
T=np.array([[3,2],[4,3]],dtype=int); R=T.T; eye=np.eye(2,dtype=int)
def adj(K):return np.array([[K[1,1],-K[0,1]],[-K[1,0],K[0,0]]],int)
def sym(v,w):return v[0]*w[...,1]-v[1]*w[...,0]
def phase(k,n):return np.exp(-1j*np.pi*(k%(2*n))/n)
def tm(k,m):return np.linalg.matrix_power(T,m)@k
def raw(N,m,beta):
    D=np.linalg.matrix_power(R,m)-eye; det=int(round(np.linalg.det(D))); d=abs(det)
    # Exact finite-cover torus coordinates: all integer solutions modulo det,
    # then translate by adj(D)*h/(N det). No choice of pseudo-inverse grid.
    K=np.array([v for v in product(range(d),repeat=2) if not np.any((D@v)%d)])
    assert len(K)==d
    hw=np.array(list(product(range(N),repeat=2)))
    xx=(K[None,:,:]/d+(hw@adj(D).T)[:,None,:]/(N*det))%1
    flat=xx.reshape(-1,2); eyeN=np.eye(N); M=Mmat(N); B=np.broadcast_to(eyeN,(len(flat),N,N))
    for j in range(m):
        A=anative(N,flat); ev,uu=np.linalg.eigh(A)
        kick=(uu*np.exp(1j*beta*ev)[:,None,:])@uu.conj().swapaxes(1,2)
        B=B@kick@M;flat=(flat@R.T)%1
    Mpow=np.linalg.matrix_power(M,m); Dk=np.stack([W(N,(-y,x)) for x,y in hw])
    b=np.einsum('ij,hji->h',Mpow,Dk)
    p=np.einsum('hkij,hji->hk',B.reshape(len(hw),d,N,N),Dk)
    z=np.vdot(b,p.mean(1))/np.vdot(b,b)
    chk=np.max(abs(p.mean(1)-z*b)); a2=np.mean(abs(p)**4); bare=np.mean(abs(b)**4)
    assert abs(np.mean(abs(b)**2)-1)<1e-12 and chk<5e-12 and a2+1e-12>=abs(z)**4*bare
    return z,chk,a2,float(bare),int(np.sum(abs(b)>1e-9))
def scalar(N,m,beta,degree=7):
    cur={(0,0):1+0j}; out=cur.copy()
    for j in range(1,degree+1):
        nxt={}
        for w,g in coeff.items():
            for k,old in cur.items():
                v=(w[0]+k[0],w[1]+k[1])
                a=(w[0]*k[1]-w[1]*k[0])%(2*N)
                z=roots[a]*g*old*(1j*beta/j)
                nxt[v]=nxt.get(v,0j)+z
        cur=nxt
        for v,z in nxt.items():out[v]=out.get(v,0j)+z
    vals=np.array(list(out.values())); qs=np.array(list(out)); K=eye-np.linalg.matrix_power(T,m)
    A=adj(K); d=int(round(np.linalg.det(K)))
    if m==1:
        ks=qs@A.T; keep=(ks%d==0).all(axis=1);k=ks[keep]//d;tk=k@T.T
        return np.sum(vals[keep]*phase(qs[keep,0]*tk[:,1]-qs[keep,1]*tk[:,0],N))
    assert m==2
    total=0j
    for p,d1 in out.items():
        tp=T@p;ks=(qs+tp)@A.T;keep=(ks%d==0).all(axis=1);k=ks[keep]//d
        tk=k@T.T; q=qs[keep]; t2kp=tk@T.T+tp
        area=(p[0]*tk[:,1]-p[1]*tk[:,0])+(q[:,0]*t2kp[:,1]-q[:,1]*t2kp[:,0])
        total+=d1*np.sum(vals[keep]*phase(area,N))
    return total
for N,m,beta in [(3,1,.05),(5,1,.101),(5,2,.05),(7,3,.37)]:
    roots=[phase(i,N) for i in range(2*N)]; z,e,a2,bare,nb=raw(N,m,beta)
    if m<=2:
        z2=scalar(N,m,beta); dd=abs(z-z2); assert dd<3e-12
    else: dd=None; assert nb==1 and abs(bare-N**2)<1e-10
    print('N,m,beta',N,m,beta,'max deck error',f'{e:.3g}','scalar independent error',dd,'overlap',round(z.real,10),round(z.imag,10),'a2/ bare',a2/bare,'bare nonzero classes',nb,flush=True)
l0=sum(a*a+b*b for a,b in co.values())
pairs=[(w,tuple(T@w)) for w in co if tuple(T@w) in co]
l1=sum(co[u][0]*co[v][0]+co[u][1]*co[v][1] for u,v in pairs)
assert (l0,l1)==(6603300,-56)
sig=Fraction(l0+2*l1,4000**2)
for n in (32,33):
    N=41**n;b=Fraction(N,10**80);K=70*N//41
    print('n',n,'sigma2',sig,'m beta2 <=',float(K*b*b),'quartic main bound',math.exp(-4*.206350*float(K*b*b)))

#!/usr/bin/env python3
"""Exact Gaussian-rational Ward/curvature checks, noncommuting finite comparisons, literal U41.
Refuses stripped assertions. Numerics are finite controls, not proofs of asymptotic separation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize: raise SystemExit("refusing disabled assertions")
import json, math
from collections import Counter
import numpy as np
from scipy.linalg import expm
from sympy import QQ, QQ_I as Z
import mpmath as mp
ct=Counter()
def bar(z): return Z(z.x,-z.y)
ii=Z(0,1)
def phase(q):
    t=Z(q,0)
    return (1+ii*t)/(1-ii*t)
def gauss():
    x=[phase(QQ(j,j+7)) for j in (0,-3,2,4,8,-2,7)]
    for m in (1,2,3,7,10,19):
        p=sum(y**m for y in x); g=[ii*m*(bar(p)*y**m-p*y**(-m)) for y in x]
        for j,y in enumerate(x):
            assert not g[j].y
            for k,z in enumerate(x):
                if j==k: continue
                # Differentiate both powers on a matrix unit by their full
                # ordered product sums; no use of Ward to compute L.
                dp=ii*sum(y**h*z**(m-h) for h in range(m))
                dm=-ii*sum(y**(-(m-h))*z**(-h) for h in range(m))
                le=ii*m*(bar(p)*dp-p*dm)
                assert le*(1-y/z)==ii*(g[k]-g[j]); ct['exact_ward']+=1
                cot=ii*(y+z)/(y-z)
                assert not cot.y and (cot+ii)/(cot-ii)==y/z; ct['exact_cayley']+=1
                # Curvature along symmetric off-diagonal Hermitian control.
                dpp=ii*sum(z**h*y**(m-h) for h in range(m))
                dmm=-ii*sum(z**(-(m-h))*y**(-h) for h in range(m))
                le2=ii*m*(bar(p)*dpp-p*dmm)
                assert le+le2==(g[j]-g[k])*cot; ct['exact_curvature']+=1
    # Deliberately repeated U eigenvalues AND equal gradient for unequal phases:
    # F=Re Tr U, x and -conj(x) give the same -sin(theta).
    for q in (QQ(1,7),QQ(2,7),QQ(-1,4)):
        y=phase(q); z=-bar(y)
        zz=[y,y,z,phase(QQ(3,8)),phase(QQ(-4,7))]
        gg=[ii*(v-bar(v))/2 for v in zz]
        assert gg[0]==gg[1]==gg[2] and y!=z and gg[0]!=gg[3] and gg[0]!=gg[4]
        for j in range(len(zz)):
            for k in range(len(zz)):
                if gg[j]!=gg[k]:
                    l=-(zz[k]+bar(zz[j]))/2
                    rec=1-ii*(gg[k]-gg[j])/l
                else:
                    h=next(h for h in range(len(zz)) if gg[h]!=gg[j])
                    l0=-(zz[h]+bar(zz[j]))/2
                    l1=-(zz[k]+bar(zz[h]))/2
                    rec=(1-ii*(gg[h]-gg[j])/l0)*(1-ii*(gg[k]-gg[h])/l1)
                assert rec==zz[j]/zz[k]; ct['exact_multiple_block_units']+=1
def randU(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(a); return q*np.conj(np.diag(r)/abs(np.diag(r)))
def make(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return (a+a.conj().T)/2
def jet(U,m):
    n=len(U); P=np.linalg.matrix_power(U,m); p=np.trace(P); assert abs(p)>1e-7
    c=np.conj(p)/abs(p); g=.5j*(c*P-np.conj(c)*P.conj().T)
    us=[np.linalg.matrix_power(U,j) for j in range(m+1)]
    def L(B):
        phase=m*(np.trace(B@P)/p+np.trace(B@P.conj().T)/np.conj(p))/2
        up=1j*sum(us[j]@B@us[m-j] for j in range(m))
        dn=-1j*sum(us[m-j].conj().T@B@us[j].conj().T for j in range(m))
        return .5j*(c*up-np.conj(c)*dn-1j*phase*(c*P+np.conj(c)*P.conj().T))
    return g,L
def dx(U,V):
    w=np.linalg.eigvals(V@U.conj().T); angles=np.sort(np.angle(w))
    gaps=np.diff(np.r_[angles,angles[0]+2*np.pi]); return 2*np.sin((2*np.pi-max(gaps))/4)
def numeric():
    rng=np.random.default_rng(413013); bad=0
    for n in (2,3,4,6,8):
        Id=np.eye(n); basis=[np.outer(a,b) for a in Id for b in Id]
        for m in (1,2,5,9):
            U=randU(n,rng); g,L=jet(U,m)
            C=np.column_stack([L(b).ravel() for b in basis])
            gamma=np.ptp(np.linalg.eigvalsh(g))
            assert gamma>1e-8
            for s in (1e-4,.03,.3,1.3,4.0):
                V=expm(1j*s*make(n,rng))@U; gg,ll=jet(V,m)
                D=np.column_stack([ll(b).ravel() for b in basis])
                ds=np.linalg.norm(g-gg,2)+np.linalg.norm(C-D,2)
                assert dx(U,V)<=48*ds/gamma+1e-12; ct['noncommuting_stability']+=1
            for j in range(4):
                A=make(n,rng); B=make(n,rng); h=1e-6
                gp=jet(expm(1j*h*B)@U,m)[0]
                gm=jet(expm(-1j*h*B)@U,m)[0]
                d1=np.trace(A@(gp-gm))/(2*h); d2=np.trace(A@L(B))
                assert abs(d1-d2)<2e-6*(1+abs(d2)); ct['ordered_gradient_differences']+=1
                u,spec=np.linalg.eigh(g)
                E=np.outer(spec[:,0],spec[:,-1].conj()); A=E+E.conj().T
                hess=np.trace(A@L(A))
                xx=np.diag(spec.conj().T@U@spec); c=(xx[0]+xx[-1])*1j/(xx[0]-xx[-1])
                assert abs(hess-(u[0]-u[-1])*c)<2e-8; ct['adaptive_tree_edges']+=1
            V=np.exp(.713j)*U
            gg,ll=jet(V,m)
            assert np.linalg.norm(g-gg)<2e-12 and max(np.linalg.norm(L(B)-ll(B)) for B in basis)<1e-10
            ct['global_phase_null']+=1
    return True
def native():
    n=41; mp.mp.dps=138
    ee=[mp.exp(2j*mp.pi*k/n) for k in range(n)]
    M=mp.matrix(n); A=mp.matrix(n)
    def r(k): return (1-ee[7*k%n].real)*(1+ee[k%n].real)
    for y in range(n):
        A[y,y]=ee[7*y%n].real+r(y)/10+r(y)*ee[y].imag/100-mp.mpf('.1')
        j=(y+1)%n; A[y,j]=mp.mpc(-3,-4)*r((y+pow(2,-1,n))%n)/1000; A[j,y]=A[y,j].conjugate()
        for z in range(n): M[y,z]=ee[-pow(8,-1,n)*(3*y*y-2*y*z+3*z*z)%n]/mp.sqrt(n)
    P=[mp.eye(n),M]; P.extend([M*M]); P.append(P[-1]*M); P.append(P[-1]*M)
    cycle=P[-1]*M; c=cycle[0,0]
    assert mp.mnorm(cycle-c*mp.eye(n),'inf')<mp.mpf('1e-132')
    tau=n*mp.mpf('1e-80'); site=3
    # Each D_j uses j exact product terms with the two factors reduced modulo
    # the independent 5-step bare clock; no diagonalization is used.
    marks=[j for j in range(n)]; ap=[sum(A[y,z]*Q[z,y] for y in marks for z in (y,(y+1)%n,(y-1)%n)) for Q in P]
    qap=[[sum(a[site,y]*A[y,z]*b[z,site] for y in marks for z in (y,(y+1)%n,(y-1)%n)) for b in P] for a in P]
    def tr(j,t):return c**(j//5)*(sum(P[j%5][y,y] for y in marks)+1j*t*j*ap[j%5])
    def diag(j,t):
        return c**(j//5)*P[j%5][site,site]+1j*t*sum(c**(r//5+(j-r)//5)*qap[r%5][(j-r)%5] for r in range(j))
    def directional(m,t):
        us=[diag(j,t) for j in range(m+1)]
        p=tr(m,t); pp=1j*m*us[m]; d2=-m*sum(us[j]*us[m-j] for j in range(m))
        assert abs(p)>mp.mpf('.99')
        g=mp.re(p.conjugate()*pp)/abs(p)/m
        hess=(mp.re(p.conjugate()*d2+abs(pp)**2)/abs(p)-(mp.re(p.conjugate()*pp))**2/abs(p)**3)/m
        return g,hess
    out=[]
    for m in (61,62):
        v=directional(m,tau); w=directional(m,0); d=[a-b for a,b in zip(v,w)]
        assert all(mp.mpf('1e-115')<abs(q)<mp.mpf('1e-70') for q in d)
        out.append(dict(m=m,native_minus_bare_single_site_gradient=mp.nstr(d[0],17),native_minus_bare_single_site_curvature=mp.nstr(d[1],17)))
    return out
gauss(); numeric()
print(json.dumps(dict(finite_tests=ct,literal_41=native(),scope="native values at finite N only, verified to 1e-113 absolute"),indent=2,sort_keys=True))

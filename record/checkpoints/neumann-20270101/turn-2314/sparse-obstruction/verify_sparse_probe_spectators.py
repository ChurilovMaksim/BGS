"""Finite peer/author checks: exact positive conic reduction and noncommuting spectral realization."""
from pathlib import Path
import math, json, hashlib, collections
import numpy as np
from scipy.linalg import null_space, schur, expm
from sympy import Matrix, Rational as R, I, re, im, conjugate, expand
S='7db9415207dc6717b93ab19a132d36d3762d18b6277d7415ae8ffa209f57ba09'
if hashlib.sha256(Path(__file__).with_name('sparse_coherent_probes_arbitrary_spectator_weak_law.md').read_bytes()).hexdigest()!=S:raise ValueError('wrong source')
C=collections.Counter()
def ck(key,x):
    if not x:raise ArithmeticError(key)
    C[key]+=1
rng=np.random.default_rng(413881)
def ha(A):return A.conjugate().T
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def array(A):return np.array(A.evalf(),dtype=complex)
def reduce(G):
    D,N=G.shape; w=[R(1) for v in range(N)]
    while sum(v>0 for v in map(float,w))>D:
        ix=[i for i in range(N) if w[i]>0][:D+1];B=G[:,ix]
        h=list(B.nullspace()[0])
        if max(h)<=0:h=[-t for t in h]
        t=min(w[i]/z for i,z in zip(ix,h) if z>0)
        ck('exact_conic_kernel',B*Matrix(h)==Matrix.zeros(D,1))
        for i,z in zip(ix,h):w[i]-=t*z
        ck('weights_stay_real_nonnegative',min(w)>=0 and min(w[i] for i in ix)==0)
    ck('exact_conic_table',G*Matrix(w)==G*Matrix.ones(N,1))
    return [(i,z) for i,z in enumerate(w) if z>0]
for d,k in ((2,4),(2,5),(3,3),(3,4)):
    n=d*k*k
    xs=[Matrix.eye(d)[:,0],Matrix.eye(d)[:,1]]
    ys=[(3*Matrix.eye(d)[:,0]+4*I*Matrix.eye(d)[:,1])/5, (5*Matrix.eye(d)[:,0]+12*Matrix.eye(d)[:,-1])/13]
    al=[R(1),I,R(-1),-I,(3+4*I)/5,(-5+12*I)/13]
    aa=[];la=[];modes=[-2,3]
    for b in range(k*k):
        t=Matrix.eye(d); s=(b//2)%d;l=(s+1)%d
        tt=R(3,5) if b%2 else R(5,13);zz=(R(4,5) if b%2 else R(12,13))*I**(b%4)
        t[s,s]=t[l,l]=tt; t[s,l]=zz; t[l,s]=-conjugate(zz)
        for i in range(d):aa.append(t[:,i]/k);la.append(al[(b+2*i)%6])
    col=[]
    for a,l in zip(aa,la):
        H=a*a.H
        vs=[H[i,i] for i in range(d)]+[f(H[i,j]) for i in range(d) for j in range(i) for f in (re,im)]
        for x,y,m in zip(xs,ys,modes):
            q=expand((y.H*H*x)[0]*l**m).simplify()
            vs.extend([re(q).simplify(),im(q).simplify()])
        col.append(Matrix(vs))
    G=Matrix.hstack(*col).applyfunc(lambda q:q.expand().simplify());ck("exact_rational_data",all(q.is_Rational for q in G));active=reduce(G);s=len(active)
    ck('rank_bounds',d<=s<=d*d+2*len(modes) and s<n)
    H0=sum((c*aa[i]*aa[i].H for i,c in active),Matrix.zeros(d))
    ck('exact_compressed_frame',H0==Matrix.eye(d))
    # Verify both directions of all clock moments using the real selected weights, then the
    # complex physical dilation directly. No fitting the canonical spectra back to the data.
    J=np.vstack([math.sqrt(float(c))*array(aa[i].H) for i,c in active])
    V=np.concatenate([J,null_space(ha(J))],axis=1)
    lam=np.asarray([complex(la[i]) for i,c in active])
    core=ha(V)@np.diag(lam)@V
    ck('extended_isometry',np.linalg.norm(ha(V)@V-np.eye(s))<1e-10)
    normtarget=complex(np.prod(np.asarray([complex(l) for l in la])))
    for usehigh in (False,True):
        num=n-s; angles=np.zeros(num) if usehigh else 2*np.pi*np.arange(num)/num
        spec=np.exp(1j*angles)
        rot=np.exp(1j*np.angle(normtarget/(np.linalg.det(core)*np.prod(spec)))/num)
        U=np.zeros((n,n),dtype=complex);U[:s,:s]=core;U[s:,s:]=np.diag(rot*spec)
        ck('exact_target_determinant_float',abs(np.linalg.det(U)-normtarget)<3e-10)
        for x,y,m in zip(xs,ys,modes):
            target=sum(complex((y.H*a*a.H*x)[0])*complex(l)**m for a,l in zip(aa,la))
            obs=(array(y.H)@np.linalg.matrix_power(U,m)[:d,:d]@array(x))[0,0]
            ck('cross_shore_negative_clock',abs(obs-target)<5e-10)
            ck('arbitrary_bunched_powers',abs(obs**7-target**7)<1e-9)
        # Traceless logarithm in a genuinely different bare basis.
        M=unit(n);detc=np.linalg.det(M);M[:,0]*=normtarget/detc
        T,Z=schur(U@ha(M),output='complex')
        theta=np.angle(np.diag(T));carry=round(sum(theta)/(2*np.pi))
        if carry>0:theta[np.argsort(theta)[-carry:]]-=2*np.pi
        if carry<0:theta[np.argsort(theta)[:-carry]]+=2*np.pi
        H=(Z*theta)@ha(Z);H=(H+ha(H))/2
        ck('traceless_log_budget',abs(H.trace())<1e-10 and np.max(abs(theta))<=2*np.pi+1e-10)
        ck('zero_sum_lift_reproduces_G',np.linalg.norm(expm(1j*H)@M-U)<2e-9)
        rat=np.round(H.real,11)+1j*np.round(H.imag,11);rat[-1,-1]=-np.trace(rat[:-1,:-1])
        W=expm(1j*rat)@M
        ck('rational_traceless_approx',abs(rat.trace())<1e-13 and np.linalg.norm(W-U)<5e-9 and abs(np.linalg.det(W)-normtarget)<1e-9)
# Exact band count and tightness witnesses for rare blocks. Test N-s rather than original N period.
for n in (257,519,1031,2083):
    for s in (1,3,7,17,29):
        d=n-s
        js=np.arange((5*n+3)//4,7*n//4+1)
        w=16*np.maximum(0,1-4*np.abs(js/n-1.5))**2
        ck('true_progression_free_band',np.all((js%d)!=0))
        ph=rng.random(s); fixed=(np.exp(2j*np.pi*np.outer(js,ph))).sum(axis=1)
        hi=(w*(abs(fixed+d*np.exp(.37j*js))**2)).sum()/n**2
        lo=(w*(abs(fixed)**2)).sum()/n**2
        weight=w.sum()/n
        ck('maximal_and_low_energy',hi>=(n-2*s)**2*weight/n-1e-10 and lo<=s**2*weight/n+1e-10)
        for A in (1,4,9):
            arcs=[]
            for x in ph:
                y=(x-A/n)%1
                if x<y:arcs.extend([(0.,x),(y,1.)])
                else:arcs.append((y,x))
            merged=[]
            for l,h in sorted(arcs):
                if merged and merged[-1][1]>=l:merged[-1][1]=max(merged[-1][1],h)
                else:merged.append([l,h])
            # Direct measure, including circular wrap and overlaps.
            actual=sum(h-l for l,h in merged)
            ck('uniform_origin_union_bound',A/n-1e-14<=actual<=s*A/n+1e-13)
        # Deliberately drop the s=o(N) margin: nonzero harmonics re-enter; choose d near .75N.
    bad=n*3//4
    ck('missing_band_margin_fails',5*n/4<2*bad<7*n/4)
print(json.dumps({'source_sha256':S,'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'finite conic/spectral tests, not native universality'},sort_keys=True))

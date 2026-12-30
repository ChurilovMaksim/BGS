#!/usr/bin/env python3
"""Independent critical native field, compression, and nonlinear no-origin replay."""
import math, json, itertools as it
import numpy as np
from collections import Counter
cc=Counter(); mx={}; rng=np.random.default_rng(6252516)
def ck(v,k):
    if not bool(v):raise RuntimeError(k)
    cc[k]+=1
def same(x,y,k,tol=4e-9):
    u=np.max(abs(np.asarray(x)-np.asarray(y)));mx[k]=max(mx.get(k,0.),float(u))
    ck(u<=tol*(1+np.max(abs(np.asarray(y)))),k)
def adj(x): return x.conj().T
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def traceless(r):
    S=[]
    for i in range(1,r):
        v=np.zeros(r);v[:i]=1;v[i]=-i;S+=[np.diag(v)/math.sqrt(i*(i+1))]
    for i,j in it.combinations(range(r),2):
        a=np.zeros((r,r),dtype=complex);a[i,j]=a[j,i]=1/math.sqrt(2);S+=[a]
        a=np.zeros((r,r),dtype=complex);a[i,j]=1j/math.sqrt(2);a[j,i]=-a[i,j];S+=[a]
    return np.array(S)
min_rminus=1.; ratio_min=1.;endpoint_ratios=[]
for n in [3,5,7,9,11,15,19]:
    j=np.arange(n); D=list(it.product(range(-(n//2),n//2+1),repeat=2))
    Wey=np.array([np.diag(np.exp(2j*np.pi*b*j/n))@np.roll(np.eye(n),a,axis=0) for a,b in D])
    g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g);G=Wey@g
    a=abs(G@g.conj())**2; q=a*a; q[D.index((0,0))]=0
    E=np.array([np.outer(h,h.conj())/n for h in G])
    C=abs(G@adj(G))**2-np.ones((n*n,n*n))/n
    vals,V=np.linalg.eigh(C);B=np.einsum('ax,xij->aij',(V*np.sqrt(np.maximum(vals,0))).T,E)
    def K(t):
        return np.array([sum(np.exp(-np.pi*t*((a0+l*n)**2+(b+k*n)**2)/n) for l,k in it.product(range(-3,4),repeat=2)) for a0,b in D])
    K1,K15,K2,K4=(K(t) for t in (1,1.5,2,4.0))
    for r in sorted(set([2, min(3,n),min(5,n)])):
        S=traceless(r)
        for t in range(4):
            W=haar(n)[:,:r] if t<3 else np.eye(n)[:,[(i*n)//r for i in range(r)]]
            Z=adj(W)@Wey@W
            u=np.einsum('aij,aij->a',Z.conj(),Z).real
            v=abs(np.trace(Z,axis1=-2,axis2=-1))**2; T=np.maximum(0,u-v/r)
            BB=adj(W)@B@W; realC=np.einsum('kij,aji->ak',S,BB).real
            eig=np.linalg.eigvalsh(realC.T@realC)[::-1]
            same(n*sum(eig),q@T,'true-critical-covariance-trace-not-thermal-proxy')
            same(K1@u,K1@v,'self-dual-thermal-rank-including-noncommuting-projector')
            M1=K1@T;M15=K15@T;M2=K2@T;M4=K4@T;A=K1@u
            same(M1,(1-1/r)*A,'scalar-subtraction-rank-factor')
            ck(M15+1e-8 >= (2/3-1/r)*A and M2*M1+1e-8>=M15**2,'intermediate-before-endpoint-thermal-floor')
            ck(M4+1e-8>=M1/3**6,'past-duality-endpoint-extrapolation')
            ck(eig[r-2]*n>1e-3,'linear-rank-noncentral-eigenvalue-not-one-direction')
            min_rminus=min(min_rminus,n*eig[r-2]);ratio_min=min(ratio_min,M2/A)
            if t==3 and r==2:endpoint_ratios.append(float(eig[1]/eig[0]))
            # Compress the actual large real covariance to an independently selected true Q.
            Z=haar(r)[:,:2];Sq=Z@traceless(2)@adj(Z);J=np.einsum('kij,tji->tk',S,Sq).real
            QQ=adj(Z)@BB@Z;C2=np.einsum('kij,aji->ak',traceless(2),QQ).real
            same(J@realC.T@realC@J.T,C2.T@C2,'actual-covariance-compression-restriction')
            if r>2:
                # A non-sharp one-axis trace bound is weaker: realizable abstract spectra.
                toy=np.zeros(r*r-1);toy[0]=r*r/n
                ck(np.sum(toy)>=r*r/n and toy[r-2]==0,'trace-alone-negative')
    if n>=9:
        gap=n//2
        e0=np.eye(n)[0];e1=np.eye(n)[gap];ratio=n*sum(abs(e0@b@e1)**2 for b in B)
        ck(ratio<.03,'no-all-traceless-eigenmodes-sharpness')
for r in range(2,12):
    S=traceless(r);Z=haar(r);Q=Z[:,:2]
    lead=[]
    for k in range(r-2):
        a=np.zeros((r,r),dtype=complex);a[k+2,0]=1+.2j*k;a[0,k+2]=a[k+2,0].conj()
        lead.append(Z@a@adj(Z)/np.linalg.norm(a))
    for a0 in lead:
        same(adj(Q)@a0@Q,np.zeros((2,2)),'witness-rank-two-scalar-vs-full-invariance')
        ck(np.linalg.norm((np.eye(r)-Q@adj(Q))@a0@Q)>.5,'scalar-compression-is-not-invariance')
    if r>2:
        L=np.einsum('kij,aji->ak',S,np.array(lead)).real; gram=np.eye(r*r-1)/13 + L.T@np.diag(np.arange(1,r-1))@L
        tests=Q@traceless(2)@adj(Q);J=np.einsum('kij,tji->tk',S,tests).real
        same(J@gram@J.T,np.eye(3)/13,'remove-exactly-leading-r-minus-two-real-directions')
        same(np.linalg.eigvalsh(gram)[::-1][r-2],1/13,'minmax-exact-real-index')
    for center in [-math.pi+.001,math.pi-.002,-1.7,.3]:
        # Construct a true noncommutative product whose output is in a narrow arc.
        a=np.linspace(-.035,.035,r);init=center+a;new=center+.03+rng.uniform(-.002,.002,size=r)
        U=np.diag(np.exp(1j*init));R=haar(r);V=(R*np.exp(1j*new))@adj(R);kick=V@adj(U)
        from scipy.linalg import logm
        Y=logm(kick)/1j;Y=(Y+adj(Y))/2;D=np.diag(init)
        spread=np.ptp(new); ck(np.linalg.norm(Y,2)<.09 and spread<.0041,'constructed-true-small-spectral-arc')
        # Mean-free center here is deterministic initial lift, the final center is unobserved.
        T=Y+D;T-=np.eye(r)*np.trace(T)/r
        ck(np.linalg.norm(T)<=4/3*math.sqrt(r)*spread+1e-10,'unknown-center-eliminated-via-true-log')
        if abs(center)>3:
            wrong=Y+np.diag(np.angle(np.exp(1j*init)));wrong-=np.eye(r)*np.trace(wrong)/r
            ck(np.linalg.norm(wrong)>2,'fixed-principal-eigenangles-across-seam-negative')
ck(endpoint_ratios[-1]<endpoint_ratios[1],'separated-position-sharpness-worsens-with-dimension')
print(json.dumps(dict(status='PASS',total=sum(cc.values()),checks=dict(cc),max_errors=mx,min_N_lambda_r_minus_1=float(min_rminus),min_M2_over_A=float(ratio_min),separated_doublet_second_ratios=endpoint_ratios),sort_keys=True,indent=2))

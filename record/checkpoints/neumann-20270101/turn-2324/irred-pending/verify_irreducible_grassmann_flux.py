#!/usr/bin/env python3
"""Finite independent checks of hooks/Weyl formula, trinary inverse,
ordinary-vs-skew covariance, actual physical projection conventions.
No finite comparator here is a BGS asymptotic verification."""
import itertools, json, hashlib, math, os
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
B=Path(__file__).resolve().parent
ct={}
def ck(k,v):
    if not bool(v):raise RuntimeError(k)
    ct[k]=1+ct.get(k,0)
for f,sha in [('native_all_irreducible_tangent_grassmann_flux.md','ed981d640193e33f2bec5176eb33ad235b1606604ed739be9e9694a0fb64cb68'),('IrreducibleGrassmannFinite.lean','6fcd33a6b247147b785169a35fe2b00650ebe9b0eb59c27e8cfd00163b6ab0b2')]:
    ck('bindings', hashlib.sha256((B/f).read_bytes()).hexdigest()==sha)
def parts(n,hi=100):
    if n==0:yield ()
    for i in range(1,min(hi,n)+1):
        for j in parts(n-i,i):yield (i,)+j
def hookdata(l,typ):
    col=tuple(sum(r>=j+1 for r in l) for j in range(l[0] if l else 0))
    def row(i):return l[i-1] if i<=len(l) else 0
    def cc(i):return col[i-1] if i<=len(col) else 0
    cont=[];den=1
    for i in range(1,len(l)+1):
        for j in range(1,row(i)+1):
            den*=row(i)-j+cc(j)-i+1
            if typ=='A':v=j-i
            elif typ=='C':v=(i+j-cc(i)-cc(j)) if i<=j else row(i)+row(j)+2-i-j
            else:v=(i+j-cc(i)-cc(j)-2) if i<j else row(i)+row(j)-i-j
            cont.append(v)
    return cont,den
def weyl(l,rank,typ,mu=()):
    if typ=='A':
        lam=list(l)+[0]*(rank-len(l)-len(mu))+[-x for x in mu[::-1]]
        return math.prod(Q(lam[i]-lam[j]+j-i,j-i) for i in range(rank) for j in range(i+1,rank))
    r=rank
    rho=[Q(r-i)-Q(1,2) if typ=='B' else Q(r-i) if typ=='C' else Q(r-i-1) for i in range(r)]
    lam=[Q(l[i]) if i<len(l) else Q(0) for i in range(r)]
    a=[t+j for t,j in zip(lam,rho)]
    ret=math.prod((a[i]*a[i]-a[j]*a[j])/(rho[i]*rho[i]-rho[j]*rho[j]) for i in range(r) for j in range(i+1,r))
    if typ!='D':ret*=math.prod(x/y for x,y in zip(a,rho))
    return ret
for k in range(1,8):
    for l in parts(k):
        for typ in 'ABCD':
            shifts,den=hookdata(l,typ)
            if k>1:ck('classical-distinct-shifts',len(set(shifts))>=2)
            for rank in [9,11,13]:
                t=rank if typ=='A' else 2*rank+(typ=='B')
                ret=Q(math.prod(t+s for s in shifts),den)
                ck('hook-versus-independent-Weyl',ret==weyl(l,rank,typ) and ret.denominator==1)
for kl in range(1,8):
    for km in range(1,9-kl):
        for l,m in itertools.product(parts(kl),parts(km)):
            ls,dl=hookdata(l,'A');ms,dm=hookdata(m,'A'); ss=Counter(ls+ms)
            for i,L in enumerate(l,1):
                for j,M in enumerate(m,1):
                    ss[1-i-j]+=1;ss[L+M+1-i-j]+=1;ss[L+1-i-j]-=1;ss[M+1-i-j]-=1
            ck('mixed-unreduced-factor-polynomial',min(ss.values())>=0)
            sh=list(ss.elements());mx=l[0]+m[0]-1
            ck('mixed-unique-max-cert',max(sh)==mx and sh.count(mx)==1 and len(sh)==kl+km and len(set(sh))>=2)
            for rank in [12,16,19]:
                dim=Q(math.prod(rank+c for c in sh),dl*dm)
                ck('mixed-vs-exact-rational-Weyl',dim==weyl(l,rank,'A',m))
for n in range(32,941):
    for a,b in [(0,1),(-7,1),(3,12),(-6,5),(2,43)]:
        def vp(x):
            j=0
            while x%41==0:j+=1;x//=41
            return j
        ck('shift-power-direct',41**min(vp(n+a),vp(n+b))<=abs(b-a))
ck('high-rank-essential-counter',weyl((80,40),3,'A')==41**3)
# finite pure trinary/rounded-sum checks in exact independent probability.
def conv(xs):
    a={0:Q(1)}
    for x in xs:
        out={}
        for i,v in a.items():
            for j,w in x.items():out[i+j]=out.get(i+j,Q(0))+v*w
        a=out
    return a
def variance(x):
    m=sum(w*i for i,w in x.items());return sum(w*(i-m)**2 for i,w in x.items())
for den in [41,83,127]:
    for L in range(2,7):
        primary={-1:Q(den-1,2*den),0:Q(1,den),1:Q(den-1,2*den)}
        for e in [Q(0),Q(1,1000),Q(1,250),Q(1,5007)]:
            for tag in [0,1,2]:
                others=[{0:1-e,(-1 if (j+tag)%3 else 1):e} for j in range(L-1)]
                dist=conv([primary]+others)
                eps=sum(v for i,v in dist.items() if abs(i)>1)
                other=conv(others)
                ck('two-extrema-pin-remaining-sum',eps>=min(primary[-1],primary[1])*(1-other.get(0,0)))
                ck('rounded-variances-recovered',sum(map(variance,others))<=5*L**2*eps)
                if e:ck('single-error-escaped-mass',eps>=(L-1)*e*(1-e)**(L-2)*min(primary[-1],primary[1]))
                else:ck('positive-zero-no-leak',dist[0]>0 and eps==0 and all(variance(o)==0 for o in others))
half=conv([{0:Q(1,2),1:Q(1,2)},{-1:Q(1,2),0:Q(1,2)}])
ck('high-zero-witness',half.get(0)==Q(1,2) and set(half)=={-1,0,1} and variance({0:Q(1,2),1:Q(1,2)})>0)
# Actual skew factor completeness versus full complex probes: product directly.
rng=np.random.default_rng(20270101)
for d in range(3,10):
    r=d*(d-1)//2;v=1-(d%2)/d;sk=[]
    for i,j in itertools.combinations(range(d),2):
        a=np.zeros((d,d),complex);a[i,j]=1j*np.sqrt(d/2);a[j,i]=-a[i,j];sk.append(a)
    for it in range(5):
        T=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); tr=lambda x:np.trace(x)/d
        phi=sum(v/r*a@T@a for a in sk)
        ck('skew-Kraus-transpose-not-adjoint',np.linalg.norm(phi-v*(np.trace(T)*np.eye(d)-T.T)/(d-1))<2e-12)
        ac=sum(abs(tr(T.conj().T@a@b))**2 for a in sk for b in sk)*(v/r)**2
        tc=v*v/(2*r)*((d-2)/(d-1)*np.linalg.norm(T,'fro')**2/d+d/(d-1)*abs(tr(T))**2)
        ck('full-associative-moment-identity',abs(ac-tc)<2e-12 and ac>=v*v/(4*r)*np.linalg.norm(T,'fro')**2/d-1e-12)
    cols=np.array([(a@b).reshape(-1)/np.sqrt(d)*v/r for a in sk for b in sk]).T
    eig=np.linalg.eigvalsh(cols@cols.conj().T)
    ck('full-product-strict-rank',min(eig)>0 and abs(min(eig)-v*v*(d-2)/(2*r*(d-1)))<1e-13)
    # Lie bracket alone remains skew on every pair although the associative layer has full rank.
    br=np.array([(a@b-b@a).reshape(-1) for a in sk for b in sk]).T
    ck('Lie-not-associative-rank',np.linalg.matrix_rank(br,tol=1e-9)==r)
for d in [5,7,9,41]:
    base=np.zeros((d,d),complex)
    for j in range(0,d-1,2):base[j,j+1]=1j;base[j+1,j]=-1j
    ck('skew-sign-exact-ternary',np.linalg.norm(base@base@base-base)<1e-12 and np.linalg.matrix_rank(base)==d-1)
    for j in range(6):
        w,_=np.linalg.qr(rng.normal(size=(d,d)));w[:,0]*=np.linalg.det(w);b=w@base@w.T
        ck('same-site-dispersion-model-sign',np.linalg.norm(base@b-b@base,'fro')**2/d>.05)
print(json.dumps({'status':'PASS','total':sum(ct.values()),'categories':ct},sort_keys=True))

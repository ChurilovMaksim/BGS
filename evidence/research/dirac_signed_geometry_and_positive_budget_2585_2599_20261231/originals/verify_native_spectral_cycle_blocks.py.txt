"""Finite exact/computational controls for the spectral block and winding theorem."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import defaultdict
from fractions import Fraction as F
from itertools import product, permutations, combinations
import cmath
import json
import math
import random

def e(x): return cmath.exp(2j*math.pi*float(x))
def add(p,q): return tuple(a+b for a,b in zip(p,q))
def product_polys(P,Q,L):
    R=defaultdict(F)
    for x,a in P.items():
        for y,b in Q.items():
            if sum(x)+sum(y)<=L: R[add(x,y)]+=a*b
    return {x:a for x,a in R.items() if a}

def blocks(N,K):
    n,r=divmod(N,K)
    assert r<=n
    out=[]
    for k,nk in ((K,n-r),(K+1,r)):
        for s in range(nk):
            out.append([F(s,nk*k)+F(j,k) for j in range(k)])
    return out

def det(M):
    ans=F(0)
    for p in permutations(range(len(M))):
        inv=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        ans+=(-1)**inv*math.prod(M[i][j] for i,j in enumerate(p))
    return ans

def graphcheck(sizes,L,stats):
    n=sum(sizes)
    B=[]
    t=0
    for k in sizes:
        B.append(tuple(range(t,t+k)));t+=k
    ed=[(i,j) for b in B for i in b for j in b]
    ei={d:i for i,d in enumerate(ed)}
    zero=(0,)*len(ed)
    A,C=F(2,5),F(4,7)
    by=[defaultdict(F) for _ in range(L+1)]
    for m in range(1,L+1):
        for b in B:
            for word in product(b,repeat=m):
                z=list(zero)
                for i,j in zip(word,word[1:]+word[:1]):z[ei[i,j]]+=1
                by[m][tuple(z)]+=(A**m-C**m)/m
    E=[{zero:F(1)}]+[defaultdict(F) for _ in range(L)]
    for m in range(1,L+1):
        for j in range(1,m+1):
            for x,a in by[j].items():
                for y,b in E[m-j].items():E[m][add(x,y)]+=F(j,m)*a*b
    allp={x:a for P in E for x,a in P.items() if a}
    sup={}
    bads={}
    acts=defaultdict(dict)
    for x,a in allp.items():
        D={edge:x[i] for i,edge in enumerate(ed)}
        v=[sum(d for (ii,jj),d in D.items() if ii==i) for i in range(n)]
        I=frozenset(i for i,vi in enumerate(v) if vi)
        sup[x]=I
        T=[[F(i==j)-C/A*F(D.get((i,j),0),v[i]) for j in sorted(I)] for i in sorted(I)]
        direct=A**sum(x)*F(math.prod(math.factorial(s) for s in v),math.prod(math.factorial(t) for t in x))*det(T)
        assert direct==a
        stats['exact_graph_coefficients']+=1
        comp=[]
        for i in sorted(I):
            if any(i in b for b in comp):continue
            H={i}
            for z in range(n):
                H|={j for (i0,j),t in D.items() if t and i0 in H}
                H|={i0 for (i0,j),t in D.items() if t and j in H}
            comp.append(frozenset(H))
        bads[x]=[J for J in comp if J not in [frozenset(b) for b in B]]
        if bads[x] and len(comp)==1:acts[I][x]=a
    retain={x:a for x,a in allp.items() if not bads[x]}
    IE=defaultdict(F,allp)
    ai=list(acts)
    for k in range(1,len(ai)+1):
        for choose in combinations(ai,k):
            I=frozenset().union(*choose)
            if len(I)!=sum(map(len,choose)):continue
            P={x:a for x,a in allp.items() if not(I&sup[x])}
            for J in choose:P=product_polys(P,acts[J],L)
            for x,a in P.items():IE[x]+=(-1)**k*a
    assert {x:a for x,a in IE.items() if a}==retain
    assert any(not bads[x] and sum(x)>0 for x in allp)
    assert any(bads.values())
    stats['exact_IE_coefficients']+=len(set(IE)|set(retain))

def conv(a,b):return [sum(a[j]*b[(i-j)%len(a)] for j in range(len(a))) for i in range(len(a))]

def fpin(u,N,a,b):
    s=math.sin(math.pi*u)**2
    return (math.sinh((b-a)/(2*N))**2+s)/(math.sinh((b+a)/(2*N))**2+s)

def fourier_and_pin(N,K,stats):
    bs=blocks(N,K)
    ref=sorted((x,t,j) for t,B in enumerate(bs) for j,x in enumerate(B))
    ys=sorted(((i+0.32*math.sin(1.7*i)+.1)/N)%1 for i in range(N))
    eig=[[0.0]*len(B) for B in bs]
    for (x,t,j),y in zip(ref,ys):eig[t][j]=y
    delta=max(abs(e(y)-e(x)) for (x,t,j),y in zip(ref,ys))
    a,b=.47,1.3
    for B,ts in zip(bs,eig):
        k=len(B)
        lam=list(map(e,ts))
        u=[sum(lam[j]*e(-j*d/k) for j in range(k))/k for d in range(k)]
        al=u[1];r=u[:];r[1]=0
        assert sum(abs(y)**2 for y in r)<=delta**2+1e-13
        assert sum(map(abs,r))<=math.sqrt(k)*delta+1e-12
        assert abs(al-e(B[0]))<=delta+1e-12
        rc=[[1]+[0]*(k-1)]
        for m in range(1,21):
            rc.append(conv(rc[-1],r))
            signed=k*sum(math.comb(m,h)*al**(m-h)*rc[h][(h-m)%k] for h in range(m+1))
            assert abs(signed-sum(y**m for y in lam))<1e-10
            stats['complex_exact_formula_checks']+=1
    for t in [i/41 for i in range(41)]+ys[::max(1,N//5)]:
        near=[]
        allf=[]
        for B in eig:
            dist=sorted(abs((x+t+.5)%1-.5) for x in B)
            vals=[fpin(u,N,a,b) for u in dist]
            for j,u in enumerate(dist[1:],1):assert u+1e-14>=j/(4*len(B))
            near.append(vals[0]);allf.extend(vals)
        logratio=sum(map(math.log,near))-sum(map(math.log,allf))
        const=8*a*b*math.cosh(a)*math.cosh(b)
        assert -1e-12<=logratio<=const*(K+1)/N+1e-12
        A,C=math.exp(-(b+a)/N),math.exp(-(b-a)/N)
        actual=-2*a+sum(2*(math.log(abs(1-C*e(t+x)))-math.log(abs(1-A*e(t+x)))) for x in ys)
        assert abs(actual-sum(map(math.log,allf)))<1e-10
        stats['positive_brackets_and_raw_normalization']+=1

def walks(k,M,stats):
    # Direct state-space enumeration tracks visited vertices, total lifted
    # displacement, and defects; no cycle-length or residue pruning.
    state={(0,1,0,0):1}
    q=F(1,128*k)
    off=q/(k-1)
    proper_mass=F(0);perh=defaultdict(F)
    for m in range(1,M+1):
        nex=defaultdict(int)
        for (i,mask,t,h),v in state.items():
            for d in range(k):
                j=(i+d)%k
                nex[j,mask|1<<j,t+d,h+(d!=1)]+=v
        state=nex
        for (i,mask,t,h),n in state.items():
            if i:continue
            stats['closed_winding_states']+=1
            assert t%k==0 and abs(t-m)<=k*h
            if mask!=2**k-1:
                assert h>0 and m<=k*h
                proper_mass+=n*off**h
                perh[h]+=n*off**h
                stats['proper_winding_states']+=1
        # All absolute endpoint weights without checking closure have exact
        # binomial mass for each h.
        for h in range(m+1):
            total=sum(n for (i,mask,t,hh),n in state.items() if hh==h)
            assert total==math.comb(m,h)*(k-1)**h
            cutoff=h
            tail=sum(math.comb(m,j)*q**j for j in range(cutoff+1,m+1))
            assert 2**cutoff*tail<=(1+2*q)**m
            stats['exact_binomial_tail_controls']+=1
    assert all(v<=(h+1)*(3*k*q)**h for h,v in perh.items())
    z=3*k*q
    assert proper_mass<=(1/(1-z)**2-1)

def compare(stats):
    a,b=.7,1.6
    integral_clock=math.exp(-2*a)*(1+(math.exp(-(b-a))-math.exp(-(b+a)))**2/(1-math.exp(-2*(b+a))))
    assert integral_clock<.9
    M=4001
    us=[(i+.371)/M for i in range(M)]
    vals=[sum(fpin(t,s,a,b)**s for t in us)/M for s in (1,41,1681)]
    assert abs(vals[0]-integral_clock)<1e-10
    assert vals[0]<vals[1]<vals[2] and vals[2]>.95
    w=lambda x:16*max(0,1-4*abs(x-F(3,2)))**2
    prev=0
    for s in (1,41,1681):
        c=sum(w(F(j,s)) for j in range(1,2*s))
        if s==1:assert c==0
        if s>1:assert c>prev and abs(c/s-F(8,3))<F(1,25)
        prev=c
    stats['comparator_clock_mean']=round(integral_clock,9)
    stats['comparator_means']=list(map(lambda x:round(x,9),vals))

def main():
    stats=defaultdict(int)
    for N in range(6,101):
        for K in range(2,10):
            if N//K<N%K or N//K==0:continue
            L=sorted(t for B in blocks(N,K) for t in B)
            assert len(L)==N and max(abs(x-F(i,N)) for i,x in enumerate(L))<=F(3,N)
            stats['exact_quantile_partitions']+=1
    assert abs(F(100,103)-F(5,6))>F(1,10) # naive long block seam
    for sizes in ([2],[3],[2,2]):graphcheck(sizes,5,stats)
    for N,K in [(31,3),(79,5),(100,7),(151,6)]:fourier_and_pin(N,K,stats)
    for k,M in [(2,16),(3,12),(4,10),(5,8)]:walks(k,M,stats)
    compare(stats)
    print(json.dumps(dict(stats),sort_keys=True))
if __name__=="__main__":main()

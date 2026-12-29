#!/usr/bin/env python3
"""Independent exact finite mechanisms of the ordered block-calendar result.
The small physical tests check actual guiding-matrix resolutions; they do not
prove the FUP decay, the Gibbs input, the Fredholm asymptotic or a limiting pin.
"""
import os,sys
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import prod
import json
SHA="19fff8ff7aae73355397312b1e93d5564fdbd7364999a06afeb07a1b75c6fcab"
def ck(q,m):
    if not q:raise ValueError(m)
def madd(A,B,s=1):return tuple(tuple(a+s*b for a,b in zip(u,v)) for u,v in zip(A,B))
def mm(A,B):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*B)) for row in A)
def opnorm(A):return max(sum(abs(n) for n in row) for row in A)
I=((1,0),(0,1));Z=((0,0),(0,0))
def matprod(xs):
    a=I
    for b in xs:a=mm(b,a)
    return a
def subsets(n):return range(1<<n)
def mem(s,i):return (s>>i)&1
def ordered():
    cores=(((0,1),(-1,0)),((0,1),(1,0)),((1,0),(0,-1)),((0,-1),(-1,0)))
    count=0;supersets=0;neg=0
    for n in range(1,8):
        for seed in range(3):
            U=[cores[(seed+2*i+i//2)%4] for i in range(n)]
            R=[tuple(tuple(F(((i+1)*(s+1)+seed+2*t)%7-3,40+i) for s in range(2)) for t in range(2)) for i in range(n)]
            lengths=[1+(i*i+seed)%3 for i in range(n)]
            S0=Z;v=0
            for S in subsets(n):
                Q=matprod(R[i] if mem(S,i) else madd(U[i],R[i],-1) for i in range(n))
                X=Z
                for T in subsets(n):
                    if T&S==S:
                        X=madd(X,matprod(R[i] if mem(T,i) else U[i] for i in range(n)),(-1)**((T^S).bit_count()))
                        supersets+=1
                ck(Q==X,"ordered noncommuting expansion in T>=S")
                v+=2**sum(lengths[i] for i in range(n) if mem(S,i))*opnorm(Q);S0=madd(S0,Q)
                neg+=int(Q!=matprod(R[i] if mem(S,i) else madd(U[i],R[i],-1) for i in reversed(range(n))))
                count+=1
            lhs=prod(1+(1+2**lengths[i])*opnorm(R[i]) for i in range(n))
            ck(v<=lhs and S0==matprod(U),"weighted total-order bound and exact unmarking")
    ck(neg>0,"order matters")
    return [count,supersets,neg]

def calendar(d,L):
    if d<2*L+2:return [d],0
    b=[L]*((d-1)//L);b[-1]+=(d-1)%L
    return b,1
def arcs(e,b,cut):
    out=[]
    for n in b:
        out.append(tuple((cut+i)%e for i in range(n)));cut+=n
    return out
def colour(e,js,cut=0):
    drops=[i for i,J in enumerate(js) if cut in J]
    ck(len(drops)<=2,"projected multiplicity")
    cols=[[i] for i in drops]+[[] for _ in range(2-len(drops))]
    ds=[]
    for i,J in enumerate(js):
        if i not in drops:
            a=sorted((z-cut)%e for z in J);ck(a==list(range(a[0],a[-1]+1)),"linear after cutting one site");ds.append((a[0],a[-1],i))
    ends=[-1,-1];half=[[],[]]
    for lo,hi,i in sorted(ds):
        k=0 if ends[0]<lo else 1
        ck(ends[k]<lo,"depth-two interval greedy")
        ends[k]=hi;half[k].append(i)
    cols+=half
    for col in cols:
        tmp=[x for i in col for x in js[i]]
        ck(len(set(tmp))==len(tmp),"a colour must be genuinely date-disjoint")
    return cols
def covers():
    nc=ni=nv=0
    for e in range(4,71):
        for L in range(1,(e-2)//2+1):
            b,r=calendar(2*e,L);ck(r==1,"proper reserve")
            for c in range(e):
                js=arcs(e,b,c);degree=[0]*e
                for J in js:
                    for z in J:degree[z]+=1
                ck(min(degree)==1 and max(degree)==2 and sum(degree)==2*e-1,"actual two-lap folding")
                groups=colour(e,js);nc+=1;ni+=len(js)
                nv+=int(all(groups))
    # Three arcs of length 2 on C3 give a genuine odd cycle (depth 2, not 2-colourable).
    bad=[set(x) for x in ((0,1),(1,2),(2,0))]
    ck(not any(all(c[i]!=c[j] or not (bad[i]&bad[j]) for i in range(3) for j in range(i)) for c in product(range(2),repeat=3)),"a general depth-two circular family need not be bipartite")
    return [nc,ni,nv]

def pweights(b,qs):
    return [prod(qs[i] if mem(S,i) else 1-qs[i] for i in range(len(b))) for S in subsets(len(b))]
def central():
    # A finite cyclic Markov model, with the half-path genuinely repeated.
    counts=tests=cyc=neq=0
    for e in range(4,9):
        L=1 if e<6 else 2
        b,_=calendar(2*e,L);js=arcs(e,b,0);G=colour(e,js)
        mu=[];V=[[],[],[],[]]
        for x in product(range(2),repeat=e):
            a=F(prod(((4,1),(2,3))[x[t-1]][x[t]] for t in range(e)),5**e);mu.append(a)
            def low(ids):
                # exact at-most-one-failure binary polynomial with mutable true labels
                p=[F(1)]
                for i in ids:
                    q=(F(1,6),F(4,5))[x[i]]
                    p=[(p[z] if z<len(p) else 0)*(1-q)+(p[z-1] if z else 0)*q for z in range(len(p)+1)]
                return sum(p[:1+len(ids)//3])
            r=[low(j) for j in js];F0=[1+(2**len(J)-1)*z for J,z in zip(js,r)]
            for k,inds in enumerate(G):V[k].append(prod(F0[i] for i in inds))
            for J,z,f in zip(js,r,F0):
                ck(f**4<=1+(2**(4*len(J))-1)*z,"convex fourth Bernoulli bound");tests+=1
            rr={(len(J),J[0]):r[j] for j,J in enumerate(js)}
            for j,J in enumerate(js):
                if j+1<len(js) and len(js[j+1])==len(J):neq+=int(r[j]!=r[j+1])
            counts+=1
        mixed=sum(w*prod(row) for w,row in zip(mu,zip(*V)))
        holder=prod(sum(w*v**4 for w,v in zip(mu,a)) for a in V)
        ck(mixed**4<=holder,"holder for one true repeated orbit measure, not two independent halves")
        cyc+=1
    ck(neq>0,"not all actual neighbouring marks coincide")
    # Jensen and TV on arbitrary positive ordered calendars.
    checks=clips=0
    for n in range(1,7):
        b=[1+i%3 for i in range(n)]
        for a in range(10):
            qs=[F((3*i+2*a)%8,7) for i in range(n)]
            tweaked=[F((5*i+a+1)%8,7) for i in range(n)]
            p=pweights(b,qs);q=pweights(b,tweaked)
            ck(sum(p)==sum(q)==1 and sum(abs(x-y) for x,y in zip(p,q))<=2*sum(abs(x-y) for x,y in zip(qs,tweaked)),"product-Bernoulli TV")
            v=[2**sum(z for i,z in enumerate(b) if mem(S,i)) for S in subsets(n)]
            ck(sum(z*w for z,w in zip(p,v))==prod(1+(2**z-1)*r for z,r in zip(b,qs)),"exact defect exponential moment")
            signs=[[-1,1,1][(S+a)%3] for S in subsets(n)]
            ck(sum(r*t*s for r,t,s in zip(p,v,signs))**2<=sum(r*t*t for r,t in zip(p,v)),"positive Jensen protects signed marks")
            checks+=len(p);clips+=1
    return [counts,tests,cyc,checks,clips,neq]

def calendar_histograms():
    # Primitive scalar eigenvalues, full true k,ell including common t. Short d=1, long d=4;
    # L=1 gives a genuine three-bit ordered list after its reserved date.
    ds=(1,4,4);ev=(F(1,3),F(-2,7),F(1,6));obs=((0,), (F(0),F(1),F(1,4),F(2,3)),(F(1,4),F(1,2),F(4,7),F(1)))
    probs=[]
    for d,seq in zip(ds,obs):
        if d==1:probs.append(None);continue
        b,_=calendar(d,1);pr=[F(0)]*(2**len(b))
        for c in range(d):
            q=[seq[J[0]] for J in arcs(d,b,c)];pp=pweights(b,q)
            for i,r in enumerate(pp):pr[i]+=r/d
        ck(sum(pr)==1 and pr[1]!=pr[2],"cyclic cuts retain genuine order within a label");probs.append(pr)
    M=9;D=1
    def side(k):
        z={0:F(1)}
        for t,d,v in zip(k,ds,ev):
            if t:
                w=defaultdict(F)
                for r,b in z.items():w[r]+=b*v**t;w[r+d]-=b*v**t
                z=dict(w)
        return z
    A=defaultdict(F);C=defaultdict(F);cc=0
    for p in range(M+1):
        vv=[v for v in product(*[range(p//d+1) for d in ds]) if sum(t*d for t,d in zip(v,ds))==p]
        for k,l in product(vv,repeat=2):
            pos=side(k);neg=side(l)
            dif=[(j,d,i) for i,(a,b,d) in enumerate(zip(k,l,ds)) if (j:=a-b)]
            raw=tuple(sorted((j,d) for j,d,_ in dif))
            choices=[[(s,r) for s,r in enumerate(probs[i]) if r] if abs(j)==1 and d>D else [(-1,F(1))] for j,d,i in dif]
            coloured=defaultdict(F)
            for v in product(*choices):
                H=tuple(sorted((j,d,r[0]) for (j,d,i),r in zip(dif,v)))
                coloured[H]+=prod(r[1] for r in v)
            ck(sum(coloured.values())==1,"exactly once per signed excess")
            cc+=int(any(min(a,b)>0 and abs(a-b)==1 and d>D for a,b,d in zip(k,l,ds)))
            for r,u in pos.items():
                for s,w in neg.items():
                    A[p,r,s,raw]+=u*w
                    for H,f in coloured.items():C[p,r,s,H]+=f*u*w
    ck(cc>0,"long nontrivial common multiplicity must actually occur")
    inv=defaultdict(int)
    for x,y in product(range(M+1),repeat=2):
        for a,b in product((0,1),repeat=2):
            if x+y+a+b<=M:inv[x+y+a+b,x+b,y+b]+=(-1)**(a+b)
    def div(z):
        f=defaultdict(F)
        for (p,r,s,H),v in z.items():
            if v:
                for (d,i,j),w in inv.items():
                    if w and p+d<=M:f[p+d,r+i,s+j,H]+=v*w
        return {k:v for k,v in f.items() if v}
    A=div(A);C=div(C)
    col=defaultdict(F);row=defaultdict(F);collapsed=defaultdict(F);resp=defaultdict(F);plain=defaultdict(F);hits=0
    def K(m,p,r,s,N):
        return 0 if p>m else max(r+s-N,0)-max(N+p-r-s-m,0)+r*s*((r+s==N)+(p==m and r+s<N))
    for (p,r,s,H),w in C.items():
        raw=tuple((j,d) for j,d,c in H);collapsed[p,r,s,raw]+=w
        if not H:continue
        row[p,r,H]+=w;col[p,s,H]+=w
        h=[];defect=[];res=[]
        for sign in (1,-1):
            subs=[(d,c) for j,d,c in H if j==sign and d>D]
            h.append(sum(d for d,c in subs));defect.append(sum(c.bit_count() for d,c in subs));res.append(len(subs))
        g=[a-b-c for a,b,c in zip(h,defect,res)]
        ck(0<=min(g) and max(h)<=p and p-min(g)<=p-min(h)+sum(defect)+max(res),"defect charge bookkeeping")
        hits+=sum(defect)>0
        for m in range(4,12):
            q=K(m,p,r,s,3)
            if q:ck(p>=min(m-3,F(3,2)),"triangular projection at exact histogram shell")
            resp[m,raw]+=q*w
    for (p,r,s,H),w in A.items():
        if H:
            for m in range(4,12):plain[m,H]+=K(m,p,r,s,3)*w
    ck({k:v for k,v in collapsed.items() if v}==A and resp==plain,"exact collapse before and after reflected response")
    ck(not any(row.values()) and not any(col.values()) and hits>0,"separate margins")
    return [len(C),len(row)+len(col),len(resp),int(hits),cc]

def count_types():
    n=0
    for L in range(1,17):
        for d in range(1,180):
            b,r=calendar(d,L);ns=2**len(b)
            ck(ns**L<=2**(L+d) and sum(b)+r==d,"ordered calendar entropy not an arbitrary time bitstring")
            n+=1
    return n

def native():
    import numpy as np
    from scipy.linalg import expm
    out=[]
    def e(x):return np.exp(2j*np.pi*x)
    x,y=np.meshgrid(np.arange(41)/41,np.arange(41)/41,indexing='ij')
    r=lambda z:(1-np.cos(14*np.pi*z))*(1+np.cos(2*np.pi*z));alpha=(-3+4j)/5
    g=np.cos(14*np.pi*x)+r(x)/10+r(x)*np.sin(2*np.pi*x)/100+r(x+.5)*np.real(e(y)*alpha.conjugate())/100-1/10;cf=np.fft.fft2(g)/41**2
    for n in (41,61):
        i,j=np.indices((n,n));T=e((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n)/n)/np.sqrt(n)
        k0=np.arange(n);gen=np.zeros((n,n),dtype=complex)
        for k,l in product(range(-9,10),range(-1,2)):gen[k0,(k0+l)%n]+=cf[k%41,l%41]*e(k*(k0+l/2)/n)
        ck(np.linalg.norm(gen-gen.conj().T)<1e-10,"ordinary signed physical Hermitian quantization")
        vv=[np.clip(4*(.32-np.abs(k0/n-p)),0,1) for p in (.27,.68)]
        for tau in (1e-80,1e-3):
            U=expm(1j*n*tau*gen)@T;F0=np.eye(n,dtype=complex);d=10;p=[e((t%3-1)*k0/n) for t in range(d)]
            us=[a[:,None]*U for a in p]
            def pr(li):
                A=F0
                for el in li:A=el@A
                return A
            bs,_=calendar(d,2);tt=1;Rs=[];Us=[]
            for b in bs:
                rr=np.zeros_like(U);u=pr(us[tt:tt+b]);Us.append(u)
                lo=[v for v in product((0,1),repeat=b) if sum(v)<=2*b//5]
                for sel in ((0,),(1,),(0,1)):
                    sign=(-1)**(len(sel)+1)
                    for w in product(lo,repeat=len(sel)):
                        word=[]
                        for h in range(b):
                            v=np.ones(n)
                            for c,bit in zip(sel,w):v*=vv[c] if bit[h] else 1-vv[c]
                            word.append(v[:,None]*us[tt+h])
                        rr+=sign*pr(word)
                Rs.append(rr);tt+=b
            QT=[]
            for S in subsets(len(bs)):QT.append(pr([us[0]]+[rr if mem(S,i) else u-rr for i,(u,rr) in enumerate(zip(Us,Rs))]))
            err=np.linalg.norm(sum(QT)-pr(us))
            ck(err<1e-9 and abs(sum(np.trace(z) for z in QT)-np.trace(pr(us)))<1e-9,"actual chronological calendar reconstruction with reserved digit")
            out.append({"N":n,"tau":tau,"complete_patterns":len(QT),"finite_native_norm_error":round(float(err),14)})
    return out
if __name__=="__main__":
 print(json.dumps({"proof_sha256":SHA,"noncommuting_patterns_supersets_order_controls":ordered(),"double_cover_colourings_intervals_four_used":covers(),"repeat_holder_jensen_ordered_moments":central(),"ordered_histogram_coeffs_margins_responses_defective_common":calendar_histograms(),"exact_entropy_cases":count_types(),"native_guiding_calendar_resolution":native(),"scope":"finite kernels and literal guiding stress; not FUP or a value of the surviving interaction","status":"PASS"},sort_keys=True))

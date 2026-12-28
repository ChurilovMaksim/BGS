#!/usr/bin/env python3
"""Independent source-addressed finite guards for a1ee16f7 and d6c16392."""
import os,sys
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from decimal import Decimal as D, localcontext, ROUND_CEILING
from itertools import product
from math import pi
import json
import numpy as np
from scipy.linalg import expm
def ck(v,m):
    if not v:raise RuntimeError(m)
B=((3,2),(4,3));I=((1,0),(0,1))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
def mv(a,v):return tuple(sum(a[i][j]*v[j] for j in (0,1)) for i in (0,1))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def adj(a):return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def minus(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in (0,1)) for i in (0,1))
def pw(t):
    b=B if t>=0 else adj(B);t=abs(t);r=I
    while t:
        if t&1:r=mm(r,b)
        b=mm(b,b);t//=2
    return r
def key(m,l):
    a=minus(pw(m),I);d=det(a)
    return tuple((x*(1 if d>0 else -1))%abs(d) for x in mv(adj(a),l))
def exact_prefix():
    counts=[];total=0
    alph=list(product(range(-1,2),repeat=2))
    for dates,k,ms in [((0,8,13,18),1,(33,34)),((-5,3,11,16),2,(36,37)),((0,9,18,23),2,(39,40))]:
        j0=(dates[0]+dates[-1])//2
        for m in ms:
            seen=set();cyl={}
            for tup in product(alph,repeat=len(dates)):
                l=(0,0)
                for t,a in zip(dates,tup):l=add(l,mv(pw(t-j0+m//2),a))
                v=key(m,l)
                ck(v not in seen,"exact finite nonconstant-gap injection")
                seen.add(v);cyl.setdefault(tup[k:],set()).add(v)
            ck(all(len(v)==len(alph)**k for v in cyl.values()) and len(cyl)==len(alph)**(len(dates)-k),"conditional prefix size")
            ck(sum(len(v) for v in cyl.values())==len(seen) and (0,0) in seen,"disjoint exhaust, origin")
            counts.append(dict(m=m,k=k,cylinders=len(cyl),size=len(alph)**k,words=len(seen)))
            total+=len(seen)
    return counts,total
def budget(kind):
    res=[]
    with localcontext() as ctx:
        ctx.prec=180
        lam=D(3)+D(2)*D(2).sqrt();H=lam.ln();K=D(1)+D("1e-62")
        for n in (16,64,256,1024):
          N=41**n;lnN=D(N).ln();ln2N=(2*D(N)).ln()
          for DD in (1,3,8):
            D0=DD+4 if kind=="prefix" else DD
            # Integer b_* is a finite dummy fixed inflation for the arithmetic guard only.
            logR=K*lnN+(D(17).ln() if kind=="prefix" else ln2N.ln())
            gc=lambda x:int(x.to_integral_value(rounding=ROUND_CEILING))
            g=gc((2*logR+(D(10) if kind=="prefix" else D(D0+5))*ln2N.ln())/H+12)
            G=gc((2*logR+(2*D0+10)*ln2N)/H+16)
            if kind=="prefix":
                k=gc(D(D0+2)*lnN/D(8).ln())
                gs=gc((2*logR+(2*D0+10)*ln2N)/H+12)
            else:k=0;gs=g
            for m in (N+1,(3*N)//2):
                s=1+(m-G-k*(gs-g))//g
                ck(s>k and (s-1)*g+k*(gs-g)<=m-G<s*g+k*(gs-g),"maximal nonconstant-gap integer budget")
                # Logs only; exact giant cardinal itself is not formed.
                ratio=D(s)*2*(logR+D(2).ln())/(H*D(m))
                ck(D(0)<ratio<D("1.00001"),"almost-full logarithmic count inside full grid")
                loss=(D(1)-ratio)*lnN/lnN.ln()
                res.append(dict(n=n,D=DD,m_parity=m%2,fraction=float(ratio),scaled_entropy_deficit=float(loss)))
    return res
def unitary(n,a,b):
    x=np.arange(n);M=np.zeros((n,n),complex);M[x,(x+a)%n]=np.exp(2j*pi*b*x/n);return M
def ch(U):return np.kron(U.conj(),U)
def prefix_channel():
    n=3;d=n*n;v=np.eye(n).reshape(d,order="F")/np.sqrt(n);Pi=np.outer(v,v.conj())
    A=[unitary(n,a,b) for a,b in product(range(n),repeat=2)]
    H=np.array([[.4,.1+.2j,0],[.1-.2j,-.2,.15],[0,.15,.1]],complex);H/=max(1,np.linalg.norm(H,2))
    data=[];tot=0
    for k in (1,2):
     for suf in range(5):
      for eps in (0.,.012):
        # fixed suffix is a deliberately different unitary for each independently fixed suffix.
        Y=expm(1j*.37*(1+suf)*H)@A[(2*suf)%9]
        out=np.zeros((d,d),complex);G=np.zeros((d,d),complex)
        for tup in product(range(9),repeat=k):
            P=Y.copy()
            for i in reversed(range(k)):
                later=suf+sum((j+2)*tup[j] for j in range(i+1,k))
                # perturbation genuinely sees suffix and later free labels; never earlier labels.
                P=expm(1j*eps*np.sin(1.7*tup[i]+.9*later)*H)@A[tup[i]]@P
            out+=ch(P)/9**k
            traces=np.asarray([np.trace(w@P) for w in A])
            G+=np.outer(traces,traces.conj())/9**k
        delta=np.linalg.norm(out-Pi,2);gram=np.linalg.norm(G-np.eye(d),2)
        ck(delta<=2*k*eps+1e-11 and gram<=n*n*delta+1e-11,"prefix conditional channel and Gram amplification")
        # A nontrivial independent bilinear normalized-HS test (including offdiagonal).
        aa=np.array([complex(i%3,(i*7+suf)%5) for i in range(d)])/8
        bb=np.array([complex((i+suf)%4,-(2*i+1)%3) for i in range(d)])/7
        ck(abs(aa@G@bb.conj()-aa@bb.conj())<=gram*np.linalg.norm(aa)*np.linalg.norm(bb)+1e-11,"conditional bilinear Gram")
        tot+=9**k
        data.append(dict(k=k,suffix=suf,epsilon=eps,words=9**k,channel=delta,gram=gram))
    # If suffix were allowed to depend on the earlier variable, even exact Weyl mean fails.
    wrong=sum(ch(w@w.conj().T) for w in A)/9
    ck(np.linalg.norm(wrong-Pi,2)>.99,"false suffix-independence negative control")
    return data,tot

# Exact compatible group enumeration by generator BFS in the integer denominator representation.
def grid(m):
    a=minus(pw(m),I);d=abs(det(a));cols=[key(m,(1,0)),key(m,(0,1))]
    todo=[(0,0)];seen={(0,0)};j=0
    while j<len(todo):
        z=todo[j];j+=1
        for c in cols:
            v=tuple((x+y)%d for x,y in zip(z,c))
            if v not in seen:seen.add(v);todo.append(v)
    ck(len(seen)==d,"complete actual compatible group")
    return d,todo
def sharp_geometry():
    cases=[];candidates=0
    for m in (4,5):
        d,G=grid(m);j=m//2;R=2
        a=minus(pw(m),I);rmat=mm(a,pw(-j));rmat=tuple(tuple(-x for x in row) for row in rmat)
        ck(abs(det(rmat))==d,"balanced map absolute determinant")
        # Choose a seam-near chart centre from actual group; nontrivial signed reroots.
        eta=max(G,key=lambda z:z[0])
        for t in (-3,0,2):
            eta2=tuple(x%d for x in mv(pw(j-t),eta))
            direct=set()
            for k in product(range(-R,R+1),repeat=2):
                vv=key(m,mv(pw(j),tuple(-x for x in k)))
                direct.add(tuple((x+y)%d for x,y in zip(eta2,vv)))
            # Independent chart membership for entire true finite grid:
            # subtract translated chart centre, try all representatives within one period.
            selected=set()
            for z in G:
             for shifts in product((-1,0,1),repeat=2):
                diff=tuple(z[i]-eta2[i]+d*shifts[i] for i in (0,1))
                num=mv(rmat,diff);candidates+=1
                if all(x%d==0 and abs(x//d)<=R for x in num):
                    selected.add(z);break
            ck(selected==direct and len(selected)==(2*R+1)**2,"translated exact sharp parallelogram membership")
            # Sharp area vs counting mass ratio (no replacement with product-compatible grid).
            area=F((2*R)**2,d);mass=F(len(selected),d)
            ck(mass/area==F((2*R+1)**2,(2*R)**2),"exact boundary cardinality correction")
            cases.append(dict(m=m,signed_date=t,Dm=d,selected=len(selected)))
    return cases,candidates
def tilt_guard():
    # Conditional laws deliberately include a zero-moment slice and unequal moment masses.
    arr=[[F(0)]*4,[F(1,10),F(2,10),F(1,10),F(1,10)],[F(8,10),F(3,10),F(2,10),F(7,10)]]
    rows=[]
    for r in (1,2,3,5):
        Mr=[sum(x**(2*r) for x in a)/len(a) for a in arr];Mr1=[sum(x**(2*r+2) for x in a)/len(a) for a in arr]
        cap=max(v/u for u,v in zip(Mr,Mr1) if u)
        ck(sum(Mr1)<=cap*sum(Mr),"relative adjacent moment integration")
        high=[sum(x**(2*r) for x in a if x>=F(1,2))/len(a) for a in arr]
        c=max(v/u for u,v in zip(Mr,high) if u)
        true=sum(high)/sum(Mr);naive=sum(v/u for u,v in zip(Mr,high) if u)/2
        ck(true<=c and true!=naive,"tilted unnormalized linear comparison vs incorrect ratio average")
        rows.append(dict(r=r,true_tilt=float(true),incorrect_unweighted_conditional_tilt=float(naive)))
    return rows
def main(which):
    if which=="prefix":
        cases,n=exact_prefix();c,y=prefix_channel()
        return dict(status="PASS",source_sha256="a1ee16f7e2a623c550066cbdd981fbe6b9aea5d0fb47f66e7ffc9780013d0860",exact_prefix_words=n,exact_cylinders=cases,budget=budget("prefix"),conditional_channel_words=y,channel_controls=c,scope="exact coding/cylinder counts; finite abstract actual-order conditional channel with suffix dependence; not high-r conclusion")
    if which=="ladder":
        a,b=sharp_geometry()
        return dict(status="PASS",source_sha256="d6c163927f9e69a914b082784ab7945402fdd352441e50ac10545191d7ca69a3",geometry_cases=a,exact_membership_candidates=b,budget=budget("ladder"),tilt_controls=tilt_guard(),scope="exact finite compatible parallelogram membership & normalization, arithmetic guard and relative/tilted conditional averaging; no actual large-N scalar evaluation from finite stress")
    raise SystemExit("Choose prefix or ladder")
if __name__=="__main__":
    if len(sys.argv)==1:
        result={"prefix":main("prefix"),"ladder":main("ladder")}
    elif len(sys.argv)==2 and sys.argv[1] in ("prefix","ladder"):
        result=main(sys.argv[1])
    else:
        raise SystemExit("Expected no args, prefix, or ladder")
    print(json.dumps(result,sort_keys=True,indent=2))

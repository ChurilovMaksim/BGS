"""Finite exact path identities, full calendar Parseval and mixed seam checks.

These small synthetic unitaries test algebraic kernels, not native limits.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import gcd, pi
import numpy as np

O=(1,0); Z=(0,0)


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def cj(x): return x[0],-x[1]


def total(xs):
    a=Z
    for b in xs:a=add(a,b)
    return a


def mm(a,b):
    return [[total(mul(x,y) for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]


def power(a,m):
    r=[[ (int(i==j),0) for j in range(len(a))] for i in range(len(a))]
    for _ in range(m):r=mm(r,a)
    return r


def num_unit(n):
    v=[(i+2)*(-1 if i%2 else 1) for i in range(n)]
    den=sum(x*x for x in v)
    phases=[(1,0),(0,1),(-1,0),(0,-1)]
    H=[[mul(phases[i%4],(den*int(i==j)-2*v[i]*v[j],0)) for j in range(n)]
       for i in range(n)]
    adj=[[cj(z) for z in col] for col in zip(*H)]
    assert mm(H,adj)==[[(den**2*int(i==j),0) for j in range(n)] for i in range(n)]
    return H,den


def exact_closed_path(a,p):
    val=O
    for i,j in zip(p,(*p[1:],p[0])): val=mul(val,a[i][j])
    return val


def pairblock(a,c,d):
    n=len(a)
    return [[mul(a[i][j],cj(a[(i-c)%n][(j-d)%n]))
             for j in range(n)] for i in range(n)]


def exact_calendar_trace(a,d):
    n=len(a)
    r=[[ (int(i==j),0) for j in range(n)] for i in range(n)]
    for w,v in zip(d,(*d[1:],d[0])):
        r=mm(r,pairblock(a,(-w)%n,(-v)%n))
    return total(r[i][i] for i in range(n))


def one_body():
    checked=nonreal=0
    for n,m in ((3,2),(3,3),(5,2),(5,3)):
        u,den=num_unit(n)
        paths=list(product(range(n),repeat=m))
        f={p:exact_closed_path(u,p) for p in paths}
        C={}
        for d in paths:
            val=total(mul(a,cj(f[tuple((x+y)%n for x,y in zip(p,d))]))
                      for p,a in f.items())
            assert val==exact_calendar_trace(u,d)
            C[d]=val
            nonreal+=val[1]!=0
            checked+=1
        tr=total(power(u,m)[i][i] for i in range(n))
        assert total(f.values())==tr
        assert total(C.values())==mul(tr,cj(tr))
        assert C[(0,)*m]==total(mul(v,cj(v)) for v in f.values())
        for d,c in C.items():assert C[tuple((-x)%n for x in d)]==cj(c)
        # Exact Gaussian-integer C versus independent DFT/marked products.
        fi=np.array([complex(*f[p])/den**m for p in paths]).reshape((n,)*m)
        cc=np.array([complex(*C[p])/den**(2*m) for p in paths]).reshape((n,)*m)
        mat=np.array([[complex(*z)/den for z in row] for row in u])
        four=np.fft.fftn(fi)
        marked=[]
        for v in paths:
            Y=np.eye(n,dtype=complex)
            for x in v:
                Y=Y@(np.exp(-2j*pi*x*np.arange(n)/n)[:,None]*mat)
            val=np.trace(Y)
            assert abs(val-four[v])<2e-12
            marked.append(abs(val)**4)
        assert abs(np.sum(abs(cc)**2)-np.mean(marked))<2e-11
    assert checked==186 and nonreal>5
    return checked,nonreal


def full_weyl():
    n=3
    labels=list(product(range(n),repeat=2))
    arr,den=num_unit(n)
    u=np.array([[complex(*z)/den for z in row] for row in arr])
    E=[np.roll(np.eye(n),q,axis=0)@np.diag(np.exp(2j*pi*p*np.arange(n)/n))
       for p,q in labels]
    Q=np.array([[np.trace(a.conj().T@u@b@u.conj().T)/n for b in E] for a in E])
    assert np.max(abs(Q.conj().T@Q-np.eye(n*n)))<1e-12
    QQ=np.kron(Q,Q)
    idx={}
    for c in labels:
        idx[c]=[i*n*n+j for i,a in enumerate(labels) for j,b in enumerate(labels)
                if tuple((x+y)%n for x,y in zip(a,b))==c]
    # Weyl phases arbitrary; antiunitary conjugation may add scalar signs,
    # but every closed product phase telescopes.
    count=0;worst=0.
    m=3
    paths=list(product(range(n*n),repeat=m))
    f=np.array([np.prod([Q[i,j] for i,j in zip(p,(*p[1:],p[0]))]) for p in paths])
    mat=f.reshape((n,n)*m)
    for d in product(labels,repeat=m):
        shifted=np.roll(mat,tuple(-v for x in d for v in x),axis=tuple(range(2*m)))
        a0=np.sum(mat*shifted.conj())
        ranks=[idx[tuple((-v)%n for v in c)] for c in d]
        out=np.eye(n*n,dtype=complex)
        for i,j in zip(ranks,(*ranks[1:],ranks[0])):
            out=out@QQ[np.ix_(i,j)]
        err=abs(a0-np.trace(out))
        assert err<1e-11
        worst=max(worst,err)
        count+=1
    return count,worst


def mixed_seam():
    n=3
    labels=list(product(range(n),repeat=2))
    arr,den=num_unit(n)
    u=np.array([[complex(*z)/den for z in row] for row in arr])
    E=[np.roll(np.eye(n),q,axis=0)@np.diag(np.exp(2j*pi*p*np.arange(n)/n))
       for p,q in labels]
    Q=np.array([[np.trace(a.conj().T@u@b@u.conj().T)/n for b in E] for a in E])
    QQ=np.kron(Q,Q)
    swap=np.array([j*n*n+i for i,j in product(range(n*n),repeat=2)])
    index={c:[i*n*n+j for i,a in enumerate(labels) for j,b in enumerate(labels)
              if tuple((x-y)%n for x,y in zip(b,a))==c] for c in labels}
    def trace_seam(cal):
        ids=[index[c] for c in cal]
        z=QQ[np.ix_(ids[1],ids[0])]
        for j in range(1,len(ids)-1):z=QQ[np.ix_(ids[j+1],ids[j])]@z
        last={v:k for k,v in enumerate(ids[-1])}
        return sum(z[last[swap[v]],k] for k,v in enumerate(ids[0]) if swap[v] in last)
    choices=((0,0),(1,0),(2,0))
    tests=0
    for cal in product(choices,repeat=3):
        value=trace_seam(cal)
        if cal[-1]!=tuple((-v)%n for v in cal[0]):
            assert abs(value)==0
        tests+=1
    # Compare broad projection with complete exact-calendar expansion.
    broad=sorted(set(x for c in choices for x in index[c]))
    block=QQ[np.ix_(broad,broad)]
    B=block@block
    bmap={v:k for k,v in enumerate(broad)}
    direct=sum(B[bmap[swap[v]],k] for k,v in enumerate(broad) if swap[v] in bmap)
    summed=sum(trace_seam(cal) for cal in product(choices,repeat=3))
    assert abs(direct-summed)<1e-10
    return tests


if __name__=="__main__":
    print("Exact rational single-body signed autocorrelations; nonreal witnesses:",one_body())
    print("Full two-dimensional Weyl history tensor autocorrelations:",full_weyl())
    print("Mixed-sign exact character calendars and broad swap seam expansion:",mixed_seam())

"""Finite integer-only replay of interleaved two-swap winding and Bezout.

No floating-point shadowing: inputs and shadows are exact periodic bare roots.
Run python3 replay_interleaved_winding.py, standard library only.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from functools import lru_cache
from itertools import product
from math import gcd

I=(1,0,0,1)
L=(3,-4,-2,3)
LI=(3,4,2,3)
O=(0,0,0,0)
E=(1,0)
F=(0,1)

def add(A,B):return tuple(x+y for x,y in zip(A,B))
def sub(A,B):return tuple(x-y for x,y in zip(A,B))
def sc(k,A):return tuple(k*x for x in A)
def dv(A,k):
    assert all(x%k==0 for x in A)
    return tuple(x//k for x in A)
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mv(A,v):
    a,b,c,d=A;x,y=v
    return (a*x+b*y,c*x+d*y)
def tr(A):a,b,c,d=A;return(a,c,b,d)
def det(A):a,b,c,d=A;return a*d-b*c
def adj(A):a,b,c,d=A;return(d,-b,-c,a)
def mod(v,k):return tuple(x%k for x in v)
def cen(v,k):return tuple((x+k//2)%k-k//2 for x in v)
def norm(v):return max(map(abs,v))

@lru_cache(None)
def power(n):
    if n==0:return I
    if n==1:return L
    if n==-1:return LI
    h=power(n//2)
    return mm(mm(h,h),L) if n%2 else mm(h,h)
def ret(n):return sub(power(n),I)

@lru_cache(None)
def data(a,b,c):
    p,q=a+b,b+c
    g=gcd(p,q)
    D=ret(g)
    P=dv(mm(adj(D),ret(p)),det(D))
    Q=dv(mm(mm(adj(D),power(a)),ret(q)),det(D))
    # Integer polynomial Bezout by subtraction on exponents.
    i,j=p,q
    u,v,s,t=I,O,O,I
    while i!=j:
        if i<j:i,j,u,v,s,t=j,i,s,t,u,v
        i-=j
        u,v=sub(u,mm(power(i),s)),sub(v,mm(power(i),t))
    assert i==g
    U,V=u,mm(v,power(-a))
    assert add(mm(U,P),mm(V,Q))==I
    assert all(mm(A,B)==mm(B,A) for A in (P,Q,U,V) for B in (P,Q,U,V))
    assert mm(P,D)==ret(p) and mm(Q,D)==mm(power(a),ret(q))
    return p,q,g,D,P,Q,U,V

def centered_root(x,k,m,T):
    # Approximate target x/k at middle time T//2 on a balanced periodic lattice.
    h=T//2
    J=mm(ret(m),power(-(m//2)))
    y=mv(J,mv(power(h),x))
    n=tuple((z+k//2)//k for z in y)
    M=-det(J)
    assert M>0
    return mod(sc(-1,mv(power(-h),mv(adj(J),n))),M),M

def seed(a,b,c,d,j):
    # Select h=0 and two nonzero h. Least-norm rational real lifts solve
    # Qv-Pw=h. A small periodic-label perturbation avoids testing just X=0.
    p,q,g,D,P,Q,U,V=data(a,b,c)
    T=a+b+c;m=T+d
    h=mv(power((T-g)//2),((0,0),E,F)[j])
    G=add(mm(Q,tr(Q)),mm(P,tr(P)))
    y=mv(adj(G),h)
    v=mv(tr(Q),y);w=sc(-1,mv(tr(P),y))
    assert sub(mv(Q,v),mv(P,w))==sc(det(G),h)
    t=add(mv(U,v),mv(V,w))
    x=mv(adj(D),t); k=det(D)*det(G)
    if k<0:x,k=sc(-1,x),-k
    # L^(-T//2) is applied to an extremely small centered displacement.
    R=power((T+1)//2)
    scale=8192*(R[0]+R[3])
    x=add(sc(scale,x),sc(k,mv(power(-(T//2)),(1,-1))))
    return centered_root(x,k*scale,m,T)

def check(a,b,c,d,j):
    p,q,g,D,P,Q,U,V=data(a,b,c)
    T=a+b+c;m=T+d
    X,M=seed(a,b,c,d,j)
    assert mod(mv(ret(m),X),M)==(0,0)
    v=cen(mv(ret(p),X),M)
    w=cen(mv(mm(power(a),ret(q)),X),M)
    if 128*max(norm(v),norm(w))>M:
        return None   # Outside our certified small-lift window.
    h=dv(sub(mv(Q,v),mv(P,w)),M)
    t=add(mv(U,v),mv(V,w))
    assert mod(sub(t,mv(D,X)),M)==(0,0)
    assert add(mv(P,t),sc(M,mv(V,h)))==v
    assert sub(mv(Q,t),sc(M,mv(U,h)))==w

    # Build the actual reordered orbit from the four arcs, not from h.
    xs=[X]
    for _ in range(m-1):xs.append(mod(mv(L,xs[-1]),M))
    word=xs[p:T]+xs[a:p]+xs[:a]+xs[T:]
    jumps=[cen(sub(word[(i+1)%m],mv(L,word[i])),M) for i in range(m)]
    expected=[(0,0)]*m
    for i,bump in [(c,sc(-1,w)),(q,sc(-1,v)),(T,w),(m,v)]:
        expected[i-1]=bump
    assert jumps==expected
    acc=(0,0)
    for bump in jumps:acc=add(mv(L,acc),bump)
    e0=dv(mv(adj(ret(m)),acc),det(ret(m)))
    Y=mod(add(word[0],e0),M)
    assert mod(mv(ret(m),Y),M)==(0,0)
    y,e=Y,e0
    for z,bump in zip(word,jumps):
        assert 32*norm(e)<=M
        assert mod(add(z,e),M)==y
        e=sub(mv(L,e),bump);y=mod(mv(L,y),M)
    assert (y,e)==(Y,e0)
    assert mv(ret(m),add(v,e0))==sc(M,mv(mm(power(m-T),D),h))
    assert (h==(0,0))==(X==Y)
    if h!=(0,0):
        assert abs(2*h[1]**2-h[0]**2)>=1
        J=power(T-g)
        assert 72*(J[0]+J[3])*max(norm(v),norm(w))**2>=M*M
    return (int(h!=(0,0)), int(X!=Y and Y in xs), int(X!=(0,0)), int(v!=(0,0) and w!=(0,0)))

def schedules():
    # Exhaustive compositions to m=20, even when the last gap is not largest.
    for m in range(4,21):
        for a in range(1,m-2):
            for b in range(1,m-a-1):
                for c in range(1,m-a-b):
                    yield a,b,c,m-a-b-c
    # Every pattern of short / longer first three links, with large closing gap.
    for a,b,c in product(range(1,11),repeat=3):
        for d in (19,67):
            yield a,b,c,d
    for a,b,c in product((1,2,7,23,87),repeat=3):
        for d in (17,129):
            yield a,b,c,d
    for z in [(1,1,257,300),(301,1,1,302),(1,313,1,314),
              (104,105,104,311),(1,257,257,261),(101,103,107,109)]:
        yield z

def main():
    attempts=tested=skipped=nonzero=rotations=nontrivial=both=0
    types=set();equal=[0,0];distinct=[0,0]
    for a,b,c,d in schedules():
        for j in range(3):
            attempts+=1
            r=check(a,b,c,d,j)
            if r is None:skipped+=1; continue
            nz,rot,nt,bb=r
            tested+=1
            nonzero+=nz;rotations+=rot;nontrivial+=nt;both+=bb
            (equal if a==c else distinct)[nz]+=1
            types.add((tuple(int(x>4) for x in (a,b,c)),nz))
    assert tested+skipped==attempts and len(types)==16
    assert min(equal+distinct)>0
    print('attempts',attempts,'outside_cutoff',skipped,'tested',tested)
    print('h_zero',tested-nonzero,'h_nonzero',nonzero,'nonaligned_rotations',rotations)
    print('equal_lags',equal,'distinct_lags',distinct)
    print('nonzero_source',nontrivial,'both_jumps_nonzero',both,'short_long_patterns_x_status',len(types))

if __name__=='__main__':main()

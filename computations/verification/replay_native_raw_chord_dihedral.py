"""Exact replay of raw_dihedral_second_moment.

Use a 3x3 asymmetric Q(zeta_3) comparison for fold and signed union checks.
The literal asymptotic gap enters the analysis separately.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import gcd
from itertools import product




# Pairs (a,b) represent a+b*w, w^2=-1-w.
zero = (0,0)
one = (1,0)
def plus(A,B):
    return A[0]+B[0], A[1]+B[1]
def times(A,B):
    a,b = A
    c,d = B
    return (a*c-b*d, b*c+a*d-b*d)
def scale(A,k):
    return (k*A[0],k*A[1])
def star(A):
    return (A[0]-A[1],-A[1])
def mag2(A):
    a,b = A
    return a*a-a*b+b*b
def total(seq):
    a = b = 0
    for c,d in seq:
        a += c
        b += d
    return a,b
def root(k):
    return (one,(0,1),(-1,-1))[k%3]


I = range(3)
G = tuple(product(I, repeat=2))
def sub(a,b):
    return ((a[0]-b[0])%3,(a[1]-b[1])%3)
def bracket(k,l):
    return k[1]*l[0]-k[0]*l[1]



D=G[1:]
axes=((1,0),(0,1))
def add(a,b):return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def mv(M,s):return tuple((u*s[0]+v*s[1])%3 for u,v in M)
def nat(M):
    (a,b),(c,d)=M
    det=a*d-b*c
    assert det%3
    return tuple(tuple(det*x%3 for x in row) for row in M)
GL=tuple((r,s) for r,s in product(G,repeat=2) if bracket(r,s)%3)
AFF=tuple((M,b) for M,b in product(GL,G))
def aff(f,s):return add(mv(f[0],s),f[1])


def comparison():
    # K=H(v) diag(1,w,w) H(u), H(a) the reflection in a^perp.
    v=(1,2,3)
    u=(1,1,4)
    H={(i,j):total(scale(root(int(k!=0)),
                   (7*int(i==k)-v[i]*v[k])*(9*int(k==j)-u[k]*u[j]))
                   for k in I) for i,j in product(I,repeat=2)}
    for i,j in product(I,repeat=2):
        assert total(times(H[i,k],star(H[j,k])) for k in I)==(63**2*int(i==j),0)
    Q={}
    for r,s in product(G,repeat=2):
        q,p=r
        a,b=s
        Q[r,s]=total(times(root(a*(j+2*b)-q*(i+2*p)),
                     times(H[i,j],star(H[(i+p)%3,(j+b)%3])))
                     for i,j in product(I,repeat=2))
    d=3*63**2
    for r,s in product(G,repeat=2):
        assert total(times(Q[r,k],star(Q[s,k])) for k in G)==(d**2*int(r==s),0)
    assert min(mag2(Q[r,s]) for r,s in product(D,repeat=2))
    return d,Q



def perm(m):
    return [tuple((a+e*i)%m for i in range(m))
            for e,a in product((1,-1),range(m)) if (e,a)!=(1,0)]
def neg(r):return sub(zero,r)
def weight(u,Q):
    z=one
    for i,x in enumerate(u):z=times(z,Q[u[(i+1)%len(u)],x])
    return z


def reflected(u,Q):
    m=len(u)
    # Reflection i -> -i. Paired vertices are (u_i,-u_-i),
    # 1 <= i <= d. The two seam factors involve the unpaired
    # fixed point 0 and, for even m, the fixed point m/2.
    d=(m-1)//2
    z=times(Q[u[1],u[0]],Q[u[0],u[-1]])
    if m%2==0:
        z=times(z,times(Q[u[d+1],u[d]],Q[u[-d],u[d+1]]))
    else:
        z=times(z,Q[u[-d],u[d]])
    for i in range(1,d):
        z=times(z,times(Q[u[i+1],u[i]],
                        star(Q[neg(u[-i]),neg(u[-i-1])])))
    return z


def second(d,Q):
    B=((3,2),(4,3))
    Q={(r,s):Q[r,mv(B,s)] for r,s in product(D,repeat=2)}
    assert all(Q[neg(r),neg(s)]==star(Q[r,s]) for r,s in product(D,repeat=2))
    by_pair={(r,s):sum(1<<i for i,f in enumerate(AFF) if aff(f,r)==s)
             for r,s in product(D,repeat=2)}
    full=(1<<len(AFF))-1
    n=0
    for m in range(3,6):
        P=perm(m)
        signed=zero
        multi=zero
        seen=0
        anti=0
        for u in product(D,repeat=m):
            n+=1
            w=weight(u,Q)
            assert reflected(u,Q)==w
            if m%2==0:
                h=m//2
                z=one
                # Half-turn terminal continuation uses the negative swap.
                for j in range(h):
                    x,y=u[j],neg(u[h+j])
                    xp,yp=(u[j+1],neg(u[h+j+1])) if j+1<h else (u[h],neg(u[0]))
                    z=times(z,times(Q[xp,x],star(Q[yp,y])))
                assert z==w
                # Edge reflection i -> -1-i, no fixed sites.
                z=times(Q[u[0],u[-1]],Q[u[h],u[h-1]])
                for j in range(h-1):
                    z=times(z,times(Q[u[j+1],u[j]],
                          star(Q[neg(u[-j-1]),neg(u[-j-2])])))
                assert z==w
                if all(u[j+h]==neg(u[j]) for j in range(h)):
                    assert w[1]==0
                    anti+=w[0]
            nm=0
            for p in P:
                mask=full
                for i,k in enumerate(p):mask &= by_pair[u[i],u[k]]
                nm+=mask.bit_count()
            if nm:
                signed=plus(signed,w)
                multi=plus(multi,scale(w,nm))
                seen+=1
        assert signed[1]==0 and multi[1]==0 and multi!=signed
        if m%2==0:
            assert anti==sum(mag2(Q[s,r])*mag2(Q[neg(r),s]) for r,s in product(D,repeat=2))
        print("m",m,"union",seen,"signed",F(signed[0],d**m))
    print("foldings and exact Boolean union over all 432 maps:",n,"nonzero words")


def forest(m,ps,es):
    # Track components first under the forced label links and then
    # under the selected steps. A chosen forest occurrence and its
    # partner are always distinct, including for time reflection.
    def join(c,i,j):
        if c[i]==c[j]:return False
        z=c[j]
        for k in range(m):
            if c[k]==z:c[k]=c[i]
        return True
    c=list(range(m))
    for p,e in zip(ps,es):
        for i,j in enumerate(p):
            if i!=e:join(c,i,j)
    v=len(set(c))
    k=sum(e!=-1 for e in es)
    assert v<= (m//3 if len(ps)==1 else m//4+1)+k
    p=ps[0]
    d=c[:]
    used=set()
    omit=0
    for i in range(m):
        j=(i+1)%m
        a,b=p[i],p[j]
        if (a+1)%m!=b:a,b=b,a
        assert (a+1)%m==b
        if es[0] in (i,j) or i==a:
            omit+=1
            continue
        assert {c[i],c[j]}=={c[a],c[b]}
        if join(d,i,j):
            assert i not in used and a not in used
            used.update((i,a))
    assert omit<=4
    assert len(set(d))<=1+omit
    assert len(used)==2*(v-len(set(d)))


def counts():
    n=0
    for m in range(3,13):
        P=perm(m)
        inv=[p for p in P if all(p[p[i]]==i for i in range(m))]
        E=range(-1,m)
        for p in P:
            if p in inv:continue
            assert gcd(m,p[0])<=m//3
            for x in E:
                forest(m,[p],[x]);n+=1
        for i,p in enumerate(inv):
            for q in inv[:i]:
                for x,y in product(E,repeat=2):
                    forest(m,[p,q],[x,y]);n+=1
    print("mandatory-link forest checks",n)


if __name__=="__main__":
    second(*comparison())
    counts()

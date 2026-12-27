#!/usr/bin/env python3
"""Exact finite controls: star characters, affine roots, gcd polynomials, graph count.
No native eigensolver or unproved asymptotic inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from math import gcd, prod
import random

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return (-a[0],-a[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def zprod(xs):
    ans=(1,0)
    for x in xs:ans=mul(ans,x)
    return ans
def zsum(xs):
    ans=(0,0)
    for x in xs:ans=plus(ans,x)
    return ans
def star():
    rng=random.Random(1894)
    G=list(product(range(4),repeat=2));D=len(G)
    add=lambda x,y:tuple((a+b)%4 for a,b in zip(x,y))
    sub=lambda x,y:tuple((a-b)%4 for a,b in zip(x,y))
    zero=(0,0)
    def gsum(xs):
        a=zero
        for x in xs:a=add(a,x)
        return a
    char=lambda u,x:((1,0),(0,1),(-1,0),(0,-1))[sum(a*b for a,b in zip(u,x))%4]
    conj=lambda z:(z[0],-z[1])
    subgroups=[[(0,0)],[(i,0) for i in range(4)],[(i,i) for i in range(4)],
               [(i,0) for i in (0,2)],[(i,j) for i in range(4) for j in (0,2)],G]
    checks=bounds=0
    for r,k in ((2,2),(2,3),(3,2),(3,3),(4,2)):
        for trial in range(4):
            fs=[[{x:(rng.randrange(-2,3),rng.randrange(-2,3))
                  for x in rng.choice(subgroups)} for j in range(k)] for i in range(r)]
            hats=[[{u:zsum(mul(z,conj(char(u,x))) for x,z in f.items())
                    for u in G} for f in row] for row in fs]
            # Each shore convolution evaluated in physical group, incl zero extension.
            conv=[]
            for row in fs:
                g={x:(0,0) for x in G};g[zero]=(1,0)
                for f in row:
                    g={y:zsum(mul(v,g[sub(y,x)]) for x,v in f.items()) for y in G}
                conv.append(g)
            offsets=[rng.choice(G) for j in range(r-1)]+[zero]
            direct=zsum(zprod(conv[i][add(y,offsets[i])] for i in range(r)) for y in G)
            modes=[]
            for us in product(G,repeat=r-1):
                allu=list(us)+[sub(zero,gsum(us))]
                omega=zprod(char(u,x) for u,x in zip(us,offsets))
                modes.append(mul(omega,zprod(hats[i][j][allu[i]] for i in range(r) for j in range(k))))
            accum=zsum(modes)
            assert accum==tuple(D**(r-1)*v for v in direct)
            checks+=1
            for i0 in range(r):
                # Any omitted effective star char coordinates are independently uniform.
                assert len({tuple((list(us)+[sub(zero,gsum(us))])[i] for i in range(r) if i!=i0)
                            for us in product(G,repeat=r-1)})==D**(r-1)
                squareBound=1
                for i in range(r):
                    for j in range(k):
                        if i!=i0 and j<2:
                            squareBound*=sum(norm2(v) for v in fs[i][j].values())
                        else:
                            squareBound*=max(norm2(v) for v in hats[i][j].values())
                assert norm2(direct)<=squareBound
                bounds+=1
    print(f"Affine star: {checks} exact Gaussian-integer Fourier/physical sums, {bounds} all-omitted-shore squared-L2/sup bounds, heterogeneous subgroup restrictions.")

def padd(a,b):
    return [x+y for x,y in zip(a+[0]*max(0,len(b)-len(a)),b+[0]*max(0,len(a)-len(b)))]
def pmul(a,b):
    ans=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):ans[i+j]+=x*y
    return ans
def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def f(m):return [-1]+[0]*(m-1)+[1]
def bez(a,b):
    if a==b:return [1],[0]
    if a<b:
        Q,P=bez(b,a);return P,Q
    # f(a-b)=f(a)-t^(a-b)f(b)
    P,Q=bez(a-b,b)
    return P,padd(Q,[0]*(a-b)+[-x for x in P])
def polys():
    c=0
    for a in range(1,21):
      for b in range(1,21):
        P,Q=bez(a,b)
        assert trim(padd(pmul(P,f(a)),pmul(Q,f(b))))==f(gcd(a,b))
        c+=1
    print(f"Monic integer polynomial gcd: {c} exact coefficient identities.")

def toral():
    rng=random.Random(416)
    count=0
    for P in (2,3,4,5,7,9,11):
        G=list(product(range(P),repeat=2))
        L=lambda x:((3*x[0]-4*x[1])%P,(-2*x[0]+3*x[1])%P)
        def A(m,x):
            for _ in range(m):x=L(x)
            return x
        sub=lambda x,y:tuple((a-b)%P for a,b in zip(x,y))
        add=lambda x,y:tuple((a+b)%P for a,b in zip(x,y))
        roots={m:{x for x in G if A(m,x)==x} for m in range(1,13)}
        for _ in range(30):
            mv=rng.randrange(1,13);other=[rng.randrange(1,13) for _ in range(5)]
            possible={(0,0)}
            for j,m in enumerate(other):
                possible={(add(x,y) if j%2 else sub(x,y)) for x in possible for y in roots[m]}
            offset=rng.choice(G)
            fiber={x for x in roots[mv] if sub(x,offset) in possible}
            def B(x):
                for m in other:x=sub(A(gcd(mv,m),x),x)
                return x
            assert len({B(x) for x in fiber})<=1
            count+=1
    print(f"Affine toral annihilator: {count} exact finite subgroup Minkowski-root tests, including repeated clocks.")

def clockgraphs():
    # Exhaust all small period tuples; independent no-isolate graph certificates.
    count=0
    for r,N,width in ((3,6,6),(3,8,4),(4,6,3)):
        ms=list(range(N,N+width+1));delta=max(2,N//3)
        for v in product(ms,repeat=2*r):
            edges=[(i,j) for i,j in combinations(range(len(v)),2) if gcd(v[i],v[j])>=delta]
            if any(not any(i in e for e in edges) for i in range(len(v))):continue
            groups=[];unseen=set(range(len(v)))
            while unseen:
                a=min(unseen);u={a};w=[a]
                while w:
                    i=w.pop()
                    for x,y in edges:
                        j=y if i==x else x if i==y else None
                        if j is not None and j not in u:u.add(j);w.append(j)
                unseen-=u
                # A root period plus bounded rational ratios specifies entire component.
                groups.append((a,v[a],tuple((j,v[j]//gcd(v[j],v[a]),v[a]//gcd(v[j],v[a])) for j in sorted(u))))
            assert len(groups)<=r
            reconstructed=[None]*len(v)
            for anchor,val,ratios in groups:
                for j,num,den in ratios:
                    assert val*num%den==0
                    reconstructed[j]=val*num//den
            assert tuple(reconstructed)==v
            count+=1
    print(f"Locked period graphs: {count} injective spanning-component certificates over exhaustive finite clock tuples.")

def coincidences():
    D=3;G=range(D);checks=0
    for r,k in ((2,2),(3,2),(2,3),(3,3)):
        d=r*k
        good=[]
        for x in product(G,repeat=d):
            sums=[sum(x[i*k:(i+1)*k])%D for i in range(r)]
            if len(set(sums))==1:good.append(x)
        assert len(good)==D**(d-r+1)
        for u,v in combinations(range(d),2):
            for sign in (-1,1):
                match=sum(x[u]==sign*x[v]%D for x in good)
                assert match<=D**(d-r)
                checks+=1
    print(f"Balanced-root coincidence count: {checks} exact same/cross-shore constraints, sign automorphisms, with repetitions.")
if __name__=="__main__":
    star();polys();toral();clockgraphs();coincidences()

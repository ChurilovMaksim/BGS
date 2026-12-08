#!/usr/bin/env python3
"""Exact finite replays of affine temporal constraints and both transfer orientations."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import gcd
from random import Random

P, N = 1009, 3
z, o = (0, 0), (1, 1)
L = tuple(product(range(N), repeat=2))


def scalar(x):
    return (x % P, x % P)


def add(a,b):
    return ((a[0]+b[0])%P, (a[1]+b[1])%P)


def mul(a,b):
    return (a[0]*b[0]%P, a[1]*b[1]%P)


def bar(a):
    return a[::-1]


omega = next(x for x in range(2,P) if pow(x,N,P)==1)
assert pow(omega,2,P)+omega+1==P
roots = tuple((pow(omega,j,P),pow(omega,(-j)%N,P)) for j in range(N))


def chi(t,b):
    return roots[(t[0]*b[1]-t[1]*b[0])%N]


def vadd(a,b):
    return ((a[0]+b[0])%N,(a[1]+b[1])%N)


def neg(a):
    return ((-a[0])%N,(-a[1])%N)


def Vmat(A,b):
    return ((A[0]*b[0]+A[1]*b[1])%N,(A[2]*b[0]+A[3]*b[1])%N)


def adjugate(A):
    a,b,c,d=A
    assert (a*d-b*c)%N!=0
    return (d,-b,-c,a)


def zeros(n):
    return (z,)*(n*n)


def eye(n):
    return tuple(o if i==j else z for i,j in product(range(n),repeat=2))


def adj(A,n):
    return tuple(bar(A[n*j+i]) for i,j in product(range(n),repeat=2))


def trans(A,n):
    return tuple(A[n*j+i] for i,j in product(range(n),repeat=2))


def mm(A,B,n):
    out=[z]*(n*n)
    for i in range(n):
        for j in range(n):
            a=A[i*n+j]
            if a!=z:
                for k in range(n):
                    if B[j*n+k]!=z:
                        out[i*n+k]=add(out[i*n+k],mul(a,B[j*n+k]))
    return tuple(out)


def trace(A,n):
    out=z
    for i in range(n):
        out=add(out,A[i*(n+1)])
    return out


def plus(A,B):
    return tuple(add(a,b) for a,b in zip(A,B))


def scale(a,A):
    return tuple(mul(a,x) for x in A)


def kron(A,B,n):
    return tuple(mul(A[i*n+j],B[s*n+t])
                 for i,s,j,t in product(range(n),repeat=4))


def chain(xs,n):
    out=eye(n)
    for A in xs:
        out=mm(out,A,n)
    return out


def Weyl(w):
    # W_(a,b) f(x) = e_N(b(x+a/2)) f(x+a).
    a,b=w
    return tuple(roots[(b*(i+a*pow(2,-1,N)))%N] if (i+a-j)%N==0 else z
                 for i,j in product(range(N),repeat=2))


def unitary_data():
    # c*conj(c)=1/3 in both cyclotomic embeddings (p does not divide 3).
    c=mul(add(roots[1],mul(scalar(-1),roots[2])), scalar(pow(N,-1,P)))
    M=tuple(mul(c,roots[(i*j)%N]) for i,j in product(range(N),repeat=2))
    def ratio_unit(a,b):
        return (a*pow(b,-1,P)%P,b*pow(a,-1,P)%P)
    diag1=(ratio_unit(2,9),ratio_unit(5,11),ratio_unit(3,10))
    diag2=(ratio_unit(8,3),ratio_unit(21,4),ratio_unit(15,13))
    K=tuple(mul(mul(diag1[i],M[i*N+j]),diag2[j])
            for i,j in product(range(N),repeat=2))
    assert mm(K,adj(K,N),N)==eye(N) and mm(M,adj(M,N),N)==eye(N)
    W={w:Weyl(w) for w in L}
    F={w:mm(W[w],M,N) for w in L}
    coeff={w:mul(scalar(pow(N,-1,P)),trace(mm(adj(W[w],N),K,N),N)) for w in L}
    K_again=zeros(N)
    for w in L:
        K_again=plus(K_again,scale(coeff[w],W[w]))
    assert K_again==K

    D,B={},{}
    U={j:mm(mm(mm(W[j],K,N),adj(W[j],N),N),M,N) for j in L}
    for b in L:
        d=rev=zeros(N*N)
        for x in L:
            y=vadd(x,neg(b))
            w=mul(coeff[x],bar(coeff[y]))
            d=plus(d,scale(w,kron(F[x],tuple(map(bar,F[y])),N)))
            rev=plus(rev,scale(w,kron(F[x],adj(F[y],N),N)))
        D[b]=d
        B[b]=rev
    # Ad(K) matrix and specified-offset transfer agree on every Weyl input.
    def weyl_coordinate(A,w):
        return mul(scalar(pow(N,-1,P)),trace(mm(adj(W[w],N),A,N),N))
    def arr(A,v):
        out=[]
        for i in range(N*N):
            p=z
            for j in range(N*N):
                p=add(p,mul(A[i*N*N+j],v[j]))
            out.append(p)
        return tuple(out)
    action={b:{} for b in L}
    for v in L:
        MW=chain((M,W[v],adj(M,N)),N)
        u=next(w for w in L if weyl_coordinate(MW,w)!=z)
        ph=weyl_coordinate(MW,u)
        assert scale(ph,W[u])==MW
        KW=chain((K,W[u],adj(K,N)),N)
        for b in L:
            out=vadd(u,b)
            val=weyl_coordinate(KW,out)
            entry=mul(ph,val)
            assert arr(D[b],W[v])==scale(entry,W[out])
            action[b][v]=(out,entry)
    for b in L:
        want=eye(N) if b==(0,0) else zeros(N)
        assert arr(D[b],eye(N))==want
        assert arr(trans(D[b],N*N),eye(N))==want
    for t in L:
        left=right=zeros(N*N)
        for b in L:
            left=plus(left,scale(chi(t,b),D[b]))
            right=plus(right,scale(chi(t,b),B[b]))
        assert left==kron(U[t],tuple(map(bar,U[t])),N)
        assert right==kron(U[t],adj(U[t],N),N)
    return D,B,U,F,coeff,action


def literal_orientation(D,B,F,coef):
    tests=distinct=nonreal=0
    rng=Random(601208)
    for m in (1,2,3):
        for _ in range(8):
            shifts=tuple(rng.choice(L) for _ in range(m))
            fwd=rev=z
            for x in product(L,repeat=m):
                y=tuple(vadd(a,neg(b)) for a,b in zip(x,shifts))
                weight=o
                for a,b in zip(x,y):
                    weight=mul(weight,mul(coef[a],bar(coef[b])))
                top=trace(chain((F[a] for a in x),N),N)
                fwd=add(fwd,mul(weight,mul(top,bar(trace(chain((F[b] for b in y),N),N)))))
                rev=add(rev,mul(weight,mul(top,bar(trace(chain((F[b] for b in reversed(y)),N),N)))))
            assert fwd==trace(chain((D[b] for b in shifts),N*N),N*N)
            assert rev==trace(chain((B[b] for b in shifts),N*N),N*N)
            tests+=2
            distinct+=fwd!=rev
            nonreal+=int(fwd!=bar(fwd))+int(rev!=bar(rev))
    assert distinct and nonreal
    return tests,distinct,nonreal


def interleaved_affine(D,B,U):
    # Two distinct components {0,2},{1,3}; one includes nonzero detuning.
    matrices=((0,-1,1,0),(2,1,0,1))
    schedules=((matrices[0],matrices[1],(0,0),(0,0)),
               (matrices[1],matrices[0],(1,2),(2,0)),
               ((1,0,0,1),(1,0,0,1),(0,0),(0,0)))
    # Evaluate primal scheduled transfers and the dual twisted unitary average.
    for A,C,c,d in schedules:
        for Bsys,orientation in ((D,0),(B,1)):
            pure=dual=z
            for a,b in product(L,repeat=2):
                vec=(a,b,vadd(Vmat(A,a),c),vadd(Vmat(C,b),d))
                pure=add(pure,trace(chain((Bsys[w] for w in vec),N*N),N*N))
            for t,u in product(L,repeat=2):
                v0,v1=neg(Vmat(adjugate(A),t)),neg(Vmat(adjugate(C),u))
                kicks=(v0,v1,t,u)
                coeff=mul(chi(t,neg(c)),chi(u,neg(d)))
                if not orientation:
                    f=trace(chain((U[w] for w in kicks),N),N)
                    val=mul(f,bar(f))
                else:
                    f=trace(chain((U[w] for w in kicks),N),N)
                    q=trace(chain((U[w] for w in reversed(kicks)),N),N)
                    val=mul(f,bar(q))
                dual=add(dual,mul(coeff,val))
            dual=mul(dual,scalar(pow(len(L)**2,-1,P)))
            assert pure==dual
    return 2*len(schedules)

def components(n,edges):
    parent=list(range(n))
    def root(a):
        while parent[a]!=a:
            a=parent[a]
        return a
    for a,b in edges:
        parent[root(b)]=root(a)
    out={}
    for a in range(n):
        out.setdefault(root(a),[]).append(a)
    return list(out.values())


def seams_and_cycles(action):
    subsets=checks=0
    for m in (1,2,3,4):
        totals=[z]*(1<<m)
        direct=[z]*m+[z]
        for bs in product(L,repeat=m):
            word=z
            for u in L:
                v,w=u,o
                for b in reversed(bs):
                    v,val=action[b][v]
                    w=mul(w,val)
                if v==u:
                    word=add(word,w)
            mask=sum(1<<j for j in range(m) if bs[j]==bs[(j+1)%m])
            j=m-mask.bit_count()
            direct[j]=add(direct[j],word)
            s=mask
            while True:
                totals[s]=add(totals[s],word)
                if not s:
                    break
                s=(s-1)&mask
        for num,den in ((0,1),(1,1),(1,2),(2,3),(7,8)):
            p=mul(scalar(num),scalar(pow(den,-1,P)))
            q=add(o,mul(scalar(-1),p))
            def power(a,e):
                return (pow(a[0],e,P),pow(a[1],e,P))
            a=b=z
            for j in range(m+1):
                a=add(a,mul(power(q,j),direct[j]))
            for s in range(1<<m):
                j=s.bit_count()
                b=add(b,mul(totals[s],mul(power(p,j),power(q,m-j))))
            assert a==b
            checks+=1
        for s in range(1<<m):
            # Independent equality-constraint evaluation, grouping the cyclic graph.
            groups=components(m,((i,(i+1)%m) for i in range(m) if s>>i&1))
            val=z
            for roots in product(L,repeat=len(groups)):
                bs=[None]*m
                for C,b0 in zip(groups,roots):
                    for i in C:
                        bs[i]=b0
                word=z
                for u in L:
                    v,w=u,o
                    for b0 in reversed(bs):
                        v,u0=action[b0][v]
                        w=mul(w,u0)
                    if v==u:
                        word=add(word,w)
                val=add(val,word)
            assert val==totals[s]
            subsets+=1
    return subsets,checks


def all_relative_graphs():
    pairs=weighted=0
    for m in range(3,34):
        lag=[tuple((a+j*b)%m for j in range(m)) for a in range(m) for b in (1,-1)]
        assert len(set(lag))==2*m
        for j,P0 in enumerate(lag):
            for Q0 in lag[j+1:]:
                # 2m clock vertices: two distinct permutations impose two complete matchings.
                C=components(2*m,((i,m+p[i]) for p in (P0,Q0) for i in range(m)))
                assert len(C)<=m/2+1
                assert all(len(c)%2==0 for c in C)
                pairs+=1
    rng=Random(6208)
    for m in range(3,44):
        for _ in range(80):
            a,d=rng.randrange(m),rng.randrange(m)
            P0=tuple((a+j)%m for j in range(m))
            Q0=tuple((d-j)%m for j in range(m))
            C=components(2*m,((i,m+p[i]) for p in (P0,Q0) for i in range(m)))
            w=(2,7,5,3,1)
            M=max(w)
            V=sum(x*x for x in w)
            for c in C:
                shifts=[rng.randrange(len(w)) for _ in c]
                numerator=0
                for x in range(len(w)):
                    a=1
                    for j in shifts:
                        a*=w[(x+j)%len(w)]
                    numerator+=a
                assert numerator<=V*M**(len(c)-2)
                weighted+=1
    return pairs,weighted


def affine_holonomy():
    # A cycle on b0,b1,b2 over an odd composite module. Each edge map is
    # invertible, but closure can have a proper admissible root coset.
    counts=consistent=inconsistent=proper=0
    rng=Random(852022)
    for n in (3,5,9,15):
        for _ in range(200):
            a,c,e=[rng.choice([i for i in range(1,n) if gcd(i,n)==1])
                   for _ in range(3)]
            u,v,w=[rng.randrange(n) for _ in range(3)]
            via=set()
            for x in range(n):
                y=(a*x+u)%n
                z0=(c*y+v)%n
                if x==(e*z0+w)%n:
                    via.add((x,y,z0))
            check={(x,y,z0) for x,y,z0 in product(range(n),repeat=3)
                   if y==(a*x+u)%n and z0==(c*y+v)%n and x==(e*z0+w)%n}
            assert via==check
            if check:
                consistent+=1
                pure_roots={x for x in range(n) if (a*c*e-1)*x%n==0}
                x0=next(iter(check))[0]
                assert {x for x,_,_ in check}=={(x0+x)%n for x in pure_roots}
                proper+=len(check)<n
            else:
                inconsistent+=1
            counts+=1
    assert consistent and inconsistent and proper
    return counts,consistent,inconsistent,proper


if __name__=="__main__":
    D,B,U,F,coeff,action=unitary_data()
    samples,orientation_distinct,nonreal=literal_orientation(D,B,F,coeff)
    interleavings=interleaved_affine(D,B,U)
    seams,coin=seams_and_cycles(action)
    lag_pairs,weights=all_relative_graphs()
    hol,consistent,inc,proper=affine_holonomy()
    print(f"PASS: {samples} literal trace transfers ({orientation_distinct} clocks "
          f"distinguish directions, {nonreal} nonreal), {interleavings} affine "
          f"annihilator interleavings, {seams} forced seam sets, {coin} "
          f"Bernoulli identities, {lag_pairs} two-lag graphs, "
          f"{weights} weighted components, {hol} affine holonomy cases "
          f"({consistent} consistent, {inc} inconsistent, {proper} proper cosets).")

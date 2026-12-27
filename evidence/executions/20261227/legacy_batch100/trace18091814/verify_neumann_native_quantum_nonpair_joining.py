#!/usr/bin/env python3
"""Exact narrow arithmetic guards for quantum nonpair joining realization.
No semiclassical limit, entropy disintegration, or rate is certified by this replay.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import random


def need(ok, what):
    if not ok: raise RuntimeError(what)


def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mv(A,x): return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))


def md(A,B): return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))


def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def va(*xs): return tuple(sum(x[i] for x in xs) for i in range(2))


def vn(x): return tuple(-t for t in x)


def Lp(k):
    A=((3,-4),(-2,3)) if k>=0 else ((3,4),(2,3)); B=((1,0),(0,1))
    for _ in range(abs(k)): B=mm(B,A)
    return B


def check_shifts():
    cnt=0; dice=0; rng=random.Random(1293)
    powers={i:Lp(i) for i in range(-12,13)}
    for a,b in product(powers,repeat=2):
        need(det(powers[a])==1 and mm(powers[a],powers[b])==mm(powers[b],powers[a]),'cat powers')
        need((det(md(powers[a],powers[b]))==0)==(a==b),'finite kernel over torus')
        cnt+=2
    for a,b,c,d in product(range(-3,4),repeat=4):
        A,B,C,D=(powers[j] for j in (a,b,c,d))
        for _ in range(5):
            x,y,t=[tuple(rng.randrange(-400,401) for _ in range(2)) for _ in range(3)]
            xx=va(t,vn(x)); yy=va(t,vn(y))
            left=va(mv(A,x),mv(B,xx),vn(mv(C,y)),vn(mv(D,yy)))
            right=va(mv(md(A,B),x),vn(mv(md(C,D),y)),mv(md(B,D),t))
            need(left==right,'exact shifted total formula')
            active=[det(md(A,B)),det(md(C,D)),det(md(B,D))]
            need(any(active)==(len({a,b,c,d})>1),'nontrivial date coefficient')
            dice+=2
    # Finite residue tests for kernel sizes: integral det!=0 map has
    # at most |det| kernel elements modulo q, also for composite q.
    kernels=0
    for q in (3,5,9,41):
        for a,b in product(range(-3,4),repeat=2):
            if a==b: continue
            D=md(powers[a],powers[b]); k=sum(all(z%q==0 for z in mv(D,x)) for x in product(range(q),repeat=2))
            need(1<=k<=abs(det(D)),'finite kernel size');kernels+=1
    return cnt,dice,kernels


def check_characters():
    cnt=0
    for p in (3,5,7,9):
        for a,b,c,d in product(range(p),repeat=4):
            # Exact character sum modulo z^p−1; uniform full discrete A.
            q=[0]*p
            for u,v,w in product(range(p),repeat=3):
                x=(u+v-w)%p
                val=(a*u+b*v-c*w-d*x)%p
                q[val]+=1
            if a==b==c==d:
                need(q==[p**3]+[0]*(p-1),'diagonal character')
            else:
                # For composite p uniform distribution on nontrivial image
                # subgroup, not necessarily uniform all residues. Check exact
                # finite character cancellation by invariant root subgroup.
                hits=[i for i,n in enumerate(q) if n]
                need(len(hits)>1 and len({q[i] for i in hits})==1,'nonconstant uniform character image')
                step=hits[1]
                need(hits==list(range(0,p,step)) and p%step==0,'geometric subgroup cancellation')
            cnt+=1
    # Every pair angle difference is a uniform character on A.
    pairs=0
    for p in (3,5,9,41):
        for i,j in product(range(4),repeat=2):
            if i>=j:continue
            hist=[0]*p
            for a,b,c in product(range(p),repeat=3):
                x=(a,b,c,(a+b-c)%p); hist[(x[i]-x[j])%p]+=1
            need(hist==[p*p]*p,'no pair atom except 1/p'); pairs+=1
    return cnt,pairs


def add(a,b): return tuple(x+y for x,y in zip(a,b))


def mul(a,b):
    p=len(a); c=[0]*p
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[(i+j)%p]+=x*y
    return tuple(c)


def star(a): return a[:1]+a[:0:-1]


def equal_phi(a,b): return len(set(x-y for x,y in zip(a,b)))==1


def check_coherent():
    # p=3 actual finite raw Weyl orbit of a rational unnormalized fiducial.
    # Keep cyclotomic integer amplitudes and cancel positive normalization
    # explicitly; choose actual unitary V as a signed permutation on p².
    p=3;d=p*p;psi=(1,-2,3);S=sum(x*x for x in psi); inv2=(p+1)//2
    raw={v:tuple((psi[(x+v[1])%p],v[0]*(x+inv2*v[1])%p) for x in range(p)) for v in product(range(p),repeat=2)}
    labels=list(product(raw,repeat=2)); assert_count=len(labels)
    need(assert_count==d*d,'mesh total')
    raw2={w:tuple((a*b,(i+j)%p) for (a,i) in raw[w[0]] for (b,j) in raw[w[1]]) for w in labels}
    rng=random.Random(1442);perm=list(range(d));rng.shuffle(perm);sign=[rng.choice((-1,1)) for _ in range(d)]
    zero=(0,)*p; source=[zero]*len(labels); target=[zero]*len(labels)
    for i,x in enumerate(labels):
        ux=raw2[x]
        for j,y in enumerate(labels):
            uy=raw2[y]; amp=[0]*p
            for a in range(d):
                b=perm[a]; ca,ea=ux[a]; cb,eb=uy[b]
                amp[(ea-eb)%p]+=ca*cb*sign[a]
            m=mul(tuple(amp),star(tuple(amp)))
            source[i]=add(source[i],m);target[j]=add(target[j],m)
    # Normalized Ψ raw norm²=S²; probability divisor d³ S^4.
    expected=(d*S**4,)+(0,)*(p-1)
    need(all(equal_phi(a,expected) for a in source+target),'both exact vectorized coherent marginals')
    total=zero
    for a in source: total=add(total,a)
    need(equal_phi(total,(d**3*S**4,)+(0,)*(p-1)),'normalized total mass')
    # same-sign reduced density of vec V is I/d exactly for a unitary.
    for a,b in product(range(d),repeat=2):
        need(sum((sign[a] if perm[a]==k else 0)*(sign[b] if perm[b]==k else 0) for k in range(d))==int(a==b),'source reduced density')
        need(sum((sign[k] if perm[k]==a else 0)*(sign[k] if perm[k]==b else 0) for k in range(d))==int(a==b),'target reduced density')
    return len(source)+len(target),len(labels)**2,2*d*d


def check_coloring():
    rng=random.Random(1603);n=0;v=0
    for H in range(2,31):
        for _ in range(40):
            intervals=[]
            for k in range(rng.randrange(1,80)):
                d=rng.randrange(-H+1,H);I=list(i for i in range(H) if 0<=i+d<H)
                for x in range(rng.randrange(1,4)): intervals.append((I[0],I[-1],len(intervals)))
            load=max(sum(a<=i<=b for a,b,_ in intervals) for i in range(H))
            colors={};end=[-1]*load
            for a,b,k in sorted(intervals):
                c=next((c for c,e in enumerate(end) if e<a),None)
                need(c is not None,'interval greedy capacity'); colors[k]=c;end[c]=b
            for i in range(H):
                c=[colors[k] for a,b,k in intervals if a<=i<=b]
                need(len(c)==len(set(c)),'color distinct on overlap');v+=1
            n+=1
    return n,v


def main():
    print('PASS actual L signed powers/determinant cases and shifted total formula:',check_shifts(),flush=True)
    print('PASS exact zero-hyperplane discrete character and pair marginals:',check_characters(),flush=True)
    print('PASS exact product Weyl coherent density/normalization and chosen unitary marginals:',check_coherent(),flush=True)
    print('PASS interval route coloring and overlap limits:',check_coloring(),flush=True)
    print('Scope: exact arithmetic constituent checks; no semiclassical limit or quantitative gap.')

if __name__=='__main__': main()

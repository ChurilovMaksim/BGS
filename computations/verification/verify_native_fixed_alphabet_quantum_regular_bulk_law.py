"""Finite exact algebra and bounded numerical tests; no native asymptotic or norm-gap claim."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import pi, sin, sqrt


def finite_group_words():
    # Order-21 nonabelian affine group over a seven-point set. Its cyclic
    # order-three generators have relations; assuming a free product would fail.
    group=tuple((a,b) for a in (1,2,4) for b in range(7))
    e=(1,0)
    def mul(g,h):
        return g[0]*h[0]%7,(g[0]*h[1]+g[1])%7
    gen=((2,0),(2,1),(2,3))
    def inv(g):
        a,b=g
        u=pow(a,-1,7)
        return u,(-u*b)%7
    letters=tuple((j,s) for j in range(3) for s in (-1,1))
    # Take a (not necessarily relation-preserving) scalar root of unity per generator.
    # A balanced tensor cancels it, whereas one-body relation traces need not equal one.
    scalar=(0,1,2)
    perms={}
    for j,s in letters:
        g=gen[j] if s==1 else inv(gen[j])
        perms[j,s]=tuple(group.index(mul(g,t)) for t in group)
    def compare(word):
        y=e; phase=0; perm=tuple(range(len(group)))
        for j,s in word:
            h=gen[j] if s==1 else inv(gen[j])
            y=mul(h,y)
            p=perms[j,s]
            perm=tuple(p[i] for i in perm)
            phase=(phase+s*scalar[j])%3
        fixed=sum(i==j for i,j in enumerate(perm))
        # The normalized balanced character in degrees 1,2 and 3.
        for r in (1,2,3):
            assert fixed**(2*r) == (len(group)**(2*r) if y==e else 0)
        return y==e,phase
    total=returns=0
    for t in range(5):
        for w in product(letters,repeat=t):
            ret,_=compare(w)
            total+=1; returns+=int(ret)
    # This relation has a NONtrivial one-body scalar; it goes away only after balancing.
    ret,phase=compare(((0,-1),(1,1))*7)
    assert ret and phase != 0
    return total,returns


def weyl_floor():
    seen=0
    for n in (3,5,7,9,11):
        z=exp(2j*pi/n)
        matrices=(
            [[complex(i==j) for j in range(n)] for i in range(n)],
            [[complex((i-j)%n==1) for j in range(n)] for i in range(n)],
            [[z**(i*j+i*i)/sqrt(n) for j in range(n)] for i in range(n)],
        )
        for C in matrices:
            tau=sum(C[i][i] for i in range(n))/n
            direct=sum(abs((z**(i-j)-1)*C[i][j])**2+
                       abs(C[(i-1)%n][(j-1)%n]-C[i][j])**2
                       for i in range(n) for j in range(n))/n
            coeff={(a,b):sum(z**(-b*j)*C[(a+j)%n][j] for j in range(n))/n
                   for a in range(n) for b in range(n)}
            from_coeff=sum(4*(sin(pi*a/n)**2+sin(pi*b/n)**2)*abs(c)**2
                           for (a,b),c in coeff.items())
            floor=4*sin(pi/n)**2*(1-abs(tau)**2)
            assert abs(sum(abs(c)**2 for c in coeff.values())-1)<2e-12
            assert abs(direct-from_coeff)<2e-12 and floor<direct+2e-12
            seen+=1
        # The elementary shift has zero trace but commutator size O(1/n):
        # only an error o(1/n) would force a scalar relation in this argument.
        assert sum(matrices[1][i][i] for i in range(n)) == 0
    return seen


def exact_projection_loss():
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))
    def sub(u,v):
        return tuple(a-b for a,b in zip(u,v))
    def drop(x,z):
        a=Q(dot(x,z),dot(z,z))
        return tuple(t-a*b for t,b in zip(x,z))
    choices=((1,2,3,-2),(0,1,-1,4),(1,1,0,1),(-1,0,1,2))
    n=strict=0
    for dirs in product(choices,repeat=2):
        for xyz in product((-1,0,1),repeat=3):
            if xyz==(0,0,0):
                continue
            x=xyz+(0,)  # in Q0
            x1=drop(x,dirs[0])
            x2=drop(x1,dirs[1])
            y2=drop(x,dirs[1])
            L=dot(x,x)-dot(x2,x2)
            a2=dot(sub(x,x1),sub(x,x1))
            b2=dot(sub(x1,x2),sub(x1,x2))
            Tdef=(a2+dot(sub(x,y2),sub(x,y2)))/3
            assert L==a2+b2 and 0<=Tdef<=L
            strict+=Tdef<L
            n+=1
    return n,strict


def bulk_not_norm():
    # Rank-one direct-sum contaminant: empirical moments converge but the norm stays 1.
    n=0
    for d,t in product((7,49,343,2401),range(1,9)):
        tr=(d*Q(1,3)**t+1)/(d+1)
        assert Q(0)<tr-Q(1,3)**t<=Q(1,d+1)
        assert Q(1,d+1)<Q(1,d)
        n+=1
    return n


if __name__=="__main__":
    n,r=finite_group_words()
    print(f"PASS exact nonfree regular/tensor-word law: {n} words, {r} relations, 3 balanced degrees, nontrivial relator-phase negative control")
    print(f"PASS Weyl commutator/Poincare identity: {weyl_floor()} unitary matrices, primitive-shift O(1/N) negative control")
    n,s=exact_projection_loss()
    print(f"PASS chronological Rayleigh comparison: {n} exact rational vectors and projection pairs, {s} strict")
    print(f"PASS empirical-vs-norm counterexample: {bulk_not_norm()} rational tests")
    print("SCOPE: finite algebra and illustrative matrices; no computed native group, asymptotic measure or full quantum gap.")

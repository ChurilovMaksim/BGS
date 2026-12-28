"""Finite projectors, marked unitary words and gauge closure; not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import pi, sqrt


def prod(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def adj(A):
    return [[x.conjugate() for x in col] for col in zip(*A)]


def tr(A):
    return sum(row[j] for j,row in enumerate(A))/len(A)


def eye(d):
    return [[int(i==j) for j in range(d)] for i in range(d)]


def power(A,n):
    X=eye(len(A))
    for _ in range(n):
        X=prod(X,A)
    return X


def chronological_identity():
    d=6
    P=[[Q(int((i-j)%2==0),3) for j in range(d)] for i in range(d)]
    count=0
    for perm in ((2,0,3,5,4,1),(3,2,1,0,5,4),(1,4,0,2,5,3)):
        F=[[int(i==perm[j]) for j in range(d)] for i in range(d)]
        Q1=prod(adj(F),prod(P,F))
        Q2=prod(power(adj(F),2),prod(P,power(F,2)))
        assert prod(P,P)==P and prod(Q1,Q1)==Q1 and prod(Q2,Q2)==Q2
        assert power(prod(P,F),3)==prod(power(F,2),prod(Q2,prod(Q1,prod(P,F))))
        # The chosen examples include noncommuting P,F (a nontrivial order test).
        count+=int(prod(P,F)!=prod(F,P))
    assert count>0
    return count


def endpoint(m,K):
    x=y=0
    for a in m:
        x,y=(3*x+2*y)%K,(4*x+3*y+a)%K
    return x,y


def closed_counts():
    total=0
    for K in (3,5,9):
        for t in (2,3,4):
            count={}
            for word in product(range(K),repeat=t):
                e=endpoint(word,K)
                count[e]=count.get(e,0)+1
            assert len(count)==K*K and set(count.values())=={K**(t-2)}
            assert endpoint((0,)*t,K)==(0,0)
            total+=K**t
    # Even-modulus counterexample: determinant two is then not an invertible pivot.
    assert len({endpoint(w,4) for w in product(range(4),repeat=2)})<16
    return total


def marked_matrix_test():
    d=3
    z=exp(2j*pi/d)
    U=[[z**(i*j)/sqrt(d) for j in range(d)] for i in range(d)]
    Zpow=lambda m:[[z**(i*m) if i==j else 0 for j in range(d)] for i in range(d)]
    letters=[prod(Zpow(m),U) for m in range(d)]
    n=0
    for t in (2,3,4):
        # Non-geometric completion, full deterministic inverse, rank-one contraction.
        completions=(
            [[1,0,0],[0,0,1],[0,1,0]],adj(power(U,t)),
            [[Q(1,3) for _ in range(d)] for _ in range(d)],
        )
        for D in completions:
            unc=cond=0
            cnum=0
            for w in product(range(d),repeat=t):
                Y=eye(d)
                for m in w:
                    Y=prod(letters[m],Y)
                Z=prod(Y,D)
                val=abs(tr(Z))**2
                unc+=val
                if endpoint(w,d)==(0,0):
                    cond+=val
                    cnum+=1
                # Cubic partition into point projectors (diagonal exact toy):
                # sum ||A_i||_2^2=1; each positive overlap equals |Z_ii|²/d.
                ov=sum(abs(Z[i][i])**2 for i in range(d))/d
                assert val<=ov+2e-12
                n+=1
            assert cnum==d**(t-2)
            assert cond/cnum<=d**2*unc/d**t+2e-12
            if D==completions[1]:
                assert abs(abs(tr(prod(power(U,t),D)))-1)<3e-12
                assert unc/d**t>=d**(-t)-3e-12
                assert cond/cnum>=d**(-(t-2))-3e-12
    return n


if __name__=="__main__":
    print(f"PASS exact chronological factorization, {chronological_identity()} deliberately noncommuting pairs")
    print(f"PASS gauge closure: {closed_counts()} exactly enumerated histories at prime/composite odd K; even-K negative control")
    print(f"PASS marked Fourier matrix / arbitrary completion / closed-conditioning numeric tests: {marked_matrix_test()} instances")
    print("SCOPE: finite controls only; no computation of the native limiting spectral gap, Haar moments or the forward pin.")

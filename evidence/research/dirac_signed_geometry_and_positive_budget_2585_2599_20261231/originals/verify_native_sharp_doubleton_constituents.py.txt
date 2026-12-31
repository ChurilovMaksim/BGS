"""Finite constituent checks of the physical sharp-neighbour temporal record lemma."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import json
from math import factorial, prod
from random import Random


def matmul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def transpose(a): return tuple(zip(*a))


def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))


def norm2(x):return sum(t*t for t in x)


def reflect(v):
    return tuple(tuple(F(i==j)-F(2*a*b,norm2(v)) for j,b in enumerate(v)) for i,a in enumerate(v))


def matvec(Q,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in Q)


def keep(v,mask):return tuple(x if ok else F() for x,ok in zip(v,mask))


def sum_mat(mats):return tuple(tuple(map(sum,zip(*rows))) for rows in zip(*mats))


def parts(n):
    """Canonical constrained-growth spelling of all set partitions."""
    ans=[()]
    for _ in range(n):ans=[w+(i,) for w in ans for i in range(2+max(w,default=-1))]
    return ans


def tests():
    rng=Random(84703904)
    q=matmul(reflect((1,2,-1)),reflect((2,1,3))); assert matmul(q,transpose(q))==eye(3)
    losses=0; increases=0
    for L in range(1,13):
        for _ in range(75):
            v=tuple(F(rng.randint(-9,9)) for z in range(3)); x=y=v
            for t in range(L):
                A=tuple(rng.random()<.77 for j in range(3))
                B=tuple(a and rng.random()<.81 for a in A)
                x=keep(matvec(q,x),B);y=keep(matvec(q,y),A)
            true=norm2(v)-norm2(x); base=norm2(v)-norm2(y)
            delta=base-(1+L)*true
            assert delta<=0 or delta*delta<=4*L*true*true
            increases+=norm2(x)>norm2(y);losses+=1
    assert increases>0
    # The forward column and *reverse* row budgets on nonadaptive alphabets
    # work separately. These whole-word budgets equal the identity because
    # these particular partitions exhaust their one-copy space.
    budgets=0; rowcols=0; signs=0
    for L in range(1,6):
        for seed in range(3):
            bs=[];cs=[];zs=[]
            for w in product((0,1),repeat=L):
                b=c=eye(3)
                for t,i in enumerate(w):
                    def factor(off):
                        return tuple(tuple(x if ((j==(off+t)%3)==bool(i)) else F() for j,x in enumerate(row)) for row in q)
                    b=matmul(factor(seed),b);c=matmul(factor(seed+1),c)
                bs.append(b);cs.append(c);zs.append(F(rng.randint(-6,6),7))
            assert sum_mat(matmul(transpose(b),b) for b in bs)==eye(3)
            assert sum_mat(matmul(c,transpose(c)) for c in cs)==eye(3);budgets+=2
            # Test the row/column tensor inequality on arbitrary rational
            # two-tape input vectors, via exact, signed sums before norming.
            for _ in range(4):
                X=tuple(tuple(F(rng.randint(-7,7),7) for j in range(3)) for i in range(3))
                terms=[]
                for b,c,z in zip(bs,cs,zs):
                    t=matmul(b,matmul(X,transpose(c)))
                    terms.append(tuple(tuple(z*a for a in row) for row in t))
                Y=sum_mat(terms);zmax=max(abs(z) for z in zs)
                assert sum(norm2(row) for row in Y)<=zmax*zmax*sum(norm2(row) for row in X)
                signs+=sum(any(t[i][j]*s[i][j]<0 for i in range(3) for j in range(3)) for t,s in zip(terms,terms[1:]));rowcols+=1
    # Literal sharp spatial ring geometry, as opposed to a rectangular fill:
    # arbitrary near-neighbour relations contain different labels, and
    # true four-leg projector is a strict subprojection of its summed envelope.
    geometry=0;strict=0;nonidentical=0
    for n in range(4,13):
        for radius in (1,2):
            for shift in range(3):
                cell=lambda i:(i+shift)%n//2
                other=lambda i:(i+1+shift)%n//2
                near=lambda i,j:min((i-j)%n,(j-i)%n)<=radius
                env1={i:{b for a in range(n) if cell(a)==i for b in range(n) if near(a,b)} for i in set(map(cell,range(n)))}
                env2={i:{b for a in range(n) if other(a)==i for b in range(n) if near(a,b)} for i in set(map(other,range(n)))}
                for a,c,b,d in product(range(n),repeat=4):
                    same=cell(a)==other(c);F_t=same and near(a,b) and near(c,d)
                    A_t=same and b in env1[cell(a)] and d in env2[other(c)]
                    assert not F_t or A_t
                    strict+=A_t and not F_t;nonidentical+=F_t and (a!=b or c!=d);geometry+=1
    assert strict>0 and nonidentical>0 and (4096*3*2000<2*10**80)
    # Mobius (sum |mu|=s!) and monotone J under all one-class merges;
    # native dimension/rate estimates are not inferred from such finite tests.
    mob=0;merges=0;colmerges=0
    for b in range(1,8):
        for pi in parts(b):
            s=1+max(pi)
            if pi==tuple(range(b)):
                assert sum(prod(factorial(rho.count(a)-1) for a in set(rho)) for rho in parts(s))==factorial(s);mob+=1
            def J(x):return sum(x.count(a) for a in set(x) if x.count(a)>=2)
            def E(x,K):return sum(max(0,x.count(a)-2)+int(x.count(a)>=2 and any(x[i]==a for i in K)) for a in set(x))
            for a in range(s):
                for z in range(a):
                    merged=tuple(z if i==a else i for i in pi);assert J(merged)>=J(pi);merges+=1
                    for K in ((),tuple(range(0,b,2)),tuple(range(b))):assert E(merged,K)>=E(pi,K);colmerges+=1
    return {'loss_stack_exact':losses,'nested_monotonicity_countercontrols':increases,'word_operator_budgets':budgets,
            'row_column_exact_vectors':rowcols,'opposite_signed_summands':signs,'four_leg_sharp_envelope_memberships':geometry,
            'strict_envelope_only_tuples':strict,'actual_not_identical_tuples':nonidentical,'mobius_factorial_controls':mob,
            'all_checked_J_merges':merges,'all_checked_coloured_E_merges':colmerges,'scope':'finite algebra and sharp-neighbour geometry; not native band asymptotics'}


if __name__=='__main__':print(json.dumps(tests(),indent=2,sort_keys=True))

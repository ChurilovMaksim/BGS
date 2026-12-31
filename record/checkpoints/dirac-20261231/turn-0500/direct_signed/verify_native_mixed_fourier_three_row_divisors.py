"""Exact signed Fourier convention, 3-leg tensor row--column, and divisor controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from random import Random
import json
from verify_native_complete_three_leg_affine_constituents import mul,tr,eye,diag,mulv,norm2,sm,addm,power


def kron(A,B):return tuple(tuple(a*b for a in row for b in col) for row in A for col in B)
def mu(n):
    p=2;out=1
    while p*p<=n:
        if n%p==0:
            n//=p;out=-out
            if n%p==0:return 0
        p+=1
    return -out if n>1 else out


def tests():
    rng=Random(17031972);phase=bud=rowcols=noncomm=0;T=((3,2),(4,3))
    for N in (3,5,7,9,11,41):
        for t in range(7):
            M=power(T,t);BT=tr(M)
            for i in range(75):
                x,y,l=tuple(tuple(rng.randrange(N) for _ in range(2)) for q in range(3));span=lambda l,x:sum(a*b for a,b in zip(l,x))
                e=span(l,mulv(M,y))-span(l,mulv(M,x));d=span(mulv(BT,l),y)+span(tuple(-a for a in mulv(BT,l)),x)
                assert (e-d)%N==0;phase+=1
    # Noncommuting contraction alphabets from rational compressed frames,
    # full three-leg row/column vector check, general independent spectators.
    I=eye(2);O=((F(3,5),F(4,5)),(F(-4,5),F(3,5))); V=sm(I,F(3,5))+sm(O,F(4,5))
    for L in range(1,5):
        for trial in range(3):
            charts=[]
            for t in range(L):
                aa=[rng.randrange(2) for _ in range(4)]
                charts.append([mul(tr(V),mul(diag(tuple(F(3,5) if a==c else F(4,5) for a in aa)),V)) for c in (0,1)])
            Bs=[];Cs=[];Zs=[]; terms=[]
            for w in product((0,1),repeat=L):
                B=C=Z=I
                for t,c in enumerate(w):
                    B=mul(O,mul(charts[t][c],B));C=mul(tr(O),mul(charts[t][(c+t)%2],C))
                Z=sm(O if sum(w)%2 else tr(O),F((sum(w)+trial)%5-2,3));Bs.append(B);Cs.append(C);Zs.append(Z)
                terms.append(kron(B,kron(C,Z)))
            A=addm(terms);Fwd=addm(mul(tr(b),b) for b in Bs);Rev=addm(mul(c,tr(c)) for c in Cs)
            for i in range(4):
                x=tuple(F(rng.randint(-5,5)) for z in range(2)); inner=lambda a,b:sum(c*d for c,d in zip(a,b))
                assert inner(x,mulv(Fwd,x))<=norm2(x) and inner(x,mulv(Rev,x))<=norm2(x);bud+=2
                X=tuple(F(rng.randint(-5,6),4) for j in range(8))
                assert norm2(mulv(A,X))<=F(4,9)*norm2(X);rowcols+=1
    inv=agg=0
    for m in range(3,140):
        div=[d for d in range(1,m+1) if m%d==0]; values={d:rng.randint(-20,20) for d in div}
        signed={d:sum(v for e,v in values.items() if d%e==0) for d in div}
        for d in div:
            assert sum(mu(d//e)*signed[e] for e in div if d%e==0)==values[d];inv+=1
        proper=[d for d in div if 3*d<=m];assert all(k in proper for d in proper for k in div if d%k==0)
        assert set(div)-set(proper)==({m} if m%2 else {m,m//2});agg+=1
    return {'fixed_signed_integral_Fourier_covariance':phase,'three_tape_forward_reverse_budget_vectors':bud,
            'three_tape_full_rational_row_column_vectors':rowcols,'mobius_signed_divisor_inversions':inv,
            'proper_period_union_parity_controls':agg,'scope':'finite actual T and rational operator identities only'}


if __name__=='__main__':print(json.dumps(tests(),indent=2,sort_keys=True))

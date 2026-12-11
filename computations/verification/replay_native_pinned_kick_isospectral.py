#!/usr/bin/env python3
"""Finite principal-minor inverse-map, scaled-profile and torus-parity guards.

Exact rational and quadratic arithmetic on synthetic small unitary models.
This does not certify the full native minor theorem or Lindemann-Weierstrass.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import combinations, permutations, product
import json
from math import factorial, prod
from pathlib import Path


def subsets(n):
    return [I for k in range(n+1) for I in combinations(range(n),k)]


def sign(s):
    return (-1)**sum(x>y for i,x in enumerate(s) for y in s[i+1:])


def det(A):
    return sum(sign(s)*prod(row[j] for row,j in zip(A,s)) for s in permutations(range(len(A))))


def householder(v):
    den=sum(x*x for x in v)
    return tuple(tuple(Q(i==j)-Q(2*x*y,den) for j,y in enumerate(v)) for i,x in enumerate(v))


def rational_minors(A):
    n=len(A)
    return {I:det([[A[i][j] for j in I] for i in I]) for I in subsets(n)}


class Quad:
    # Rational basis 1,s with s^2=disc<0.
    def __init__(self,disc):
        self.disc=disc
        self.one=(Q(1),Q(0))
        self.zero=(Q(0),Q(0))

    def elt(self,a,b=0):
        return Q(a),Q(b)

    def add(self,a,b):
        return a[0]+b[0],a[1]+b[1]

    def neg(self,a):
        return -a[0],-a[1]

    def mul(self,a,b):
        return a[0]*b[0]+self.disc*a[1]*b[1],a[1]*b[0]+a[0]*b[1]

    def conj(self,a):
        return a[0],-a[1]

    def inv(self,a):
        n,y=self.mul(a,self.conj(a))
        assert not y and n
        return a[0]/n,-a[1]/n

    def div(self,a,b):
        return self.mul(a,self.inv(b))

    def sum(self,S):
        a=self.zero
        for b in S:
            a=self.add(a,b)
        return a

    def prod(self,S):
        a=self.one
        for b in S:
            a=self.mul(a,b)
        return a

    def det(self,A):
        return self.sum(self.mul(self.elt(sign(s)),self.prod(row[j] for row,j in zip(A,s)))
                        for s in permutations(range(len(A))))

    def mm(self,A,B):
        return tuple(tuple(self.sum(self.mul(x,y) for x,y in zip(row,col)) for col in zip(*B)) for row in A)

    def adj(self,A):
        return tuple(tuple(self.conj(x) for x in row) for row in zip(*A))

    def c(self,A):
        return {I:self.det([[A[i][j] for j in I] for i in I]) for I in subsets(len(A))}

    def psi(self,c,x):
        return tuple(self.sum(self.mul(c[I],self.prod(x[i] for i in I)) for I in c if len(I)==k)
                     for k in range(len(x)+1))

    def xstar(self,x):
        return tuple(self.inv(self.conj(a)) for a in x)

    def unit(self,A):
        n=len(A)
        eye=tuple(tuple(self.elt(i==j) for j in range(n)) for i in range(n))
        return self.mm(A,self.adj(A))==eye

    def jac(self,c,x):
        n=len(x)
        return [[self.sum(self.mul(c[I],self.prod(x[i] for i in I if i!=j))
                          for I in c if len(I)==k and j in I) for j in range(n)]
                for k in range(1,n+1)]


def n2():
    K=Quad(-1)
    c,s=K.elt(Q(3,5)),K.elt(Q(4,5))
    i=K.elt(0,1)
    unit=K.elt(Q(3,5),Q(4,5))
    A=((K.mul(c,unit),s),(K.mul(K.neg(s),K.mul(i,unit)),K.mul(c,i)))
    assert K.unit(A)
    minors=K.c(A)
    a,d,D=minors[(0,)],minors[(1,)],minors[(0,1)]
    assert all(v!=K.zero for v in minors.values())
    assert K.mul(a,K.conj(a))==K.mul(d,K.conj(d))
    x=(unit,K.elt(Q(5,13),Q(-12,13)))
    x2=(K.mul(K.div(d,a),x[1]),K.mul(K.div(a,d),x[0]))
    y=K.psi(minors,x)
    assert x2!=x and K.psi(minors,x2)==y
    assert x==K.xstar(x) and x2==K.xstar(x2)
    assert K.psi(minors,x)[1]==K.mul(y[-1],K.conj(y[1]))
    jac=[K.det(K.jac(minors,w)) for w in (x,x2)]
    assert jac[0]!=K.zero and jac[1]==K.neg(jac[0])
    # Substitution gives the exact quadratic in the first unknown.
    assert K.mul(a,K.add(x[0],x2[0]))==y[1]
    assert K.mul(a,K.mul(x[0],x2[0]))==K.div(K.mul(d,y[2]),D)
    branch=(K.div(d,a),K.one)
    assert K.det(K.jac(minors,branch))==K.zero
    assert K.mul(K.div(d,a),branch[1])==branch[0]
    # Unit modulus of the target determinant is not by itself enough.
    A0=((c,s),(K.neg(s),c))
    u=(K.elt(2),K.elt(Q(-1,2)))
    m0=K.c(A0)
    y0=K.psi(m0,u)
    ys=K.psi(m0,K.xstar(u))
    assert K.unit(A0) and y0==tuple(map(K.elt,(1,Q(9,10),-1)))
    assert ys==tuple(map(K.elt,(1,Q(-9,10),-1)))
    # Even actual unitary eigenvalues don't imply the involution for an
    # arbitrary nonunitary base matrix: trace=det=1 -> sixth roots.
    B=tuple(tuple(K.elt(q) for q in row) for row in ((2,1),(-3,-1)))
    mb=K.c(B)
    assert not K.unit(B)
    assert K.psi(mb,(K.one,K.one))==tuple(map(K.elt,(1,1,1)))
    off=(K.elt(Q(-1,2)),K.elt(-2))
    assert K.psi(mb,off)==tuple(map(K.elt,(1,1,1)))
    assert K.psi(mb,K.xstar(off))!=K.psi(mb,off)
    # Principal-minor zero can leave a whole fiber despite unitarity.
    P=((K.zero,K.one),(K.one,K.zero))
    assert K.unit(P)
    pm=K.c(P)
    for n in range(1,11):
        assert K.psi(pm,(K.elt(n),K.elt(Q(1,n))))==tuple(map(K.elt,(1,0,-1)))
    return dict(distinct_unitary_profiles=2,exact_closed_form_discriminant_branch=True,
                rejected_real_target_coefficients=["9/10","-1"],
                nonunitary_base_counterexample=True,nonfinite_zero_minor_counterexample=True)


def pmul(a,b):
    o=[Q(0)]*(len(a)+len(b)-1)
    for i,j in product(range(len(a)),range(len(b))):
        o[i+j]+=a[i]*b[j]
    return tuple(o)


def n3():
    K=Quad(-143)
    A=householder((2,3,1))
    C=rational_minors(A)
    assert all(C.values()) and all(x for row in A for x in row)
    Ac=tuple(tuple(K.elt(x) for x in row) for row in A)
    cc=K.c(Ac)
    assert K.unit(Ac) and cc=={I:K.elt(c) for I,c in C.items()}
    for I,c in C.items():
        Ic=tuple(i for i in range(3) if i not in I)
        assert c==C[(0,1,2)]*C[Ic]
    v=K.elt(Q(1,12),Q(1,12))
    assert K.mul(v,K.conj(v))==K.one
    vi=K.inv(v)
    x=(v,v,K.mul(vi,vi))
    xp=tuple(K.conj(z) for z in x)
    assert xp!=x and K.inv(K.div(xp[0],x[0]))!=K.div(xp[0],x[0])
    assert len({K.div(a,b) for a,b in zip(xp,x)})==2
    assert K.xstar(x)==x and K.xstar(xp)==xp
    expected=tuple(map(K.elt,(1,Q(-5,6),Q(5,6),-1)))
    assert K.psi(cc,x)==K.psi(cc,xp)==expected
    for z in (x,xp):
        assert K.det(K.jac(cc,z))!=K.zero
    # y=(1,S,-S,-1), so with z=x_3 the two linear equations are
    # a x_1+b x_2=S-cz and b x_1+a x_2=S/z-c/z^2;
    # then impose z*x_1*x_2=1.
    a,b,c=(C[(j,)] for j in range(3))
    S=Q(-5,6); D=a*a-b*b
    assert D!=0
    xx=(b*c,-b*S,a*S,-a*c)
    yy=(-a*c,a*S,-b*S,b*c)
    F=list(pmul(xx,yy))
    F[3]-=D*D
    F=tuple(t/D**2 for t in F)
    assert xx==yy[::-1]  # z↦1/z sends x_1 to z*x_2, and vice versa.
    g=(36,71,36)
    q=(216,-6,455,-6,216)
    assert F==tuple(t/900 for t in pmul(g,q))
    assert g[0]*q[0]!=0
    # g's simple unit roots are v^(-2), v^2. The quartic satisfies
    # q(z)/z^2=216w^2−6w+23, w=z+1/z. Its roots are nonreal in w,
    # hence cannot have |z|=1, cannot meet g's roots, and each lift
    # z^2−w z+1 has two distinct roots because w != ±2.
    assert 71**2-4*36**2==-143
    assert (-6)**2-4*216*23<0
    assert q==(216,-6,2*216+23,-6,216)
    z=x[2]
    assert K.sum(K.mul(K.elt(c),K.prod([z]*j)) for j,c in enumerate(g))==K.zero
    # Characteristic roots are exactly {-1,v,overline(v)}.
    spec=(K.elt(-1),v,vi)
    assert tuple(K.sum(K.prod(spec[j] for j in J) for J in combinations(range(3),k))
                 for k in range(4))==expected
    return dict(v=[2,3,1],principal_minors={str(I):str(t) for I,t in C.items()},
                target_coefficients=["-5/6","5/6","-1"],simple_complex_profiles=6,
                unitary_fixed_profiles=2,off_torus_involution_orbits=2,
                conjugate_unit_witness="u=(1+i*sqrt(143))/12; (u,u,u^-2) and its conjugate",
                eliminated_second_degree=g,eliminated_fourth_degree=q)


def scaled(n):
    # All principal minors are nonzero: a principal Householder block
    # has determinant 1−2 sum_{i in I} v_i^2/sum_i v_i^2, denominator odd.
    v=tuple(2**j for j in range(n))
    A=householder(v)
    c=rational_minors(A)
    assert all(c.values()) and c=={I:1-Q(2*sum(v[i]**2 for i in I),sum(x*x for x in v)) for I in c}
    idx=list(range(n))
    degrees=[list(combinations(idx,k)) for k in range(n+1)]
    alpha=tuple(reversed(idx))
    pref=[sum(alpha[:k]) for k in range(n+1)]
    delta={I:pref[len(I)]-sum(alpha[j] for j in I) for I in c}
    for k,List in enumerate(degrees):
        assert min(delta[I] for I in List)==0
        assert [I for I in List if delta[I]==0]==[tuple(idx[:k])]
        for I in List:
            if I:
                # The support-size component has one surviving term at infinity.
                alive=[J for J in List if set(J)<=set(I)]
                assert alive==[I]
                assert c[I]*prod((j+3)*(-1)**j for j in I)!=0
    b=[c[tuple(idx[:k])] for k in range(n+1)]
    out=Counter()
    for sigma in permutations(idx):
        permc={I:c[tuple(sorted(sigma[j] for j in I))] for I in c}
        bp=[permc[tuple(idx[:k])] for k in range(n+1)]
        x=[b[j+1]*bp[j]/(b[j]*bp[j+1]) for j in idx]
        assert all(x)
        J=[]
        U=[]
        for k in range(1,n+1):
            row=[]
            for j in idx:
                row.append(bp[k]*prod(x[i] for i in range(k) if i!=j) if j<k else Q(0))
            J.append(row)
            target_der=sum(c[I] for I in degrees[k] if delta[I]==1)
            from_other=sum(permc[I]*prod(x[i] for i in I) for I in degrees[k] if delta[I]==1)
            U.append(target_der-from_other)
        assert all(J[j][j]==b[j+1]/x[j] and J[j][j]!=0 for j in idx)
        assert all(J[i][j]==0 for i in idx for j in range(i+1,n))
        if n<=5:
            assert det(J)==prod(J[j][j] for j in idx)
        # Exact first Taylor jet via triangular solve, and independently
        # substitute dual-number products in the scaled equations.
        dx=[]
        for j in idx:
            dx.append((U[j]-sum(J[j][k]*dx[k] for k in range(j)))/J[j][j])
        for k in range(1,n+1):
            temp=[Q(0),Q(0)]
            target=[Q(0),Q(0)]
            for I in degrees[k]:
                d=delta[I]
                if d>=2:
                    continue
                a,e=Q(1),Q(0)
                for j in I:
                    a,e=a*x[j],a*dx[j]+e*x[j]
                temp[d]+=permc[I]*a
                if d==0:
                    temp[1]+=permc[I]*e
                target[d]+=c[I]
            assert temp==target
            out["exact_triangular_regular_scaled_equations"]+=1
        out["permutation_seeds"]+=1
        out["negative_nonzero_profile_coordinates"]+=sum(t<0 for t in x)
        out["nontrivial_first_jet_profiles"]+=any(dx)
    assert out["permutation_seeds"]==factorial(n)
    return dict(dimension=n,no_infinity_supports=2**n-1,
                tied_subleading_exponents=sum(len(L)-len({delta[I] for I in L}) for L in degrees),**out)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    res=dict(status="pass",scope="exact synthetic inverse map, scale/Jacobian, elimination, and parity; not native minor or analytic-continuation proof",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             two_dimension=n2(),three_dimension=n3(),scaled=[scaled(n) for n in range(2,7)])
    data=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if opt.out:
        opt.out.write_text(data,encoding="utf-8")
    print(data,end="")


if __name__=="__main__":
    main()

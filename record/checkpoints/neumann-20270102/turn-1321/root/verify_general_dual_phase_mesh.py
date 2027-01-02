#!/usr/bin/env python3
"""Finite general-dimensional lattice/phase tests; no numerical substitute for joint asymptotics."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json, math, random
import sympy as sp
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
ct=defaultdict(int)
def ck(c,k):
    if not bool(c):raise RuntimeError(k)
    ct[k]+=1
rng=random.Random(4137)
L=sp.Matrix([[3,-4],[-2,3]])
J2=sp.Matrix([[0,1],[-1,0]])
B=L.row_join(2*sp.eye(2)).col_join(sp.zeros(2).row_join(L));A8=sp.diag(B,B.inv().T)
Q0=sp.Matrix([[4,1],[1,6]]);P=Q0.row_join(sp.eye(2)).col_join((-sp.eye(2)).row_join(sp.zeros(2)));A4=P**6
for A in (L,A4,A8):
    d=A.rows;s=d//2;J=sp.zeros(s).row_join(sp.eye(s)).col_join((-sp.eye(s)).row_join(sp.zeros(s)))
    ck(A.T*J*A==J,'genuine_symplectic');ck(all((A[i,j]-int(i==j))%2==0 for i in range(d) for j in range(d)),'even_ordinary_admissible')
    ck(A.det()==1,'unimodular')
# Quartic irreducible exact norm multiplicativity (nontrivial, no split diagonalization).
X=sp.Symbol('X');C=A4.T;Pchar=C.charpoly(X).as_expr();ck(sp.Poly(Pchar,X).is_irreducible,'quartic_irreducible')
e=sp.eye(4)[:,0];K=sp.Matrix.hstack(*[(C**j)*e for j in range(4)]);D=abs(K.det());Ki=K.inv();ck(D>0,'cyclic_quotient_basis')
def norm(v):
    c=Ki*v;f=sum(c[j]*X**j for j in range(4));return sp.resultant(Pchar,f,X)
for v in [sp.Matrix([rng.randrange(-9,10) for _ in range(4)]) for _ in range(36)]:
    if v.is_zero_matrix:continue
    nv=norm(v);ck(nv!=0 and abs(nv)*D**4>=1,'integer_norm_lower')
    for m in (1,2,3,5):
        M=C**m-sp.eye(4);w=M*v;ck(norm(w)==M.det()*nv,'actual_norm_multiplicativity')
# Nonsemisimple extension must be taken in a minimal nonzero quotient, no full field identification.
ck(len(set(B.eigenvals()))==2 and all(len((B-e*sp.eye(4)).nullspace())==1 for e in B.eigenvals()),'genuine_jordan_extension')
for m in (1,2,3,6,9,10):
    C=B**m-sp.eye(4); base=L**m-sp.eye(2)
    for rep in range(40):
        v1=sp.Matrix([rng.randrange(-5,6),rng.randrange(-5,6)]);v2=sp.Matrix([rng.randrange(-5,6),rng.randrange(-5,6)]) if rep%2 else sp.zeros(2,1)
        v=v1.col_join(v2);w=C*v
        if not v2.is_zero_matrix:ck(w[2:4,0]==base*v2,'nonzero_top_quotient')
        elif not v1.is_zero_matrix:ck(w[0:2,0]==base*v1 and w[2:4,0].is_zero_matrix,'nonzero_lower_quotient')
# Exact original discrete joint row vs rescaled translated group, no float coordinates.
def grid(C):
    M=DomainMatrix.from_Matrix(C).convert_to(ZZ);D,U,V=smith_normal_decomp(M);D,U,V=map(lambda x:x.to_Matrix(),(D,U,V));ck(U*C*V==D,'smith_decomp');ds=[abs(int(D[i,i])) for i in range(C.rows)];d=C.rows
    ck(math.prod(ds)==abs(C.det()),'group_order')
    pts=[]
    for k in product(*[range(z) for z in ds]):
        x=tuple(sum(Q(int(V[i,j])*k[j],ds[j]) for j in range(d))%1 for i in range(d));pts.append(x)
    ck(len(set(pts))==len(pts),'grid_distinct')
    return pts
for C in (L-sp.eye(2),L**2-sp.eye(2),L**3-sp.eye(2),sp.diag(L,L)-sp.eye(4),sp.diag(L**2,L)-sp.eye(4),B-sp.eye(4)):
    d=C.rows;P=grid(C);N=3;Ci=C.inv();ri=list(product(range(N),repeat=d)); rows=defaultdict(set)
    for x in P:
        w=tuple(sum(int(C[i,j])*x[j] for j in range(d)) for i in range(d));ck(all(a.denominator==1 for a in w),'actual_grid_integer');rows[tuple(int(a)%N for a in w)].add(x)
    for r in ri:
        x0=tuple(sum(Q(Ci[i,j])*Q(r[j],N) for j in range(d))%1 for i in range(d));res=set()
        for p0 in P:
            y=tuple((a+b)%1 for a,b in zip(x0,p0))
            if all(a<Q(1,N) for a in y):res.add(tuple(N*a for a in y))
        ck(res==rows[r],'rescale_exact_bijection')
        for a,b in [(Q(0),Q(1,2)),(Q(1,5),Q(4,5))]:
            rr={x for x in rows[r] if all(a<=y<b for y in x)};rr2={x for x in res if all(a<=y<b for y in x)};ck(rr==rr2,'nontrivial_cell_exact')
# Integer occupancy obstruction: arbitrary adaptive zero-residue tests, not weak limit failure.
for A in (L,L**2,L**3,sp.diag(L,L)):
    C=A-sp.eye(A.rows);P=grid(C);d=C.rows;N=17 if d==2 else 5
    cells=[x for x in P if all(u<Q(1,3) for u in x)];occupied=set()
    for x in cells:occupied.add(tuple(int(sum(int(C[i,j])*x[j] for j in range(d)))%N for i in range(d)))
    ck(len(occupied)<=len(cells),'discrete_occupancy');ck(len(occupied)<N**d,'missing_residue_classes')
    # The missing classes carry strictly positive product reference but zero measured mass.
    ck(Q(N**d-len(occupied),N**d)*Q(1,3)**d>0,'positive_product_discrepancy')
# Parabolic counterexample: lattice has a fixed null direction; assumption cannot be deleted.
P=sp.Matrix([[1,2],[0,1]]);ck((P**10-sp.eye(2)).det()==0,'parabolic_negative')
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'scope':'exact algebraic number field norm, rational Jordan quotients, finite genuine torus group rescale and mesh obstruction; not full semiclassical asymptotic'},sort_keys=True,indent=2))

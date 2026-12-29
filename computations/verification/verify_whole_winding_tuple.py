#!/usr/bin/env python3
"""Finite generalized spectral pencil and native cardinal arithmetic; not analytic QE."""
if not __debug__:raise RuntimeError("fail closed: run without -O")
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from collections import Counter
from pathlib import Path
import math, json, hashlib, sys
ct=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def mm(X,Y):return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))) for i in range(len(X)))
def mt(X):return tuple(zip(*X))
def ma(X,Y,n=1):return tuple(tuple(a+n*b for a,b in zip(u,v)) for u,v in zip(X,Y))
def I(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def O(n):return tuple((0,)*n for _ in range(n))
def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*u*det([row[:j]+row[j+1:] for row in a[1:]]) for j,u in enumerate(a[0]))
def lift(q):
    a,b,c,d=q;s=sum(x*x for x in q)
    return tuple(tuple(Q(x,s) for x in v) for v in [(a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)),(2*(b*c+a*d),a*a+c*c-b*b-d*d,2*(c*d-a*b)),(2*(b*d-a*c),2*(c*d+a*b),a*a+d*d-b*b-c*c)])
# Quaternion adjoint action computes a genuine balanced finite SU(2) test.
qs=((1,0,0,0),(2,1,0,0),(3,-1,0,0),(1,0,1,0),(2,0,0,1),(3,1,2,-1),(2,0,2,2))
Rs=list(map(lift,qs));I3=I(3)
J=((2,-1,1),(0,3,-2),(0,0,4));G=mm(mt(J),J)
def parallel(a,b):
    if not any(a) or not any(b):return True
    return all(a[i]*b[j]==a[j]*b[i] for i,j in product(range(3),repeat=2))
wrong=False
for k in range(1,5):
    for ids in combinations_with_replacement(range(len(qs)),k):
        A=O(3)
        for i in ids:
            R=Rs[i];ck(mm(mt(R),R)==I3,"actual_adjoint_quaternion_unitarity")
            T=ma(R,I3,-1);A=ma(A,mm(mt(T),T))
        L=mm(mm(mt(J),A),J)
        isbad=all(parallel(qs[i][1:],qs[j][1:]) for i,j in product(ids,repeat=2))
        ck((det(A)==0)==isbad,"whole_tuple_zero_locus_equals_one_common_axis")
        for t in (Q(0),Q(1,7),Q(1),Q(4)):
            d=det(ma(L,G,-k*t));e=det(ma(A,I3,-k*t))*det(J)**2
            ck(d==e,"generalized_energy_pencil_metric_exact")
            if det(ma(L,I3,-k*t))!=e:wrong=True
        for x in ((1,0,0),(1,2,3),(-2,1,0)):
            v=mm(J,tuple((a,) for a in x))
            ss=sum(sum((w-z)**2 for (w,),(z,) in zip(mm(Rs[i],v),v)) for i in ids)
            w=tuple((a,) for a in x)
            ck(ss==mm(mt(w),mm(L,w))[0][0],"energy_sum_of_squares_and_integral_embedding")
ck(wrong,"omitting_Gram_matrix_rejected")
# Actual polynomial winding support expression, finite dimensions do not assert asymptotic constants.
for r in (1,2,3,7,10,41,97):
    pts={(i,j) for i in range(-r,r+1) for j in range(-r,r+1)}
    ck(len(pts)==(2*r+1)**2,"literal_square_winding_cardinality")
# Simultaneous fixed line matters: each rotation has a fixed traceless axis, the pair need not.
ck(det(ma(Rs[1],I3,-1))==det(ma(Rs[3],I3,-1))==0,"separate_fixers_exist_negative_control")
def en(R):
    T=ma(R,I3,-1);return mm(mt(T),T)
ck(det(ma(en(Rs[1]),en(Rs[3])))>0,"separate_per_label_fixers_do_not_imply_tuple_bad")
root=Path(__file__).resolve().parents[2]
p=Path(sys.argv[1]) if len(sys.argv)>1 else root/'mathematics/fixed-map/native_whole_winding_tuple_double_exponential_compatible_sine2.md'
if hashlib.sha256(p.read_bytes()).hexdigest()!='e03ef005c4f02ea38a7272a7267de6f6835eff58e902ab466bd52788500fa26e':
    raise RuntimeError('Invalid exact proof source: '+p.name)
print(json.dumps({"scope":"genuine finite adjoint representation and algebra/negative controls, not numerical BGS or full QE","source":hashlib.sha256(p.read_bytes()).hexdigest(),"counts":dict(sorted(ct.items()))},indent=2,sort_keys=True))

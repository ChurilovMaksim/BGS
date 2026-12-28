#!/usr/bin/env python3
"""Independent all-grid, nonsemisimple/rank/torsion and Fourier-resonance controls.
This uses neither the main finite checker nor a prescribed generator list.
"""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import gcd
import json

def mv(a,x):
    return tuple(sum(u*v for u,v in zip(row,x)) for row in a)
def mm(a,b):
    return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*b)) for row in a)
def powm(a,n):
    b=tuple(tuple(int(i==j) for j in range(len(a))) for i in range(len(a)))
    for _ in range(n):b=mm(b,a)
    return b
def on_grid(a,m,D):
    A=powm(a,m)
    return [x for x in product(range(D),repeat=len(a)) if
            all((t-u)%D==0 for t,u in zip(mv(A,x),x))]
def mod(x,D):return tuple(t%D for t in x)
def plus(x,y,D):return tuple((a+b)%D for a,b in zip(x,y))
def words(a,x,m,D):
    def cen(z):return tuple(t-D if 2*t>=D else t for t in z)
    w=[];z=x
    for _ in range(m):
        u=mv(a,cen(z));y=mod(u,D)
        w.append(tuple((v-b)//D for b,v in zip(u,cen(y))));z=y
    assert z==x
    return tuple(w)
def folds(a,x,m,g,D):
    out=(0,)*len(a);A=powm(a,g)
    for _ in range(m//g):
        out=plus(out,x,D);x=mod(mv(A,x),D)
    return out
def mat_image_hist(G,Es,M,a,m,g,D,support):
    r=len(M[0]); dims=len(a);H=Counter()
    for xs in product(*[[x for x in G if not (support[x]&~E)] for E in Es]):
        ans=[]
        for row in M:
            first=tuple(sum(row[i]*xs[i][z] for i in range(r))%D for z in range(dims))
            ans.extend(folds(a,first,m,g,D))
        H[tuple(ans)]+=1
    return H
def grid_controls():
    # A true hyperbolic, NONsemisimple Jordan extension of C, det=1.
    J=((2,1,1,0),(1,1,0,1),(0,0,2,1),(0,0,1,1))
    # det(J^2-I)=25 and det(J^3-I)=256; an exponent 16 grid suffices
    # for the latter by checking the final count against the exact determinant.
    systems=[(J,2,25,25),(J,3,16,256),(((3,-4),(-2,3)),1,2,4),
             (((3,-4),(-2,3)),2,8,32),(((1,1),(1,0)),5,11,11)]
    num=geom=rank_nonprim=0;output={}
    for A,m,D,expected in systems:
        G=on_grid(A,m,D)
        assert len(G)==expected, (m,D,len(G),expected)
        S={x:sum((any(c)<<j) for j,c in enumerate(words(A,x,m,D))) for x in G}
        sfull=(1<<m)-1;zero=(0,)*len(A);qs=0
        # Boundary exact: when g=m, M=(1,-1), homogeneous support is literally S_E∩S_F.
        part={E:{x for x in G if not S[x]&~E} for E in range(sfull+1)}
        for e,f in product(part,repeat=2):
            assert (part[e]&part[f])==part[e&f];qs+=1
        for g in range(1,m+1):
            if m%g: continue
            P={x:folds(A,x,m,g,D) for x in G}
            fixed={x for x in G if mod(mv(powm(A,g),x),D)==x}
            assert set(P.values())==fixed
            fsize=len(G)//len(fixed)
            for coeff in [0,1,2,-3,6]:
                H=Counter(mod((coeff*t for t in u),D) for u in P.values())
                tors=sum(mod((coeff*t for t in u),D)==zero for u in fixed)
                assert H[zero]==tors*fsize
                if coeff:assert tors<=abs(coeff)**len(A)
                if coeff==2 and len(H)<len(fixed):rank_nonprim+=1
                qs+=1
            if len(G)<=40:
                # Genuine 2x2 Smith diagonal (2,3), then mix columns by a unimodular shear.
                for mat in [((2,0),(0,3)),((2,2),(0,3))]:
                    H=mat_image_hist(G,[sfull,sfull],mat,A,m,g,D,S)
                    ax=tuple([0]*(2*len(A)))
                    tors2=sum(mod((2*t for t in u),D)==zero for u in fixed)
                    tors3=sum(mod((3*t for t in u),D)==zero for u in fixed)
                    assert H[ax]==fsize**2*tors2*tors3
                    assert len(set(H.values()))==1
                    qs+=1
        num+=qs
        output[f"d{len(A)}m{m}"]={"points":len(G),"controls":qs,"word_injective":len(set(words(A,x,m,D) for x in G))==len(G)}
        assert output[f"d{len(A)}m{m}"]["word_injective"]
    assert rank_nonprim>0
    return {"grid_systems":output,"grid_checks":num,"nononto_nonprimitive_full_support":rank_nonprim}
def exact_fourier():
    # Count the actual Haar zero coefficient of a given Fourier product.
    def constant(A,a,n,r,coeff):
        v=a;t=powm(A,r)
        H={(0,0):1}
        for j in range(n):
            new=Counter()
            for u,num in H.items():
                for b,w in coeff.items():
                    z=(u[0]+b*v[0],u[1]+b*v[1]);new[z]+=num*w
            v=mv(t,v);H=new
        return H.get((0,0),0)
    L=((3,-2),(-4,3)) # literal inverse transpose
    neg=tuple(tuple(-v for v in row) for row in L)
    tests=0
    for A in [L,neg,((2,1),(1,1))]:
        for a in [(1,0),(2,-4),(0,-5)]:
            for r,d,n in ((1,1,5),(2,3,4),(2,4,4)):
                w={z:(11 if z==0 else abs(z)+1) for z in range(-d,d+1)}
                assert constant(A,a,n,r,w)==11**n
                tests+=1
    for a in [(1,0),(0,1),(-7,9)]:
        w={z:(11 if z==0 else 1) for z in range(-4,5)}
        assert constant(L,a,5,1,w)==11**5
        tests+=1
    w={-5:1,-1:1,0:8,1:1,5:1}
    resonant=Fraction(constant(L,(1,0),4,1,w),8**4)
    assert resonant==Fraction(2049,2048)
    return {"safe_band_frequency_products":tests,"degree_five_positive_kernel_n4":str(resonant)}
if __name__=="__main__":
    print(json.dumps({**grid_controls(),**exact_fourier()},sort_keys=True, indent=2))

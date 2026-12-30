#!/usr/bin/env python3
"""Exact finite bare/graph/partition constituents; not a replay of the kicked analytic contour."""
import argparse, itertools, json, math
from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
import numpy as np
import sympy as sp

def require(c,msg):
    if not bool(c):raise RuntimeError(msg)

def zeta8_sum(exps):
    out=[0]*4
    for e in exps:
        t=e%8;out[t%4]+=1 if t<4 else -1
    return tuple(out)

def four_image_identity(N,x,y):
    u=pow(8,-1,N);q=(8*u-1)//N;S=3*x*x-2*x*y+3*y*y
    direct=zeta8_sum((2*x-6*y)*ell-3*N*ell*ell for ell in range(4))
    rhs=zeta8_sum([-3*N-q*S]*2)
    return direct,rhs

def check_four_image():
    ncases=0
    for N in range(3,34,2):
        for x in range(-N,N+1):
            for y in range(-N,N+1):
                a,b=four_image_identity(N,x,y);require(a==b,'exact four-image bare chirp phase');ncases+=1
    return ncases

def cycles_to_edges(cycles):
    return [(i,j) for C in cycles for i,j in zip(C,C[1:]+C[:1])]

def H_of(k,E):
    A=np.zeros((k,k),dtype=np.int64)
    for i,j in E:A[i,j]+=1
    d=A.sum(axis=1);require(np.array_equal(d,A.sum(axis=0)) and np.all(d>=1),'positive Eulerian degrees')
    return -6*np.diag(d)+A+A.T,d

@lru_cache(None)
def slots(N,k):return np.array(list(itertools.product(range(N),repeat=k)),dtype=np.int64)

def graph_hist(N,k,E,distinct=False,signed=False):
    X=slots(N,k)
    if distinct:
        good=np.ones(len(X),dtype=bool)
        for i in range(k):
            for j in range(i):good &= X[:,i]!=X[:,j]
        X=X[good]
    q=np.zeros(len(X),dtype=np.int64)
    for edge in E:
        i,j=edge[:2];eps=edge[2] if signed else 1
        q+=eps*(-3*X[:,i]**2+2*X[:,i]*X[:,j]-3*X[:,j]**2)
    q=(pow(8,-1,N)*q)%N
    return np.bincount(q,minlength=N)

@lru_cache(None)
def cyclo(N):
    x=sp.Symbol('x');p=sp.Poly(sp.cyclotomic_poly(N,x),x);return tuple(int(c) for c in reversed(p.all_coeffs()))

def mod_cyclo(a,N):
    p=cyclo(N);out=list(map(int,a))+[0]*max(0,len(p)-1-len(a))
    for j in range(len(out)-1,len(p)-2,-1):
        q=out[j]
        for k,b in enumerate(p):out[j-len(p)+1+k]-=q*b
    return tuple(out[:len(p)-1])

def magnitude_hist(h):
    # Coefficients of |sum h_j z^j|^2 in Z[z]/(z^N-1).
    N=len(h);return [sum(int(h[i])*int(h[(i-d)%N]) for i in range(N)) for d in range(N)]

@lru_cache(None)
def parts(k):
    if k==0:return ((),)
    out=[]
    for p in parts(k-1):
        out.append(p+((k-1,),))
        for j in range(len(p)):out.append(p[:j]+(p[j]+(k-1,),)+p[j+1:])
    return tuple(out)

def mu(p):return math.prod((-1)**(len(b)-1)*math.factorial(len(b)-1) for b in p)

def quotient(E,p):
    f={v:i for i,b in enumerate(p) for v in b};return [(f[i],f[j]) for i,j in E]

def check_bare_graph():
    graphs=[(1,[(0,)]),(1,[(0,)]*3),(2,[(0,1)]),(2,[(0,1),(0,1)]),(2,[(0,1),(0,),(1,)]),(3,[(0,1,2)]),(3,[(0,1),(0,2)]),(3,[(0,1,2),(0,1),(2,)]),(4,[(0,1,2,3)]),(4,[(0,1,2,3),(0,),(1,),(2,)]),(4,[(0,1),(1,2),(2,3),(3,0)]),(4,[(0,1,2),(2,3),(3,)])]
    gcount=0;singular=0;distinct=0;quotients=0;hessian=0;norm=0
    for k,C in graphs:
        E=cycles_to_edges(C);m=len(E);H,d=H_of(k,E);det=abs(int(sp.Matrix(H.tolist()).det()))
        require(det>0,'nondegenerate negative bare edge Hessian')
        require(np.all(np.abs(H).sum(axis=1)<=8*d),'weighted Hessian alias row cap')
        require(det<=math.prod(8*int(n) for n in d),'Hadamard weighted determinant cap')
        # All principal leading minors of -H positive and stronger exact weighted gap.
        HH=-H-4*np.diag(d)
        for t in range(1,k+1):
            for I in itertools.combinations(range(k),t):
                require(sp.Matrix(HH[np.ix_(I,I)].tolist()).det()>=0,'weighted bare Hessian gap');hessian+=1
        for N in (3,5,7,9,11,15):
            X=slots(N,k);formula=pow(8,-1,N)*np.sum((X@H)*X,axis=1)%N
            h=graph_hist(N,k,E);require(np.array_equal(h,np.bincount(formula,minlength=N)),'edge formula and Hessian character histogram')
            ker=int(np.count_nonzero(np.all((X@H)%N==0,axis=1)));singular+=ker>1
            mag=magnitude_hist(h);rhs=[N**k*ker]+[0]*(N-1)
            require(mod_cyclo(mag,N)==mod_cyclo(rhs,N),'exact bare quadratic graph magnitude by kernel count');gcount+=1
            require(ker<=det,'kernel size bounded by integer Hessian determinant')
            # After normalization, squared N exponent is k-m, and determinant costs at most 8^m e^m; a simple 16^m bound suffices.
            require(ker<=16**m,'finite bare signed graph norm constant');norm+=1
            h_d=graph_hist(N,k,E,distinct=True);incl=np.zeros(N,dtype=np.int64)
            for p in parts(k):
                incl+=mu(p)*graph_hist(N,len(p),quotient(E,p));quotients+=1
            require(np.array_equal(incl,h_d),'exact bare histogram partition Mobius quotient');distinct+=1
    return gcount,singular,distinct,quotients,hessian,norm

def polynomial_product_coeff(k):
    a=[1]
    for j in range(k):
        b=[0]*(len(a)+1)
        for i,v in enumerate(a):b[i]+=v;b[i+1]+=j*v
        a=b
    return a

def check_weighted_mobius():
    coeff=0;rat=0
    for k in range(1,9):
        hist=Counter()
        for p in parts(k):hist[k-len(p)]+=abs(mu(p))
        a=polynomial_product_coeff(k)
        require(a==[hist[e] for e in range(k+1)],'weighted Mobius insertion polynomial');coeff+=k+1
        for t in (Q(0),Q(1,17),Q(1,3),Q(1),Q(2)):
            require(sum(v*t**e for e,v in hist.items())==math.prod(1+j*t for j in range(k)),'weighted Mobius exact rational specialization');rat+=1
    return coeff,rat

def check_partitions():
    encoded=0;bounds=0;gen=0
    for m in range(1,10):
        by_k={k:set() for k in range(1,m+1)}
        for p in parts(m):
            k=len(p);reps=tuple(min(b) for b in p);f={v:i for i,b in enumerate(p) for v in b};marks=tuple(f[i] for i in range(m) if i not in reps);code=(reps,marks)
            require(code not in by_k[k],'minimal representative partition injection');by_k[k].add(code);encoded+=1
        for k,enc in by_k.items():
            require(len(enc)<=math.comb(m,k)*k**(m-k),'representative partition bound')
            require(len(enc)*math.factorial(k)<=k**m,'surjection Stirling bound');bounds+=1
    for k in range(1,12):
        # Independent coefficient of (1-x)^(-k-1) by convolution of k+1 geometric series.
        a=[1]+[0]*24
        for _ in range(k+1):
            a=[sum(a[:e+1]) for e in range(len(a))]
        for e,v in enumerate(a):require(v==math.comb(k+e,k),'full length binomial generating coefficient');gen+=1
    return encoded,bounds,gen

def check_mixed_counterexample():
    n=0
    E=[(0,1,1),(1,0,1),(0,1,-1),(1,0,-1)]
    for N in (3,5,9,11,15,21):
        h=graph_hist(N,2,E,signed=True);require(h[0]==N*N and np.count_nonzero(h)==1,'mixed opposite-shore exact phase cancellation');require(Q(int(h[0]),N*N)==1,'mixed graph normalized value one');n+=1
    # For any putative fixed D, choose odd N>D^4 to contradict the mixed version.
    for D in (2,3,7,100,1000):
        N=D**4+1+(D**4%2);require(N%2==1 and Q(D**4,N)<1,'mixed graph asymptotic counterexample');n+=1
    return n

def adverse(mode):
    if mode=='bad-image':
        N=3;x=0;y=1;a,b=four_image_identity(N,x,y);wrong=zeta8_sum([-3*N]*2);require(a==wrong,'wrong bare image phase')
    if mode=='bad-loop':
        H,d=H_of(1,[(0,0)]);require(H[0,0]==-6,'wrong loop Hessian diagonal')
    if mode=='bad-mobius':
        k=4;require(sum(abs(mu(p))*Q(1,3)**len(p) for p in parts(k))==math.prod(1+Q(j,3) for j in range(k)),'wrong weighted Mobius exponent')
    if mode=='bad-partition':require(sum(len(p)==2 for p in parts(5))<=math.comb(5,2),'missing assignment multiplicity')
    if mode=='bad-mixed':
        D=3;N=101;require(Q(1)<=Q(D**4,N),'invalid mixed graph stationary bound')
    raise RuntimeError('invalid implementation did not fail')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['bad-image','bad-loop','bad-mobius','bad-partition','bad-mixed']);a=p.parse_args()
    if a.adverse:adverse(a.adverse)
    g,s,d,q,h,n=check_bare_graph();w,r=check_weighted_mobius();p,b,x=check_partitions()
    print(json.dumps(dict(bare_four_image_phases=check_four_image(),bare_gauss_graphs=g,singular_graphs=s,distinct_histograms=d,quotient_graph_histograms=q,weighted_hessian_principal_minors=h,bare_signed_norm_bounds=n,weighted_mobius_coefficients=w,weighted_mobius_rational_specializations=r,partition_encodings=p,partition_count_bounds=b,length_generating_coefficients=x,mixed_negative_controls=check_mixed_counterexample()),indent=2,sort_keys=True))

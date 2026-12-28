#!/usr/bin/env python3
"""Exact independent prime maximal-charge and repeated all-unit count controls."""
from itertools import combinations
from collections import defaultdict,Counter
from math import factorial,comb,prod
from fractions import Fraction as F
import argparse,json
p=argparse.ArgumentParser();p.add_argument('--wrong-root-multiplicity',action='store_true');a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
def cyclic_hist(S,p):
    # Held-Karp dynamic programming through paths rooted at smallest site.
    # No enumeration of cyclic permutations; exact native edge actions.
    m=len(S);root=S[0];inv=pow(8,-1,p)
    def edge(x,y):return -inv*(3*x*x-2*x*y+3*y*y)%p
    C={(1,root,0):1}
    for _ in range(m-1):
        D=defaultdict(int)
        for (mask,x,h),w in C.items():
            for j,y in enumerate(S):
                if not mask>>j&1:D[mask|(1<<j),y,(h+edge(x,y))%p]+=w
        C=D
    H=[0]*p
    for (mask,x,h),w in C.items():H[(h+edge(x,root))%p]+=m*w if not a.wrong_root_multiplicity else max(1,m-1)*w
    ck(sum(H)==factorial(m),'rooted cycle multiplicity')
    return H
def falling(p,k):return prod(range(p-k+1,p+1))
def count_formula(p,m):
    T0=falling(p,2*m);T1=(-1)**m*factorial(m)*p*prod(p-j for j in range(m+1,2*m))
    ck((T0+(p-1)*T1)%p==0,'formula integral')
    return (T0+(p-1)*T1)//p
rows=[];cycles=0;npairs=0;convs=0
for p in (5,7,11,13,17):
 for m in range(1,min(5,(p-1)//2)+1):
    occ={}
    for S in combinations(range(p),m):
        h=cyclic_hist(S,p);occ[S]=[(i,w) for i,w in enumerate(h) if w];cycles+=1
    H=[0]*p
    # Generate disjoint complement sets, eliminating unrelated pair scans.
    for S,h in occ.items():
        comp=[j for j in range(p) if j not in S];s=sum(S)%p
        for T in combinations(comp,m):
            if sum(T)%p!=s:continue
            npairs+=1
            for q,v in h:
                for r,w in occ[T]:
                    H[(q-r)%p]+=v*w;convs+=1
    C=sum(H);ck(C==count_formula(p,m),'root-of-unity count formula')
    ck(all(x%p==0 for x in H),'translation quotient integer')
    Z=[x//p for x in H]
    ck(sum(Z)%p==factorial(2*m-1)*(sum(pow(j,-1,p) for j in range(1,m+1))-1)%p,'prime residue')
    Q={pow(j,2,p) for j in range(1,p)};N=set(range(1,p))-Q
    c,b,z=Z[0],Z[min(Q)],Z[min(N)]
    ck(all(Z[i]==b for i in Q) and all(Z[i]==z for i in N),'square classes')
    if p%4==3:ck(b==z,'swap symmetry')
    rows.append({'p':p,'m':m,'count':C,'quotient_histogram':Z,'square_classes':[c,b,z],'norm4':(2*c-b-z)**2-p*(b-z)**2})
# Independent exact repeated-slice count using dynamic addition of site
# occupancies with binomial ordering factors. All h included, no fixed
# charge-site assumption in the dynamic computation.
def mul(x,y,M):
    t=[F(0)]*(M+1)
    for i,v in enumerate(x):
        for j,w in enumerate(y[:M+1-i]):t[i+j]+=v*w
    return t
def power(x,n,M):
    t=[F(1)]+[F(0)]*M
    for _ in range(n):t=mul(t,x,M)
    return t
def inverse(x,M):
    v=[F(1)]
    for j in range(1,M+1):v.append(-sum(x[i]*v[j-i] for i in range(1,j+1)))
    return v
slice_rows=[];ntrans=0
for p,M in ((5,4),(7,6),(11,7)):
    D={(0,0,0,0,0):1}
    for site in range(p):
        E=defaultdict(int)
        for (np,nm,hp,hm,d),w in D.items():
            for i in range(M-np+1):
                for j in range(max(0,i-1),min(i+1,M-nm)+1):
                    c=i-j
                    E[np+i,nm+j,hp+int(c==1),hm+int(c==-1),(d+c*site)%p]+=w*comb(np+i,i)*comb(nm+j,j);ntrans+=1
        D=E
    J=[F(1,factorial(i)**2) for i in range(M+1)];Jp=[F(1,factorial(i)*factorial(i+1)) for i in range(M+1)]
    frac=mul(Jp,inverse(J,M),M)
    for m in range(1,M+1):
        for h in range(1,min(m,(p-1)//2)+1):
            r=m-h
            computed=D[m,m,h,h,0]
            base=count_formula(p,h)
            reppoly=mul(power(Jp,2*h,M),power(J,p-2*h,M),M)
            expected=F(base*factorial(m)**2,factorial(h)**2)*reppoly[r]
            ck(computed==expected,'exact all-unit repeated slice count')
            ck(computed%p==0,'translation quotient divisibility')
            poly=power(frac,2*h,M)[r]
            coeff=F(factorial(2*h-1)*factorial(m)**2,factorial(h)**2)*poly
            hmod=(sum(pow(j,-1,p) for j in range(1,h+1))-1)%p
            pred=coeff.numerator*pow(coeff.denominator,-1,p)*hmod%p
            ck(computed//p%p==pred,'prime repeated formula')
            slice_rows.append({'p':p,'m':m,'h':h,'count':computed,'quotient_residue':computed//p%p,'predicted':pred})
print(json.dumps({'maximal':rows,'rooted_cycle_dp_rows':cycles,'balanced_disjoint_pairs':npairs,'exact_convolution_products':convs,'repeated_slice_fixtures':slice_rows,'repeated_dynamic_transitions':ntrans,'scope':'Finite exact bare maximal and repeated unit-charge residues; physical nonvanishing requires source algebraic-time theorem; no physical magnitude, full sum or asymptotic result.'},indent=2))

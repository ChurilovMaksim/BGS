#!/usr/bin/env python3
"""Exact finite nonnative checks. No asymptotic or Lie classification is verified here."""
import itertools
import json
import sys
from fractions import Fraction as F

if not __debug__ or sys.flags.optimize:
    raise SystemExit("FAIL: optimization disables this evidence path")

def need(found, title):
    if not found:
        raise ArithmeticError(title)

def build(a,b):
    # Direct projector matrix elements <s|P_{ij}|t> from four genuine permutations.
    signs=list(itertools.product([1,-1],repeat=2))
    n=a*b
    dims=[a*(a+v)*b*(b+w)//4 for v,w in signs]
    spin={(i*a+k,j*b+l):(i,j,k,l) for i in range(a) for k in range(a) for j in range(b) for l in range(b)}
    pops=lambda x:(x[0]==x[1]==0)+(x[2]==x[3]==0)
    # Store trace times 16*625; real part comes from exact averaging D and D*.
    count=[[0]*4 for _ in range(4)]
    for s in spin.values():
        i,j,k,l=s; image=[s,(k,j,i,l),(i,l,k,j),(k,l,i,j)]
        tr={}
        for i_sign,(v,w) in enumerate(signs):
            for t,coef in zip(image,(1,v,w,v*w)):
                tr.setdefault(t,[0,0,0,0])[i_sign]+=coef
        for t,co in tr.items():
            ds=abs(pops(s)-pops(t))
            c=(625,600,527)[ds]
            for m in range(4):
                for v in range(4):
                    count[m][v]+=co[m]*co[v]*c
    A=[[F(count[i][j],16*625*dims[i]) for j in range(4)] for i in range(4)]
    for row in A:
        need(sum(row)==1 and min(row)>=0,"projector positivity and conservation")
    need(sum(dims)==n*n,"dimension")
    for p in (F(0),F(1,317),F(1,2),F(1)):
        T=[[p*x+(1-p)*(i==j) for j,x in enumerate(row)] for i,row in enumerate(A)]
        for sign in (-1,1):
            ids=[j for j,(u,v) in enumerate(signs) if u*v==sign]
            c=F(b+sign*a,n+sign)
            X=[(v-c if v*w==sign else 0) for v,w in signs]
            need(sum(d*r for d,r in zip(dims,X))==0,"complement mean")
            need(sum(d for d,x in zip(dims,X) if x)!=0,"nonempty")
            need(sum(d for d,x in zip(dims,X) if x)==n*(n+sign)//2,"full sign rank")
            rate=F(2)*p*F(2,25)*F(n+sign,n*(a+1)*(b+1))
            for i,row in enumerate(T):
                need(sum(z*y for z,y in zip(row,X))==(1-rate)*X[i],"independent eigenpair")
            need(sum(T[i][j] for i in ids for j in ids if i==j)==2-rate,"two dimensional sign trace")
            # Negatives: swapping the sign / extra dimension factor changes true rate.
            if p:
                for wrong in (F(2)*p*F(2,25)*F(n-sign,n*(a+1)*(b+1)),rate/n):
                    need(any(sum(T[i][j]*X[j] for j in range(4))!=(1-wrong)*X[i] for i in ids),"bad eigenvalue not detected")
        for i,j in itertools.product(range(4),repeat=2):
            need(dims[i]*T[i][j]==dims[j]*T[j][i],"self-adjoint trace weighting")
    return n*n

def main():
    grid=[(a,b) for a in range(2,7) for b in range(2,7)]+[(3,9),(2,11),(2,17)]
    vec=sum(build(*x) for x in grid)
    h=F(2,25)
    need(h==1-2*F(24,25)+F(24,25)**2+F(7,25)**2,"unit rotation")
    need(4*F(1,1000)**2<h and 4*F(1,1000)**2<(2*F(7,25))**2,"disjoint clusters")
    limits=0
    for a in (2,3,7,41):
        for k in range(1,28):
            b=41**k; n=a*b
            for sign in (1,-1):
                scaled=2*h*F(n+sign,(a+1)*(b+1))
                need(abs(scaled-2*h*F(a,a+1))<=2*h/F(b+1),"rational Heisenberg rate")
                limits+=1
    print(json.dumps({"result":"PASS","law":"nonnative","exact_sign_decompositions":8*len(grid),
          "direct_two_body_basis_cases":vec,"dimension_pairs":len(grid),"direct_label_phase_choices":4,
          "rational_large_tower_scalings":limits,"bad_rate_controls":12*len(grid),
          "scope":"integer projector entries, rational phase, balanced Markov matrix and sign eigenpairs; not Lie classification or native dynamics"},sort_keys=True))
if __name__=="__main__": main()

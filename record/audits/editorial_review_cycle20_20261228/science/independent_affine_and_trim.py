"""Finite exact affine Fourier/covariance-trimming interfaces, TRACE1817."""
import itertools
from fractions import Fraction as F
from collections import Counter
import json
from math import gcd
import sys


def require(cond, msg):
    if not cond:
        raise ArithmeticError(msg)


# Affine signed sum of four residues modulo m. Pure exact residue histograms;
# an off-diagonal character is uniform over a nontrivial cyclic subgroup coset.
cases=0;points=0
for m in range(2,8):
    for k in (0,1,m-1):
        for a,b,c,d in itertools.product(range(m),repeat=4):
            # Character convention a*x+b*y-c*u-d*v, v=x+y-u-k.
            coeff=(a-d,b-d,d-c)
            if "--bad-sign" in sys.argv:
                coeff=(a-d,b-d,d+c)
            const=d*k%m
            h=Counter((coeff[0]*i+coeff[1]*j+coeff[2]*l+const)%m
                      for i,j,l in itertools.product(range(m),repeat=3))
            if a==b==c==d:
                require(h=={const:m**3},"exact diagonal character")
            else:
                g=gcd(m,*coeff)
                require(g<m,"noncommon character nontrivial")
                expected={ (const+g*i)%m:m*m*g for i in range(m//g) }
                require(h==expected,"geometric subgroup cancellation")
            cases+=1;points+=m**3


# Exact diagonal positive conditional states and a finite tight outgoing
# frame (each basis projector repeated d times), d=N^2. The model tests
# positivity, convex average, trimming, retained trace and operator caps.
trim_cases=0
for N in (3,4,5):
    d=N*N;w=F(1,d*d)
    for heavy in (1,2,3,d//2):
        distributions=[]
        for i,j in itertools.product(range(d),repeat=2):
            # For a designated outgoing basis sector, all repeated cells
            # have concentrated incoming state. Else vary the density.
            mass=F(1) if i<heavy else F(1,d)
            v=[(1-mass)/(d-1)]*d
            v[0 if i<heavy else j]=mass
            require(sum(v)==1 and min(v)>=0,"conditional PSD trace one")
            distributions.append((i,v,max(v)))
        q=sum(w*r for _,_,r in distributions)
        require(0<q<=1,"positive q")
        for mode in ("sqrt","fixed"):
            if mode=="sqrt": keep=[(i,v,r) for i,v,r in distributions if r*r<=q]
            else:keep=[(i,v,r) for i,v,r in distributions if r<=4*q]
            if "--bad-trim" in sys.argv:keep=distributions
            retained=len(keep)*w;lost=1-retained
            if mode=="sqrt":require(lost*lost<=q,"vanishing mass budget")
            else:require(lost<=F(1,4),"fixed mass budget")
            blocks=[[F(0)]*d for _ in range(d)]
            for i,v,r in keep:
                blocks[i]=[x+w*y for x,y in zip(blocks[i],v)]
            require(sum(sum(row) for row in blocks)==retained,"retained trace")
            largest=max(x for row in blocks for x in row)
            if mode=="sqrt":require((d*largest)**2<=q,"improved sqrt cap")
            else:require(d*largest<=4*q,"improved fixed cap")
            rank_cap_numerator=retained
            # Spectral-projector extraction bound reduces to trace <= rank times cap.
            nonzero_count=sum(x>0 for row in blocks for x in row)
            require(rank_cap_numerator<=nonzero_count*largest,"trace/rank cap")
            trim_cases+=1
print(json.dumps({"result":"PASS","finite_affine_character_cases":cases,
                  "finite_affine_point_evaluations":points,"exact_conditional_trim_cases":trim_cases,
                  "scope":"finite cyclic Fourier annihilator, diagonal positive conditional covariances and Markov/trace bounds; no atomlessness, mixing, or quantum asymptotic"},indent=2))

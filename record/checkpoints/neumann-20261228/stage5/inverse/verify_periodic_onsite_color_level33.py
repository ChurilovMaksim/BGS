#!/usr/bin/env python3
"""Exact rational actual-native guards and a distinct explicit periodic-template assay.
Native N=41^33 uses the registered same-seam inequalities, never a dense diagonalization.
"""
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt
import random,json

def need(ok,msg):
 if not ok:raise ArithmeticError(msg)

def true_guards():
 p=41; D=Q(p,5); T=5*p**32; N=p**33; kap=Q(N,10**80)**2*T; pi=Q(314159,100000)
 need(kap<Q(56467,10**6),'physical kappa');b2=(D/(2*pi))**2*Q(45,100)**2*D*kap
 need(b2<Q(4,10)**2,'actual regular unfolded shift can be retained');need(Q(605,10**4)**2>Q(366,10**5),'local RMS to dominant')
 true=Q(76638,10**6);need((true-Q(1614,10**5))**2>Q(366,10**5),'same-seam actual to dominant')
 need((Q(707109,10**6)-Q(1,p**13))**2>Q(1,2),'directed high-strip Cauchy')
 bs=8*Q(8,10)*Q(707109,10**6)/(D*p);ss2=2/(D*p**2)*(D/(2*pi))**2*Q(9,10)**2*kap/p
 need(bs<Q(13461,10**6) and ss2<Q(526,10**6)**2,'rank-sensitive actual Bessel/singular charges')
 e=Q(1325,N);target=Q(1,10**20);need(target>Q(4,10)*e and (target-Q(4,10)*e)**2>Q(294,1000)**2*e,'five deepest old cells')
 W=Q(906251,10**7);d=Q(181591,10**6)
 need(true+Q(13461,10**6)+Q(526,10**6)+target<W,'complete movement budget')
 need(128*Q(1,p**5)/(pi*pi)<Q(34,100000)**2 and 2*W+Q(34,100000)<d,'mass deletion only after entire signed onsite transfer')
 need(Q(1,2)-d>Q(3184,10000) and 1-3*d>Q(4552,10**4),'native measurements integer endpoints')
 room=Q(317,1000)-Q(1,4)-6*Q(553,10**5);need(room>0 and room**2>Q(213,10**4)**2*Q(5,2),'reference triple')
 return dict(W_upper=str(W),d_upper=str(d),bessel_upper_rational=str(bs),singular_upper_sq=str(ss2),physical_sine_overlap_margin=str(Q(1,2)-d-Q(290,1000)))

def actual_classes():
 p=41; H={pow(37,j,41) for j in range(5)};mH={-h%p for h in H};C={i:set() for i in range(p)}
 for z in range(2,p):
  c=(-98*z*pow((z-1)**2,-1,p))%p
  name='sing' if z==p-1 else 'diag' if z in H else 'off' if z in mH else 'pair'
  C[c].add(name)
 C[0]={'old'};need(all(len(v)<=1 for v in C.values()),'no inconsistent source grouping');cat={j:next(iter(v),'empty') for j,v in C.items()}
 need(Counter(cat.values())==Counter(old=1,sing=1,diag=2,off=2,pair=15,empty=20),'all true p=41 branch classes');need({i for i in C if C[i]=={'diag'}}=={37,20} and {i for i in C if C[i]=={'off'}}=={2,5},'diagonal and opposite-port Bessel classes')
 p=41;T=5*p**32;N=p**33;shift=p**4;h=Q(p**5,5);D=Q(p,5);rng=random.Random(413321595);tests=0;deep=0
 def true_rank(j): return 8*sum(j%p**a==0 for a in range(33))+int(j==0)
 def fast(j):return 8*sum(j%p**a==0 for a in range(5))
 def tags(j,n):return (n-4,2,2) if cat[j%p] in ('old','pair') else (n,0,0)
 for j in [rng.randrange(T) for _ in range(13000)]+[d*p**v%T for v in range(33) for d in range(1,11)]+[0]:
  z=(j+shift)%T;a=tags(j,fast(j));b=tags(z,fast(z));full=tags(j,true_rank(j));need(a==b and a[1:]==full[1:] and full[0]>=a[0]>=0 and true_rank(j)<=265,'periodic shifted tags actually lie in true rank');tests+=1;deep+=j%p**32==0
 counts=8*sum(T//p**a for a in range(5));need(counts+N//p**5==N and shift*D==h and T%shift==0,'no invisible mass/period wrap');need(8*sum(T//p**a for a in range(33))+1==N,'full Cartan multiplicity')
 # Counter-control: the full template itself is NOT periodic; slow ranks at j=0, p^4 differ.
 need(tags(0,true_rank(0))!=tags(shift,true_rank(shift)),'all-level periodic trap');need(64*Q(39,100)/(D*p)>Q(7,100),'discarding the 64 generic regular shifts alone loses >.07 mean if b>.39');need((D/Q(44,7))**2*Q(45,100)**2*D*Q(N,10**80)**2*T>Q(39,100)**2,'actual b>.39')
 return dict(actual_p41_classes=dict(sorted(Counter(cat.values()).items())),actual_fast_tag_checks=tests,deepest_tag_tests=deep,negative_controls=2)
if __name__=='__main__':print(json.dumps({**true_guards(),**actual_classes()},sort_keys=True))

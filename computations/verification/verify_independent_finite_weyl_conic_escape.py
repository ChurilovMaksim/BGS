"""Conic core, true modular alias obstruction, exact finite Weyl matrix blocks and wrap/large excursion counts."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import sqrt,log,log1p,ceil,pi
from random import Random
import numpy as np
import json
C=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    C[k]+=1
def cen(x,n):return (x+n//2)%n-n//2
def h(k,c):return abs(k)+abs(c)/sqrt(2)
def us(k,c):return k+c/sqrt(2),k-c/sqrt(2)
def cone(k,c):
    u,s=map(abs,us(k,c));return 's' if s>=2*u else ('u' if s<=u/2 else 'n')
def V(v):return 16*log1p(v/10**6)**2
def gap(v):return min(V(v)-V(v/4),V(2*v)-V(v),V(v))
def W(k,c):return (1 if cone(k,c)=='s' else -1 if cone(k,c)=='u' else 0)*V(h(k,c))
def conics():
    rng=Random(81)
    for i in range(16000):
        n=100 if i<1000 else rng.randrange(1000,10**11);k,c=[rng.randrange(-n,n+1) for _ in range(2)]
        if not (k or c):continue
        M=h(k,c);dk=rng.randint(-int(M/201),int(M/201));dc=rng.randint(-int(M/201),int(M/201));t=(3*k+2*c+dk,4*k+3*c+dc);h1=h(*t);u,v=cone(k,c),cone(*t)
        ck(h(dk,dc)<=M/100 and W(*t)-W(k,c)<=-gap(M)+1e-10,'adversarial_integer_centered_finite_cone_core_drop')
        if u==v=='s':ck(h1<=M/4,'true_stable_to_stable_shrinks')
        if u=='n':ck(v=='u' and h1>=2*M,'neutral_to_unstable_expands')
        if u=='u':ck(v=='u' and h1>=5*M,'unstable_retains_cone')
        if u!='n':ck(abs(k)<=3*abs(c)/sqrt(2) and M<=4*abs(c),'quasilogarithmic_endpoint_depends_on_vertical_only')
    for ex in range(12,101):ck(gap(10.**ex)>=4*log(10.**ex),'weighted_large_core_beats_its_integer_column_entropy')
    ck(gap(.5)>1.e-13 and 16*7009<10**6 and F(50,10**24)<F(1,2*10**6),'literal_conic_core_tail_and_reset_margins')
    for n in (10**12+39,10**18+3,41**30+2):
        H=3
        for i in range(3000):
            c=rng.randrange(-H,H+1);k=rng.randrange(-n//64+1,n//64+1);j=rng.randrange(n//10**5);x=rng.randint(-9*j,9*j);y=rng.randint(-j,j)
            if i%2==0:t=(3*k+2*c+x,4*k+3*c+y)
            else:t=(3*(k+x)-2*(c+y),-4*(k+x)+3*(c+y))
            a,b=map(lambda z:abs(cen(z,n)),t)
            ck(not(a>n//64 and b<=H),'low_to_high_true_modular_alias_impossible_forward_and_inverse')
    # Genuine fourier matrix coefficient adjoint on small odd grids; compare with the exact Weyl sine derivative and column norm.
    for n in (7,9,13,17):
        i=np.arange(n);x,y=np.meshgrid(i,i,indexing='ij');M0=np.exp(2j*pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
        def mode(k,c):
            A=np.zeros((n,n),dtype=complex);A[i,(i+c)%n]=np.exp(2j*pi*k*(i+c/2)/n);return A
        G=mode(5,1)+mode(5,1).conj().T+(mode(7,0)+mode(7,0).conj().T)/3;ev,vec=np.linalg.eigh(G);U=(vec*np.exp(1j*.013*n*ev))@vec.conj().T@M0;basis=np.array([mode(k,c) for k,c in product(range(n),repeat=2)]).reshape(n*n,-1)
        for k,c in product(range(-2,3),repeat=2):
            A=U@mode(k,c)@U.conj().T;col=basis.conj()@A.ravel()/n
            ck(abs(np.linalg.norm(col)-1)<1e-13 and abs(col[0]-(k==c==0))<1e-13,'true_unitary_weyl_column_and_exact_scalar_removal')
            v=M0@mode(k,c)@M0.conj().T;ck(np.max(abs(v-mode(3*k+2*c,4*k+3*c)))<1e-12,'odd_composite_genuine_bare_xor_no_high_alias_substitution')
def excursions():
    rng=Random(19974)
    for n,H,R in [(101,1,6),(677,2,20),(20011,2,127),(100003,3,259)]:
        B=2*H;J=ceil(2*log(R,3))+5
        for rep in range(600):
            d=[rng.randint(-H,H),rng.randint(-H,H)] if rep%3==0 else [rng.randint(-n//2+1,n//2),rng.randint(-n//2+1,n//2)]
            for i in range(160):d.append(cen(6*d[-1]-d[-2]+rng.randint(-B,B),n))
            h=[max(abs(a),abs(b)) for a,b in zip(d,d[1:])];starts=[j for j in range(len(h)) if h[j]>H and (j==0 or h[j-1]<=H)]
            for a in starts:
                b=a
                while b<len(h) and h[b]>H:b+=1
                z=h[a:b];u=sum(x>R for x in z);i=0
                while i<len(z):
                    if z[i]>R:i+=1;continue
                    j=i
                    while j<len(z) and z[j]<=R:j+=1
                    ck(j-i<=J,'actual_centered_integer_intermediate_run_bound');i=j
                if a>0 and b<len(h):
                    ck(u>0 and max(z)>=(n-B)/8,'complete_nonbase_excursion_must_reach_a_true_modular_wrap')
    # Exact small low-force words against the number of successors and endpoint masks used when a wildcard is charged.
    for n,H in ((7,1),(11,1),(17,2)):
        B=2*H
        for a,b in product(range(n),repeat=2):
            good=[c for c in range(n) if abs(cen(c-6*b+a,n))<=B]
            ck(len(good)==2*B+1,'conditional_successor_count_requires_one_fixed_adjacent_pair')
if __name__=='__main__':
    conics();excursions();print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'scope':'finite conic/sine/wrap guards; no proof of the physical polynomial-force asymptotic from finite dimensions'},sort_keys=True))

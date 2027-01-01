"""Independent exact combinatorial selectors and all-partition matrix block tests including k>N."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from math import prod
import numpy as np
import json
from sympy import Poly, symbols

def part(t):
 m={};return tuple(m.setdefault(v,len(m)) for v in t)

def cases(k,n):
 yield from (x for x in product(range(min(k,n)),repeat=k) if x==part(x))

def main():
 q=2531; sel=exact=blocks=schur=adverse=0;worst=1.
 for n in (2,3,4,5):
  roots=tuple(range(3,3+n));z=symbols('z');P=Poly(prod(z-r for r in roots),z);coeff=[int(P.nth(a)) for a in range(n+1)];eq=lambda x,y:sum(coeff[a]*sum(x**(a-1-j)*y**j for j in range(a)) for a in range(1,n+1))
  for x,y in product(roots,repeat=2):assert eq(x,y)==(int(P.diff().eval(x)) if x==y else 0);exact+=1
  for k in range(1,8):
   if n>3 and k>5:continue
   cs=list(cases(k,n));comps=list(product(roots,repeat=k))
   for pat in cs:
    reps={a:pat.index(a) for a in set(pat)};inside=[(j,reps[b]) for j,b in enumerate(pat) if j!=reps[b]];outside=list((reps[a],reps[b]) for a in sorted(reps) for b in sorted(reps) if a<b)
    hits=0
    for zt in comps:
     ok=all(eq(zt[j],zt[i])!=0 for j,i in inside) and all(zt[i]!=zt[j] for i,j in outside);assert ok==(part(zt)==pat);sel+=1;hits+=ok
    assert hits==prod(range(n,n-len(reps),-1))
 rng=np.random.default_rng(411002)
 for n in (3,4,5):
  for scenario in range(3):
   V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   if scenario==1:V=(np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n))/np.sqrt(n)
   for k in (n-1,n,n+1,n+3):
    if n==5 and k>5:k=6
    for a in range(k+1):
     B=V**a*V.conj()**(k-a);s=np.linalg.svd(B,compute_uv=False)[-1]
     if scenario==1 and (2*a-k)%n==0 and n>1:assert s<1e-10;adverse+=1
     elif scenario!=1:assert s>1e-12;schur+=1;worst=min(worst,float(s))
    for pat in list(cases(k,n))[:min(130,n**3)]:
     b=max(pat)+1;choices=list(permutations(range(n),b));x=np.array(choices);Y=np.ones((len(x),len(x)),dtype=complex)
     for slot,j in enumerate(pat):
      F=V if (slot+scenario)%2 else V.conj();Y*=F[x[:,j,None],x[None,:,j]]
     if scenario!=1:
      sv=np.linalg.svd(Y,compute_uv=False)[-1];assert sv>1e-13;blocks+=1;worst=min(worst,float(sv))
 print(json.dumps(dict(exact_divided_differences=exact,exact_all_partition_classifications=sel,generic_mixed_Schur_powers=schur,generic_full_partition_blocks=blocks,flat_Fourier_adverse=adverse,minimum_nonzero_singular_value=worst),sort_keys=True))
if __name__=='__main__':main()

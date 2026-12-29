"""Finite discrete LP against exact quantile duality, atom and normalization
mutants, exact Haar trace/LIS permutation formulas, positive tilt diagnostics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools, math, random, json
from bisect import bisect_left
from collections import Counter
import mpmath as mp
ct=Counter();rng=random.Random(91045)
def solve(Z,p,L,pos):
    lo=0 if pos else -L
    best=None
    # All volume-constrained vertices have at most one non-bound coordinate.
    for j in range(len(Z)):
        rest=[i for i in range(len(Z)) if i!=j]
        for bits in itertools.product((lo,L),repeat=len(rest)):
            w=[None]*len(Z)
            for i,b in zip(rest,bits):w[i]=b
            w[j]=(1-sum(p[i]*w[i] for i in rest))/p[j]
            if not lo<=w[j]<=L:continue
            val=sum(z*wi*pi for z,wi,pi in zip(Z,w,p))
            best=val if best is None else max(best,val)
            ct['feasible_exact_LP_vertices']+=1
    dual=min(t+L*sum(pi*(max(0,z-t) if pos else abs(z-t)) for pi,z in zip(p,Z)) for t in (Q(0),*Z))
    assert best==dual
    return best
for n in range(2,7):
 for _ in range(26):
    Z=[Q(rng.randrange(9),rng.randrange(1,5)) for i in range(n)]
    x=[rng.randrange(1,9) for i in range(n)];p=[Q(t,sum(x)) for t in x]
    for L in (Q(1),Q(3,2),Q(3),Q(8)):
        hs=solve(Z,p,L,False);hp=solve(Z,p,L,True)
        assert hs>=hp>=sum(u*v for u,v in zip(Z,p))
        ct['exact_both_cap_comparisons']+=1
# Extended multiple atom blocks: not allowed to throw out the tied mass.
assert solve([Q(0),Q(1),Q(9)],[Q(1,8),Q(3,4),Q(1,8)],Q(2),False)==Q(13,4)
def partition(n,high=None):
 if not n:yield ();return
 for a in range(min(n,n if high is None else high),0,-1):
  for tail in partition(n-a,a):yield (a,)+tail
def syts(lam):
 k=sum(lam);hook=1
 for i,n in enumerate(lam):
  for j in range(n):
   hook*=n-j+sum(m>j for m in lam[i+1:])
 return math.factorial(k)//hook
def lis(perm):
 t=[]
 for v in perm:
  j=bisect_left(t,v)
  if j==len(t):t.append(v)
  else:t[j]=v
 return len(t)
for k in range(10):
 h=Counter(lis(perm) for perm in itertools.permutations(range(k)))
 for N in range(1,10):
  kr=math.factorial(k);cnt=sum(v for n,v in h.items() if n<=N)
  assert cnt==sum(syts(lam)**2 for lam in partition(k) if len(lam)<=N)
  nr=N+1
  bound=Q(math.comb(k,nr),math.factorial(nr)) if k>=nr else 0
  assert 1-Q(cnt,kr)<=bound
  ct['exact_permutation_Haar_moments_and_tail_bounds']+=1
 ct['enumerated_permutations']+=sum(h.values())
mp.mp.dps=55
for N in (3,7,12):
 for a in (mp.mpf('.7'),mp.mpf('1.5'),mp.mpf(3)):
  th=a*a/4
  mg=mp.det(mp.matrix([[mp.besseli(i-j,a) for j in range(N)] for i in range(N)]))
  ratio=mg/mp.exp(th)
  assert 1+mp.mpf('1e-49')>=ratio>=1-th**(N+1)/mp.factorial(N+1)**2-mp.mpf('1e-47')
  ct['positive_Haar_determinant_tilt_tests']+=1
for L in (mp.mpf(1),mp.mpf('1.05'),2,8,mp.mpf('1e5')):
 ts=mp.log(2*mp.mpf(L)/(L+1));tp=mp.log(L)
 hs=ts+L*mp.quad(lambda x:mp.fabs(x-ts)*mp.exp(-x),[0,ts,mp.inf])
 hp=tp+L*mp.quad(lambda x:(x-tp)*mp.exp(-x),[tp,mp.inf])
 assert abs(hs-(1+(L+1)*ts))<mp.mpf('1e-44') and abs(hp-1-tp)<mp.mpf('1e-44')
 ct['continuous_quantile_dual_checks']+=2
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))

"""Independent exact product shift and nonproduct reference diagnostics for entropy/AEP and optimized diagonal; no quantum-spectral surrogate claims."""
import numpy as np, json, math,itertools
from fractions import Fraction as Q
from collections import Counter
C=Counter();rng=np.random.default_rng(413062)
def ck(k,b):
 if not b: raise ArithmeticError(k)
 C[k]+=1
def h(p):p=np.array(p);p=p[p>0];return -np.sum(p*np.log(p))
for m in range(2,8):
 G=np.arange(2**m);delta=G[:,None]^G;digits=np.array([i.bit_count() for i in G]);rot=((G<<1)%(2**m))|(G>>(m-1));
 for pp in (Q(1,5),Q(1,3),Q(2,5)):
  p=float(pp);r=2*p*(1-p);qm=p**digits*(1-p)**(m-digits);sm=qm@qm[delta];gam=r**digits*(1-r)**(m-digits)
  ck('full-period-product-factor-entropy-exact-density',np.max(abs(sm-gam))<1e-14 and abs(h(sm)/m-h([r,1-r]))<2e-14 and h([p,1-p])<h(sm)/m<np.log(2))
  # arbitrary invariant and noninvariant libraries; rotate to test symmetrization.
  for idx in range(4):
   a=rng.uniform(.005,1,len(G));a/=a.sum(); rho=np.exp(rng.uniform(-2,2,len(G)));rho/=rho.sum();b=qm@(1/rho[delta]);D=(a*a)@b; inv=1/b;opt=inv/inv.sum();Dmin=1/inv.sum();z=qm@a[delta];kl=np.sum(z*np.log(z/rho));ck('positive-diagonal-completion-optimizer',abs(opt**2@b-Dmin)<2e-13 and D>=Dmin-2e-13 and Dmin>=1-1e-12)
   mi=h(z)-h(a);ck('exact-KL-and-information-lower-also-arbitrary-a',np.log(D)>=kl+mi-1e-13 and mi>=-1e-14)
   aa=a[rot];rr=rho[rot];A=(aa+a)/2;R=(rr+rho)/2;ds=A**2@(qm@(1/R[delta]));ck('true-joint-cyclic-reference-symmetrization',ds<=D+2e-13)
  # Exact high-mass conditional tilt; cyclic average entropy proximity without a false factor pointwise invariance.
  choose=(G%7<=2);zz=sm*choose;zz/=zz.sum();zbar=zz.copy();v=zz.copy();
  for j in range(1,m):v=v[rot];zbar+=v
  zbar/=m;ck('entropy-loss-removing-cyclic-average-at-most-log-m',-1e-11<=h(zbar)-h(zz)<=np.log(m)+1e-11)
  for s in (-1.9,-.5,.1,.5,1.3):
   phi=np.array([.22,1.7]);pi=np.array([1-p,p]); norm=lambda x:np.log(np.exp(-s*x).sum());gap=norm(phi)-norm(np.array([pi@phi,pi@phi[::-1]]));R0=np.exp(-s*(phi[0]*(m-digits)+phi[1]*digits));R0/=R0.sum();B=qm@(1/R0[delta]);rmin=1/(1/B).sum();ck('positive-and-negative-reference-pressure-strict',gap>0 and np.log(rmin)>=m*gap-2e-12)
# General exact finite nonuniform mass: verify rational chi-square, strict, and square completion, without log/information approximations.
for n in (3,4,5,7):
 for j in range(12):
  i=[Q(1+((2*f+j)%5)) for f in range(n)];pi=[p/sum(i) for p in i];i=[Q(1+((f*f+3*j)%7)) for f in range(n)];a=[p/sum(i) for p in i];i=[Q(1+((3*f+j*j)%9)) for f in range(n)];rho=[p/sum(i) for p in i];b=[sum(pi[u]/rho[(u-v)%n] for u in range(n)) for v in range(n)];D=sum(a[v]**2*b[v] for v in range(n));mi=1/sum(1/p for p in b); xs=sum(pi[u]*sum((a[v]-rho[(u-v)%n])**2/rho[(u-v)%n] for v in range(n)) for u in range(n));ck('rational-entire-diagonal-exact-chi-square',D==1+xs and D>=mi>=1);ck('rational-optimal-shifts-square-completion',D-mi==sum(b[v]*(a[v]-mi/b[v])**2 for v in range(n)))
# Conditional pushforward of Markov source whose nontrivial factor need not itself be Gibbs: actual full conditional entropies and m-name recovery.
for m in (3,4,5):
 words=list(itertools.product(range(3),repeat=m));l=len(words);P=np.array([[.3,.5,.2],[.6,.15,.25],[.21,.69,.1]]);pr=np.array([np.prod([P[w[k],w[(k+1)%m]] for k in range(m)]) for w in words]);pr/=pr.sum();e=lambda w:tuple(int(w[j]==w[(j+1)%m]) for j in range(m));keys=sorted(set(e(w) for w in words));I=np.array([keys.index(e(w)) for w in words]);q=np.bincount(I,pr);Hcond=sum(qi*h(pr[I==j]/qi) for j,qi in enumerate(q));ck('exact-input-output-entropy-subtraction-on-hidden-cyclic-factor',abs(h(pr)-h(q)-Hcond)<1e-13 and Hcond>0)
print(json.dumps({'counts':C,'total':sum(C.values()),'seed':413062},sort_keys=True,indent=2))

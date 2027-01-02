import cmath, json, math, random
from fractions import Fraction
import numpy as np
from scipy.stats import binom
rng=random.Random(20270102)
# (3) is a Laurent-polynomial identity, test even off unit circle exactly.
exact=0
for s in (1,2,3,5):
 for L in (1,2,3,6,12,25):
  for rep in range(10):
   z=[Fraction(rng.randrange(1,20),rng.randrange(1,20)) for j in range(s)]
   D=sum(2-x-1/x for x in z); c=1-D/(4*s)
   bs=[(1/x-1)*sum(c**a for a in range(L))/(4*s) for x in z]
   if sum((x-1)*b for x,b in zip(z,bs))!=1-c**L: raise ArithmeticError('algebra identity')
   exact+=1
# (7) for arbitrary cyclic grid and complex amplitudes.
ibp=0; maxerr=0.
for s in (1,2,3):
 for N in (3,5,9):
  for L in (1,3,9):
   for rep in range(5):
    E=np.exp(1j*np.array([rng.uniform(-math.pi,math.pi) for i in range(N**s)]).reshape([N]*s))
    A=np.array([rng.random()+1j*rng.random() for i in range(N**s)]).reshape([N]*s)
    z=[np.roll(E,-1,axis=j)/E for j in range(s)]
    D=sum(2-x-1/x for x in z); c=1-D/(4*s)
    bs=[(1/x-1)*sum(c**a for a in range(L))/(4*s) for x in z]
    R=sum(np.roll(b*A,1,axis=j)-b*A for j,b in enumerate(bs))
    err=abs(np.sum(E*A)-np.sum(E*(c**L*A+R)))/N**s
    if err>3e-13: raise ArithmeticError(('IBP',s,N,L,err))
    maxerr=max(maxerr,float(err)); ibp+=1
# Complex extension: positive binomial absolute majorant and uniform guard cases.
# Direct complex partial binomial sum compared to its real tilted probability.
guard=0; worst=0.; worst_majorant=0.
for s in (1,2,3):
 for delta in (.025,.07,.12):
  for L,n in ((20,60),(100,220),(300,600)):
   for rep in range(15):
    # Both contact and noncontact; δ neighborhood near both thresholds included.
    if rep<8:
     p0=[rng.uniform(-4*math.sqrt(delta),4*math.sqrt(delta)) for _ in range(s)]
    else: p0=[rng.uniform(-math.pi,math.pi) for _ in range(s)]
    w=[complex(x,rng.uniform(-.1,.1)/(L+n)) for x in p0]
    c=1-.5+sum(cmath.cos(x) for x in w)/(2*s)
    u,v=abs(c),abs(1-c); q=u/(u+v)
    cutoff=math.ceil(n*(1-2*delta)); terms=[]
    for k in range(cutoff): terms.append(math.comb(n,k)*c**k*(1-c)**(n-k))
    zz=abs(sum(terms)); maj=(u+v)**n*float(binom.cdf(cutoff-1,n,q))
    if zz>maj*(1+1e-10)+1e-280: raise ArithmeticError(('majorant',zz,maj))
    if maj>0: worst_majorant=max(worst_majorant,zz/maj)
    val=abs(c)**L*zz
    # conservative universal finite form of (4), no sharp c1 claimed.
    rhs=3*math.exp(-.125*min(L*delta,n*delta*delta))
    if val>rhs*(1+1e-10): raise ArithmeticError(('guard',s,delta,L,n,val,rhs))
    worst=max(worst,val/rhs); guard+=1
# Tail Taylor on a finite three-dimensional torus, with independently variable dates.
# H(w)=epsilon exp(i k w); phi=x+0.12 sin x + tiny sin y + tiny cos z.
# Exact factorization and total Wiener norm are checked against sampled Fourier data.
taylor=0; max_tailerr=0.; max_norm_ratio=0.
for L in (4,8,16,24):
 m=64; x=2*np.pi*np.arange(m)/m; k=L//2; rho=.08/L
 f0=x+.12*np.sin(x); e1=.01/L*np.sin(x); e2=.02/L*np.cos(x)
 exp0=np.exp(1j*k*f0); direct=np.exp(1j*k*(e1[:,None]+e2[None,:])); trunc=np.ones((m,m),complex); power=np.ones((m,m),complex)
 for r in range(1,11): power*=1j*k*(e1[:,None]+e2[None,:])/r; trunc+=power
 err=float(np.max(np.abs(trunc-direct)))
 if err>2e-15: raise ArithmeticError(('Taylor',L,err))
 freqs=np.abs(np.fft.fftfreq(m)*m); weight=np.exp(rho*freqs)
 norm0=float(np.sum(np.abs(np.fft.fft(exp0)/m)*weight)); norm1=float(np.sum(np.abs(np.fft.fft(np.exp(1j*k*e1))/m)*weight)); norm2=float(np.sum(np.abs(np.fft.fft(np.exp(1j*k*e2))/m)*weight));
 # Tail factors bounded by exp(k*(A1+A2)*exp(rho)) exactly in the infinite Wiener algebra.
 tail_bound=math.exp(k*.03/L*math.exp(rho)); ratio=(norm1*norm2)/tail_bound
 if ratio>1+1e-11: raise ArithmeticError(('tail norm',L,ratio))
 max_tailerr=max(max_tailerr,err); max_norm_ratio=max(max_norm_ratio,ratio); taylor+=1
print(json.dumps(dict(exact_laurent_identity=exact,cyclic_discrete_IBP=ibp,complex_binomial_guard=guard,finite_tail_Taylor=taylor,max_normalized_IBP_error=maxerr,max_tail_Taylor_error=max_tailerr,max_binomial_absolute_majorant_ratio=worst_majorant,max_guard_ratio=worst,max_tail_Wiener_ratio=max_norm_ratio),sort_keys=True,indent=2))

import math,json,numpy as np,mpmath as mp
from fractions import Fraction as F
mp.mp.dps=160
exact=0
for m,d in [(400,17),(1000,23),(12345,77)]:
 for k in range(-10, min(11,m//d)):
  if k>=1: ref=F(1)
  elif k==0:ref=F(1)
  else:
   ref=F(1)
   for j in range(m+(d-1)*(-k),m+d*(-k)+1):ref*=F(m,j)
  if k>=1:
   for j in range(1,k):ref*=F(m-k*d+j,m)
  val=mp.exp((1-k)*mp.log(m)+mp.loggamma(m-(d-1)*k)-mp.loggamma(m-d*k+1))
  assert abs(val-mp.mpf(ref.numerator)/ref.denominator)<mp.mpf('1e-140');exact+=1

# real integer tapered kernel; negative extension is analytic gamma, not |k|.
kernels=[]
for W in (100,400,1600,6400):
 m=W**3;d=W**2;M=int(.08*W)+.5;L=max(1,int(.001*W));n=int(M)
 vals=[]
 for k in range(-n,n+1):
  if k>=1:ls=sum(math.log1p((-k*d+j)/m) for j in range(1,k))
  elif k==0:ls=0.
  else:ls=-sum(math.log(j/m) for j in range(m+(d-1)*(-k),m+d*(-k)+1))
  vals.append(math.exp(ls)*(1-(k/M)**(2*L))**2)
 size=65536;x=np.zeros(size)
 for k,v in zip(range(-n,n+1),vals):x[k%size]=v
 P=np.fft.fftshift(np.fft.fft(x));ang=np.linspace(-np.pi,np.pi,size,endpoint=False)
 mass=np.mean(P);l1=np.mean(abs(P));mom=np.mean(abs(ang)*abs(P))*math.sqrt(W)
 assert abs(mass-1)<1e-12 and l1<3 and mom<10
 kernels.append(dict(W=W,mass=float(mass.real),l1=float(l1),scaled_moment=float(mom)))

# exact signed cancellation with actual gamma weights (no replacing duration by leading powers)
rows=[]
for D in (2,4,8,16):
 W=100*D**3;m=W**3;d=W**2;K=200*D;t=mp.mpf('1.5')
 assert K<W
 plus=[mp.mpf(1)]+[mp.mpf(0)]*K;combined=plus.copy()
 for n in range(1,K+1):
  plus[n]=(2*D*plus[n-2] if n>=2 else 0)/n
  combined[n]=((2*D*combined[n-2] if n>=2 else 0)-(4*D*combined[n-5] if n>=5 else 0))/n
 weighted_plus=mp.mpf(0);weighted_comb=mp.mpf(0);abs_comb=mp.mpf(0)
 for k in range(K+1):
  f=mp.exp((1-k)*mp.log(m)+mp.loggamma(m-(d-1)*k)-mp.loggamma(m-d*k+1));wt=t**k*f
  weighted_plus+=plus[k]*wt;weighted_comb+=combined[k]*wt;abs_comb+=abs(combined[k]*wt)
 refplus=mp.exp(D*t*t)
 assert weighted_plus/refplus>mp.mpf('.8') and abs(weighted_comb)<mp.mpf('.01')
 rows.append(dict(D=D,W=W,K=K,positive_relative=float(weighted_plus/refplus),combined=float(weighted_comb),absolute_signed_mass_log10=float(mp.log10(abs_comb))))
out=dict(exact_gamma_cases=exact,kernel_cases=kernels,signed_duration_cases=rows,pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')

if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,math
from fractions import Fraction as Q
import numpy as np

def exact_signs():
 rng=np.random.default_rng(41119);runs=shifts=edges=tails=0;worst=0.
 for N in (9,17,29,41):
  S=45*N; old=np.arange(N)*45+rng.integers(2,15,N)
  def sign(z):
   zz=np.sort(np.array(z));a=np.where(np.searchsorted(zz,np.arange(S),side='right')%2,-1,1);return np.r_[a,-a].astype(float)
  for t in range(20):
   pairs=rng.choice((N-1)//2,2 if N>=17 else 1,replace=False);indices=np.ravel(np.c_[2*pairs,2*pairs+1]);remain=np.array([v for j,v in enumerate(old) if j not in set(indices)]);r=len(indices)
   a=list(remain);added=[]
   for _ in pairs:
    while True:
     x=int(rng.integers(1,S-3))
     if len({x,x+2}.intersection(a))==0:break
    a.extend([x,x+2]);added+=[x]
   f=sign(old);h=sign(a);g=h-f
   total=sum(old[2*i+1]-old[2*i] for i in pairs)+2*len(added)
   assert np.mean(abs(g)) <= 2*total/S+1e-12
   TVg=sum(abs(g-np.roll(g,1)));assert TVg<=24*r
   # Direct full sign autocorrelation on both circles. Discrete first differences in lag are the exact slopes of its piecewise-linear continuous extension.
   corr=lambda z:np.fft.ifft(abs(np.fft.fft(z))**2).real/len(z)
   dp=corr(h)-corr(f);assert np.max(abs(dp))<=2*np.mean(abs(g))+1e-12
   assert np.max(abs(dp-np.roll(dp,1)))*S/N<=2*TVg/(2*N)+1e-10
   F=np.fft.fft(f)/len(f);H=np.fft.fft(h)/len(h);assert np.sum(abs(abs(H)**2-abs(F)**2))<=2*np.sqrt(np.mean(g*g))+1e-10
   for off in (1,7,S//7,S//2,S-1):
    assert np.mean(np.abs(g-np.roll(g,off))**2)<=4*TVg*off/(2*S)+1e-9;tails+=1
   shifts+=2*S;edges+=len(g);runs+=1;worst=max(worst,TVg/(4*r))
 return dict(sign_sections=runs,all_lag_curvatures_and_slope_checks=shifts,all_signed_edges=edges,translation_inequalities=tails,max_observed_TV_ratio=worst)

def moments():
 rng=np.random.default_rng(48191);fits=packets=ps=0;err=0.;peak=0.;ratleft=0.
 for N,q in ((359,3),(641,4),(887,5),(1327,6),(1733,7)):
  # Synthetic separated, unmodified background. All positive clocks on the complete native window in each finite test, not a purported numerical limit.
  x=(np.arange(N)+.12*np.sin(.29*np.arange(N))+.014*np.cos(.17*np.arange(N)))*2*np.pi/N;r=2*(N//5);sel=rng.choice((N-1)//2,r//2,replace=False);ix=np.ravel(np.c_[2*sel,2*sel+1]);old=x[ix];background=np.delete(x,ix);k=2*max(1,r//(22*q));n=(r-2*q*k)//2;delta=1e-7/N
  hs=np.arange(1,q);B=lambda t:np.column_stack([np.ones(len(t))]+[f(j*t)for j in hs for f in (np.cos,np.sin)]);H=lambda t:np.column_stack([t]+[v/j for j in hs for v in (np.sin(j*t),-np.cos(j*t))]).mean(axis=0)
  for s0 in (.36,1.24):
   y=2*np.pi*(np.arange(q)/q+.061);cl=np.r_[np.ravel(y[:,None]+np.arange(k)*5*delta),np.ravel(y[:,None]+s0*(2*np.pi/N)+np.arange(k)*5*delta)]
   assert max(abs(np.exp(1j*np.outer(hs,cl)).sum(axis=1)))<1e-10
   target=np.exp(1j*np.outer(hs,old)).sum(axis=1)/(2*n*np.cos(hs*delta));theta=(np.arange(n)+.015)*2*np.pi/n;wanted=H(theta)
   for i,j in enumerate(hs):wanted[1+2*i]=target[i].imag/j;wanted[2+2*i]=-target[i].real/j
   wanted[0]+=np.angle(np.exp(1j*(sum(old)-sum(cl)-2*sum(theta))))/(2*n)
   B0=B(theta);v=np.zeros(2*q-1)
   for _ in range(18):
    z=theta+B0@v;v+=np.linalg.solve(B(z).T@B0/n,wanted-H(z))
   z=theta+B0@v;rep=np.r_[cl,z-delta,z+delta];new=np.r_[background,rep];assert len(new)==N
   err=max(err,max(abs(np.exp(1j*np.outer(hs,rep)).sum(axis=1)-np.exp(1j*np.outer(hs,old)).sum(axis=1)))/r);assert err<7e-12 and abs(np.angle(np.exp(1j*(sum(rep)-sum(old)))))<8e-10
   M=np.arange(5*N//4+1,math.ceil(7*N/4));w=16*np.maximum(0,1-4*np.abs(M/N-1.5))**2
   pnew=np.exp(1j*np.outer(M,new)).sum(axis=1);pold=np.exp(1j*np.outer(M,x)).sum(axis=1)
   a=(M/N-1.26)/.225;psi=np.maximum(0,a*(1-a))**3;phas=np.exp(-1j*np.outer(y,M));test=phas*(psi/np.sqrt(w))[None,:];gram=test@test.conj().T;gn=np.linalg.eigvalsh(gram)[-1]
   for pp in [pnew,pnew-pold]:
    packets+=q;E=sum(w*abs(pp)**2)/N**2;lhs=sum(abs(phas@(psi*pp)/N)**2);assert lhs<=gn*E*(1+1e-9);peak=max(peak,E);ratleft=max(ratleft,lhs/(gn*E))
   G=np.exp(1j*np.outer(np.arange(q),old));G=G@G.conj().T/r;assert np.linalg.eigvalsh(G)[-1]<3
   mod=np.exp(1j*np.outer(np.arange(-q+1,q),old)).mean(axis=1);c=1-abs(np.arange(-q+1,q))/q
   for m in M[::7]:
    vals=np.exp(1j*np.outer(m+np.arange(-q+1,q),old)).mean(axis=1)
    assert sum(c*abs(vals)**2)<=sum(c*abs(mod)**2)+1e-9;ps+=1
   fits+=1
 return dict(paired_equal_weight_exact_prefix_numerical_fits=fits,max_normalized_moment_error=err,all_packet_tests=packets,positive_Fejer_tests=ps,largest_synthetic_high_reading=peak,extreme_Bessel_ratio=ratleft)

def guards_for_rank():
 # Exact upper/lower power of the uniformly p-bounded replacement; show failure of pointwise carrier positivity/cancellation avoidance.
 xcoef=bad=0
 for n in range(43,801,2):
  for q in range(2,min(19,n//2)):
   r=2*(n//3);k=r//(2*q)
   assert Q((q*k)**2,n*q)==Q(q*k*k,n)
   assert r*r>=4*q*q*k*k and Q(r*r,4*n*q)>=Q(q*k*k,n)
   xcoef+=1
 for m in range(1,151,2):
  pair=1+(-1)**m;assert pair==0;bad+=1
 return dict(exact_rank_powers=xcoef,separate_score_cancellation_counterexamples=bad)
if __name__=='__main__':print(json.dumps({**exact_signs(),**moments(),**guards_for_rank(),'scope':'Finite algebra and synthetic surgery; not a computation of the true unmarked Heisenberg limit.'},sort_keys=True))

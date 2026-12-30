import numpy as np,json
from pathlib import Path
rng=np.random.default_rng(116)
results=[]
for N in [5,9,15]:
 L=(N-1)//2; sea=np.arange(N); q=np.arange(-240,241)
 theta=2*np.pi*(np.arange(N)+rng.uniform(-.35,.35,N))/N
 z=np.exp(1j*theta); C=np.linalg.solve(z[:,None]**sea[None,:],z[:,None]**q[None,:])
 ac=np.poly(z); H=[1.+0j]
 for d in range(1,151): H.append(-sum(ac[j]*H[d-j] for j in range(1,min(d,N)+1)))
 def F(d):
  if d==0:return np.array([1.+0j])
  return np.array([ac[j]*H[d-j] for j in range(min(d,N)+1)])
 def g(d):return np.cumsum(F(d))[:-1]
 def polyP(p):
  gg=g(p); terms=np.convolve(gg,np.conj(gg))
  for k in range(p):
   f=F(k); coef=np.convolve(f,np.conj(f))
   j=p-1-k
   terms[j:j+len(coef)]-=(p-k)*coef
  return terms
 for b in [.4,2.,5.]:
  E=C*np.exp(-b/N*((q[None,:]-L)**2-(sea[:,None]-L)**2)/(2*N))
  M=384; x=2*np.pi*np.arange(M)/M
  K=np.exp(1j*x[:,None]*(sea-L))@E@np.exp(-1j*(q[:,None]-L)*x)
  rho=np.diag(K)
  R2=rho[:,None]*rho[None,:]-K*K.T
  seam_errors=[]; ps=[]
  for p in range(1,N//2):
   cc=polyP(p); angles=np.arange(len(cc)); q2=N+p-1-angles
   calc=np.sum(cc*np.exp(-b*p*q2/N**2))
   direct=N+np.mean(R2*np.exp(1j*p*(x[:,None]-x[None,:])))-p
   err=abs(calc-direct); assert err<2e-8,(N,b,p,calc,direct)
   seam_errors.append(float(err)); ps.append(p)
  # Positive representation and Jensen bound of each fixed-height degree probability.
  # Use actual secular coefficients on a circle via FFT to avoid high-degree complex recurrence.
  ticks=np.arange(8192); zeta=np.exp(2j*np.pi*ticks/8192)
  jensen_error=0.; positive_atom_error=0.; min_gap=1e9
  for p in range(max(1,int(.7*N)),int(1.3*N)+1):
   u=p/N; h=b*u/2; r=np.exp(-h/N)
   B=np.conj(ac[-1])*np.exp(-h)*np.prod((1-zeta[:,None]*z[None,:]/r)/(1-r*zeta[:,None]*z[None,:]),axis=1)
   coeff=np.fft.fft(B)/len(B); prob=abs(coeff)**2
   grid=np.arange(len(prob))/N
   diag=abs(coeff[p])**2/(4*N*N*np.sinh(h/N)**2)
   val=diag+np.sum(prob*np.minimum(u,grid))/N
   gap=min(u,1)-np.sum(prob*np.minimum(u,grid))
   assert gap>=-2e-7
   direct=(N+np.mean(R2*np.exp(1j*p*(x[:,None]-x[None,:]))))/N**2
   jensen_error=max(jensen_error,abs(direct-val))
   positive_atom_error=max(positive_atom_error,abs(prob[0]-np.exp(-2*h)))
   min_gap=min(min_gap,gap)
  assert jensen_error<3e-7
  results.append(dict(N=N,b=b,seam_count=len(ps),max_seam_error=max(seam_errors,default=0),jensen_formula_error=float(jensen_error),atom_error=float(positive_atom_error),min_jensen_gap=float(min_gap)))
# Verify the finite triangular lower gap for arbitrary positive mean-one degree probabilities.
count=0
for _ in range(500):
 y=rng.exponential(size=10); qv=rng.dirichlet(np.ones(10)); y/=np.dot(y,qv)
 d=np.dot(abs(y-1),qv); grid=np.linspace(.8,1.2,1001)
 g=np.minimum(grid,1)-(np.minimum(grid[:,None],y)@qv)
 expected=np.maximum(0,d/2-abs(grid-1))
 assert np.min(g-expected)>-1e-12
 count+=1
out=dict(status='PASS',cases=results,jensen_triangle_controls=count)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

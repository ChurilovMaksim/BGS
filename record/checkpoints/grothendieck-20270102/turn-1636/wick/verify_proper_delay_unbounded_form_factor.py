"""Exact finite repeated-motif relative-QE and clustered form-factor identities."""
import numpy as np,json
checks=0;worst=0.
def check(x,y,tol=2e-8):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol: raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for M in [15,25,35,45,65,125]:
 for b in [5, M]:
  if M%b:continue
  # two marks per motif
  r_b=2; motif=np.zeros(b);motif[0]=1;motif[max(1,b//3)]=1
  p=np.tile(motif,M//b);r=p.sum()
  for T in [2,3,b,2*b+1,3*b+2, M+1]:
   kt=sum(np.roll(p,-t) for t in range(T))/T
   if np.max(abs(kt-r/M))/(r/M)>2*b/T+1e-10:raise ValueError('relative QE')
   checks+=1
  for k in [3,5,9]:
   N=k*M;ph=np.arange(k)*N**-2/k
   theta=(ph[:,None]+2*np.pi*np.arange(M)[None,:])/M
   unique=np.unique(theta.ravel()); 
   if len(unique)!=N:raise ValueError('non-simple')
   for j in [N//M, N//M+1]:
    m=j*M
    check(np.sum(np.exp(1j*m*theta))/N,np.mean(np.exp(1j*j*ph)))
   vv=0.;ref=0.
   for m in range(5*N//4,7*N//4+1):
    w=16*max(0,1-4*abs(m/N-1.5))**2
    vv+=w*abs(np.mean(np.exp(1j*m*theta)))**2
    if m%M==0:ref+=w*abs(np.mean(np.exp(1j*(m//M)*ph)))**2
   check(vv,ref)
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))

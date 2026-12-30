import mpmath as m
m.mp.dps=55
maxerr=m.mpf(0); cases=0
for N in [1,2,3,5,7]:
 for mode in [0,1,2]:
  u=[m.exp(2j*m.pi*(j/N if mode==0 else ((j+1)**2/(N*N+1) if mode==1 else 0))) for j in range(N)]
  for h in map(m.mpf,['.5','2','5']):
   K=int(80*N/h)+30; r=m.exp(-h/N)
   beta=[m.mpc(1)]+[m.mpc(0)]*K
   # product of individual Blaschkes (r root-angle rotations)
   for z in u:
    out=[m.mpc(0)]*(K+1); accum=m.mpc(0)
    for k in range(K+1):
     out[k]=-r*beta[k]+(1-r*r)*z*accum
     accum=beta[k]+r*z*accum
    beta=out
   pr=[abs(x)**2 for x in beta]
   mass=sum(pr); mean=sum(k*v for k,v in enumerate(pr)); second=sum(k*k*v for k,v in enumerate(pr));
   # direct sum of stop-losses computed independently from second factorial moment
   Q=m.mpf(0); S=m.mpf(0); left=m.mpf(0)
   for p in range(K,0,-1):
    left+=pr[p]/(4*m.sinh(h/N)**2)-S+max(N-p,0)
    Q+=pr[p]; S+=Q
   right=m.mpf(0); var=m.mpf(0)
   x=m.exp(-2*h/N)
   for d in range(1,K+1):
    power=sum(z**d for z in u); v=abs(power)**2
    right+=x**d*(min(d,N)-v); var+=2*x**d*v
   err=max(abs(mass-1),abs(mean-N),abs(second-N*N-var),abs(left-right))
   maxerr=max(maxerr,err); cases+=1
   assert err<m.mpf('1e-40'),(N,mode,h,err)
print('PASS',cases,'simple and repeated spectra, max error',m.nstr(maxerr,8))

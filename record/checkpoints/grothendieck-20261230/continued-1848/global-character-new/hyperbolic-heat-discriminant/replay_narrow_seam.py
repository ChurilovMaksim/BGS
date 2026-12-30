import mpmath as m
m.mp.dps=55
maxerr=m.mpf(0); cases=0; lips=0
for N in [1,3,7,11]:
 for mode in [0,1,2]:
  roots=[m.exp(2j*m.pi*(j/N if mode==0 else (j*j/(N*N+1) if mode==1 else 0))) for j in range(N)]
  for u in map(m.mpf,['.3','1','2']):
   K=int(100/u)+N+20;r=m.exp(-u); bt=[m.mpc(1)]+[m.mpc(0)]*K
   for z in roots:
    out=[m.mpc(0)]*(K+1);acc=m.mpc(0)
    for k in range(K+1):
     out[k]=-r*bt[k]+(1-r*r)*z*acc;acc=bt[k]+r*z*acc
    bt=out
   pr=[abs(x)**2 for x in bt]; absmean=sum(abs(j-N)*v for j,v in enumerate(pr))
   T0=sum((j-N)*v for j,v in enumerate(pr) if j>N)
   assert abs(T0-absmean/2)<m.mpf('1e-40')
   for d in [1,2,3,7]:
    p=sum(z**d for z in roots)
    # phase coefficient by absolutely convergent discrete convolution
    coeff=sum((j-N)*bt[j]*m.conj(bt[j-d]) for j in range(d,K+1))
    err=abs(coeff-r**d*p);maxerr=max(maxerr,err)
    assert err<m.mpf('1e-40'),(N,mode,u,d,err)
    assert r**d*abs(p)<=absmean+m.mpf(d)/2+m.mpf('1e-40');cases+=1
   for k in range(max(-N+1,-4),5):
    p=N+k
    t=sum((j-p)*v for j,v in enumerate(pr) if j>p)-max(N-p,0)
    assert abs(t-T0)<=abs(k)+m.mpf('1e-40');lips+=1
print('PASS phase coefficient',cases,'centered stop-loss',lips,'max error',m.nstr(maxerr,8))

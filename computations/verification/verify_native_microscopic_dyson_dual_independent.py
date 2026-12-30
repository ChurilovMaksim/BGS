import mpmath as mp, random, json
mp.mp.dps=58
rng=random.Random(30122026)
max_dual=mp.mpf(0); max_prod=mp.mpf(0); count=0
for N in (3,5,11,29,53,127):
 c=mp.pi/N
 def k(x):return c*mp.cot(c*x)
 for p in (1,2,3):
  sig=[1]*p+[-1]*p
  for rep in range(12):
   x=[mp.mpf(str(rng.random()))*N for _ in range(N)]
   # arbitrary distinct complex probe coordinates: no choice of branch in log derivatives
   w=[mp.mpc(str(rng.uniform(-2,2)),str(rng.uniform(.25,2.5)))*(1 if j%2 else -1) for j in range(2*p)]
   V=[[k(t-v) for v in w] for t in x]
   H=[sum(row[a] for row in V) for a in range(2*p)]
   L=[sum(s*z for s,z in zip(sig,row)) for row in V]
   diff=mp.fsum((l*l-mp.fsum(s*(z*z+c*c) for s,z in zip(sig,row)))/2 for l,row in zip(L,V))
   drift=mp.fsum(k(x[i]-x[j])*(L[i]-L[j]) for i in range(N) for j in range(i+1,N))
   d1=[-s*h for s,h in zip(sig,H)]
   d2=[h*h-s*mp.fsum(row[a]**2+c*c for row in V) for a,(s,h) in enumerate(zip(sig,H))]
   probe=-mp.fsum(s*d for s,d in zip(sig,d2))/2 + mp.fsum(k(w[a]-w[b])*(sig[a]*d1[b]-sig[b]*d1[a]) for a in range(2*p) for b in range(a+1,2*p))
   err=abs(diff+drift-probe)/max(1,abs(diff+drift),abs(probe))
   max_dual=max(max_dual,err)
   count+=1
   if err>mp.mpf('1e-45'):raise RuntimeError(('dual',N,p,err))
# independent periodized Cauchy Fourier coefficient verification by numerical integral
ratio=[]
for N in (3,5,17,101):
 for b,a in ((mp.mpf(2),mp.mpf('.7')),(mp.mpf(5),mp.mpf('4.99'))):
  for t in (mp.mpf(0),mp.mpf('.37'),mp.mpf(N)/2):
   q=mp.log((mp.cosh((b+a)/N)-mp.cos(2*mp.pi*t/N))/(mp.cosh((b-a)/N)-mp.cos(2*mp.pi*t/N)))
   v=mp.quad(lambda kappa: mp.sinh(kappa/N)/(N*(mp.cosh(kappa/N)-mp.cos(2*mp.pi*t/N))),[b-a,b+a])
   err=abs(q-v)/max(1,abs(q))
   if err>mp.mpf('1e-45'):raise RuntimeError(('ratio',N,b,a,t,err))
   max_prod=max(max_prod,err)
   ratio.append(1)
print(json.dumps({'dual_cases':count,'dual_max_relative':mp.nstr(max_dual,10),'cauchy_integrals':len(ratio),'ratio_max_relative':mp.nstr(max_prod,10)},sort_keys=True))

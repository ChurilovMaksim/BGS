import itertools,random,json,math

def require(c,m):
 if not c:raise RuntimeError(m)
def coeff(eig,H):
 N=len(eig);c=[0j]*(N+1);d=[0j]*(N+1);c[0]=1
 for n in range(1,N+1):
  for S in itertools.combinations(range(N),n):
   v=(-1)**n*math.prod(eig[j] for j in S);c[n]+=v;d[n]+=1j*sum(H[j] for j in S)*v
 return c,d
rng=random.Random(44);nchecks=0;rows=0
for N in range(2,10):
 for _ in range(20):
  eig=[rng.choice([1,-1,1j,-1j]) for i in range(N)]
  H=[rng.randrange(-3,4) for i in range(N-1)];H.append(-sum(H));K=[rng.randrange(-3,4) for i in range(N-1)];K.append(-sum(K))
  c,d=coeff(eig,H);_,e=coeff(eig,K)
  require(all(d[a]==c[N]*d[N-a].conjugate() for a in range(N+1)),'reflection')
  M=2*N;h=[0j]*(M+1);h[0]=1
  for p in range(1,M+1):h[p]=-sum(c[a]*h[p-a] for a in range(1,min(p,N)+1))
  w={p:rng.randrange(-3,10) for p in range(1,M+1)}
  direct=0j;reconS=0j;reconA=0j
  for p in range(1,M+1):
   a=sum(H[i]*eig[i]**p for i in range(N));b=sum(K[i]*eig[i]**p for i in range(N));direct+=w[p]*a*b.conjugate()
   require(sum(d[a]*h[p-a] for a in range(min(p,N)+1))==-1j*a,'mark derivative')
  for p in range(M+1):
   for a in range(min(p,N)+1):
    for b in range(min(p,N-a)+1):
     z=d[a]*e[b].conjugate()*h[p-a]*h[p-b].conjugate();zz=e[a]*d[b].conjugate()*h[p-a]*h[p-b].conjugate()
     if a+b==N:require(z==zz,'antisym seam')
     wp=w.get(p,0);wr=w.get(p+N-a-b,0) if a+b<N else 0
     reconS+=(z+zz)/2*(wp+wr);reconA+=(z-zz)/2*(wp-wr);rows+=1
  require(abs(direct-(reconS+reconA))<1e-8,'marked reflection exact integer coefficients')
  nchecks+=1
print(json.dumps({'cases':nchecks,'rows':rows,'status':'PASS'},sort_keys=True))

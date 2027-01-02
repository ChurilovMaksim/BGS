import numpy as np,json
rng=np.random.default_rng(20270102+1855)
counts={'netzero_expansion':0,'long_correlation_reorder':0,'scalar_centering':0,'micro_convolution':0,'trace_norm_rank':0,'shifted_window_bound':0}
err={'netzero':0.,'reorder':0.,'scalar':0.,'convolution':0.,'trace_norm_rank_slack':0.,'shifted_ratio':0.}
def req(c,s):
 if not c:raise RuntimeError(s)
for n in (3,5,9,13):
 for rep in range(4):
  X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
  V,_=np.linalg.qr(X)
  th=rng.uniform(-np.pi,np.pi,size=n)
  UU=lambda q:(V*np.exp(1j*q*th))@V.conj().T
  Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
  W,_=np.linalg.qr(Y);rho=rng.uniform(0,1,size=n)
  C=(W*rho)@W.conj().T
  alpha={0:1.,1:.08+.05j,-1:.08-.05j,2:.06j,-2:-.06j}
  beta={1:.2+.1j,-1:.2-.1j,2:-.05+.03j,-2:-.05-.03j}
  theta=np.linspace(0,2*np.pi,33,endpoint=False);omega=1.2
  total=0.
  for t in theta:
   M=sum(a*np.exp(-1j*q*t)*UU(q) for q,a in alpha.items())
   B=sum(b*np.exp(-1j*d*(t+omega))*UU(d) for d,b in beta.items())
   D=C@B@C
   val=np.trace(M@D@M@D)
   total+=val/len(theta)
   ev,E=np.linalg.eigh(M);req(min(ev)>0,'positive synthetic M')
   root=(E*np.sqrt(ev))@E.conj().T
   X=root@D@root
   tr=np.linalg.norm(X,ord='nuc');hs=np.linalg.norm(X)
   slack=tr-np.sqrt(n)*hs
   req(slack<1e-10,'trace norm rank')
   counts['trace_norm_rank']+=1;err['trace_norm_rank_slack']=max(err['trace_norm_rank_slack'],float(slack))
  ex=0.;sc=0.;cen=0.
  for d,b in beta.items():
   A=C@UU(d)@C@UU(-d);ra=np.trace(A)/n
   for e,b1 in beta.items():
    G=UU(-e)@C@UU(e)@C;rg=np.trace(G)/n
    for q,al in alpha.items():
     p=-q-d-e
     if p not in alpha:continue
     word=UU(q)@C@UU(d)@C@UU(p)@C@UU(e)@C
     new=UU(q)@A@UU(-q)@G
     ee=np.linalg.norm(word-new)
     req(ee<2e-12,('exact word',ee));err['reorder']=max(err['reorder'],float(ee));counts['long_correlation_reorder']+=1
     Ac=A-ra*np.eye(n);Gc=G-rg*np.eye(n)
     dec=ra*rg+np.trace(UU(q)@Ac@UU(-q)@Gc)/n
     ee=abs(dec-np.trace(word)/n)
     req(ee<2e-12,('scalar decomposition',ee));err['scalar']=max(err['scalar'],float(ee));counts['scalar_centering']+=1
     coeff=b*b1*al*alpha[p]*np.exp(-1j*omega*(d+e))
     ex+=coeff*np.trace(word);sc+=coeff*n*ra*rg;cen+=coeff*n*np.trace(UU(q)@Ac@UU(-q)@Gc)/n
  ee=max(abs(ex-total),abs(ex-sc-cen))
  req(ee<2e-11,('netzero expansion',ee));err['netzero']=max(err['netzero'],float(ee));counts['netzero_expansion']+=1
  for c in range(-4,5):
   conv=sum(a*alpha.get(-q-c,0) for q,a in alpha.items())
   fv=sum(a*np.exp(-1j*q*theta) for q,a in alpha.items())
   actual=np.mean(fv*fv*np.exp(-1j*c*theta))
   ee=abs(conv-actual);req(ee<1e-12,('convolution',ee));counts['micro_convolution']+=1;err['convolution']=max(err['convolution'],float(ee))
# Shifted positive spectral measure envelope, illustrative finite quantitative cap.
for H,N in ((8,64),(15,128),(31,256)):
 for rep in range(6):
  pts=np.sort(rng.uniform(0,2*np.pi,size=5*H))
  w=rng.exponential(size=len(pts));w/=w.sum()
  # exact maximum mass on circle arc of length 2/H, endpoints included
  cap=0.
  for x in pts:
   cap=max(cap,float(np.sum(w[((pts-x)%(2*np.pi))<=2/H])))
  for R in (-100*N,-N,0,N,100*N):
   q=np.arange(R+1,R+N+1)
   corr=np.exp(1j*q[:,None]*pts)@w
   v=np.mean(abs(corr)**2)/cap
   req(v<4.,('shifted cap',H,N,R,v))
   err['shifted_ratio']=max(err['shifted_ratio'],float(v));counts['shifted_window_bound']+=1
print(json.dumps({'counts':counts,'max_error_or_ratio':err},sort_keys=True))

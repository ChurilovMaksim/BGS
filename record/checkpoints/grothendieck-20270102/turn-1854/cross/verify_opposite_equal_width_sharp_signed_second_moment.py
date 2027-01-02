import numpy as np,json
counts={'discrete_signed_baseline':0,'continuous_parseval':0,'sharp_equal_scale':0,'same_scale_overlap':0}
err={'discrete_max_error':0.,'continuous_parseval_rel':0.,'opposite_last_relative':0.,'same_last_relative':0.}
def req(c,s):
 if not c:raise RuntimeError(s)
tau2=2*np.pi
# Exact finite Fourier identity on synthetic no-recurrence classical triple tensor.
for n in (33,65,129,257):
 t=tau2*np.arange(n)/n
 tt=(t+np.pi)%tau2-np.pi
 idx=np.arange(1,n)
 for s in (.13,.21,.4):
  beta=np.fft.fft(np.maximum(0,1-abs(tt/s)))/n
  for a in (s,.7*s):
   for tau in (.6,1.):
    # Synthetic distinct product baseline a^3 and repeated product tau*a^2.
    T=np.full((n-1,n-1),a**3)
    T[(idx[:,None]+idx[None,:])%n==0]=tau*a*a
    for shift in (0,1,n//2,n//2+1):
     phase=np.exp(-1j*tau2*idx*shift/n)
     b=beta[1:]*phase
     direct=np.sum((b[:,None]*b[None,:])*T)
     base=a**3*(np.sum(b)**2)+(tau*a*a-a**3)*np.sum(abs(beta[1:])**2)
     formula=a**3*(max(0,1-abs(tt[(-shift)%n]/s))-beta[0])**2+(tau*a*a-a**3)*(np.mean(np.maximum(0,1-abs(tt/s))**2)-abs(beta[0])**2)
     ee=max(abs(direct-base),abs(base-formula))
     req(ee<2e-14,('discrete',n,s,a,tau,shift,ee))
     err['discrete_max_error']=max(err['discrete_max_error'],float(ee));counts['discrete_signed_baseline']+=1
# Continuous compact triangular profile, repeated-date coefficient and signed separated baseline.
d=np.arange(1,180001,dtype=float)
If=1.7;Ig2=2/3
for s in (.1,.05,.025,.0125,.00625):
 x=s*d
 gh=np.square(np.sinc(x/(2*np.pi))) # Fourier of triangular 1-|t|, |t|<1.
 be=s/(2*np.pi)*gh;b0=s/(2*np.pi)
 sq=2*np.dot(be,be)
 exact=s*Ig2/(2*np.pi)-b0*b0
 er=abs(sq-exact)/exact
 req(er<1e-8,('parseval',s,er));err['continuous_parseval_rel']=max(err['continuous_parseval_rel'],float(er));counts['continuous_parseval']+=1
 for a in (s,.8*s):
  for tau in (.6,1.):
   omega=np.pi
   # Compare using true complete baseline known by compact periodic support.
   off=If/(2*np.pi)*(a**3*b0*b0+(tau*a*a-a**3)*sq)
   aim=tau*If*Ig2/(4*np.pi*np.pi)*a*a*s
   rel=abs(off-aim)/aim
   req(rel<4*s,('equal width',s,a,tau,rel));counts['sharp_equal_scale']+=1
   b=.3;G=max(0,1-abs(b))
   same=If/(2*np.pi)*(a**3*(G-b0)**2+(tau*a*a-a**3)*sq)
   sameaim=aim+a**3*If/(2*np.pi)*G*G
   rs=abs(same-sameaim)/sameaim
   req(rs<4*s,('same width',s,a,tau,rs));counts['same_scale_overlap']+=1
   if s==.00625:
    err['opposite_last_relative']=max(err['opposite_last_relative'],float(rel))
    err['same_last_relative']=max(err['same_last_relative'],float(rs))
print(json.dumps({'counts':counts,'max_error':err},sort_keys=True))

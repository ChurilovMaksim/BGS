import numpy as np, mpmath as mp, json
mp.mp.dps=75
s=mp.mpf(1000);v=(1-mp.exp(-2*s))/(2*s*s)
K=mp.mpf(10**9); Cstar=4; P=int(s/Cstar)
targets=[1+mp.mpf('.9')*v,1+mp.mpf('1.1')*v]
def bisect(fun,a,b,target,increasing=True):
 for _ in range(250):
  x=(a+b)/2
  if (fun(x)<target)==increasing:a=x
  else:b=x
 return (a+b)/2
def clockM2(l):
 if l==0:return mp.mpf(0)
 return l*l*mp.coth(s*l)
def clockH(l):
 if l==0:return mp.mpf(0)
 return l*(mp.log(l)-mp.log(-mp.expm1(-2*s*l)))
def clockD(l):
 if l==0:return mp.mpf(0)
 return 2*l*l/mp.expm1(2*s*l)
rows=[]
for type_ in ('low','high','dynamic'):
 rr=[]
 for V in targets:
  if type_=='high':
   l=bisect(lambda l:l*mp.coth(s*l),mp.mpf(1),mp.mpf(2),V)
   H=clockH(l)/l;D=clockD(l)/l;third=l*l # Jensen lower bound
   vv=V
  elif type_=='low':
   def mix(l):
    p=(1-l)/(K-l);return p*clockM2(K)+(1-p)*clockM2(l)
   l=bisect(mix,mp.mpf(0),mp.mpf(1),V,False);p=(1-l)/(K-l)
   vv=mix(l);H=p*clockH(K)+(1-p)*clockH(l);D=p*clockD(K)+(1-p)*clockD(l);third=p*K**3
  else:
   vf=float(V-1);sf=float(s); a=P*np.exp(sf/P)*np.sqrt(2*vf)/(2*np.pi)
   j=np.arange(P);x=j+a*np.sin(2*np.pi*j/P)
   assert np.min(np.diff(np.r_[x,x[0]+P]))>0
   n=np.arange(1,151);rho=np.mean(np.exp(-2j*np.pi*n[:,None]*x[None,:]/P),axis=1)
   grid=np.linspace(0,P,32768,endpoint=False);z=(rho*np.exp(-sf*n/P))[:,None]*np.exp(2j*np.pi*n[:,None]*grid[None,:]/P)
   Y=1+2*np.sum(z,axis=0).real;der=-2*np.sum((n/P)[:,None]*z,axis=0).real
   vv=mp.mpf(float(np.mean(Y*Y)));H=mp.mpf(float(np.mean(Y*np.log(Y))));D=mp.mpf(float(-np.mean(der*np.log(Y))));third=mp.mpf(float(np.mean(Y**3)))
  rr.append([vv,H,D,third])
 Vm=1+v
 assert rr[0][0]<Vm<rr[1][0]
 t=(Vm-rr[0][0])/(rr[1][0]-rr[0][0]); u=[(1-t)*a+t*b for a,b in zip(rr[0],rr[1])]
 rows.append(dict(kind=type_,H_over_v=float(u[1]/v),sD_over_v=float(s*u[2]/v),third_lower=float(u[3]),plus_weight=float(t)))
A=np.array([[1,1,1],[r['H_over_v'] for r in rows],[r['sD_over_v'] for r in rows]])
weights=[]
for h in [.4,.5,.6]:
 for d in [.8,1.,1.2]:
  w=np.linalg.solve(A,np.array([1,h,d]))
  assert np.min(w)>0.15
  t3=float(np.dot(w,np.array([r['third_lower'] for r in rows])))
  assert t3>10
  weights.append(dict(H_over_v=h,sD_over_v=d,weights=w.tolist(),third_lower=t3,imag_loop_residual_lower=4*t3/3-4/3-2/float(s)**2))
print(json.dumps(dict(s=float(s),v=float(v),K=float(K),P=P,types=rows,all_target_box=weights),indent=2))

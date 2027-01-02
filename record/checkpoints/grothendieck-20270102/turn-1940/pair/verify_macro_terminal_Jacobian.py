import numpy as np, math,json
rng=np.random.default_rng(1524)
eps=.13
counts={'intersection':0,'derivative_directions':0,'half_density_Jacobian':0,'finite_difference':0}
errmax=0.0
def K(u,s):
 p=s+eps*np.sin(u);q=u+eps*np.sin(p)
 return np.array([q,p])
def DK(u,s):
 c=eps*np.cos(u);p=s+eps*np.sin(u);d=eps*np.cos(p)
 return np.array([[1+d*c,d],[c,1.]])
def det(a,b):return np.linalg.det(np.column_stack((a,b)))
def solve(u,s,v):
 # solve displaced intersection y=K(u,s_y), z=K(u_z,s)
 sy=s-v[1];uz=u+v[0]
 for _ in range(20):
  res=K(uz,s)-K(u,sy)-v
  J=np.column_stack((DK(uz,s)[:,0],-DK(u,sy)[:,1]))
  delta=np.linalg.solve(J,res);uz-=delta[0];sy-=delta[1]
  if np.linalg.norm(delta)<1e-14:break
 return sy,uz
for _ in range(300):
 u,s=rng.uniform(-2,2,2);v=rng.uniform(-.4,.4,2)
 sy,uz=solve(u,s,v);x=K(u,s);y=K(u,sy);z=K(uz,s)
 if np.linalg.norm(z-y-v)>1e-12:raise ValueError('intersection')
 counts['intersection']+=1
 Xu,Xs=DK(u,s).T;Yu,Ys=DK(u,sy).T;Zu,Zs=DK(uz,s).T
 exu= Xu/np.linalg.norm(Xu);exs=Xs/np.linalg.norm(Xs)
 eyu=Yu/np.linalg.norm(Yu);eys=Ys/np.linalg.norm(Ys)
 ezu=Zu/np.linalg.norm(Zu);ezs=Zs/np.linalg.norm(Zs)
 wx=det(exu,exs);wy=det(eyu,eys);wz=det(ezu,ezs);wzy=det(ezu,eys)
 alpha=wzy/wy;gamma=wzy/wz
 a=np.linalg.norm(Yu)/np.linalg.norm(Xu)
 past=np.linalg.norm(Xu)/np.linalg.norm(Zu)
 b=wx/wz*past
 # implicit derivative z−y=v; derivatives in input base coordinates u,s
 R=np.column_stack((Zu,-Ys))
 du=np.linalg.solve(R,Yu)
 ds=np.linalg.solve(R,-Zs)
 dYdu=Yu+Ys*du[1]
 dYds=Ys*ds[1]
 DH=np.column_stack((dYdu,dYds))@np.linalg.inv(DK(u,s))
 if np.linalg.norm(DH@exu-(a/alpha)*ezu)>1e-11 or np.linalg.norm(DH@exs-(b/gamma)*eys)>1e-11:raise ValueError('directions')
 counts['derivative_directions']+=1
 Jac=np.linalg.det(DH);formula=a*past/alpha
 errmax=max(errmax,abs(Jac-formula))
 if abs(Jac-formula)>1e-11:raise ValueError('half-density')
 counts['half_density_Jacobian']+=1
 h=1e-5
 sy1,_=solve(u+h,s,v);sy0,_=solve(u-h,s,v)
 if np.linalg.norm((K(u+h,sy1)-K(u-h,sy0))/(2*h)-dYdu)>1e-8:raise ValueError('finite difference')
 counts['finite_difference']+=1
print(json.dumps({'counts':counts,'max_error':round(errmax,13)},sort_keys=True))

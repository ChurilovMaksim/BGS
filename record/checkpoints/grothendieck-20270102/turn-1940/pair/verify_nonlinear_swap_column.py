import numpy as np, math,json
rng=np.random.default_rng(59910)
eps=.13;J=np.array([[0.,1.],[-1.,0.]])
node,wt=np.polynomial.legendre.leggauss(16)
def K(u,s):
 p=s+eps*np.sin(u);q=u+eps*np.sin(p)
 return np.array([q,p])
def DK(u,s):
 c=eps*np.cos(u);p=s+eps*np.sin(u);d=eps*np.cos(p)
 return np.array([[1+d*c,d],[c,1.]])
def sigma(a,b):return a@J@b
def solve(u,s,v):
 sy=s-v[1];uz=u+v[0]
 for _ in range(20):
  res=K(uz,s)-K(u,sy)-v
  mat=np.column_stack((DK(uz,s)[:,0],-DK(u,sy)[:,1]))
  delta=np.linalg.solve(mat,res);uz-=delta[0];sy-=delta[1]
  if np.linalg.norm(delta)<1e-14:break
 return sy,uz
def leaf_integral(u,s,u2,s2):
 vals=[]
 for t in (node+1)/2:
  a=u+(u2-u)*t;b=s+(s2-s)*t
  x=K(a,b);dx=DK(a,b)@np.array([u2-u,s2-s])
  vals.append(sigma(x,dx)/2)
 return np.dot(wt,vals)/2
def terminal(base,xi):
 u,s=base;v=J@xi;sy,uz=solve(u,s,v)
 y,z=K(u,sy),K(uz,s);mid=(y+z)/2
 A=leaf_integral(u,s,uz,s)+sigma(z,y)/2+leaf_integral(u,sy,u,s)
 return xi@mid-A,mid,y,z
counts={'endpoint_critical':0,'reduced_action':0,'mixed_amplitude_determinant':0}
errmax=0.0
for rep in range(200):
 u1,s1,u2,s2=rng.uniform(-.2,.2,4)
 x1=np.array([u1,s1]);x2=np.array([u2,s2])
 tx1=np.array([u1,s2]);tx2=np.array([u2,s1])
 k1,k2=rng.uniform(-.1,.1,(2,2))
 S1,m1,y1,z1=terminal(tx1,k1);S2,m2,y2,z2=terminal(tx2,k2)
 l1=-J@(z2-y1);l2=-J@(z1-y2)
 L1,M1,Y1,Z1=terminal(x1,l1);L2,M2,Y2,Z2=terminal(x2,l2)
 if np.linalg.norm(l1+l2-k1-k2)>1e-12 or np.linalg.norm(M1-M2-J@(k2-k1)/2)>1e-12:raise ValueError('critical')
 counts['endpoint_critical']+=1
 reduced=L1+L2+(sigma(l1,k1)+sigma(l2,k2))/2
 j=(u2-u1)*(s2-s1) # symplectic chart K
 err=abs(reduced-(S1+S2-j));errmax=max(errmax,err)
 if err>1e-12:raise ValueError(('action',err))
 counts['reduced_action']+=1
 # mixed determinant identity in arbitrary real nondegenerate blocks
 A=np.eye(2)+.1*rng.normal(size=(2,2));B=np.eye(2)+.1*rng.normal(size=(2,2))
 L=np.array([[0,.5],[.5,0.]])+.03*rng.normal(size=(2,2));L=(L+L.T)/2
 R=np.array([[0,.5],[.5,0.]])+.03*rng.normal(size=(2,2));R=(R+R.T)/2
 H=L+R
 DL=np.linalg.solve(H,np.column_stack((-A,B)))
 DT=np.column_stack((np.zeros((2,2)),B))-R@DL
 mixed=np.vstack((DT-J@DL/2,DT+J@DL/2))
 if abs(abs(np.linalg.det(mixed))-abs(np.linalg.det(A)*np.linalg.det(B)/np.linalg.det(H)))>1e-11:raise ValueError('determinant')
 counts['mixed_amplitude_determinant']+=1
print(json.dumps({'counts':counts,'max_action_error':round(errmax,13)},sort_keys=True))

import numpy as np,json
rng=np.random.default_rng(20270102)
counts=dict(contractive=0,determinant=0,cayley=0,cayley_spectrum=0,omitted_defect_adverse=0,occupation_coefficients=0,normal_perturbation=0)
err=dict(det=0.,cayley=0.,coeff=0.)
def randu(n):
  X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
  q,r=np.linalg.qr(X)
  return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def mm(a,b,M):
  n=a[0].shape[0];o=[np.zeros((n,n),complex) for _ in range(M+1)]
  for i,A in enumerate(a):
    for j,B in enumerate(b):
      if i+j<=M:o[i+j]+=A@B
  return o
def close(A,B,key,eps=1e-8):
  e=float(np.max(np.abs(A-B)))
  err[key]=max(err[key],e)
  if e>eps*max(1.,float(np.max(np.abs(B)))):raise RuntimeError((key,e))
for n in (2,3,5,8,12):
 for rep in range(10):
  U=randu(n);C0=randu(n);d=rng.uniform(.05,.95,n)
  C=C0@np.diag(d)@C0.conj().T;P=C0@np.diag(np.sqrt(d))@C0.conj().T
  I=np.eye(n);A=(I-C)@U
  block=np.block([[A,P],[P@U,np.zeros((n,n))]])
  if np.linalg.norm(block,2)>1+1e-10:raise RuntimeError('colligation contractivity')
  for th in rng.uniform(0,2*np.pi,8):
   z=np.exp(-1j*th);R=np.linalg.inv(I-z*A);S=z*P@U@R@P
   if np.linalg.norm(S,2)>1+1e-9:raise RuntimeError('Schur contractivity')
   counts['contractive']+=1
   w=(rng.uniform(.1,1.3))*np.exp(1j*rng.uniform(-np.pi,np.pi))
   left=np.linalg.det(I-z*((I-C)+w*C)@U)
   right=np.linalg.det(I-z*A)*np.linalg.det(I-w*S)
   close(left,right,'det');counts['determinant']+=1
   K=(I+S)@np.linalg.inv(I-S)
   K0=I-C+P@(I+z*U)@np.linalg.inv(I-z*U)@P
   close(K,K0,'cayley');counts['cayley']+=1
   if np.linalg.norm(K-(K0-(I-C)))<.01:raise RuntimeError('missing defect not adverse')
   counts['omitted_defect_adverse']+=1
   H=(K0-(I-C))/1j;H=(H+H.conj().T)/2
   ek=np.linalg.eigvals(K)
   nu=np.linalg.eigvals(S);mapped=(1+nu)/(1-nu)
   if max(min(abs(x-ek)) for x in mapped)>1e-6*max(1,max(abs(ek))):raise RuntimeError('spectral map')
   counts['cayley_spectrum']+=1
   h=np.linalg.eigvalsh(H)
   if max(min(abs(x-1j*h)) for x in ek)>np.linalg.norm(I-C,2)+1e-7:raise RuntimeError('normal resolvent')
   counts['normal_perturbation']+=1
  M=8
  # coefficient list of S(z)
  Sz=[np.zeros((n,n),complex)]+[P@U@np.linalg.matrix_power(A,j-1)@P for j in range(1,M+1)]
  powers=[[I]+[np.zeros((n,n),complex) for _ in range(M)]]
  for k in range(1,M+1):powers.append(mm(powers[-1],Sz,M))
  Uw=[A,C@U];arr=[I]
  for m in range(1,M+1):
   arr=mm(arr,Uw,M)
   for k in range(1,m+1):
    close(np.trace(powers[k][m]),(k/m)*np.trace(arr[k]),'coeff')
    counts['occupation_coefficients']+=1
print(json.dumps({'counts':counts,'max_error':{k:round(v,11) for k,v in err.items()}},sort_keys=True))

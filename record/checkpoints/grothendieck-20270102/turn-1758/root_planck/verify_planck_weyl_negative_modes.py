import numpy as np,json
rng=np.random.default_rng(20270102)
counts=dict(gram=0,negative_interlace=0,exact_diagonal=0,correction_bound=0)
err=dict(largest_gram_defect=0.,scaled_defect=0.,last_defect=0.)
for N in (64,256,1024,4096):
 k=np.arange(-int(.25*np.sqrt(N)),int(.25*np.sqrt(N))+1)
 K=np.array(np.meshgrid(k,k)).reshape(2,-1).T
 M=len(K);ng=max(32,8*int(.25*np.sqrt(N))+8)
 grid=np.arange(ng)/ng;xy=np.array(np.meshgrid(grid,grid)).reshape(2,-1).T
 q11=.4+.2*np.sin(2*np.pi*xy[:,0])
 q22=-.4+.2*np.cos(2*np.pi*xy[:,1])
 q12=.15*np.sin(2*np.pi*(xy[:,0]+xy[:,1]))
 Q=np.stack([q11,q12,q12,q22],axis=1).reshape(-1,2,2)
 xi=K/np.sqrt(N)
 phase=2*np.pi*(xy@K.T)-np.pi*np.einsum('ki,xij,kj->xk',xi,Q,xi)
 A=np.exp(1j*phase)/np.sqrt(len(xy));D=A.conj().T@A
 defect=float(np.linalg.norm(D-np.eye(M),2))
 if defect>10/np.sqrt(N):raise RuntimeError(('gram',N,defect))
 err['largest_gram_defect']=max(err['largest_gram_defect'],defect)
 err['scaled_defect']=max(err['scaled_defect'],defect*np.sqrt(N));err['last_defect']=defect
 counts['gram']+=M*M
 if max(abs(np.diag(D)-1))>1e-10:raise RuntimeError('diag')
 counts['exact_diagonal']+=M
 # bounded finite polynomial multiplier correction
 b=.3*np.exp(2j*np.pi*xy[:,0]);Ac=A*(1+N**-.5*b[:,None]*xi[None,:,0]**2)
 Dc=Ac.conj().T@Ac
 ce=np.linalg.norm(Dc-D,2)
 if ce>3/np.sqrt(N):raise RuntimeError('correction')
 counts['correction_bound']+=1
 d=np.linalg.eigvalsh(Dc)[::-1]
 for _ in range(3):
  l=(rng.normal(size=M)+1j*rng.normal(size=M))*rng.uniform(.1,2.)
  neg=np.maximum(-np.linalg.eigvalsh(-Dc+np.outer(l,l.conj())),0)
  if np.any(neg[:-1]+1e-7<d[1:]) or np.any(neg-d>1e-7):raise RuntimeError('negative interlace')
  counts['negative_interlace']+=M-1
print(json.dumps({'counts':counts,'max_error':{k:round(v,12) for k,v in err.items()}},sort_keys=True))

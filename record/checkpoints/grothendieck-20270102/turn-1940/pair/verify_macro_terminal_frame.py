import numpy as np,json
# Synthetic non-flat generating phase on a torus, exact mixed half-density.
# This controls numerical operator scaling, not actual native H_v proof.
eps=.15
counts={'local_Gram':0,'global_Bessel':0,'output_completeness':0}
vals=[]
def smooth_window(x,inner,outer):
 t=np.clip((np.abs(x)-inner)/(outer-inner),0,1)
 return 1-3*t*t+2*t*t*t
for N in (64,128,256,512):
 x=np.arange(4*N)/(4*N)
 k=np.arange(-N//5,N//5+1);xi=k/N
 S=x[:,None]*xi+eps*np.sin(2*np.pi*x[:,None])*xi**2/2
 J=1+eps*2*np.pi*np.cos(2*np.pi*x[:,None])*xi
 assert np.min(J)>0
 T=np.sqrt(J)*np.exp(2j*np.pi*N*S)/np.sqrt(len(x))
 psi=smooth_window(xi,.08,.2)
 A=T*psi
 B=np.linalg.eigvalsh(A.conj().T@A)
 top=float(B[-1])
 if top>1.1:raise ValueError('global upper')
 counts['global_Bessel']+=1
 # gate test output Fourier modes well within eta region p=1
 F=np.exp(2j*np.pi*x[:,None]*np.arange(-1,2))/np.sqrt(len(x))
 defect=float(np.linalg.norm(A@(A.conj().T@F)-F,2))
 if defect>.2:raise ValueError('output completeness')
 counts['output_completeness']+=1
 R=round(N**.35);k0=N//10
 ids=np.where(abs(k-k0)<=R)[0]
 local=float(np.linalg.norm(T[:,ids].conj().T@T[:,ids]-np.eye(len(ids)),2))
 if local>1.0:raise ValueError('local Gram')
 counts['local_Gram']+=1
 vals.append([N,round(top,10),round(defect,10),round(local,10)])
print(json.dumps({'counts':counts,'synthetic_frame_tests':vals},sort_keys=True))

"""Independent actual two-replica fourth contraction from Gabor POVM columns; positive lower-window return and Weyl obstruction."""
import math,numpy as np,json
from collections import Counter
C=Counter();E={}
def ck(k,v):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def err(k,x,t=2e-10):
 z=float(np.max(abs(x)));E[k]=max(E.get(k,0),z);ck(k,z<t)
rng=np.random.default_rng(413123)
for N in [3,5,7,9]:
 j=np.arange(N);g=np.exp(-np.pi*(j[:,None]+N*np.arange(-8,9)[None,:])**2/N).sum(axis=1);g/=np.linalg.norm(g)
 dims=np.array([(a,b) for a in j for b in j]);z=(dims+N//2)%N-N//2
 X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*np.pi*j/N))
 W=np.array([np.exp(1j*np.pi*a*b/N)*np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b)) for a,b in z]);flat=W.reshape(-1,N*N)/np.sqrt(N)
 G=W@g; gram=G.conj()@G.T; Q=abs(gram[0])**4;Q[0]=0
 Cov=abs(gram)**2-1/N;vals,vec=np.linalg.eigh(Cov)
 ck('genuine_real_frame_covariance_positive',vals.min()>-4e-13)
 R=(vec*np.sqrt(np.maximum(0,vals)))@vec.T
 P=G[:,:,None]*G.conj()[:,None,:]/N
 K=np.einsum('xa,xjk->ajk',R,P)
 chars=np.exp(2j*np.pi*(dims[:,1:]*dims[None,:,0]-dims[:,:1]*dims[None,:,1])/N)
 bel=(Q@chars).real/N
 for u,e in enumerate(W):
  err('actual_square_root_covariance_superoperator_on_Weyls',np.sum(K@e@K,axis=0)-bel[u]*e)
 phi1=np.exp(-np.pi*(j[:,None]+N*np.arange(-9,10)[None,:])**2/(2*N)).sum(1)
 phi=phi1[dims[:,0]]*phi1[dims[:,1]]
 conv=np.array([np.dot(phi,np.roll(phi.reshape(N,N),(-int(a),-int(b)),axis=(0,1)).ravel())/N for a,b in dims])
 idx=np.max(abs(z),axis=1)<=np.sqrt(N);lo=min(conv[idx]);s0=sum(phi*phi)/N
 for v in [np.eye(N),W[N+1],np.fft.fft(np.eye(N))/np.sqrt(N)]+[np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0] for _ in range(3)]:
  L=(v@W@v.conj().T).reshape(-1,N*N)@flat.conj().T/np.sqrt(N);L2=abs(L)**2
  SL=(v@W).reshape(-1,N*N)@flat.conj().T/np.sqrt(N)
  coef=flat.conj()@(v.reshape(-1)/np.sqrt(N))
  T=sum(K@v@K);a=np.trace(T@v.conj().T)/N;f=np.vdot(T,T).real/N
  vK=v@K@v.conj().T
  X1=K[:,None,:,:]@vK[None,:,:,:]
  D=np.trace(X1@X1,axis1=-2,axis2=-1).sum()/N
  # The other pairings use independent REAL column Gaussian coordinates, never a new mark per factor.
  c1=sum(K@vK);c2=sum(vK@K)
  B=D+np.trace(c1@c1+c2@c2)/N
  S=np.sum(phi[:,None]*phi[None,:]*L2)/N
  sl=np.sum(phi[:,None]*phi[None,:]*abs(SL)**2)/N
  weightedD=np.sum(Q[:,None]*bel[None,:]*L2)/N
  err('two_independent_replicas_vs_actual_field_square_root',D-weightedD)
  err('single_field_fourth_exchange_terms',B-D-2*np.real(np.trace((T@v.conj().T)@(T@v.conj().T))/N))
  err('signed_single_test_true_b_coefficients',a-np.dot(bel,abs(coef)**2))
  err('true_higher_order_smoothing_square_F',f-np.dot(bel**2,abs(coef)**2))
  err('left_convolution_gaussian_identity_all_shifts',sl-np.dot(conv,abs(coef)**2))
  ck('true_single_return_dominates_entire_low_ball',sum(abs(coef[idx])**2)*lo<=math.sqrt(s0*S)+4e-13)
  if abs(B-D)>1e-5:ck('false_replica_for_same_field_detected',abs(B-weightedD)>1e-5)
  if abs(a.imag)<1e-12 and a.real<-.01:C['signed_A_not_a_positive_measure']+=1
# Exact stationary translation control through larger arrays, using ambiguity FFT not loose Gaussian images.
records=[]
for N in [41,83,169,337,509]:
 j=np.arange(N);z=(j+N//2)%N-N//2
 g=np.exp(-np.pi*(z[:,None]+N*np.arange(-6,7)[None,:])**2/N).sum(1);g/=np.linalg.norm(g)
 w=np.array([abs(np.fft.fft(g*np.roll(g,int(a))))**4 for a in j]);w[0,0]=0
 bhat=np.fft.fft2(w).real.T[:,(-j)%N]/N
 p=np.exp(-np.pi*(z[:,None]+N*np.arange(-6,7)[None,:])**2/(2*N)).sum(1);ph=p[:,None]*p[None,:]
 S0=np.sum(ph**2)/N;D=np.sum(w*bhat)/N
 err('true_positive_aperture_shear_free_translation_is_one',S0-1,2e-11)
 ck('quartic_one_fifth_has_correct_finite_DC_error',abs(D-.2)<1.02/N)
 a=math.isqrt(N)
 for T,A in [(29,17),(3*N,31),(6*N,-3*N*N+170)]:
  ind=(np.arange(T)+A)*a%N; Avals=bhat[ind,0];Fvals=Avals**2
  for d in [1.01,2.1,3.8]:
   count=sum(abs(z[ind])<=d*np.sqrt(N));ck('arbitrary_lifted_translation_calendar',count<=(T*a/N+2.01)*(2*d*np.sqrt(N)/a+2.01))
  ck('translation_BD_error_abs_mean',np.mean(abs(2*Fvals))<=2*np.mean(Fvals)+1e-12)
  records.append([N,T,float(np.mean(abs(Avals))),float(D)])
ck('real_signed_A_control_nonempty',C['signed_A_not_a_positive_measure']>0)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'translation':[r for r in records if r[1]==3*r[0]],'scope':'independent real frame Gaussian contractions and adaptive/translation criterion controls only'},indent=2,sort_keys=True))

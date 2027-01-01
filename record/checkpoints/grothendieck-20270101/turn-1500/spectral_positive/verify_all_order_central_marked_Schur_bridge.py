import numpy as np, math,json
rng=np.random.default_rng(765766)
mx=0.; cases=0;contract=0;errs=[]
for N in (5,11,23,41):
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 X=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 Y=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 # synthetic fixed-vacuum model: excursions require total ζ-degree >=4 exactly
 # actual one-step remainder includes arbitrary O(N^-2) entries
 eps=1/np.sqrt(N);I=np.eye(N)
 actual=np.block([[U,eps*.13*X],[eps**3*.17*Y,.27*V]])+eps**4*.08*np.eye(2*N)
 # positive aperture colors from finite random frame, low rank
 W=np.linalg.qr(rng.normal(size=(N,3))+1j*rng.normal(size=(N,3)),mode='reduced')[0]
 E=[.3*np.outer(W[:,j],W[:,j].conj()) for j in range(3)]
 for reps in range(4):
  t=np.exp(1j*rng.uniform(-np.pi,np.pi,3)) if reps else np.ones(3)
  B=I+sum((tt-1)*e for tt,e in zip(t,E));assert np.linalg.norm(B,2)<=1+1e-12;contract+=1
  T=np.block([[B,np.zeros((N,N))],[np.zeros((N,N)),B]])@actual
  A=actual
  for z in (.3+.2j, np.exp(-.7/N+0.13j), -.99*np.exp(-1/N)):
   F=T[:N,:N]+z*T[:N,N:]@np.linalg.solve(I-z*T[N:,N:],T[N:,:N])
   err=np.linalg.norm(F-B@U,2)*N*N
   assert err<.2, (N,err)
   left=np.linalg.det(np.eye(2*N)-z*T);right=np.linalg.det(I-z*T[N:,N:])*np.linalg.det(I-z*F)
   e0=abs(left-right)/max(1.,abs(left));assert e0<1e-9;mx=max(mx,e0);cases+=1
   # exact microscopic relative perturbation log estimate
   H=np.linalg.solve(I-z*B@U,-z*(F-B@U));assert np.linalg.norm(H,2)<.1
   errs.append(float(abs(np.log(np.linalg.det(I+H)))))
out=dict(vacuum_schur_cases=cases,color_contraction_cases=contract,max_determinant_relative_error=float(mx),max_effective_micro_log_error=max(errs),pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')

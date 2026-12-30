import numpy as np, json
rng=np.random.default_rng(30122026)
M=32768; th=(np.arange(M)+.5)*2*np.pi/M; z=np.exp(1j*th)
max_area=0.; max_norm=0.; max_mean=0.; min_slack=1.; count=0; adverse=0
for N in (9,17,33,65,129):
 for x in (.37,2.1,7.9):
  for trial in range(5):
   # genuinely deterministic cyclic CMV array, terminal fixed; origin grid only quadrature
   alpha=(rng.random(N-1)*.25/np.sqrt(N))*np.exp(1j*rng.uniform(0,2*np.pi,N-1))
   phi=rng.uniform(0,2*np.pi)
   B=z.copy(); psi=np.full(M,x/N); phases=[psi.copy()]; A=[]
   for s in alpha:
    a=s*B; A.append(a)
    psi+=x/N-2*np.imag(np.log(1-a*np.exp(1j*psi))-np.log(1-a))
    B=z*(B-np.conjugate(s))/(1-s*B); phases.append(psi.copy())
   counts=np.floor((np.mod(np.angle(B)-phi,2*np.pi)+psi)/(2*np.pi)).astype(int)
   floors=np.floor(np.array(phases)/(2*np.pi)).astype(int)
   if np.any(np.diff(floors,axis=0)<0):raise RuntimeError('floor monotonic')
   max_mean=max(max_mean,abs(np.mean(psi)-x))
   for b in range(0,N-1,4):
    L=min(4,N-1-b); v=phases[b]; block=A[b:b+L]
    Z=np.sum(block,axis=0); W=np.sum(np.array(block)**2,axis=0)
    Q=np.sum(abs(alpha[b:b+L])**2)
    E=np.zeros(M,dtype=complex); D=E.copy()
    direct=np.zeros(M)
    for j in range(L):
     for h in range(j):
      E+=block[j]*np.conjugate(block[h]);D+=block[j]*block[h]
      direct+=4*np.real(np.exp(1j*v)*block[j])*np.imag((np.exp(1j*v)-1)*block[h])
    err=max(np.max(abs(D-(Z*Z-W)/2)), np.max(abs(E-(abs(Z)**2-Q)/2-1j*E.imag)))
    if err>3e-13:raise RuntimeError('area identities')
    formula=2*np.imag(np.exp(1j*v)*(np.exp(1j*v)-1)*D+np.exp(-1j*v)*(np.exp(1j*v)-1)*np.conjugate(E))
    max_area=max(max_area,np.max(abs(formula-direct)))
    if np.max(abs(2*np.imag(np.exp(-1j*v)*(np.exp(1j*v)-1)*(-1j*E.imag))))>1e-8:adverse+=1
    inc=L*x/N+2*np.imag((np.exp(1j*v)-1)*Z)+np.imag((np.exp(2j*v)-1)*W)+formula
    a=np.max(abs(alpha[b:b+L])); denom=(L*a)**3+L*a*L/N
    max_norm=max(max_norm,np.max(abs(phases[b+L]-v-inc))/denom)
    count+=1
   for k in (0,(N-1)//2,N-1):
    d=psi/(2*np.pi)-floors[k]
    for eta in (.05,.2,.6):
     # actual deterministic events: difference subset of terminal starting-arc or d>eta
     arc=np.mod(np.angle(B)-phi,2*np.pi)>2*np.pi*(1-eta)
     bad=counts!=floors[k]
     if np.any(bad & ~(arc | (d>eta+1e-13))):raise RuntimeError('event containment')
     slack=eta+(x/(2*np.pi)-np.mean(floors[k]))/eta-np.mean(bad)
     min_slack=min(min_slack,slack)
print(json.dumps(dict(blocks=count,max_quadratic_identity_error=max_area,observed_remainder_bound_ratio=max_norm,mean_psi_error=max_mean,area_nonzero_blocks=adverse,min_terminal_inequality_slack=min_slack),sort_keys=True))

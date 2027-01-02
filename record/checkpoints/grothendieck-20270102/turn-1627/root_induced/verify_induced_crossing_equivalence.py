import numpy as np
import json
rng = np.random.default_rng(20270102)
twopi=2*np.pi

def angles(U): return np.sort(np.angle(np.linalg.eigvals(U)) % twopi)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z)
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def lifts(U,phi,r):
    n=len(U); th=angles(U)
    twist=np.ones(n,dtype=complex);twist[:r]=np.exp(1j*phi)
    end=angles(twist[:,None]*U)
    ext=np.concatenate([end-twopi,end,end+twopi])
    lo=min(phi,0)-1e-8;hi=max(phi,0)+1e-8
    for off in range(-n,n+1):
        cand=ext[n+off:n+off+n] # n+off≥0, ≤2n
        if len(cand)!=n:continue
        d=cand-th
        if np.all((d>=lo)&(d<=hi)) and abs(sum(d)-r*phi)<1e-6:
            return th,cand
    raise RuntimeError("no monotone lift")

def signed_arcs(theta,start,end):
    k=np.arange(-1,2)
    roots=theta+twopi*k[:,None]
    return int(np.sum((start<roots)&(roots<end))-np.sum((end<roots)&(roots<start)))
def process_count(angles_,theta,scale,s,t):
    v=(angles_[None,:]-theta+twopi*np.arange(-1,2)[:,None])*scale/twopi
    return int(np.sum((s<v)&(v<t)))
def V(U,r,theta):
    z=np.exp(-1j*theta);D=U[:r,:r];A=U[r:,r:];B=U[r:,:r];C=U[:r,r:]
    return z*(D+z*C@np.linalg.solve(np.eye(len(A))-z*A,B))
def exact_L1(start,ends,ideal):
    pts=np.unique(np.r_[0,twopi,start%twopi,ends%twopi,ideal%twopi])
    return sum((b-a)*abs(signed_arcs((a+b)/2,start,ends)-signed_arcs((a+b)/2,start,ideal)) for a,b in zip(pts[:-1],pts[1:]))/twopi

counts=dict(endpoint_lifts=0, endpoint_bound=0, exact_L1=0, colligation=0, crossing=0, original_drift=0)
err=dict(unitary=0.,drift_bound_slack=0.,crossing_count=0)
for n in (6,9,13,20):
  for r in (2,3,4):
    if r>=n:continue
    for tag in ('haar','cyclic'):
      for repeat in range(3):
        if tag=='haar': U=haar(n)
        else:
            perm=rng.permutation(n)
            U0=np.roll(np.eye(n,dtype=complex),1,axis=0)
            U=U0[np.ix_(perm,perm)]*np.exp(1j*rng.uniform(-.3,.3))
        P=np.diag(np.r_[np.ones(r),np.zeros(n-r)])
        a=r/n;T=4
        K=sum(np.linalg.matrix_power(U,-j)@P@np.linalg.matrix_power(U,j) for j in range(T))/T
        sigma=np.linalg.norm(K-a*np.eye(n),'fro')/(np.sqrt(n)*a)
        s,t=-.19*r,.21*r
        cache={}
        for v in (s,t):
          phi=-twopi*v/r
          th,th1=lifts(U,phi,r); ideal=th+a*phi
          cache[v]=(th,th1,ideal);counts['endpoint_lifts']+=1
          actual=np.sum(abs(th1-ideal))
          bound=r*sigma*abs(phi)+n*T*phi*phi
          if actual>bound+1e-8: raise RuntimeError('slope bound')
          counts['endpoint_bound']+=1
          L1=exact_L1(th,th1,ideal)
          if L1>actual/twopi+1e-8:raise RuntimeError('arc estimate')
          counts['exact_L1']+=1
        for theta in rng.uniform(0,twopi,32):
          S=V(U,r,theta)
          eu=np.linalg.norm(S.conj().T@S-np.eye(r))
          if eu>1e-7: raise RuntimeError('inner')
          err['unitary']=max(err['unitary'],float(eu));counts['colligation']+=1
          induced=process_count(angles(S),0,r,s,t)
          p=process_count(angles(U),theta,n,s,t)
          th,es,ds=cache[s];_,et,dt=cache[t]
          Cs=signed_arcs(theta,th,es);Ct=signed_arcs(theta,th,et)
          Cs0=signed_arcs(theta,th,ds);Ct0=signed_arcs(theta,th,dt)
          if induced!=Cs-Ct: raise RuntimeError(('crossing',n,r,tag,induced,Cs-Ct))
          if p!=Cs0-Ct0:raise RuntimeError(('drift',p,Cs0-Ct0))
          counts['crossing']+=1;counts['original_drift']+=1
print(json.dumps({'counts':counts,'max_unitarity_error':round(err['unitary'],12)},sort_keys=True))

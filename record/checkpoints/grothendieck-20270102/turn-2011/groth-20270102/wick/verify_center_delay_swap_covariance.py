import json,numpy as np
rng=np.random.default_rng(20270102);cnt={};err={}
def chk(k,e,tol=1e-10):
    cnt[k]=cnt.get(k,0)+1;err[k]=max(err.get(k,0),float(e));assert e<=tol,(k,e,tol)
def random_unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(z)[0]
for N in (3,5,9,17):
    I=np.eye(N*N);S=np.zeros_like(I)
    for i in range(N):
      for j in range(N): S[j*N+i,i*N+j]=1
    e=I/N;s=S/N;gamma=1/N;d=(s-gamma*e)/np.sqrt(1-gamma**2)
    J2=np.array([[gamma,np.sqrt(1-gamma**2)],[np.sqrt(1-gamma**2),-gamma]])
    chk('swap_compression',np.linalg.norm([[np.vdot(e,e@S)-J2[0,0],np.vdot(e,d@S)-J2[0,1]],[np.vdot(d,e@S)-J2[1,0],np.vdot(d,d@S)-J2[1,1]]]))
    # Random independent positive product: rank-independent swap overlap.
    for _ in range(10):
        U,V=random_unit(N),random_unit(N)
        a,b=rng.uniform(size=N),rng.uniform(size=N)
        A=(U*a)@U.conj().T;B=(V*b)@V.conj().T
        Y=N*np.kron(A,B)/(np.trace(A).real*np.trace(B).real)
        t=np.trace(A@B).real/(np.trace(A).real*np.trace(B).real)
        bound=np.sqrt(np.trace(A@A).real*np.trace(B@B).real)/(np.trace(A).real*np.trace(B).real)
        chk('positive_overlap',max(0,-t,t-1,t-bound))
        chk('trace_normalized',abs(np.vdot(e,Y)-1))
        chk('swap_trace_identity',abs(np.vdot(s,Y)-t))
    # Natural independent sampling from rank-one orthonormal resolutions.
    V,W=random_unit(N),random_unit(N);mean=np.zeros_like(I,dtype=complex);P2=np.zeros((2,2));ts=[]
    for i in range(N):
      A=np.outer(V[:,i],V[:,i].conj())
      for j in range(N):
        B=np.outer(W[:,j],W[:,j].conj())
        Y=N*np.kron(A,B);mean+=Y/N**2
        t=np.vdot(s,Y).real;ts.append(t)
        z=np.array([1,(t-gamma)/np.sqrt(1-gamma**2)])
        P2+=np.outer(z,z)/N**2
    t=np.array(ts)
    chk('resolution_mean',np.linalg.norm(mean-e,'fro'))
    chk('history_overlap_mean',abs(t.mean()-gamma))
    chk('history_overlap_second',max(0,np.mean(t*t)-gamma))
    comm=P2@J2-J2@P2
    # actual exact projected commutator for independent mean: diag(1,var)
    expected=np.sqrt(1-gamma**2)*(1-(np.mean(t*t)-gamma**2)/(1-gamma**2))
    chk('commutator_barrier',abs(np.linalg.norm(comm,2)-expected))
    # Entangled positive mean-preserving parity projection design.
    Pr=(I+S)/2;Pm=(I-S)/2;wp=np.trace(Pr)/N**2;wm=np.trace(Pm)/N**2
    Yp=N*Pr/np.trace(Pr);Ym=N*Pm/np.trace(Pm)
    chk('entangled_mean',np.linalg.norm(wp*Yp+wm*Ym-e,'fro'))
    chk('entangled_parity',np.linalg.norm(Yp@S-Yp,'fro')+np.linalg.norm(Ym@S+Ym,'fro'))
    chk('entangled_second',abs(wp*np.vdot(s,Yp)**2+wm*np.vdot(s,Ym)**2-1))
    covtrace=wp*np.linalg.norm(Yp-e,'fro')**2+wm*np.linalg.norm(Ym-e,'fro')**2
    chk('covariance_floor',max(0,np.sqrt(1-gamma**2)-covtrace))
print(json.dumps({'counts':cnt,'max_error':err},sort_keys=True))

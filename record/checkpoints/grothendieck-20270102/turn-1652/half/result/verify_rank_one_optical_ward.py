import numpy as np,json
rng=np.random.default_rng(20270102);cnt=dict(deriv=0,haar=0,twirl=0,correlations=0);errs={k:0. for k in cnt}
def test(k,e,tol):
    e=float(abs(e));cnt[k]+=1;errs[k]=max(errs[k],e)
    if e>tol:raise ValueError((k,e,tol))
for N in (3,5,7):
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 r=N//2+1;P=np.diag([1]*r+[0]*(N-r));g=rng.normal(size=r)+1j*rng.normal(size=r);g/=np.linalg.norm(g);v=np.r_[g,np.zeros(N-r)]
 w=np.exp(2j*np.pi/N)
 X=np.roll(np.eye(N),1,axis=0);Z=np.diag(w**np.arange(N))
 Ws=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a in range(N) for b in range(N)]
 Ps=[W@P@W.conj().T for W in Ws]
 test('twirl',np.linalg.norm(sum(Ps)/N**2-r/N*np.eye(N)),1e-12)
 bks=[np.trace(W.conj().T@P)/N for W in Ws]
 for m in (1,2,N,N+2):
    powU=[np.linalg.matrix_power(U,j) for j in range(m+1)]
    p=[np.trace(B) for B in powU];t=[np.trace(P@B) for B in powU]
    h=np.trace(P@powU[m]@P@powU[m].conj().T).real
    s=sum(np.trace(P@powU[j]@P@powU[m-j]) for j in range(1,m))
    val=2*m/(r*(r+1))*(m*(abs(t[m])**2+h)-np.real(np.conj(p[m])*((r+1)*t[m]+sum(t[j]*t[m-j] for j in range(1,m))+s)))
    f=[v.conj()@B@v for B in powU]
    direct=2*m*m*abs(f[m])**2-2*m*np.real(np.conj(p[m])*(f[m]+sum(f[j]*f[m-j] for j in range(1,m))))
    def fun(phi):
       W=(np.eye(N)+(np.exp(1j*phi)-1)*np.outer(v,v.conj()))@U
       return abs(np.trace(np.linalg.matrix_power(W,m)))**2
    eps=1e-4;num=(fun(eps)+fun(-eps)-2*fun(0))/eps**2
    test('deriv',direct-num,5e-5)
    # exact Haar moment contraction from component formulas; independent monte-carlo rough check
    G=rng.normal(size=(100000,r))+1j*rng.normal(size=(100000,r));G/=np.linalg.norm(G,axis=1)[:,None]
    F=[np.einsum('bi,ij,bj->b',G.conj(),B[:r,:r],G) for B in powU]
    V=2*m*m*abs(F[m])**2-2*m*np.real(np.conj(p[m])*(F[m]+sum(F[j]*F[m-j] for j in range(1,m))))
    test('haar',(np.mean(V)-val)/max(1,np.std(V)),.02)
    # center twirl formulas, direct
    direct2=sum(abs(np.trace(Q@powU[m]))**2 for Q in Ps)/N**2
    fourier=sum(abs(b)**2*abs(np.trace(W@powU[m]))**2 for b,W in zip(bks,Ws))
    test('correlations',direct2-fourier,1e-10)
    if m>1:
      j=m//2
      actual=sum(np.trace(Q@powU[j])*np.trace(Q@powU[m-j]) for Q in Ps)/N**2
      pred=sum(abs(b)**2*np.trace(W@powU[j])*np.trace(W.conj().T@powU[m-j]) for b,W in zip(bks,Ws))
      test('correlations',actual-pred,1e-10)
      actual=sum(np.trace(Q@powU[j]@Q@powU[m-j]) for Q in Ps)/N**2
      pred=sum(abs(b)**2*np.trace(W@powU[j]@W.conj().T@powU[m-j]) for b,W in zip(bks,Ws))
      test('correlations',actual-pred,1e-10)
print(json.dumps(dict(counts=cnt,max_errors={k:format(v,'.9e') for k,v in errs.items()}),sort_keys=True))

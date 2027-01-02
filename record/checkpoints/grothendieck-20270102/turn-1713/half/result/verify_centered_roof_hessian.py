import numpy as np,json
rng=np.random.default_rng(20270102)
cnt=dict(hessian=0,gaussian=0,conjugation=0,induction=0)
err={k:0. for k in cnt}
def test(k,e,tol):
 e=float(abs(e));cnt[k]+=1;err[k]=max(err[k],e)
 if e>tol:raise ValueError((k,e,tol))
for N in (3,5,8,11):
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 B=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));H=(B+B.conj().T)/2;H-=np.trace(H)/N*np.eye(N)
 ev,S=np.linalg.eigh(H);z=.8*np.exp(.3j);w=.7*np.exp(.3j)
 R=lambda z:z*U@np.linalg.inv(np.eye(N)-z*U)
 Rz,Rw=R(z),R(w);Delta=Rz-Rw
 F0=abs(np.linalg.det(np.eye(N)-z*U)/np.linalg.det(np.eye(N)-w*U))**2
 exact=F0/N*(4*np.imag(np.trace(H@Delta))**2+2*np.real(np.trace(H@H@Delta+H@Rz@H@Rz-H@Rw@H@Rw)))
 def F(t):
  V=(S*np.exp(1j*t*ev/np.sqrt(N)))@S.conj().T@U
  return abs(np.linalg.det(np.eye(N)-z*V)/np.linalg.det(np.eye(N)-w*V))**2
 eps=2e-4;test('hessian',(F(eps)+F(-eps)-2*F0)/eps**2-exact,2e-4)
 c=np.linspace(.1,1,N);C=np.diag(c);s=sum(c)
 tD=np.trace(C@Delta);tW=np.trace(C@Rw)
 optical=2*F0/s**2*(abs(tD)**2+np.trace(C@Delta@C@Delta.conj().T).real+np.real(s*tD+np.trace(C@C@Delta)+2*tW*tD+2*np.trace(C@Rw@C@Delta)))
 G=(rng.normal(size=(100000,N))+1j*rng.normal(size=(100000,N)))/np.sqrt(2);G*=np.sqrt(c/s)
 Lz=np.einsum('bi,ij,bj->b',G.conj(),Rz,G);Lw=np.einsum('bi,ij,bj->b',G.conj(),Rw,G);DL=Lz-Lw;n=np.sum(abs(G)**2,axis=1)
 values=F0*(4*np.imag(DL)**2+2*np.real(n*DL+Lz**2-Lw**2))
 test('gaussian',(np.mean(values)-optical)/max(1,np.std(values)),.02)
 # actual conjugation product identity, opposite local weights exact
 v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);p=np.outer(v,v.conj());uv=U@v;q=np.outer(uv,uv.conj());ph=.6
 R1=np.eye(N)+(np.exp(1j*ph)-1)*p;R2=np.eye(N)+(np.exp(-1j*ph)-1)*q
 test('conjugation',np.linalg.norm(R1@U@R1.conj().T-R1@R2@U),1e-12)
 # induced rank-one perturbation intertwining exact
 r=max(1,N//2);d=N-r;v=np.zeros(N,complex);v[d:]=1/np.sqrt(r);W=(np.eye(N)+(np.exp(1j*ph)-1)*np.outer(v,v.conj()))@U
 def V(M):
  A=M[:d,:d];B=M[:d,d:];C=M[d:,:d];D=M[d:,d:]
  return z*D+z*z*C@np.linalg.solve(np.eye(d)-z*A,B)
 test('induction',np.linalg.norm(V(W)-(np.eye(r)+(np.exp(1j*ph)-1)*np.outer(v[d:],v[d:].conj()))@V(U)),1e-12)
print(json.dumps(dict(counts=cnt,max_errors={k:format(v,'.9e') for k,v in err.items()}),sort_keys=True))

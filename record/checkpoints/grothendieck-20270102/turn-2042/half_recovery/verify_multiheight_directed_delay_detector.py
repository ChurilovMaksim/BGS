import numpy as np,itertools,math,json
rng=np.random.default_rng(20270102);N=3;errs={'block_subset':0.,'directed_edge':0.,'delayed_tensor':0.};checks=0
U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
Q=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Q=Q@Q.conj().T;Q/=np.linalg.norm(Q,2)
for q in [2,3,4]:
 Bs=[]
 for i in range(q):
  z=np.exp(-(.6+.2*i)/N+1j*.3); Bs.append(z*U@np.linalg.inv(np.eye(N)-z*U))
 BB=np.zeros((q*N,q*N),complex)
 for i in range(q):BB[i*N:(i+1)*N,i*N:(i+1)*N]=Bs[i]
 # Internal subset inclusion-exclusion of affine qth derivative.
 lhs=0j
 for mask in range(1<<q):
  v=np.array([1 if mask>>i&1 else 0 for i in range(q)],complex);K=np.outer(v,v.conj());A=np.kron(K,Q)@BB
  lhs+=(-1)**(q-mask.bit_count())*np.trace(np.linalg.matrix_power(A,q))
 rhs=sum((np.trace(np.linalg.multi_dot([Q@Bs[i] for i in p])) if q>1 else np.trace(Q@Bs[p[0]]) for p in itertools.permutations(range(q))))
 errs['block_subset']=max(errs['block_subset'],abs(lhs-rhs));checks+=1
 ts=[int(rng.integers(-4,5)) for i in range(q)]; Us=[np.linalg.matrix_power(U,t) for t in ts]; Qs=[a@Q@a.conj().T for a in Us]
 Ds=[]
 for i in range(q):
  M=np.zeros((q,q),complex);M[(i-1)%q,i]=1;Ds.append(np.kron(M,Qs[i])@BB)
 lhs=sum(np.trace(np.linalg.multi_dot([Ds[i] for i in p])) for p in itertools.permutations(range(q)))/q
 rhs=np.trace(np.linalg.multi_dot([Qs[i]@Bs[i] for i in range(q)]));errs['directed_edge']=max(errs['directed_edge'],abs(lhs-rhs));checks+=1
 # Tensor permutation highest term under actual delayed conjugation.
 def kronall(xs):
  out=np.array([[1]],complex)
  for X in xs:out=np.kron(out,X)
  return out
 def sm(p):
  S=np.zeros((N**q,N**q),complex)
  for idx in itertools.product(range(N),repeat=q):S[np.ravel_multi_index(tuple(idx[p[i]] for i in range(q)),(N,)*q),np.ravel_multi_index(idx,(N,)*q)]=1
  return S
 C=tuple((i+1)%q for i in range(q));inv=tuple(C.index(i) for i in range(q));D=kronall(Us)
 lhs=np.trace(D@sm(inv)@D.conj().T@kronall(Bs)@sm(C));rhs=np.prod([np.trace(np.linalg.matrix_power(U,ts[C[i]]-ts[i])@Bs[i]) for i in range(q)])
 errs['delayed_tensor']=max(errs['delayed_tensor'],abs(lhs-rhs));checks+=1
assert max(errs.values())<1e-8
print(json.dumps({'scope':'finite actual multiheight internal subset/directed-edge and delayed highest permutation algebra q<=4','checks':checks,'max_errors':errs},indent=2))

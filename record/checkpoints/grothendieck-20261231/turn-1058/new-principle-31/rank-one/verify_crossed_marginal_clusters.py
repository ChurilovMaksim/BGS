import numpy as np
from scipy.linalg import polar, expm
def req(v,msg):
    if not v: raise RuntimeError(msg)
L=np.array([[3,-4],[-2,3]],dtype=int)
K=20
rng=np.random.default_rng(20261231)
def op(A): return np.linalg.norm(A,2)
def comps(z,t):
    n=len(z); parent=list(range(n))
    def root(i):
        while parent[i]!=i: i=parent[i]
        return i
    for i in range(n):
        for j in range(i):
            if np.max(abs(z[i]-z[j]))<=t:parent[root(i)]=root(j)
    return [np.array([j for j in range(n) if root(j)==i]) for i in range(n) if root(i)==i]
def gauge_perturb(A,noise):
    q=rng.normal(size=A.shape)+1j*rng.normal(size=A.shape);q=(q+q.conj().T)/2
    return expm(1j*noise*q/op(q))@A
count=0;worst=0;nontrivial=0;nontrivial_worst=0
for period in (2,3,4,5):
 for repetitions in (1,2,3):
  r=period*repetitions
  LT=L.T
  # rational initial fixed point for LT^period
  P=np.linalg.matrix_power(LT,period)-np.eye(2)
  x=np.linalg.solve(P,np.array([1.,0.]))
  points=np.array([np.linalg.matrix_power(LT,j)@x%1 for j in range(period)])
  z=np.exp(2j*np.pi*np.repeat(points,repetitions,axis=0))
  A0=[np.diag(z[:,i]) for i in range(2)]
  Q0=np.zeros((r,r),complex)
  for j in range(period):
    q=rng.normal(size=(repetitions,repetitions))+1j*rng.normal(size=(repetitions,repetitions));q=polar(q)[0]
    k=(j-1)%period
    Q0[k*repetitions:(k+1)*repetitions,j*repetitions:(j+1)*repetitions]=q
  for noise in (1e-8,1e-10,1e-12):
    A=[gauge_perturb(a,noise) for a in A0];Q=gauge_perturb(Q0,noise)
    e=max(op(A[0]@A[1]-A[1]@A[0]),*[op(Q@A[i]@Q.conj().T-np.linalg.matrix_power(A[0],int(L[0,i]))@np.linalg.matrix_power(A[1],int(L[1,i]))) for i in range(2)])
    req(e<1e-5,'exact rep convention')
    val,V=np.linalg.eig(A[0]); # for exact unitary eigenvectors, QR needed within near repeats; Schur safer
    from scipy.linalg import schur
    Vt,V=schur(A[0],output='complex');val=np.diag(Vt)
    B2=V.conj().T@A[1]@V
    z1=np.zeros(r,complex);z2=np.zeros(r,complex);W=np.zeros((r,r),complex)
    for ids in comps(val,np.sqrt(e)):
        block=polar(B2[np.ix_(ids,ids)])[0]
        bt,u=schur(block,output='complex')
        W[np.ix_(ids,ids)]=u
        z1[ids]=val[ids[0]];z2[ids]=np.diag(bt)
    V=V@W;Z=np.stack([z1,z2],axis=1)
    Qc=V.conj().T@Q@V
    t=e**.25;ratio=10*(K+1)
    for _ in range(r+1):
        cs=comps(Z,t);ds=comps(Z,ratio*t)
        if len(cs)==len(ds):break
        t*=ratio
    req(len(cs)==len(ds),'merger gap')
    ids_of={i:k for k,ids in enumerate(cs) for i in ids}
    assignment={}
    for k,ids in enumerate(cs):
      targets={ids_of[np.argmax(abs(Qc[:,i]))] for i in ids}
      req(len(targets)==1,'unique assignment');assignment[k]=targets.pop()
    req(len(set(assignment.values()))==len(cs),'bijection')
    Qp=np.zeros_like(Qc)
    for k,ids in enumerate(cs):
      dest=cs[assignment[k]];req(len(ids)==len(dest),'square')
      Qp[np.ix_(dest,ids)]=polar(Qc[np.ix_(dest,ids)])[0]
    C=[np.diag([Z[cs[ids_of[j]][0],i] for j in range(r)]) for i in range(2)]
    req(op(Qp.conj().T@Qp-np.eye(r))<1e-10,'permutation unitary')
    err=max(op(Qc-Qp),*[op(V.conj().T@A[i]@V-C[i]) for i in range(2)])
    req(err<=50*r*t,'cluster approximation')
    v=np.zeros(r,complex);v[cs[0][0]]=1
    for j in range(-20,21):
      U=np.linalg.matrix_power(Qc,j)
      for i in range(2):
        actual=U@V.conj().T@A[i]@V@U.conj().T@v
        exact=np.linalg.matrix_power(Qp,j)@C[i]@np.linalg.matrix_power(Qp,-j)@v
        req(np.linalg.norm(actual-exact)<=(2*abs(j)+1)*err+1e-8,'boost telescope')
        req(abs(abs(np.vdot(v,exact))-1)<1e-10,'exact cluster phase')
        worst=max(worst,np.linalg.norm(actual-exact))
        if len(cs)>1: nontrivial_worst=max(nontrivial_worst,np.linalg.norm(actual-exact))
    if len(cs)>1: nontrivial+=1
    count+=1
print('finite rank cluster/permutation controls PASS',count,'max boosted error',worst,'nontrivial partitions',nontrivial,'nontrivial max boosted error',nontrivial_worst)
req(nontrivial>0 and nontrivial_worst<1e-4,'nontrivial cluster accuracy')

"""Finite exact hook ratios, arbitrary principal-angle Haar covariance, native-type rectangular renewal."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,numpy as np

def main():
  def hook(n,a,j):
    if n<=j:return 0
    return math.factorial(n+a-1)//(math.factorial(n-j-1)*(a+j)*math.factorial(a-1)*math.factorial(j))
  checks=0
  for n in range(2,26):
    for r in range(1,n):
        l=n-r
        for m in range(1,2*n+2):
          z=F(0);zz=F(0)
          for j in range(min(m,l)):
            h=F(hook(l,m-j,j),hook(n,m-j,j)); k=l-j-1;p=math.prod(F(k+s,k+m+s) for s in range(1,r+1));assert h==p
            z+=h;zz+=p;checks+=1
          assert z==zz<=min(m,n)
          if r==1:
            z1=sum(F(k+1,k+1+m) for k in range(max(0,l-m),l));assert z==z1
  # Rational endpoint chord with rigorous alternating remainder sign.
  loglo=lambda x:sum((-1)**(k+1)*x**k/k for k in range(1,33))
  chord=F(4,3)*(F(5,4)*loglo(F(4,5))+F(7,4)*loglo(F(4,7)));assert chord>F(203,100)
  # Independent hook evaluation from complete homogeneous and elementary recurrence.
  def schur_hooks(x,m):
    h=np.zeros(m+1,complex);h[0]=1;e=h.copy()
    for xx in x:
      for j in range(1,m+1):h[j]+=xx*h[j-1]
      for j in range(m,0,-1):e[j]+=xx*e[j-1]
    return [sum((-1)**l*h[m-j+l]*e[j-l] for l in range(j+1)) for j in range(min(m,len(x)))]
  rng=np.random.default_rng(202701011438)
  def haar(n):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(X);return q*(np.diag(r)/abs(np.diag(r)))
  mc=[];numbers=0
  for n in (3,4,5):
    for kind in (0,1,2):
      q=np.diag([1]*(n-1)+[0]); V=haar(n);z=q if kind==0 else (V@np.diag([1]*(n-1-kind//2)+[0]*(1+kind//2))@V.conj().T)
      ev=np.linalg.eigvals(q@z); ev2=np.linalg.eigvalsh(z@q@z);assert np.max(abs(np.sort(ev.real)-ev2))<1e-12
      if kind>0:assert np.linalg.norm(q@z-z@q)>.01
      pr=[]
      for m in range(1,6):
          h=schur_hooks(ev,m);pr.append(sum(x/hook(n,m-j,j) for j,x in enumerate(h)))
      arr=[]
      for _ in range(3800):
        U=haar(n);A=q@U;B=z@U;X=np.eye(n,dtype=complex);Y=np.eye(n,dtype=complex);a=[]
        for m in range(1,6):X=A@X;Y=B@Y;a.append(np.trace(X)*np.trace(Y).conjugate())
        arr.append(a);numbers+=1
      arr=np.array(arr);mu=arr.mean(axis=0);se=arr.std(axis=0,ddof=1)/math.sqrt(len(arr))
      assert np.all(abs(mu-pr)<6*se)
      mc.append({'N':n,'aperture_type':kind,'max_SE_units':float(np.max(abs(mu-pr)/se))})
  # Exact rational tensor first-arrival product on one shore and arbitrary moving rectangular endpoints.
  n=3; I=np.array([[F(i==j) for j in range(n)] for i in range(n)],dtype=object)
  def ref(x):
      x=np.array([F(z) for z in x]);return I-2*np.outer(x,x)/(x@x)
  U=ref([1,2,3])@ref([3,-1,2]);W=np.kron(U,U);I2=np.kron(I,I);one=0;endpoint=0
  for m in range(2,8):
    A=[np.diag([F(i==(t*t+t+1)%n) for i in range(n)]) for t in range(m+1)]
    for s in range(m):
      K=A[s];V=np.kron(A[s],I)
      for t in range(s+1,m+1):
        K=U@K;V=W@V;P=np.kron(A[t],I);b=A[t]@K;C=P@V
        assert np.array_equal(C,np.kron(b,np.linalg.matrix_power(U,t-s)));one+=1
        K=(I-A[t])@K;V=(I2-P)@V
        C0=ref([1+t,2,-1]);C1=ref([2,1+s,-2]);Q0=C0@np.diag([F(1),F(1),F(0)])@C0.T;Q1=C1@np.diag([F(1),F(0),F(0)])@C1.T
        Uj=np.linalg.matrix_power(U,t-s);v=np.kron(A[t],Q0)@np.linalg.matrix_power(W,t-s)@np.kron(A[s],Q1)
        assert np.array_equal(v,np.kron(A[t]@Uj@A[s],Q0@Uj@Q1));endpoint+=1
  print(json.dumps({'exact_hook_terms':checks,'rational_chord_lower':str(chord),'rational_chord_float':float(chord),'noncommuting_Haar_draws':numbers,'principal_angle_covariance_MC':mc,'exact_one_shore_first_arrivals':one,'exact_rectangular_endpoints':endpoint},indent=2,sort_keys=True))
if __name__=='__main__':main()

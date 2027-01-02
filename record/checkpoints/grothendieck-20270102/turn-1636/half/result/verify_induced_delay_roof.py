import numpy as np, json
from itertools import product
from fractions import Fraction
rng=np.random.default_rng(20270102)
maxerr={k:0. for k in ['unitarity','delay','gramian','resolvent','return_budget','fourier_clock','velocity']}
cnt={k:0 for k in maxerr}
def check(k,e,tol=1e-8):
    e=float(e);maxerr[k]=max(maxerr[k],e);cnt[k]+=1
    if e>tol:raise ValueError((k,e,tol))
for N in (5,8,11,16):
 for r in (1,2,N//2):
  for _ in range(3):
   U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
   d=N-r; A=U[:d,:d];B=U[:d,d:];C=U[d:,:d];D=U[d:,d:]
   I=np.eye(d);J=np.eye(r)
   def calc(theta):
    z=np.exp(1j*theta);X=z*np.linalg.solve(I-z*A,B)
    V=z*(D+C@X)
    return X,V
   def err(x):return np.linalg.norm(x)
   for theta in (0.,.11,.8,2.1,4.7):
    z=np.exp(1j*theta);X,V=calc(theta)
    check('unitarity',err(V.conj().T@V-J))
    XP=1j*np.linalg.solve(I-z*A,X);VP=1j*V+z*C@XP
    G=J+X.conj().T@X
    check('delay',err(-1j*V.conj().T@VP-G))
    Q=np.linalg.solve(np.eye(N)-z*U,np.eye(N)+z*U)
    K=np.linalg.solve(J-V,J+V)
    check('resolvent',err(Q[d:,d:]-K),1e-5)
    for q in (1,2,7):
     W=np.linalg.matrix_power(V,q)
     DP=sum(np.linalg.matrix_power(V,j)@VP@np.linalg.matrix_power(V,q-1-j) for j in range(q))
     Ge=sum(np.linalg.matrix_power(V,j).conj().T@G@np.linalg.matrix_power(V,j) for j in range(q))
     check('velocity',err(-1j*W.conj().T@DP-Ge))
   X=B.copy();S=np.zeros((d,d),complex);Rtot=D.conj().T@D
   for L in range(1,51):
    S+=X@X.conj().T
    # after adding X_n, its escape to P corresponds next return n+1
    Rtot+=X.conj().T@C.conj().T@C@X
    Xnext=A@X
    check('gramian',err(S-(I-np.linalg.matrix_power(A,L)@np.linalg.matrix_power(A,L).conj().T)))
    check('return_budget',err(Rtot+Xnext.conj().T@Xnext-J))
    X=Xnext
# Cyclic return tower: exact high Fourier frequency equals cumulative return clock.
# All 2^6 roof strings are exhaustive tower comparators, not native evidence.
cases=0
for gaps in product((1,3),repeat=6):
 r=len(gaps);a=Fraction(r,sum(gaps))
 for q in (1,2,6,7,12,25):
  n=[sum(gaps[(j+t)%r] for t in range(q)) for j in range(r)]
  for theta in (0.,.32,1.4):
   V=np.zeros((r,r),complex)
   for j,g in enumerate(gaps):V[(j+1)%r,j]=np.exp(1j*theta*g)
   W=np.linalg.matrix_power(V,q)
   intended=np.zeros((r,r),complex)
   for j,m in enumerate(n):intended[(j+q)%r,j]=np.exp(1j*theta*m)
   check('fourier_clock',np.linalg.norm(W-intended))
  if q%r==0 and set(Fraction(m)*a/q for m in n)!={Fraction(1)}: raise ValueError('tower clock')
  cases+=1
print(json.dumps(dict(counts=cnt,maxerr={k:format(v,'.9e') for k,v in maxerr.items()},tower_cases=cases),sort_keys=True))

import sys,json,itertools,math
from pathlib import Path
import numpy as np
from scipy.linalg import expm
# Reuse maintained literal symbol and ordinary Weyl implementation, not a surrogate model.
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'inverse-global'/'signed-coproduct-recovered'))
from verify_native_signed_difference_level_coproduct import bare,symbol,weyl
L=np.array([[3,-4],[-2,3]],dtype=np.longdouble); Li=np.array([[3,4],[2,3]],dtype=np.longdouble)
lam=np.longdouble(3)+2*np.sqrt(np.longdouble(2));rho=1/lam;Ps=(lam*np.eye(2,dtype=np.longdouble)-L)/(lam-rho);Pu=np.eye(2,dtype=np.longdouble)-Ps
checks={};errs={};bad={}
def chk(key,e,tol=2e-7):
 e=float(abs(e));checks[key]=checks.get(key,0)+1;errs[key]=max(errs.get(key,0),e)
 if e>tol:raise AssertionError((key,e,tol))
def phase_err(A,B):
 tr=np.trace(B.conj().T@A);return np.linalg.norm(A-B*tr/abs(tr))
for n in (5,7,9):
 tau=.002;co=symbol();W={k:weyl(n,*k).toarray() for k in co};M=bare(n);eye=np.eye(n,dtype=complex)
 def G(z):return weyl(n,-int(z[1]),int(z[0])).toarray()
 def U(x):
  v=np.asarray(np.remainder(L@np.asarray(x,dtype=np.longdouble),n),dtype=float)
  A=sum(c*np.exp(2j*np.pi*np.dot(k,v)/n)*W[k] for k,c in co.items());return expm(1j*n*tau*A)@M
 def S(x,a,p=15):
  X=np.eye(n,dtype=complex);Y=X.copy();v=np.asarray(x,dtype=np.longdouble).copy();a=np.asarray(a,dtype=np.longdouble).copy()
  for _ in range(p):
   X=U(v+a)@X;Y=U(v)@Y;v=np.remainder(L@v,n);a=rho*a
  return Y.conj().T@X
 def T(x,b,p=15):
  X=np.eye(n,dtype=complex);Y=X.copy();v=np.asarray(x,dtype=np.longdouble).copy();b=np.asarray(b,dtype=np.longdouble).copy()
  for _ in range(p):
   v=np.remainder(Li@v,n);b=rho*b;X=U(v+b).conj().T@X;Y=U(v).conj().T@Y
  return Y.conj().T@X
 def H(x,z):
  a=Ps@z;b=-(Pu@z);return S(x,a)@G(z)@T(x,b).conj().T
 def rect(x,a,b):return T(x,b)@S(x+b,a)@T(x+a,b).conj().T@S(x,a).conj().T
 for x in (np.array([0.,0.],dtype=np.longdouble),np.array([.37,-.24],dtype=np.longdouble)):
  for z,w in (([1,2],[-2,1]),([-3,1],[1,-1]),([2,0],[0,2])):
   z=np.array(z,dtype=int);w=np.array(w,dtype=int);a=Ps@z;b=-(Pu@w);Hz=H(x,z);Hw=H(x,w);Hs=H(x,z+w);R=rect(x,a,b)
   chk('exact_rectangle_up_to_scalar',phase_err(R,Hw.conj().T@Hs@Hz.conj().T))
   scalar=np.exp(2j*np.pi*np.linalg.det(np.array([z,w]))/(2*n));chk('ordinary_rectangle_scalar',np.linalg.norm(R-scalar*Hw.conj().T@Hs@Hz.conj().T))
   Sx=S(x,a);Tx=T(x,b)
   chk('stable_concatenation',phase_err(Sx@H(x+a,w)@Sx.conj().T,Hs@Hz.conj().T))
   chk('unstable_concatenation',phase_err(Tx@H(x+b,z)@Tx.conj().T,Hw.conj().T@Hs))
   # Wrong factor order must fail at the calibrated kick for at least one test.
   e=phase_err(R,Hz.conj().T@Hs@Hw.conj().T);bad['reversed_rectangle_order']=max(bad.get('reversed_rectangle_order',0),float(e))
   # real opposite-base pair; projective scalar removed by adjoint action.
   Rminus=rect(-x,-a,-b);Hwm=H(-x,-w);Hzm=H(-x,-z);Hsm=H(-x,-z-w)
   chk('negative_rectangle_exact',phase_err(Rminus,Hwm.conj().T@Hsm@Hzm.conj().T))
   # Exact affine character phase cancels for every integer z,w and real y.
   y=np.array([.17,-.41]);check=np.exp(-2j*np.pi*np.dot(w,y))*np.exp(2j*np.pi*np.dot(z+w,y))*np.exp(-2j*np.pi*np.dot(z,y));chk('affine_phase_cancel',abs(check-1),1e-12)
assert bad['reversed_rectangle_order']>1e-4,bad
# Elementary bounded-gap quadratic projection finite approximation by convergents
alpha=np.sqrt(2);p0,p1=1,3;q0,q1=1,2
for _ in range(7):
 p0,p1=p1,2*p1+p0;q0,q1=q1,2*q1+q0;q=q0;p=p0
 for t in np.linspace(-9,9,37):
  e=min(abs(t-j*alpha-round(t-j*alpha)) for j in range(q));assert e<=2/q+1e-10;checks['quadratic_projection_cover']=checks.get('quadratic_projection_cover',0)+1
print(json.dumps({'checks':checks,'maximum_errors':errs,'adverse':bad,'scope':'finite actual-symbol calibrated-kick holonomy algebra with finite cutoffs; literal asymptotic proof uses exact infinite transports'},indent=2,sort_keys=True))

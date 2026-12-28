"""Numerical chronological/sign check at moderate algebraic times, not a proof at tiny tau."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import numpy as np
from scipy.linalg import expm


def case(N,s,b0,b1):
    h=N//7; v=pow(2,-1,N); i8=pow(8,-1,N); x=np.arange(N)
    e=lambda t:np.exp(2j*np.pi*(t%N)/N)
    def r(t):
        return (1-np.real(e(7*t)))*(1+np.real(e(t)))
    A=np.diag(np.real(e(7*x))+r(x)/10+r(x)*np.imag(e(x))/100-.1).astype(complex)
    forward=(-3-4j)*r(x+v)/1000
    A[x,(x+1)%N]=forward; A[(x+1)%N,x]=forward.conjugate()
    K=expm(1j*s*A)
    M=e(-i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(N)
    D=np.diag(e(h*x)); P0=M@np.diag(e(b0*x)); P1=M@np.diag(e(b1*x))
    T0=K@P0; T1=K@P1
    Q0=P0@D@P0.conj().T
    Q1=P0@T0.conj().T@D@T0@P0.conj().T
    T=T1@T0
    Q2=P0@T.conj().T@D@T@P0.conj().T
    er=max(np.max(abs(Q1-K.conj().T@D@K)),
           np.max(abs(K@Q2@K.conj().T-T1.conj().T@D@T1)))
    assert er<1e-11
    lbl=((x+v-1)%N)//h
    def loss(Q):
        L=np.array([[np.sum(abs(Q[np.ix_(lbl==a,lbl==b)])**2) for b in range(7)] for a in range(7)])
        return 2/7-2*np.sum(L*L)/(N*N)
    l0,l1,l2=map(loss,(Q0,Q1,Q2))
    assert abs(l0)<1e-11 and abs(l1)<1e-11
    if N==7:
        assert np.max(abs(A-.9*np.eye(7)))<1e-13 and abs(l2)<1e-11
    else:
        assert l2>1e-6
    print(f"PASS N={N}, s={s}, b0,b1={b0},{b1}: chronological residual {er:.2g}, "
          f"normalized 2-tensor witness loss at third={l2:.5g}.")


if __name__=="__main__":
    for data in ((7,19,0,2),(21,19,0,2),(35,-27,4,0),(49,53,6,5),(63,11,8,7)):
        case(*data)

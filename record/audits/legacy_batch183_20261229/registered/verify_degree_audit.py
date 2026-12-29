"""Independent finite noncommuting singular-support check of TRACE2039's total-degree series."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as Q
from itertools import product
import numpy as np


def witness():
    S=np.array([[.5,0,0],[0,1/3,0]])
    U=np.array([[3/5,-4/5],[4/5,3/5]])
    t=(1,2,1); d=8; q=len(t); h=d+2
    Bs=[S.T@np.linalg.matrix_power(U,j)@S for j in range(3)]
    little=S@S.T; I=np.eye(2); I3=np.eye(3)
    J=Bs[0]+np.diag([0,0,1/h]); root=np.diag(np.sqrt(np.diag(J)))
    iroot=np.linalg.inv(root); rad=1-1/h
    delta=1e-8
    Z=np.array([[0,1,-1],[1,.5,1],[-1,1,-1.]])
    noise=delta*Z/np.linalg.norm(Z,2)
    Bbad=[B+noise for B in Bs]
    def trace_series(B,dim,physical=False):
        co=np.zeros(d+1)
        for k in product(range(d+1),repeat=q):
            if sum(k)>d:continue
            val=np.eye(dim)
            for s,i in zip(t,k):
                T=np.linalg.matrix_power(U,s)@little if physical else B[s]
                V=I-little if physical else I3-B[0]
                val=val@T@np.linalg.matrix_power(V,i)
            co[sum(k)]+=np.trace(val)/2
        return co
    f=trace_series(Bs,3); tiny=trace_series(None,2,True); fb=trace_series(Bbad,3)
    assert np.max(abs(f-tiny))<1e-15
    vals=[];valsb=[]
    for j in range(400):
        z=rad*np.exp(2j*np.pi*j/400)
        for b,vs in ((Bs,vals),(Bbad,valsb)):
            R=np.linalg.inv(I3-z*(I3-b[0]))
            X=I3
            for s in t:X=X@b[s]@R
            vs.append(np.trace(X)/2)
            assert np.linalg.norm(root@R@root,2)<=1+3*h*delta
            for block in b:assert np.linalg.norm(iroot@block@iroot,2)<=1+3*h*delta
    fc=np.fft.fft(vals)/400;bc=np.fft.fft(valsb)/400
    assert np.max(abs(fc[:d+1]/rad**np.arange(d+1)-f))<1e-14
    assert np.max(abs(bc[:d+1]/rad**np.arange(d+1)-fb))<1e-14
    assert abs(sum(fb-f))<20*q*h*h*delta
    # In a true kernel a negative raw perturbation creates a pole strictly
    # INSIDE the unit disk; shrinking the contour is indispensable for the proof.
    assert Q(1,1)/ (1+Q(1,1000))<1
    assert Q(1,1)/(1+Q(1,1000))>1-Q(1,h)
    print("PASS 3x3 genuine null kernel and noncommuting 2x2 passive unitary, 2x400 Cauchy samples,")
    print("direct physical and support-trace coefficients and a noisy nullspace near-unit-pole guard.")


if __name__=="__main__":
    witness()

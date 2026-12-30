#!/usr/bin/env python3
"""Synthetic finite replay of adaptive-q error and explicit generator/current-state algebra.
The reference Euler quadrature checks generator normalization, not analytic diffusion convergence."""
import numpy as np,json
from numpy.polynomial.hermite import hermgauss
rng=np.random.default_rng(20261230)
TWOPI=2*np.pi

def smooth(v,t):
    p=v[0]+2*v[1];r=v[1]
    g=np.exp(-t)*np.cos(p)+.3*np.sin(r)
    grad=np.array([-np.exp(-t)*np.sin(p),-2*np.exp(-t)*np.sin(p)+.3*np.cos(r)])
    H=np.array([[-np.exp(-t)*np.cos(p),-2*np.exp(-t)*np.cos(p)],[-2*np.exp(-t)*np.cos(p),-4*np.exp(-t)*np.cos(p)-.3*np.sin(r)]])
    return g,grad,H

def quadratic(H,a,b):return np.einsum('ijm,im,jm->m',H,a,b)

def check(N,L,M):
    z=np.exp(1j*TWOPI*np.arange(M)/M); x=np.array([2.1,7.3]);v=np.broadcast_to(x[:,None]/N,(2,M)).copy();B=z.copy()
    count=int(.8*N);amps=np.full(count,.15/np.sqrt(N));loc=rng.choice(count,int(N**.4),replace=False);amps[loc]=.35/N**.2;al=amps*np.exp(1j*rng.uniform(0,TWOPI,count))
    errors=[];qscaled=[];hardy=[];taylor=[];sumR=max_r=0.;tel_actual=tel_approx=0.
    for b in range(0,count,L):
        block=al[b:min(b+L,count)];l=len(block);vb=v.copy();As=[]
        for a in block:
            A=a*B;As.append(A);v=v+x[:,None]/N-2*np.imag(np.log(1-A[None,:]*np.exp(1j*v))-np.log(1-A)[None,:]);B=z*(B-np.conj(a))/(1-a*B)
        As=np.array(As);Q=np.sum(abs(block)**2);q=np.sum(abs(block));du=l/N;Z=As.sum(0);W=(As**2).sum(0);D=(Z**2-W)/2
        E=sum(As[j]*np.conj(As[h]) for j in range(l) for h in range(j)) if l>1 else np.zeros(M,complex)
        I=np.imag(E);E2=(abs(Z)**2-Q)/2+1j*I
        lin=2*np.imag((np.exp(1j*vb)-1)*Z)
        H2=np.imag((np.exp(2j*vb)-1)*W)+2*np.imag(np.exp(1j*vb)*(np.exp(1j*vb)-1)*D+np.exp(-1j*vb)*(np.exp(1j*vb)-1)*np.conj(E2))
        R=v-vb-x[:,None]*du-lin-H2
        qscaled.append(float(np.max(abs(R)))/(q**3+q*du))
        mark=np.exp(1j*(vb[0]+vb[1]));hardy.append(float(abs(np.mean(mark*Z**2))+abs(np.mean(mark*W)))/(q**3))
        g,grad,H=smooth(vb,(b+l)/N);g1,_,_=smooth(v,(b+l)/N)
        V1=2*np.sin(vb);V2=2*(np.cos(vb)-1)
        Aop=(quadratic(H,V1,V1)+quadratic(H,V2,V2))/4
        resid=np.einsum('im,im->m',grad,lin+H2)+.5*quadratic(H,lin,lin)-Q*Aop
        delta=g1-g;pred=du*np.einsum('im,i->m',grad,x)+Q*Aop+resid
        err=float(np.max(abs(delta-pred)));taylor.append(err/(q**3+q*du+du**2));sumR+=err;max_r=max(max_r,q**3+q*du+du**2)
        # True telescoping across arbitrary smooth test family with a time-dependent offset.
        gb,_,_=smooth(vb,b/N);time=(g-gb);tel_actual+=np.mean(g1-gb);tel_approx+=np.mean(pred+time)
    assert np.max(qscaled)<50 and np.max(taylor)<100 and np.max(hardy)<10
    assert abs(tel_actual-tel_approx)<=sumR+1e-10
    # Verify generator normalization on independent standard normal reference Euler quadrature.
    # The exact reference diffusion's second-order semigroup bound is analytic in the source.
    nodes,weights=hermgauss(12);nodes=np.sqrt(2)*nodes;weights=weights/np.sqrt(np.pi)
    euler=[]; euler_exact=[]
    for dt,Q in [(1e-3,3e-3),(2e-3,6e-3),(1e-2,2e-2)]:
        vv=rng.uniform(-2,6,(2,31));g,grad,H=smooth(vv,.7);V1=2*np.sin(vv);V2=2*(np.cos(vv)-1)
        ref=np.zeros(31)
        for m,t in enumerate(nodes):
            for k,s in enumerate(nodes):ref+=weights[m]*weights[k]*smooth(vv+x[:,None]*dt+np.sqrt(Q/2)*(V1*t+V2*s),.7)[0]
        def damped(k):
            drift=np.einsum('i,im->m',k,vv+x[:,None]*dt)
            var=Q/2*((np.einsum('i,im->m',k,V1))**2+(np.einsum('i,im->m',k,V2))**2)
            return np.exp(1j*drift-var/2)
        exact=np.exp(-.7)*np.real(damped(np.array([1.,2.])))+.3*np.imag(damped(np.array([0.,1.])))
        euler_exact.append(float(np.max(abs(ref-exact))))
        pred=g+dt*np.einsum('im,i->m',grad,x)+Q*(quadratic(H,V1,V1)+quadratic(H,V2,V2))/4
        euler.append(float(np.max(abs(ref-pred)))/(dt+Q)**2)
    assert max(euler)<300 and max(euler_exact)<1e-10
    return {'N':N,'block_L':L,'sparse_peak_alpha':float(max(abs(al))),'Q_total':float(np.sum(abs(al)**2)),'mesh':M,'num_blocks':len(qscaled),'adaptive_remainder_scaled_max':max(qscaled),'marked_Hardy_scaled_max':max(hardy),'current_state_Taylor_scaled_max':max(taylor),'telescoping_total_error':float(abs(tel_actual-tel_approx)),'sum_uniform_Taylor_errors':sumR,'Euler_generator_scaled_max':max(euler),'Euler_quadrature_vs_exact_Gaussian':max(euler_exact)}
print(json.dumps({'scope':'synthetic fixed coefficients: adaptive q-bound and explicit current-state quadrature checks; Euler reference generator normalization only; no native inference or full reference diffusion simulation','cases':[check(N,L,8192) for N,L in [(127,5),(511,7),(1023,9)]]},indent=2))

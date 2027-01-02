"""Independent off-block Fredholm, native normalization, singular-angle smoothness, Casimir tests."""
import itertools as it
import math
import json
import numpy as np
rng=np.random.default_rng(9427)
def bump(x,h=1.):
    y=np.zeros_like(x,float); t=np.abs(x)<.68
    y[t]=h*np.exp(-1/(1-(x[t]/.68)**2));return y
def deriv(x,h=1.):
    b=bump(x,h);j=np.abs(x)<.68
    b[j]*=-2*x[j]/(.68**2*(1-(x[j]/.68)**2)**2);return b
def ctr(t,n):return (t+n/2)%n-n/2
fred=grad=rotation=0;worst=0.;offratio=0.
for n in [5,8,13,19,25,36]:
 m=n*32; allx=np.arange(m)/32
 for h in [.1,1.3,3.8]:
    def rows(s):
        z=ctr(allx-s,n); g=1-np.exp(-bump(z,h)); ii=np.nonzero(g)[0]
        v=np.sqrt(g[ii,None]/m)*np.exp(2j*np.pi*allx[ii,None]*np.arange(n)[None,:]/n)
        return v
    v=rows(0);A=np.eye(len(v))-v@v.conj().T
    for s in np.linspace(1.48,n/2,10):
        w=rows(s);B=np.eye(len(w))-w@w.conj().T;L=v@w.conj().T
        whole=np.block([[A,-L],[-L.conj().T,B]])
        ab=np.linalg.slogdet(A)[1]+np.linalg.slogdet(B)[1]
        direct=np.linalg.slogdet(whole)[1]
        Schur=B-L.conj().T@np.linalg.solve(A,L)
        second=np.linalg.slogdet(A)[1]+np.linalg.slogdet(Schur)[1]
        e=abs(direct-second);worst=max(worst,float(e));assert e<1e-12
        cov=np.exp(direct)-np.exp(ab)
        hs=np.vdot(L,L).real
        assert cov<1e-12 and -cov<=np.exp(2*h/np.e)*hs+1e-12
        offratio=max(offratio,float(hs*(1+s)**2));fred+=1
 for z in range(10):
    th=np.sort(rng.uniform(0,2*np.pi,n))
    if z%2==0: th[:2]=th[-1]
    raw=np.arange(128*n)/128
    def ff(t,shift=0):
        dif=ctr(n*t[:,None]/(2*np.pi)-raw[None,:]-shift,n)
        return np.mean(np.exp(-bump(dif).sum(axis=0)))
    j=int(rng.integers(n));e=1e-6;u=np.zeros(n);u[j]=e
    fd=(ff(th+u)-ff(th-u))/(2*e)
    dif=ctr(n*th[:,None]/(2*np.pi)-raw[None,:],n)
    exact=float(np.mean(-np.exp(-bump(dif).sum(axis=0))*deriv(dif[j]))*n/(2*np.pi))
    assert abs(exact-fd)<2e-8 and abs(exact)<=1/(np.e*np.pi)+1e-11;grad+=1
    # compare common rotation with common origin, strong quadrature precision.
    d=float(rng.uniform(-1,1));assert abs(ff(th+d, n*d/(2*np.pi))-ff(th))<1e-13;rotation+=1
cas=0
for n in range(2,9):
 for a in it.combinations_with_replacement(range(-4,5),n):
    if sum(a):continue
    a=list(reversed(a));k=sum(max(0,x) for x in a)
    c=sum(x*x+(n-1-2*i)*x for i,x in enumerate(a))
    assert c>=n*k and c>=sum(x*x for x in a);cas+=1
print(json.dumps(dict(disjoint_true_projection_schur_probes=fred,maximum_logdet_difference=worst,
 max_observed_HS2_times_shift_squared=offratio,angle_derivative_tests_with_repeats=grad,
 exact_common_rotation_covariance=rotation,balanced_Casimir_bounds=cas),indent=2))

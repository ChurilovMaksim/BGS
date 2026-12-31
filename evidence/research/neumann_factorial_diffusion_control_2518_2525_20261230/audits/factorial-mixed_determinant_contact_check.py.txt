"""Finite witness only: mixed determinant coefficient vs distinct-label Poisson sums.
Uses the actual odd-level bare quadratic chirp and periodically wrapped Gaussian Gabor frame.
Nonzero noise is a shared static field. No fixed-strength limiting or Gaussian-tail claims."""
import json,itertools,math
from collections import Counter
import numpy as np
from scipy.linalg import expm
def need(test,tag):
    if not test:raise RuntimeError(tag)
if not __debug__:raise RuntimeError('Run without Python optimization.')
rng=np.random.default_rng(692713); counts=Counter(); worst=0.; second=[]; linear=[]
def check(b,t):need(b,t);counts[t]+=1
def bare(n):
    j,k=np.indices((n,n));v=np.zeros((n,n),complex)
    for l in range(4):
        h=k+n*l;v+=np.exp((-1j*np.pi/(4*n))*(3*j*j-2*j*h+3*h*h))
    return v*np.exp(1j*np.pi*(3*n)/4)/(2*np.sqrt(n))
def sample(n):
    j=np.arange(n);v=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-5,6));v/=np.linalg.norm(v)
    F=np.array([np.roll(v,l)*np.exp(2j*np.pi*j*u/n) for l,u in itertools.product(range(n),repeat=2)]).T/np.sqrt(n)
    check(np.linalg.norm(F@F.conj().T-np.eye(n))<1e-11,'tight_original_gaussian_frame')
    g=rng.normal(size=n*n);return (F*g)@F.conj().T
def permsign(a):return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
def fact(n,k,U,z,comparisons=True):
    global worst
    e=np.linalg.eigvals(U);W=np.stack([(1-abs(q)**2)/abs(1-q*e)**2 for q in z]);D=sum(np.prod(W[np.arange(k),js]) for js in itertools.permutations(range(n),k))
    if comparisons:
        G=[]
        for q in z:
            R=np.linalg.solve(np.eye(n)-q*U,np.eye(n));G.append((1-abs(q)**2)*R.conj().T@R)
        # Characteristic polarization over all permutations: each trace cycle is a
        # physical-basis product and the signs remove collisions between labels.
        tr=0j
        for perm in itertools.permutations(range(k)):
            seen=set();product=1+0j
            for i in range(k):
                if i in seen:continue
                C=np.eye(n,dtype=complex);j=i
                while j not in seen:
                    seen.add(j);C=C@G[j];j=perm[j]
                product*=np.trace(C)
            tr+=permsign(perm)*product
        d=abs(tr-D)/max(D,1e-10);worst=max(worst,d);check(d<5e-8,'physical_trace_cycle_distinct_label')
        if k>=2:check(np.prod(W.sum(axis=1))>D*(1+1e-7),'ordinary_intensities_wrong')
    return D
def derivative(U,H,z):
    n=len(U);k=len(z);G=[];D=[]
    for q in z:
        R=np.linalg.solve(np.eye(n)-q*U,np.eye(n));dR=R@(q*1j*H)@U@R;a=1-abs(q)**2
        G.append(a*R.conj().T@R);D.append(a*(dR.conj().T@R+R.conj().T@dR))
    ans=0j
    for target in range(k):
        for perm in itertools.permutations(range(k)):
            seen=set();product=permsign(perm)
            for i in range(k):
                if i in seen:continue
                j=i;C=np.eye(n,dtype=complex)
                while j not in seen:
                    seen.add(j);C=C@(D[j] if j==target else G[j]);j=perm[j]
                product*=np.trace(C)
            ans+=product
    return ans
for n in (5,7,9):
    I=np.eye(n);U=bare(n);check(np.linalg.norm(U.conj().T@U-I)<2e-13,'true_bare_unitarity')
    H=sample(n);check(np.linalg.norm(H@U-U@H)>1e-3,'noncommuting_gabor_direction')
    e=np.linalg.eigvals(U);phi=float(np.angle(e[0]))
    for k in (1,2,3,4):
        for th,age in ((-phi,.75),(.37,.45)):
            z=np.array([np.exp(-age*(1-.08*j)/n+1j*(th+j*.217)) for j in range(k)])
            D0=fact(n,k,U,z)
            vals={}
            for s in (1e-3,5e-4,-1e-3,-5e-4):
                V=expm(1j*s*H)@U
                check(np.linalg.norm(V.conj().T@V-I)<5e-13,'true_matrix_exponential_unitarity')
                vals[s]=fact(n,k,V,z)/D0
            c1=abs((vals[.001]-vals[-.001])/2);c2=abs((vals[.0005]-vals[-.0005])/2)
            v1=abs((vals[.001]+vals[-.001])/2-1);v2=abs((vals[.0005]+vals[-.0005])/2-1)
            if c2>2e-9:linear.append(c1/c2)
            v=(4*(vals[.0005]-vals[-.0005])/.001-(vals[.001]-vals[-.001])/.002)/3
            true=derivative(U,H,z)/D0
            check(abs(v-true)<1e-7*(1+abs(true)),'independent_exact_frechet_vs_richardson')
            if v2>2e-10:second.append(v1/v2);check(3.97<v1/v2<4.03,'antithetic_path_even_second_order')
    # Exact repeated eigenphases as adversarial baseline, not the native initial spectrum.
    C=np.diag(np.exp(1j*np.array([0.]*(n-2)+[.91,1.3])));fact(n,4,C,[.8,.61+.13j,.72-.12j,.51j])
print(json.dumps(dict(scope=__doc__,tests=dict(counts),count=sum(counts.values()),max_relative_cycle_error=worst,linear_ratio_range=[min(linear),max(linear)],antithetic_even_ratio_range=[min(second),max(second)]),indent=2,sort_keys=True))

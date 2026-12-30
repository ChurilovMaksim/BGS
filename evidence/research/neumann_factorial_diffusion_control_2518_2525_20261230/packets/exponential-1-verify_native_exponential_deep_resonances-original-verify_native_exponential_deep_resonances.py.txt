#!/usr/bin/env python3
"""Finite native bare contact, perturbed physical errors/probability controls are separate.
No finite sample certifies a rate in N."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import itertools,math,json
import numpy as np
from scipy.linalg import expm
def need(b,s):
    if not b: raise RuntimeError(s)
def B(n):
    j=np.arange(n);g=sum(np.exp(-np.pi*(j+k*n)**2/n) for k in range(-5,6));g/=np.linalg.norm(g)
    a=np.stack([abs(np.fft.fft(g*np.roll(g,-l)))**2 for l in range(n)],axis=1)
    return np.fft.ifft2(np.fft.fft2(a)**2).real/n
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+t)+3*(k+t)**2)/8) for t in range(4))
def W(n,u,l):
    j=np.arange(n);w=np.zeros((n,n),complex);w[j,(j+l)%n]=(-1)**(u*l)*np.exp(2j*np.pi*u*(j+l/2)/n);return w
def phi(x):return np.expm1(x)-x
def main():
    counts=dict(native_weyl=0,finite_cycle_mgf=0,ordered_moments=0,centered=0,strict_jensen=0,radian_mass=0,strip_tail=0,wrong_tail=0,shallow_selector=0,deep_selector=0)
    for n in (3,5,7,9):
        U=bare(n)
        for u,l in itertools.product(range(n),repeat=2):
            dest=((3*u+2*l)%n,(4*u+3*l)%n)
            need(np.linalg.norm(U@W(n,u,l)@U.conj().T-W(n,*dest))<4e-12,'original comb and normalized Weyl cycle signs')
            counts['native_weyl']+=1
    data=[]
    for n in (11,21,41,65,81,121,201):
        b=B(n);U,V=np.indices((n,n));smap=(((3*U+2*V)%n)*n+(4*U+3*V)%n).ravel()
        seen=np.zeros(n*n,bool);cycles=[]
        for i in range(n*n):
            if seen[i]:continue
            cycle=[];j=i
            while not seen[j]:cycle.append(j);seen[j]=True;j=smap[j]
            need(j==i,'permutation cycle');cycles.append(np.asarray(cycle))
        stats={}
        for cent in (False,True):
            delta=1/n if cent else 0
            raw=-np.log1p(-b.ravel()/(1+delta));signed=raw-math.log1p(delta)
            levels=np.concatenate([np.full(len(c),np.mean(signed[c])) for c in cycles]);need(abs(levels.sum()-signed.sum())<4e-11,'centered native determinant')
            if cent:
                need(levels.min()>=-math.log1p(delta)-1e-14 and np.min(levels)<0,'signed finite native depth');counts['centered']+=1
            else:
                need(np.min(levels)>-1e-13,'nonnegative depths')
            for m in (1,2,4,8,11):
                dest=np.arange(n*n);ds=np.zeros(n*n)
                for _ in range(m):ds+=signed[dest];dest=smap[dest]
                for eta in (.14,.32):
                    lhs=phi(eta*m*abs(levels)).sum();rhs=phi(eta*abs(ds)).sum()
                    need(lhs<=rhs+1e-9,'actual native cycle exponential singular majorization, incl abs centered')
                    counts['finite_cycle_mgf']+=1;counts['strict_jensen']+=int(rhs>lhs+1e-3)
                    for power in (2,3,4,5,6):
                        term=((eta*m*abs(levels))**power).sum()/math.factorial(power)
                        need(term<=lhs+1e-9,'all-order positive series moment extraction');counts['ordered_moments']+=1
            stats['centered' if cent else 'raw']={'max':float(max(abs(levels))),'mass_per_n':float(np.sum(levels)/n),'abs_deep_mass_per_n':float(np.sum(abs(levels[abs(levels)>.1]))/n)}
        data.append(dict(n=n,cycles=len(cycles),stats=stats))
    # Integral of the shifted periodic strip density agrees with the exact real-line
    # antiderivative. Compare the full primal periodization, not its Fourier quadrature.
    for width in (.09,.16,.31,.51):
        x=np.linspace(-np.pi,np.pi,8193);dx=x[1]-x[0]
        for frac in (0.,.15,.42,.5):
            u=frac*width
            f=sum((1/np.cosh(np.pi*(x+2*np.pi*k+1j*u)/(2*width))).real/(2*width) for k in range(-2,3))
            need(min(f)>=0 and abs(np.trapezoid(f,x)-1)<3e-12,'positive normalized periodization')
            for l,r in ((-.4,.73),(-1.6,-.4),(.05,1.3)):
                # Evaluate exact complex primitive atan(exp(...)) at the actual mesh endpoints.
                lo=np.searchsorted(x,l);hi=np.searchsorted(x,r)
                area=sum(2/np.pi*(np.arctan(np.exp(np.pi*(x[hi]+2*np.pi*k+1j*u)/(2*width)))-np.arctan(np.exp(np.pi*(x[lo]+2*np.pi*k+1j*u)/(2*width)))).real for k in range(-2,3))
                actual=np.trapezoid(f[lo:hi+1],x[lo:hi+1]); need(abs(actual-area)<2e-5,'exact complex strip arc primitive');counts['radian_mass']+=1
            for z in (1.,2.,3.,5.):
                end=np.searchsorted(x,z*width);tail=2*np.trapezoid(f[end:],x[end:]);need(tail<=4*math.exp(-np.pi*z/2)+1e-4,'positive kernel two-sided tails');counts['strip_tail']+=1
                counts['wrong_tail']+=int(tail>math.exp(-np.pi*z)*1.02)
    # Dimension-independent deterministic threshold algebra on mixtures spanning safe
    # and dangerous exponentially weighted depths.
    for m in (10,30,100,300):
        for v in (.3,1.2,2.1,7.,12.,32.):
            s=v/m; eta=1.
            for k in (1,max(1,m//8),max(1,m//3)):
                if v>=2:
                    need(math.sinh(k*s)/k<=6*math.exp(-v/2)*phi(v)+1e-12,'weighted tail bound below strip edge');counts['deep_selector']+=1
                else:
                    need(abs(math.sinh(k*s)/k-s)<=s*(math.cosh(k*s)-1)+1e-12,'shallow hyperbolic stability');counts['shallow_selector']+=1
    need(counts['strict_jensen']>70 and counts['wrong_tail']>35,'negative controls have nontrivial separation')
    return dict(status='PASS',scope='Actual periodized finite Gaussian contact with bare physical cat comparator; independent strip integrals/guards. Nonzero fixed kick asymptotic is proved analytically not extrapolated.',counts=counts,native_bare=data)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))

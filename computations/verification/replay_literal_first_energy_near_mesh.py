#!/usr/bin/env python3
"""Independent first-adjoint amplitude controls, including Nt≫1 at the literal t; rational constant guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math,json,itertools as it
import numpy as np
from fractions import Fraction as Q
import mpmath as mp
def ctab():
    x=np.arange(67)/67;q,p=np.meshgrid(x,x,indexing='ij')
    r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
    f=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100+r(q+.5)*(-3*np.cos(2*np.pi*p)+4*np.sin(2*np.pi*p))/500-.1
    Z=np.fft.fft2(f)/67**2;C={}
    for i,j in it.product(range(67),repeat=2):
        z=Z[i,j]*4000;ab=(round(z.real),round(z.imag));assert abs(z-complex(*ab))<2e-10
        if any(ab):C[((i+33)%67-33,(j+33)%67-33)]=ab
    assert len(C)==32 and max(abs(i)+abs(j) for i,j in C)<=10
    upper=sum(math.isqrt(a*a+b*b)+(math.isqrt(a*a+b*b)**2!=a*a+b*b) for a,b in C.values())
    assert Q(upper,4000)<=Q(117,100)
    return C
def expup(x,M=30):
    x=Q(x);p=Q(1);ss=p
    for j in range(1,M+1):p*=x/j;ss+=p
    return ss+p*x/(M+1)/(1-x/(M+2))
def main():
    C=ctab();pimax=Q(22,7)
    assert expup(Q(18,16))<Q(31,10)
    assert 2*pimax*10*Q(117,100)*Q(31,10)<250
    assert 3500**2*48*21**4< (2*10**7)**2
    assert Q(20,21)+Q(2*10**7,10**10)<Q(24,25)
    assert 4*pimax*Q(117,100)*10*expup(2*pimax*10*Q(4,100))<3000
    assert expup(Q(44,25))<Q(5827,1000) and Q(1414,1000)**2<2
    assert Q(44,50)-Q(7,8)==Q(1,200)
    mp.mp.dps=120
    w=lambda v:mp.exp((abs(v[0]-v[1]/mp.sqrt(2))-abs(v[0]+v[1]/mp.sqrt(2)))/16)
    F=lambda x,d=18:mp.nstr(x,d)
    Dt=mp.mpf(10)**-80
    Ns=[3,9,15,101,1231,10**40+3,10**80+1,10**120+21,10**240+9]
    dirs=[(1,0),(0,1),(3,-2),(7,4),(24,-11)]
    targets=[]
    for N in Ns:
        f=mp.mpf(N);cc={};sq=0;worst=mp.mpf(0)
        for v in dirs:
            u=(3*v[0]+2*v[1],4*v[0]+3*v[1]);su=max(map(abs,u));terms=[]
            for n,(a,b) in C.items():
                det=n[0]*u[1]-n[1]*u[0]
                coef=2*f*mp.sinpi(mp.mpf(det)/f)*mp.sqrt(a*a+b*b)/4000
                ratio=coef*w((u[0]+n[0],u[1]+n[1]))/w(v)
                assert abs(2*f*mp.sinpi(mp.mpf(det)/f))<=2*mp.pi*abs(det)*(1+mp.mpf('1e-110'))
                terms.append(abs(ratio)**2)
            norm=mp.sqrt(sum(terms))
            # Strict full Taylor tail for the *exact* finite kick, per |t|, after the true linear term.
            # (1-2250t)^(-su/9-2)<2 here, independently of N; verified using Bernoulli bounds.
            tmax=Q(1,10**80)
            assert (1-2250*tmax)**(su+2)>Q(1,2)
            tail=250**2*su*(su+9)*Dt*w(u)/w(v)
            k=max(map(abs,v));assert norm+tail<3500*k*mp.exp(-mp.mpf(k)/40)
            cc[str(v)]={'weighted_first_coefficient_norm':F(norm),'full_normalized_Taylor_error_upper':F(tail),'bare_quotient':F(w(u)/w(v))}
            sq+=norm**2;worst=max(worst,tail)
        targets.append(dict(N=str(N),N_times_literal_t=F(f*Dt),five_column_partial_HS_norm=F(mp.sqrt(sq)),maximum_full_exact_linearization_error_per_t_upper=F(worst),columns=cc))
    rep={'scope':'Literal first-adjoint differential in the true carrier, exact rational constant and Taylor-tail guards, 120-digit evaluations without subtracting nearly equal full matrices. Not an empirical Heisenberg-time limit.','mode_count':len(C),'rational_constant_checks':8,'actual_probe_columns':len(Ns)*len(dirs),'cases':targets}
    print(json.dumps(rep,sort_keys=True,indent=2)+'\n',end="")
if __name__=='__main__':main()

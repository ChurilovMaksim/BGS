import json, math, cmath
import numpy as np
rng=np.random.default_rng(42)
def check(b):
    if not b: raise RuntimeError('failed')
maxinv=0.; maximag=0.; adverse=0; cases=0
for n in (5,9,13):
    u=np.linspace(-.9,.9,n);pts=[(a,b) for a in u for b in u]
    for N in (3,41,97):
        rho=lambda x:1+.2*x[0]*x[1]
        w=lambda x:math.exp(-3*(x[0]**2+x[1]**2))
        f=lambda x:.1*x[0]**2*x[1]
        total=0j; asym=0j
        def ratio(x,y):
            R=(y[0],x[1]); S=(x[0],y[1]); J=rho(R)*rho(S)/(rho(x)*rho(y)); a,b=x;c,d=y
            area=(c-a)*(d-b)+.2*(c*c-a*a)*(d*d-b*b)/4
            phase=-2*math.pi*N*area+(f(R)+f(S)-f(x)-f(y))/N
            return math.sqrt(J)*cmath.exp(1j*phase),J,R,S
        for x in pts:
            for y in pts:
                r,J,R,S=ratio(x,y);rr,JJ,X,Y=ratio(R,S)
                maxinv=max(maxinv,abs(J*rr-r.conjugate()),abs(r*rr-1),abs(J*JJ-1));check(X==x and Y==y)
                W=w(x)*w(y)*w(R)*w(S)
                weight=rho(x)*rho(y)*W
                total+=weight*r;asym+=weight*(1+.2*x[0]*x[1])*r
        maximag=max(maximag,abs(total.imag)/max(abs(total),1));check(abs(total.imag)<1e-10)
        adverse+=int(abs(asym.imag)>1e-5);cases+=1
# Exact cyclic cross-overlap formula plus proper-period shift construction
count=0
for m in range(2,50):
    for n in range(2,50):
        M=m+n
        for p in range(1,M//2+1):
            if M%p: continue
            t=p if 4*p>=M else (M+4*p-1)//(4*p)*p
            check(M<=4*t<=2*M)
            cross=sum(1 for i in range(m) if (i+t)%M>=m)
            check(cross==min(t,M-t,m,n));count+=1
print(json.dumps(dict(area_cases=cases,max_involution_error=maxinv,max_relative_imag=maximag,asymmetric_adverse=adverse,cyclic_overlap_checks=count),sort_keys=True,indent=2))

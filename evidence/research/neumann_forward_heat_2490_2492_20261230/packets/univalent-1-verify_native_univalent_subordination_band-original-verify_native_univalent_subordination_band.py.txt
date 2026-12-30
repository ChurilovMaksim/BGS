import cmath
import json
import math
import random
import numpy as np

if not __debug__:
    raise RuntimeError('optimization disabled')

def req(condition, message):
    if not condition:
        raise RuntimeError(message)

def exp_series(q, P):
    f=np.zeros(P+1,complex)
    f[0]=cmath.exp(q[0])
    jq=np.arange(1,P+1)*q[1:P+1]
    for n in range(1,P+1):
        f[n]=np.dot(jq[:n],f[n-1::-1])/n
    return f

def C_series(U,A,a,P):
    N=len(U)
    c=np.ones(P+1,complex)
    for m in range(1,P+1):
        z=a*m/N
        sh=cmath.sinh(z)/z if z != 0 else 1
        c[m]=2/N*sum(x**m for x in U)*math.exp(-A*m/N)*sh
    return c

def C_value(U,A,a,z):
    N=len(U)
    if a==0:
        r=math.exp(-A/N)
        return sum((1+r*z*x)/(1-r*z*x) for x in U)/N
    r1=cmath.exp(-(A+a)/N);r2=cmath.exp(-(A-a)/N)
    return 1+sum(cmath.log(1-r1*z*x)-cmath.log(1-r2*z*x) for x in U)/a

def B_series(U,a,P):
    r=math.exp(-a/len(U));g=np.zeros(P+1,complex);g[0]=1
    for z in U:
        h=np.zeros(P+1,complex);h[0]=-r*z.conjugate()*g[0]
        for k in range(1,P+1):h[k]=r*z*h[k-1]+g[k-1]-r*z.conjugate()*g[k]
        g=h
    return g

def log_series(f,P):
    # Coefficients via f' = f L'.
    l=np.zeros(P+1,complex);l[0]=cmath.log(f[0])
    for n in range(1,P+1):
        sub=sum(j*l[j]*f[n-j] for j in range(1,n))
        l[n]=(n*f[n]-sub)/(n*f[0])
    return l

def psi_fixed(U,A,a,k,w):
    z=0j
    for _ in range(3500):
        nxt=w*cmath.exp(-k*C_value(U,A,a,z)/len(U))
        if abs(nxt-z)<2e-14:
            return nxt
        z=nxt
    raise RuntimeError('subordination fixed point failed to converge')

R=random.Random(92052)
cases=[]
for N in (1,3,7,17,31):
    cases += [([1+0j]*N,'repeat'),([cmath.exp(2j*math.pi*j/N) for j in range(N)],'clock'),([cmath.exp(2j*math.pi*(.004*R.random() if j<N//2 else R.random())) for j in range(N)],'cluster')]
metrics=dict(positive=0,lagrange=0,repeated_area=0,area=0,root=0,complex_a=0,identity=0,moving=0,wrong_factor_rejections=0,wrong_sign_rejections=0,fold=0,max_lagrange_error=0.,max_identity_error=0.,max_fixed_residual=0.,max_area_ratio=0.,max_dirichlet_ratio=0.,min_phi_ratio=1.,max_moving_ratio=0.)
for U,kind in cases:
    N=len(U)
    for k in (.18,1.3,4.):
        P=max(20,math.ceil(2.0*N)+2);A=3*k
        amin=.25*k;amax=1.6*k
        # All actual compact-band p satisfy a_p<A.
        ps=list(range(max(1,math.ceil(.25*N)),math.floor(1.6*N)+1))
        if ps:
            v=[]
            for p in ps:
                a=k*p/N
                c=C_series(U,A,a,p)
                b=exp_series(-a*c,p)[p]
                B=B_series(U,a,p)
                phase=cmath.prod([-z for z in U]).conjugate() if hasattr(cmath,'prod') else math.prod([-z for z in U]).conjugate()
                err=abs(phase*b-math.exp(-A*p/N)*B[p]);metrics['max_identity_error']=max(metrics['max_identity_error'],err)
                req(err<3e-8,'moving Blaschke identity')
                metrics['identity']+=1
                if abs(phase*exp_series(a*c,p)[p]-math.exp(-A*p/N)*B[p])>1e-5:metrics['wrong_sign_rejections']+=1
                v.append(b)
            CkN=2*k*math.exp(2*k/N+2*math.sqrt(2*k/N));M2=1.6*CkN
            rho=(A-amax)/2;bound=2*M2*(1+((amax-amin)/rho)**2)
            ratio=float(sum(abs(z)**2 for z in v)/bound)
            req(ratio<=1+1e-7,'moving coefficient bound');metrics['max_moving_ratio']=max(metrics['max_moving_ratio'],ratio);metrics['moving']+=1
        for a in (0j,.5*k+0j,1.6*k+0j,(A-.07*k)+.8j*k,-(A-.07*k)+6j*k,1j*19*k):
            if a.imag:metrics['complex_a']+=1
            c=C_series(U,A,a,P)
            # Independently compute Psi coefficients and moving coefficients via series exponentiation.
            psi=np.zeros(P+2,complex);b=np.zeros(P+1,complex)
            for p in range(1,P+2):
                f=exp_series(-k*p/N*c,p-1 if p==P+1 else p)
                psi[p]=f[p-1]/p
                if p<=P:b[p]=f[p]
            L=log_series(psi[1:],P)
            for p in range(1,P+1):
                err=abs(b[p]-p*L[p]);metrics['max_lagrange_error']=max(metrics['max_lagrange_error'],err)
                req(err<4e-7,'Lagrange factor')
                if p>1 and abs(b[p]-L[p])>1e-5:metrics['wrong_factor_rejections']+=1
                metrics['lagrange']+=1
            rem=float(sum(p*abs(psi[p])**2 for p in range(2,P+2)))
            cap=-math.expm1(-2*k/N)
            req(rem<=cap+2e-7,'area theorem partial')
            metrics['max_area_ratio']=max(metrics['max_area_ratio'],rem/cap);metrics['area']+=1
            if kind=='repeat':metrics['repeated_area']+=1
            val=float(sum(abs(b[p])**2/p for p in range(1,P+1)))
            dc=2*k/N*math.exp(2*k/N+2*math.sqrt(2*k/N))
            req(val<=dc+2e-7,'Dirichlet moving bound');metrics['max_dirichlet_ratio']=max(metrics['max_dirichlet_ratio'],val/dc)
            for w in (.21+.13j,.72-.11j,.971j):
                C=C_value(U,A,a,w);req(C.real>0,'complex Herglotz positivity');metrics['positive']+=1
                z=psi_fixed(U,A,a,k,w)
                x=C_value(U,A,a,z).real;req(x>0,'positive at subordination')
                req(x<=1+math.sqrt(2*N/k)+1e-6,'coth scalar bound')
                res=abs(z-w*cmath.exp(-k*C_value(U,A,a,z)/N));req(res<1e-11,'fixed point residual')
                lower=math.exp(-k/N-math.sqrt(2*k/N));ratio=abs(z/w)/lower;req(ratio>=1-1e-9,'nonvanishing phi')
                metrics['min_phi_ratio']=min(metrics['min_phi_ratio'],ratio);metrics['max_fixed_residual']=max(metrics['max_fixed_residual'],res);metrics['root']+=1
# Explicit adverse real-transport derivative at clustered spectrum U=I.
for N in (128,512,2048):
    A=.8;k=1.3;r=math.exp(-A/N);th=2*A/N
    Yprime=2*r*((1+r*r)*math.cos(th)-2*r)/(1-2*r*math.cos(th)+r*r)**2
    req(1+k*Yprime/N<0,'real folded transport negative control');metrics['fold']+=1
req(metrics['wrong_factor_rejections']>100 and metrics['wrong_sign_rejections']>100,'nonvacuous negative controls')
print(json.dumps(metrics,sort_keys=True))

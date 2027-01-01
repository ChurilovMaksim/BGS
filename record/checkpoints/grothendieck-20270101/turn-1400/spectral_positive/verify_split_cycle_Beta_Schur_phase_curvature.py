import itertools, math,json
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad

def cycles(p):
    n=len(p); seen=set(); cs=[]
    for i in range(n):
        if i not in seen:
            l=[];j=i
            while j not in seen:
                seen.add(j);l.append(j);j=p[j]
            cs.append(l)
    return cs

def hook_values(Z,K):
    h=[F(1)];e=[F(1)]
    for n in range(1,K+1):
        h.append(sum(F(Z[i])*h[n-i] for i in range(1,n+1))/n)
        e.append(sum(F((-1)**(i-1)*Z[i])*e[n-i] for i in range(1,n+1))/n)
    return lambda n,r:sum((-1)**j*h[n-r+j]*e[r-j] for j in range(r+1))
checks=[]
for Z in ([0,0,-1,2,-1,-1,2,-1,2],[0,0,3,-2,1,-4,2,1,-3],[0,0,-2,-3,4,0,-5,2,1]):
    s=hook_values(Z,8)
    for k in range(2,8):
        S=0;T=0
        for pi in itertools.permutations(range(k)):
            cs=cycles(pi)
            if len(cs)>2:continue
            rel=tuple((v-1)%k for v in pi)
            W=math.prod(Z[len(c)] for c in cycles(rel))
            if len(cs)==1:S+=W
            elif len(cs)==2:T+=2*len(cs[0])*len(cs[1])*W
        Sc=math.factorial(k-1)*sum(s(k,r)/math.comb(k-1,r) for r in range(k))
        Tc=math.factorial(k)*sum((k-1-2*r)*s(k,r)/math.comb(k-1,r) for r in range(k))
        assert S==Sc and T==Tc
        B=F(T,k*k*math.factorial(k-1))
        g1=sum(s(k,r)*F(math.factorial(r)*math.factorial(k-1-r),math.factorial(k)) * F(k-1-2*r,k+1) for r in range(k))
        assert B==(k+1)*g1
        checks.append((k,S,T,str(B)))
# Composition moment exact brute force.
dur=[]
for k in range(3,8):
  for L in (1,3):
    for s in (0,1,3,7):
      comps=[r for r in itertools.product(range(s+1),repeat=k) if sum(r)==s]
      E=F(sum((L+r[0])*(L+r[1]) for r in comps),len(comps));m=k*L+s
      formula=F(m*m,k*k)*(1-F(s*(s+k),m*m*(k+1)))
      assert E==formula
      dur.append((k,L,s,str(E)))
# Exact phase curvature replay comparing spectral derivative via Haar moment contraction (Monte Carlo sanity).
rng=np.random.default_rng(907145);curv=[]
for N,m in ((4,3),(5,5),(7,10)):
    a=np.exp(1j*rng.uniform(0,2*np.pi,N)); pp=np.array([np.sum(a**d) for d in range(m+1)])
    target=2*m/(N*(N+1))*(m*N-N*abs(pp[m])**2-np.real(np.conj(pp[m])*np.sum(pp[1:m]*pp[m-1:0:-1])))
    E=rng.exponential(size=(160000,N));W=E/E.sum(axis=1)[:,None]
    q=W@np.array([a**d for d in range(m+1)]).T
    vals=2*m*m*abs(q[:,m])**2-2*m*np.real(np.conj(pp[m])*np.sum(q[:,:m]*q[:,m:0:-1],axis=1))
    se=vals.std()/np.sqrt(len(vals));assert abs(vals.mean()-target)<6*se+1e-8
    curv.append((N,m,float(target),float(vals.mean()),float(se)))
# Endpoint asymptotic in exact flat determinant model h=z-log(1+z+z²).
def g(z,u):return z+np.log(1-z*u+z*z*u*u)-np.log(1+z*(1-u)+z*z*(1-u)**2)
def gu(z):return z*z*(1+z)/(1-z+z*z)
ends=[]
for z in (.12,.21,.3):
 for D in (500,3000,12000):
    g0=g(z,1.)
    # use stable quadrature on v=D(1-u) for large D
    def fn(v,s):return np.exp(D*(g(s,1-v/D)-g0))/D
    top=quad(lambda v:fn(v,z),0,D,epsabs=1e-12,limit=250)[0]-np.exp(-D*g0)
    plus=quad(lambda v:2*v/D*fn(v,z),0,D,epsabs=1e-12,limit=250)[0]-np.exp(-D*g0)
    def int_u(s):
        return quad(lambda v:(-1+2*v/D)*fn(v,s),0,D,epsabs=1e-11,limit=200)[0]
    # s→0 integrand cancellation; ratio negligible at small s for large D.
    I=quad(lambda q:int_u(z-q/D)/(D*(z-q/D)),0,D*z*(1-1e-5),epsabs=1e-11,limit=250)[0]
    a=D*plus/top;b=D*I/top
    eps=z;t=1
    target=(1+eps*eps)/gu(z)
    residual=a+(1-eps*eps)*b
    if D==12000:
      assert abs(a-2/gu(z))/(2/gu(z))<.03,(z,D,a)
      assert abs(b+1/gu(z))/(1/gu(z))<.03,(z,D,b)
      assert abs(residual-target)/target<.05,(z,D,residual,target)
    ends.append(dict(z=z,D=D,first=a,integral=b,residual=residual,target=target))
with open('verify_split_cycle_Beta_Schur_phase_curvature.json','w') as f:json.dump({'status':'PASS','character_cases':checks,'duration_cases':dur,'curvature_controls':curv,'endpoint_controls':ends},f,indent=2)

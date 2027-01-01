import numpy as np, math,json
from fractions import Fraction as F
rng=np.random.default_rng(774)
checks=0;mx=0.;control={}
# scalar primitive factors; direct neutral enumeration by convolution of upper/lower coefficients
for P in (3,5,7,9):
 orbs=[(d,.1**d*np.exp(1j*rng.uniform(-np.pi,np.pi))) for d in range(1,P+1,2) for _ in range(3)]
 n=120;c=np.zeros(n+1,complex);c[0]=1
 for d,q in orbs:
  a=np.zeros(n+1,complex);a[0]=1
  for r in range(1,n//d+1):a[d*r]=2*q**r
  c=np.convolve(c,a)[:n+1]
 t=np.arange(4096)*2*np.pi/4096;z=np.exp(1j*t);f=np.ones(len(t),complex);p=np.zeros(P+1,complex)
 for d,q in orbs:
  f*=(1+q*z**d)/(1-q*z**d)
  for m in range(d,P+1,d):p[m]+=d*q**(m//d)
 logfield=4*np.real(sum(p[m]*z**m/m for m in range(1,P+1,2)))
 norm=np.mean(abs(f)**2);coef=np.dot(c,c.conj()).real
 assert abs(norm-coef)<1e-12
 # exact low coefficient recurrence from odd trace field
 b=np.zeros(P+1,complex);b[0]=1
 for m in range(1,P+1):b[m]=sum(2*p[j]*b[m-j] for j in range(1,m+1,2))/m
 assert np.max(abs(b-c[:P+1]))<1e-14
 mx=max(mx,abs(norm-coef));checks+=1
 # compare direct odd log tail to actual norm, exactly finite geometric bound
 tail_bound=sum(2*sum(abs(q)**r/r for r in range(3,121,2) if d*r>P) for d,q in orbs)
 assert abs(np.log(norm/np.mean(np.exp(logfield))))<=2*tail_bound+1e-12
# parity matched denominator asymptotic harmonic normalization
for P in (10,100,1000,10000):
 odd=sum(1/d for d in range(1,P+1,2));ratio=math.exp(-4*odd)*4*P**2*math.exp(2*np.euler_gamma)
 assert abs(ratio-1)<=3/P
 checks+=1
# equal and opposite local phases: strict coherent norm control
q=.2;z=np.exp(1j*np.arange(8192)*2*np.pi/8192);f=(1+q*z)/(1-q*z);g=np.mean(abs(f)**2)
control={'opposite':float(np.mean(abs(f/f)**2)),'matched':float(g*g),'equal':float(np.mean(abs(f)**4))}
assert control['opposite']<control['matched']<control['equal']
# endpoint derivative exact positivity; threshold>1
p=F(11,20);hp=lambda z:p*p*z*(p*z-1)/(1+p*z+p*p*z*z)
a=hp(F(3,4));b=hp(-F(1,2));assert a+b==F(967879,6178690) and 1-2*a/(a+b)>1
# echo pole with geometric residue and coefficient explosion at slow P
L=1.13+0.07j
for P in (10,30,90):
 c=np.zeros(P+1,complex);c[0]=1
 for m in range(1,P+1):c[m]=sum(2*(L**j+.2*.4**j)*c[m-j] for j in range(1,m+1,2))/m
 assert abs(c[-1]/L**P)>1
 checks+=1
out=dict(cases=checks,parseval_max_error=mx,phase_controls=control,endpoint_exact=True,pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')

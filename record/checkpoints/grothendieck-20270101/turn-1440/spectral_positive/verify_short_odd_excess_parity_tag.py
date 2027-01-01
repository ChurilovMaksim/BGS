import math,json,numpy as np
from fractions import Fraction as F

def C(n,k):return math.comb(n,k) if 0<=k<=n else 0

def arrays(N,k,r,d,which,q,j):
 l=k-r
 if which==1:return math.factorial(l)*math.factorial(r)/N**k*C(q-l*d-1+l,l)*C(j-r*d+r,r)
 if which==2:return math.factorial(l-1)*math.factorial(r+1)/N**k*C(q-(l-1)*d-1+l-1,l-1)*C(j-(r+1)*d+r+1,r+1)
 return k*math.factorial(l-1)*math.factorial(r)/N**k*C(q-l*d+l-1,l-1)*C(j-r*d+r,r)

def row(N,m,k,r,d,p0,u,v,which,h):
 out=0.
 # original j indexing, direct and strict reflected
 for j in range((N-u-v)//2+1):
  for a,b in [(0,0),(0,1),(1,0),(1,1)]:
   A=j+u+h*a;B=j+v+h*b;s=(-1)**(a+b)
   if A+B<=N:
    q=m-p0-j
    out+=s*A*B*arrays(N,k,r,d,which,q,j)
   if A+B<N:
    q=m-p0-N+j+u+v+h*(a+b)
    out+=s*(N-A)*(N-B)*arrays(N,k,r,d,which,q,j)
 return out/N

def full(N,m,k,r,d,p0,u,v):
 return row(N,m,k,r,d,p0,u,v,1,1)+row(N,m,k,r,d,p0,u,v,2,1)+row(N,m,k,r,d,p0,u,v,3,d)-row(N,m,k,r,d,p0+1,u+1,v+1,3,d-1)

def tag(N,m,k,r,d,short):
 return sum((-1)**(a+b)*full(N,m,k,r,d,short,short*a,short*b) for a,b in [(0,0),(0,1),(1,0),(1,1)])

def bv(t,k,r):
 u=t-.5;v=.5;l=k-r
 return (r*u**l*v**(r-1) if r else 0)+(r+1)*u**(l-1)*v**r

records=[]
for k in (3,4):
 for r in range(k):
  errs=[]
  for N in (301,1201,4801,19201):
   m=int(1.3*N);d=math.ceil(N**(2/3)/4)
   actual=tag(N,m,k,r,d,3);ref=-bv(m/N,k,r)/2
   even=tag(N,m,k,r,d,2)
   errs.append(abs(actual-ref))
   records.append(dict(k=k,r=r,N=N,d=d,odd=actual,ref=ref,even=even))
   if N==19201:assert actual<0 and abs(actual-ref)<.12 and abs(even)<.03,(k,r,actual,ref,even)
  assert errs[-1]<errs[0],(k,r,errs)
# numerical range quadratic: explicit exhaustive scalar grid roots and smaller-disk lower margin
p=.55;mins=1.
angles=np.linspace(0,2*np.pi,129)
ss=np.sqrt(1.79)*np.exp(1j*angles)
quadratic=0
for aa in np.linspace(-np.sqrt(p),np.sqrt(p),37):
 for bb in np.linspace(0,p,37):
  roots=np.roots([bb,-aa,1]) if bb>0 else (np.array([1/aa]) if aa else np.array([]))
  assert all(abs(z)>=1/np.sqrt(p)-1e-12 for z in roots)
  mins=min(mins,np.min(abs(1-aa*ss+bb*ss*ss)));quadratic+=1
assert mins>0
# Exact rational positive exponent
assert sum((F(11,16)**j/math.factorial(j) for j in range(5)),F(0))>F(10129,5124)
# Exact finite local excess-profile enumeration with a genuinely complex trace and all common multiplicities.
rng=np.random.default_rng(814)
profile_checks=0
for period in (3,5,7):
 for reps in range(4):
  # coefficients of det(I-Y xi T)/det(I-xi T), truncated to common-multiplicity order 6
  def coeff(a,Y,L=8):
   z=np.array([1.+0j]+[0j]*L)
   for e in a:z=np.convolve(z,np.array([1]+[(1-Y)*e**n for n in range(1,L+1)]))[:L+1]
   return z
  phase=rng.uniform(-np.pi,np.pi)
  eigs=[np.array([.08*np.exp(1j*phase),.009*np.exp(1j*phase)]),np.array([.07*np.exp(1j*(phase+.1)),.008*np.exp(1j*(phase+.1))])]
  c=[coeff(a,-1) for a in eigs]; cap=6
  Hp=[np.array([z[j+1]*z[j].conjugate() for j in range(cap+1)]) for z in c]
  Hm=[z.conjugate() for z in Hp]
  total=(np.convolve(Hp[0],Hm[1])+np.convolve(Hp[1],Hm[0]))[:cap+1]
  brute=np.zeros(cap+1,complex)
  for ja in range(cap+2):
   for jb in range(cap+2):
    for ka in range(cap+2):
     for kb in range(cap+2):
      if ja+ka!=jb+kb or ja+ka<1 or ja+ka>cap+1:continue
      if (ja-jb,ka-kb) not in [(1,-1),(-1,1)]:continue
      brute[ja+ka-1]+=c[0][ja]*c[0][jb].conjugate()*c[1][ka]*c[1][kb].conjugate()
  assert np.max(abs(total-brute))<1e-14 and abs(total.imag).max()<1e-14 and total.real.sum()>0
  assert all(np.max(abs(coeff(e,1)[1:]))==0 for e in eigs)
  profile_checks+=1
out=dict(local_exact_profile_cases=profile_checks,row_cases=len(records),quadratic_cases=quadratic,quadratic_boundary_min=float(mins),exact_positive_exponent=True,records=records,pass_all=True)
print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')

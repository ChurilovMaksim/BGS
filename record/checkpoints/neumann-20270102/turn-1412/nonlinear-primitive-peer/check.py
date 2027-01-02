import numpy as np, math, json, random
from numpy.polynomial.legendre import leggauss
nodes,weights=leggauss(65)
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
# Synthetic, nonconstant normalized density invariant under determinant-one axis transport.
# This is an independent algebraic quadrature, not a reconstruction of actual FM001.
def a(u,s):return 1+.08*u*s+.025*(u*s)**2
def native(x,b,N,R):
 amp=np.sqrt(a(x/(N*R),b)*a(x/N,b))
 # Integral_0^x int_(b/R)^b a(u/N,y) dy du, integrated exactly for polynomial a.
 phase=x*b*(1-1/R)+.08*x*x*b*b*(1-R**-2)/(4*N)+.025*x**3*b**3*(1-R**-3)/(9*N*N)
 defect=.03*np.sin(x*b/N)
 return amp*np.exp(2j*np.pi*phase+1j*defect)
def integral(f,A,B,C,D):
 x=(A+B)/2+(B-A)/2*nodes[:,None]; y=(C+D)/2+(D-C)/2*nodes[None,:]
 return (B-A)*(D-C)/4*np.sum(weights[:,None]*weights[None,:]*f(x,y))
rng=random.Random(545026)
for k in range(40):
 p=1+k%3; R=[rng.uniform(5.1,5.9) for _ in range(p)]
 am=np.array([rng.uniform(.5,.8) for _ in range(p)]);ap=np.array([rng.uniform(.5,.8) for _ in range(p)])
 bm=np.array([rng.uniform(.5,.8) for _ in range(p)]);bp=np.array([rng.uniform(.5,.8) for _ in range(p)])
 N=float(rng.randrange(9,65)); Rd=math.prod(R)
 for x in range(p):
  for t in range(2,5):
   y=(x+t)%p; prev=(x-1)%p
   Rt=math.prod(R[(x+i)%p] for i in range(t)); v=N/Rt; vn=v/R[y]; f=lambda u,b:native(u,b,N,Rd)
   a0,b0=-v*am[y],v*ap[y]; a1,b1=-vn*am[(y+1)%p],vn*ap[(y+1)%p]
   stable=[(-bm[x],-bm[prev]/R[prev]),(bp[prev]/R[prev],bp[x])]
   full=sum(integral(f,a0,b0,c,d) for c,d in stable); inner=sum(integral(f,a1,b1,c,d) for c,d in stable)
   shell=sum(integral(f,a,b,c,d) for a,b in [(a0,a1),(b1,b0)] for c,d in stable)
   check(abs(shell-(full-inner))<3e-12,'exact nonlinear field first tiling')
   # Determinant-one change x=v*u, b=y/v. Product dependence in integrand is invariant.
   changed=sum(integral(f,-am[y],ap[y],v*c,v*d) for c,d in stable)
   check(abs(changed-full)<3e-12,'terminal rescale exact')
 # stable tiling across fixed terminal anchors, nonconstant asymmetric phase.
 for y in range(p):
  f=lambda u,b:native(u,b,N,Rd)
  total=0j; all_st=[]
  for t in range(2,6):
   x=(y-t)%p;prev=(x-1)%p;Rt=math.prod(R[(x+i)%p] for i in range(t));v=N/Rt
   st=[(-v*bm[x],-v*bm[prev]/R[prev]),(v*bp[prev]/R[prev],v*bp[x])]
   all_st.append(st)
   total+=sum(integral(f,-am[y],ap[y],c,d) for c,d in st)
  for t in range(3):
   check(abs(all_st[t][0][1]-all_st[t+1][0][0])<1e-14 and abs(all_st[t][1][0]-all_st[t+1][1][1])<1e-14,'adjacent stable faces')
  union=integral(f,-am[y],ap[y],all_st[0][0][0],all_st[-1][0][1])+integral(f,-am[y],ap[y],all_st[-1][1][0],all_st[0][1][1])
  check(abs(union-total)<3e-12,'exact nonlinear second tiling')
# Wrong omission of imaginary insertion or fixed terminal factor yields nonzero discrepancy.
z=integral(lambda u,b:native(u,b,41,5.8),.1,.7,.2,.6)
bare=integral(lambda u,b:np.exp(2j*np.pi*u*b*(1-1/5.8)),.1,.7,.2,.6)
check(abs(z-bare)>1e-7,'nonlinear/imaginary omission rejected')
# exact exponent safety margins.
check(.99*.49699>.4920 and .99-.49701>.4920 and 1-.49701>.4920,'boundary exponent')
check(.4920-2*.245002>.0019,'hinge after root count')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))

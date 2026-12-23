"""Exact formal Laurent extraction of the CUE rank-one Toeplitz scaling benchmark."""
from fractions import Fraction as F
from math import comb,factorial
def require(ok):
 if not ok: raise ArithmeticError("exact Laurent coefficient check")
NMAX=14
one={(0,0):F(1)}
def add(*ps):
 out={}
 for p in ps:
  for k,v in p.items():out[k]=out.get(k,F(0))+v
 return {k:v for k,v in out.items() if v}
def scale(p,s):return {k:v*s for k,v in p.items() if v*s}
def mul(p,q):
 out={}
 for (i,j),a in p.items():
  for (k,l),b in q.items():
   x=(i+k,j+l);out[x]=out.get(x,F(0))+a*b
 return {k:v for k,v in out.items() if v}
def padd(p,w):return {(i,j+w):a for (i,j),a in p.items()}
def sadd(p,q):return [add(p[i],q[i]) for i in range(NMAX+1)]
def sscale(p,c):return [scale(a,c) for a in p]
def smul(p,q):return [add(*(mul(p[j],q[i-j]) for j in range(i+1))) for i in range(NMAX+1)]
def sw(p,w):return [padd(a,w) for a in p]
def exp(p):
 require(not p[0]);o=[one]
 for n in range(1,NMAX+1):o.append(scale(add(*(scale(mul(p[j],o[n-j]),j) for j in range(1,n+1))),F(1,n)))
 return o
def inv1(p):
 require(not p[0]);o=[one]
 for n in range(1,NMAX+1):o.append(scale(add(*(mul(p[j],o[n-j]) for j in range(1,n+1))),-1))
 return o
uplus=[{}];uminus=[{}]
for k in range(1,NMAX+1):
 c=F((-1)**(k-1)*comb(2*k-2,k-1),k)
 uminus.append({(k,k-1):c*(-1)**k})
 uplus.append({(j,k-1):c*comb(k,j)*(-1)**j for j in range(k+1)})
diff=sadd(uminus,sscale(uplus,-1)); z=[{} for _ in range(NMAX+1)];z[1]=one
f=exp(sadd(z,diff));d=sw(smul(smul(smul(diff,diff),inv1(sw(sscale(uplus,2),1))),inv1(sw(sscale(uminus,2),1))),2)
e=exp(sscale(uminus,-2));g=sadd(f,smul(f,d));j=sscale(smul(smul(f,d),e),-1)
def integrate_t(p):
 out={}
 for (a,b),c in p.items():out[b]=out.get(b,F(0))+c/(a+1)
 return {b:c for b,c in out.items() if c}
# Physical clock M/N=h and piecewise canonical σ²w(σ), h=α_k σ.
def poly_mul(p,q):
 o={}
 for a,x in p.items():
  for b,y in q.items():o[a+b]=o.get(a+b,F(0))+x*y
 return o
def integ(p,lo,hi):return sum(c*(hi**(i+1)-lo**(i+1))/(i+1) for i,c in p.items())
def fpart(sign):return {i+2:16*c for i,c in enumerate((25,-40,16) if sign==1 else (49,-56,16))}
def density(p,alpha,shift):
 out={}
 for b,c in p.items():
  if b==0:require(not c);continue
  for l in range(b):out[l]=out.get(l,F(0))+c*F(comb(b-1,l),factorial(b-1))*alpha**l*(-shift)**(b-1-l)
 return out
total=F(0)
for k in range(1,NMAX+1):
 a=1-F(7*k,100);p=integrate_t(g[k]);q=integrate_t(j[k]);dp=density(p,a,0);dq=density(q,a,1)
 r=F(0)
 for lo,hi,sgn in ((F(5,4),F(3,2),1),(F(3,2),F(7,4),-1)):
  r+=integ(poly_mul(fpart(sgn),dp),lo,hi)
  if max(lo,1/a)<hi:r+=integ(poly_mul(fpart(sgn),dq),max(lo,1/a),hi)
 r*=factorial(k-1);total+=r;print(k,float(r),r,flush=True)
print('TOTAL',float(total),total)

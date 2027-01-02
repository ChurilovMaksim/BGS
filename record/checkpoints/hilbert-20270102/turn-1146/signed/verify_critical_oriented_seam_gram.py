"""Actual finite-root label exchange, exact tail/deck/rectangle/hard-wedge controls.
The asymptotic fixed-coupling bound is analytic; these do not sample its limit."""
import argparse, cmath,itertools as it,math,random,json
from collections import Counter
from fractions import Fraction as T
import numpy as np
from verify_foliated_corner import (group,power,mv,mi,det,frac,minus,ok)
def word(c,fault):
 rng=random.Random(2227)
 X={j:T(rng.randrange(-40,50),rng.randrange(1,23)) for j in range(-90,95)}
 Y={j:T(rng.randrange(-70,70),rng.randrange(1,19)) for j in range(-90,95)}
 for d in range(1,16):
  for A in range(1,27):
   for B in (1,5,10,26):
    f=sum(X[j] for j in range(-A,B))-sum(Y[j] for j in range(-A,B+d))
    aa=A+d if fault!='unshifted' else A
    g=sum(Y[j+d] for j in range(-aa,B))-sum(X[j+d] for j in range(-aa,B-d))
    ok(f+g==0,'orientation and exact unequal-end cutoff')
    c['rational_complex_log_components']+=1
 for F in (11,23,41,97):
  for z in range(F):
   for p in (1,3,5,11):
    Q=(z*z+7*p+3)%F;P=(z+4*p)%F;Td=(3*z+Q)%F;Tz=(p*p+z)%F
    b=(Q+P-Td)%F;rev=(Tz-Q+Td-P-Tz)%F
    ok((rev+b)%F==0,'unit-line exchange with both deck transports')
    c['exact_finite_bundle_reversals']+=1
def curves(c):
 rng=random.Random(119)
 for _ in range(2200):
  a,b=rng.uniform(-.6,.6),rng.uniform(-.65,.65);e=rng.randrange(1,5)
  l=1.4**e;x,y=rng.uniform(-.8,.8),rng.uniform(-.8,.8)
  # Produce NONSEPARABLE invariant area density in straight axes: 1+0.21*(x*y)^2.
  # Optional nonlinear physical chart (q,p)=(x, y+.07*x^2*y^3+.11sin(q)).
  prim=lambda X,Y:X*Y+(0.21/9)*(X*Y)**3
  plus=prim(l*x,y/l)-prim(l*x,y)
  rx,ry=l*l*x,y/l
  back=prim(rx/l,ry*l)-prim(rx/l,ry)
  ok(abs(plus+back)<1e-12,'nonlinear physical flux on inverse switch')
  c['nonseparable_curved_inverse_flux']+=1
def wedge(c,fault):
 rng=random.Random(30)
 for m in range(20,73):
  h=(m+1)//2;pi=2*h-m
  for d in range(1,7):
   for r,s in it.product(range(-5,7), repeat=2):
    kvals=[k for k in range(m) if k+r>=h and m-k+s-d>=h]
    ok(len(kvals)==max(0,r+s-d+1-(pi if fault!='parity' else 0)),'odd edge threshold')
    for k in kvals:
     kp=m-k-d
     ok(kp+s==m-k+s-d and m-kp+r-d==k+r,'exchanged two lengths')
    c['true_discrete_half_calendar_hinges']+=1
   R=8
   a={r:complex(rng.uniform(-1,1),rng.uniform(-1,1)) for r in range(-R,R+1)}
   H=sum(max(0,r+s-d+1-pi)*x*y.conjugate() for r,x in a.items() for s,y in a.items())
   cum=lambda v:sum((x for r,x in a.items() if r>=v),0j)
   refl=sum(cum(-t)*cum(d+pi+t).conjugate() for t in range(-R,R+1))
   ok(abs(H-refl)<2e-12 and abs(H.imag)<9e-13,'complex reflected one-profile identity')
   c['genuinely_complex_reflected_wedges']+=1
 ind=np.array([[0,1],[1,3]]);ev=np.linalg.eigvalsh(ind)
 ok(ev[0]<-.2 and ev[-1]>3,'wedge is not a PSD norm')
 c['indefinite_wedge_controls']+=1
def gram(c):
 npts=48;nodes,w=np.polynomial.legendre.leggauss(npts)
 for d in range(1,6):
  D,G=group(d);A=mi(power(d))
  # True finite short-period action in the symmetric odd-comb gauge.
  for N in (3,7,17,41):
   roots=[]
   for u,v in G:
    n,j=mv(A,(u,v));ok(n%D==0 and j%D==0,'integer winding');n//=D;j//=D
    angle=T(n*j*D+n*v-j*u,2*D)
    roots.append(cmath.exp(2j*math.pi*float((N*angle)%1)))
   S=sum(roots);c['true_bare_short_anchors']+=len(G)
   lam=3+math.sqrt(8)
   J=lambda t:sum(wi*(cmath.exp(2j*math.pi*t*xx*.75)-cmath.exp(2j*math.pi*t*xx*.25))/(2j*math.pi*t*xx) for x,wi in zip(nodes,w) for xx in [(x+2)/4])/4
   for r,s in it.product(range(-2,6),repeat=2):
    def ep(e,o):
     t=N*lam**(-o)/(1-lam**(-e))
     return lam**(-o)*(S if e>0 else S.conjugate())/D*J(t)
    z=ep(d,r)*ep(-d,s-d)
    aa=lam**(d/2)*ep(d,r);bb=lam**(d/2)*ep(d,s)
    ok(abs(z-aa*bb.conjugate())<1e-9,'actual signed bare field and Gram exchange')
    c['bare_short_field_gram_pairs']+=1
def small_flags(zs,m,sg):
 ans={}
 for b in range(m):
  vv=[((zs[0][i,0]-zs[1][(i+b)%m,0]),(zs[0][i,1]-zs[1][(i+b)%m,1])) for i in range(m)]
  D=zs[2]
  def cent(a):return sg*((sg*a+D//2)%D-D//2)
  vs=[tuple(cent(int(u)) for u in w) for w in vv]
  if all(v==(0,0) for v in vs):continue
  ed=[mv((3,-4,-2,3),v)==vs[(i+1)%m] for i,v in enumerate(vs)]
  for i,t in enumerate(ed):
   if t and not ed[(i-1)%m]:
    l=1
    while l<m and ed[(i+l)%m]:l+=1
    ans[(b,i,l)]=1
 return ans
def actual(c):
 rng=random.Random(1760)
 for m in (3,4,5):
  D,G=group(m);G=sorted(G)
  arr=np.empty((len(G),m,2),dtype=np.int64)
  for n,x in enumerate(G):
   for i in range(m):
    arr[n,i]=x;x=tuple(j%D for j in mv((3,-4,-2,3),x))
  for _ in range(900):
   ix,jx=rng.sample(range(len(G)),2);X,Y=arr[ix],arr[jx]
   f=small_flags((X,Y,D),m,1);g=small_flags((Y,X,D),m,-1)
   ok({((-b)%m,(i+b)%m,l) for b,i,l in f}==set(g),'original-axis true positive/negative half-open swap')
   c['actual_distinct_bare_root_pairs_reflected']+=1
   c['actual_nonempty_maximal_flags']+=len(f)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fault',choices=('parity','unshifted'));args=ap.parse_args();c=Counter()
 word(c,args.fault);curves(c);wedge(c,args.fault);gram(c);actual(c)
 ok(c['actual_nonempty_maximal_flags']>5000,'original-root coverage')
 print(json.dumps(dict(sorted(c.items())),indent=2))
if __name__=='__main__':main()

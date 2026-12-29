#!/usr/bin/env python3
if not __debug__:raise RuntimeError('do not use -O')
from math import exp,pi,sqrt
from cmath import exp as ce
from fractions import Fraction as Q
from collections import Counter,defaultdict
from itertools import product
import random,json
ct=Counter(); rng=random.Random(582); worst=0.
for N in (21,41,81,161):
  xs=list(range(-(N//2),N//2+1)); rr=range(-3,4)
  def gs(x,j):
    s=0
    for l in rr:
      a=x+l*N;e=exp(-pi*a*a/N); b=-2*pi*a/N
      s+=(1 if j==0 else b if j==1 else b*b-2*pi/N)*e
    return s
  g=[gs(x,0) for x in xs]; nrm=sqrt(sum(a*a for a in g));g=[a/nrm for a in g]
  g1=[gs(x,1)/nrm for x in xs];g2=[gs(x,2)/nrm for x in xs]
  for a,b in [(a,b) for a,b in product(range(-4,5),repeat=2) if a or b]+[(N//2,1),(-N,2),(N+7,N-3)]:
    er=0.
    for i,x in enumerate(xs):
      h=2j*pi*b*x/N
      v=g[i]+a*g1[i]+h*g[i]+.5*(a*a*g2[i]+2*h*a*g1[i]+(h*h+2j*pi*a*b/N)*g[i])
      w=g[(i+a)%N]*ce((pi*1j*a*b+2j*pi*b*x)/N)
      er+=abs(w-v)**2
    ratio=sqrt(er)/((abs(a)+abs(b))/sqrt(N))**3
    assert ratio<8;worst=max(worst,ratio);ct['gaussian_two_jet_remainders']+=1
# Exact Fourier-product cancellation tested for genuinely non-parallel complex modes.
def star(A,B,N,quant):
    C=defaultdict(complex)
    for (a,b),c in A.items():
      for (e,f),g in B.items():
        C[a+e,b+f]+=c*g*(ce(1j*pi*(a*f-b*e)/N) if quant else 1)
    return C
A={(0,0):-.3+1j,(1,0):.5-.2j,(0,1):-.2+1j,(1,-1):.7+1j,(-1,-2):-.2j}
for N in (51,101,201,401,801,1601,3201):
    for power in (2,3):
      C={ (0,0):1 };D=dict(C)
      for _ in range(power):C=star(C,A,N,True);D=star(D,A,N,False)
      delta=sum(abs(C[k]-D[k]) for k in set(C)|set(D))
      assert 1<delta*N*N<1e5;ct['complex_twofold_and_threefold_moyal_cancellations']+=1
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
for m in range(1,16):
  for _ in range(15):
    A=[[1,0],[0,1]]
    for j in range(m):
      d=Q(580+rng.randrange(-3,4),100);x=Q(rng.randrange(-9,10),100);y=Q(rng.randrange(-9,10),100)
      A=mm([[d,x],[y,(1+x*y)/d]],A)
    det=A[0][0]*A[1][1]-A[0][1]*A[1][0];tr=A[0][0]+A[1][1]
    assert det==1 and tr>=5**m+Q(1,5**m) and tr-2>=Q(16,25)*5**m
    ct['cone_nonautonomous_exact_jacobians']+=1
S=[[3,4],[2,3]];P=[[1,0],[0,1]]
for m in range(1,9):
    P=mm(S,P); A=[[P[0][0]-1,P[0][1]],[P[1][0],P[1][1]-1]]
    deg=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])
    for N in (9,17,25,41,45,63):
      pts=list(product(range(N),repeat=2))
      image=Counter(((A[0][0]*x+A[0][1]*y)%N,(A[1][0]*x+A[1][1]*y)%N) for x,y in pts)
      ker=image[0,0]
      assert set(image.values())=={ker} and ker<=deg
      # Adjoint-Weyl trace fact gives support times common height = N².
      assert len(image)*ker==N*N
      ct['bare_affine_all_grid_fibres']+=len(image)
print(json.dumps(dict(status='PASS',max_fixture_normalized_packet_remainder=round(worst,9),**ct),sort_keys=True))

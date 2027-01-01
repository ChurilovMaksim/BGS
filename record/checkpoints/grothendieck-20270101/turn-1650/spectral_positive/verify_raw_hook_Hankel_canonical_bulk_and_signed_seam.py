#!/usr/bin/env python3
from fractions import Fraction as F
import random,json
from pathlib import Path
rng=random.Random(44)
counts={'raw_exact':0,'piecewise_kernel':0,'seam_identity':0,'Haar_diagonal':0,'cluster':0,'clock':0,'kink_rows':0,'Haar_kink':0}
for N in (3,5,7,9,13,17,21):
 # C1 square tent scaled arbitrarily, rational.
 def w(j):
  t=F(j,N)
  return max(F(0),F(1,4)-abs(t-F(3,2)))**2
 Q=2*N
 # unscaled test w has derivative jump −1.
 r=F(3*N,2)
 for m in range(0,3*N+1):
  d=abs(m-r)-2*abs(m-1-r)+abs(m-2-r)
  assert d==int(m in ((3*N+1)//2,(3*N+3)//2))
  b=w(m)-2*w(m-1)+w(m-2)+F(d,2*N)
  assert abs(b)<=F(2,N*N)
  counts['kink_rows']+=1
 kink=sum(F(-(N-a)**2,2*N) for m in ((3*N+1)//2,(3*N+3)//2) for a in range((N-1)//2))
 assert kink== -sum(F((N-a)**2,N) for a in range((N-1)//2))
 counts['Haar_kink']+=1
 def K(p,a,b):
  L=a+b
  return (a*b*w(p) if L<=N else 0)+((N-a)*(N-b)*w(p+N-L) if L<N else 0)
 def ker(p,a,b):
  L=a+b;x=N-a;y=N-b;m=p+N-L
  if L<=N-3:return w(p)+x*y*(w(m)-2*w(m-1)+w(m-2))+(x+y)*(w(m-1)-w(m-2))+w(m-2)
  if L==N-2:return w(p)+x*y*w(p+2)-(2*x*y-x-y)*w(p+1)
  if L==N-1:return w(p)+(a*b+N)*(w(p+1)-w(p))
  if L==N:return a*b*w(p)
  return 0
 for p in range(1,Q+1):
  for a in range(min(N,p)):
   for b in range(min(N,p)):
    assert K(p,a,b)-K(p,a+1,b)-K(p,a,b+1)+K(p,a+1,b+1)==ker(p,a,b)
    if p<F(N,4): assert not ker(p,a,b)
    counts['piecewise_kernel']+=1
 def check(G,expect):
  bulk=seam=collapsed=F(0)
  for p in range(1,Q+1):
   gg={l:F(0) for l in range(2*N)};hh=gg.copy()
   for a in range(min(N,p)):
    for b in range(min(N,p)):
     g=G(p,a,b);L=a+b
     if L<=N-3:bulk+=g*ker(p,a,b)
     else:seam+=g*ker(p,a,b)
     gg[L]+=g;hh[L]+=a*b*g
   X=hh[N-2]+2*N*gg[N-2];Y=hh[N-1]+N*gg[N-1]
   J=hh[N]-hh[N-2]-(N-3)*gg[N-2]+gg[N-1]
   collapsed+=w(p)*J+(w(p+1)-w(p))*((N+2)*gg[N-2]+Y)+(w(p+2)-2*w(p+1)+w(p))*X
  assert seam==collapsed
  counts['seam_identity']+=1
  assert bulk+seam==expect,(N,bulk,seam,expect)
  return seam
 assert check(lambda p,a,b:int(a==b),sum(w(m)*min(m,N) for m in range(1,Q+1)))==sum(w(m) for m in range(1,Q+1))
 counts['Haar_diagonal']+=1
 for tag in ('clock','cluster','random','random','random'):
  c=[1]
  if tag=='clock':c=[1]+[0]*(N-1)+[-1]
  else:
   roots=[1]*N if tag=='cluster' else [rng.choice((-1,1)) for _ in range(N)]
   for v in roots:
    q=[0]*(len(c)+1)
    for j,a in enumerate(c):q[j]+=a;q[j+1]-=v*a
    c=q
  h=[1]
  A={}
  for p in range(1,Q+1):
   h.append(-sum(c[a]*h[p-a] for a in range(1,min(p,N)+1)))
   f=[c[a]*h[p-a] for a in range(min(p,N)+1)]
   assert sum(f)==0
   A[p]=[sum(f[:a+1]) for a in range(len(f)-1)]
  expect=sum(w(m)*sum(A[m])**2 for m in range(1,Q+1))
  check(lambda p,a,b:A[p][a]*A[p][b],expect)
  if tag=='clock':assert expect==0;counts['clock']+=1
  if tag=='cluster':assert expect==N*N*sum(w(m) for m in range(1,Q+1));counts['cluster']+=1
  counts['raw_exact']+=1
out={'status':'PASS',**counts,'scope':'universal exact weighted raw lower reconstruction, not native estimate'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))

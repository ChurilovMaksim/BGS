import math,json
from itertools import product

def response(N,m,d,shift):
 k=2;l0,u,v=shift; total=0
 # exact outer prefactor k!*s_r/(k*d_r*N^k)=s_r/N²
 for r,s in ((0,1),(1,-1)):
  l=k-r
  rects=[(s*l,k*d+1,r*d,l+1,r+1,1),(s*(r+1),k*d+1,(r+1)*d,l,r+2,1),
         (s*k,k*d,r*d,l,r+1,d),(-s*k,k*d+1,r*d+1,l,r+1,d-1)]
  for z,p0,j0,l,rp,h in rects:
   for j in range(N+1):
    q=m-l0-j
    if q<p0-j0: continue
    f=math.comb(q-(p0-j0)+l-1,l-1)
    for a,b in product(range(2),repeat=2):
     deg=2*j+u+v+h*(a+b)
     jj=j if deg<=N else N-j-h*(a+b)-u-v
     if jj<j0: continue
     g=math.comb(jj-j0+rp-1,rp-1)
     total+=z*f*g*(-1 if (a+b)%2 else 1)*(j+u+h*a)*(j+v+h*b)
 return total/N**3
cases=[]
for N in (101,1001,10001):
 d=math.ceil(N**(2/3)/4)
 for t in (1.28,1.42,1.5,1.61,1.72):
  m=round(t*N)
  for shift in ((0,0,0),(2,1,0),(3,2,2),(4,1,2)):
   y=response(N,m,d,shift);target=(m/N-1.5)**2-((shift[1]+shift[2])%2)/4
   cases.append({'N':N,'m':m,'d':d,'shift':shift,'response':y,'limit':target,'error':abs(y-target)})
for N in (101,1001,10001): print(N,max(c['error'] for c in cases if c['N']==N))
assert max(c['error'] for c in cases if c['N']==10001)<.03
print(json.dumps({'status':'PASS','cases':cases},sort_keys=True))

import json,sys,math,argparse
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--scratch',type=Path,required=True);p.add_argument('--archive',type=Path,required=True);p.add_argument('--wrong-zero-bound',action='store_true')
a=p.parse_args();sys.path.insert(0,str(a.scratch/'N14/code'))
import digits as Dg
import mpmath as mp
def ck(x,msg):
 if not x:raise ArithmeticError(msg)
def mul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sign(a,b):
 if b==0:return (a>0)-(a<0)
 if a==0:return (b>0)-(b<0)
 if (a>0)==(b>0):return 1 if a>0 else -1
 z=a*a-2*b*b
 return ((z>0)-(z<0))*(1 if a>0 else -1)
def ab(x):return x if sign(*x)>=0 else (-x[0],-x[1])
def Lof(x):
 a,b=ab(x);a+=8;v=(8,0);k=0
 while sign(v[0]-a,v[1]-b)<0:v=mul(v,(3,2));k+=1
 return k
def floor_ring(a,b,den):
 bfloor=math.isqrt(2*b*b) if b>=0 else -math.isqrt(2*b*b)-1
 return (a+bfloor)//den
def reduce(x):
 a,b=x;f=floor_ring(a+4,b,8);return a-8*f,b
def powmul(x,j):
 for _ in range(j):x=mul(x,(3,-2))
 return x
def cmp(x,r):
 r=F(r);return sign(x[0]*r.denominator-8*r.numerator,x[1]*r.denominator)
def seeds(ea,eb):
 fu=-ea+2*eb;fv=ea-eb
 return (2*eb,ea),(-2*fv,-fu)
def actual_cell(x):return floor_ring((x[0]+4)*2048,x[1]*2048,8)
rows=[json.loads(l) for l in a.archive.read_text().splitlines()]
ck(len(rows)==1560 and mp.mp.dps==34,'original dps/census')
counts=Counter();maxzero=F(0);wrong=[];maxrel=F(0)
for r in rows:
 for side,z,zmp in zip('AB',seeds(*r['e']),Dg.seeds(*r['e'])):
  zb=(z[0],-z[1]);l1,l2=Lof(z),Lof(zb);ds=Dg.core(zmp,18)
  ck(len(ds)==2*18+l1+l2+1==r[side]['n'],('window length',r['k'],side))
  counts['windows']+=1
  for j,d in zip(range(-18-l1,18+l2+1),ds):
   v=powmul(z,-j) if j<=0 else powmul((-zb[0],-zb[1]),j)
   x=reduce(v);counts['positions']+=1
   if x==(0,0):
    if d:
     counts['exact_zero_nonzero_float']+=1; maxzero=max(maxzero,abs(F(d)))
     ck(abs(F(d)) < F('1e-100' if a.wrong_zero_bound else '1e-22'),'zero-noise bound failed')
   else:
    Z=F(d);tol=F('2.3e-16')*abs(Z)
    legal=False
    for shift in (0,1,-1):
     q=(x[0]+8*shift,x[1])
     if cmp(q,Z-tol)>=0 and cmp(q,Z+tol)<=0:
      legal=True;x=q
      counts['wrapped']+=bool(shift)
      break
    if not legal:
     wrong.append((r['k'],side,j,x,d))
     continue
   if abs(d)<=1/256:
    ck(cmp(ab(x),F(1,256))<=0,('small threshold',r['k'],side,j))
    counts['small']+=1
   else:
    y=(d+.5)*2048;k=min(max(math.floor(y),0),2047);allowed={k}
    if y-k<1e-9 and k>0:allowed.add(k-1)
    if k+1-y<1e-9 and k+1<2048:allowed.add(k+1)
    ck(min(max(actual_cell(x),0),2047) in allowed,('cell enclosure',r['k'],side,j))
    counts['large']+=1
print(json.dumps({'precision':mp.mp.dps,'counts':dict(counts),'max_zero_noise':float(maxzero),'wrong_relative_count':len(wrong),'first_wrong_relative':wrong[:10],'scope':'original dps34 exact integer quadratic ring validation; a nonzero reported zero must use unused KAP slack, not relative error'},indent=2))
ck(not wrong,'original dps34 relative twist guard failed')

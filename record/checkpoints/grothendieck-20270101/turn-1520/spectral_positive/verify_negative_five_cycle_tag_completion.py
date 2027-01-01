import math,itertools,random,json,cmath,numpy as np
from fractions import Fraction as F

def mul(p,q):return [sum((p[i]*q[j-i] for i in range(len(p)) if 0<=j-i<len(q)),0) for j in range(len(p)+len(q)-1)]
def cyc(p):
 c=[];seen=set()
 for i in range(len(p)):
  if i not in seen:
   t=[];j=i
   while j not in seen:seen.add(j);t.append(j);j=p[j]
   c.append(t)
 return c

def char(p):
 x=[1]
 for c in cyc(p):x=mul(x,[1]+[0]*(len(c)-1)+[-(-1)**len(c)])
 q=[x[0]]
 for b in x[1:-1]:q.append(b-q[-1])
 return q

# exact central relative class tag factor and complete hook/Beta expansion
rng=random.Random(938);exact=0;tagged=0
for k in range(2,8):
 ps=list(itertools.permutations(range(k)));sig=tuple(list(range(1,k))+[0]);inv=tuple(sig.index(i) for i in range(k))
 Zplus={l:F(rng.randrange(-3,6),4) for l in range(2,k+1)};Ztag=F(-7,3)
 # sum character coefficients over k-cycle lower partners and every possible tag choice
 direct=[F(0)]*(k//5+1);hook=[F(0)]*(k//5+1)
 for pi in ps:
  cc=cyc(pi)
  if any(len(c)==1 for c in cc):continue
  val=[F(1)]
  for c in cc:val=mul(val,[Zplus[len(c)],Ztag] if len(c)==5 else [Zplus[len(c)]])
  ch=char(pi);factor=sum(F(ch[r],math.comb(k-1,r)) for r in range(k))/k
  for j,v in enumerate(val):hook[j]+=factor*v
  tau=tuple(sig[pi[i]] for i in range(k))
  if len(cyc(tau))==1:
   for j,v in enumerate(val):direct[j]+=v
 assert direct==hook
 exact+=1
 if k>=5:tagged+=1
# all-tag exponential series factor coefficients through 30 exactly with rational x and u
cap=30;x=F(3,2);u=F(2,7);z5=F(-7,3)
Lp={2:F(2,3),3:F(-1,4),4:F(3,5)}
def expseries(logc,cap):
 out=[F(1)]+[F(0)]*cap
 for n in range(1,cap+1):out[n]=sum(j*logc.get(j,0)*out[n-j] for j in range(1,n+1))/n
 return out
lp={j:v/j*((x*(1-u))**j-(-x*u)**j) for j,v in Lp.items()}
q=x**5*((1-u)**5+u**5)/5
both=expseries({**lp,5:z5*q},cap);plain=expseries(lp,cap);tag=[F(0)]*(cap+1)
for j in range(cap//5+1):tag[5*j]=(z5*q)**j/math.factorial(j)
assert both==mul(plain,tag)[:cap+1]
# exact canonical integral symmetric triangular-square weight yields first moment 4
# w(t)=16(4t-5)^2 on [5/4,3/2], mirrored; area=8/3, mean t=3/2
area=2*16*F(1,4)/3;assert area==F(8,3) and area*F(3,2)==4
# numerical exponent suppression for sufficiently large tag ratio, illustrative fixed p
p=.08;t=np.linspace(1.25,1.75,401);uu=np.linspace(0,1,401);tt,vv=np.meshgrid(t,uu);h=lambda z:-p*z-np.log(1-p*z)
plus=h(tt*(1-vv))-h(-tt*vv);qv=tt**5*((1-vv)**5+vv**5)/5
L0=2*np.max(plus/qv)/p**2
combined=plus-L0*p*p*qv
assert np.max(combined)<0
control=[]
for D in (10,100,1000,10000):
 ratios=np.trapezoid(np.exp(D*combined),uu,axis=0);w=16*np.maximum(0,1-4*np.abs(t-1.5))**2
 res=np.trapezoid(w*t*(ratios-1),t)
 control.append([D,float(np.max(ratios)),float(res)])
out=dict(exact_relative_class_cases=exact,tagged_class_cases=tagged,exact_series_degrees=cap,canonical_integral=4,max_combined_rate=float(np.max(combined)),numerical_control=control,pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')

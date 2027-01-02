from fractions import Fraction as F
import random,json
class Q:
    def __init__(self,a=0,b=0):
        if isinstance(a,Q): self.a,self.b=a.a,a.b
        else:self.a,self.b=F(a),F(b)
    def __add__(s,x):
        x=Q(x); return Q(s.a+x.a,s.b+x.b)
    __radd__=__add__
    def __neg__(s):return Q(-s.a,-s.b)
    def __sub__(s,x):return s+-Q(x)
    def __rsub__(s,x):return Q(x)+-s
    def __mul__(s,x):
        x=Q(x);return Q(s.a*x.a+2*s.b*x.b,s.a*x.b+s.b*x.a)
    __rmul__=__mul__
    def inv(s):
        den=s.a*s.a-2*s.b*s.b
        return Q(s.a/den,-s.b/den)
    def __truediv__(s,x): return s*Q(x).inv()
    def __rtruediv__(s,x): return Q(x)*s.inv()
    def __pow__(s,k):
        if k<0:return s.inv()**(-k)
        r=Q(1)
        while k:
            if k%2:r=r*s
            s=s*s;k//=2
        return r
    def __eq__(s,x):
        x=Q(x);return s.a==x.a and s.b==x.b
    def integral(s):return s.b==0 and s.a.denominator==1
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def mul(a,x):return tuple(a*b for b in x)
def om(x,y):return x[0]*y[1]-x[1]*y[0]
def S(n):return (3*n[0]+4*n[1],2*n[0]+3*n[1])
def Si(n):return (3*n[0]-4*n[1],-2*n[0]+3*n[1])
def Sp(n,j):
    for _ in range(abs(j)): n=(S if j>=0 else Si)(n)
    return n
def K(n,a):return (om(a,n)-n[0]*n[1])/2
lam=Q(3,2)
def Ps(n):return mul(1/(lam-lam**-1),sub(mul(lam,n),S(n)))
def Pu(n):return sub(n,Ps(n))
def need(v):
    if not v:raise RuntimeError('identity failed')
rng=random.Random(954)
counts={'periodization':0,'ribbon_endpoints':0,'polygon_orientation':0,'parity_covariance':0,'cut_relabel':0}
for t in range(1,20):
    m=2*t;q=lam**(-m)
    for _ in range(18):
        n=tuple(Q(rng.randrange(-100,101)) for _ in range(2))
        u,s=Pu(n),Ps(n)
        am=add(mul(q/(1-q),u),mul(-1/(1-q),s));ainf=mul(-1,s)
        U=mul(lam**(-t),u); Ss=mul(-lam**(-t)/(1-q),s)
        Ustar=mul(1/(1-q),U); Send=mul(1-q,Ss)
        actual=Sp(am,t)
        need(actual==add(Ustar,Ss))
        neg_exact=add(Sp(am,-t),Sp(n,-t))
        need(neg_exact==actual)
        need(mul(q,Ss)==sub(Ss,Send))
        need(mul(1/q,sub(Ustar,U))==Ustar)
        counts['ribbon_endpoints']+=4
        poly=[(Q(0),Q(0)),U,add(U,Ss),add(Ustar,Ss),Ss,Send,(Q(0),Q(0))]
        area=sum(om(a,b) for a,b in zip(poly[:-1],poly[1:]))/2
        need(area==om(U,Ss))
        need(K(n,am)-K(n,ainf)==-area)
        counts['polygon_orientation']+=2
        for j in (0,t,m-1):
            period=add(mul(-lam**(-j)/(1-q),s),mul(lam**(j-m)/(1-q),u))
            need(period==Sp(am,j));counts['periodization']+=1
        ns=Sp(n,-t)
        u2,s2=Pu(ns),Ps(ns)
        am2=add(mul(q/(1-q),u2),mul(-1/(1-q),s2))
        need((K(ns,am2)-K(n,am)).integral())
        need((K(ns,mul(-1,s2))-K(n,ainf)).integral())
        counts['parity_covariance']+=2
        z=(Q(F(3,11)),Q(F(-7,13)))
        need(om(Sp(z,t),n)==om(z,ns));counts['cut_relabel']+=1
print(json.dumps(counts,sort_keys=True))

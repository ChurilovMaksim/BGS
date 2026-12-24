
import sympy as s
from fractions import Fraction as F
from math import comb,lcm
from itertools import product
x,y=s.symbols('x y')
R=s.expand((1-s.chebyshevt(7,x))*(1+x)); P=s.diff(R,x); Q=s.expand((1-x*x)*s.diff(P,x)-x*P); G=s.expand((1-x*x)*P**2)
def control(poly,vs):
    trs={v:2*v-1 for v in vs}
    pol=s.Poly(poly.subs(trs,simultaneous=True),*vs)
    ds=tuple(pol.degree(v) for v in vs)
    coef=[(idx,F(a)) for idx,a in pol.terms()]
    ans=[]
    for i in product(*(range(d+1) for d in ds)):
        ans.append(sum(a*prodF(F(comb(ii,k),comb(d,k)) for ii,k,d in zip(i,j,ds))
                        for j,a in coef if all(k<=ii for k,ii in zip(j,i))))
    D=lcm(*(c.denominator for c in ans))
    return (ds,D,tuple(int(c*D) for c in ans))
def prodF(a):
    p=F(1)
    for x in a: p*=x
    return p
def split1(arr):
    d=len(arr)-1; l=[];r=[]
    for j in range(d+1):
        l.append(arr[0]<<(d-j));r.append(arr[-1]<<(d-j))
        arr=[x+y for x,y in zip(arr[:-1],arr[1:])]
    return l,r[::-1]
def split(p,axis):
    ds,D,coef=p
    if len(ds)==1:
        l,r=split1(coef)
    else:
        d0,d1=ds
        if axis==0:
            l,r=[0]*len(coef),[0]*len(coef)
            for i in range(d1+1):
                vl,vr=split1(coef[i::d1+1]);l[i::d1+1]=vl;r[i::d1+1]=vr
        else:
            l,r=[],[]
            for i in range(d0+1):
                vl,vr=split1(coef[i*(d1+1):(i+1)*(d1+1)]);l+=vl;r+=vr
    D <<= ds[axis]
    return (ds,D,tuple(l)),(ds,D,tuple(r))
def check(name,ps,tol,sign=True,max_depth=60):
    nodes=[(ps,0)]
    visited=0;depth=0
    while nodes:
        box,j=nodes.pop()
        visited+=1;depth=max(depth,j)
        if any(min(c)*t.denominator>=D*t.numerator or (sign and max(c)*t.denominator<=-D*t.numerator)
               for (_,D,c),t in zip(box,tol)): continue
        if j==max_depth: raise ArithmeticError((name,j,visited))
        pair=[split(p,j%len(p[0])) for p in box]
        nodes += [(list(p),j+1) for p in zip(*pair)]
    print(name,visited,depth)
check('rails',[control(R,(x,)),control(Q,(x,))],[F('1e-6'),F('.1')],False)
check('mirror',[control(P,(x,)),control(s.diff(Q,x),(x,))],[F('.001')]*2)
divs=[s.div(f-f.subs(x,y),x-y,x)[0] for f in [R,Q,G]]
check('jet',[control(p,(x,y)) for p in divs],[F('.001')]*3)

E=-343*s.chebyshevu(6,x)+s.diff(Q,x).subs(x,-x)/10
polylist=[P,E-s.diff(Q,x)/100,E+s.diff(Q,x)/100]
nodes=[([control(v,(x,)) for v in polylist],0)]
count=depth=0
while nodes:
    ps,j=nodes.pop(); count+=1; depth=max(depth,j)
    def pos(t): return min(t[2])*1000>=t[1]
    def neg(t): return max(t[2])*1000<=-t[1]
    if pos(ps[0]) or neg(ps[0]) or all(pos(t) for t in ps[1:]) or all(neg(t) for t in ps[1:]): continue
    if j>=60: raise ArithmeticError('mirror total guard')
    nodes += [(list(p),j+1) for p in zip(*(split(t,0) for t in ps))]
print('mirror-dominance',count,depth)

"""Directed-rounding integer interval replay at literal tau=10^-80.
All operations use exact Python integer arithmetic. No floating-point path.
Run normally or with -OO. This verifies finite jets, not the summed trace.
"""
S=10**232
def ensure(ok, data):
    if not ok: raise ArithmeticError(data)
def ceildiv(x,y): return -((-x)//y)
class I:
    def __init__(self,l,h=None):
        self.lo=l; self.hi=l if h is None else h
        ensure(self.lo<=self.hi,("interval order",self.lo,self.hi))
    def __add__(self,x):
        x=ip(x)
        return I(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,x): return self+(-ip(x))
    def __rsub__(self,x):return ip(x)+(-self)
    def __mul__(self,x):
        x=ip(x)
        raw=(self.lo*x.lo,self.lo*x.hi,self.hi*x.lo,self.hi*x.hi)
        return I(min(raw)//S,ceildiv(max(raw),S))
    __rmul__=__mul__
    def inverse(self):
        ensure(self.lo>0,"denominator not positive")
        return I(S*S//self.hi,ceildiv(S*S,self.lo))
    def __truediv__(self,x):return self*ip(x).inverse()
    def __rtruediv__(self,x):return ip(x)*self.inverse()
    def sign(self):return 1 if self.lo>0 else -1 if self.hi<0 else 0
def ip(x):
    if isinstance(x,I):return x
    ensure(isinstance(x,int),"noninteger input")
    return I(x*S)
def rat(n,d):
    ensure(d>0,"bad denominator")
    return I(n*S//d,ceildiv(n*S,d))
def atan_inv(n,terms=180):
    ensure(n>1 and terms%2==0,"alternating order")
    a=sum(rat((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(terms))
    return I(a.lo,(a+rat(1,(2*terms+1)*n**(2*terms+1))).hi)
pi=16*atan_inv(5)-4*atan_inv(239)
ensure(pi.lo>3*S and pi.hi<4*S and pi.hi-pi.lo<10000,"pi bracket")
t=rat(1,10**80)/(2*pi)
B=rat(392,100)*pi*pi*pi
def jets(a):
    # Derive the order-2 and mixed order-3 jets from a=0,1,2,3
    # and cos(alpha)=-3/5, sin(alpha)=4/5.
    co=rat((-3,4,3,-4)[a],5)
    si=rat((-4,-3,4,3)[a],5)
    A=(-98+rat(196,10)+co/25)*pi*pi
    D=-rat(8,100)*si*pi*pi*pi
    gamma=6-8*t*A
    b=t*(B-3*D/4)+D*A*t*t
    c=D*t/4
    ensure(gamma.lo>6*S and gamma.hi<7*S,("gamma",a))
    return gamma/4,b,c
jet=[jets(a) for a in range(4)]
def solve(diag,rhs):
    # H=tridiag(-1/4,d,-1/4); outward-rounded Thomas sweep.
    n=len(diag)
    d=list(diag); b=list(rhs)
    for i in range(1,n):
        c=1/(4*d[i-1])
        d[i]=d[i]-c/4
        b[i]=b[i]+c*b[i-1]
    out=[ip(0)]*n
    for i in reversed(range(n)):
        out[i]=(b[i]+(out[i+1]/4 if i+1<n else 0))/d[i]
    return out
def run():
    words=off_mirror=quad=quart=coeffs=0
    for n in range(3,65):
        for a1 in range(4):
            w=[(a1 if i%2 else -a1)%4 for i in range(n+1)]
            ensure(all((3*w[i+1]-w[i])%4==0 for i in range(1,n)),"winding")
            d,b,c=zip(*(jet[a] for a in w))
            internal=list(range(1,n))
            J=[ip(1)]+solve(d[1:n],[rat(int(i==1)+int(i==n-1),4) for i in internal])+[ip(1)]
            rhs=[6*b[i]*J[i]*J[i]+4*c[i]*J[i]*J[i-1]+2*c[i+1]*J[i+1]*J[i+1] for i in internal]
            K=[ip(0)]+solve(d[1:n],rhs)+[ip(0)]
            for i in range(n+1):
                for j in range(i+1,n+1):
                    if i==0 and j==n:continue
                    a=(J[i]-J[j]).sign()
                    if i+j!=n:
                        ensure(a!=0,("off-mirror slope",n,a1,i,j));off_mirror+=1
                    elif a1%2 and n%2:
                        ensure(a!=0,("odd alternating mirror slope",n,a1,i,j));quad+=1
                    else:
                        ensure(a==0,("mirror contact symmetry",n,a1,i,j))
                        diff=K[i]-K[j]
                        expected=(-c[1].sign() if a1%2==0 else c[1].sign())
                        ensure(diff.sign()==expected,("quartic mismatch",n,a1,i,j));quart+=1
            if n==5 and a1 in (0,2):
                v=[ip(0)]+[(K[n-i]-K[i])/2 for i in internal]+[ip(0)]
                coeff=sum(v[i]*(d[i]*v[i]-(v[i-1]+v[i+1])/4) for i in internal)/8
                ensure(coeff.lo*10**186>47611283990766221853106*S and
                       coeff.hi*10**186<47611283990766221853107*S, ("coefficient",a1))
                coeffs+=1
            words+=1
    ensure((words,off_mirror,quad,quart,coeffs)==(248,178808,992,2976,2),"coverage")
    print("PASS exact intervals",words,"zero-chain words;",off_mirror,
          "non-reflection slope gaps;",quad,"quadratic reflected gaps;",quart,
          "quartic reflected gaps;",coeffs,"certified length-five coefficients")
if __name__=="__main__":run()

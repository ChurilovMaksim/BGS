"""Exact Q(sqrt(41)) certificate for a native one-body rank-one port, N=41.
The only native-to-bare estimate is the explicit Lipschitz bound in the note.
No external packages, numerical diagonalizations, or unverified float predicates.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F


p=41
Z=(F(0),F(0)); O=(F(1),F(0)); R=(F(0),F(1)) # R=1/sqrt(41)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def scal(k,a): return (k*a[0],k*a[1])
def mul(a,b): return (a[0]*b[0]+a[1]*b[1]/p,a[0]*b[1]+a[1]*b[0])
def sign(a):
    x,y=a
    s=lambda z: int(z>0)-int(z<0)
    if not x or not y or s(x)==s(y): return s(x) or s(y)
    return s(x)*s(x*x-y*y/p)
def plus(a,b): return [add(a[i] if i<len(a) else Z,b[i] if i<len(b) else Z)
                        for i in range(max(len(a),len(b)))]
def conv(a,b):
    v=[Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x!=Z:
            for j,y in enumerate(b):
                if y!=Z: v[i+j]=add(v[i+j],mul(x,y))
    return v
def weight(m):
    return 16*max(F(0),1-4*abs(F(m,p)-F(3,2)))**2
def leg(a):
    n=pow(a%p,(p-1)//2,p);return 1 if n==1 else (-1 if n==p-1 else 0)
def main():
    alpha=(-3*pow(8,-1,p))%p;beta=pow(4,-1,p)
    A,B,C=alpha,beta,alpha;c=1
    bare_returns=[]
    for j in range(1,5):
        d=(C+alpha)%p
        assert c*leg(A+B+C)==1 # each bare trace m=1,..,4
        bare_returns.append(c)
        if j==4:
            assert d==0 and (B+beta)%p==0 and (A+alpha)%p==0 and c==1
        else:
            assert d
            A,B,C=((A-B*B*pow(4*d,-1,p))%p, (-B*beta*pow(2*d,-1,p))%p,
                   (alpha-beta*beta*pow(4*d,-1,p))%p)
            c*=leg(d)
    assert bare_returns==[1,-1,-1,1]
    # Polynomial in the Clark phase a for each coefficient in spectral variable z.
    # R_a(z)=1+(1-a)rho*(z-z²-z³+z⁴)-az⁵, rho=1/sqrt(41).
    q={j:[scal(s,R),scal(-s,R)] for j,s in enumerate(bare_returns,1)}
    q[5]=[Z,neg(O)]
    power={};avg=Z;physical=F(0)
    for m in range(1,72):
        v=[scal(m,u) for u in q.get(m,[Z])]
        for j in range(1,min(5,m-1)+1):
            v=plus(v,conv(q[j],power[m-j]))
        power[m]=[neg(u) for u in v]
        full=plus(power[m],[scal(1+35*int(m%5==0),O)])
        at_one=Z
        for coef in full: at_one=add(at_one,coef)
        assert at_one==scal(1+40*int(m%5==0),O)
        if weight(m):
            coeff_sum=Z
            for coef in full: coeff_sum=add(coeff_sum,mul(coef,coef))
            avg=add(avg,scal(weight(m)/p**2,coeff_sum))
            physical+=weight(m)*at_one[0]**2/p**2
    # Certify conservative high-precision brackets for the bare algebraic numbers.
    lo,hi=F("16.7250803169733"),F("16.7250803169734")
    assert sign(add(avg,(-lo,F(0))))>0 and sign(add((hi,F(0)),neg(avg)))>0
    plo,phi=F("21.2586980993792"),F("21.2586980993793")
    assert plo<physical<phi
    # Norm bound for actual perturbation: #clocks <=20; ||A|| <=79/50.
    clocks=sum(weight(m)>0 for m in range(1,72)); assert clocks==20
    # delta sqrt(V) <=6*p*sqrt(clocks)*p*79/50*10^-80 < c
    c=F(1,10**74)
    assert (6*p*p*F(79,50))**2*clocks/F(10**160)<c*c
    # Each sqrt(V)<=4 sqrt(clocks)<18; converting to V uses their sum <36:
    assert 16*clocks<18**2 and 36*c<F(1,10**72)
    # Strictly widen the *reported* native interval past both bare endpoints.
    assert F("16.7250803169732")<lo-F(1,10**72)<hi+F(1,10**72)<F("16.7250803169735")
    assert F("21.2586980993791")<plo-F(1,10**72)<phi+F(1,10**72)<F("21.2586980993794")
    print("N=41: exact bare pin =",physical,"; exact F_41 Gaussian recursion and Q(sqrt(41)) Newton/phase orthogonality verified.")
    print("Literal tau=10^-80, e0: 16.7250803169732 < Haar_mean V < 16.7250803169735")
    print("Literal original pin: 21.2586980993791 < V < 21.2586980993794")
    print("Finite N only; no asymptotic conclusion.")
if __name__=="__main__": main()

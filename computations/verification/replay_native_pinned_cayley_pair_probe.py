"""Finite audit of the pinned Cayley pair probe. Not an asymptotic test.

Exact integer arithmetic: orders, reciprocal lifting, projective orbit counts
and compact tent variation. Multiprecision: original kick and metaplectic
matrices, pole-safe Cayley correction, exact smooth and band normalization.
Separate nonphysical stress couplings check signs only. No ordinary Python
assertions, so -O and -OO cannot remove any check.
"""
from math import gcd, prod
import mpmath as p

def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)

def arithmetic(nmax=999):
    orders = {1: 1}
    pair_cases = step_cases = order_cases = 0
    vmax = [0,0]
    for n in range(3,nmax+1,2):
        divs = [k for k in range(1,n+1,2) if n%k==0]
        primes = [k for k in divs[1:] if not any(k%j==0 for j in divs if 1<j<k)]
        x,y = 1,0
        ns = []
        while not ns or (x,y)!=(1,0):
            nh = gcd(n,x-1,y)
            if n<=29:
                cnt=sum(1 for a in range(n) for b in range(n)
                        if ((x-1)*a+4*y*b)%n==0 and (2*y*a+(x-1)*b)%n==0)
                check(cnt==nh*nh,'Weyl fixed rank',n,x,y)
                pair_cases += 1
            ns.append(nh)
            x,y = (3*x+8*y)%n,(x+3*y)%n
            check(len(ns)<=2*n,'order upper cap',n)
        t = orders[n] = len(ns)
        check(t*2**(len(primes)-1)*prod(primes)<=n*prod(j+1 for j in primes),'2-adic saving',n)
        jordan_sum = 0
        for a in divs:
            ta = orders[a]; e = n//a
            ps = [q for q in primes if e%q==0]
            check(t%ta==0 and t*prod(ps)<=ta*e*prod(q+1 for q in ps),'lift',n,a)
            ja = a*a
            for q in primes:
                if a%q==0:
                    ja=ja//(q*q)*(q*q-1)
            jordan_sum+=ja*(t//ta)
            order_cases+=1
        check(jordan_sum==sum(j*j for j in ns),'Jordan moment',n)
        check(jordan_sum*prod(q*(q-1) for q in primes)
              <=n*n*prod(q*q+1 for q in primes),'multiplicity envelope',n)
        for h,nh in enumerate(ns):
            check(nh==max(a for a in divs if h%orders[a]==0),'divisibility',n,h)
            step_cases+=1
        # The two displayed denominators are implicit: N^2 and N^3.
        ms = range(n-3,2*n+4)
        aw = [16*max(0,n-2*abs(2*m-3*n))**2 for m in ms]
        for j,seq in enumerate((aw,[m*a for m,a in zip(ms,aw)])):
            var=sum(abs(a-2*b+c) for a,b,c in zip(seq,seq[1:],seq[2:]))
            check(var<=1024*n**(j+1),'tent derivative variation',n,j)
            vmax[j]=max(vmax[j],(var+n**(j+1)-1)//n**(j+1))
    print('exact: odd N through', nmax, 'order divisors',order_cases,'clock residues',step_cases,
          'direct kernel counts',pair_cases,'integer variation ceilings',vmax)
    return orders

def native(n,tau):
    A=p.matrix(n); M=p.matrix(n)
    def rq(q):
        return (1-p.cos(14*p.pi*q))*(1+p.cos(2*p.pi*q))
    for j in range(n):
        q=p.mpf(j)/n
        A[j,j]=p.cos(14*p.pi*q)+rq(q)/10+rq(q)*p.sin(2*p.pi*q)/100-p.mpf(1)/10
        a=rq(q+p.mpf(1)/2+1/(2*p.mpf(n))) * (-3-4*p.j)/1000
        A[j,(j+1)%n]=a; A[(j+1)%n,j]=p.conj(a)
        for k in range(n):
            M[j,k]=p.exp(2*p.pi*p.j*((-pow(8,-1,n)*(3*j*j-2*j*k+3*k*k))%n)/n)/p.sqrt(n)
    return p.expm(p.j*tau*n*A),M

def ad(M):
    n=M.rows; O=p.matrix(n*n)
    for i in range(n*n):
        for j in range(n*n):
            O[i,j]=M[i//n,j//n]*p.conj(M[i%n,j%n])
    return O

def hs(M): return p.sqrt(p.fsum([abs(x)**2 for x in M]))
def tr(M): return p.fsum(M[i,i] for i in range(M.rows))

def matrix_case(n,t,tau,s):
    K,M=native(n,tau)
    U=K*M; V=ad(M); W=ad(U)
    I=p.eye(n*n); phi=p.pi/t if t%2==0 else p.mpf(0)
    X0=p.exp(p.j*phi)*ad(K); Y0=p.exp(-p.j*phi)*V
    C=-p.j*(X0-I)*(X0+I)**-1; D=-p.j*(Y0-I)*(Y0+I)**-1
    # Polynomial calculus on the T grid for the prescribed square root.
    R=p.matrix(n*n)
    Vj=I
    for j in range(t):
        R += p.fsum(p.exp(p.j*(p.arg(p.exp(p.j*(2*p.pi*h/t-phi)))/2-2*p.pi*h*j/t))
                    for h in range(t))/t*Vj
        Vj=Vj*V
    S=(R+R.H)/2
    r=p.exp(-s/n); d=(1+r)/(1-r)
    Y=D/d; B=Y*(Y-p.j*I)**-1; L=I-B
    Z=R.H*(I-p.j*d*S*(C+D)*S)**-1*R
    P=L**-1*(Z-B)*L**-1
    J=P-P*B*P
    A=(1-r)/2*(I+W)*(I-r*W)**-1
    err=[hs(Vj-I),hs(R*R-Y0),hs(X0*Y0-W),hs(A.H*A-(A+A.H)/2),
         hs((I-A*B)*P-A), hs((I-A*B)**2*(J-A)+(A*B)**2*A)]
    F=p.re(tr((I-r*W)**-1-I))/(n*n)
    err.append(abs(hs(A)**2/n-n*(1-r)/2*(1+(1+r)*F/r)))
    # Exact canonical normalization, using the positive real branches of |A|.
    vals=p.eighe(A.H*A,eigvals_only=True)
    ans=p.mpf(0)
    direct=p.mpf(0)
    for m in range(1,2*n):
        w=p.mpf(16)*max(0,n-2*abs(2*m-3*n))**2/(n*n)
        if not w: continue
        direct+=w*abs(tr(U**m)/n)**2
        for x in vals:
            zz=p.exp(2*p.j*p.acos(p.sqrt(max(0,min(1,x)))))
            ans+=w*p.re(((zz+r)/(1+r*zz))**m)/(n*n)
    err.append(abs(ans-direct))
    # Frobenius consequence of the trace-norm inequality; no sample checks
    # are used to infer growth in N.
    rho=p.cot(p.pi/(2*t))/d
    rho=rho/p.sqrt(1+rho**2)
    check(hs(J-A)<=(1-rho)**-2*hs(A*B)**2+p.mpf('1e-94'),'remainder',n,tau)
    check(max(err)<p.mpf('1e-94'),'matrix algebra',n,tau,s,err)
    print('matrix',n,'T',t,'tau',p.nstr(tau,5),'s',p.nstr(s,5),
          'algebra max',p.nstr(max(err),5),'HS residual J-A',p.nstr(hs(J-A),5),flush=True)

if __name__=='__main__':
    orders=arithmetic()
    p.mp.dps=115
    for n in (3,5,7):
        for tau in (p.mpf('1e-80'),p.mpf('0.009')):
            matrix_case(n,orders[n],tau,p.mpf(4)/3)

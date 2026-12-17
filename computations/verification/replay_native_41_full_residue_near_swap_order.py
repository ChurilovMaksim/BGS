"""Exact near-swap order p^2 in literal-shaped Cartan spin fibers (word test)."""
p=41
def check(t,y):
    if not t: raise ArithmeticError(y)
def lift_sqrt(x,n,r):
    m=p
    check((r*r-x)%m==0,'sqrt seed')
    for _ in range(1,n):
        r+=m*((x-r*r)//m*pow(2*r,-1,p)%p);m*=p
    check((r*r-x)%m==0,'sqrt lift')
    return r
def log_principal(a,b,H):
    r=0;m=p
    while m<H:
        j=m//p
        hits=[r+k*j for k in range(p) if pow(a,r+k*j,m*p)==b%(m*p)]
        check(len(hits)==1,'unique principal-unit logarithm')
        r=hits[0];m*=p
    return r
def fixture(n,k):
    N=p**n;H=N//p**2;A=H//p;J=k*p*H
    rho=lift_sqrt(2,n,17);a=pow(3+2*rho,5,N)
    sq=lift_sqrt(p*p-4,n,18) # 18^2=-4 mod 41.
    U=((2-p*p+p*sq)*pow(2,-1,H))%H
    W=((2-p*p-p*sq)*pow(2,-1,H))%H
    check(U*W%H==1 and (U+W)%H==(2-p*p)%H,'stay unit sum and inverse')
    r=log_principal(a,U,H);s=log_principal(a,W,H)
    lo,hi=sorted((r,s))
    check(0<lo<hi<A and lo+hi==A,'opposite parity nonzero principal logarithms')
    last=p*p-3
    turn=last+(lo%2==0)
    stays=[j*A for j in range(p*p-2)]+[turn*A+lo,turn*A+hi]
    check(len(stays)==p*p and stays==sorted(set(stays)),'p^2 distinct dates')
    nxt=stays[1:]+[J+stays[0]]
    check(all(0<y-x and (y-x)%2 for x,y in zip(stays,nxt)),'closed spin same at all stays')
    for b in (a,pow(a,-1,H)):
        check(sum(pow(b,j,H) for j in stays)%H==0,'exact vanishing Laurent stay sum')
    if n==4:
        # Literal native r=7, source residue x0=7, target y0=24,
        # forward raw rail (l,b)=(0,-1), so u=+sqrt2, v=−1/2.
        u=rho;v=(-pow(2,-1,N))%N;x0=7
        # The maintained split modulation is v=b/2 for l=0.
        eta=(a-1)//p%p
        ell=7*pow(eta*x0,-1,p)%p
        check((ell*u-v*(x0+u))%p==0,'native Zak cell incidence')
        beta1=(a-1)//p*x0%H
        beta2=(a-1)//p*(x0+u)%H
        mu1=(a-1)//p*ell%H
        mu2=(a-1)//p*(ell-v)%H
        check((beta1-beta2)%p and (mu1-mu2)%p,'primitive relative fiber labels')
        Spin=0;ss=set(stays);M=1;D=0;L=0
        for j in range(J):
            beta,mu=(beta1,mu1) if Spin==0 else (beta2,mu2)
            L=(L+mu*M)%H;D=(a*D+beta)%H;M=a*M%H
            if j in ss:check(Spin==0,'all stays in native first spin')
            else:Spin=1-Spin
        check((Spin,M,D,L)==(0,1,0,0),'literal native affine Weyl word is nonzero scalar')
    return n,k,lo,hi
r=[fixture(n,k) for n in (4,6,8,14,30) for k in (1,13)]
print('p²-stay support exact fixtures',r)


#!/usr/bin/env python3
"""Integer carry, two-turn chirp and residue-filter guards at h207 and h209."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt,factorial,comb


def pell(j):
    h,v=1,0
    for _ in range(j):
        h,v=h+2*v,h+v
    assert h*h-2*v*v==(-1)**j
    return h,v


def dim(j):
    h,v=pell(j)
    n=h if j%2 else v
    return n//(n&-n)


def rotate(w,j,N):
    x,y=w
    h,v=pell(j)
    a=h*h+2*v*v
    b=2*h*v
    return ((a*x+2*b*y)%N,(b*x+a*y)%N)


def mul(p,q):
    # Fourier product in exact Gaussian integers.
    out=Counter()
    for (a,b),(x,y) in p.items():
        for (c,d),(u,v) in q.items():
            w=a+c,b+d
            A,B=out.get(w,(0,0))
            out[w]=A+x*u-y*v,B+x*v+y*u
    return out


def symbol():
    # 2(1-cos7q) and 2(1+cos q), times additive box
    # 100 + 10 sin(q) + 10 cos(p-alpha), alpha from (-3+4i)/5.
    r4=mul({(0,0):(2,0),(0,7):(-1,0),(0,-7):(-1,0)},
           {(0,0):(2,0),(0,1):(1,0),(0,-1):(1,0)})
    raw=mul(r4,{(0,0):(100,0),(0,1):(0,-5),(0,-1):(0,5),
                (1,0):(-3,-4),(-1,0):(-3,4)})
    assert raw.pop((0,0))==(400,0)
    for k in (-7,7):
        a,b=raw[(0,k)]
        raw[(0,k)]=(a+2000,b)
    out={k:v for k,v in raw.items() if v!=(0,0)}
    assert len(out)==32
    assert sum(abs(a)+abs(b) for a,b in out.values())==4744
    for (x,y),(a,b) in out.items():
        assert out[-x,-y]==(a,-b)
    return out



D=10**15
O=(0,0)


def ceildiv(a,b):
    return (a+b-1)//b


def kick(R):
    # Horner coefficients of sum (i t g)^m/m!, g plane-midpoint.
    N=dim(R)
    assert R in (207,209) and N>10**78
    assert N==pell(R)[0]
    a,b=rotate((1,0),R,N)
    assert (a,b)==(1,0)
    K,L=(6,10**10) if R==207 else (10,10**12)
    P={(x,y):(-b*(-1)**((x*y)%2),a*(-1)**((x*y)%2))
       for (x,y),(a,b) in symbol().items()}
    den=10**80*4000
    B={O:(1,0)}
    for i in range(K,0,-1):
        B=mul(P,B)
        B={k:(a*N,b*N) for k,(a,b) in B.items()}
        a,b=B.get(O,(0,0))
        B[O]=(a+den**(K-i+1)*factorial(K)//factorial(i-1),b)
    den=den**K*factorial(K)
    coeff={}
    mass={}
    lost=0
    for (x,y),(a,b) in B.items():
        hh=a*a+b*b
        if hh*L*L<den*den:
            lost+=1+isqrt(hh*D**2)//den
        else:
            s=(-1)**((x*y)%2)
            coeff[x,y]=(s*a,s*b)
            mass[x,y]=1+isqrt(hh*D**2)//den
    t=Q(N,10**80)
    term=t*Q(6,5)
    assert term<Q(61,100)
    # Ordered Weyl phases vs plane polynomial + entire Wiener tail.
    assert Q(4*18*45*3,N)<Q(1,10**70)
    eps=Q(lost,D)+Q(1,10**70)+2*term**(K+1)/factorial(K+1)
    lim=Q(11,10) if R==207 else Q(1584,1000)
    assert Q(sum(mass.values()),D)+eps<lim
    if R==209:
        # Symmetric ternary component is contained in majorant.
        assert Q(mass[O],D)>lim/2
        assert min(Q(mass[0,j],D) for j in (-7,7))>lim/8
    assert eps<(Q(35,10**10) if R==207 else Q(24,10**11))
    return coeff,den,mass,eps


def square(A):
    B=Counter()
    for (u,v),c in A.items():
        for (x,y),q in A.items():
            B[u+x,v+y]+=c*q
    return B


def carry(B):
    # Matrix on doubled carry coordinates. 1414/1000 approximates
    # sqrt(2) to <.001. |y|<1000; pad both linear bounds by 1.
    y=max(Q(2)*(abs(a)+Q(10,7)*abs(b)) for (a,b) in B)
    r,s=Q(5,24)*y,Q(29,24)*y
    m=int((r+s)/2)+2
    assert m<1000
    c,d=int(1000*(r+1)),int(1000*(s+1))
    Z=[(x,y) for x in range(-m,m+1) for y in range(-m,m+1)
       if abs(1000*x+1414*y)<=c and abs(1000*x-1414*y)<=d and (x,y)!=O]
    I={z:i for i,z in enumerate(Z)}
    a0=B[O]
    steps=[(-6*u+8*v,4*u-6*v,ceildiv(D*w,a0)) for (u,v),w in B.items()]
    # S^(-1)(z-2k); the origin has its own row/column.
    def row(x,y):
        a,b=3*x-4*y,3*y-2*x
        return [(j,val) for u,v,val in steps if (j:=I.get((a+u,b+v))) is not None]
    H=row(0,0)
    T=[row(x,y) for x,y in Z]
    C=[ceildiv(D*B.get((x//2,y//2),0),a0) if x%2==y%2==0 else 0 for x,y in Z]
    nc=sum(v>0 for v in C)
    def dot(t,u):
        return ceildiv(sum(val*u[j] for j,val in t),D)
    def step(u):
        return [dot(t,u) for t in T]
    u=[D]*len(Z)
    q=[]
    for _ in range(10):
        q.append(Q(max(u),D))
        u=step(u)
    cap=Q(max(u),D)
    assert cap<Q(1,8)
    avoid=len(Z)*cap**20*max(q)
    assert avoid<Q(1,10**12)
    partial=0
    for _ in range(20):
        partial+=dot(H,C)
        C=step(C)
    tail=Q(sum(val for j,val in H)*max(C),D**2)*sum(q)/(1-cap)
    exc=Q(partial,D)+tail
    ne=sum(map(len,T))+len(H)+nc+1
    return len(Z)+1,ne,exc,avoid


def chirp(R,mass):
    # Antipodal pair distribution. Only 25 nonzero majorants are
    # individually propagated; all other pairs cost at most two.
    N=dim(R)
    W={k:w*mass.get((-k[0],-k[1]),0) for k,w in mass.items() if k!=O}
    top=sorted(W.items(),key=lambda kv:-kv[1])[:25]
    wt=sum(W.values())
    wh=sum(w for k,w in top)
    T=Q(wt+mass[O]**2,D**2)
    assert T**R<Q(1000001,1000000)
    numer=0
    for j in range(1,R):
        a,b=rotate((1,0),j,N)
        cost=14*N*(wt*wt-wh*wh)
        for (x,y),q in top:
            for (u,v),w in top:
                h=(x*(b*u+a*v)-y*(a*u+2*b*v))%N
                cost+=q*w*min(14*N,44*min(h,N-h))
        numer+=(R-j)*cost
    err=Q(numer,7*N*D**4)*T**(R-2)
    assert err<Q(845,100000)
    return err


def centre(C,den,R,r):
    if r==1:
        x,y=C[O]
    else:
        x=y=0
        for (a,b),(u,v) in C.items():
            c,d=C.get((-a,-b),(0,0))
            x+=u*c-v*d
            y+=u*d+v*c
        den*=den
    a,b=1,0
    k=R
    while k:
        if k%2:a,b=a*x-b*y,a*y+b*x
        x,y=x*x-y*y,2*x*y
        k//=2
    a,b=Q((a*D)//(den**R),D),Q((b*D)//(den**R),D)
    assert a>0 and b>0
    return a,b


def verify(R,r):
    coeff,den,mass,eps=kick(R)
    W=mass if r==1 else square(mass)
    n,edges,exc,avoid=carry(W)
    base=Q(W[O],D**r)
    other=base**R*((1+exc)**R-1+avoid)
    perturb=(1+eps)**(r*R)-1
    residual=chirp(R,mass) if r==2 else Q(0)
    error=other+perturb+residual
    x,y=centre(coeff,den,R,r)
    if R==207 and r==1:
        lo,hi=Q(7300,10000),Q(7301,10000)
        z=(Q(73005258,10**8),Q(21429,10**8))
        radius=Q(36,10**6)
        assert other<Q(3460,10**8) and perturb<Q(67,10**8)
        assert error<Q(3527,10**8) and y-error>Q(17,10**5)
    elif R==207 and r==2:
        lo,hi=Q(2747,10000),Q(2926,10000)
        z=(Q(28367516,10**8),Q(66765,10**8))
        radius=Q(89,10000)
        assert other<Q(44,10**5) and perturb<Q(134,10**8)
        assert error<Q(8867,10**6)
    else:
        assert R==209 and r==1
        lo,hi=Q(175,10**7),Q(185,10**7)
        z=(Q(180014,10**10),Q(10849,10**10))
        radius=Q(44,10**8)
        assert other<Q(3807,10**10) and perturb<Q(4801,10**11)
        assert error<Q(4287,10**10) and y-error>Q(6,10**7)
    assert error+abs(x-z[0])+abs(y-z[1])+Q(2,D)<radius
    assert x-error>lo and hi>error
    assert (x+Q(1,D))**2+(y+Q(1,D))**2<(hi-error)**2
    print('R r states edges excursion omitted variation chirp Re Im bound',
          R,r,n,edges,*map(float,[exc,other,perturb,residual,x,y,error]),flush=True)


def ternary():
    p=Q(0)
    v=[1]
    for k in range(16):
        e=Q(sum(x*x for x in v),6**(2*k))
        p+=Q(comb(15,k)*3**k,4**15)*e
        v=[a+4*b+c for a,b,c in zip([0,0]+v,[0]+v+[0],v+[0,0])]
    assert p<Q(148,1000)
    assert Q(58,10)**2>33
    for g,n,q in [(8119,11,4),(9369319,19,8)]:
        assert gcd(g,7)==1 and rotate((1,0),n,g)==(1,0)
        assert 900*Q(583,100)**(2*q-2)/(1-Q(1,33))**2<g*g
        assert 14*n+2*q<=300
    return p


def filter_bound():
    N=dim(207)
    safe=Q(1,10**30)
    assert 10**38*10**38<N
    # Filter [0,R) union [2R,3R).
    for h in range(1,621):
        if h%207==0:continue
        a,b=rotate((1,0),h,N)
        assert Q(gcd(N,a-1,b),N)*Q(11,10)**h<Q(1,10**20)
    assert (1+Q(2926,10000)**2)/2+safe<Q(543,1000)
    assert Q(1139,10000)*(Q(73,100)**2+Q(2747,10000)**2)-Q(26,1000)>Q(43,1000)
    assert Q(1139,10000)*(Q(73,100)**2+Q(2747,10000)**2)-Q(20688,10**6)>Q(486,10000)
    # Uniform filter [0,396), exact g for each clock.
    R=209
    N=dim(R)
    q=396
    p=ternary()
    total=Q(0)
    for h in range(1,q):
        if h==R:
            w=Q(185,10**7)
        else:
            a,b=rotate((1,0),h,N)
            g=gcd(N,a-1,b)
            theta=1 if h<300 else p**({1:0,8119:4,9369319:8}[g])
            w=min(Q(1),Q(g,N)*Q(1584,1000)**h*theta)
        total+=(q-h)*w*w
    cap=Q(R,q)*(1+Q(2,q)*total)
    assert cap+safe<Q(527968,10**6)
    print('ternary and cap',float(p),float(cap))


if __name__=='__main__':
    filter_bound()
    verify(207,1)
    verify(207,2)
    verify(209,1)

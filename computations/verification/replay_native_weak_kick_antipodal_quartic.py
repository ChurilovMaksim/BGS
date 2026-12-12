
#!/usr/bin/env python3
"""Fourth cumulant and antipodal defect with modular quadruple cross-check."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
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




def walk(w,d):
    u,v=w
    for _ in range(abs(d)):
        if d<0:u,v=3*u-4*v,3*v-2*u
        else:u,v=3*u+4*v,3*v+2*u
    return u,v



def atan_pair(q,n):
    # Alternating series; even n terms gives a lower bound.
    assert n%2==0
    lo=sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    return lo,lo+Q(1,(2*n+1)*q**(2*n+1))


def trig_setup():
    a,b=atan_pair(5,50)
    c,d=atan_pair(239,50)
    D=10**60
    S=10**30
    q=isqrt(2*D*D)
    p=(D*(16*a-4*d)).__floor__()
    assert q*q<2*D*D<(q+1)**2
    assert p<D*(16*a-4*d)<D*(16*b-4*c)<p+1
    assert Q(4**53,factorial(53))<Q(1,10**35)
    T=(S*S)**26*factorial(52)
    factors=[S*S*i*(i-1) for i in range(52,0,-2)]
    return D,S,q,p,T,factors


def scaled_cos(a,b,setup,H=1):
    # cos(pi*(a+b*sqrt(2))/H), reduced mod two before applying pi
    D,S,q,p,T,factors=setup
    assert abs(b)<10**22
    u=(a*D+b*q+H*D)%(2*H*D)-H*D
    x=S*p*u//(H*D*D)
    assert abs(x)<=4*S
    # exact Horner descending by even degrees
    num=den=1
    xx=x*x
    for w in factors:
        den*=w
        num=den-xx*num
    assert den==T
    return num


def fourth():
    A={w:(x*(-1)**((w[0]*w[1])%2),y*(-1)**((w[0]*w[1])%2))
       for w,(x,y) in symbol().items()}
    # Group by integer S-orbits. An equality cannot have |j|>66
    # since |u^+u^-|>=1 and |u^+|,|u^-|<14 for each nonzero atom.
    assert 5**66>196
    out={}
    for w,(x,y) in A.items():
        c=min(v for d in range(-66,67) if (v:=walk(w,d)) in A)
        a,b=out.get(c,(0,0))
        out[c]=a+x,b+y
    W={k:x*x+y*y for k,(x,y) in out.items()}
    assert len(W)==30 and Q(sum(W.values()),4000**2)==Q(1650797,4000000)
    group=Counter()
    for (x,y),c in W.items():
        for (u,v),d in W.items():
            for s in (-1,1):
                g=2*(x*v-y*u)
                h=s*(x*u-2*y*v)
                group[min((g,h),(-g,-h))]+=c*d
    st=trig_setup()
    T=st[4]
    total=0
    J=20
    for (g,h),weight in group.items():
        a,b=-g+2*h,g-h
        row=0
        for _ in range(J):
            row+=T-scaled_cos(a,b,st)
            a,b=3*a-4*b,3*b-2*a
        total+=weight*row
    calc=Q(total,T*4000**4)
    # |det(w,P_± v)| <= 70; 1-cos y <= y^2/2.
    tail=Q(1,4)*(4*Q(22,7)*70)**2*Q(5,29)**(2*J+1)/(1-Q(5,29)**2)
    err=tail+Q(2*J*3,10**30)
    assert Q(76282651181261497131,10**20)<calc-err<calc+err<Q(76282651181261497132,10**20)
    print('groups:',len(group),'scaled:',(calc*10**24).__floor__(), 'error:',float(err))
    # Alternation count.
    for q in range(1,101):
        hits=sum(2*q*j*(q-j) for j in range(1,q))
        assert 3*hits==q*q*(q*q-1)
    return calc



def class4():
    H={w:(x*(-1)**((w[0]*w[1])%2),y*(-1)**((w[0]*w[1])%2))
       for w,(x,y) in symbol().items()}
    G={j:{walk(w,j):v for w,v in H.items()} for j in range(-9,10)}
    GL={j:mul(H,p) for j,p in G.items()}
    assert all(not w.get((0,0),(0,0))[1] for w in GL.values())
    C={j:w.get((0,0),(0,0))[0] for j,w in GL.items()}
    PH={}
    cum=Counter()
    real=imag=0
    for a in G:
     for b in G:
      for c in G:
        h=sorted((0,a,b,c))
        if max(y-x for x,y in zip(h,h[1:]))>3:continue
        if (b,c) not in PH:PH[b,c]=mul(G[b],G[c])
        p=PH[b,c]
        r=s=0
        for (x,y),(u,v) in GL[a].items():
            w,t=p.get((-x,-y),(0,0))
            r+=u*w-v*t;s+=u*t+v*w
        r-=C[a]*C.get(c-b,0)+C[b]*C.get(c-a,0)+C[c]*C.get(b-a,0)
        real+=r;imag+=s
        cum[h[-1]-h[0]]+=r
    assert 4*196<Q(58,10)**4
    assert not imag and Q(real,4000**4)==-Q(13640224739177,64000000000000)
    print('classical:', Q(real,4000**4))
    return Q(real,4000**4)

def check_finite(R,dlim,klim):
    N=dim(R)
    A=[(j,*rotate(u,j,N),x,y) for j in range(R) for u,(x,y) in symbol().items()]
    grouped={}
    for j,x,y,a,b in A:
        r,s=grouped.get((x,y),(0,0))
        grouped[x,y]=(r+a,s+b)
    assert Q(sum(a*a+b*b for a,b in grouped.values()),R*4000**2)==Q(1650797,4000000)
    # Pair frequencies, with first date fixed at zero after cyclic recentering.
    T={}
    for z in A[:32]:
        for w in A:
            T[((-z[1]-w[1])%N,(-z[2]-w[2])%N)]=[]
    for z in A:
        for w in A:
            k=((z[1]+w[1])%N,(z[2]+w[2])%N)
            if k in T:T[k].append((z,w))
    def ph(u,v,w,z):
        return ((u[1]*v[2]-u[2]*v[1]+w[1]*z[2]-w[2]*z[1])*((N+1)//2))%N
    def add(M,k,r,s):
        a,b=M.get(k,(0,0));M[k]=a+r,b+s
    chron={};sym={}
    n=0
    for z in A[:32]:
        for w in A:
            for u,v in T[((-z[1]-w[1])%N,(-z[2]-w[2])%N)]:
                ordered=sorted((z,w,u,v), key=lambda t:t[0])
                r,s=1,0
                for h in ordered:r,s=r*h[3]-s*h[4],r*h[4]+s*h[3]
                add(chron,ph(*ordered),r,s)
                add(sym,ph(z,w,u,v),r,s)
                n+=1
    setup=trig_setup()
    def read(M):
        r=s=0
        for j,(a,b) in M.items():
            x=scaled_cos(2*j,0,setup,N)
            y=scaled_cos(N-4*j,0,setup,2*N)
            r+=x*a-y*b
            s+=x*b+y*a
        den=setup[4]*4000**4
        return Q(r,den),Q(s,den)
    x,y=read(chron)
    u,v=read(sym)
    assert 3*Q(6,5)**4*R**3*Q(3,10**30)<Q(1,10**20)
    err=Q(1,10**20)
    k=x-3*R*Q(1650797,4000000)**2
    d=x-u
    assert n=={15:78716,21:102044,27:125372}[R]
    assert abs(v)<err
    assert abs(k-klim)+err<Q(1000,N*N)
    assert abs(d-dlim)+3*err<Q(1,N)
    assert Q(4,N)<y-err and y+err<Q(5,N)
    print('R, closed, classical real, gap real, imag:',R,n,float(k),float(d),float(y))


if __name__=='__main__':
    d=fourth()
    h=class4()
    for R in (15,21,27):
        check_finite(R,d,h)

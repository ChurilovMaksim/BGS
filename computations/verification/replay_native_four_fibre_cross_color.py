#!/usr/bin/env python3
"""Exact finite checks for the four-fibre signed winding identity.
All calculations use Python integers or fractions. No asymptotic inference.
Run with standard optimizations disabled; import is quiet.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, isqrt, factorial
from collections import defaultdict
import json

def cmul(z, w):
    a, b = z
    c, d = w
    return (a*c-b*d, a*d+b*c)


def plus(*polys):
    out = {}
    for p in polys:
        for index, (a, b) in p.items():
            c, d = out.get(index, (0, 0))
            out[index] = (a+c, b+d)
    return {i: z for i, z in out.items() if z != (0, 0)}


def mul(p, q):
    return plus(*({(k+i, l+j): cmul(z, w)}
                  for (k, l), z in p.items()
                  for (i, j), w in q.items()))


def scale(p, a):
    return {i: (a*z[0], a*z[1]) for i, z in p.items()}


def cos_q(n):
    return {(n, 0): (Q(1, 2), 0), (-n, 0): (Q(1, 2), 0)}


def sign(n):
    return -1 if n % 2 else 1


def symbol():
    one = {(0, 0): (Q(1), 0)}
    sine = {(1, 0): (0, Q(-1, 2)), (-1, 0): (0, Q(1, 2))}
    phase = {(0, 1): (Q(-3, 10), Q(-4, 10)),
             (0, -1): (Q(-3, 10), Q(4, 10))}
    r = mul(plus(one, scale(cos_q(7), -1)), plus(one, cos_q(1)))
    r_shift = {i: cmul(z, (sign(i[0]), 0)) for i, z in r.items()}
    center = plus(cos_q(7), scale(r, Q(1, 10)), scale(one, Q(-1, 10)),
                  scale(mul(r, sine), Q(1, 100)))
    raw = plus(center, scale(mul(r, phase), Q(1, 100)))
    plane = plus(center, scale(mul(r_shift, phase), Q(1, 100)))
    assert set(raw) == set(plane)
    for (k, l), (a, b) in plane.items():
        assert plane[-k, -l] == (a, -b)
        assert raw[k, l] == cmul((sign(k*l), 0), (a, b))
    assert len(plane) == 32 and (0, 0) not in plane
    assert max(abs(k)+abs(l) for k, l in plane) == 9
    assert plane[9, 0] == (0, Q(1, 800))
    assert plane[8, 1] == (Q(3, 4000), Q(1, 1000))
    total = sum(abs(a)+abs(b) for a, b in plane.values())
    assert total == Q(593, 500) < 2
    return raw


def check_coefficients(raw):
    weights=defaultdict(lambda:(Q(0),Q(0)))
    for (k,l),(x,y) in raw.items():
        factor=1-sum(Q(sign(k*u+l*v),4) for u in (0,1) for v in (0,1))
        assert factor==int(bool(k%2 or l%2))
        if not factor:
            continue
        d=2*k*k-l*l
        a,b=weights[d]
        weights[d]=(a+1000*x,b+1000*y)
    assert all(not b and a.denominator==1 for a,b in weights.values())
    first={q:int(a) for q,(a,b) in weights.items() if a}
    assert first=={-1:-6,1:-6,2:100,71:3,97:6,98:900,127:3}
    odd={q:a-first.get(-q,0) for q,a in first.items()
         if q>0 and a!=first.get(-q,0)}
    assert odd=={2:100,71:3,97:6,98:900,127:3}
    return odd


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def divide(A,B):
    # Monic polynomial division over Z; low degree first.
    assert B[-1]==1
    a=trim(list(A))
    q=[0]*max(0,len(a)-len(B)+1)
    while len(a)>=len(B):
        j=len(a)-len(B)
        c=a[-1]
        q[j]=c
        for i,b in enumerate(B):
            a[i+j]-=c*b
        trim(a)
    return tuple(trim(q)),tuple(a)


@lru_cache(None)
def cyclotomic(d):
    poly=(-1,)+(0,)*(d-1)+(1,)
    for f in range(1,d):
        if d%f==0:
            poly,r=divide(poly,cyclotomic(f))
            assert not r
    return poly


def reduced(x,N):
    return divide(x,cyclotomic(N))[1]


def rotation(x,k):
    n=k%len(x)
    return x[-n:]+x[:-n] if n else x


def weight(A,u):
    return [u*x for x in A]


def add(A,B):
    return [a+b for a,b in zip(A,B)]


def sine_numerator(N,c,W):
    z=[0]*N
    for q,r in W.items():
        z[(q*c)%N]+=r
        z[(-q*c)%N]-=r
    return z


def eligible(N,a,b):
    if gcd(2*(1-a),N)!=1 or ((a+1)%N==0 and b%N==0):
        return None
    c=b*pow(4*(a-1),-1,N)%N
    assert c
    return c


def mats(N,m):
    a,b=1,0
    for _ in range(m):
        a,b=(3*a+4*b)%N,(2*a+3*b)%N
    return a,b


def finite_ring_checks(W):
    n=cp=proper=primeclock=0
    for N in range(3,302,2):
        z=sine_numerator(N,1,W)
        assert reduced(z,N)
        # A conjugate that forces strict dominance, using rational angle ranges:
        # sin(2*pi*u/N) has magnitude >=1/2 if 1/12 <= u/N <= 5/12.
        main=98 if 98%N else 2
        assert any(gcd(j,N)==1 and N<=12*((main*j)%N)<=5*N for j in range(1,N))
        n+=1
        prime=all(N%q for q in range(2,isqrt(N)+1))
        if prime and N>7:
            assert eligible(N,*mats(N,N+2)) is not None
            primeclock+=1
        a,b=mats(N,N)
        for _ in range(N+1,2*N):
            a,b=(3*a+4*b)%N,(2*a+3*b)%N
            c=eligible(N,a,b)
            if c is None:
                continue
            assert reduced(sine_numerator(N,c,W),N)
            cp+=1
            proper+=(gcd(c,N)>1)
    return {"odd_orders":n,"eligible_clocks":cp,
            "nonprimitive_root_of_unity":proper,"prime_N_plus_two":primeclock}


def direct_matrices(raw,W):
    # Literal numerator H=sqrt(N) M_N in Z[X]/(X^N-1).
    # Iterate its actual matrix powers; compare traces only modulo Phi_N.
    clocks=modes=0
    for N in (3,5,7,9,11,13,15,17):
        inv8=pow(8,-1,N)
        inv2=pow(2,-1,N)
        exps=[[(-inv8*(3*x*x-2*x*y+3*y*y))%N
               for y in range(N)] for x in range(N)]
        H=[[[int(i==j)]+[0]*(N-1) for j in range(N)] for i in range(N)]
        for m in range(1,2*N):
            # One exact left multiplication by the quadratic kernel.
            new=[]
            for row in exps:
                result=[[0]*N for _ in range(N)]
                for k,shift in enumerate(row):
                    for j in range(N):
                        result[j]=add(result[j],rotation(H[k][j],shift))
                new.append(result)
            H=new
            a,b=mats(N,m)
            c=eligible(N,a,b)
            if c is None:
                continue
            clocks+=1
            tr=[sum(H[i][i][j] for i in range(N)) for j in range(N)]
            sq=[sum(tr[i]*tr[(i-j)%N] for i in range(N)) for j in range(N)]
            assert reduced(sq,N)==(N**m,)
            total=[0]*N
            for (k,l),(r,s) in raw.items():
                direct=[0]*N
                for x in range(N):
                    direct=add(direct,rotation(H[(x+l)%N][x],k*(x+inv2*l)))
                model=rotation(tr,c*(2*k*k-l*l))
                assert reduced(direct,N)==reduced(model,N)
                modes+=1
                if k%2 or l%2:
                    # sum real paired coefficients; tested rational, no rounding
                    assert (4000*r).denominator==1
                    total=add(total,weight(direct,int(4000*r)))
            prod=[sum(total[i]*tr[(i-j)%N] for i in range(N)) for j in range(N)]
            anti=[prod[j]-prod[-j] for j in range(N)]
            target=weight(sine_numerator(N,c,W),4*N**m)
            assert reduced(anti,N)==reduced(target,N)!=()
    return {"exact_matrix_clocks":clocks,"exact_matrix_modes":modes}


def atan_inv(q,L=31):
    t=sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(L))
    u=t+Q((-1)**L,(2*L+1)*q**(2*L+1))
    return min(t,u),max(t,u)


def pi_box():
    a,b=atan_inv(5)
    c,d=atan_inv(239)
    lo,hi=16*a-4*d,16*b-4*c
    assert Q(314,100)<lo<hi<Q(22,7)
    assert hi-lo<Q(1,10**40)
    return lo,hi


def sine_box(r,p,pi):
    # Clipped argument in [-pi,pi]. 51st Taylor polynomial with a
    # rigorous order-52 remainder and separate argument uncertainty.
    num=(r+p//2)%p-p//2
    arg=Q(2*num,p)
    x=arg*pi[0]
    val=sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(26))
    err=abs(x)**52/factorial(52)+abs(arg)*(pi[1]-pi[0])
    return val-err,val+err


def floorq(x):
    return x.numerator//x.denominator


def signed_interval(p,m,W,pi):
    c=eligible(p,*mats(p,m))
    assert c is not None
    lo=hi=Q(0)
    for k,w in W.items():
        a,b=sine_box(c*k,p,pi)
        lo+=w*a
        hi+=w*b
    lo,hi=-Q(2*p*m,1000)*hi,-Q(2*p*m,1000)*lo
    # Certified full D(tau)/tau interval by exp(4pm tau)<2.
    tau=Q(1,10**80)
    assert 4*p*m*tau<Q(1,2)
    err=32*(p*m)**2*tau
    lo-=err
    hi+=err
    assert hi-lo<Q(1,10**20)
    scale=10**12
    return lo,hi,[floorq(lo*scale),-floorq(-hi*scale)]


def two_signs(W):
    pi=pi_box()
    # Inequalities used over the finite range, with pi<22/7.
    assert Q(12,1000)*(Q(22,7)*127/2)**2/2<240
    assert Q(884,10)-Q(240,1000)>80
    assert Q(98*3,8)*Q(22,7)<116
    assert Q(7,10)**2<Q(1,2)
    assert Q(7,10)-Q(116,1000)-Q(12,1000)>Q(1,2)
    assert 32*2*10**(26*3)*Q(1,10**80)==Q(64,100)
    assert 8*10**(26*2)*Q(1,10**80)<Q(1,2)
    out={}
    for p in (1013,1039):
        assert all(p%d for d in range(2,isqrt(p)+1)) and p%8 in (5,7)
        m1,m2=(p+2,p+3) if p%8==5 else (2*p-1,p+1)
        assert mats(p,m1)==(3,2) and mats(p,m2)==(17,12)
        a,b,i1=signed_interval(p,m1,W,pi)
        c,d,i2=signed_interval(p,m2,W,pi)
        assert a>150*m1 and d<-Q(99,100)*p*m2
        out[f"{p},{m1}"]=i1
        out[f"{p},{m2}"]=i2
    return out



def bare_half_translation():
    # Check the one-step scalar to the mth power root by root. The bare
    # sector phase is (-1)^(n*k) exp(pi i N (p*n-q*k)); all exponents
    # below use the exact common denominator 2D. No Fresnel evaluation.
    tests=mutations=0
    sizes=[]
    a,b,c,d=1,0,0,1
    for m in range(1,7):
        a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
        A,B,C,D=a-1,b,c,d-1
        den=B*C-A*D
        assert den>0 and den%4==0
        data={}
        seen={(0,0)}
        queue=[(0,0)]
        for x,y in queue:
            for i,j in ((-D,C),(B,-A)):
                v=((x+i)%den,(y+j)%den)
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
            n,k=A*x+B*y,C*x+D*y
            assert n%den==k%den==0
            n//=den
            k//=den
            data[x,y]=(n,k,y*n-x*k)
        assert len(data)==den
        sizes.append(den)
        for u,v in ((1,0),(0,1),(1,1)):
            # w=(u,v), g=(L-I)w/2; determinant det(w,Lw).
            g=u-2*v
            h=-u+v
            det4=u*(-2*u+3*v)-v*(3*u-4*v)
            for (x,y),(n,k,r) in data.items():
                X,Y=(x+u*(den//2))%den,(y+v*(den//2))%den
                N0,K0,R=data[X,Y]
                for N in (3,5,7,9):
                    scalar=N*det4*(den//4)+g*h*den
                    char=(v*n+u*k)*den
                    base=n*k*den+N*r
                    shifted=N0*K0*den+N*R
                    assert (shifted+m*scalar-char-base)%(2*den)==0
                    mutations+=int((shifted-m*scalar-char-base)%(2*den)!=0)
                    tests+=1
    assert sizes==[4,32,196,1152,6724,39200] and mutations>0
    return {"root_counts":sizes,"scalar_phase_tests":tests,
            "inverted_scalar_rejected":mutations}

def main():
    raw=symbol()
    W=check_coefficients(raw)
    result={"sine_weights_units_1_over_1000":W,"modular":finite_ring_checks(W),
            "direct":direct_matrices(raw,W),"half_translation":bare_half_translation(),
            "intervals_10pow12_times_D_over_literal_tau":two_signs(W)}
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__=="__main__":
    main()

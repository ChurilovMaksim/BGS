"""Finite QA for the arithmetic comparison, not for the literal kicked map."""
from fractions import Fraction as Q
import math

def require(cond, name):
    if not cond:
        raise ArithmeticError(name)

def h(n):
    a=b=1
    for _ in range(n):
        a,b=b,2*b+a
    return a

def hp(n):
    a,b=1,0
    for _ in range(n):
        a,b=a+2*b,a+b
    return a

def mm(a,b,N):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))%N
                       for j in range(2)) for i in range(2))

def mp(n,N):
    a=((3,4),(2,3));b=((1,0),(0,1))
    while n:
        if n&1:
            b=mm(a,b,N)
        a=mm(a,a,N)
        n//=2
    return b

def kernel_size(n,N):
    A=mp(n,N)
    return sum(( (A[0][0]-1)*x+A[0][1]*y)%N==0 and
                 (A[1][0]*x+(A[1][1]-1)*y)%N==0
               for x in range(N) for y in range(N))

def relevant_arithmetic():
    count=0
    # h(n) from n Pell recurrences; hp(n) independent closure.
    for p in (1,3,5,7,9,13,21,33,105,231):
        require(h(p)==hp(p),"independent Pell recurrence")
        require(h(3*p)==4*h(p)**3+3*h(p),"odd tripling")
        q=h(p)
        require(h(7*p)//q==64*q**6+112*q**4+56*q*q+7,"odd septupling")
        for N in (h(p),4*q*q+3):
            s=p if N==h(p) else 3*p
            if N==1:
                continue
            require(h(s)%N==0,"comparison modulus divides period Pell")
            require(mp(s,N)==((1,0),(0,1)),"bare metaplectic full period")
            if N<=343:
                for m in range(1,2*s+1):
                    d=math.gcd(m,s)
                    require(kernel_size(m,N)==math.gcd(N,h(d))**2,"direct Weyl fixed-point count")
                    count+=1
    for L,s in ((1,11),(2,11),(3,11)):
        mod=7**(2*L)
        r=7**(2*L-1)*s
        # Matrix recurrence modulo mod, not the enormous integer h_r.
        P=((1,2),(1,1)); a=P; b=((1,0),(0,1));e=r
        while e:
            if e&1:
                b=mm(a,b,mod)
            a=mm(a,a,mod)
            e//=2
        require((4*b[0][0]**2+3)%mod==0,"large fixed vertical modulus")
        count+=1
    return count

def exact_gaussian_ratio():
    count=0
    for N,Q0 in ((49,7),(147,7),(2401,49)):
        inv=pow(8,-1,N)
        exponent=lambda x,y:(-inv*(3*x*x-2*x*y+3*y*y))%N
        for a in (1,3,6):
            if a>=Q0 or a%7==0:
                continue
            k=a*(N//Q0)
            for x in (0,1,7,11,101,N-2):
                for y in (0,2,11,13,107,N-1):
                    for u,v in ((-3,1),(3,-2),(0,0),(1,2),(-2,-2),(1,0),(0,2)):
                        lhs=(exponent(x-4*k*u,y-4*k*v)-exponent(x,y))%N
                        rhs=(k*((3*u-v)*x+(3*v-u)*y))%N
                        require(lhs==rhs,"exact quadratic corrections vanish")
                        count+=1
    return count

def coefficient_sanity():
    t=Q(1,5)
    low=[Q(24,25),Q(49,250),Q(197,10000)]
    for j in range(3):
        lower=t**j/math.factorial(j)-t**(j+2)/math.factorial(j+1)
        require(lower>=low[j],"alternating leading coefficient")
    require((low[0]*low[1]-Q(1,10**5))**2>Q(3,100),"first folded Fourier mass")
    require(low[0]*low[2]-Q(1,10**5)>Q(18,1000),"second folded coefficient survives")
    require(8*3>1 and 8*4<45 and 16*3>45,"vertical annulus inequalities")
    return 6

if __name__=="__main__":
    print("Pell kernels and L-power arithmetic:",relevant_arithmetic())
    print("quadratic rim Fourier identities:",exact_gaussian_ratio())
    print("coefficient and annulus inequalities:",coefficient_sanity())

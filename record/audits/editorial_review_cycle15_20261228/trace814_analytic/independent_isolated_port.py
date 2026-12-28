#!/usr/bin/env python3
"""Independent exact native port and Cartan top-digit phase controls for TRACE814.

The analytic all-tower proof uses exact Weyl covariance and a p-adic argument;
the finite controls below check the arithmetic identities at specified levels.
"""
from collections import defaultdict, Counter
from fractions import Fraction as F
import json
import argparse

P = 41


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


# Exact Gaussian rational convolution of the literal torus symbol.
def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(a,c):
    return a[0]*c,a[1]*c


def product(a,b):
    c=defaultdict(lambda:(F(0),F(0)))
    for (l,k),x in a.items():
        for (m,j),y in b.items():
            idx=(l+m,k+j)
            c[idx]=add(c[idx],mul(x,y))
    return dict(c)


def raw_marks():
    one_minus_cos7={(0,0):(F(1),F(0)),(0,7):(F(-1,2),F(0)),(0,-7):(F(-1,2),F(0))}
    one_plus_cos1={(0,0):(F(1),F(0)),(0,1):(F(1,2),F(0)),(0,-1):(F(1,2),F(0))}
    r=product(one_minus_cos7,one_plus_cos1)
    sin={(0,1):(F(0),F(-1,2)),(0,-1):(F(0),F(1,2))}
    shifted={lk:scale(z,(-1)**(abs(lk[1]))) for lk,z in r.items()}
    cos_phi={(1,0):(F(-3,10),F(-2,5)),(-1,0):(F(-3,10),F(2,5))}
    g=defaultdict(lambda:(F(0),F(0)))
    for lk,z in [((0,7),(F(1,2),F(0))),((0,-7),(F(1,2),F(0))),((0,0),(F(-1,10),F(0)))]:
        g[lk]=add(g[lk],z)
    for layer,factor in [(r,F(1,10)),(product(r,sin),F(1,100)),(product(shifted,cos_phi),F(1,100))]:
        for lk,z in layer.items():g[lk]=add(g[lk],scale(z,factor))
    marks={}
    for (l,b),z in g.items():
        if z==(0,0):continue
        # The modular raw T coefficient includes the ordinary W sign.
        c=scale(z,4000*(-1)**abs(l*b))
        require(all(v.denominator==1 for v in c),"nonintegral raw numerator")
        marks[l,b]=tuple(int(v) for v in c)
    require(len(marks)==32,"literal symbol has 32 nonzero raw marks")
    return marks


def split_root(n):
    q=P; rho=17
    while q<P**n:
        rho+=q*((2-rho*rho)//q*pow(2*rho,-1,P)%P)
        q*=P
    require(rho*rho%q==2,"Hensel lift")
    return rho


def split(l,b,rho,N):
    return (-l-rho*b)%N, ((l-rho*b)*pow(-2*rho%N,-1,N))%N


def cosets(lam):
    out={}
    reps=[]
    for a in range(1,P):
        if a in out:continue
        idx=len(reps);reps.append(a)
        for k in range(5):
            x=a*pow(lam,k,P)%P
            require(x not in out,"overlapping Cartan cosets")
            out[x]=(idx,a,k)
    require(len(reps)==8 and len(out)==40,"primitive mod-p cycles")
    return out


def log_principal(x,n):
    N=P**n
    z=(x-1)%N
    require(z%P==0,"principal logarithm domain")
    # Enough terms for every n used here (n<=8<p).
    return sum((-1)**(j+1)*pow(z,j,N)*pow(j,-1,N) for j in range(1,n))%N


def orbital_exponent(x,n,lam,C):
    N=P**n
    T=5*P**(n-1)
    row,a,k=C[x%P]
    principal=x*pow(a*pow(lam,k,N)%N,-1,N)%N
    eta=log_principal(pow(lam,5,N),n)//P
    ex=(k+5*(log_principal(principal,n)//P)*pow(eta,-1,P**(n-1)))%T
    require(pow(lam,ex,N)*a%N==x,"orbital exponent validation")
    return row,ex


def mod_p_isolation(marks, hop=1):
    rho=split_root(2);lam=(3+2*rho)%(P*P)
    eta=(pow(lam,5,P*P)-1)//P
    require(pow(lam,5,P)==1 and lam%P!=1 and eta==2,"Cartan exact first digit")
    C=cosets(lam)
    incidence=[]
    for (l,b),(real,imag) in sorted(marks.items()):
        u,v=split(l,b,rho,P)
        require(u*v%P!=0,"native split units")
        for x in range(1,P):
            y=(x+u)%P
            if not y:continue
            if (eta*v*x*y+hop*x-31*u)%P==0 and (C[x][0]==1 or C[y][0]==2):
                disc=((v*u+hop*pow(eta,-1,P))**2+4*v*31*u*pow(eta,-1,P))%P
                incidence.append((l,b,u,v,real,imag,x,y,disc,C[x][0],C[y][0]))
    require(len(incidence)==1,"one both-row/column isolated mark")
    l,b,u,v,real,imag,x,y,disc,i,j=incidence[0]
    require((u,v,real,imag,x,y,disc,i,j)==(38,11,6,-8,32,29,25,1,2),"isolated branch exact tuple")
    require(real*real+imag*imag==100,"modulus exactly 1/400")
    return (l,b),incidence[0]


def top_digit_check(mark,n,bad_phase=False):
    h=n//2; N=P**n; Q=P**h; T=5*P**(n-1)
    rho=split_root(n);lam=(3+2*rho)%N;C=cosets(lam)
    eta=log_principal(pow(lam,5,N),n)//P
    require(eta%P==2 and pow(lam,T,N)==1 and pow(lam,T//P,N)!=1,"exact tower order and Cartan unit")
    ie=pow(eta,-1,Q)
    u,v=split(*mark,rho,N)
    tested=0; full_families=0; stationary=[]
    # Distinct r,j with the correct residues; no wrap is needed in this local control.
    for r,j in ((31,1),(31+P,1+P),(31+2*P,1+3*P)):
        r%=T;j%=T
        x=32;m=P
        while m<Q:
            f=v*x*(x+u)+j*ie*x-r*u*ie
            df=(v*(2*x+u)+j*ie)%P
            require(df!=0 and f%m==0,"simple Hensel branch")
            x+=m*((-f//m)*pow(df,-1,P)%P);m*=P
        require((v*x*(x+u)+j*ie*x-r*u*ie)%Q==0,"exact stationary anchor")
        ys=[x,(x+P)%Q] if Q>P else [x,(x+5)%Q]
        for x in ys:
            y=(x+u)%N
            if x%P==0 or y%P==0:continue
            f=(v+(r+j)*ie*pow((x+u)%Q,-1,Q)-r*ie*pow(x,-1,Q))%Q
            # Explicit native phase, with the exact Cartan exponent recomputed at each point.
            def phase(x):
                i,l=orbital_exponent(x,n,lam,C)
                k,t=orbital_exponent((x+u)%N,n,lam,C)
                return (5*v*(x+u*pow(2,-1,N))+P*((r+j)*t-r*l))%(5*N)
            center=phase(x)
            zs=range(Q) if n<=4 else sorted({0,1,2,P-1,P,Q-1} | {(q*7919+123)%Q for q in range(32)})
            c=Counter()
            for z in zs:
                actual=phase(x+Q*z)
                require((actual-center-(1 if not bad_phase else -1)*5*Q*z*f)%(5*N)==0,"exact top-digit linear phase")
                c[actual]+=1;tested+=1
            if n<=4:
                full_families+=1
                distinct=Q//__import__('math').gcd(f,Q)
                require(len(c)==distinct and set(c.values())=={Q//distinct},"full multiplicative character histogram")
                if f==0:require(len(c)==1,"stationary family complete")
            stationary.append({"r":r,"j":j,"anchor":x,"derivative_mod_Q":f,"full_family":n<=4})
    return {"n":n,"top_digit_values":tested,"complete_families":full_families,"families":stationary}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--bad-phase",action="store_true")
    parser.add_argument("--bad-port",action="store_true")
    args=parser.parse_args()
    marks=raw_marks()
    mark,isolated=mod_p_isolation(marks,2 if args.bad_port else 1)
    matrix_checks=0
    for n in (2,4,6,8):
        N=P**n;rho=split_root(n);lam=(3+2*rho)%N
        for a,b in marks:
            u,v=split(a,b,rho,N)
            require(split(3*a+4*b,2*a+3*b,rho,N)==(lam*u%N,pow(lam,-1,N)*v%N),"split covariance")
            for c,d in marks:
                u2,v2=split(c,d,rho,N)
                require((u*v2-v*u2+a*d-b*c)%N==0,"split commutator orientation")
                matrix_checks+=1
    rows=[top_digit_check(mark,n,args.bad_phase) for n in (2,4,6,8)]
    # Coefficient in -2*(3T/(4p))*(T/(4p))/N at T=5N/p.
    coefficient=2*F(3,4*P)*F(1,4*P)*F(5,P)**2
    require(coefficient==F(75,8*P**4),"quarter-band leading coefficient")
    print(json.dumps({"scope":"finite arithmetic controls for retained native analytic argument; not full trace or limit",
                      "raw_marks":[[l,b,*v] for (l,b),v in sorted(marks.items())],
                      "isolated_port":isolated,"split_commutator_checks":matrix_checks,"checks":rows,"quarter_band_magnitude":str(coefficient)},
                     indent=2)+"\n",end="")


if __name__=="__main__":
    main()

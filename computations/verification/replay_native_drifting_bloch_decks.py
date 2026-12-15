#!/usr/bin/env python3
"""Finite exact drifting Bloch and signed-deck Fourier controls only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import lcm


def req(ok,*why):
    if not ok:
        raise ArithmeticError(why)


def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def diff(a,b): return add(a,neg(b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def rot(v): return 3*v[0]+2*v[1],4*v[0]+3*v[1]
def rt(v): return 3*v[0]+4*v[1],2*v[0]+3*v[1]
def refl(v,e): return e*v[0],-e*v[1]
def omega(a,b): return a[1]*b[0]-a[0]*b[1]


def reduce(v,n):
    a=tuple((x+n//2)%n-n//2 for x in v)
    w=tuple(x//n for x in diff(v,a))
    p=(a[0]*w[1]+a[1]*w[0]+n*w[0]*w[1])%2
    return a,w,(-1)**p


def modes():
    # Gaussian integers divided by 4000, with the ordinary half-shift.
    out=defaultdict(lambda:(0,0))
    def put(k,p,a,b): out[k,p]=add(out[k,p],(a,b))
    for k,a in ((-7,-1),(0,2),(7,-1)):
        for l,b in ((-1,1),(0,2),(1,1)):
            for q,p,r,t in ((0,0,100,0),(1,0,0,-5),(-1,0,0,5),
                            (0,-1,-3,4),(0,1,-3,-4)):
                put(k+l+q,p,a*b*r,a*b*t)
    put(7,0,2000,0);put(-7,0,2000,0);put(0,0,-400,0)
    out={v:tuple(x*(-1)**((v[0]*v[1])%2) for x in c)
         for v,c in out.items() if c!=(0,0)}
    req(len(out)==32,"ordinary symbol")
    return out


class Ring:
    # Laurent-polynomial coefficient array at ζ^(L/2)=-1. Omitting other
    # cyclotomic relations only strengthens exact equality checks. One
    # formal variable t denotes tau/4000, not a rescaled physical input.
    def __init__(self,n,den=1):
        self.n=n
        self.L=lcm(4*n,den)
        self.h=self.L//2

    def put(self,table,k,E,x):
        j=E % self.L
        key=(k,j%self.h)
        table[key]+=x if j<self.h else -x

    def entries(self, c, v, coeff):
        n,L=self.n,self.L
        r,i=coeff
        angle=omega(c,v)*L//(2*n)
        # -2N sin(π Ω/N) g_c = iN (ζ^angle - ζ^-angle) g_c.
        for m in (-1,1):
            yield m*angle+L//4,m*n*r
            yield m*angle+L//2,m*n*i

    def phase(self,theta,w):
        k=-dot(theta,w)*self.L
        req(k==int(k),"integer phase exponent",theta,w)
        return int(k)

    def push(self, table,v,src,phase=0,sign=1,degree=0):
        for (k,E),x in src.items():
            if x:
                self.put(table[v],k+degree,E+phase,sign*x)


def tidy(x):
    return {v:{k:c for k,c in p.items() if c} for v,p in x.items()
            if any(p.values())}


def projected(ring,words,theta):
    dest=defaultdict(lambda:defaultdict(int))
    for v,poly in words.items():
        a,w,s=reduce(v,ring.n)
        ring.push(dest,a,poly,ring.phase(theta,w),s)
    return tidy(dest)


def stage(ring,words,support,step,theta=None,degree=0,cap=8):
    # For L (generator) take all 32 words in the actual finite symbol.
    # A finite-fibre step reduces the outgoing label with its midpoint
    # sign AND its endpoint Bloch character.
    dest=defaultdict(lambda:defaultdict(int))
    for v,poly in words.items():
        nxt=[(rot(v),0,1)] if step=="T" else (
            (add(v,c),E,x) for c,g in support.items() for E,x in ring.entries(c,v,g))
        for w,E,x in nxt:
            if x:
                if theta is not None:
                    w,delta,s=reduce(w,ring.n)
                    E+=ring.phase(theta,delta)
                    x*=s
                for (i,p),y in poly.items():
                    if y and i+degree<=cap:
                        ring.put(dest[w],i+degree,p+E,x*y)
    return tidy(dest)


def combined(ring,words,support,theta=None):
    f=stage(ring,words,support,"T",theta)
    trans=stage(ring,f,support,"L",theta,1,2)
    dest=defaultdict(lambda:defaultdict(int))
    for source in (f,trans):
        for v,p in source.items():
            ring.push(dest,v,p)
    return tidy(dest)


def drift(support):
    points=(
        (Q(1,7),Q(-2,9)),
        (Q(-3,13),Q(1,26)),
        (Q(2,15),Q(-4,15)))
    tests=chains=wrapped=0
    for n,theta in product((3,5,7,9,11),points):
        ring=Ring(n,lcm(*(t.denominator for t in theta)))
        for v in ((0,0),(1,2),(-2,1),(n+1,-2*n-1),(-3*n-2,2*n+2)):
            src={v:{(0,0):1}}
            for op in ("L","T"):
                want=projected(ring,stage(ring,src,support,op),theta)
                inp=projected(ring,src,rt(theta) if op=="T" else theta)
                got=stage(ring,inp,support,op,theta)
                req(got==want,"exact Bloch covariance",n,theta,op,v)
                tests+=1
                wrapped+=int(v!=reduce(v,n)[0])
            if n<=7 and theta==points[0]:
                a=src
                for _ in range(2): a=combined(ring,a,support)
                b=combined(ring,projected(ring,src,rt(rt(theta))),support,rt(theta))
                b=combined(ring,b,support,theta)
                req(projected(ring,a,theta)==b,"drifting whole clocks",n,v)
                chains+=1
                reversed_pass=combined(ring,projected(ring,src,rt(rt(theta))),support,theta)
                reversed_pass=combined(ring,reversed_pass,support,rt(theta))
                reverse_diff=projected(ring,a,theta)!=reversed_pass
                if v==(1,2):
                    req(reverse_diff,"test distinguishes drift order",n)
    print("exact Bloch intertwiners",tests,"noncentered tests",wrapped,
          "exact two-clock drifting products",chains)


def filt(d,M,kind):
    x,y=d
    if kind=="diamond":
        return int(abs(x)<=M and y*y<=2*(M-abs(x))**2)
    if kind=="rectangle":
        return int(-M//2<=x<=M//3 and -M//3<=y<=M//2)
    # A sampled compact C^3 separable taper, also signed. Its support
    # square |x,y|<=K lies strictly inside the hard diamond.
    K=max(1,M//3)
    if abs(x)>=K or abs(y)>=K:
        return 0
    return Q(x,K)*(1-Q(x*x,K*K))**4*(1-Q(y*y,K*K))**4


def mulpoly(ring,out,f,g,p):
    for (n,E),a in f.items():
        for (m,F),b in g.items():
            ring.put(out,n+m,E-F,p*a*b)


def phase_words(support):
    # Independently compare direct winding selection to character Fourier
    # inversion. Coefficients and root differences are kept exact.
    tests=kept=excluded=nonzero=negphase=0
    range_G=[]
    for n,b,e in product((3,5,7),((0,1),(1,-1)),(1,-1)):
        ring=Ring(n)
        word1={b:{(0,0):1}}
        word2={refl(b,e):{(0,0):1}}
        for _ in range(2):
            word1=combined(ring,word1,support)
            word2=combined(ring,word2,support)
        rel1=defaultdict(list)
        rel2=defaultdict(list)
        for v,p in word1.items():
            a,w,sgn=reduce(v,n)
            rel1[a].append((w,v,sgn,p))
        for v,p in word2.items():
            a,w,sgn=reduce(v,n)
            rel2[a].append((w,v,sgn,p))
        retained_a=sorted(set(rel1)&{refl(a,e) for a in rel2})
        for a in retained_a:
            if a==(0,0):
                continue
            left=rel1[a]
            right=rel2[refl(a,e)]
            if not left or not right:
                continue
            maxdeck=max(max(abs(t) for t in diff(w2,refl(w1,e)))
                        for w1,*_ in left for w2,*_ in right)
            M=max(3,maxdeck//2)
            # Exact no-alias inequality for all d in support of K and chi.
            G=maxdeck+2*M+3
            range_G.append(G)
            # Generate the Bloch-side Laurent polynomial via independent
            # character indices: first factor Π_(R^T θ) and conjugate
            # second factor Π_θ. Then evaluate the two-dimensional finite
            # group mean of each Fourier mode. A geometric sum over all
            # G-th roots is G for residue zero and exactly zero otherwise.
            twisted=defaultdict(lambda:defaultdict(int))
            for w1,_,s1,p1 in left:
                c1=neg(refl(w1,e))
                for w2,_,s2,p2 in right:
                    c=tuple(z%G for z in add(c1,w2))
                    mulpoly(ring,twisted[c],p1,p2,s1*s2)
            for name in ("diamond","rectangle","taper"):
                physical=defaultdict(int)
                for w1,v1,s1,p1 in left:
                    for w2,v2,s2,p2 in right:
                        # Independent exact lattice labels before Fourier:
                        # use d=(v2−R*v1)/N, not the character indices.
                        x=diff(v2,refl(v1,e))
                        req(all(y%n==0 for y in x),"integral relative deck")
                        d=tuple(y//n for y in x)
                        cf=filt(d,M,name)
                        if cf:
                            mulpoly(ring,physical,p1,p2,s1*s2*cf)
                            kept+=1;negphase+=int(s1*s2==-1)
                        else:
                            excluded+=1
                masked=defaultdict(int)
                for d in product(range(-2*M,2*M+1),repeat=2):
                    cf=filt(d,M,name)
                    if cf:
                        for k,v in twisted[tuple(x%G for x in d)].items():
                            masked[k]+=cf*v
                want={k:v for k,v in physical.items() if v}
                got={k:v for k,v in masked.items() if v}
                req(got==want,"exact signed character mean",n,b,e,a,name)
                tests+=1
                nonzero+=int(bool(got))
    req(kept>0 and excluded>0 and nonzero>0 and negphase>0,"nonvacuous masks")
    print("exact diamond/rectangle/signed-taper means",tests,"nonzero",nonzero,
          "retained product terms",kept,"excluded",excluded,"negative alias terms",negphase,
          "exact DFT side range", min(range_G),max(range_G))


def log_bounds(x,n):
    t=(x-1)/(x+1)
    req(0<=t<1,"log input")
    S=2*sum(t**(2*k+1)/(2*k+1) for k in range(n))
    return S,S+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def exponents():
    # Tight rational enclosures, not approximations passed through float.
    sl,sh=Q(1414213562373095048,10**18),Q(1414213562373095050,10**18)
    req(sl**2<2<sh**2,"sqrt2 enclosure")
    l2,h2=log_bounds(Q(2),45)
    lo=2*l2+log_bounds((3+2*sl)/4,45)[0]
    hi=2*h2+log_bounds((3+2*sh)/4,45)[1]
    req(Q("1.76274717403")<lo<hi<Q("1.76274717405"),"log lambda enclosure")
    l10=3*l2+log_bounds(Q(5,4),45)[0]
    ku=Q(9,2)*(sh-1)
    gamma,b=Q("1.7627"),Q(16,5)
    capped=-76*(1-gamma/lo)+2*b*ku/10000
    trunc=-Q(73,10000)*l10
    near=-76*50/hi+2*b*ku*100
    req(capped<Q("-.00084") and trunc<Q("-.0168"),"primary signed exponent")
    req(208*3*10000<10**7 and 8*Q(3,100)<Q(1,4),"Taylor ratios")
    req(near<-900 and 100*2*l2>50,"fixed coupling near-natural exponent")
    req(Q("-.00084")<-Q(1,2000),"exponent margin")
    print("rational signed exponent upper",float(capped),"Taylor",float(trunc),
          "near-natural cap per tau",float(near))



def unitary_fibre(support):
    # Finite Bloch generator at nontrivial character must be skew, and
    # a bare step a signed character permutation. Check exact coefficients,
    # including conjugation of the mixed midpoint and Bloch signs.
    generators=bare=0
    for n,theta in product((3,5,7,9,11),((Q(1,7),Q(-2,9)),(Q(2,15),Q(-4,15)))):
        ring=Ring(n,lcm(*(t.denominator for t in theta)))
        values=list(product(range(-n//2+1,n//2+1),repeat=2))
        cols={}
        pivots=set()
        for v in values:
            inp={v:{(0,0):1}}
            cols[v]=stage(ring,inp,support,"L",theta)
            flight=stage(ring,inp,support,"T",theta)
            req(len(flight)==1,"one unitary pivot")
            w,p=next(iter(flight.items()))
            req(w not in pivots and len(p)==1 and abs(next(iter(p.values())))==1,
                "unitary phase permutation")
            pivots.add(w);bare+=1
        for a,b in product(values,repeat=2):
            c=defaultdict(int)
            for (k,E),x in cols[a].get(b,{}).items():
                ring.put(c,k,-E,x)
            for key,x in cols[b].get(a,{}).items():
                c[key]+=x
            req(not any(c.values()),"skew-adjoint finite generator",n,theta,a,b)
            generators+=1
    print("exact finite-fibre skew entries",generators,"unitary permutation columns",bare)



def main():
    data=modes()
    exponents()
    drift(data)
    unitary_fibre(data)
    phase_words(data)
    print("PASS: exact finite identities only; no numerical test of asymptotic or Wiener bound.")


if __name__=="__main__":
    main()

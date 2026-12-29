"""Finite exact/rational and direct unitary controls for the half-Bloch theorem.

This does not test the unproved local spectral law or certify a microscopic
limit from numerically sampled tiny Hamiltonian kicks.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from cmath import exp as ce
from fractions import Fraction as Q
from math import cos, gcd, pi, sin, sqrt
from random import Random
import json


def S(v):return (3*v[0]+4*v[1],2*v[0]+3*v[1])
def St(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def sig(v,w):return w[0]*v[1]-v[0]*w[1]
def plus(v,w):return (v[0]+w[0],v[1]+w[1])
def minus(v,w):return (v[0]-w[0],v[1]-w[1])
def scale(a,v):return (a*v[0],a*v[1])


def winding_rational():
    allq=nonint=odd_impossible=0
    for A in range(-8,9):
        for B in range(-8,9):
            # Inverse of I-S^T = [[-2,-2],[-4,-2]].
            k=(Q(A-B,2),Q(-2*A+B,2));rho=(A,B)
            assert minus(k,St(k))==rho
            for p in (1,2,3,4,7,10):
                pk=scale(p,k)
                if p%2 and (A%2 or B%2):
                    assert any(c.denominator!=1 for c in pk);odd_impossible+=1
                else:
                    assert all(c.denominator==1 for c in pk)
            for m in ((0,0),(1,0),(0,1),(-1,2),(4,3)):
                j=(sig(k,St(k))+sig(m,plus(k,St(k))))/2
                assert (4*j).denominator==1
                coc=sig(k,m)-sig(plus(k,m),St(k))
                assert coc == -2*j
                if j.denominator!=1:nonint+=1
                allq+=1
    assert (sig((Q(0),Q(1,2)),St((Q(0),Q(1,2))))/2)==Q(1,4)
    return dict(exact_quarter_indices=allq,noninteger_subprincipal_indices=nonint,
                forbidden_odd_powers=odd_impossible)


def mu(n):
    k=2;sign=1
    while k*k<=n:
        if n%k==0:
            n//=k;sign*=-1
            if n%k==0:return 0
        k+=1
    return -sign if n>1 else sign


def signed_periods():
    ms=(1,2,3,4,5,6)
    H={}; imbalance=points=uniform=0
    for d in ms:
        u=(1,0);v=(0,1)
        for _ in range(d):u=S(u);v=S(v)
        a,b,c,e=u[0]-1,v[0],u[1],v[1]-1
        h=abs(a*e-b*c);H[d]=h
        # Exact grid image of adj(S^d-I) modulo the fixed-point denominator h.
        gen=((e%h,-c%h),(-b%h,a%h)); root=(0,0)
        seen={root};q=[root]
        for x,y in q:
            for G,J in gen:
                t=((x+G)%h,(y+J)%h)
                if t not in seen:seen.add(t);q.append(t)
        assert len(q)==h
        allsign=[0,0,0]; primitive=[0,0,0]
        for x,y in q:
            w0,w1=a*x+b*y,c*x+e*y
            assert w0%h==w1%h==0
            j1,j2=w0//h,w1//h;n=(x,y);P=0
            while P<d:
                n=tuple(z%h for z in S(n));P+=1
                if n==(x,y):break
            assert d%P==0
            for z,t in enumerate((j1,j2,j1+j2)):
                s=(-1)**(t%2);allsign[z]+=s
                if P==d:primitive[z]+=s
        X=-sum(mu(w)*H[d//(2*w)] for w in range(1,d+1,2) if d%w==0) if d%2==0 else 0
        assert allsign==[0,0,0] and primitive==[X]*3
        imbalance+=3;points+=h;uniform+=3
    return dict(exhaustive_fixed_points=points,balanced_winding_colors=uniform,
                exact_primitive_signed_corrections=imbalance)


class PlaneDoubleTorus:
    """4N-dimensional ordinary double cover. Half (a/2,b/2) becomes integral (a,b)."""
    def __init__(self,N):
        self.N=N;self.D=4*N;D=self.D
        self.roots=[ce(2j*pi*k/D) for k in range(D)]
        self.fourier=[[self.roots[(j*k)%D]/sqrt(D) for k in range(D)] for j in range(D)]
    def fft(self,x,inv=False):
        if inv:return [sum(a*b.conjugate() for a,b in zip(x,row)) for row in self.fourier]
        return [sum(a*b for a,b in zip(x,row)) for row in self.fourier]
    def W(self,p,x):
        a,b=p;D=self.D
        c=ce(1j*pi*a*b/D)
        return [c*self.roots[(a*j)%D]*x[(j+b)%D] for j in range(D)]
    def chirp(self,c,x):
        return [ce(-1j*pi*c*j*j/self.D)*v for j,v in enumerate(x)]
    def L1(self,x):
        return self.fft(self.chirp(-1,self.fft(x,True)))
    def M(self,x):
        return self.L1(self.chirp(2,self.L1(x)))  # S^T = lower(1) upper(2) lower(1)
    def in_sector(self,x,alpha):
        a,b=alpha;N=self.N
        return (max(abs(v) for j,v in enumerate(x) if (j-a)%2==1)<1e-10 and
                max(abs(x[j+2*N]-(-1)**b*x[j]) for j in range(2*N))<1e-10)
    def vector(self,alpha,rng):
        x=[0j]*self.D; a,b=alpha
        vs=[rng.uniform(-1,1)+1j*rng.uniform(-1,1) for _ in range(self.N)]
        norm=sqrt(2*sum(abs(v)**2 for v in vs))
        for j,v in enumerate(vs):
            x[2*j+a]=v/norm;x[2*j+a+2*self.N]=(-1)**b*v/norm
        return x


def plane_intertwiner(rng):
    sectors=mc=same=quarter=coven=0;worst=0.
    for N in (3,5,7,41):
        op=PlaneDoubleTorus(N)
        for alpha in ((0,0),(1,0),(0,1),(1,1)):
            for ks in ([(0,1),(-1,0),(1,1),(3,-1),(2,0)] if N<41 else [(0,1),(1,1)]):
                # ks=2k, alpha=2 physical characteristic. Inside the direct sum,
                # no assumption is made of an operator acting on one wrong fibre.
                tar=((alpha[0]-ks[1])%2,(alpha[1]+ks[0])%2)
                x=op.vector(alpha,rng);X=op.W(ks,x)
                assert op.in_sector(x,alpha) and op.in_sector(X,tar);sectors+=1
                if tar!=alpha:
                    assert not op.in_sector(X,alpha);same+=1
                Mx=op.M(x)
                assert op.in_sector(Mx,alpha)
                a1=op.M(X);a2=op.W(St(ks),Mx)
                dist=max(abs(a-b) for a,b in zip(a1,a2));worst=max(worst,dist)
                assert dist<4e-12;coven+=1
                for m in ((0,0),(1,-1),(-2,3)):
                    k=(Q(ks[0],2),Q(ks[1],2));v=St(k);mp=plus(m,minus(k,v))
                    assert all(c.denominator==1 for c in mp)
                    j=(sig(k,v)+sig(m,plus(k,v)))/2
                    # Compare V1 J x with J W_m M x; test the positive sign of j.
                    lhs=op.W(tuple(2*int(z) for z in mp),a1)
                    rhs=op.W(ks,op.W(scale(2,m),Mx))
                    phase=ce(2j*pi*float(j)/N)
                    dist=max(abs(a-phase*b) for a,b in zip(lhs,rhs));worst=max(dist,worst)
                    assert dist<4e-12
                    if j.denominator>1: quarter+=1
                    if j!=0 and (2*j/N).denominator!=1:
                        assert max(abs(a-phase.conjugate()*b) for a,b in zip(lhs,rhs))>1e-6
                    mc+=1
    return dict(actual_four_fibre_restrictions=sectors,wrong_fibre_counterexamples=same,
                exact_plane_metaplectic_covariances=coven,intertwined_scalar_signs=mc,
                noninteger_scalar_intertwiners=quarter,max_unitary_error=round(worst,15))


def half_symbol_midpoint():
    count=0;maxr=0.
    for N in (9,17,31,65,129):
        for a,b in ((.5,1.5),(1.,-.5),(-1.5,-1.),(.5,.5)):
            g=lambda x:cos(2*pi*x)+.075*sin(4*pi*x)
            gp=lambda x:-2*pi*sin(2*pi*x)+.3*pi*cos(4*pi*x)
            # Exact multiplication-kick Heisenberg transport of a half label.
            for j in range(2*N):
                x=j/(2*N);z=x+b/(2*N);T=.16
                actual=T*N*(g(x)-g(x+b/N));goal=-T*b*gp(z)
                ratio=abs(ce(1j*actual)-ce(1j*goal))*N*N/(abs(b)**3)
                assert ratio<3;maxr=max(maxr,ratio);count+=1
    return dict(half_symbol_ordinary_midpoint_controls=count,largest_scaled_error=round(maxr,8))


def main():
    return dict(scope="rational cocycles; exact bare fixed roots; explicit four-fibre metaplectics; finite smooth kick; no BGS inference",
                **winding_rational(),**signed_periods(),**plane_intertwiner(Random(6101784)),
                **half_symbol_midpoint())
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))

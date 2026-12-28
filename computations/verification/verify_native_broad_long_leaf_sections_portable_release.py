#!/usr/bin/env python3
"""Finite guards for the exact b1ea4272 long-leaf section theorem; not proof of a high-rank gap."""
import sys, os
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from math import isqrt, pi, log, ceil
from pathlib import Path
import hashlib, json, random
import numpy as np
from scipy.linalg import expm
SHA="b1ea4272eff96bedb6b7e6035d00d87cf4cfafe5c2836b99eb1c2d0343f027db"
def ck(q,m):
    if not q: raise RuntimeError(m)
def floor_surd(A,B,C):
    sq=isqrt(2*B*B)
    if B<0: sq=-sq-1
    return (A+sq)//C
def count_rotation(j0,n,alpha_num,alpha_den,start,width,sh):
    # Rational endpoints and shifts, exact signs of the Q(sqrt2) floor.
    M=1024
    C=M*alpha_den
    a=(sh-start)*alpha_den
    b=alpha_num*M
    w=width*alpha_den
    return sum(floor_surd(a,j*b,C)-floor_surd(a-w,j*b,C)
               for j in range(j0,j0+n))
def exact_discrepancy():
    rng=random.Random(125308)
    nn=0; maxerr=0.; maxq=0.; points=0
    for num,den in ((1,1),(-1,1),(1,2),(-1,2)):
        for _ in range(160):
            n=rng.randrange(1,6001);j0=rng.randrange(-10**10,10**10)
            start=rng.randrange(-2048,2049);sh=rng.randrange(-2048,2049);w=rng.randrange(1,1024)
            count=count_rotation(j0,n,num,den,start,w,sh)
            err=abs(F(count)-F(n*w,1024));maxerr=max(maxerr,float(err))
            ck(err<=8*(n.bit_length()+1),"arbitrary-shift block discrepancy")
            nn+=1;points+=n
        q0,q1=0,1
        for _ in range(9):
            q0,q1=q1,2*q1+q0
            for w in (3,17,129,511,817,1023):
                j0=rng.randrange(-10**11,10**11)
                c=count_rotation(j0,q1,num,den,71,w,113)
                err=abs(F(c)-F(q1*w,1024))
                # denominator of sqrt2 and reciprocal comes from same Pell sequence
                ck(err<=8,"convergent block discrepancy")
                maxq=max(maxq,float(err));nn+=1;points+=q1
    return dict(blocks=nn,integer_points=points,max_absolute_discrepancy=maxerr,max_convergent_error=maxq)

class Q2:
    def __init__(self,a=0,b=0): self.a=F(a); self.b=F(b)
    def __add__(self,x):
        if not isinstance(x,Q2): x=Q2(x)
        return Q2(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self): return Q2(-self.a,-self.b)
    def __sub__(self,x): return self+-x if isinstance(x,Q2) else self+Q2(-x)
    def __rsub__(self,x): return -self+x
    def __mul__(self,x):
        if not isinstance(x,Q2): x=Q2(x)
        return Q2(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __truediv__(self,x):
        if not isinstance(x,Q2): x=Q2(x)
        z=x.a*x.a-2*x.b*x.b
        return self*Q2(x.a/z,-x.b/z)
    def floor(self):
        z=self.a.denominator*self.b.denominator
        return floor_surd(int(self.a*z),int(self.b*z),z)
    def __eq__(self,x):
        if not isinstance(x,Q2): x=Q2(x)
        return self.a==x.a and self.b==x.b
    def __lt__(self,x):
        a=self-x
        if a.a>=0 and a.b>=0:return False
        if a.a<0 and a.b<=0:return True
        if a.b>0:return a.a*a.a>2*a.b*a.b
        return a.a*a.a<2*a.b*a.b
    def __le__(self,x):return self==x or self<x
    def __abs__(self):return -self if self<0 else self
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def wrap(x):return tuple(a-a.floor() for a in x)
def short(x):return tuple(a-(a+F(1,2)).floor() for a in x)
def area(x,y):return x[0]*y[1]-x[1]*y[0]
def crossing_checks():
    rng=random.Random(125309); n=0; seam=0; scalar_nonzero=0
    for slope in (Q2(0,1),Q2(0,-1),Q2(0,F(1,2)),Q2(0,F(-1,2))):
        vs=(Q2(1),slope);vu=(Q2(1),-slope)
        for _ in range(650):
            l=tuple(rng.randrange(-200,201) for _ in range(2))
            delta=F(1,rng.choice((17,37,97,521,1021)))
            s=(Q2(l[0])+Q2(l[1])/slope)/2
            u=(Q2(l[1])/slope-Q2(l[0]))/2
            sl=scale(s,vs);ul=scale(u,vu)
            ck(sub(sl,ul)==tuple(Q2(x) for x in l),"exact transverse crossing")
            a=s+delta*F(rng.randrange(-4,5),64);c=u+delta*F(rng.randrange(-4,5),64)
            zs=scale(a,vs);zu=scale(c,vu)
            dl=sub(sub(zs,zu),tuple(Q2(x) for x in l))
            ck(all(abs(z)<=delta for z in dl),"unique crossing near lifts")
            recovered=tuple((x+F(1,2)).floor() for x in sub(zs,zu))
            ck(recovered==l,"nearest integer crossing")
            b0=add(sl,(Q2(delta/16),Q2(-delta/32)))
            b=wrap(b0);b_l=wrap(sl)
            xs=short(sub(b,wrap(zs)));xu=short(sub(b,wrap(zu)))
            ck(all(abs(x)<=delta/2 for x in xs+xu),"both conditional boxes")
            sb=sub(zs,sl);ub=sub(zu,ul);target=short(sub(b,b_l))
            ck(add(xs,sb)==target and add(xu,ub)==target,"short chart sums across deck")
            # Product scalar phases need not agree; they are central, not deck shifts.
            if area(xs,sb)!=area(xu,ub):scalar_nonzero+=1
            if any(z.floor()!=b0[j].floor() for j,z in enumerate(zs)):seam+=1
            # Jacobian area for a complete inverse crossing square.
            e0=(Q2(delta),Q2(0));e1=(Q2(0),Q2(delta))
            sol=lambda e:((e[0]+e[1]/slope)/2,(-e[0]+e[1]/slope)/2)
            ck(area(sol(e0),sol(e1))*area(vs,scale(Q2(-1),vu))==Q2(delta*delta),
               "quadratic crossing Jacobian")
            n+=1
    ck(seam>0 and scalar_nonzero>0,"seam/central phase negative control")
    return dict(crossings=n,seam_crossings=seam,nonmatching_central_phases=scalar_nonzero)

def occupied(alpha,b1,b2,delta,a,b):
    # Direct interval intersection, not the convergent-count proof.
    if b<=a:return D(0)
    half=delta/2;total=D(0)
    jf=int((a-b1-half).to_integral_value(rounding=ROUND_CEILING))
    jl=int((b-b1+half).to_integral_value(rounding=ROUND_FLOOR))
    for j in range(jf,jl+1):
        lo=max(a,b1+j-half);hi=min(b,b1+j+half)
        if hi<=lo:continue
        yl,yh=sorted((alpha*lo,alpha*hi))
        kf=int((yl-b2-half).to_integral_value(rounding=ROUND_CEILING))
        kl=int((yh-b2+half).to_integral_value(rounding=ROUND_FLOOR))
        for k in range(kf,kl+1):
            x0,x1=sorted(((b2+k-half)/alpha,(b2+k+half)/alpha))
            total+=max(D(0),min(hi,x1)-max(lo,x0))
    return total/(delta*delta)
def occupation_checks():
    rng=random.Random(125310);n=0;maxscaled=0.;ep=0.
    with localcontext() as ctx:
        ctx.prec=55
        for alpha in (D(2).sqrt(),-D(2).sqrt(),D(2).sqrt()/2,-D(2).sqrt()/2):
            for h in (D(".012"),D(".3"),D(1),D(17),D(157),D(1789)):
                for _ in range(4):
                    delta=D(rng.choice((1,2,7,17)))/D(181)
                    a=D(rng.randrange(-10**6,10**6))/D(13)
                    b=a+h;b1=D(rng.randrange(1000))/1000;b2=D(rng.randrange(1000))/1000
                    g=occupied(alpha,b1,b2,delta,a,b)
                    q=float(abs(g-h)*delta)/log(2+float(h))
                    ck(q<16,"direct line occupation discrepancy")
                    maxscaled=max(maxscaled,q)
                    t=h*D(3)/7
                    # Exact shifted-interval decomposition, including noninteger endpoint lengths.
                    shifted=occupied(alpha,b1,b2,delta,a+t,b+t)
                    end1=occupied(alpha,b1,b2,delta,a,a+t)
                    end2=occupied(alpha,b1,b2,delta,b,b+t)
                    err=abs(shifted-g+end1-end2)
                    ck(err<D("1e-40"),"translated interval endpoints")
                    ep=max(ep,float(err));n+=1
        ck(occupied(D(1),D(0),D(".5"),D(".02"),D(-100),D(100))==0,
           "rational-slope missed box negative control")
    return dict(direct_intersections=n,max_scaled_occupation_error=maxscaled,max_endpoint_identity_error=ep)

# Same literal Fourier Hamiltonian and physical modular midpoint convention, visible stress couplings.
B=np.array([[3.,2.],[4.,3.]])
Bi=np.array([[3.,-2.],[-4.,3.]])
def chart(n,tau,y):
    i,j=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
    M=np.exp(2j*pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
    v=B@np.asarray(y);q=np.arange(n)/n+v[1]/n;dp=-v[0]/n
    rr=lambda x:(1-np.cos(14*pi*x))*(1+np.cos(2*pi*x))
    A=np.diag((np.cos(14*pi*q)+rr(q)*(.1+np.sin(2*pi*q)/100)-.1).astype(complex))
    a=(-3-4j)/1000*rr(q+(1+1/n)/2)*np.exp(2j*pi*dp)
    x=np.arange(n);A[x,(x+1)%n]+=a;A[(x+1)%n,x]+=a.conjugate()
    return expm(1j*n*tau*A)@M
def op(a):return float(np.linalg.norm(a,2))
def relative_checks():
    lam=3+2*np.sqrt(2);maxmix=0.;maxstep=0.;maxtel=0.;ncount=0
    for n in (5,9):
      for tau in (.007,.021):
       for direction in (1,-1):
        C=B if direction==1 else Bi
        v=np.array([1.,-direction*np.sqrt(2)])
        A=lambda y:chart(n,tau,y) if direction==1 else chart(n,tau,Bi@y).conj().T
        for t,x in ((.7,.002),(17.,.001),(-63.,.00031),(131.,.00007)):
            y=np.array([.31,-.27]);xp=np.array([x,.33*x])
            p=np.eye(n,dtype=complex);q=p.copy();p2=p.copy();q2=p.copy()
            e=p.copy();e2=p.copy();b0=y;b1=y+xp
            for j in range(10):
                dd=t*v/(lam**j)
                a=A(b0);b=A(b0+dd);aa=A(b1);bb=A(b1+dd)
                g=b.conj().T@a;gg=bb.conj().T@aa
                m=op(g-gg)/(abs(t)*np.linalg.norm(xp));maxmix=max(maxmix,m)
                aa0=p.conj().T@g@p;aa1=p2.conj().T@gg@p2
                maxstep=max(maxstep,op(aa0-aa1)/(abs(t)*np.linalg.norm(xp)))
                e=e@aa0;e2=e2@aa1;p=a@p;q=b@q;p2=aa@p2;q2=bb@q2
                tel=max(op(e-q.conj().T@p),op(e2-q2.conj().T@p2))
                ck(tel<2e-10,"exact stable/unstable chronological relative recursion")
                maxtel=max(maxtel,tel);b0=C@b0;b1=C@b1;ncount+=1
            ck(op(e-e2)<=100*abs(t)*np.linalg.norm(xp)*(1+log(2/np.linalg.norm(xp))),
               "whole product mixed base stress")
    ck(maxmix<100 and maxstep<100,"mixed incremental stress")
    return dict(native_relative_steps=ncount,max_scaled_G_mixed=maxmix,max_scaled_append_mixed=maxstep,max_recursion_error=maxtel)
def variance_rounding():
    rng=np.random.default_rng(125311);cases=0;maxvar=0.;maxround=0.;negative=0
    for D0 in (3,7,16,41):
      for rank in sorted({1,D0//2,D0-1,D0}):
        for _ in range(5):
            mats=[]
            for j in range(6):
                z=rng.normal(size=(D0,D0))+1j*rng.normal(size=(D0,D0))
                Q,_=np.linalg.qr(z);m=Q[:,:rank]@Q[:,:rank].conj().T/np.sqrt(rank)
                mats.append(m)
            p=rng.random(3);p/=p.sum();q=rng.random(3);q/=q.sum()
            a=sum(p[i]*mats[i] for i in range(3));b=sum(q[i]*mats[3+i] for i in range(3))
            f=lambda x:float(np.linalg.norm(x,"fro")**2)
            I=sum(p[i]*q[j]*f(mats[i]-mats[3+j]) for i in range(3) for j in range(3))
            rhs=2-f(a)-f(b)+f(a-b);er=abs(I-rhs);maxvar=max(maxvar,er)
            ck(er<1e-11,"conditional independent variance")
            z=(a+b)/2;w,V=np.linalg.eigh(z);J=V[:,-rank:];top=J@J.conj().T/np.sqrt(rank)
            er=f(z-top)-(1-f(z));maxround=max(maxround,max(0.,er))
            ck(er<1e-10,"rank-preserving dimension-free rounding")
            if rank<D0:negative+=int(f(z)>0 and f(z-top)>1e-7)
            cases+=1
    ck(negative>0,"nonprojection smoothed mean negative control")
    return dict(variance_and_rounding_cases=cases,max_variance_error=maxvar,max_rounding_excess=maxround,nonprojection_controls=negative)

def main():
    source=Path(__file__).with_name("native_broad_holonomy_long_leaf_parallel_sections.md")
    if source.is_file():ck(hashlib.sha256(source.read_bytes()).hexdigest()==SHA,"wrong present source")
    return dict(status="PASS",source_sha256=SHA,scope="exact arbitrary-shift bounded-type counts, Q(sqrt2) crossings/deck/area, direct line occupancy and endpoint controls, literal-kick finite stress mixed base/relative chronology, conditional variance and all-rank projection rounding; not full balanced gap or pin",discrepancy=exact_discrepancy(),crossing=crossing_checks(),occupation=occupation_checks(),relative=relative_checks(),variance=variance_rounding())
def portable_result():
    # All original computations and threshold checks above run unchanged.
    # Only floating BLAS-sensitive diagnostic rendering is replaced by the
    # already-verified conservative thresholds, labelled as bounds.
    q=main()
    r=q["relative"]
    for field,key,bound in (("max_scaled_G_mixed","G_mixed_upper_bound",100.),("max_scaled_append_mixed","append_mixed_upper_bound",100.),("max_recursion_error","recursion_error_upper_bound",2e-10)):
        ck(r.pop(field)<bound,"portable rendering verified bound")
        r[key]=bound
    v=q["variance"]
    for field,key,bound in (("max_variance_error","variance_error_upper_bound",1e-11),("max_rounding_excess","rounding_excess_upper_bound",1e-10)):
        ck(v.pop(field)<bound,"portable rendering verified bound")
        v[key]=bound
    return q
if __name__=="__main__":print(json.dumps(portable_result(),indent=2,sort_keys=True))

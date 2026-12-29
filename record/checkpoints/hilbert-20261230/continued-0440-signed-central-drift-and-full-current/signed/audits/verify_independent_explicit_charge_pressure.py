#!/usr/bin/env python3
"""Independent exact pressure check: Gaussian integer convolution and a one-step positive rational supersolution."""
import math,os,json,hashlib,itertools
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('independent classical pressure check failed')
def cmul(P,Q):
    R={}
    for i,(a,b) in P.items():
        for j,(c,d) in Q.items():
            x,y=R.get(i+j,(0,0));R[i+j]=(x+a*c-b*d,y+a*d+b*c)
    return {i:z for i,z in R.items() if z!=(0,0)}
def scale(k,P):return {j:(k*z[0],k*z[1]) for j,z in P.items()}
def add(*PP):
    R={}
    for P in PP:
        for i,(a,b) in P.items():
            u,v=R.get(i,(0,0));R[i]=(u+a,v+b)
    return {i:z for i,z in R.items() if z!=(0,0)}
def real(d):return {i:(x,0) for i,x in d.items()}
def lin(n,sg):return real({0:2,-n:sg,n:sg})
P=cmul(lin(7,-1),lin(1,1));Q=cmul(lin(7,1),lin(1,-1))
U=add(real({0:-80,-7:400,7:400}),scale(20,P),cmul(P,{1:(0,-1),-1:(0,1)}));B=scale(2,Q)
C=Counter(); n=55;H=108;R0=27; unit=10**8
base_den=6400**12*math.factorial(12);extra=8*F(143,80)**13/math.factorial(13)
D=math.lcm(base_den,extra.denominator)
records=[]
for sign,rad in ((1,F(1661,1000)),(-1,F(427,250))):
    L=add(scale(sign,U),B); powq={0:(1,0)}; accum={}
    for j in range(13):
        f=6400**(12-j)*math.factorial(12)//math.factorial(j)
        accum=add(accum,scale(f,powq));powq=cmul(powq,scale(13,L))
    numerator=add(scale(D//base_den,accum),real({0:(D//extra.denominator)*extra.numerator}))
    heights=[]
    for j in range(-H,H+1):
        a,b=numerator.get(j,(0,0));N=unit**2*(a*a+b*b);v=math.isqrt(N)//D
        u=v if (v*D)**2==N else v+1;check((u*D)**2>=N and (not u or ((u-1)*D)**2<N));heights.append(u)
        C['independent_exact_Gaussian_integer_Fourier_coefficients']+=1
    # Build NEW predecessor-oriented graph (transpose of the native forward carry transfer).
    row=[];col=[];data=[];rows=[[] for _ in range(n*n)]
    for left in range(-R0,R0+1):
        for right in range(-R0,R0+1):
            ix=(left+R0)*n+right+R0
            for pred in range(-R0,R0+1):
                q=right-6*left+pred
                if abs(q)>H:continue
                jy=(pred+R0)*n+left+R0;val=heights[q+H]
                if not val:continue
                row.append(ix);col.append(jy);data.append(val);rows[ix].append((jy,val))
    A=sparse.csr_matrix((data,(row,col)),shape=(n*n,n*n),dtype='float64');den=unit*rad.numerator//rad.denominator
    check(F(den,unit)==rad);vh=spsolve(sparse.eye(n*n,format='csc')-A.tocsc()/den,np.ones(n*n));check(vh.min()>.99999999)
    vv=[int(round(x*10**7)) for x in vh]
    # The approximate solve is only a way to propose an integer witness. All 3025 final inequalities
    # and positivity checks use unlimited integers; they deserve trust even if scipy produced junk.
    gaps=[den*x-sum(vv[j]*v for j,v in rr) for x,rr in zip(vv,rows)]
    check(min(vv)>0 and min(gaps)>0)
    records.append(dict(sign=sign,normalized_radius=str(rad),integer_witness_length=len(vv),integer_witness_sha256=hashlib.sha256((','.join(map(str,vv))+'\n').encode()).hexdigest(),minimum_positive_slack=min(gaps),minimum_component=min(vv),maximum_component=max(vv)))
    C['exact_unlimited_integer_one_step_supersolution_row_inequalities']+=len(vv)
    # Check crude symbol bounds at direct ordinary Fourier sample points and upper/lower orientation.
    for q,p in itertools.product(np.arange(53)/53,np.arange(7)/7):
        x=2*np.pi*q;c=np.cos(7*x);d=np.cos(x);e=np.sin(x)
        l=sum((a+1j*b)*np.exp(1j*k*x) for k,(a,b) in L.items())/800
        g0=c-.1+(1-c)*(1+d)*(.1+e/100);b=(1+c)*(1-d)/100
        actual=g0+(1+c)*(1-d)*(-3*np.cos(2*np.pi*p)+4*np.sin(2*np.pi*p))/500
        check(abs(l-sign*g0-b)<1e-12 and sign*actual<=l.real+1e-12)
        check(.98*c-.12<=actual+1e-12 and actual<=.8*c+.14+1e-12)
        C['actual_ordinary_symbol_signed_envelopes']+=1
# Exact reverse characteristic divisibility and carry bound for unrelated trace signs,
# including d0=6 in the physical orientation; long directly synthesized quotient words.
for d in (-6,3,6):
    for g in range(1,5):
        seqs=itertools.product(range(-3,4),repeat=g)
        for coeff in seqs:
            w=(0,0)+coeff+(0,0);k=[w[j]+w[j+2]-d*w[j+1] for j in range(g+2)]
            X=np.array([1,0],dtype=object);Y=np.array([0,1],dtype=object);s=X*0
            for z in reversed(k):
                s+=z*X;X,Y=Y,d*Y-X
            check(all(t==0 for t in s) and max(abs(x) for x in k)>=(abs(d)-2)*max(abs(x) for x in coeff))
            C['reversed_nonmonic_clock_order_and_carry_maximum_checks']+=1
# Independent Bessel tangent via exact ordinary cosine moments, not I1/I0 order-tail formula.
def moment(k):
    return F(0) if k%2 else F(math.comb(k,k//2),2**k)
def mgf(x,shift,deg=28):
    s=sum(x**j*moment(j+shift)/math.factorial(j) for j in range(deg+1))
    e=8*x**(deg+1)/math.factorial(deg+1)
    return s-e,s+e
t=F(91,50);eps=F(1,10**6);l=u=0;prod=1
for c in (F(49,50),F(4,5)):
    mn,mx=mgf(t*c,0);dn,dx=mgf(t*c,1);l+=c*dn/mx;u+=c*dx/mn;prod*=mn
def exp_bounds(x,N):
    val=sum(x**j/math.factorial(j) for j in range(N+1));tail=x**(N+1)/math.factorial(N+1)/(1-x/F(N+2))
    return val,val+tail
check(l-F(13,50)-eps>F(17,20));check(exp_bounds(2*(t*u+eps),35)[1]<F(29,5)*prod**2)
# The resulting pressure margin gives canonical exponent strictly smaller than -1/100 for Lambda<=log6<2.
R1,R2=F(1661,1000),F(427,250);s=2*(F(13,8)*F(6,5)-F(1,100)-F(1,10**5))
check(exp_bounds(s,34)[0]>6*(R1*R2)**2 and exp_bounds(F(2),30)[0]>6)
C['independently_certified_bilateral_pressure_slopes_and_power']=4
print(json.dumps(dict(**C,collatz_one_step=records,status='PASS',scope='Exact witness arithmetic, signed physical-coordinate envelopes and the bilateral classical pressure bracket; not a quantum numerical extrapolation.'),sort_keys=True,indent=2))

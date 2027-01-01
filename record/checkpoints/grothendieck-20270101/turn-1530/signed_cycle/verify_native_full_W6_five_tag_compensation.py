"""Finite exact algebra/row controls; not a numerical proof of physical W6."""
from fractions import Fraction as F
from math import comb, ceil
from collections import Counter
import json
import sympy as sp

def req(x,lab):
    if not x: raise RuntimeError(lab)

def hm(k,p):
    h=[F(1)]
    for n in range(1,k+1):
        h.append(sum(F(p.get(j,0))*h[n-j] for j in range(1,n+1))/n)
    return h

def mult(a,b,k):
    return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(k+1)]

def ratio(a,k,u,v):
    # H(u z)/H(-v z) exact recursively
    c=[]
    for n in range(k+1):
        c.append(a[n]*u**n-sum(a[j]*(-v)**j*c[n-j] for j in range(1,n+1)))
    return c

def tags(k,z):
    out=[F(0)]*(k+1);out[0]=1
    for j in range(1,k//5+1):out[5*j]=out[5*(j-1)]*z/j
    return out

n=Counter();adv=Counter()
for K in (5,10,15,20,30):
    for p2 in (F(-3,2),F(2),F(7,3)):
        for Z in (F(-4),F(-2,3),F(5,2)):
            p={2:p2,3:F(2,7),7:F(-5,7)}
            h=hm(K,p);q=p.copy();q[5]=Z
            htag=hm(K,q)
            req(htag==mult(h,tags(K,Z/5),K),('H',K,p,Z));n['cycle_exp']+=K+1
            for u,v in ((F(1,4),F(1,2)),(F(7,4),F(0)),(F(5,4),F(1,3))):
                a=ratio(h,K,u,v);b=ratio(htag,K,u,v)
                qq=Z*(u**5+v**5)/5
                req(b==mult(a,tags(K,qq),K),('ratio',K,p,Z,u,v))
                req(b[2]==p2*(u*u-v*v)/2,('quadratic',K,p2,u,v))
                n['ratio_exp']+=K+1;n['degree2']+=1
                wrong=mult(a,tags(K,Z*(u**5-v**5)/5),K)
                if wrong!=b:adv['wrong_odd_tag_sign']+=1

t,v,ell=sp.symbols('t v ell')
u=t-1+v
Q=t*t-2*t*v+u*u-v*v-4*(1-v)*u+2*(1-v)**2
R=sp.integrate(Q,(v,0,sp.Rational(1,2)))-(t-sp.Rational(1,2))/2-ell/4
req(sp.expand(R-(t-sp.Rational(3,2))**2+ell/4)==0,'quadratic triangle')
n['symbolic_triangle']+=1
w1=16*(4*t-5)**2;w2=16*(7-4*t)**2
def integral(f):
    return sp.integrate(f*w1,(t,sp.Rational(5,4),sp.Rational(3,2)))+sp.integrate(f*w2,(t,sp.Rational(3,2),sp.Rational(7,4)))
req(integral(1)==sp.Rational(8,3),'mass')
req(integral(t)==4,'direct moment')
req(sp.expand(integral(R))==sp.Rational(1,60)-2*ell/3,'weighted quadratic')
n['symbolic_integrals']+=3

# exact integer row formula of all three diagonal rectangle types; k2 hook
# powers s0=1,s1=-1 (so actual Z2=2).
def exactrow(N,m,d,a0=0,a1=0,a2=0):
    ans=0
    for r,s in [(0,1),(1,-1)]:
        l=2-r
        records=[(l,2*d+1,r*d,l+1,r+1,1),
          (r+1,2*d+1,(r+1)*d,l,r+2,1),
          (2,2*d,r*d,l,r+1,d),(-2,2*d+1,r*d+1,l,r+1,d-1)]
        for c,p0,j0,l0,r0,h in records:
            acc=0
            for j in range(N+1):
                if m-a0-j<p0-j0:continue
                ff=comb(m-a0-j-(p0-j0)+l0-1,l0-1)
                for a,b in ((0,0),(0,1),(1,0),(1,1)):
                    jj=j if 2*j+a1+a2+h*(a+b)<=N else N-j-a1-a2-h*(a+b)
                    if jj>=j0:
                        acc+=ff*comb(jj-j0+r0-1,r0-1)*(-1)**(a+b)*(j+a1+h*a)*(j+a2+h*b)
            ans+=s*c*acc
    return F(ans,N**3)

# Two hooks cancel at the central output for d=1 unshifted, NOT for all clocks.
req(exactrow(101,152,1)==0,'central synthetic')
req(exactrow(101,126,1)==F(650,10201),'offcenter synthetic')
n['k2_adverse_exact']+=2
maxrat=F(0)
last={}
for N in (101,301,1001,3001,10001):
    d=ceil(N**(2/3)/4)
    for shift in ((0,0,0),(2,1,0),(3,2,1),(1,2,2)):
        for T in (F(5,4),F(4,3),F(3,2),F(5,3),F(7,4)):
            m=round(T*N); got=exactrow(N,m,d,*shift)
            expect=(F(m,N)-F(3,2))**2-F((shift[1]+shift[2])%2,4)
            err=abs(got-expect)
            rat=err/F(d+1+sum(shift),N);maxrat=max(rat,maxrat)
            req(rat<2,('finite k2 error',N,shift,T,got,expect))
            n['exact_k2_rows']+=1
            wrong=(F(m,N)-F(3,2))**2
            if abs(got-wrong)>2*F(d+1+sum(shift),N):adv['discarded_light_parity']+=1
            if shift==(0,0,0) and T==F(3,2):last[str(N)]=float(err)
print(json.dumps({'counts':dict(n),'adverse':dict(adv),'max_scaled_k2_error':float(maxrat),'central_k2_errors':last,'pass':True},sort_keys=True))

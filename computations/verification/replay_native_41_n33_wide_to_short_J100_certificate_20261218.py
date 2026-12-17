#!/usr/bin/env python3
# Strict TRACE-834 J=100/L=2000 scalar comparison; read exactly one p-adic JSON receipt.
from fractions import Fraction as F
from math import isqrt, factorial
def check(ok,label):
    if not ok: raise ArithmeticError(label)
def up(x):
    x=F(x)
    b=10**100
    return F(isqrt((x.numerator*b*b)//x.denominator)+1,b)
def ceil(x):
    x=F(x)
    return (x.numerator+x.denominator-1)//x.denominator
p=41
N=p**33
T=5*p**32
s=F(N,10**80)
L0=3*10**30
J0=2**80
sig=F(66037,160000)
a=F(1151,1000)
pi=F(314,100)
log2=F(694,1000)
check(sum(log2**j/factorial(j) for j in range(10))>2,'log2')
check(4*J0*J0<N and 2*J0<p**16,'alias-free inverse for nonzero mode')
check(4/pi**2+4*p/(5*pi**2)*(F(16,1024)+sum(F(1,p**h) for h in range(1,17)))<F(75,100)**2,
      'regular per-pair all modes')
check(8*(1+32*8*F(1000001,1000000))/(2*pi*pi)<F(103,10)**2,'inverse zero')
check(4*J0/T<F(1,10**26) and F(1,10**26)**2*2*F(22,7)**2*J0<F(1,10**24),'zero inverse alias error')
check(F(75,100)*(a*a-sig)+F(103,10)*sig<5,'zero profile')
check(F(75,100)*(a*a-sig)<F(69,100) and (2*sig/pi)**2<F(264,1000)**2,
      'nonzero profile')
check(F(69,100)+F(264,1000)*up(1+F(8,40))<F(98,100),'unweighted profile')
check(F(69,100)+F(264,1000)*up(1+F(8,40)+F(8*15,1024))<1,'weighted profile')
n0=(ceil(F(L0,J0))-1).bit_length()
M0=n0*log2/pi
check(M0*M0*p**16*J0<T and p**16*J0<25*T,'first prior stage applicable')
c0=ceil(2*a*a*up(2*(2+342*M0)))
flat=s*s*T*up(F(1,J0))*F(c0+23,2)
d=s*s*T*up(F(1,J0))*F(2*c0+23,3)
v=s*up(sig*T*(2*L0+1))
vl=s*up(sig*T*(2*J0+1))
k=s*up(sig*T/(2*J0))/pi
bv=s*up(sig*L0*(L0+1))
bk=s*up(sig*n0*log2/2)/pi
bz=flat*up((4*L0)*(2*L0)*(2*L0+1))/T
k2=flat*up(F(1,2*J0))/pi
base=F(870573,10**9)+14*(2*(k*bv+v*bk)+bz+k*d*up(4*L0+1)+k2*(2*vl+3*flat*up(4*L0+1)))
check(base<F(8706,10**7),'complete first stage')

prefix=[2**e for e in range(80,34,-5)]+[2**30,2**25,2**20]
def profile(M,b0,br,bi):
 return up(b0*b0+2*M*(br+bi*up(1+F(8,40)))**2)
def vheight(x):
 j=0
 while x>=p:x//=p;j+=1
 return j
def coeff(J):
 r=up(4/pi**2+4*p/(5*pi**2)*(F(16,J)+F(1,40)))
 return r*(a*a-sig)+F(103,10)*sig, r*(a*a-sig), F(264,1000)
def tail_k(J,br,bi):
 tt=sum(F(2,p**(2*h)*(2*(J//p**h)+1)) for h in range(1,33))
 # |nu|<=2L always val<=32; convex midpoint integral on each progression.
 return (br+bi*up(1+8*J*tt))*up(F(1,2*J))/pi
def stage(L,J,e,b0,br,bi):
 check(1<=J<L<=J0 and 4*L*L<N,'small J exact signed stage scope')
 n=(ceil(F(L,J))-1).bit_length()
 c0,cr,ci=coeff(J)
 alpha=s*s*T*up(F(1,J))
 v=s*up(sig*T*(2*L+1));vl=s*up(sig*T*(2*J+1));k=s*up(sig*T/(2*J))/pi
 bv=s*up(sig*L*(L+1));bk=s*up(sig*n*log2/2)/pi
 cap=max(c0,cr+ci*up(1+8*vheight(2*L)))
 bz=cap*alpha*up((4*L)*(2*L)*(2*L+1))/T
 bn=profile(L,b0+flat,br+flat,bi)
 q0,qr,qi=b0+alpha*c0,br+alpha*cr,bi+alpha*ci
 zn=profile(2*L,q0+flat,qr+flat,qi)
 nk=tail_k(J,qr+flat,qi)
 step=2*(k*bv+v*bk)+bz+k*alpha*profile(2*L,c0,cr,ci)+2*k*bn+nk*(2*vl+3*zn)
 return e+13*step,q0,qr,qi
def direct_state(steps):
 path=prefix+steps
 S=(base*F(13,14),F(0),F(0),F(0))
 for L,J in zip(path,path[1:]): S=stage(L,J,*S)
 return S,path


import json,sys
pa=F('3.14159265')
kap=s*s*T
def bound_B(C,direct,cuts):
    dc,dhi,dall=direct
    c0,_,_=coeff(C)
    sbz=flat+kap*c0*up(F(1,C))/2
    Ssum=sum(F(1,(S-C+1)*(S+1)) for S in prefix[1:])
    extra=up(F(1443,1000))/(2*pa)*up(2*sum(v**4 for v in range(1,C+1)))*Ssum
    extra_k=up(F(1443,1000))/(4*pa*pa)*up(2*sum(v*v for v in range(1,C+1)))*Ssum
    b0=dc+cuts[0]+extra+flat*up(2*C)
    bi=cuts[1]+extra_k+flat
    return [b0,dhi+bi,dall+bi,sbz,up(b0*b0+sbz*sbz)]
e13={400:F('.026896'),600:F('.021801'),800:F('.018904'),1200:F('.015575'),2000:F('.011906')}
def verify(o):
    J,L=o['J'],o['L']
    check(J==100 and L==2000, 'literal appended J100 via optimized L2000 only')
    (direct,_,_,_),path=direct_state([27552,2000])
    check(direct<e13[L] and path[-2:]==[27552,2000], 'strict exact optimized physical ancestor')
    rprod=up(F(4*L,T))*up(F(1443,1000))*(2*L+1)*(2*L)/(2*pa)
    check(rprod<F('2e-18'),'literal common-seam fixed-mode pair bound')
    def group(key):
        data=o[key]
        check(isinstance(data,list) and len(data)==(3 if key in ('products','Bdirect','Jdirect') else 2),'exact ordered norm schema '+key)
        check(all(isinstance(z,list) and len(z)==2 and int(z[0])>=0 and int(z[1])>0 for z in data),'nonnegative rational inputs '+key)
        return [F(int(x),int(y)) for x,y in data]
    lv,hv,zh=group('products')
    bOff,bHi,bInv,bZero,bAll=bound_B(L,group('Bdirect'),group('Bcuts'))
    jOff,jHi,jInv,jZero,jAll=bound_B(J,group('Jdirect'),group('Jcuts'))
    dk,dik=group('delta')
    check(dk==dik==0,'fresh short model, no different-path charge')
    qhi=kap*coeff(J)[0]*up(F(1,J))/2+flat
    khi=s*up(sig*T)*up(2*sum(F(1,h*h) for h in range(J+1,L+1)))/(2*pa)
    vj=s*up(sig*T*(2*J+1))
    htot=up(hv*hv+qhi*qhi)
    ztot=2*lv+htot
    r1=khi*(2*lv+F(4,3)*htot+2*bAll)
    r2=(bHi+zh)*(2*vj+up(5)*(bAll+ztot))
    r3=dik*(2*(vj+jAll)+dk)
    total=e13[L]+13*(r1+r2+r3+F(1,10**16))
    vf=up(2*J*(s*up(sig*T))**2+(s*up(sig*T)+jZero)**2)
    removal=jInv*(2*vf+jOff)
    print(f'J={J} via L={L}', 'B_L off/total:',float(bOff),float(bAll), 'B_J off/inv:',float(jOff),float(jInv))
    print('  nuclear r1/r2/r3',float(r1),float(r2),float(r3),'extra at t13',float(13*(r1+r2+r3)), 'total at t13',float(total), 'B_off gauge t12',float(12*removal))
    check(total<F('.02060'),'strict time-13 whole physical upstream bridge')
    check(jOff<(F('.018057') if J==200 else F('.018046')), 'strict short inherited offsite norm')
    check(jInv<(F('.00021284') if J==200 else F('.00030252')), 'strict short inherited offsite inverse')
    check(12*removal<F('.015785'), 'strict inherited offsite gauge at k=12')
    if '--fractions' in sys.argv: print('exact fractions',total,12*removal)
    print('PASS: 4 proof charges and J-removed-only-B_off, with same common seam; no native trace.')
rows=[json.loads(ln) for ln in sys.stdin if ln.strip()]
check(len(rows)==1,'one nonempty upstream p-adic norm receipt required')
verify(rows[0])

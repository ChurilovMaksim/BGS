#!/usr/bin/env python3
"""Exact guards for literal orbit-local Stark and unfolded gap transfer."""

def replay_orbit_modes():

    """Exact guards for native-orbit quadratic localization, N=41**33."""
    from fractions import Fraction as F
    from collections import Counter
    from math import isqrt, factorial
    def ck(ok,m):
        if not ok: raise ArithmeticError(m)
    def up(x):
        Q=10**100
        return F(isqrt((x.numerator*Q**2)//x.denominator)+1,Q)
    p=41
    N=p**33
    T=5*p**32
    root=17
    h=p
    while h<N:
        root=next(root+j*h for j in range(p) if ((root+j*h)**2-2)%(h*p)==0)
        h*=p
    lam=(3+2*root)%N
    rr={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
    def r(b):return rr.get(b,0)
    marks=[]
    for l in range(-1,2):
        for b in range(-9,10):
            re=-3*r(b) if l else 2000*(abs(b)==7)+100*r(b)-400*(b==0)
            im=-4*l*r(b) if l else 5*(r(b+1)-r(b-1))
            if re or im:marks.append((l,b, l*l-2*b*b,(l+root*b)%N,(l-root*b)%N,re*re+im*im))
    sigma=F(66033,160000)
    a=F(1151,1000)
    ck(len(marks)==32 and sum(row[5] for row in marks)==6603300,"native modes")
    ck(sum(up(F(row[5],4000**2)) for row in marks)<a,"native Fourier mass strict")
    ck(len({row[2]%p for row in marks})==len({row[2] for row in marks})==12,"distinct norms survive residue")
    ck(all(x%p and y%p for _,_,_,x,y,_ in marks),"both split coords unit")

    def exact_lifts(rat,pow_mult,jmax):
        cur=[j for j in range(5) if pow(lam,pow_mult*j,p)==rat%p]
        if not cur:return []
        ck(len(cur)==1,"residue order")
        ans=[cur[0]]
        for d in range(2,jmax+1):
            Tj=5*p**(d-2);M=p**d
            a=[ans[-1]+Tj*i for i in range(p) if pow(lam,pow_mult*(ans[-1]+Tj*i),M)==rat%M]
            ck(len(a)==1,"unit derivative Hensel")
            ans.append(a[0])
        return ans
    pairs=[]
    n_inv=0
    ct=Counter()
    for ul,ub,uc,x,y,uw in marks:
        for vl,vb,vc,a0,b0,vw in marks:
            if uc==vc:
                inv=exact_lifts(-a0*pow(x,-1,N)%N,1,33)
            else:inv=[]
            if inv:
                z=inv[-1]
                ck(min(z,T-z)<=1,"native inverse center")
                pairs.append((True,(),uw,vw)); n_inv+=1
            else:
                ratio=y*a0*pow(x*b0,-1,N)%N
                lifts=exact_lifts(ratio,2,16)
                data=[]
                for j,z in enumerate(lifts,1):
                    q=5*p**(j-1)
                    d=z if 2*z<q else z-q
                    omit=pow(lam,2*d,N)==ratio
                    data.append((j,q,d,omit))
                if lifts:ct[(len(lifts),pow(lam,2*lifts[0],N)==ratio)]+=1
                pairs.append((False,data,uw,vw))
    ck(n_inv==36 and ct=={(16,True):202,(16,False):114},"inverse and tangent census")
    s=F(N,10**80)
    smax=sigma+F(1,40000)
    b=125*a*s
    ww=s*up(sigma)
    def estimates(Lam):
        U=F(T,Lam)
        base=U/8
        weighted_h=weighted_f=F(0)
        for inv,data,uw,vw in pairs:
            va=vb=base
            if inv:
                for j in range(1,33):
                    q=5*p**(j-1)
                    va+=(p**j-p**(j-1))*16*U/q
                    vb+=(p**j-p**(j-1))*4*U/q
            else:
                for j,q,d,omit in data:
                    ha=F(0) if omit else (F(1,4) if not d else min(F(4),(U/(2*abs(d)))**2))
                    hb=F(0) if omit else (F(1,4) if not d else min(F(1,4),(U/abs(d))**2))
                    va+=(p**j-p**(j-1))*(16*U/q+ha)
                    vb+=(p**j-p**(j-1))*(4*U/q+hb)
            ck(va/U<4100 and vb/U<1030,"uniform orbit weighted coefficient bounds")
            weighted_h+=up(F(uw*vw)*va/U)/4000**2
            weighted_f+=up(F(uw*vw)*vb/U)/4000**2
        exactC=up(F(2))*(weighted_h+weighted_f*(1+6/U))
        return exactC

    def long_error(Lam,mode):
        h2=s*s*smax*T/(8*Lam)
        h=up(h2)
        d2=2*b*h+b*ww
        cc=ww+d2
        hh2=mode*s*s*T*up(F(1,8))/Lam
        first=14*T*(2*b**3+2*b*h2+4*b*b*h)
        second=14*T*(2*hh2*cc+cc*d2)
        return first,second
    alpha=estimates(3*10**30)
    ck(alpha<181 and a*a*(up(F(8200))+up(F(2060))*(1+F(18*10**30,T)))<181,"simple uniform bound")
    a0,b0=long_error(3*10**30,181)
    ck(a0+b0<F(87,100000),"bandwidth 3e30")
    print("primary",float(alpha),float(a0),float(b0),float(a0+b0))
    alph2=estimates(22*10**29)
    ck(alph2<138,"sharpened weighted bound")
    a0,b0=long_error(22*10**29,138)
    ck(a0+b0<F(945,10**6),"bandwidth 2.2e30")
    print("sharpened",float(alph2),float(a0),float(b0),float(a0+b0))


def replay_static_transport():

    """Exact static-seam/midpoint/rotating-frame numerical guards."""
    from fractions import Fraction as F
    from math import isqrt, factorial
    def ck(ok,m):
        if not ok: raise ArithmeticError(m)
    def up(x):
        Q=10**100
        return F(isqrt((x.numerator*Q**2)//x.denominator)+1,Q)
    p=41
    N=p**33
    P=p**11
    T=5*p**32
    s=F(N,10**80)
    a=F(1151,1000)
    sigma=F(66033,160000)
    sigma_max=sigma+F(1,40000)
    ck(sum(F(373,100)**i/factorial(i) for i in range(11))>41,"log p")
    ck(sum(F(164,100)**i/factorial(i) for i in range(7))>5,"log 5")
    ck(32*F(373,100)+F(164,100)<=121,"log T")
    b=125*a*s
    ww=s*up(sigma)
    def estimates(Lam,mode):
        ck(2*Lam<T,"unique centered shift and disjoint seam edges")
        h2=s*s*sigma_max*T/(8*Lam)
        h=up(h2)
        d2=2*b*h+b*ww
        cc=ww+d2
        hh2=mode*s*s*T*up(F(1,8))/Lam
        first=14*T*(2*b**3+2*b*h2+4*b*b*h)
        second=14*T*(2*hh2*cc+cc*d2)
        BB=s*up(sigma_max*F(2*Lam+1,T))+d2
        seam_mid=(14*up(F(2))+7*F(22,7))*Lam*BB
        mass1=s*up(sigma_max*F(Lam*(Lam+1),T))+up(F(Lam))*d2
        mass2=s*up(sigma_max*F(Lam*(Lam+1)*(2*Lam+1),3*T))+Lam*d2
        seam_mid_weighted=14*up(F(2*Lam))*mass1+7*F(22,7)*mass2
        return first+second,BB,seam_mid,seam_mid_weighted
    base,BB,stem,weighted=estimates(3*10**30,181)
    ck(base<F(87,100000) and BB<F(1842,10**41),"total generator HS")
    ck(stem<F(231,10**8) and base+stem<F(87,100000),"static main error")
    base2,BB2,stem2,weighted2=estimates(22*10**29,138)
    ck(base2+stem2<F(946,10**6),"static narrower error")
    print("primary model",float(base),float(BB),float(stem),float(base+stem))
    print("weighted seam/midpoint",float(weighted),float(base+weighted))
    print("narrow model",float(base2),float(BB2),float(stem2),float(base2+stem2))
    ck(F(N,28*T)*(base+stem)<F(255,10**6),"unfolded cyclic index gap Wasserstein guard")
    print("static one-step transport gap bound",float(F(N,28*T)*(base+stem)))
    print("m per all <=14T, no corrected/static trace evaluation")


if __name__ == "__main__":
    replay_orbit_modes()
    replay_static_transport()


from fractions import Fraction as F
def check(ok,label):
    if not ok:
        raise ArithmeticError(label)
p=41
N=p**33
T=5*p**32
s=F(N,10**80)
L=3*10**30
J=10**14
sigma=F(66037,160000)
C=F(5901,10**18)
K=F(133,10**24)
VR=F(374*10**12)
VY=F(1446,100)
low=F(8347,10**11)
check(C*C*L>(181*s*s*T)**2, "modal")
check(K*K*F(314,100)**2*2*J>C*C, "gauge")
check(VR*VR>s*s*sigma*(2*L+1)*T, "linear")
check(VY*VY>C*C*(2*L+1), "quadratic")
check(low*low>C*C*(2*J+1), "low quadratic")
additional=14*(low+K*(2*VR+3*VY))
old=F(868010,10**9)
full=F(870573,10**9)
check(additional<F(2563,10**9) and old+additional<full, "weighted static linear bridge")
check(full*F(41,140)<F(255,10**6), "weighted gaps and counts")
print("linear correction deletion",float(additional),float(old+additional),float(full*F(41,140)))



from fractions import Fraction as F
from math import isqrt, factorial
def check(ok, label):
    if not ok:
        raise ArithmeticError(label)
def up(x):
    x=F(x)
    b=10**100
    return F(isqrt((x.numerator*b*b)//x.denominator)+1,b)
p=41
N=p**33
T=5*p**32
s=F(N,10**80)
L=3*10**30
base=F(870573,10**9)
pi=F(314,100)
sigma=F(66037,160000)
a=F(1151,1000)
check(sum(F(110,100)**i/factorial(i) for i in range(13))>3,'log 3')
check(sum(F(2303,1000)**i/factorial(i) for i in range(13))>10,'log 10')
check(F(110,100)+13*F(2303,1000)<10*pi<32,'harmonic log')
check((F(110,100)+F(1,10**17))/(2*pi)<F(1,5),'short cap')
check(100*p**16*10**22<T and 4*L<T,'weighted nearest and wrap')
check(F(1,18)+32*8*F(40,3)<3415 and F(1,18)+32*8*F(2,15)<35,'inverse masses')
check(F(1,18)+16*8*F(40,3)+1<3415 and F(1,18)+16*8*F(2,15)+1<35,'regular masses')
check((2*a*a)**2*(2*3415)<220**2 and (2*a*a)**2*(2*35)<23**2,'modal factors')
check(F(220+23,2)<122 and F(2*220+23,3)<155,'mode mixing')
vb=s*up(sigma*L*(L+1))
kb=s*up(32*sigma/(2*pi*pi))
v=s*up(sigma*T*(2*L+1))
for J,Q,bound in ((10**18,81_000_000,F(18,1000)),(4*10**18,144_000_000,F(616,10**5)),
                  (10**19,222_000_000,F(362,10**5)),(10**20,689_000_000,F(174,10**5)),
                  (10**21,2_175_000_000,F(129,10**5)),(10**22,6_876_000_000,F(110,10**5))):
    k=s*up(sigma*T/(2*J))/pi
    c=122*s*s*T*up(F(1,J))
    nested=k*155*s*s*T*up(F(4*L+1,J))
    zb=c*up(4*L*(2*L)*(2*L+1))/T
    vl=s*up(sigma*T*(2*J+1))
    zl=c*up(2*Q+1)
    z=c*up(4*L+1)
    k2=c*up(F(1,2*Q))/pi
    error=base+14*(2*(k*vb+v*kb)+zb+nested+zl+k2*(2*vl+3*z))
    check(error<bound, 'J='+str(J))
    print(J,Q,float(error))

from fractions import Fraction as F
from math import isqrt, factorial
def check(ok, label):
    if not ok:
        raise ArithmeticError(label)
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
base=F(870573,10**9)
pi=F(314,100)
log2=F(694,1000)
sigma=F(66037,160000)
a=F(1151,1000)
check(sum(log2**j/factorial(j) for j in range(10))>2,'log 2')
check(sum(F(110,100)**i/factorial(i) for i in range(13))>3,'log 3')
check((F(110,100)+F(1,2_600_000))/(2*pi)<F(1,5),'short cap')
check(F(1,18)+32*8*F(2,15)<35 and (2*a*a)**2*(2*35)<23**2,'short mode')
check(F(1,18)+16*8*F(2,15)+1<35,'short regular')
check(32*8*F(8,6)<342 and 4*L0<T,'long progression and wrap')
prefix=[L0]+[2**q for q in range(80,34,-5)]
for tail, ceiling, b_ceiling in (
   ([2**31,10**9], F(191,10**5), F(135,10**6)),
   ([2**31,2**28,10**8], F(386,10**5), F(408,10**6)),
   ([2**31,2**28,2**24,10**7], F(1153,10**5), F(1333,10**6)),
   ([2**31,2**28,2**24,5_000_000], F(1376,10**5), F(1708,10**6)),
   ([2**31,2**28,2**24,4_000_000], F(1519,10**5), F(1953,10**6)),
   ([2**31,2**28,2**24,3_000_000], F(1668,10**5), F(2128,10**6)),
   ([2**31,2**28,2**24,2_600_000], F(1757,10**5), F(2225,10**6)),
 ):
    err,b=base,F(0)
    path=prefix+tail
    for L,J in zip(path,path[1:]):
        n=(ceil(F(L,J))-1).bit_length()
        M=n*log2/pi
        check(J<L<=J*2**n and M*M*p**16*J<T,'full nearest')
        check(p**16*J<25*T,'short nearest')
        c=ceil(2*a*a*up(2*(2+342*M)))
        alpha=s*s*T*up(F(1,J))
        z=alpha*F(c+23,2)
        d=alpha*F(2*c+23,3)
        v=s*up(sigma*T*(2*L+1))
        v_l=s*up(sigma*T*(2*J+1))
        k=s*up(sigma*T/(2*J))/pi
        b_v=s*up(sigma*L*(L+1))
        b_k=s*up(sigma*n*log2/2)/pi
        b_z=z*up((4*L)*(2*L)*(2*L+1))/T
        nk = (b+z)*up(F(1,2*J))/pi
        err+=14*(2*(k*b_v+v*b_k)+b_z+k*d*up(4*L+1)
            +2*k*b*up(2*L+1)+nk*(2*v_l+3*(b+z)*up(4*L+1)))
        b+=z
    check(err<ceiling and b<b_ceiling, 'final J='+str(tail[-1]))
    print(tail[-1],float(err),float(b),float(ceiling*F(41,140)))


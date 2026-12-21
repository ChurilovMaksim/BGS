from fractions import Fraction as Q
from math import isqrt
D=10**100
def up(x):
    x=Q(x)
    return Q(isqrt((x.numerator*D**2)//x.denominator)+1,D)
def lo(x):
    x=Q(x)
    return Q(isqrt((x.numerator*D**2)//x.denominator),D)
def guards(n,L):
    P=41; N=P**n; T=5*N//P; h=8*T; s=Q(N,10**80)
    a=Q(1151,1000); pi=Q(157,50); sigma=Q(66037,160000); kap=s*s*T
    H=Q(9,8)+128*(n-1); G=Q(9,8)+32*(n-1)
    if not (T%2 and 4*L<T<10**51 and 4*P**(n//2)*L<T and
           a*a*(up(2*H)+up(2*G)*(1+Q(6*L,T)))<180 and 150*s<Q(1,10) and 125*a<150):
        raise ValueError('dynamic',n,L)
    b=150*s; h_1=s*up(sigma*T/(8*L)); d_2=2*b*h_1+b*s
    h_2=Q(180)*s*s*T/(Q(14,5)*L); c=s+d_2
    g=up(sigma*kap)+180*kap/lo(L)
    ed=T*(2*b**3+2*b*h_1**2+4*b*b*h_1+h_2*(2*c+d_2)+c*d_2)
    eb=42*L*g*up(2*L+1)/T
    es=Q(0); dz=h_1+h_2; S=L
    while S>1:
        C=(S+15)//16;
        if not (0<C<S):raise ValueError(n,S,C)
        es+=g*g*(2*up(2*C+1)+up(2*(S-C)))/(pi*lo(2*C))
        dz+=g/(pi*lo(2*C))
        S=C
    es+=g*g*(2+up(2))/pi; dz+=g/pi; res=ed+eb+es
    if not lo(N)>0:raise ValueError('root')
    print(n,L,*[float(v) for v in [up(N)*g,N*ed,N*eb,N*es,N*res,up(N)*dz,a*s*T,up(up(N))]])
    return N,T,h,g,res,dz,a*s

def replay(n, L, Du, asT, Cpois, Gam, Re, Dz, aa, bb):
    N,T,h,g,res,dz,eps=guards(n,L)
    rootN=up(N); a4=up(rootN); gbar=8*n+1
    if not (rootN*g < Gam and N*res < Re and rootN*dz < Dz and eps*T < asT):
        raise ValueError('multinorm',n)
    if not (Q(Du,Du-asT)**2<=Cpois and 10*Du<T and Du>=100):
        raise ValueError('poisson',n)
    J=Q(10,19)*(Du+1)*Cpois*Q(Du+2,Du)
    if not (10*eps*rootN < Q(1,100) and 10*Q(22,7)*rootN/T < Q(1,100) and Q(1,10)/lo(N)<Q(1,100)):
        raise ValueError('wide poisson',n)
    if not (Q(100,99)**2*Q(10001,10000)*Q(100,199)*Q(47,10)<3):
        raise ValueError('wide cap')
    S=3*rootN
    D2=2*Gam**2+10*Re
    if n==25:
        if not (2*Dz+2<=aa and Gam+2<=bb and Re<=8):raise ValueError('power',n)
    else:
        Lh={26:3900,27:7_830_000}[n]
        if not (Lh**2>=Q(Re,2) and 2*Dz+Lh<=aa and Gam+Lh<=bb):
            raise ValueError('power',n)
    if not ((Q(1,2)+Q(2,T))**2*Q(22,7)**2 < 3 and T>100 and Q(51,100)**2 < Q(1,100)*(2*Q(157,50)-Q(51,100))**2):
        raise ValueError('hard-angle guards',n)
    B_H=6*16*2*S*D2
    B_theta=16*Q(26,25)*2*S*D2
    def trace_avg(A):
        return 6*(4*A*20*rootN +6*A**2*2*gbar+4*A**3*6+A**4)
    B_P=up(3*trace_avg(aa+bb))
    B_X=4*up(2*trace_avg(aa+19*bb))
    B_F0=4*rootN; B_PF=B_F0+B_P
    B_term=4*B_H+4*(B_PF+B_F0)*B_P+B_F0*B_X
    B_mass=B_PF**2+B_H
    c=lambda p:(aa+16*bb*p)**p
    B_rad=17*T*(8*c(1)*10*rootN+12*c(2)*gbar+8*c(3)*3+2*c(4)+8*rootN*c(1))
    # Radial inverse difference: resolvent factor 4, extraction L^1 <5.
    frozen = (2*h*B_term + h*4*5*B_rad*4/T)/N**2
    hard_plus=B_H+2*B_P**2
    phase_ward=h*32*(8*B_rad/T+4*hard_plus)/N**2
    if not (Q(7*N+1,4*T)<15):raise ValueError('symmetrized X carrier',n)
    drive=55*h*B_theta/N**2
    phase=phase_ward+T*B_term/N**2+drive
    IPR=J**2*gbar
    if not (41**9>16*1024**4 and 41**(n-9)-2>4):raise ValueError('TRACE-826',n)
    K=2*(41**9-1)
    exact=8*h*(2*(IPR**2+IPR)+2*K*K+4*K*(IPR+1))/N**2
    p=41; z=Q(p-1,p); l0=2*N; l1=2*(N*p+p*p-p); ls=2*N*N-N
    bare=z*(20*(l1-l0)-3936*(ls-l1))/(57600*N**2)
    if not (bare<Q(-1333,10000) and B_mass<17*N):raise ValueError('base',n)
    final=bare+max(frozen,phase)+exact
    print('n',n,'S/sqrtN',float(S/rootN),'D2',D2,'B_H/sqrtN',float(B_H/rootN),
          'B_theta/sqrtN',float(B_theta/rootN),'P/N^1/4',float(B_P/a4),
          'X/N^1/4',float(B_X/a4),'mass/N',float(B_mass/N),'rad/T/sqrtN',float(B_rad/(T*rootN)),
          'frozen',float(frozen),'phase_ward',float(phase_ward),'drive',float(drive),'phase',float(phase),'puncture',float(exact),'final',float(final))
    if n==27 and not bare+frozen+exact<Q(-1313,10000):raise ValueError('frozen n27')
    return frozen,phase,exact,final
out25=replay(25,100,100,1,Q(11,10),1,7,2,6,3)
out26=replay(26,10**6,3200,1030,Q(9,4),1700,3*10**7,1020,6000,5600)
out27=replay(27,10**9,5_300_000,1_730_000,Q(9,4),2_770_000,122_500_000_000_000,1_930_000,11_700_000,10_600_000)
for n,(fr,dr,ex,fi) in [(25,out25),(26,out26),(27,out27)]:
    bounds= [(Q(1,800000),Q(1,10**7),Q(1,10**8),Q(-13333,100000)),
             (Q(1,50000),Q(1,800000),Q(1,10**8),Q(-1333,10000)),
             (Q(1,500),Q(17,1000),Q(1,10**8),Q(-1169,10000))][n-25]
    if not all(v<b for v,b in zip((fr,dr,ex,fi),bounds)): raise ValueError(n,bounds)

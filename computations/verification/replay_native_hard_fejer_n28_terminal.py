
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

from math import factorial
def cubeup(x):
    x=Q(x)
    a=1; b=1
    while b**3*x.denominator < x.numerator*D**3:b*=2
    while b-a>1:
        m=(a+b)//2
        if m**3*x.denominator < x.numerator*D**3:a=m
        else:b=m
    return Q(b,D)
def uppercubic():
    p=41
    def cosm(j):
        v=Q(44*((j+p//2)%p-p//2),7*p)
        return sum((-1)**k*v**(2*k)/factorial(2*k) for k in range(10))
    err=Q(22,7)-Q(157,50)+Q(22,7)**20/factorial(20)
    cap=max(abs(sum(cosm(t**3+c*t) for t in range(p)))+p*err for c in range(p))
    if not cap*cap<4*p:raise ValueError('cubic')
    return cap
cub=uppercubic()
n=28; L=10**13
N,T,h,g,res,dz,eps=guards(n,L)
sqrtN=up(N); cubeN=cubeup(N)
gstar=4_650_000_000; estar=466_000_000_000_000_000_000; dstar=2_980_000_000
if not(sqrtN*g<gstar and N*res<estar and sqrtN*dz<dstar):raise ValueError('multinorm')
Dt=9_000_000_000
if not(eps*T<2_906_000_000 and Q(Dt,Dt-2_906_000_000)**2<Q(9,4) and Dt*10<T and Dt>=100):
    raise ValueError('physical poisson')
if not (Q(9,4)*(1+Q(10,Dt**2))<Q(23,10) and 16*(1-Q(Dt,T))>14 and Q(23,10)*2*(1+Q(2,14))<6):
    raise ValueError('discrete arc sum')
# Crude exact constants for the explicit bare consecutive-band bound.
x=Q(4*41**2,5)
if not (x*Q(41,40)+Q(41,5)*(8*Q(41,40)+8)*Q(41**2,41**2-1)<1600 and
    x*n*(n+1)/2+200*n<1000*n*n and
    Q(41,5)*(8*Q(41,40)+8)*Q(11,10)<150 and 41**2>11**3):
    raise ValueError('orbit constants')
Sbare=1600*Dt+1000*n*n+150*cubeN+1
S=6*Sbare
D2=2*gstar**2+10*estar
BH=6*16*2*S*D2
Btheta=Q(26,25)*16*2*S*D2
if not (Q(7*N+1,4*T)<15):raise ValueError('carrier')
gbar=8*n+1
A=2*dstar+20*gstar+up(40*estar)
C=6*(4*A*20*sqrtN+6*A**2*2*gbar+4*A**3*6+A*A*64*S)
bare=Q(40,41)*(20*(2*(N*41+1640)-2*N)-3936*(2*N*N-N-2*(N*41+1640)))/(57600*N**2)
frozen_shadow=T*(4*BH+4*C)/N**2
# |S| matrix loss here is T*||X||, not full causal Ward op cap.
J=Q(10,19)*(Dt+1)*Q(9,4)*Q(Dt+2,Dt)
Ipr=S
K=2*(41**9-1)
if not (41**9>16*1024**4 and 41**(n-9)-2>4):raise ValueError('puncture')
exact=4*T*(2*(Ipr**2+Ipr)+2*K*K+4*K*(Ipr+1))/N**2
adapt=55*h*Btheta/N**2
print('n28', 'bare cube cap',float(cub), 'S/N^(1/3)',float(S/cubeN),'BH/N',float(BH/N),
      'A',float(A),'C/N',float(C/N),'shadow',float(frozen_shadow),'phase_add',float(adapt), 'ex',float(exact),
      'frozen final',float(bare+frozen_shadow+exact),'adapt final',float(bare+frozen_shadow+adapt+exact))
if not (frozen_shadow<Q(77,10000) and adapt<Q(6,1000) and exact<Q(1,10**8) and
        bare+frozen_shadow+exact<Q(-1256,10000) and bare+frozen_shadow+adapt+exact<Q(-1197,10000)):
    raise ValueError('shadow')

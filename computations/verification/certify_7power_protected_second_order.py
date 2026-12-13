"""Outward interval enclosure of one protected second-Magnus diagonal."""
import mpmath as mp
from native_7power_twirl_curvature import G
iv=mp.iv
iv.dps=35
N=2401
T=1029
d=next(r for r in range(3,N,7) if r*r%N==2)
u=(3+2*d)%N
j=99
def req(b):
    if not b:
        raise ArithmeticError
def rq(q):
    return iv.mpf(q.numerator)/q.denominator
def roots(l,sign):
    return [iv.mpc(iv.cos(sign*iv.pi*(2*x)/l),iv.sin(sign*iv.pi*(2*x)/l)) for x in range(l)]
pN=roots(N,1);pT=roots(T,1)
R={1:[iv.mpc(1,0)]}
def fft(x):
    l=len(x)
    if l==1:return x
    f=3 if l%3==0 else 7
    if l not in R:R[l]=roots(l,-1)
    w=R[l]; m=l//f
    X=[fft(x[i::f]) for i in range(f)]
    return [sum((w[(s*i)%l]*X[i][s%m] for i in range(f)),iv.mpc(0,0)) for s in range(l)]
todo=set(range(N)); orbits=[]
while todo:
    a=min(todo); o=[]; x=a
    while x in todo:
        todo.remove(x);o.append(x);x=x*u%N
    req(x==a)
    orbits.append(o)
units=[o for o in orbits if len(o)==T]
req(len(units)==2 and units[0][0]==1)
m=N//7
w=(pow(u,3,N)-1)//7
log_mod=0
for r in range(1,11):
    t,s=0,r
    while s%7==0:
        t+=1;s//=7
    if r-1-t<3:
        log_mod+=(-1)**(r-1)*7**(r-1-t)*pow(w,r,m)*pow(s,-1,m)
req(log_mod%7!=0 and (25*log_mod)%m==j)
z=[]
for o in units:
    v={x:pT[j*k%T]/iv.sqrt(T) for k,x in enumerate(o)}
    row_data=[iv.mpc(0,0) for _ in range(N)]
    for (a0,b0),(x,y) in G.items():
        a=(a0+d*b0)%N; b=((d*b0-a0)*pow(2*d,-1,N))%N
        coeff=iv.mpc(rq(x),rq(y))
        off=a*pow(2,-1,N)
        for k,value in v.items():
            row=(k-a)%N
            row_data[row]+=coeff*pN[b*(row+off)%N]*value
    z.append(row_data)
diag=[iv.mpf(0),iv.mpf(0)]
off=iv.mpc(0,0)
weights={}
for o in orbits:
    l=len(o); F=[fft([zz[x] for x in o]) for zz in z]; step=T//l
    for b,(f,g) in enumerate(zip(*F)):
        k=(b*step-j)%T
        if not k:continue
        if k not in weights:
            angle=iv.pi*k/T
            weights[k]=iv.cos(angle)/iv.sin(angle)
        diag[0]+=weights[k]*(f.real*f.real+f.imag*f.imag)/l
        diag[1]+=weights[k]*(g.real*g.real+g.imag*g.imag)/l
        off+=weights[k]*iv.mpc(f.real,-f.imag)*g/l
print('intervals for protected primitive j=99:',diag,off)
lo=iv.mpf(-270417)/1000000
hi=iv.mpf(-270416)/1000000
req(diag[0]>lo and diag[0]<hi)
req(diag[1]>iv.mpf(-270258)/1000000 and diag[1]<iv.mpf(-270256)/1000000)
req(off.real*off.real+off.imag*off.imag < (iv.mpf(6)/1000)**2)
print('Gershgorin spectrum enclosure (-0.277,-0.264) passed')

from fractions import Fraction as Q
import decimal as D
import random,json
D.getcontext().prec=90
lam=D.Decimal(3)+D.Decimal(8).sqrt()
rt2=D.Decimal(2).sqrt()
def need(v):
    if not v: raise RuntimeError('failed')
def S(v):return (3*v[0]+4*v[1],2*v[0]+3*v[1])
def St(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def Sti(v):return (3*v[0]-2*v[1],-4*v[0]+3*v[1])
def power(fun,inv,v,n):
    for _ in range(abs(n)): v=(fun if n>=0 else inv)(v)
    return v
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def om(x,y):return x[0]*y[1]-x[1]*y[0]
def apply(A,x):return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def matrix(t):
    x=power(S,None,(1,0),t);y=power(S,None,(0,1),t)
    return ((x[0],y[0]),(x[1],y[1]))
def shift_eye(A,s):return ((A[0][0]+s,A[0][1]),(A[1][0],A[1][1]+s))
def inv(A):
    a,b=A[0];c,d=A[1];det=a*d-b*c
    return ((Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det)))
def phase(A,x):
    n=apply(shift_eye(A,-1),x)
    need(all(v.denominator==1 for v in n))
    return (om(x,n)-n[0]*n[1])/2
r=random.Random(741)
count={'balanced_axes':0,'half_split':0,'cochain_telescopes':0,'endpoint_orbit_disjoint':0}
for _ in range(500):
    k=(r.randrange(-10**10,10**10),r.randrange(-10**10,10**10))
    if k==(0,0):continue
    u=rt2*k[0]+k[1];s=-rt2*k[0]+k[1]
    j=int((abs(u).ln()/lam.ln()).to_integral_value(rounding=D.ROUND_FLOOR))
    h=int((abs(s).ln()/lam.ln()).to_integral_value(rounding=D.ROUND_FLOOR))
    ell=(h-j)//2
    kk=power(St,Sti,k,ell)
    uu=rt2*kk[0]+kk[1];ss=-rt2*kk[0]+kk[1]
    need(abs(uu/ss)<lam**2+1 and abs(ss/uu)<lam**2+1)
    need(k[1]**2-2*k[0]**2==kk[1]**2-2*kk[0]**2)
    count['balanced_axes']+=2
    # exact telescoping of a complex Fourier phase is checked on its rational arguments mod1.
    t=r.randint(1,8);z=apply(inv(shift_eye(matrix(t),-1)),(r.randint(-30,30),r.randint(-30,30)))
    zs=[power(S,None,z,jj) for jj in range(t)]
    base=sorted(sum(a*b for a,b in zip(k,x))%1 for x in zs)
    moved=sorted(sum(a*b for a,b in zip(kk,x))%1 for x in zs)
    need(base==moved);count['cochain_telescopes']+=1
for t in range(1,50):
    A=matrix(t);B=matrix(2*t);M=shift_eye(A,-1);P=shift_eye(A,1)
    for _ in range(20):
        x=apply(inv(M),(r.randint(-100,100),r.randint(-100,100)))
        y=apply(inv(P),(r.randint(-100,100),r.randint(-100,100)))
        need(om(x,apply(shift_eye(B,-1),y)).denominator==1)
        need((phase(B,add(x,y))-phase(B,x)-phase(B,y)).denominator==1)
        need((phase(B,x)-2*phase(A,x)).denominator==1)
        need((phase(B,y)+om(y,apply(P,y))).denominator==1)
        count['half_split']+=4
seen=set()
for l in range(10,100,10):
    v=(int(lam**l),0)
    # Q dual invariant distinguishes this orbit from every prior level.
    qv=v[1]**2-2*v[0]**2;need(qv not in seen);seen.add(qv)
    for j in range(-l+2,l-1):
        k=power(St,Sti,v,j)
        need(k[1]**2-2*k[0]**2==qv)
        count['endpoint_orbit_disjoint']+=1
print(json.dumps(count,sort_keys=True))

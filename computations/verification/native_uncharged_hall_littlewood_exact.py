"""Finite exact diagonal coefficient checks of the Hall--Littlewood resummation."""
from fractions import Fraction as Q
from itertools import product
H=5
def need(test,tag):
    if not test:raise ArithmeticError(tag)
def z():return [Q(0)]*(H+1)
def con(a):
    s=z();s[0]=Q(a);return s
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [x*c for x in a]
def mul(a,b):return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(H+1)]
def inv(a):
    if not a[0]:raise ArithmeticError('invertible constant')
    b=z();b[0]=1/a[0]
    for i in range(1,H+1):b[i]=-sum(a[j]*b[i-j] for j in range(1,i+1))/a[0]
    return b
def spow(a,n):
    b=con(1)
    for _ in range(n):b=mul(b,a)
    return b
def d(a):
    # d^2 - [(1+a)+(1-a)s] d + s = 0, d(0)=1+a
    out=z();h0=1+a;h1=1-a;out[0]=h0
    for i in range(1,H+1):
        out[i]=(h1*out[i-1]-sum(out[j]*out[i-j] for j in range(1,i))-int(i==1))/h0
    return out
def bmul(A,B):
    C={}
    for (i,j),a in A.items():
        for (u,v),b in B.items():
            if i+u<=H and j+v<=H:C[i+u,j+v]=C.get((i+u,j+v),Q(0))+a*b
    return C
def ratio(l,am,ap):
    h0=1+ap;h1=1-ap;D={}
    for i in range(H+1):
        for j in range(H+1):
            D[i,j]=(Q(int(i==0 and j==0))+l*D.get((i-1,j),0)+l*D.get((i,j-1),0)-h1*D.get((i-1,j-1),0))/h0
    return bmul(D,{(0,0):1+am,(1,0):-l,(0,1):-l,(1,1):1-am})
def qcoeff(ls,T):
    # Coefficient in u, each entry a formal s series.
    Qs=[con(1)]+[z() for _ in range(H)]
    for l in ls:
        a=[con(1)]+[scale(add(con(1),scale(T,-1)),l**i) for i in range(1,H+1)]
        Qs=[sumlist([mul(Qs[j],a[i-j]) for j in range(i+1)]) for i in range(H+1)]
    return Qs
def sumlist(xs):
    a=z()
    for x in xs:a=add(a,x)
    return a
count=0
for N in range(1,5):
    for ls in product((-1,1),repeat=N):
        for am,ap in ((Q(-1,20),Q(1,10)),(Q(-1,7),Q(2,9))):
            R={(0,0):Q(1)}
            for l in ls:R=bmul(R,ratio(l,am,ap))
            dm,dp=d(am),d(ap); c=mul(dm,inv(dp));T=inv(c);v=mul([Q(0),Q(1)]+[Q(0)]*(H-1),spow(inv(dp),2))
            Qs=qcoeff(ls,T)
            result=mul(spow(c,N),sumlist([mul(spow(v,m),mul(Qs[m],Qs[m])) for m in range(H+1)]))
            need(result==[R[m,m] for m in range(H+1)],'diagonal resummation')
            count+=1
print('PASS: exact diagonal coefficient tests',count)

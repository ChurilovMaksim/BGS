"""Finite exact determinant/recurrence/volume tests, not asymptotics."""
from fractions import Fraction

def require(cond):
    if not cond:
        raise ArithmeticError("exact cyclic-root algebra failure")

def det(a):
    a=[[Fraction(x) for x in row] for row in a]
    v=Fraction(1)
    for k in range(len(a)):
        i=next((i for i in range(k,len(a)) if a[i][k]),None)
        if i is None:
            return 0
        if i!=k:
            a[k],a[i]=a[i],a[k]
            v=-v
        p=a[k][k]
        v*=p
        for i in range(k+1,len(a)):
            f=a[i][k]/p
            a[i][k]=0
            for j in range(k+1,len(a)):
                a[i][j]-=f*a[k][j]
    return v

u,v=2,6
for m in range(2,31):
    u,v=v,6*v-u
    if m<3:
        continue
    a=[[6*int(i==j)-int((i-j)%m==1)-int((j-i)%m==1)
        for j in range(m)] for i in range(m)]
    require(det(a)==v-2)
cases=0
for N in (3,7,41):
    for den in range(5,16):
        for cnum in range(-2*den,4*den):
            c=Fraction(cnum,den)
            d=Fraction(1,den)
            count=sum(any(abs(Fraction(j,N)-c+4*t)<=d for t in range(-2,3))
                      for j in range(4*N))
            require(count<=2*N*d+2)
            cases+=1
print("exact cyclic determinant recurrence, m=3..30")
print(f"exact lifted circular grid interval tests: {cases}")

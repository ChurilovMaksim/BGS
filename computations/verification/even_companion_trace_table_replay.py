"""Exact signed adjoint-trace enumeration for the twisted bare companion."""
from math import gcd
def pell(n):
    u,v=1,0
    for _ in range(n): u,v=u+2*v,u+v
    return u,v
def table(n,j):
    s=(n&-n).bit_length()-1
    o=n>>s
    if j%2: return 4*gcd(o,pell(j)[0])**2 if s==1 else 0
    v=(j&-j).bit_length()-1
    q=gcd(o,pell(j)[1])**2
    return q*(2**(2*s) if s<=v else 2**(2*s-1) if s==v+2 else 0)
count=0
for n in range(2,97,2):
    mod=2*n
    A,B=1,0
    for j in range(1,65):
        A,B=(3*A+4*B)%mod,(2*A+3*B)%mod
        trace=0
        for a in range(n):
            for b in range(n):
                x,y=((A-1)*a+2*B*b)%mod,(B*a+(A-1)*b)%mod
                if x%n==0 and y%n==0:
                    trace+=(-1)**((a*(y//n)+(b+1)*(x//n))%2)
        if trace!=table(n,j): raise RuntimeError((n,j,trace,table(n,j)))
        count+=1
print(f'{count} exact signed companion traces')

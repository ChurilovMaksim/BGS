"""Independent integer-only checks of TRACE1815 arithmetic (not native dynamics)."""
from random import Random
from math import gcd
p=41
R=((3,4),(2,3)); I=((1,0),(0,1))
r=Random(1815)
def mm(A,B,M):
    return tuple(tuple(sum(A[i][j]*B[j][k] for j in range(2))%M for k in range(2)) for i in range(2))
def power(m,M):
    A=R; B=I
    while m:
        if m%2:B=mm(B,A,M)
        A=mm(A,A,M);m//=2
    return B
def vp(x,n):
    x=abs(x)
    if x==0:return n
    j=0
    while j<n and x%p==0:x//=p;j+=1
    return j
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def sigma(v,w):return v[0]*w[1]-v[1]*w[0]
def plus(v,w):return tuple(a+b for a,b in zip(v,w))
def P(A,a,h):
    u=mv(A,a)
    z=sigma(plus(u,a),h)-sigma(u,a)
    assert z%2==0
    return z//2
def count_phases():
    cases=stabilizer=aliases=0
    for n in range(1,6):
        N=p**n
        clocks=list(range(1,100))+[5*p**j*k for j in range(n+1) for k in (1,2,3,7)]+[r.randrange(1,10**8) for _ in range(150)]
        for m in clocks:
            # modulus 2N retains even-lift parity required for the phase exponent.
            A=power(m,2*N)
            assert A[0][0]%N==A[1][1]%N
            assert A[0][1]%2==0 and A[1][0]%2==0
            # b is the half of the lower-left entry modulo N.
            b=(A[1][0]//2)%N
            s=0 if m%5 else min(n,1+vp(m//5,n))
            assert vp(b,n)==s
            assert gcd(det(add(A,I)),p)==1
            D=sub(A,I)
            assert all(v%p**s==0 for row in D for v in row)
            if s<n:
                C=tuple(tuple(v//p**s for v in row) for row in D)
                assert gcd(det(C),p)==1
            for _ in range(5):
                a=tuple(r.randrange(-2*N,2*N) for i in range(2))
                h=tuple(r.randrange(N) for i in range(2))
                # actual equality modulo N of both quadratic phase formulas.
                half=tuple((x+y)//2 for x,y in zip(mv(A,a),a))
                assert all((x+y)%2==0 for x,y in zip(mv(A,a),a))
                assert (P(A,a,h)-b*(a[0]**2-2*a[1]**2)-sigma(half,h))%N==0
                aa=tuple(p**(n-s)*r.randrange(p**s) for i in range(2))
                assert all(x%N==0 for x in mv(D,aa))
                assert (P(A,aa,h)-sigma(aa,h))%N==0
                stabilizer+=1
                even=tuple(x+N*(x%2) for x in h)
                # J swap/sign alias, W_{J even} = (-1)^(h1*h2) W_{J h}
                v=(-h[1],h[0]); w=(-even[1],even[0])
                q=tuple((b-a)//N for a,b in zip(v,w))
                assert (v[0]*q[1]+v[1]*q[0]+N*q[0]*q[1]-h[0]*h[1])%2==0
                aliases+=1
            cases+=1
    return cases,stabilizer,aliases
m,st,al=count_phases()
bounds=0
for n in range(1,101):
    for s in range(n+1):
        for t in range(0,101):
            u=min(n,s+t)
            assert u-2*max(s-t,0)<=2*t
            assert u-max(s-t,0)<=2*t
            bounds+=2
print('PASS native clock arithmetic',m,'stabilizer phase reductions',st,'alias signs',al,'scalar/charged coset exponent inequalities',bounds)

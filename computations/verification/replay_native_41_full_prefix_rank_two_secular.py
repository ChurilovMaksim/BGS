"""Independent modular replay of bare shift/rank-two kick and sewn Newton words."""
from math import gcd
q=65537
I=256
def chk(x,msg):
    if not x: raise ArithmeticError(msg)
chk(I*I%q==q-1,'sqrt(-1)')
def inv(a): return pow(a,-1,q)
def times(A,B):
    return [[sum(x*y for x,y in zip(row,col))%q for col in zip(*B)] for row in A]
def trpow(A,n):
    r=len(A)
    B=[[int(i==j) for j in range(r)] for i in range(r)]
    while n:
        if n&1:B=times(B,A)
        A=times(A,A);n//=2
    return sum(B[i][i] for i in range(r))%q
def leg(n,x):
    if not n:return 1
    a,b=1,x
    for j in range(1,n):a,b=b,((2*j+1)*x*b-j*a)*inv(j+1)%q
    return b
from math import factorial
# For speed-factor formulas over F_q. All active factorial arguments are under q.
L=1100
fact=[1]
for a in range(1,L):fact.append(fact[-1]*a%q)
ifi=[inv(x) for x in fact]
def series_coeff(P,d,m,s,w):
    A=I*s*inv(w)%q;B=I*s*w%q
    poly={}
    for c in range(m//P+1):
        for a in range((m-c*P)//d+1):
            rem=m-c*P-d*a
            b,rr=divmod(rem,P-d)
            if rr or not a+b+c:continue
            ell,rr=divmod(a-b,P)
            chk(rr==0,'rare closure integer imbalance')
            term=(m*inv(P)*fact[a+b+c-1]*ifi[a]*ifi[b]*ifi[c]
                  *pow(A,a,q)*pow(B,b,q))%q
            poly[ell]=(poly.get(ell,0)+term)%q
    return poly
ct=0
for P in (3,5,7,9,13,17):
    for d in range(1,P):
        if gcd(d,P)!=1:continue
        for ss,cc in ((0,1),(4*inv(5)%q,3*inv(5)%q),(1,0)):
            chk((ss*ss+cc*cc)%q==1,'kick circle')
            for w in (1,19,367):
                K=[[int(i==j) for j in range(P)] for i in range(P)]
                K[0][0]=K[d][d]=cc
                K[0][d]=I*ss*inv(w)%q
                K[d][0]=I*ss*w%q
                U=[[K[i][(j+1)%P] for j in range(P)] for i in range(P)]
                for M in (1,2,3,7,12):
                    m=P*M
                    b=series_coeff(P,d,m,ss,w)
                    chk(trpow(U,m)==P*sum(b.values())%q,'literal matrix-to-words identity')
                    t=(1-2*ss*ss)%q
                    chk(b.get(0,0)==(leg(M,t)+leg(M-1,t))*inv(2)%q,'balanced Legendre')
                    ct+=1
print('independent exact sparse-matrix/Newton/Legendre comparisons',ct)

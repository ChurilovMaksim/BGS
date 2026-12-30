import itertools
from fractions import Fraction as F

def det(X):
    n=len(X); A=[list(row) for row in X]; d=F(1)
    for i in range(n):
        piv=next((j for j in range(i,n) if A[j][i]),None)
        if piv is None:return F(0)
        if piv!=i:A[i],A[piv]=A[piv],A[i];d=-d
        q=A[i][i];d*=q
        for j in range(i+1,n):
            c=A[j][i]/q
            for k in range(i+1,n):A[j][k]-=c*A[i][k]
    return d

def ph(A,C,j): return C/A*(j==0)+(A-C)*(1-A*C)/(A*(1-A*A))*A**abs(j)
checks=0
for N in range(2,9):
 for A,C in [(F(2,5),F(4,5)),(F(1,2),F(2,3)),(F(5,6),F(3,5)),(F(2,3),F(2,3))]:
  G=[[ph(A,C,i-j) for j in range(N)] for i in range(N)]
  I=1+(A-C)**2*(1-C**(2*N))/((1-A*A)*(1-C*C))
  if det(G)!=I: raise ArithmeticError((N,A,C,"identity"))
  for a,b in itertools.combinations(range(N),2):
   for M in range(1,3*N+1):
    u=a+M; v=b-M; n=M-(b-a)
    if u<N or v>=0:continue
    H=[q.copy() for q in G]; H[a]=[ph(A,C,u-j) for j in range(N)];H[b]=[ph(A,C,v-j) for j in range(N)]
    factor=(C/A)**N*(A-C)**2*(1-A*C)**2/(A*C*(1-A*A)*(1-C*C))
    z=factor*((A*C)**M*(A/C)**n-(A/C)**M*(A*C)**n)
    if det(H)!=z: raise ArithmeticError((N,A,C,a,b,M,det(H),z))
    checks+=1
print('independent exact identity and signed two-hole tests:',checks)

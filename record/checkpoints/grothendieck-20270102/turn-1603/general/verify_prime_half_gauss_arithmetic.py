import json
def matmul(A,B,m=None):
    C=tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return C if m is None else tuple(tuple(x%m for x in row) for row in C)
I=((1,0),(0,1)); S=((3,4),(2,3))
def powm(A,n,m):
    r=I
    while n:
        if n%2:r=matmul(r,A,m)
        A=matmul(A,A,m);n//=2
    return r
def need(v):
    if not v:raise RuntimeError('failed')
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def val(n):
    v=0
    while n%41==0: v+=1;n//=41
    return v
cnt=0
for t in range(1,500):
    A=powm(S,t,41**6)
    minus=tuple(tuple(A[i][j]-I[i][j] for j in range(2))for i in range(2))
    plus=tuple(tuple(A[i][j]+I[i][j] for j in range(2))for i in range(2))
    need(det(plus)%41!=0)
    if t%5:need(det(minus)%41!=0)
    else:
        p=41**(1+val(t))
        need(all(v%p==0 for row in minus for v in row))
        C=tuple(tuple(v//p for v in row) for row in minus)
        need(det(C)%41!=0)
    cnt+=1
print(json.dumps({'prime_half_radical':cnt}))

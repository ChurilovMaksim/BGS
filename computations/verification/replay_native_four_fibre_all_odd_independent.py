"""Independent exact small-width certificate.  Python standard library only.
Integer arithmetic; no float, pretabulated roots, or guessed eigenvalue brackets.
The two maxima use rounded Jacobi matrices. The two minima use only a row
bound and a one-site test. The omitted 9*E term below pays all rounding.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import factorial
from hashlib import sha256
S=10**24
E=10**9  # scaled by S, i.e. 10^-15 per entry
def atan_inv(n,L):
    return sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(L))
# Machin formula with alternating remainders.
assert (F(16,49*5**49)+F(4,15*239**15))*S<1
PI=(16*atan_inv(5,24)-4*atan_inv(239,7))*S//1
assert 3**51*S<factorial(51)
def roots(N):
    u=2*PI//N
    assert 0<u<3*S
    # floor-rounded Taylor recurrence, degree 50.
    v=S
    x=y=0
    for j in range(51):
        t=(-1)**(j//2)*v
        if j%2: y+=t
        else: x+=t
        v=v*u//(S*(j+1))
    X=[S];Y=[0]
    for j in range(1,N):
        a,b=X[-1],Y[-1]
        X.append((a*x-b*y)//S)
        Y.append((a*y+b*x)//S)
    return X,Y
def path(N,a,X,Y):
    e=(-1)**a
    # path starts at h=(N+1)//2, successive raw bond indices 1,...,N-1
    R=[(S-e*X[7*j%N])*(S+e*X[j])//S for j in range(N)]
    D=[e*X[7*j%N]+R[j]*(10*S+e*Y[j])//(100*S)-S//10 for j in range(N)]
    h=(N+1)//2
    D=D[h:]+D[:h]
    B=[0]+[r//200 for r in R[1:]]
    return D,B
pivots=0
def maxbracket(D,B):
    global pivots
    B2=[v*v for v in B]
    def definite(t):
        global pivots
        lo=hi=1  # preceding first off-diagonal vanishes exactly
        for d,r in zip(D,B2):
            lo,hi=t-d+((-r)//lo),t-d-r//hi
            pivots+=1
            if hi<=0: return False
            assert lo>0
        return True
    L,U=-2*S,2*S
    assert not definite(L) and definite(U)
    for _ in range(22):
        t=(L+U)//2
        if definite(t): U=t
        else: L=t
    return L,U

def run():
    global pivots
    pivots=0
    records=[]
    digest=sha256()
    for N in range(3,1040,2):
        X,Y=roots(N)
        D0,B0=path(N,0,X,Y)
        D1,B1=path(N,1,X,Y)
        low0=min(d-abs(l)-abs(r) for d,l,r in zip(D0,B0,B0[1:]+[0]))
        upper0=maxbracket(D0,B0)[1]
        lower1=maxbracket(D1,B1)[0]
        gain=N*N*(lower1-upper0+low0+11*S//10-9*E)
        assert gain>S
        records.append((gain,N))
        digest.update(('%d %d %d %d %d\n'%(N,low0,upper0,lower1,gain)).encode())
    print('dimensions:',len(records),'pivots:',pivots)
    print('minimum (scaled numerator, N):',min(records),'denominator:',S)
    print('certificate SHA256:',digest.hexdigest())

if __name__=="__main__":
    run()

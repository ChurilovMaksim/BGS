"""Finite exact rational replays of noncommuting block Krylov-opening identities.

Synthetic rational orthogonal instances only; no native asymptotic evidence.
Tests block Gram, triangular compression, Jacobi minor, Laurent division,
and two sided matrix factoring. Explicit exceptions remain active under -OO.
"""
import sympy as sp

Q=sp.Rational
def ck(t,msg):
    if not t:
        raise ArithmeticError(msg)
def eq(A,B):
    return all(sp.simplify(x)==0 for x in A-B)
def orth(n,i,j,c,s):
    A=sp.eye(n)
    A[i,i]=A[j,j]=c
    A[i,j]=s
    A[j,i]=-s
    return A
def proj(X):
    return X*(X.T*X).inv()*X.T

count=0
for n,r,k in [(5,1,3),(7,2,2),(8,2,3),(9,2,4)]:
    W=sp.zeros(n)
    for i in range(n):
        W[(i+r)%n,i]=1
    # Rational rotations destroy exact shift and generally noncommute.
    W=orth(n,0,n-1,Q(12,13),Q(5,13))*W
    W=orth(n,1,n-2,Q(24,25),Q(7,25))*W
    J=sp.eye(n)[:,:r]
    ck(eq(W.T*W,sp.eye(n)),'orthogonality')
    blocks=[W**i*J for i in range(k)]
    X=sp.Matrix.hstack(*blocks[:-1])
    Z=sp.Matrix.hstack(*blocks)
    G=X.T*X
    c=G.inv()*X.T*blocks[-1]
    Y=blocks[-1]-X*c
    H=Y.T*Y
    ck(eq(X.T*Y,sp.zeros(X.cols,r)),'orthogonal residual')
    P=proj(J);PX=proj(X);PY=proj(Y);PZ=proj(Z)
    ck(eq(PX+PY,PZ),'exact split')
    QJ=sp.eye(n)-P;QY=sp.eye(n)-PY;QZ=sp.eye(n)-PZ
    E=QZ*W*QZ;D=PX*W*PX
    ck(eq(QZ*W*PX,sp.zeros(n)),'upper triangular block')
    L=k-1
    C=[-c[i*r:(i+1)*r,:] for i in range(L)]+[sp.eye(r)]
    for z in [Q(1,5),Q(-2,7),Q(3,5)]:
        R=(sp.eye(n)-z*W).inv()
        GJ=J.T*R*J
        GY=Y.T*R*Y
        # unnormalized Y used: normalize determinant by det(H).
        ck(sp.simplify((sp.eye(n)-z*QY*W*QY).det()-(sp.eye(n)-z*W).det()*GY.det()/H.det())==0,'block Jacobi')
        ck(sp.simplify((sp.eye(n)-z*QJ*W*QJ).det()-(sp.eye(n)-z*W).det()*GJ.det())==0,'coordinate Jacobi')
        ck(sp.simplify((sp.eye(n)-z*QY*W*QY).det()-(sp.eye(n)-z*D).det()*(sp.eye(n)-z*E).det())==0,'triangular exact determinant')
        left=sp.zeros(r);right=sp.zeros(r)
        for i in range(k):
            left+=z**i*C[i].T
            right+=z**(-i)*C[i]
        rem=sp.zeros(r)
        for i in range(k):
            for j in range(k):
                ell=j-i
                if ell>0:
                    quotient=-sum((z**(t-ell)*J.T*W**t*J for t in range(ell)),sp.zeros(r))
                elif ell<0:
                    q=-ell
                    quotient=sum((z**t*J.T*W**(t-q)*J for t in range(q)),sp.zeros(r))
                else:
                    quotient=sp.zeros(r)
                ck(eq(J.T*W**ell*R*J,z**(-ell)*GJ+quotient),'Laurent division')
                rem+=C[i].T*quotient*C[j]
                count+=1
        ck(eq(GY,left*GJ*right+rem),'noncommuting sandwich')
        if left.det()!=0 and right.det()!=0:
            corr=left.inv()*rem*right.inv()
            ck(eq(GY,left*(GJ+corr)*right),'exact ordered factoring')
            ck(sp.simplify(GY.det()/GJ.det()-left.det()*right.det()*(sp.eye(r)+GJ.inv()*corr).det())==0,'ordered determinant ratio')
        # Companion determinant, in the unnormalized block power basis.
        companion=sp.zeros(r*L)
        for j in range(L-1):
            companion[(j+1)*r:(j+2)*r,j*r:(j+1)*r]=sp.eye(r)
        companion[:,(L-1)*r:L*r]=c
        pencil=z**(-L)*sp.eye(r)
        for i in range(L):
            pencil-=z**(-i)*c[i*r:(i+1)*r,:]
        ck(sp.simplify((sp.eye(r*L)-z*companion).det()-z**(r*L)*pencil.det())==0,'block companion pencil')
        ck(sp.simplify((sp.eye(n)-z*D).det()-(sp.eye(r*L)-z*companion).det())==0,'compressed companion')
print('PASS: exact noncommuting block Krylov-opening identities',count,'Laurent matrix replays')

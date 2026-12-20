"""Exact rational control of the literal quarter-chart Hessians and composition."""
from fractions import Fraction as F

R={0:4, **{n:2 for n in (-1,1)}, **{n:-1 for n in (-8,-6,6,8)}, **{n:-2 for n in (-7,7)}}
G = { (0,0):(0,0) }
for k in range(-9,10):
    r = R.get(k,0)
    G[k,0]=(2000*(abs(k)==7)+100*r-400*(k==0),5*(R.get(k+1,0)-R.get(k-1,0)))
    for l in (-1,1):
        sign = -1 if k%2 else 1
        G[k,l]=(-3*sign*r,-4*l*sign*r)

def hessian(q,p):
    '''Units (2pi)^2, quarter coordinates (q,p), ordinary midpoint symbol.'''
    z=(((1,0),(0,1),(-1,0),(0,-1)))
    matrix=[]
    for i in range(2):
        row=[]
        for j in range(2):
            a=b=0
            for (k,l),(u,v) in G.items():
                x,y=z[(k*q+l*p)%4]
                t=-(k,l)[i]*(k,l)[j]
                a+=t*(u*x-v*y)
                b+=t*(u*y+v*x)
            if b:
                raise ValueError('hessian reality')
            row.append(F(a,4000))
        matrix.append(tuple(row))
    return tuple(matrix)

def sub(A,B):
    return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))

def scale(A,t):
    return tuple(tuple(t*x for x in a) for a in A)

def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*B)) for a in A)

def inv(A):
    a,b=A[0];c,d=A[1];t=det(A)
    return ((F(d,t),F(-b,t)),(F(-c,t),F(a,t)))

def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

def tr(A):
    return A[0][0]+A[1][1]

def main():
    A=((3,2),(4,3)); At=tuple(zip(*A)); L=((3,-4),(-2,3))
    M1=scale(sub(hessian(1,1),hessian(1,0)),500)
    M2=scale(sub(hessian(3,1),hessian(3,2)),500)
    expected=(((98,-8),(-8,-7)),((14,-56),(-56,-1)))
    if (M1,M2)!=expected or (det(M1),det(M2))!=(-750,-3150):
        raise ValueError((M1,M2))
    P12=sub(mul(M2,L),scale(mul(A,M1),-1))
    if P12!=((432,-262),(202,168)) or det(P12)!=125500:
        raise ValueError(P12)
    C=scale(sub(scale(inv(M1),-1),mul(mul(At,inv(M2)),A)),15750)
    if C!=((7648,5738),(5738,6028)) or det(C)!=13177500:
        raise ValueError(C)
    if C[0][0]<=0 or det(C)<=0 or det(C)/tr(C)<=4*63*F(22,7):
        raise ValueError('positive Hessian lower bound')
    H0=scale(C,F(1,15750))
    if det(H0)!=det(P12)/(det(M1)*det(M2)):
        raise ValueError('composition determinant identity')
    if tr(C)/(63*F(3,1))>=80 or 80*F(1,50)**2!=F(4,125):
        raise ValueError('positive phase sector on annulus')
    print('exact native quarter-chart Hessians: determinants -750,-3150,125500')
    print('exact intermediate Hessian numerator determinant: 13177500')
    print('exact positive-definite lower bound and determinant transport: PASS')
    print('exact limiting Planck annulus phase-sector guard: PASS')

if __name__=='__main__':
    main()

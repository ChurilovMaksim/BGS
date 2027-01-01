import json, random
from fractions import Fraction as F

def require(c, label):
    if not c: raise RuntimeError(label)

def w(N,m):
    return 16*max(F(0),1-4*abs(F(m,N)-F(3,2)))**2

def K(N,p,a,b):
    D=a*b*w(N,p) if a+b<=N else 0
    R=(N-a)*(N-b)*w(N,p+N-a-b) if a+b<N else 0
    return D+R

def k(N,p,a,b):return K(N,p,a,b)-K(N,p,a+1,b)-K(N,p,a,b+1)+K(N,p,a+1,b+1)

rng=random.Random(58231)
raw=0; even=0; odd=0; bulk=0; maxnorm=F(0); eq=[]
for N in (21,31,41,61,81,101,151):
    for _ in range(40):
        p=rng.randint((5*N)//4+1,(7*N)//4)
        A=rng.randint(0,N);B=rng.randint(0,N-A)
        if _%10==0:B=N-A
        tot=K(N,p,A,B)
        g=max(0,(7*N)//4-p)
        for q in range(1,g+2):
            for j in range(0,g+2-q):
                a=A+j;b=B+j;q0=p+q+j
                v=k(N,q0,a,b);tot+=v;raw+=1
                L=a+b;x=N-a;y=N-b;m=q0+N-L
                if L<=N-3:
                    r=w(N,q0)+x*y*(w(N,m)-2*w(N,m-1)+w(N,m-2))+(x+y)*(w(N,m-1)-w(N,m-2))+w(N,m-2)
                    require(v==r,'bulk exact');bulk+=1
                elif L==N-2:
                    v2=k(N,q0+1,a+1,b+1)
                    m0=q0+1
                    r=w(N,m0-1)+w(N,m0)+x*y*(w(N,m0+1)-w(N,m0))
                    require(v+v2==r,'even seam adjacent j');even+=1
                elif L==N-1:
                    r=w(N,q0)+(a*b+N)*(w(N,q0+1)-w(N,q0))
                    require(v==r,'odd seam');odd+=1
                elif L==N:
                    require(v==a*b*w(N,q0),'equality seam')
                else:require(v==0,'above seam')
        norm=abs(tot)/N**3;maxnorm=max(maxnorm,norm)
        require(norm<100,'coarse O(N) normalized bound')
    p=(127*N)//100;A=N//2;B=N-A;g=(7*N)//4-p
    z=K(N,p,A,B)+sum(k(N,p+q,A,B) for q in range(1,g+1))
    eq.append(float(z/N**3))
require(eq[-1]>.1,'adverse unpaired equality order N')
# Exact unit rational complex cone rotations and mixing, growing R^{2k} scale.
for _ in range(700):
    kk=rng.randint(2,8);R=rng.randint(2,7);D=R**(2*kk)
    t=rng.randint(1,20);u=rng.randint(1,20);zr=F(t*t-u*u,t*t+u*u);zi=F(2*t*u,t*t+u*u)
    A,B,C,E=[F(rng.randint(10,30),10)*D for _ in range(4)]
    kap=F(1,2)*D;den=A*E+B*C
    l=kap*E/den;m=kap*B/den
    # rotate columns by unit ζ, one positive and one negative imaginary side
    x1=zr*A-zi*B;y1=zi*A+zr*B
    x2=zr*C+zi*E;y2=zi*C-zr*E
    require(l*x1+m*x2==kap*zr and l*y1+m*y2==kap*zi,'complex direction exact')
    require(0<=l<=1 and 0<=m<=1,'positive cone capacity')
print(json.dumps({'status':'PASS','raw_corner_cases':raw,'bulk_cases':bulk,'paired_even_cases':even,'odd_seam_cases':odd,'max_scaled_bound':float(maxnorm),'adverse_unpaired_equality_scaled':eq[-1],'complex_cone_cases':700},sort_keys=True))

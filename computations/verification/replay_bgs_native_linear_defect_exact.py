"""Finite exact checks of two-step scalar Schur logarithm factorization."""
from fractions import Fraction as F
from itertools import product

def det3(m):
    a,b,c=m
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])

def run_feedback():
    checks=0
    for v,z,u in product([(1,2,3),(3,2,1),(3,-1,2),(0,1,1),(2,0,-1)],
                         [F(0),F(1,2),F(-2,3),F(5,6),F(9,10)],
                         [F(0),F(1,3),F(-1,2),F(2,3)]):
        n=sum(x*x for x in v)
        Y=tuple(tuple(int(i==j)-F(2*v[i]*v[j],n) for j in range(3)) for i in range(3))
        g=1/(1-z*Y[1][1])
        psi=z*Y[2][2]+z*z*Y[2][1]*g*Y[1][2]
        s0=1-z*Y[0][0]-z*z*Y[0][1]*g*Y[1][0]
        c_eff=Y[2][0]+z*Y[2][1]*g*Y[1][0]
        b_eff=Y[0][2]+z*Y[0][1]*g*Y[1][2]
        psi_plus=psi+z*z*c_eff*b_eff/s0
        X=tuple(tuple((u if i==2 else 1)*Y[i][j] for j in range(3)) for i in range(3))
        d=det3(tuple(tuple(int(i==j)-z*X[i][j] for j in range(3)) for i in range(3)))
        de=(1-z*X[1][1])*(1-z*X[2][2])-z*z*X[1][2]*X[2][1]
        if d!=s0*(1-u*psi_plus)/g or de!=(1-u*psi)/g:
            raise ArithmeticError("scalar ratio factorization")
        if abs(psi)>1 or abs(psi_plus)>1:
            raise ArithmeticError("unitary feedback contraction")
        if 2*de<d: raise ArithmeticError("Cayley half-plane")
        checks+=3
    print(f"{checks} exact scalar factor, feedback and half-plane identities")
    print("Finite toy controls only; no native spectral computation.")

def need(ok,name):
    if not ok:
        raise ArithmeticError(name)


def branch():
    tests=0
    for Q in ((0,3,5),(1,3,6)):
        s4={ (5*(j-3)+i-2)%35 for j in Q for i in range(4)}
        for a,s,t in product(range(35),repeat=3):
            p={ (x+s)%35 for x in s4}
            q={ (x+t)%35 for x in s4}
            need(sum((6*x+a)%35 in q for x in p)>=3, "third-return residue count")
            tests+=1
    det=F(3,2)**2-F(1,4)**2
    need(det==F(35,16) and F(1,64)/det==F(1,140),"third-return amplitude normalization")
    need(1-F(4,7)*(1+F(1,3)+F(3,35))==F(139,735)<F(1,5), "joint row budget")
    return tests+2


def overlap():
    tests=0
    for q in range(2,5):
        n=2*q
        masks=range(1<<n)
        counts=[m.bit_count() for m in masks]
        for a,b in product(masks,repeat=2):
            if counts[a]+counts[b]>n:
                common=a&b
                union=a|b
                rot=((common<<1)&((1<<n)-1))|(common>>(n-1))
                need(bool(rot&union),"triple-pair interface")
            tests+=1
    return tests



def test_two_schur():
    kap,k2=F(473,2500),F(893,1250)
    eta=(k2+2*kap**2)/(1-kap**2)
    nu=2*(1-kap)/((1+kap)*(1+eta))
    need(eta<1 and nu>F(3,4) and nu/(1+nu)>F(3,7),
         "strict three-sevenths Schur prefix cutoff")
    inner_counts=0
    for Q in ((0,3,5),(1,3,6)):
        inner={(5*(j-3)+i-2)%35 for j in Q for i in range(4)}
        outer={(5*(j-3)+i-3)%35 for j in Q for i in range(6)}
        for U,V in ((inner,outer),(outer,inner)):
            counts=[sum((6*r+a)%35 in V for r in U) for a in range(35)]
            need(max(counts)==7,"mixed P,Q return residue bound")
            inner_counts+=len(counts)
    kap,k2=F(19,100),F(69,125)
    eta=(k2+2*kap**2)/(1-kap**2)
    nu=2*(1-kap)/((1+kap)*(1+eta))
    need(eta==F(6242,9639) and nu==F(1561518,1889839)
         and nu>F(9,11) and nu/(1+nu)>F(9,20),
         "strict nine-twentieths Schur cutoff")
    return 7+inner_counts


def classify(M,r,margin):
    def dist(x):
        y=x%(14*M)
        return min(y,14*M-y)
    d=min(dist(14*r-2*(j-3)*M) for j in (0,3,5))
    return (-1 if d<M-margin else 1 if d>M+margin else 0)


def masks(M,m,c):
    out=[]
    residues=[m*r%M for r in range(M)]
    for shift in range(M):
        q=p=0
        for r,v in enumerate(residues):
            t=c[(v+shift)%M]
            if t<0: q|=1<<r
            if t>0: p|=1<<r
        out.append((q,p))
    return out


def cert(M):
    margin=14 if M==204 else 8
    c=[classify(M,r,margin) for r in range(M)]
    q1,p1=masks(M,1,c)[0]
    A=masks(M,6,c); H=masks(M,35,c)
    K=masks(M,204,c) if M==1189 else None
    d0=d1=M
    if M==204:
        for q2,p2 in A:
            for q3,p3 in H:
                d0=min(d0,(q1&q2&q3).bit_count())
                d1=min(d1,(p1&q2&q3).bit_count()+(q1&p2&q3).bit_count()+(q1&q2&p3).bit_count())
    else:
        for a,(q2,p2) in enumerate(A):
            for b in range(-4,5):
                q3,p3=H[(6*a+b)%M]
                for cc in range(max(-21,6*b-4),min(21,6*b+4)+1):
                    q4,p4=K[(35*a+cc)%M]
                    d0=min(d0,(q1&q2&q3&q4).bit_count())
                    d1=min(d1,(p1&q2&q3&q4).bit_count()+(q1&p2&q3&q4).bit_count()
                            +(q1&q2&p3&q4).bit_count()+(q1&q2&q3&p4).bit_count())
    return d0,d1


def run_four_five():
    c4=cert(204);c5=cert(1189)
    if c4!=(6,37) or c5!=(22,187):
        raise ArithmeticError(("residue lower controls",c4,c5))
    p=F(4,7)
    a=1-p*(1+F(1,3)+F(3,35)+F(6,204)+F(22,1189))
    b=F(27,49)-p*(F(37,204)+F(187,1189))
    k,k2=F(81,500),F(179,500)
    t=(k2+2*k*k)/(1-k*k)
    nu=2*(1-k)/((1+k)*(1+t))
    if not (a<k and b<k2 and nu>1):
        raise ArithmeticError("strict half-fraction Schur bound")
    print(f"Exact length-four/five residue minima: {c4}, {c5}; scalar derivative > 1")
    print("Finite arithmetic only; no native spectral computation.")



if __name__=="__main__":
    run_feedback()
    print(f"{branch()} exact shifted residue, amplitude and row-budget controls")
    print(f"{overlap()} exact finite cyclic replica mask controls")
    print(f"{test_two_schur()} exact scalar-Schur threshold inequalities")
    run_four_five()
    print("Finite arithmetic only; no native spectral computation.")

"""Finite 180-digit check of the actual J2/J3/J8 interaction products and P_f.
Uses literal tau, short explicit profile truncation, and no asymptotic inference.
"""
from functools import lru_cache
from itertools import product
import mpmath as mp
mp.mp.dps = 180
tau=mp.mpf('1e-80')
tiny=mp.mpf('1e-170')
lam=3+2*mp.sqrt(2)
T=mp.matrix([[3,2],[4,3]])
Pu=(T-mp.eye(2)/lam)/(lam-1/lam)
Ps=mp.eye(2)-Pu
zero=(0,0)
def check(b, task):
    if not b:
        raise ArithmeticError(task)
def e(t): return mp.exp(2*mp.pi*mp.j*t)
def od(a,b): return a[0]*b[1]-a[1]*b[0]
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def cv(a,mat): return tuple(mat*mp.matrix(a))
def norm(x): return mp.norm(x)
@lru_cache(maxsize=None)
def weyl(n,v):
    x,y=v
    M=mp.matrix(n)
    for j in range(n):
        M[j,(j+y)%n]=e(mp.mpf(x)*(2*j+y)/(2*n))
    return M

def fcoeff(v):
    return {zero:mp.mpf(1)/2,(1,0):mp.mpf(1)/8,(-1,0):mp.mpf(1)/8,
            (0,1):mp.mpf(1)/16,(0,-1):mp.mpf(1)/16}.get(v,0)

def run(n, cutoff):
    I=mp.eye(n)
    r={0:mp.mpf(1),1:mp.mpf(1)/2,-1:mp.mpf(1)/2,
       7:-mp.mpf(1)/2,-7:-mp.mpf(1)/2,6:-mp.mpf(1)/4,-6:-mp.mpf(1)/4,
       8:-mp.mpf(1)/4,-8:-mp.mpf(1)/4}
    terms=[]
    for k,p in product(range(-9,10),(-1,0,1)):
        if p==0:
            c=(mp.mpf(1)/2 if abs(k)==7 else 0)+r.get(k,0)/10-(mp.mpf(1)/10 if k==0 else 0)
            c+=mp.j*(r.get(k+1,0)-r.get(k-1,0))/200
        else:
            c=(-3-4*mp.j*p)/1000 * r.get(k,0)*((-1)**k)
        if c: terms.append(((k,p),c,weyl(n,(k,p))))
    def kick(xi):
        G=sum((c*e((xi[1]*v[0]-xi[0]*v[1])/n)*W for v,c,W in terms),mp.matrix(n))
        check(norm(G-G.H)<tiny, "Hermitian translated midpoint symbol")
        A=mp.j*n*tau*G
        # The omitted true matrix exponential tail at these finite N is <1e-229.
        return I+A+A*A/2
    K=kick(zero)
    M=mp.matrix(n)
    for j,k in product(range(n),repeat=2):
        a=(-pow(8,-1,n)*(3*j*j-2*j*k+3*k*k))%n
        M[j,k]=e(mp.mpf(a)/n)/mp.sqrt(n)
    check(norm(M.H*M-I)<tiny, "bare unitary")
    for v in [(1,0),(0,1),(1,-1)]:
        tv=(3*v[0]+2*v[1],4*v[0]+3*v[1])
        check(norm(M*weyl(n,v)*M.H-weyl(n,tv))<tiny, "ordinary Weyl covariance")
    U=K*M
    power=[I]
    for _ in range(cutoff): power.append(power[-1]*U)
    def U_pow(t):
        return power[t] if t>=0 else power[-t].H
    @lru_cache(maxsize=None)
    def calc(b):
        d=(-b[0],-b[1])
        pu=cv(d,Pu)
        ps=cv(d,Ps)
        phase=od(tuple(-y for y in ps),pu)/(2*n)
        D=I
        for t in range(-cutoff,cutoff+1):
            xi=tuple(lam**t*y for y in pu) if t<=0 else tuple(-lam**(-t)*y for y in ps)
            X=kick(xi)*K.H
            if t==0: X=weyl(n,b)*X
            D=U_pow(-t)*X*U_pow(t)*D
        check(norm(D.H*D-I)<tiny, "unitary truncated interaction")
        return e(phase)*D,phase
    pairs=[((1,0),(0,1)),((1,-1),(0,1)),((0,1),(1,-1)),((1,0),(-1,0))]
    diffs=[]
    for b,c in pairs:
        B,pb=calc(b); C,pc=calc(c); D,pd=calc(add(b,c))
        phase=pb+pc-pd-mp.mpf(od(b,c))/(2*n)
        err=norm(B*C-e(phase)*D)/tau
        check(err<1e3, "literal holonomy near-product after known seam")
        diffs.append(err)
    q=tuple(product(range(2),repeat=2))
    P=sum((fcoeff(sub(c,b))*calc(b)[0].H*calc(c)[0] for b,c in product(q,repeat=2)
           if fcoeff(sub(c,b))),mp.matrix(n))/len(q)
    U_fejer=sum((fcoeff(v)*mp.mpf('0.5')*calc(v)[0]
                 for v in [(1,0),(-1,0),(0,1),(0,-1)]),mp.matrix(n))+I/2
    eig=mp.eighe(P,eigvals_only=True)
    check(norm(P-P.H)<tiny and min(eig)>mp.mpf(1)/8-tiny and max(eig)<mp.mpf(7)/8+tiny,
          "positive normalized packet with scalar range")
    check(norm(P-U_fejer)<mp.mpf('0.2'),"Fejer seam comparison")
    A,_=calc((1,0)); B,_=calc((0,1))
    comm=A*B*A.H*B.H
    C=comm-I
    nudge=e(mp.mpf(1)/n)*comm-I
    # nudge is O(tau); cubic log remainder is below 1e-228 here.
    log_comm=sum((nudge-nudge*nudge/2)[j,j] for j in range(n))-2*mp.pi*mp.j
    check(norm(nudge)<1000*tau and abs(log_comm+2*mp.pi*mp.j)<tiny,
          "Bott sign and finite principal trace")
    current=P*C
    residual=abs(sum(current[j,j]-C[j,j]/2 for j in range(n)))
    check(residual<1000*tau, "finite Haar current pairing residual for f")
    print(n,cutoff,"rescaled defect",mp.nstr(max(diffs),13),
          "P spectrum",mp.nstr(min(eig),12),mp.nstr(max(eig),12),
          "Fejer comparison",mp.nstr(norm(P-U_fejer),12),
          "current residual/tau",mp.nstr(residual/tau,10))
if __name__=="__main__":
    for n in (5,7,9,11):
        run(n,10)

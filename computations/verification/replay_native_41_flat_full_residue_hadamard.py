from random import Random
from math import isqrt
p=41
rows=[(7,2,7),(7,5,6),(8,1,5),(8,4,7),(9,0,6),(9,2,3),(39,1,5),(39,4,7)]
rng=Random(52941)
def guard(x,label):
    if not x: raise ArithmeticError(label)
def prime(x):return x>=2 and all(x%d for d in range(2,isqrt(x)+1))
tests=0; absvals=0
for n in (2,4):
    N=p**n;N0=N//p;D=N//p**2
    P=next(k*N+1 for k in range(1,501) if prime(k*N+1))
    w=next(pow(k,(P-1)//N,P) for k in range(2,P) if pow(pow(k,(P-1)//N,P),N//p,P)!=1)
    root=17
    for j in range(1,n):
        pj=p**j;root+=pj*((((2-root*root)//pj)*pow(2*root,-1,p))%p)
    lam=(3+2*root)%N;A=pow(lam,5,N); inv2=pow(2,-1,N)
    kappa=((pow(lam,5*p**(n-2),N)-1)//N0)%p
    orbit={}
    for x in range(1,p):
        if x in orbit:continue
        L=len(orbit)//5
        for j in range(5):orbit[x]=L;x=x*lam%p
    raw=[]
    for q in (-1,0,1):
        for b in range(-9,10):
            def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
            if q==0:
                c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
            else:
                c=-3*rr(b);d=-4*q*rr(b)
            if c or d: raw.append(((-q-root*b)%N,((q-root*b)*pow(-2*root,-1,N))%N))
    def rail(y,e,u,v):
        xx=y+u; out=xx%N0; j=(xx-out)//N0; ee=(e-v)%p
        return out,ee,(v*(y+u*inv2)+ee*j*N0)%N
    def mon(y,e):
        xx=A*y;out=xx%N0;j=(xx-out)//N0;ee=e*pow(A,-1,p)%p
        return out,ee,(ee*j*N0)%N
    for r,L1,L2 in rows:
        branches=[(x0,u,v) for x0 in range(1,p) if orbit[x0]==L1 for u,v in raw
            if (x0+u)%p and orbit[(x0+u)%p]==L2 and kappa*(x0+u)*(r*pow(kappa*x0,-1,p)-v)%p==r]
        guard(len(branches)==1,(n,r,L1,L2,branches))
        x0,u,v=branches[0]; e1=r*pow(kappa*x0,-1,p)%p
        def B1(y):
            y1,e,phi=mon(y,e1);guard(e==e1,'F1 cell');return y1,phi
        def B2(y):
            y1,e,ph=rail(y,e1,u,v);y2,e,ph2=mon(y1,e);y3,e,ph3=rail(y2,e,-u,-v)
            guard(e==e1,'F2 cell');return y3,(ph+ph2+ph3)%N
        def column(F,l):
            out={};y=x0;phase=0;le=p*(r+p*l)
            for _ in range(D):
                guard(y not in out,'full permutation cycle');out[y]=phase
                y,phi=F(y);phase=(phase+phi-le)%N
            guard(y==x0 and phase==0 and len(out)==D,'accepted eigenvector phase')
            return out
        for _ in range(3 if n==2 else 17):
            i,j=rng.randrange(D),rng.randrange(D)
            c1=column(B1,i);c2=column(B2,j)
            dif=[(c2[y]-c1[y])%N for y in c1]
            a=sum(pow(w,d,P) for d in dif)%P
            b0=sum(pow(w,(-d)%N,P) for d in dif)%P
            guard(a*b0%P==D%P,(n,r,L1,i,j,a,b0,D))
            tests+=1;absvals+=D
print(f'{tests} finite-field exact squared overlaps on actual flat p=41 cells, {absvals} modulus-phase terms, all equal 1/D after normalization')

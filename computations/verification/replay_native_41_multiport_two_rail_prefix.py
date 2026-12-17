"""Exact native two-port incidence, defect-gap and sewn crossing fixtures."""
from collections import defaultdict
def C(b,msg):
    if not b:raise ArithmeticError(msg)
p=41
N=p*p
T=5*p
rho=17+p*(((2-17**2)//p)*pow(34,-1,p)%p)
lam=(3+2*rho)%N
C(rho==58,'split root')
rho3=rho+N*(((2-rho*rho)//N)*pow(2*rho,-1,p)%p)
d=(pow(3+2*rho3,5,p**3)-1)//p
eta=(d-p*d*d*pow(2,-1,N))%N
C(eta%p==2,'principal Cartan log digit')
def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
raw=[]
for l in (-1,0,1):
    for b in range(-9,10):
        if l==0:
            c=2000*(abs(b)==7)+100*rr(b)-400*(b==0)
            d=5*(rr(b+1)-rr(b-1))
        else:
            c=-3*rr(b);d=-4*l*rr(b)
        if c or d: raw.append((l,b,(-l-rho*b)%N,((l-rho*b)*pow(-2*rho,-1,N))%N,c,d))
C(len(raw)==32,'full literal native marks')
O={}
for a in range(1,p):
    if a in O:continue
    i=len(O)//T;x=a
    for j in range(T):
        C(x not in O,'disjoint Cartan orbit')
        O[x]=i,j;x=x*lam%N
    C(x==a,'Cartan orbit order')
one=[]
coupled=[]
for r in range(1,p):
    out=[]
    adj=[set() for i in range(8)]
    for l,b,u,v,c,d in raw:
        for x in range(1,p):
            y=(x+u)%p
            if y and (v*x*(x+u)-r*u*pow(eta,-1,p))%p==0:
                i,j=O[x][0],O[y][0]
                disc=((u*v)**2+4*v*r*u*pow(eta,-1,p))%p
                adj[i].add(j);adj[j].add(i)
                out.append((i,j,l,b,x,y,u,v,c,d,disc))
    seen=set()
    for i in range(8):
        if i in seen:continue
        unseen=[i];group=set((i,));seen.add(i)
        while unseen:
            q=unseen.pop()
            for j in adj[q]:
                if j not in group:
                    group.add(j);seen.add(j);unseen.append(j)
        if len(group)!=2:continue
        i,j=sorted(group)
        E=[e for e in out if e[0] in group]
        if len(E)==2 and all(e[-1] and e[0]!=e[1] for e in E):
            F=[e for e in E if e[0]==i]
            C(len(F)==1,'one forward')
            g=F[0]
            A=next(e for e in E if e[0]==j)
            C((A[2],A[3],A[4],A[5],A[8],A[9])==(-g[2],-g[3],g[5],g[4],g[8],-g[9]),'one exact signed adjoint')
            one.append((r,i,j,g[8]**2+g[9]**2))
        if r==4 and len(E)==4 and all(e[-1] and e[0]!=e[1] for e in E):
            F=sorted([e for e in E if e[0]==i],key=lambda e:-(e[8]**2+e[9]**2))
            C(len(F)==2,'two forward')
            for g in F:
                C(any((A[2],A[3],A[4],A[5],A[8],A[9])==(-g[2],-g[3],g[5],g[4],g[8],-g[9]) for A in E if A[0]==j),'two exact signed adjoints')
            C([e[8]**2+e[9]**2 for e in F]==[1800**2,10**2],'rational amplitude ratio 180')
            for q in range(p):
                phases=[]
                for e in F:
                    u,v,x=e[6],e[7],e[4]
                    B=v*u%N; A=-(r+p*q)*u*pow(eta,-1,N)%N
                    x+=p*((-(v*x*x+B*x+A)//p)*pow(2*v*x+B,-1,p)%p)
                    y=(x+u)%N
                    C((v*x*x+B*x+A)%N==0 and (O[x][0],O[y][0])==(i,j),'native simple lifts')
                    phases.append((O[x][1],O[y][1]))
                a,b=( (phases[1][k]-phases[0][k])%p for k in range(2))
                C((a,b)==((2+30*q)%p,(39+11*q)%p),'all lift gap digits')
                C((not a or not b or (a-b)%p==0)==(q==30),'one simultaneous bad digit')
            coupled.append((i,j,[(e[2],e[3],e[4],e[5],e[-1]) for e in F]))
C(one==[(7,2,7,40400),(7,5,6,40400),(8,1,5,40400),(8,4,7,40400),(9,0,6,10100),(9,2,3,10100),(39,1,5,10100),(39,4,7,10100)],'exhaustive single cross rail census')
C(coupled==[(1,2,[(0,-7,33,29,21),(0,-2,20,13,23)]),(4,6,[(0,7,8,12,21),(0,2,21,28,23)])],'exact phase 4 two-beam census')
print('native two-port flat components',one)
print('native phase 4 coupled components and 82 exact affine gap checks',coupled)

q=65537
I=256
C(I*I%q==q-1,'finite square root')
def det(M):
    M=[a[:] for a in M];d=1;n=len(M)
    for i in range(n):
        k=next((k for k in range(i,n) if M[k][i]),None)
        if k is None:return 0
        if k!=i:M[k],M[i]=M[i],M[k];d=-d
        u=M[i][i];d=d*u%q;w=pow(u,-1,q)
        for k in range(i+1,n):
            v=M[k][i]*w%q
            if v:
                for j in range(i+1,n):M[k][j]=(M[k][j]-v*M[i][j])%q
    return d%q
cc=3*pow(5,-1,q)%q;ss=4*pow(5,-1,q)%q
ct=0
for P in (3,5,9):
    for a,b in ((1,1),(1,P-1),(P-1,1)):
        for phase in (1,19):
            K=[[int(i==j) for j in range(2*P)] for i in range(2*P)]
            for (i,j,c,s,w) in ((0,P,cc,ss,1),(a,P+b,ss,cc,phase)):
                K[i][i]=K[j][j]=c
                K[i][j]=I*s*pow(w,-1,q)%q;K[j][i]=I*s*w%q
            U=[[K[i][(j//P)*P+(j+1)%P] for j in range(2*P)] for i in range(2*P)]
            for z in (0,1,7,19):
                Y=[[((i==j)-z*U[i][j])%q for j in range(2*P)] for i in range(2*P)]
                target=(1-2*cc*ss*pow(z,P,q)+cc*ss*(phase*pow(z,P+a-b,q)+pow(phase,-1,q)*pow(z,P-a+b,q))+pow(z,2*P,q))%q
                C(det(Y)==target,'two-port four-defect sewn determinant')
                ct+=1
print('independent exact determinant fixtures',ct)

# All-clock flat return: compare direct powers with the one-defect-per-port rule.
def mm(A,B,mod):
    return [[sum(x*y for x,y in zip(row,col))%mod for col in zip(*B)] for row in A]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
timechecks=0
for P in (1,3,5,7):
    for j in sorted({0,P-1}):
        rr=[[cc,I*ss*pow(19,-1,q)%q],[I*ss*19%q,cc]]
        K=eye(2*P);pos=(0,P+j)
        for t in range(2):
            for u in range(2):K[pos[t]][pos[u]]=rr[t][u]
        U=[[K[i][(d//P)*P+(d+1)%P] for d in range(2*P)] for i in range(2*P)]
        power=eye(2*P);spin=eye(2)
        for m in range(4*P+3):
            if m and m%P==0:spin=mm(spin,rr,q)
            expected=0 if m%P else P*sum(spin[i][i] for i in range(2))
            C(sum(power[i][i] for i in range(2*P))%q==expected%q,'one-defect all-clock formula')
            power=mm(power,U,q);timechecks+=1
print('independent exact one-defect all-clock trace fixtures',timechecks)
from math import isqrt
def prime(x):return x>1 and all(x%d for d in range(2,isqrt(x)+1))
geochecks=0
for h in (1,2):
    Q=5*41**h;D=Q//41
    mod=next(k*Q+1 for k in range(1,100) if prime(k*Q+1))
    w=next(w for w in range(2,mod) if pow(w,Q,mod)==1 and pow(w,Q//5,mod)!=1 and pow(w,Q//41,mod)!=1)
    for r in (7,8,9,39):
        for L in sorted({0,1,2,D-1,D,D+1,2*D,3*D-1,3*D,41*D,2*41*D}):
            actual=sum(pow(w,(r+41*j)*L%Q,mod) for j in range(D))%mod
            expected=0 if L%D else D*pow(w,r*L%Q,mod)%mod
            C(actual==expected,'native geometric prefix harmonic support')
            geochecks+=1
print('independent native geometric-prefix checks',geochecks)
from fractions import Fraction as F
def f(x):return (2*x-1)*(x+1)
def g2(y):return 2*y*(4*y-3)
C(f(F(1,3))<-F(1,4) and f(F(2,3))>F(1,4),'positive x breakpoints')
C(min(-g2(F(1,9)),-g2(F(4,9)))>F(1,4),'positive x concavity endpoints')
C(g2(F(81,100))>F(1,4),'negative x tail')
print('exact two-clock rational thresholds pass')

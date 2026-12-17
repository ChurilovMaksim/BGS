from collections import defaultdict, Counter
from fractions import Fraction
def check(ok,label):
    if not ok: raise ArithmeticError(label)
p=41
N=p*p
T=5*p
rho=17+p*(((2-17*17)//p)*pow(34,-1,p)%p)
check(rho*rho%N==2,'split root')
lam=(3+2*rho)%N
check(pow(lam,5,p)==1 and lam%p!=1 and pow(lam,5,N)!=1,'orders')
eta=(pow(lam,5,N)-1)//p
ieta=pow(eta,-1,p)
check(eta==2,'log digit')
def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
raw=[]
for l in (-1,0,1):
    for b in range(-9,10):
        if l==0:
            c=2000*(abs(b)==7)+100*rr(b)-400*(b==0)
            d=5*(rr(b+1)-rr(b-1))
        else:
            c=-3*rr(b);d=-4*l*rr(b)
        if c or d:
            raw.append(((-l-rho*b)%N,((l-rho*b)*pow(-2*rho%N,-1,N))%N,c,d))
check(len(raw)==32,'raw size')
coord={}
for a in range(1,p):
    if a in coord: continue
    orbit=len(coord)//T
    z=a
    for b in range(T):
        check(z not in coord,'disjoint cycles')
        coord[z]=orbit,b
        z=z*lam%N
    check(z==a,'cycle length')
check(len(coord)==p*(p-1),'all primitive coordinates')

N3=p**3
rho3=rho+N*(((2-rho*rho)//N)*pow(2*rho,-1,p)%p)
lam3=(3+2*rho3)%N3
a1=(pow(lam3,5,N3)-1)//p
eta2=(a1-p*a1*a1*pow(2,-1,N))%N
rail=[(u,v,c,d) for u,v,c,d in raw if (u%p,v%p,c,d)==(34,40,0,10)]
check(len(rail)==1,'one primitive representative')
u,v,_,_=rail[0]
dd=Counter()
for b in range(p):
 r=24+p*b
 B=v*u%N
 C=(-r*u*pow(eta2,-1,N))%N
 x0=26
 x=x0+p*((-(v*x0*x0+B*x0+C)//p)*pow((2*v*x0+B)%p,-1,p)%p)
 y=(x+u)%N
 check((v*x*x+B*x+C)%N==0 and coord[x][0]==coord[y][0]==5,'primitive stationary anchors')
 d=(coord[y][1]-coord[x][1])%p
 dd[d]+=1
 check(d==(24-9*b)%p,'affine logarithm slope exact')

print('native two-branch singleton/triple affine phase slope: d=24-9b modulo 41, unique bad prefix b=30')

# Independently enumerate isolated three-port components; the chosen special family
# need not depend on this entire census, but it excludes a simpler one-branch tree.
from itertools import combinations_with_replacement
P={}
for r in range(1,p):
    for t in range(1,p):
        j=(t-r)%p
        G=defaultdict(list)
        for u,v,c,d in raw:
            B=(v*u+j*ieta)%p
            Dis=(B*B+4*v*r*u*ieta)%p
            for x in range(1,p):
                y=(x+u)%p
                if y and (v*x*x+B*x-r*u*ieta)%p==0:
                    G[(coord[x][0],coord[y][0])].append((u%p,v%p,c,d,Dis,x,y))
        P[r,t]=G
one=P[24,24]
check({key:val for key,val in one.items() if 5 in key}==
    {(5,5):[(34,40,0,10,16,26,19),(7,1,0,-10,16,19,26)]},'fully isolated onsite native port')
for onsite in (False,True):
    h=Counter()
    for tri in combinations_with_replacement(range(1,p),3):
        A=[set() for _ in range(24)];E={}
        for i in range(3):
            for j in range(i if onsite else i+1,3):
                for (a,b),L in P[tri[i],tri[j]].items():
                    x=8*i+a;y=8*j+b
                    if x==y:continue
                    A[x].add(y);A[y].add(x)
                    E[min(x,y),max(x,y)]=L
        hit=set()
        for start in range(24):
            if start in hit:continue
            stack=[start];group=[];hit.add(start)
            while stack:
                x=stack.pop();group.append(x)
                for y in A[x]:
                    if y not in hit:
                        hit.add(y);stack.append(y)
            if len(group)!=3 or len({x//8 for x in group})!=3:continue
            x,y,z=sorted(group)
            keys=[key for key in ((x,y),(x,z),(y,z)) if key in E]
            check(len(keys)==3,'all rank-one-per-level native components actually triangles')
            check(any(len(E[key])!=1 or E[key][0][4]==0 for key in keys),'no all-single-branch rank-one-per-level native triangle')
            h[len(set(tri))]+=1
    if onsite:check(h=={1:12,2:4},'native all-onsite census')
    else:check(h=={1:12,2:8},'native pure-switch census')
    print('three-port onsite',onsite,'triangles by distinct residues',sorted(h.items()))
# At n=4, directly verify the full matrix equalities abstracted in the proof:
# r=24+5 p^2 t, t mod p, shifts preserve the stationary root mod p^h.
q=p**4;h=p**2
R4=rho3+N3*(((2-rho3*rho3)//N3)*pow(2*rho3,-1,p)%p)
L4=(3+2*R4)%q
T4=5*p**3;D4=5*q
e4=(pow(L4,5,q)-1)//p
eta4=(e4-p*e4*e4*pow(2,-1,p**3)+p*p*e4**3*pow(3,-1,p**3))%(p**3)
coord4={}
for start in range(1,p):
    if start in coord4:continue
    ci=len(coord4)//T4
    z=start
    for j in range(T4):
        coord4[z]=ci,j
        z=z*L4%q
    check(z==start,'n4 primitive orbit')
# u = -R4*(-7) for mark (0,-7)? Recover long-series sign from raw mod p².
native4=[]
for l in (-1,0,1):
 for b in range(-9,10):
  u=(-l-R4*b)%q;v=((l-R4*b)*pow(-2*R4,-1,q))%q
  if (u%p,v%p)==(34,40):
   native4.append((u,v))
check(len(native4)==1,'n4 isolated raw mark')
u,v=native4[0]
ellx0=elly0=ex0=None
for a,b in ((0,0),(0,1),(1,0),(1,2),(5,10),(23,33),(40,2)):
    r=24+5*h*a;s=24+5*h*b
    j=s-r
    BB=(v*u+j*pow(eta4,-1,h))%h
    CC=(-r*u*pow(eta4,-1,h))%h
    survivors=[]
    for x in range(1,h):
        if x%p!=26:continue
        if (v*x*x+BB*x+CC)%h==0:
            survivors.append(x)
    check(len(survivors)==1,'n4 unique stationary branch')
    x=survivors[0];y=(x+u)%q
    kx,lx=coord4[x];ky,ly=coord4[y]
    check(kx==ky==5,'n4 stationary port orbit')
    exp=(5*v*(x+u*pow(2,-1,q))+p*(s*ly-r*lx))%D4
    if ex0 is None:ex0=exp;ellx0=lx;elly0=ly
    check((exp-ex0-p*5*h*(b*elly0-a*ellx0))%D4==0,'exact rank-two outer product phase')
print('n4 rank-two phased product: 7 exact top-digit entry checks')

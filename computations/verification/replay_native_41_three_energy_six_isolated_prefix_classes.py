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

support=[]
slopes=[]
for r in range(1,p):
 for i in range(8):
  G={q:z for q,z in P[r,r].items() if i in q}
  if set(G)!={(i,i)} or len(G[i,i])!=2:continue
  a,b=G[i,i]
  u,v,c,d,disc,x,y=a
  e,f,g,k,disc2,y2,x2=b
  if ((u+e)%p,(v+f)%p,c-g,d+k,disc-disc2,x-x2,y-y2)==(0,0,0,0,0,0,0) and disc:
   support.append((r,i,a,b))

for r in range(1,p):
 for i in range(8):
  G={q:z for q,z in P[r,r].items() if i in q}
  if set(G)!={(i,i)} or len(G[i,i])!=2:continue
  a,b=G[i,i]
  u0,v0,c,d,disc,x0,y0=a
  if not disc:continue
  rr0=[(u,v) for u,v,e,f in raw if e==c and f==d and (u%p,v%p)==(u0,v0)]
  check(len(rr0)==1,'native isolated mark')
  u,v=rr0[0]
  law=[]
  for b0 in range(p):
   rr0=r+p*b0
   B=v*u%N
   C=(-rr0*u*pow(eta2,-1,N))%N
   x=x0+p*((-(v*x0*x0+B*x0+C)//p)*pow((2*v*x0+B)%p,-1,p)%p)
   y=(x+u)%N
   check((v*x*x+B*x+C)%N==0 and coord[x][0]==coord[y][0]==i,'primitive stationary anchors')
   law.append((coord[y][1]-coord[x][1])%p)
  m=(law[1]-law[0])%p
  check(m and all(law[b0]==(law[0]+m*b0)%p for b0 in range(p)),'phase slope bijective')
  slopes.append((r,i,law[0],m,law.index(0)))

check([(r,i) for r,i,_,_ in support]==[(24,5),(24,7),(29,1),(29,4),(30,1),(30,4)],'all six exact isolated phase/port families')
check(slopes==[(24,5,24,32,30),(24,7,17,9,30),(29,1,25,24,28),(29,4,16,17,28),(30,1,18,15,7),(30,4,23,26,7)],'all six exact Cartan affine slope tables')
print('six isolated antipodal branch support rows',support)
print('six exact affine slope rows r,i,intercept,slope,bad digit',slopes)

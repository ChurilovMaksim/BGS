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
port=defaultdict(list)
r,j=31,1
for u,v,c,d in raw:
    b=(v*u+j*ieta)%p
    disc=(b*b+4*v*r*u*ieta)%p
    for x in range(1,p):
        y=(x+u)%p
        if y and (v*x*x+b*x-r*u*ieta)%p==0:
            port[coord[x][0],coord[y][0]].append((u%p,v%p,c,d,disc,x,y))
isolation={(a,b):z for (a,b),z in port.items() if a==1 or b==2}
check(isolation=={(1,2):[(38,11,6,-8,25,32,29)]},'isolated source row/target column fixture')
# Independent direct n=2 phase histograms for every raw mark in that port.
# Orbit Fourier functions have 1/T ordinary normalization in their inner product.
# Split top-digit families: each is either one constant exponent repeated p times
# or all p phases of a coset of the p-th roots, summing exactly zero.
D=5*N
iv2=pow(2,-1,N)
kept=[]
canceled=0
for u,v,c,d in raw:
    for x in range(1,p):
        if coord[x][0]!=1 or not (x+u)%p or coord[(x+u)%p][0]!=2:
            continue
        terms=[]
        for a in range(p):
            xx=x+p*a
            yy=(xx+u)%N
            i,ell=coord[xx];k,t=coord[yy]
            check(i==1 and k==2,'top-digit port')
            terms.append((5*v*(xx+u*iv2)+p*((r+j)*t-r*ell))%D)
        if len(set(terms))==1:
            kept.append((u%p,v%p,c,d,x,terms[0]))
        else:
            check(len(set(terms))==p and len({z%(5*p) for z in terms})==1,'exact nonstationary cancellation')
            canceled+=1
check(len(kept)==1 and kept[0][:5]==(38,11,6,-8,32),'direct isolated Gaussian')
check(Fraction(6*6+8*8,4000**2)==Fraction(1,400**2),'raw modulus')
print('r ≡31, j ≡1; all branches incident to source 1 or target 2:',isolation)
print('direct n=2: stationary term',kept[0], 'all-top-digit canceled families',canceled)

ports={}
for rr0 in range(1,p):
 for jj0 in range(p):
  if (rr0+jj0)%p==0:continue
  G=defaultdict(list)
  for u,v,c,d in raw:
   bb=(v*u+jj0*ieta)%p
   disc=(bb*bb+4*v*rr0*u*ieta)%p
   for x in range(1,p):
    y=(x+u)%p
    if y and not (v*x*x+bb*x-rr0*u*ieta)%p:
     G[(coord[x][0],coord[y][0])].append(disc)
  ports[rr0,jj0]=G
pure={rr0:{a for a in range(8) if all(a not in port or port==(a,a) for port in ports[rr0,0])}
      for rr0 in range(1,p)}
num=0
for (rr0,jj0),G in ports.items():
 if not jj0:continue
 for (a,b),vals in G.items():
  if len(vals)!=1 or vals[0]==0 or sum(x==a or y==b for x,y in G)!=1:continue
  num+=1
  check(not (a in pure[rr0] and b in pure[(rr0+jj0)%p]),'no exact simultaneous onsite port admission')
check(num==96,'isolated off-zero residue census')
print('off-zero isolated ports:',num,'simultaneous diagonal-on-site admissions: 0')

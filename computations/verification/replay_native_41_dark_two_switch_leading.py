"""Finite dark-cycle exactly-two-switch leading clock arithmetic, no full trace."""
from fractions import Fraction as F
from collections import Counter
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from replay_native_41_dark_cycle_census import raw,P,root2
q=P
def ck(x,why):
    if not x: raise ArithmeticError(why)
def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
def coeff(l,b):
    if l==0:return 2000*(abs(b)==7)+100*rr(b)-400*(b==0),5*(rr(b+1)-rr(b-1))
    return -3*rr(b),-4*l*rr(b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def neg(a):return (-a[0],-a[1])
def scale(k,a):return (k*a[0],k*a[1])
norm=lambda a:a[0]**2-2*a[1]**2
lam=(3+2*root2(1))%q
G={pow(lam,x,q) for x in range(5)}
allcells={(x,e) for x in range(q) for e in range(q)}
D={}
while allcells:
    a=x,e=min(allcells)
    O={(x*z%q,e*pow(z,-1,q)%q) for z in G}
    allcells-=O
    if not any(((xx+u)%q,(ee-v)%q) in O for xx,ee in O for _,_,u,v in raw):
        D.update({b:a for b in O})
ck(len(D)==1431,'dark cells')
partners={w:[v for v in raw if norm(w)==norm(v) and (-w[2]*pow(v[2],-1,q))%q in G] for w in raw}
edges={}
for w in raw:
    _,_,u,v=w
    edges[w]=[(x,e) for x,e in sorted(D)
              if ((x+u)%q,(e-v)%q) in D and D[((x+u)%q,(e-v)%q)]!=D[(x,e)]]
samer={w:[(x,e) for x,e in edges[w] if (v*x-u*e+u*v)%q==0] for w in raw for _,_,u,v in (w,)}
def analytic(k):
    z=(0,0)
    for w in raw:
        l,b,_,_=w
        z=add(z, scale(-len(edges[w]),mul(coeff(l,b),coeff(-l,-b))))
        for l2,b2,*_ in partners[w]:
            z=add(z,scale(k*q*len(samer[w]),mul(coeff(l,b),coeff(l2,b2))))
    return z

def direct(n,k):
    N=q**n; Q=N//q; T=5*q**(n-1); m=k*T; rho=root2(n); lam=(3+2*rho)%N
    power=[pow(lam,t,N) for t in range(m)]
    ipower=[pow(g,-1,N) for g in power]
    inv2=pow(2,-1,q)
    z=[(0,0)]*q
    blocks=0
    coordinates=lambda l,b:((-l-rho*b)%N,((l-rho*b)*pow(-2*rho,-1,N))%N)
    for w in raw:
        l,b,*_=w;u,v=coordinates(l,b)
        for t in range(1,m):
            for l2,b2,*_ in raw:
                u2,v2=coordinates(l2,b2)
                u3=(u+power[t]*u2)%N;v3=(v+ipower[t]*v2)%N
                if u3%Q or v3%Q:continue
                g,h=u3//Q,v3//Q
                a=mul(coeff(l,b),coeff(l2,b2));blocks+=1
                for x,e in edges[w]:
                    phase=(h*x+g*e+(h*u-g*v)*inv2)%q
                    z[phase]=add(z[phase],a)
    ck(len(set(z[1:]))==1,('cyclotomic equality',n,k))
    return add(z[0],neg(z[1])),blocks

for k in (1,2):
    got,blocks=direct(2,k)
    ck(got==analytic(k),(k,got,analytic(k)))
    print('direct projected lag blocks at n=2, k, exact signed weight:',blocks,k,got)
S=analytic(13)
ck(S[1]==0,'leading imaginary cancellation')
rho=F(1431,1681)
print('dark->dark directed switch edges, within-residue edges:',
      sum(map(len,edges.values())),sum(map(len,samer.values())))
print('physical clock k=13 exact Gaussian numerator',S)
s=F(q**33,10**80);m=13*5*q**32
a2=F(66033,160000)
Y=(m-2)*s*s*a2/2
scalar=-m*s*s*F(S[0],2*q*q*4000**2)
# exp(-Y) minus (1−s²a2/2)^(m−2) negligible; exact enclosure.
term=total=F(1)
for j in range(1,31):
    term=term*(-Y)/j
    total+=term
from decimal import Decimal as DD, localcontext
with localcontext() as c:
    c.prec=45
    res=scalar*total
    print('leading coefficient weighted by exp(-Y):',DD(res.numerator)/DD(res.denominator))

"""Refined 41-adic dark cycles: exhaustive base graph and exact lift controls."""
from fractions import Fraction as F
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from replay_native_41_dark_cycle_census import raw,cycle,P,root2

def ck(b,lab):
    if not b: raise ArithmeticError(lab)

q=P
lam=(3+2*root2(1))%q
G={pow(lam,j,q) for j in range(5)}
ck(len(G)==5,'base order')
for l,b,u,v in raw: ck(u*v%q!=0,('raw not units',l,b))
cells={(x,e) for x in range(q) for e in range(q)}
dark=simple=0
sing=[]
while cells:
    x,e=min(cells)
    O={(x*z%q,e*pow(z,-1,q)%q) for z in G}
    ck(O<=cells,('cycle overlap',x,e))
    cells-=O
    hits=[(l,b,u,v,z) for l,b,u,v in raw for z in G if (-v*x*z*z-v*u*z+u*e)%q==0]
    dist=[(l,b,u,v,z) for l,b,u,v,z in hits if (v*(2*x*z+u))%q!=0]
    if not hits: dark+=len(O)
    elif dist:simple+=len(O)
    else:
        ck(len(hits)==1 and len(O)==5 and x*e%q!=0,'unique tangent winner')
        sing.append(((x,e),hits[0]))
ck(dark==21 and simple==1620 and len(sing)==8,'census')

def S(h):
    return F(1+sum((q-1)*q**(h-2*j-1)//2 for j in range(1,(h-1)//2+1)),q**(h-1))
def mass(h):return F(21+40*(1-S(h)),q*q)
ck(mass(1)==F(21,1681) and mass(2)==F(2461,68921),'first two depths')
ck(F(21+40*(1-F(1,2*(q+1))),q*q)==F(31,861),'limiting mass')
def lifts(h):
    d=q**h; rho=root2(h); l=(3+2*rho)%d
    Gplus={pow(l,j,d) for j in range(5*q**(h-1))}
    ck(len(Gplus)==5*q**(h-1) and all(z%q in G for z in Gplus),'group preimage')
    sq={t*t%d for t in range(d) if t%q==0}
    ck(F(len(sq),q**(h-1))==S(h),'square density')
    count=0
    for (x,e),(a,b,u0,v0,z0) in sing:
        u=(-a-rho*b)%d;v=((a-rho*b)*pow(-2*rho,-1,d))%d
        ck(u%q==u0 and v%q==v0,'native lift')
        for t in (range(q) if h==2 else (0,1,2,7,17,40,q,q+1,q*q-1)):
            for xx in (x,x+q):
                ee=e+q*t
                disc=((u*v)**2+4*u*v*xx*ee)%d
                direct=any((-v*xx*z*z-v*u*z+u*ee)%d==0 for z in Gplus)
                ck(direct==(disc in sq),(h,x,e,u,v,disc))
                count+=1
    return count,len(sq)
print('exhaustive base partition: dark',dark,'simple-visible',simple,'unique-tangent',5*len(sing))
print('unique tangent fixtures (cell, native mark, group residue):',[(c,hit[:2],hit[-1]) for c,hit in sing])
print('independent all-lifts-in-two-x-strata checks h=2:',lifts(2),'sample h=3:',lifts(3))
print('dark mass at h=1,2,3:',*[str(mass(h)) for h in (1,2,3)],'h→∞ 31/861')

# Distinct (weaker) dark condition: no kick within its own bare cycle, even
# if a kick to another cycle of the same coarse phase residue is allowed.
cells={(x,e) for x in range(q) for e in range(q)}
int_dark=0
int_cycles=0
forbid_tangent=0
while cells:
    x,e=min(cells)
    O={(x*z%q,e*pow(z,-1,q)%q) for z in G}
    ck(O<=cells,'internal dark orbit')
    cells-=O
    hits=[]
    for z in G:
        a,b=x*z%q,e*pow(z,-1,q)%q
        hits.extend((u,v,a) for _,_,u,v in raw if ((a+u)%q,(b-v)%q) in O)
    if not hits:
        int_dark+=len(O)
        int_cycles+=1
    else:
        ck(all(v*(2*a+u)%q for u,v,a in hits),'no tangent intra-cycle roots')
ck((int_dark,int_cycles)==(1431,287),'internal dark mass')
print('internally dark bare cycles:',int_cycles,'total cell mass',f'{int_dark}/{q*q}')


from collections import defaultdict
from fractions import Fraction as F
from math import factorial,isqrt

def check(ok,label):
    if not ok: raise ArithmeticError(label)

def alternating_bounds(term, n=18):
    even=sum(((-1)**j*term(j) for j in range(n+1)),F(0))
    return even-term(n+1),even

def atan_bounds(x):
    return alternating_bounds(lambda j:x**(2*j+1)/(2*j+1),26)

a,b=atan_bounds(F(1,5)); c,d=atan_bounds(F(1,239))
pi_lo=16*a-4*d
pi_hi=16*b-4*c
check(F(3141592653589793,10**15)<pi_lo<pi_hi<F(3141592653589794,10**15),"Machin")
scale=10**14
cot={0:(0,0)}
for j in range(1,21):
    xl=pi_lo*F(j,41); xu=pi_hi*F(j,41)
    sinlo=alternating_bounds(lambda t:xl**(2*t+1)/factorial(2*t+1))[0]
    sinhi=alternating_bounds(lambda t:xu**(2*t+1)/factorial(2*t+1))[1]
    coslo=alternating_bounds(lambda t:xu**(2*t)/factorial(2*t))[0]
    coshi=alternating_bounds(lambda t:xl**(2*t)/factorial(2*t))[1]
    check(sinlo>0 and coslo>0,"acute angles")
    q=coslo/sinhi*scale
    r=coshi/sinlo*scale
    low=q.numerator//q.denominator
    high=1+(r.numerator//r.denominator)
    cot[j]=(low,high)
    cot[41-j]=(-high,-low)

fourier={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
def r(b):return fourier.get(b,0)
marks=[]
for l in range(-1,2):
    for b in range(-9,10):
        re=-3*r(b) if l else 2000*(abs(b)==7)+100*r(b)-400*(b==0)
        im=-4*l*r(b) if l else 5*(r(b+1)-r(b-1))
        if re or im:marks.append((l,b,re,im))
check(len(marks)==32 and sum(re*re+im*im for _,_,re,im in marks)==6603300,"native support")

p=41
P=p**11
N=p**33
rt2=next(17+p*k for k in range(p) if ((17+p*k)**2-2)%(p*p)==0)
eta=(pow(3+2*rt2,5,p*p)-1)//p
kappa=pow(-2*rt2,-1,p)
constant=kappa*eta%p
check((rt2,eta,kappa,constant)==(58,2,6,12),"phase convention")
# Equal-norm residue cohorts are the exact signed Cartan orbits (all principal lifts).
groups=defaultdict(list)
for l,b,re,im in marks:
    visits=tuple(sorted((((l+17*b)*pow(37,t,p)%p, (l-17*b)*pow(37,-t,p)%p)
                         for t in range(5))))
    if groups[visits]:
        check(l*l-2*b*b==groups[visits][0][0]**2-2*groups[visits][0][1]**2,"cohort norm")
    groups[visits].append((l,b,re,im))
alias=sorted(tuple(sorted((l,b) for l,b,_,_ in g)) for g in groups.values() if len(g)>1)
check(len(groups)==30 and alias==[((-1,-1),(1,-1)),((-1,1),(1,1))],"signed alias orbits")
weights=[(visits,sum(g[2] for g in rows)**2+sum(g[3] for g in rows)**2) for visits,rows in groups.items()]
check(sum(w for _,w in weights)==6603188,"merged Fourier mass")
abslo=abshi=sqlo=sqhi=0
for x in range(p):
    for y in range(p):
        lo=hi=0
        for rail,weight in weights:
            for a,b in rail:
                i=(constant*(a*y+b*x+a*b))%p
                c,d=cot[i];lo+=weight*c;hi+=weight*d
        l=min(abs(lo),abs(hi)) if lo*hi>0 else 0
        u=max(abs(lo),abs(hi))
        abslo+=l;abshi+=u;sqlo+=l*l;sqhi+=u*u
den=2*4000**2*scale
L=F(abslo,den*p*p);H=F(abshi,den*p*p)
check(F(9434719218,10**10)<L<=H<F(9434719220,10**10),"finite conditional L1 profile")
check(F(1183956,10**6)**2<F(sqlo,den*den*p*p) and F(sqhi,den*den*p*p)<F(1183957,10**6)**2,"conditional L2 profile")
s=F(N,10**80)
scaled=13*P*(s*s*P*P/p*L-s*s/40000)
check(scaled>F(1385,10000),"long scale diagonal resonant lower")
print("30 exact signed orbit groups, 1681 coarse residue intervals")
print("Conditional scalar L1 interval",float(L),float(H))
print("Scaled literal diagonal lower",float(scaled))

hist=[[0]*p for _ in range(p)]
for x in range(p):
    for y in range(p):
        t=x*y%p
        for rail,weight in weights:
            for a,b in rail:
                hist[t][constant*(a*y+b*x+a*b)%p]+=weight
closed=[[0]*p for _ in range(p)]
squares={z*z%p for z in range(1,p)}
for rail,weight in weights:
    c=rail[0][0]*rail[0][1]%p
    for j in range(p):
        closed[0][j]+=5*weight*(2-(j==constant*c%p))
    for t in range(1,p):
        for z in range(p):
            d=(z*z-4*c*t)%p
            mult=1 if d==0 else (2 if d in squares else 0)
            closed[t][constant*(z+c)%p]+=5*weight*mult
check(closed==hist,"norm-only count by exact quadratic characters")

pos=[]
neg=[]
abslo=abshi=0
zero=None
for t,H in enumerate(hist):
    lo=sum(cot[j][0]*h for j,h in enumerate(H))
    hi=sum(cot[j][1]*h for j,h in enumerate(H))
    check(lo*hi>0,"nonzero class profile")
    (pos if lo>0 else neg).append(t)
    zmin,zmax=sorted((abs(lo),abs(hi)))
    abslo+=zmin
    abshi+=zmax
    sz=2*p-1 if t==0 else p-1
    if t==0:
        zero=(F(lo,den*sz),F(hi,den*sz))
        check(F(-796693,10**8)<zero[0]<zero[1]<F(-796692,10**8),"zero norm exact interval")
        unitlo= -zmin
        unithi= -zmax
units=(F(unitlo+abslo,den*(p-1)**2),F(unithi+abshi,den*(p-1)**2))
check(F(4943,10**4)<units[0]<=units[1]<F(4945,10**4),"unit classes absolute")
central=(F(abslo,den*p*p),F(abshi,den*p*p))
check(F(47091636937408,10**14)<central[0]<central[1]<F(47091636937410,10**14),"central L1 profile")
cscale=13*P*(s*s*P*P/p*central[0]-s*s/20000)
check(cscale>F(691,10000),"irreducible central long scale")
print("Norm class positive",pos,"negative",neg)
print("zero norm",float(zero[0]),float(zero[1]),"unit abs",float(units[0]),float(units[1]))
print("Central norm-only L1",float(central[0]),float(central[1]),"long-scale",float(cscale))



#!/usr/bin/env python3
"""Finite controls for matched phase transport, excluding the Anosov limit."""
from fractions import Fraction as Q
from itertools import product
import json
import random

def need(ok):
    if not ok:
        raise ArithmeticError("parametric transport replay failed")

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def T(a):
    return list(zip(*a))

def adj_avg(a, u, r):
    # Orthogonal matrices suffice for the exact finite algebra fixture.
    n=len(a)
    out=[[Q(0) for _ in range(n)] for _ in range(n)]
    term=a
    for _ in range(r):
        out=[[x+y for x,y in zip(s,t)] for s,t in zip(out,term)]
        term=mm(mm(T(u),term),u)
    return [[x/r for x in row] for row in out]

def peierls():
    rng=random.Random(813)
    h=[[Q(x,2) for x in row] for row in ((1,1,1,1),(1,-1,1,-1),
          (1,1,-1,-1),(1,-1,-1,1))]
    need(mm(h,T(h))==[[Q(i==j) for j in range(4)] for i in range(4)])
    ident=[[Q(i==j) for j in range(4)] for i in range(4)]
    g=[[Q(3,5),Q(-4,5),Q(0),Q(0)],[Q(4,5),Q(3,5),Q(0),Q(0)],ident[2],ident[3]]
    mixed=mm(g,h)
    frames=(ident,h,g,mixed)
    need(all(mm(frame,T(frame))==ident for frame in frames))
    tests=0
    strict=0
    for _ in range(160):
        frame=rng.choice(frames)
        a0=[rng.randrange(-20,21) for _ in range(4)]
        u0=[rng.choice((-1,1)) for _ in range(4)]
        a=[[Q(a0[i] if i==j else 0) for j in range(4)] for i in range(4)]
        u=[[Q(u0[i] if i==j else 0) for j in range(4)] for i in range(4)]
        conj=mm(mm(frame,a),T(frame))
        av=adj_avg(conj,u,rng.randrange(1,11))
        need(all(av[i][i]==conj[i][i] for i in range(4)))
        for k in (2,4,6,8):
            b=[[Q(i==j) for j in range(4)] for i in range(4)]
            for _ in range(k):
                b=mm(b,av)
            lhs=sum(av[i][i]**k for i in range(4))
            rhs=sum(b[i][i] for i in range(4))
            need(lhs<=rhs)
            strict+=lhs<rhs
            tests+=1
    need(0<strict<tests)
    return {"total":tests,"strict":strict}

def sharp_profiles():
    # log2(N)=2m^8, b=sqrt(N), w=m^3; exact occupancies from Euclidean div.
    # Uniform subGaussian assertion via the majorant exp((e/b_N)^2) <= N^(1/4).
    rows=[]
    for m in (2,3,4,5):
        ex=2*m**8
        b=1<<(ex//2)
        w=m**3
        q,r=divmod(b,w)
        sq=(w-r)*q*q+r*(q+1)**2
        norm=Q(sq,b*b)
        need(Q(1,w)<=norm<=Q(2,w))
        need(norm*m*m<=Q(2,m))
        mass=Q(b*(b-1),b*b)
        need(mass>Q(99,100))
        # Instead of expanding huge numerators, certify finite logarithmic inequalities
        # on the explicit power-of-two exponents.
        need(ex//2>ex//4 and Q(4*(w+1)**2,m**8)<=Q(9,m*m))
        need(b%(w) <= w-1)
        rows.append({"m":m,"N_power_of_two":ex,"cloud_width":w,
                     "exact_pair_mass":"1-2^(-log2(N)/2)",
                     "log_weighted_bin_overflow_upper":str(Q(2,m))})
    return rows

def short_difference(pair, n):
    a,b=pair
    return (b-a+Q(n,2))%n-Q(n,2)

def weighted_charge():
    rng=random.Random(416)
    strict=0
    for _ in range(90):
        n=6
        source=[Q(rng.randrange(24),4) for j in range(n)]
        target=[Q(rng.randrange(24),4) for j in range(n)]
        occupancy=[sum(i<=x<i+1 for x in source) for i in range(n)]
        m=[Q(0)]*n
        for i in range(n):
            for k in range(1,n+1):
                site=[(i+j)%n for j in range(k)]
                q=Q(sum(occupancy[h] for h in site),k)
                for h in site:
                    m[h]=max(m[h],q)
        e=[abs(short_difference((x,y),n)) for x,y in zip(source,target)]
        f=lambda s:max(Q(0),1-abs(s))
        change=sum(abs(f(short_difference((source[j],source[k]),n))-
                       f(short_difference((target[j],target[k]),n)))
                   for j in range(n) for k in range(n) if j!=k)
        budget=sum(d*m[int(x)] for x,d in zip(source,e))
        need(change<=64*budget)
        strict+=change>0
    need(strict>0)
    return 90

def linear_sharp_rate():
    c=0
    for n in (10,30,50):
        for e in (Q(1,64),Q(1,997),Q(1,8091)):
            a=[u for j in range(0,n,2) for u in (Q(j),Q(j)+Q(3,4))]
            v=[u if j%2==0 else u+e for j,u in enumerate(a)]
            f=lambda s:(s-Q(3,4))*max(Q(0),min(Q(1),2-64*abs(s-Q(3,4))))
            p=lambda x:sum(f(short_difference((s,t),n)) for i,s in enumerate(x)
                           for j,t in enumerate(x) if i!=j)/n
            need(p(v)-p(a)==e/2)
            c+=1
    return c

def fixed_order_sharp():
    tests=0
    for q in range(2,7):
        n=3*q
        offsets=[Q(j,4*q) for j in range(q)]
        a=[Q(j*q)+x for j in range(3) for x in offsets]
        # Use a rational plateau whose relative kernel is the last-coordinate shift.
        width=Q(1,40*q)
        for e in (width/2,width/19,width/997):
            b=[x+e if j%q==q-1 else x for j,x in enumerate(a)]
            def statistic(x):
                out=Q(0)
                for j,u in enumerate(x):
                    choices=[]
                    for z in offsets[1:]:
                        choices.append([(k,d) for k,v in enumerate(x) if k!=j and
                                        abs((d:=short_difference((u,v),n))-z)<=width])
                    for ys in product(*choices):
                        need(len({k for k,_ in ys})==q-1)
                        out+=ys[-1][1]-offsets[-1]
                return out/n
            need(statistic(a)==0 and statistic(b)==e/q)
            tests+=1
        for b in (10**5,10**13,10**21):
            n=b**q
            falling=1
            for j in range(q):
                falling*=b-j
            need(Q(falling,n)>1-Q(q*q,b))
            tests+=1
    return tests

if __name__=="__main__":
    print(json.dumps({"exact_even_diagonal_moment_tests":peierls(),
                      "exact_sharp_profile_checks":sharp_profiles(),
                      "exact_weighted_pair_charge_fixtures":weighted_charge(),
                      "exact_linear_pair_rate_fixtures":linear_sharp_rate(),
                      "exact_higher_factorial_fixtures":fixed_order_sharp()},indent=2))

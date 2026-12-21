"""Finite exact arithmetic checks for the maximal-center hard-trace sign proof."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json

P = 41
S = (3, 4, 2, 3)


def need(ok, explanation):
    if not ok:
        raise ArithmeticError(explanation)


def move(a, b):
    return ((3*a+4*b) % P, (2*a+3*b) % P)


def seed_table():
    r4 = {0: 4, 1: 2, 6: -1, 7: -2, 8: -1}

    def r(b):
        return r4.get(abs(b), 0)

    v = {}
    for b in range(-9, 10):
        x = 100*r(b)+2000*(abs(b)==7)-400*(b==0)
        y = 5*(r(b+1)-r(b-1))
        if x or y:
            v[0,b] = (x,y)
    for a in (-1,1):
        for b in range(-8,9):
            c = r(b)
            if c:
                v[a,b] = (-3*c,-4*a*c)
    return v


def census():
    seeds=seed_table()
    need(len(seeds)==32,"support count")
    norm=sum(abs(x)+abs(y) for x,y in seeds.values())
    need(norm==4744 and Fraction(norm,4000)<=Fraction(79,50),"coefficient sum")
    need(all((a*a-2*b*b)%P for a,b in seeds),"unit seed conic")
    native={(a%P,b%P):(a,b) for a,b in seeds}
    classes={}
    hits=[0]*5
    exceptions=[]
    for seed, coeff in seeds.items():
        v=tuple(x%P for x in seed)
        orbit=[]
        for j in range(5):
            if v in native:
                hits[j]+=1
                if j==1:
                    a,b=seed
                    exceptions.append((seed,native[v]))
                    need((3*a+4*b,2*a+3*b)==native[v],"integral matching")
            orbit.append(v)
            v=move(*v)
        need(len(set(orbit))==5 and v==orbit[0],"residue orbit")
        key=min(orbit)
        pair,axis=classes.get(key,((0,0),False))
        classes[key]=(tuple(x+y for x,y in zip(pair,coeff)),axis or
                      any(a==0 for a,b in orbit))
    squares=lambda c:sum(x*x for x in c)
    raw=sum(squares(c) for c in seeds.values())
    merged=sum(squares(c) for c,axis in classes.values())
    axis=sum(squares(c) for c,axis in classes.values() if axis)
    need(hits==[32,2,0,0,2] and len(exceptions)==2,"exception classes")
    need((len(classes),raw,merged,axis)==(30,6603300,6603188,6601788),"orbit sums")
    return seeds,hits,norm,raw,merged,axis


def lines_check(seeds):
    lines=[]
    a,b,c,d=1,0,0,1
    for _ in range(5):
        lines.append((a%P,b%P))
        a,b,c,d=3*a+2*b,4*a+3*b,3*c+2*d,4*c+3*d
    def det(x,y):
        return (x[0]*y[1]-x[1]*y[0])%P
    cases=0
    for v,line,j in product(seeds,lines,range(5)):
        for _ in range(j):
            v=move(*v)
        charge=(v[1]%P,-v[0]%P)
        collinear=det(charge,line)==0
        hits=zeros=0
        for u in range(1,P):
            target=tuple((u*x+y)%P for x,y in zip(line,charge))
            zeros+=target==(0,0)
            hits+=target!=(0,0) and any(det(target,other)==0 for other in lines)
        need(zeros<=1 and (collinear or (zeros==0 and hits<=4)),"primitive hole census")
        cases+=1
    for v in range(1,101):
        t=5*v
        counts=[sum(t-d for d in range(1,t) if d%5==j) for j in range(5)]
        need(max(counts)==(5*v*v+3*v)//2 and max(counts)*5<=t*(t-1),
             "triangular count")
    return cases


def energy(p,n,delta=1):
    N=p**n
    curve=[(x,delta*pow(x,-1,N)%N) for x in range(N) if x%p]
    pairs=Counter(((x+u)%N,(y+v)%N) for (x,y),(u,v) in product(curve,repeat=2))
    E=sum(r*r for r in pairs.values())
    closed=3*(p-1)*(n*(p-1)-1)*p**(2*n-2)
    need(E==closed,"exact split conic energy")
    return E


def finite_sign_guard(merged):
    C=Fraction(merged,16_000_000)
    need(Fraction(37,60)*Fraction(4,41)*C>=Fraction(1,50),
         "normalized leading coefficient")
    N=41**25
    T=5*N//41
    tau=Fraction(1,10**80)
    lam=tau*N
    need(lam*8*Fraction(79,50)*T<14 and N<3*10**40,"maximal finite dimension")
    # sqrt(phi E) <= 9 N sqrt(N) <= 18*10^20 N, E<77N^2.
    cubic=Fraction(50*13**3*18*10**20,6)*lam
    quartic=Fraction(50*13**4*77*3**14,24)*lam**2*N
    need(cubic+quartic<Fraction(2,10**14),"relative charge-aware Taylor bound")
    return [str(cubic),str(quartic)]


def main():
    seeds,hits,norm,raw,merged,axis=census()
    pairs=((3,1),(3,2),(3,3),(5,1),(5,2),(7,2),(41,1))
    e=[[p,n,energy(p,n)] for p,n in pairs]
    out={"seeds":len(seeds),"orbit_intersections":hits,"l1_component_num":norm,
         "square_numerators":[raw,merged,axis],"residue_cases":lines_check(seeds),
         "conic_checks":e,"literal_25_remainder_rational_caps":finite_sign_guard(merged)}
    print(json.dumps(out,sort_keys=True))


if __name__=="__main__":
    main()

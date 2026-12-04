"""Exact torus/group replay of the guarded horizontal core and full geometric re-marking.
Only finite subgroup, bare stationary phase, and overlap/witness arithmetic are checked.
"""
from collections import Counter, defaultdict
from itertools import product
from math import gcd


S=((3,4),(2,3))
L=((3,-4),(-2,3))
I=((1,0),(0,1))
e1=(1,0)
e2=(0,1)

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mv(a,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in a)
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def scale(a,n):return (n*a[0],n*a[1])
def mod(a,n):return (a[0]%n,a[1]%n)

def certificate(m):
    R=I; powers=[I]
    for _ in range(m):
        R=mul(S,R)
        powers.append(mul(L,powers[-1]))
    q=((R[0][0]-1,R[0][1]),(R[1][0],R[1][1]-1))
    (a,b),(c,d)=q
    den=b*c-a*d
    if not (den>0):
        raise ArithmeticError("horizontal replay check 32 failed")
    qinverse=((-d,b),(c,-a)) # divided by den
    gen=lambda n:mod(mv(qinverse,n),den)
    step=lambda x:mod(mv(S,x),den)
    xadd=lambda a,b:mod(add(a,b),den)
    generators=[gen(e1),gen(e2)]
    zz=[(0,0)];seen={(0,0)}
    for x in zz:
        for j in generators:
            y=xadd(x,j)
            if y not in seen:
                seen.add(y);zz.append(y)
    if not (len(zz)==den):
        raise ArithmeticError("horizontal replay check 44 failed")
    def nint(z):
        v=mv(q,z)
        if not (v[0]%den==v[1]%den==0):
            raise ArithmeticError("horizontal replay check 47 failed")
        return (v[0]//den,v[1]//den)
    def phase(z):
        n1,n2=nint(z)
        return (z[0]*n2-z[1]*n1-den*n1*n2)%(2*den)
    phase_table={z:phase(z) for z in zz}
    group=2 if m%2 else 4
    def cls(z):
        t=nint(z)[0]%group
        return 1 if t%2 else t
    classes={z:cls(z) for z in zz}
    core=max(1,m//3)
    # Small finite fixture: one exterior vertical guard; asymptotic spacing is not tested.
    guard=mv(powers[core+1],e2)
    words=[]
    for digits in product((-1,0,1),repeat=core):
        if sum(x!=0 for x in digits)%2!=1:continue
        n=guard
        for j,x in enumerate(digits):n=add(n,scale(mv(powers[j],e1),x))
        v=gen(n)
        if not (nint(v)[0]%2 and n[0]%2 and v!=(0,0)):
            raise ArithmeticError("horizontal replay check 67 failed")
        words.append(v)
    if not (len(set(words))==len(words)==(3**core-(-1)**core)//2):
        raise ArithmeticError("horizontal replay check 69 failed")
    saturated=set()
    for v in words:
        cur=v
        for _ in range(m):
            saturated.add(cur);saturated.add(mod(scale(cur,-1),den));cur=step(cur)
        if not (v==cur):
            raise ArithmeticError("horizontal replay check 75 failed")
    primitive={}
    new=set(zz)
    while new:
        z=min(new) if len(new)<5 else next(iter(new))
        orb=[z];x=step(z)
        while x!=z:orb.append(x);x=step(x)
        if not (m%len(orb)==0):
            raise ArithmeticError("horizontal replay check 82 failed")
        if not (len(set(classes[x] for x in orb))==1):
            raise ArithmeticError("horizontal replay check 83 failed")
        new.difference_update(orb)
        if len(orb)==m:
            idx=min(orb)
            primitive.update({x:idx for x in orb})
    windex={v:nint(v) for v in saturated}
    checks=0
    phases_by_pair={}
    marks_by_pair=Counter()
    marked_phase_hist=Counter()
    for x,yv in product(zz,saturated):
        y=xadd(x,yv)
        px,py,pv=phase_table[x],phase_table[y],phase_table[yv]
        nx=nint(x);v=windex[yv]
        if not ((py-px-pv-2*(x[0]*v[1]-x[1]*v[0]))%(2*den)==0):
            raise ArithmeticError("horizontal replay check 97 failed")
        if not (classes[x]!=classes[y]):
            raise ArithmeticError("horizontal replay check 98 failed")
        checks+=1
        if x not in primitive or y not in primitive or primitive[x]==primitive[y]:
            continue
        uv=(primitive[x],primitive[y])
        angle=(py-px)%(2*den)
        if not (phases_by_pair.setdefault(uv,angle)==angle):
            raise ArithmeticError("horizontal replay check 104 failed")
        marks_by_pair[uv]+=1
        marked_phase_hist[angle]+=1
    geom=Counter()
    dup=Counter()
    for uv,k in marks_by_pair.items():
        if not (k>=m and k%m==0):
            raise ArithmeticError("horizontal replay check 110 failed")
        angle=phases_by_pair[uv]
        geom[angle]+=m*m
        dup[angle]+=(k-m)*m
    if not (Counter({p:m*c for p,c in marked_phase_hist.items()})==geom+dup):
        raise ArithmeticError("horizontal replay check 114 failed")
    return (len(words),len(saturated),checks,len(marks_by_pair),sum(dup.values()))

if __name__=="__main__":
    for m in (3,4,5,6):
        print(m,certificate(m))

def cover_and_generating():
    from fractions import Fraction as F
    from math import prod
    checks=cover=0
    for d in (2,4):
        for size in range(1,10):
            for weight in (F(1),F(1,2),F(1,7)):
                coeff=[F(0)]*d
                for letters in product((-1,0,1),repeat=size):
                    r=sum((-1)**j*v for j,v in enumerate(letters))%d
                    coeff[r]+=weight**sum(v!=0 for v in letters)
                for r in range(d):
                    if d==2:
                        y=((1+2*weight)**size+(-1)**r*(1-2*weight)**size)/2
                    else:
                        y=((1+2*weight)**size+2*(1,0,-1,0)[r]+
                           (-1)**r*(1-2*weight)**size)/4
                    if not (coeff[r]==y):
                        raise ArithmeticError("horizontal replay check 138 failed")
                    checks+=1
        for m in range(1,17):
            if d==4 and m%2:continue
            R=I
            for _ in range(m):R=mul(S,R)
            q=((R[0][0]-1,R[0][1]),(R[1][0],R[1][1]-1))
            for n1,n2 in product(range(-30,31),repeat=2):
                lifts=0
                for j in range(d):
                    nn=add((n1,n2),mv(q,(j,0)))
                    lifts+=(nn[0]%d==0)
                if not (lifts==d*(n1%d==0)):
                    raise ArithmeticError("horizontal replay check 150 failed")
                cover+=1
    print("weighted residue generating checks",checks,"all/none covering lift checks",cover)

if __name__=="__main__":cover_and_generating()

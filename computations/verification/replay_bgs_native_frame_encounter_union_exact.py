"""Finite exact replay for periodic relative-origin counts and Boolean signs."""
from collections import deque
from itertools import product
from math import gcd

L=((3,-4),(-2,3))
I=((1,0),(0,1))

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))
                       for c in zip(*b)) for r in a)
def difference(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def determinant(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def apply(a,v,n):
    return tuple(sum(x*y for x,y in zip(row,v))%n for row in a)
def fixed_group(m,lp):
    A=difference(lp[m],I)
    n=abs(determinant(A))
    a,b=A[0];c,d=A[1]
    generators=((d%n,-c%n),(-b%n,a%n))
    seen={(0,0)};work=deque(seen)
    while work:
        x,y=work.popleft()
        for u,v in generators:
            w=((x+u)%n,(y+v)%n)
            if w not in seen:
                seen.add(w);work.append(w)
    if len(seen)!=n:
        raise ValueError(('periodic group cardinality',m,len(seen),n))
    return n,seen
def main():
    lp=[I]
    for _ in range(6):
        lp.append(mul(L,lp[-1]))
    checks=0
    for m in range(2,7):
        n,G=fixed_group(m,lp)
        for d in range(1,m):
            fixed=sum(apply(lp[d],z,n)==z for z in G)
            if fixed!=abs(determinant(difference(lp[gcd(m,d)],I))):
                raise ValueError((m,d,fixed))
            checks+=1
    print(f'exact periodic relative-origin kernel counts: {checks} nontrivial shifts')
    checks=0
    for n in range(1,11):
        for marks in product((0,1),repeat=n):
            d=sum(marks)
            union=1-int(all(x==0 for x in marks))
            pair=sum(marks[j]*marks[k] for j in range(n) for k in range(j+1,n))
            if abs(union-d)>pair:
                raise ValueError('signed Boolean domination')
            checks+=1
    print(f'exact pointwise Boolean union inequality: {checks} inputs')
    if (12-7)**2>=2*5**2:
        raise ValueError('strict bare Gaussian pressure margin')
    print('strict bare pressure 12/(7+5 sqrt(2)) below one: exact PASS')
if __name__=='__main__':
    main()

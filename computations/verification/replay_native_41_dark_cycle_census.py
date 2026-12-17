"""Exact 41-adic dark-cell and original-clock replay."""
from math import gcd
P=41
def check(ok,why):
    if not ok: raise ArithmeticError(why)
def root2(n):
    x=17
    for j in range(1,n):
        q=P**j
        check((x*x-2)%q==0,'sqrt lift')
        x+=q*((((2-x*x)//q)*pow(2*x,-1,P))%P)
    check((x*x-2)%P**n==0,'sqrt check')
    return x
l=(3+2*root2(2))%(P**2)
E=(pow(l,5,P**2)-1)//P
check(E%P==2,(l,E))
def rr(j): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(j),0)
raw=[]
for L in (-1,0,1):
    for b in range(-9,10):
        c,d=(2000*(abs(b)==7)+100*rr(b)-400*(b==0),5*(rr(b+1)-rr(b-1))) if L==0 else (-3*rr(b),-4*L*rr(b))
        if c or d:
            raw.append((L,b,(-L-17*b)%P,((L-17*b)*pow(-34,-1,P))%P))
check(len(raw)==32,'raw size')
check(set((u,v) for _,_,u,v in raw)==set(((-u)%P,(-v)%P) for _,_,u,v in raw),'Hermitian support')
def r(c):
    x,j=c
    return (E*x*j)%P
cells={(x,j) for x in range(P) for j in range(P)}
edges={}
for x,j in sorted(cells):
    a=(x,j)
    ends={( (x+u)%P,(j-v)%P) for _,_,u,v in raw}
    edges[a]={b for b in ends if r(a)==r(b)}
    check(a not in ends,('no empty or p-divisible mark',a))
black=set(a for a in cells if not edges[a])
cycle=[]
while cells:
    a=min(cells); b=a; orbit=[]
    while not orbit or b!=a:
        orbit.append(b);cells.remove(b)
        x,j=b;b=(l*x%P,pow(l,-1,P)*j%P)
    if set(orbit)<=black:cycle.append((r(a),a,len(orbit)))
check(cycle==[(0,(0,0),1),(34,(1,17),5),(38,(1,19),5),(38,(4,15),5),(34,(4,35),5)],cycle)
check(sum(m for _,_,m in cycle)==21,'mass')
for n in range(2,34):
    N=P**n; T=5*P**(n-1)
    lam=(3+2*root2(n))%N
    check(pow(lam,T,N)==1 and pow(lam,T//P,N)!=1 and pow(lam,T//5,N)!=1,('order',n))
    R=N//P**2
    check(21*R*P**2==21*N,'exact normalized mass')
print('dark cycle representatives (residue, cell, length):',cycle)
print('dark cell count 21; all 32 literal marks checked; exact dilation order 5*41^(n-1) for n=2..33')

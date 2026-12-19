"""Finite integer factorization and raw exact statuses; no asymptotic claim."""
from itertools import product
from math import prod
def check(ok):
    if not ok:
        raise ArithmeticError("mixed packet replay")
d=4
A=[[1+(2*x+3*y+x*y)%5 for y in range(d)] for x in range(d)]
B=[[1+(x+2*y+2*x*y)%7 for y in range(d)] for x in range(d)]
for modes,U,V in [('NDON',[1,2,3,1],[2,0,1,3]),('DNOD',[2,1,3,2],[0,2,1,0])]:
    def segment(i,j,x,y,wrong_top_veto=False):
        def go(t,a,b):
            if t==j:
                return A[a][y]*B[b][y]
            if modes[t]=='D':
                pairs=[(U[t],U[t])] if U[t]!=V[t] else []
            elif modes[t]=='O':
                pairs=[(z,z) for z in range(d) if z not in (U[t],V[t])]
            else:
                pairs=[(z,p) for z,p in product(range(d),repeat=2)
                       if z!=V[t] and p not in (z,U[t])
                       and (not wrong_top_veto or z!=U[t])]
            return sum(A[a][z]*B[b][p]*go(t+1,z,p) for z,p in pairs)
        return go(i,x,x)
    cuts=[j for j,c in enumerate(modes) if c=='D']
    check(all(U[j]!=V[j] for j in cuts))
    changed=False
    for x,y in product(range(d),repeat=2):
        dates=[-1]+cuts+[len(modes)]
        pins=[x]+[U[j] for j in cuts]+[y]
        pinned=prod(segment(dates[i]+1,dates[i+1],pins[i],pins[i+1])
                    for i in range(len(dates)-1))
        direct=segment(0,len(modes),x,y)
        check(direct==pinned)
        changed |= direct!=segment(0,len(modes),x,y,True)
    check(changed)
k,h,ell=1360,80,80
packets=[(10,'NDON'),(53,'DNOD')]
status={a+j:c for a,word in packets for j,c in enumerate(word)}
N={j for j,c in status.items() if c=='N'}
D={j for j,c in status.items() if c=='D'}
x=list(range(k))
for j in D:
    x[(j+ell)%k]=x[j]
x[10]=x[90]
y=[k+j if j in N else x[(j+ell*(j%h>=40))%k] for j in range(k)]
top=[0]*k
bottom=[0,0,0]
S=C=0
for j in range(k):
    a=(y[j]==x[j])
    b=(y[j]==x[(j+ell)%k])
    check(a+b==(0 if j in N else 2 if j in D else 1))
    S+=a; C+=b; top[j]+=a; top[(j+ell)%k]+=b; bottom[a+b]+=1
check(S==C==680 and bottom==[3,1354,3])
check([top.count(i) for i in range(3)]==[3,1354,3])
check(x[10]==x[90] and y[10]!=x[10])
print('32 exact mixed cap pin identities; both-shore 680/680, unequal local counts, legal nil top tie')

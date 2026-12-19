"""Finite exact controls for the half-turn pairings and seam phases.

No native Heisenberg-time coefficient is computed by this file.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def need(ok,name):
    if not ok:
        raise ArithmeticError(name)


def phase():
    specs=((F(0),0,0,F(0),F(0)),(F(1,2),1,-1,F(0),F(-1,4)),
           (F(0),2,-1,F(1,2),F(-3,2)),(F(1,2),3,-2,F(1,2),F(-13,4)))
    for q,l,s,p,phase0 in specs:
        need((l-2*q)/4==p and -q-l/2==s, "canonical fixed alias")
        need(-q*q/2-l*q/2-F(3*l*l,8)-s*q==phase0,"bare alias phase")
    for n in range(1,10):
        N=41**n
        need(N%8==1, "lattice congruence")
        need((N*(specs[1][4]-specs[3][4])).denominator==1,
             "same complex phase at seam")
        need((N*(specs[0][4]-specs[2][4]))%1==F(1,2),
             "opposite bare off-seam phases")
        p0=tuple((-3*N*l*l)%8 for l in range(4))
        need(p0==(0,5,4,5), "exact raw comb phases")
        need((N//2)/F(N)<F(1,2)<(N//2+1)/F(N), "physical split half grid")
    need(F(24306,125)!=F(24894,125),"distinct seam Hessian coefficients")
    return 54


def pairings():
    s=F(1,2)
    U=tuple(tuple(s*(-1)**((i&j).bit_count()) for j in range(4)) for i in range(4))
    d=len(U)
    inp=[(c,e) for c,e in product(range(d),repeat=2) if c!=e]
    K=lambda a,b,c,e:U[a][c]*U[b][e]*U[a][e]*U[b][c]
    value=sum(K(a,b,c,e) for a,b in inp for c,e in inp)/len(inp)
    need(value==F(-1,d),"exact strict swap sign")
    M=[[v*v for v in row] for row in U]
    D=lambda a,b,c,e:M[a][c]*M[b][e]
    need(all(sum(D(a,b,c,e) for c,e in inp)==1-F(1,d) for a,b in inp),
         "strict stay loss")
    for n in range(4,15):
        for j in range(1,n):
            word=(0,)*j+(1,)*(n-j)
            rotations={word[i:]+word[:i] for i in range(n)}
            need(len(rotations)==n,"root count for two switches")
    eps=F(1,16);r=F(1,4)
    T=((1-eps,-eps,r),(-eps,1-eps,r),(r,r,0))
    def mv(M,x): return tuple(sum(a*b for a,b in zip(row,x)) for row in M)
    for x in ((1,0,r),(0,1,r)):
        need(mv(T,x)==x,"exact dressed constant pairing")
    swapped=(0,1,r)
    need(mv(T,swapped)[0]==0, "positive Z bridge cancels direct negative swap")
    return 2+sum(n-1 for n in range(4,15))+3



def replica_coalescence():
    checks=0
    for q in range(2,7):
        total=0
        for pi in permutations(range(q)):
            if all(pi[(i+1)%q]==(pi[i]+1)%q for i in range(q)):
                total+=1
            for u,v in combinations(range(q),2):
                swap=lambda x: (v if x==u else u if x==v else x)
                rho=tuple(swap(j) for j in pi)
                merge=lambda x: min(u,v) if x in (u,v) else x
                yr=tuple(map(merge,rho)); yp=tuple(map(merge,pi))
                need(yr==yp,"transposition-compatible doubleton")
                for lag in range(q):
                    d0=sum(i!=pi[(i+lag)%q] for i in range(q))
                    d1=sum(i!=rho[(i+lag)%q] for i in range(q))
                    dz=sum(merge(i)!=yp[(i+lag)%q] for i in range(q))
                    need(dz<=d0 and dz<=d1,"coalescence only adds matches")
                    checks+=1
        need(total==q,"centralizer consists of cyclic powers")
        checks+=1
    return checks

if __name__=="__main__":
    print(f"{phase()} finite exact phase, Maslov-convention and seam-grid controls")
    print(f"{pairings()} finite exact root, strict and dressed overlap controls")
    print(f"{replica_coalescence()} exact replica coalescence and wrap controls")
    print("Toy controls only; no native Heisenberg trace computed.")

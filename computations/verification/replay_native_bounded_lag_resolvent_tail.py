"""Finite exact algebra replay in two prime fields and rational scalar guards."""
import json
from fractions import Fraction as Q

def need(ok):
    if not ok:
        raise ArithmeticError("exact replay failed")

def test(p, iunit, n):
    def tr(a): return list(map(list,zip(*a)))
    def mul(a,b):
        bt=tr(b)
        return [[sum(x*y for x,y in zip(row,col))%p for col in bt] for row in a]
    def ad(a,b,s=1):return [[(x+s*y)%p for x,y in zip(row,col)] for row,col in zip(a,b)]
    def ident(d):return [[int(x==y) for y in range(d)] for x in range(d)]
    def outer(a,b):return [[x*y%p for y in b] for x in a]
    def scl(a,k):return [[k*x%p for x in r] for r in a]
    vec=list(range(1,n+1));den=sum(x*x for x in vec);d_inv=pow(den,-1,p)
    H=[[(int(a==b)-2*d_inv*vec[a]*vec[b])%p for b in range(n)] for a in range(n)]
    A=[[x*(iunit if j==0 else -1 if j==1 else 1)%p for j,x in enumerate(row)] for row in H]
    Ac=[[x*(-iunit if j==0 else -1 if j==1 else 1)%p for j,x in enumerate(row)] for row in H]
    need(mul(A,tr(Ac))==ident(n))
    pairs=[(x,y,x,y) for x in range(n) for y in range(n)]+[(x,y,y,x) for x in range(n) for y in range(n) if x!=y]
    d=len(pairs);h=7
    I=[int((x,y)==(j,k)) for x,y,j,k in pairs]
    S=[int((x,y)==(k,j)) for x,y,j,k in pairs]
    SI=[(s-i*pow(n,-1,p))%p for s,i in zip(S,I)]
    proj=ad(ad(ident(d),scl(outer(I,I),pow(n*n,-1,p)),-1),scl(outer(SI,SI),pow(n*n-1,-1,p)),-1)
    need(mul(proj,proj)==proj and mul(proj,[[i] for i in I])==[[0] for _ in I] and mul(proj,[[s] for s in S])==[[0] for _ in S])
    powA=ident(n);powB=ident(n); C=[ident(d)]
    for r in range(1,h):
        powA=mul(powA,A);powB=mul(powB,Ac)
        a,b=powA,powB
        cr=[[a[x][u]*a[y][v]*b[j][w]*b[k][z]%p for u,v,w,z in pairs] for x,y,j,k in pairs]
        for x,(i,k,_,_) in enumerate(pairs):
            for y,(u,v,_,_) in enumerate(pairs):
                same_side=(x<n*n)==(y<n*n)
                expected=a[i][u]*a[k][v]*(b[i][u]*b[k][v] if same_side else b[i][v]*b[k][u])
                need(cr[x][y]==expected%p)
        need(mul(proj,cr)==mul(cr,proj))
        want=[[(a[i][u]*b[k][u])%p for u in range(n)] for i,k,_,_ in pairs[:n*n]]
        wantbar=[[(b[i][u]*a[k][u])%p for u in range(n)] for i,k,_,_ in pairs[:n*n]]
        need(mul(tr(wantbar),want)==ident(n))
        C.append(cr)
    Z=scl(ident(d),0)
    def inv(c):
        out=[ident(d)]
        for r in range(1,h):
            v=Z
            for j in range(1,r+1): v=ad(v,mul(c[j],out[r-j]),-1)
            out.append(v)
        return out
    def conv(c,g):
        ans=[]
        for r in range(h):
            v=Z
            for j in range(r+1):v=ad(v,mul(c[j],g[r-j]))
            ans.append(v)
        return ans
    full=inv(C);checks=0
    for marks in ([1],[1,2],[2,4]):
        Cs=[c if j in marks else Z for j,c in enumerate(C)]
        Cl=[Z if j in marks else c for j,c in enumerate(C)]
        L=inv(Cl); B=scl(ident(d),0)
        A0=[scl(x,-1) for x in conv(L,Cs)]
        kterm=L; summ=L[:]
        for k in range(1,h):
            kterm=conv(A0,kterm)
            summ=[ad(a,b) for a,b in zip(summ,kterm)]
            need(all(kterm[j]==Z for j in range(k*min(marks)) if j<h))
            checks+=1
        need(summ==full)
    return checks
# Both modular images preserve the exact identities being replayed:
# conjugate powers are computed from the opposite Gaussian sign, not by
# treating modular root of -1 as its own conjugate.
n=test(257,16,3)+test(17,4,3)
for j in range(10,31):
    # Explicit q=3*100*10^-50, h<N, k>=log N is conservatively >=j
    # at N=10^j. Use q<10^-47 and test the normalized rational bound.
    N=10**j; q=Q(3,10**48)
    need(24*N*q**j/(1-q)<Q(1,N**40))
c=Q(1,10000); tau=Q(1,10**80)
need(Q(700)*tau*(8/c)*(1+2/(5*c))**2<Q(9,10**66))
need(Q(9,10**66)<c/16)
need(20_000_000*5_000_000*tau+Q(80000,2**250)<Q(1,10**65))
print(json.dumps({"clock_polynomial_checks":n,"normalized_tail_guards":21,"anisotropic_scalar_guards":3,"arithmetic":"exact prime-field algebra and rational scalar guards"},separators=(",",":")))

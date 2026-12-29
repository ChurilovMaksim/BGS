"""Independent exact finite rejection, signed-coupling and one-query resolvent checks."""
import itertools as I, math, json, os, sys
from collections import Counter
from fractions import Fraction as F
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v: raise AssertionError('independent exact identity failed')
def cycles(pi):
    live=set(range(len(pi))); out=[]
    while live:
        j=min(live); blk=[]
        while j in live: live.remove(j); blk.append(j); j=pi[j]
        out.append(tuple(blk))
    return out
def parts(k):
    def go(a):
        if len(a)==k: yield tuple(a); return
        for j in range(2+max(a)): yield from go(a+[j])
    return list(go([0]))
def norm(a):
    d=dict(); return tuple(d.setdefault(v,len(d)) for v in a)
def induced(a,groups):
    b=list(a)
    for inds in groups:
        vals={b[j] for j in inds if j is not None}
        if vals:
            x=min(vals); b=[x if v in vals else v for v in b]
    return norm(b)
def rep(a):
    return [next(i for i,v in enumerate(a) if v==j) for j in range(max(a)+1)]
def multiply(A,B):
    return [[sum((a*r[j] for a,r in zip(row,B) if a),F(0)) for j in range(len(B))] for row in A]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def sub(A,B):return [[a-b for a,b in zip(row,r)] for row,r in zip(A,B)]
def inv(A):
    n=len(A); U=[a+e for a,e in zip(A,eye(n))]
    for j in range(n):
        i=next(i for i in range(j,n) if U[i][j]); U[j],U[i]=U[i],U[j]
        d=U[j][j]; U[j]=[x/d for x in U[j]]
        for i in range(n):
            if i!=j and U[i][j]:
                c=U[i][j]; U[i]=[x-c*y for x,y in zip(U[i],U[j])]
    return [r[n:] for r in U]
def elementary(a,pairs):
    # first elements of the original blocks occupy slots 0,...,h-1; permanent name elsewhere
    slots=rep(a)+[None]*(len(a)-len(rep(a))); b=list(a)
    for i,j in pairs:
        m,n=slots[i],slots[j]
        if m is None or n is None: continue
        v,w=b[m],b[n]; b=[v if x==w else x for x in b]; slots[j]=None
    return norm(b)
def long(k,pi):return len(cycles(tuple((v+1)%k for v in pi)))==1
def gweights(k,N):
    # all permutation laws by their outcome, not the long-cycle product formula
    P=[p for p in I.permutations(range(k)) if long(k,p)]
    W={p:F(1,N**(k-len(cycles(p)))) for p in P}; A=sum(W.values());return P,{p:x/A for p,x in W.items()},A
checks=Counter(); worst_second=F(); worst_fail=F(); nonzero=0
for k in range(2,8):
    for N in (9,41,97):
        P,W,A=gweights(k,N); law=Counter(); u={():F(1)}
        for j in range(k):
            nxt={}
            for pi,m in u.items():
                nxt[pi+(j,)]=m*N/(N+j)
                for i in range(j):
                    b=list(pi)+[pi[i]];b[i]=j;nxt[tuple(b)]=m/(N+j)
            u=nxt
        check(sum(u.values())==1);acc=sum(u[p] for p in P)
        check(acc==A/math.prod(1+F(j,N) for j in range(k)));checks['individual_rejection_probabilities']+=len(P)
        for p in P:
            check(u[p]/acc==W[p]);law[k-len(cycles(p))]+=W[p]
        den=law[0]; b=[1/den]
        for j in range(1,63):
            b.append(-sum((law[h]*b[j-h] for h in range(1,min(k-1,j)+1)),F())/den)
            check(b[j]==0 if j%2 else b[j]*((-1)**(j//2))>=0)
            checks['reciprocal_coefficients']+=1
        Gi=sum(v*(-1)**(j//2) for j,v in law.items()); check(Gi>0)
        check(sum(abs(t) for t in b)<=1/Gi)
        # Exact deterministic oracle comparing empirical conditional mean: anisotropic signed per-permutation datum
        C={p:F(1+sum((i+1)*(v+2) for i,v in enumerate(p))%17-8,10*N**(k-len(cycles(p)))) for p in P}
        check(sum(W[p]*(N**(k-len(cycles(p))))*C[p] for p in P)==sum(C.values())/A);checks['scaled_terminal_expectations']+=1
for k in (3,4):
    types=parts(k); index={a:i for i,a in enumerate(types)};sz=len(types);pairs=list(I.combinations(range(k),2)); maps=list(I.permutations(range(k)))
    for N in (9,41,97):
        P,W,A=gweights(k,N); D=Counter()
        for p,w in W.items(): D[k-len(cycles(p))]+=w
        K=[[F(0)]*sz for _ in types];T=[[F(0)]*sz for _ in types]
        joint=[];pmax=F()
        for i,a in enumerate(types):
            h=max(a)+1; base=rep(a)+[None]*(k-h)
            for e in pairs:K[i][index[elementary(a,[e])]]+=F(1,len(pairs))
            J=Counter()
            for p,w in W.items():
                cc=cycles(p);d=k-len(cc); match=all(len(c)<=2 for c in cc)
                act=Counter(index[induced(a,[[base[q[t]] for t in c] for c in cc])] for q in maps)
                iid=Counter();coll=Counter()
                for seq in I.product(pairs,repeat=d):
                    j=index[elementary(a,seq)]; iid[j]+=1
                    if len({v for e in seq for v in e})<2*d: coll[j]+=1
                    checks['iid_matching_fiber_enumerations']+=1
                den=len(pairs)**d; bad=sum(coll.values())
                for x,c in act.items():
                    wt=w*c/len(maps);T[i][x]+=wt
                    if match:J[x,x]+=wt*F(den-bad,den)
                    for y,m in (coll if match else iid).items():J[x,y]+=wt*F(m,den)
            check(sum(J.values())==1);pmax=max(pmax,sum(m for (x,y),m in J.items() if x!=y));joint.append(J)
        GK=eye(sz);power=eye(sz)
        GK=[[D[0]*t for t in row] for row in GK]
        for d in range(1,max(D)+1):
            power=multiply(power,K)
            if D[d]: GK=[[x+D[d]*y for x,y in zip(r,s)] for r,s in zip(GK,power)]
        for i,J in enumerate(joint):
            for j in range(sz):
                xm=sum(v for (x,y),v in J.items() if x==j);ym=sum(v for (x,y),v in J.items() if y==j)
                check(xm==T[i][j] and ym==GK[i][j])
                # independent signed +/-2 coin branch; no query on equality, exact signed mean and conditional square
                check(sum((v*((x==j)-(y==j)) for (x,y),v in J.items()),F())==(T[i][j]-GK[i][j]))
                checks['joint_kernel_marginal_and_signed_coordinates']+=1
            q=sum(v for (x,y),v in J.items() if x!=y);check(sum(4*v for (x,y),v in J.items() if x!=y)==4*q)
        S=inv(GK); R=sub(T,GK); Tinv=inv(T); Id=eye(sz)
        RS=multiply(R,S); qmat=[[-v for v in r] for r in RS]
        partial=[r[:] for r in S]; left=[r[:] for r in S]
        for d in range(1,5):
            left=multiply(left,qmat);partial=[[v+w for v,w in zip(r,z)] for r,z in zip(partial,left)]
            # (T^-1 - partial) T = S(-RS)^(d+1)S^-1; checks order, all off-diagonal entries too.
            lhs=multiply(sub(Tinv,partial),T);rhs=multiply(multiply(left,qmat),GK)
            check(lhs==rhs);checks['full_resolvent_tail_entries']+=sz*sz
        nonzero+=sum(v!=0 for r in R for v in r)
        invabs=1/sum(v*(-1)**(j//2) for j,v in D.items())
        worst_second=max(worst_second,8*pmax*invabs**2);worst_fail=max(worst_fail,pmax)
        check(8*pmax*invabs**2<1)
        row=max(Tinv,key=lambda a:sum(abs(z) for z in a));signs=[int(v>0)-int(v<0) for v in row]
        check(sum(v*z for v,z in zip(row,signs))**2==max(sum(abs(v) for v in r)**2 for r in Tinv))
        for t in (F(1,2),F(2,3),F(3,4)):
            rat=4*pmax*invabs**2/t
            if rat<1:
                direct=sum((invabs**2*(4*pmax*invabs**2)**j/((1-t)*t**j) for j in range(10)),F())
                closed=invabs**2/((1-t)*(1-rat));check(direct==closed*(1-rat**10))
                checks['optimized_roulette_and_ambient_lower']+=1
print(json.dumps(dict(**checks,nonzero_correction_entries=nonzero,maximum_tested_failure_probability=str(worst_fail),maximum_tested_second_moment_ratio=str(worst_second),status="PASS"),sort_keys=True,indent=2))

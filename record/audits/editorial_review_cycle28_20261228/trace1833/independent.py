"""Independent rational controls for TRACE1833 finite interfaces.
No native spectral values or asymptotic claims measured."""
from fractions import Fraction as F
from itertools import product
from random import Random
def req(x):
    if not x: raise RuntimeError("failed check")
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def tr(a):return tuple(zip(*a))
def mat(n,m,fn):return tuple(tuple(F(fn(i,j)) for j in range(m)) for i in range(n))
def ident(n):return mat(n,n,lambda i,j:i==j)
def plus(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def minus(a,b):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def mul(a,b):return tuple(tuple(b*x for x in r) for r in a)
def hs(a):return sum(x*x for r in a for x in r)
def rot(n,i,j,m):
    a=[list(r) for r in ident(n)];c=F(m*m-1,m*m+1);s=F(2*m,m*m+1)
    a[i][i]=a[j][j]=c;a[i][j]=-s;a[j][i]=s
    return tuple(map(tuple,a))
def mp(a,h):
    out=ident(len(a))
    for _ in range(h):out=mm(out,a)
    return out
def pin(n,r):return mat(n,n,lambda i,j:i==j and i<r)
def dot(a,b):return sum(x*y for r,s in zip(a,b) for x,y in zip(r,s))
count=0
def ck(x):
    global count
    req(x);count+=1
# Time-tapered family with genuine hard losses, noncommuting internal rotation,
# signed witness dates chosen independently of taper t.
n=4;I=ident(n);P=pin(n,2); K=minus(I,P)
frames=[]
for w,V in [(F(1,7),I),(F(2,7),mm(rot(n,0,3,3),rot(n,1,2,7))),(F(4,7),mm(rot(n,0,1,4),rot(n,2,3,6)))]:
    for z in tr(V):frames.append((w,tuple((x,) for x in z)))
s=F(1,2)
scenarios=0; both_signs=0; nonzero=0
for k,ell,m in product((9,13),(3,5),(12,16,20)):
    U=mm(mm(rot(n,0,2,k),rot(n,1,3,k+1)),rot(n,0,1,ell));ck(mm(tr(U),U)==I)
    # ||P U P x|| >= min cosine ||x||, hence final Gram bound for every column.
    c=F(k*k-1,k*k+1);ck(c**m>=s)
    D=mm(P,mm(U,P));X=mat(n,2,lambda i,j:i==j)
    M=2; V=[X]
    for _ in range(m):V.append(mm(D,V[-1]))
    W=[mm(K,mm(U,v)) for v in V[:-1]]; e=[hs(w) for w in W]
    ck(sum(e)==M-hs(V[-1]));ck(sum(e)<=M*(1-s*s));ck(all(dot(w,v)==0 for w,v in zip(W,V[1:])))
    l=m//4;b=[max(0,l-abs(t-2*l)) for t in range(m+1)]; B=sum(x*x for x in b)
    ck(B==F(2*l**3+l,3));ck(sum((b[t+1]-b[t])**2 for t in range(m))==2*l)
    a2=[F(x*x,B) for x in b];wmax=max(a2);Z=sum(a2[t]*hs(V[t])/M for t in range(m+1))
    ck(s*s<=Z<=1);ck(wmax<=F(8,m))
    # Purification defect before normalization; exact orthogonality of W and V.
    tv=sum(hs(plus(mul(W[t],b[t]),mul(V[t+1],b[t]-b[t+1]))) for t in range(m))
    ck(tv==sum(b[t]**2*e[t]+(b[t]-b[t+1])**2*hs(V[t+1]) for t in range(m)))
    ck(F(tv,B)/(M*Z)<=(wmax*(1-s*s)+F(2*l,B))/Z)
    ts=[t for t in range(m+1) if b[t]]
    for h in range(l+1):
        ck(all(0<=t-h<=t+h<=m for t in ts))
        # Test both literal uncompressed signed telescopes at all available dates.
        for t in ts:
            for j in range(h+1):
                fw=mm(mp(tr(U),j),V[t+j]);bw=mm(mp(U,j),V[t-j])
                for a in range(1,j+1):
                    fw=plus(fw,mm(mp(tr(U),a),W[t+a-1]))
                    bw=minus(bw,mm(mp(U,a-1),W[t-a]))
                ck(fw==V[t]==bw)
        dates=tuple(range(-h,h+1))
        propagated={j:mp(U,j) if j>=0 else mp(tr(U),-j) for j in dates}
        leak=[[hs(mm(P,mm(propagated[j],z))) for j in dates] for _,z in frames]
        for eps,mode in product((F(0),F(1,16),F(1,4),F(3,4)),range(3)):
            selected=[]
            for (w,z),ls in zip(frames,leak):
                avail=[j for j,kj in zip(dates,ls) if kj<=eps]
                if avail:
                    j=avail[0] if mode==0 else avail[-1] if mode==1 else avail[len(avail)//2]
                    selected.append((w,z,j))
            mass=F(0);bgt=F(0)
            for t in ts:
                actual=sum(w*hs(mm(tr(V[t]),z)) for w,z,j in selected)
                first=sum(w*hs(mm(tr(V[t+j]),mm(propagated[j],z))) for w,z,j in selected)
                ck(first<=n*eps)
                # Shared-prefix bound at the fixed date, both signs separately.
                err=F(0)
                for a in range(1,h+1):
                    f=mm(mp(tr(U),a),W[t+a-1]);back=mm(mp(U,a-1),W[t-a])
                    fe=sum(w*hs(mm(tr(f),z)) for w,z,j in selected if j>=a)
                    be=sum(w*hs(mm(tr(back),z)) for w,z,j in selected if -j>=a)
                    ck(fe<=e[t+a-1] and be<=e[t-a]);err+=fe+be
                ck(actual<=2*first+2*h*err<=2*n*eps+2*h*sum(e[t-h:t+h]))
                mass+=a2[t]*actual/(M*Z);bgt+=a2[t]*sum(e[t-h:t+h])
            ck(bgt<=2*h*wmax*sum(e))
            ck(mass<=F(2*n)*eps/(M*Z)+F(4*h*h)*wmax*(1-s*s)/Z)
            scenarios+=1;nonzero+=mass>0; both_signs+=any(j<0 for _,_,j in selected) and any(j>0 for _,_,j in selected)
print(f'taper: {count} exact checks, {scenarios} assigned signed witness scenarios, {nonzero} nonzero masses, {both_signs} both signs; actual taper loss and double-time overlap')

# Genuine stationary nonreversible rational Markov model and noncommuting unitary
# v-cylinder cocycle. This checks full predecessor chronological sums, not just
# one-step Jensen. No model is claimed to represent native Parry data.
pi=(F(1,2),F(1,3),F(1,6));A=range(3)
flow=tuple(tuple(pi[i]*pi[j]+(F(1,36) if (j-i)%3==1 else -F(1,36) if (j-i)%3==2 else 0) for j in A) for i in A)
p=tuple(tuple(flow[i][j]/pi[i] for j in A) for i in A)
r=tuple(tuple(flow[i][j]/pi[j] for i in A) for j in A) # r[terminal][predecessor]
ck(all(sum(row)==1 for row in p) and all(sum(row)==1 for row in r))
ck(any(flow[i][j]!=flow[j][i] for i,j in product(A,repeat=2)))
U=(ident(3),rot(3,0,1,3),rot(3,1,2,5))
def G(word):
    # depends on oldest and terminal symbols, noncommuting
    return mm(U[word[0]],U[word[-1]])
def wgt(w):
    q=pi[w[0]]
    for x,y in zip(w,w[1:]):q*=p[x][y]
    return q
rng=Random(1833);neg_forward=neg_reverse=neg_order=0;cases=0;start=count
for mem in (1,2,3):
    words=list(product(A,repeat=mem)); weights={w:wgt(w) for w in words}
    ck(sum(weights.values())==1)
    def step(f,wrong=False):
        out={}
        for w in words:
            q=mat(3,1,lambda i,j:0)
            for i in A:
                v=mm(G((i,)+w),f[((i,)+w)[:mem]])
                q=plus(q,mul(v,p[w[0]][i] if wrong else r[w[0]][i]))
            out[w]=q
        return out
    def norm(f):return sum(weights[w]*hs(f[w]) for w in words)
    for _ in range(8):
        f={w:mat(3,1,lambda i,j:F(rng.randint(-7,7),7)) for w in words}
        z=step(f);ck(norm(z)<=norm(f))
        var=F(0)
        for w in words:
            for i in A:
                v=mm(G((i,)+w),f[((i,)+w)[:mem]])
                var+=weights[w]*r[w[0]][i]*hs(minus(v,z[w]))
        ck(var==norm(f)-norm(z))
        neg_forward+=any(step(f,True)[w]!=z[w] for w in words)
        for t in range(1,4):
            if t>1:z=step(z)
            for w in words:
                full=mat(3,1,lambda i,j:0);bad=full;bad2=full
                for prefix in product(A,repeat=t):
                    seq=prefix+w
                    probability=F(1)
                    for k in range(t):probability*=r[seq[k+1]][seq[k]]
                    mat_order=ident(3);reverse=ident(3)
                    for k in range(t):
                        a=G(seq[k:k+mem+1]);mat_order=mm(a,mat_order);reverse=mm(reverse,a)
                    vec=f[seq[:mem]]
                    full=plus(full,mul(mm(mat_order,vec),probability))
                    bad=plus(bad,mul(mm(reverse,vec),probability))
                ck(z[w]==full)
                neg_order+=bad!=full;cases+=1
    ck(all(weights[w]>0 for w in words))
ck(neg_forward>0 and neg_order>0)
print(f'Parry: {count-start} exact checks, {cases} multi-step conditional sums; wrong Markov orientation rejected {neg_forward} times, wrong noncommuting chronological order rejected {neg_order} times')
# Shift need not be dispensable: D zero, L a finite unilateral shift.
for d in range(2,10):
    L=mat(d,d,lambda i,j:i==j+1)
    # compression D on first coordinate: zero; shifted nilpotence only after burn.
    ck(hs(L)>0 and hs(mp(L,d))==0)
# Exterior cutoff diagonal family; exact products and N dimension exponents.
for q in range(1,9):
    for b in (F(1,2),F(2,3)):
        for t in range(1,12):
            # worst-case q singular values 1 and q at b: sigma_2q <= b^(t/2)
            ck((b**t)**(2*q)<=b**(t*q))
print(f'PASS total {count} exact checks, shift negative tests and exterior arithmetic. No native spectral values or full BGS claim.')

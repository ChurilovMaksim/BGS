"""Interleaved eight-cut winding: finite and exact checks.

All arithmetic uses Python integers. The physical transfer, coding asymptotics
and no-self-track estimate are NOT machine proved by this replay.
Run with assertions enabled; standard library only.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from functools import lru_cache
from itertools import product
from math import gcd

I=(1,0,0,1)
L=(3,-4,-2,3)
LI=(3,4,2,3)
O=(0,0,0,0)
E=(1,0)
F=(0,1)

def add(A,B):return tuple(x+y for x,y in zip(A,B))
def sub(A,B):return tuple(x-y for x,y in zip(A,B))
def sc(k,A):return tuple(k*x for x in A)
def dv(A,k):
    assert all(x%k==0 for x in A)
    return tuple(x//k for x in A)
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mv(A,v):
    a,b,c,d=A;x,y=v
    return (a*x+b*y,c*x+d*y)
def tr(A):a,b,c,d=A;return(a,c,b,d)
def det(A):a,b,c,d=A;return a*d-b*c
def adj(A):a,b,c,d=A;return(d,-b,-c,a)
def mod(v,k):return tuple(x%k for x in v)
def cen(v,k):return tuple((x+k//2)%k-k//2 for x in v)
def norm(v):return max(map(abs,v))

@lru_cache(None)
def power(n):
    if n==0:return I
    if n==1:return L
    if n==-1:return LI
    h=power(n//2)
    return mm(mm(h,h),L) if n%2 else mm(h,h)
def ret(n):return sub(power(n),I)


from math import isqrt
from collections import Counter
from itertools import permutations

def tsum(ts):
    it=iter(ts)
    z=next(it)
    for term in it:z=add(z,term)
    return z

def bez2(i,j):
    u,v,s,t=I,O,O,I
    while i!=j:
        if i<j:i,j,u,v,s,t=j,i,s,t,u,v
        i-=j
        u,v=sub(u,mm(power(i),s)),sub(v,mm(power(i),t))
    return i,u,v

def bez(exps,shifts,signs):
    g=exps[0]; U=[I]
    for e in exps[1:]:
        g,A,B=bez2(g,e)
        U=[mm(A,x) for x in U]+[B]
    return g,[sc(k,mm(x,power(-t))) for x,t,k in zip(U,shifts,signs)]

def cyclic(seq):
    x=0;z=[]
    for i in seq:z.append(x);x+=i
    return z

def cycle(n):
    k=n//2
    z=[];i=k
    while i not in z:z.append(i);i=(i+k+1)%n
    return z

assert cycle(8)==[4,1,6,3,0,5,2,7] and len(cycle(6))==3

@lru_cache(None)
def matrices(lens):
    a,b,c,d,e,f,g,h=lens
    ts=cyclic(lens)
    p=[ts[i+4]-ts[i] for i in range(4)]
    q=[e+b+g+d,b+g+d+a,g+d+a+f,d+a+f+c]
    s=[a+f+c,f+c,c,0]
    G,U=bez(p,ts[:4],[1]*4)
    G2,V=bez(q,s,[1,-1,1,-1])
    assert G==G2
    D=ret(G)
    def coeff(i,x,t):
        return dv(sc(i,mm(mm(power(t),ret(x)),adj(D))),det(D))
    C=[coeff(1,p[i],ts[i]) for i in range(4)]
    B=[coeff((-1)**i,q[i],s[i]) for i in range(4)]
    dot=lambda X,Y:tsum(mm(x,y) for x,y in zip(X,Y))
    assert dot(U,C)==dot(B,V)==I
    assert dot(B,C)==O
    # Exhibit an integral right inverse for B on ker U.
    Z=[sub(v,mm(c,dot(U,V))) for v,c in zip(V,C)]
    assert dot(U,Z)==O and dot(B,Z)==I
    return ts,p,G,D,U,C,B

def centered_root(x,k,m,T):
    # Approximate target x/k at middle time T//2 on a balanced periodic lattice.
    h=T//2
    J=mm(ret(m),power(-(m//2)))
    y=mv(J,mv(power(h),x))
    n=tuple((z+k//2)//k for z in y)
    M=-det(J)
    assert M>0
    return mod(sc(-1,mv(power(-h),mv(adj(J),n))),M),M


def round_unstable(v):
    x,y=v
    def rnd(a,b):
        # nearest integer to (a+b sqrt(2))/4
        f=isqrt(2*b*b)
        if b<0:f=-f-1
        return (a+2+f)//4
    return rnd(2*x,-2*y),rnd(2*y,-x)

def paired_seed(lens,z0,z2,zmid):
    a,b,c,d,e,f,g,h=lens
    assert a==e and c==g
    ts,p,G,D,U,C,B=matrices(lens)
    W=p[0]+f-G
    j0=mv(power(a//2),z0)
    j2=mv(power(c//2),z2)
    if f==b:
        K=add(mv(power(b),j0),mv(power(b//2),zmid))
    else:
        Kstar=sub(mv(mm(power(-a),C[2]),j0),mv(mm(power(-c),C[0]),j2))
        K=mv(power(W//2),add(round_unstable(mv(power(-(W//2)),Kstar)),zmid))
    # Solve all affine endpoint constraints via two-coordinate Bezout.
    g0,A,R=bez2(p[0],p[2])
    R=mm(R,power(-a-b))
    assert g0==G and add(mm(A,C[0]),mm(R,C[2]))==I
    V0=mv(R,K);V2=sc(-1,mv(A,K))
    offsets=[V0,sub(mv(power(a),V0),j0),V2,sub(mv(power(c),V2),j2)]
    # Choose the least-squares rational center in dimension 2.
    J=tsum(mm(tr(Q),Q) for Q in C)
    k=det(J)
    rhs=tsum(mv(tr(Q),v) for Q,v in zip(C,offsets))
    t=sc(-1,mv(adj(J),rhs))
    x=mv(adj(D),t); k*=det(D)
    if k<0:x,k=sc(-1,x),-k
    # An additional small nonzero label offset.
    T=ts[-1];scale=65536*(power((T+1)//2)[0]*2)
    x=add(sc(scale,x),sc(k,mv(power(-(T//2)),(1,-1))))
    return centered_root(x,k*scale,sum(lens),T),(j0,K,j2)

def test(lens,root,expected=None):
    X,M=root
    ts,p,G,D,U,C,B=matrices(lens)
    a,b,c,d,e,f,g,h=lens;m=sum(lens)
    assert mod(mv(ret(m),X),M)==(0,0)
    v=[cen(mv(mm(C[i],D),X),M) for i in range(4)]
    r=max(map(norm,v))
    if r*128>M:return None
    t=tsum(mv(y,z) for y,z in zip(U,v))
    assert mod(sub(t,mv(D,X)),M)==(0,0)
    k=[dv(sub(v[i],mv(C[i],t)),M) for i in range(4)]
    H=dv(tsum(mv(y,z) for y,z in zip(B,v)),M)
    assert tsum(mv(y,z) for y,z in zip(U,k))==(0,0)
    assert tsum(mv(y,z) for y,z in zip(B,k))==H
    # Check all reduced pair minors and the connectivity obstruction.
    edges=set()
    for i in range(4):
        for j in range(i+1,4):
            gij=gcd(p[i],p[j])
            D2=ret(gij)
            R=dv(mm(D2,adj(D)),det(D))
            raw=dv(sub(mv(C[j],v[i]),mv(C[i],v[j])),M)
            reduced=dv(mv(adj(R),raw),det(R))
            W=ts[j+4]-ts[i]-gij
            if reduced!=(0,0):
                assert abs(2*reduced[1]**2-reduced[0]**2)>=1
                assert 72*(power(W)[0]+power(W)[3])*r*r>=M*M
            else:edges.add((i,j))
    assert (len(edges)==6)==all(u==(0,0) for u in k)
    for i,j,z in permutations(range(4),3):
        if tuple(sorted((i,j))) in edges and tuple(sorted((j,z))) in edges:
            assert tuple(sorted((i,z))) in edges
    if H!=(0,0):assert len(edges)<=3
    # Independent shadow from reordered dates.
    xs=[X]
    for _ in range(m-1):xs.append(mod(mv(L,xs[-1]),M))
    word=sum((xs[ts[i]:ts[i]+lens[i]] for i in cycle(8)),[])
    defects=[cen(sub(word[(j+1)%m],mv(L,word[j])),M) for j in range(m)]
    wanted=[(0,0)]*m
    j=0
    for i,ii in zip(cycle(8),(-1,2,-3,-4,1,-2,3,4)):
        j+=lens[i];wanted[j-1]=sc(1 if ii>0 else -1,v[abs(ii)%4])
    assert defects==wanted
    y=(0,0)
    for z in defects:y=add(mv(L,y),z)
    e0=dv(mv(adj(ret(m)),y),det(ret(m)))
    Y=mod(add(word[0],e0),M)
    assert mv(ret(m),add(v[0],e0))==sc(M,mv(mm(power(h),D),H))
    assert (Y==X)==(H==(0,0))
    y=Y;ee=e0
    for z,u in zip(word,defects):
        assert norm(ee)*32<=M and mod(add(z,ee),M)==y
        ee=sub(mv(L,ee),u);y=mod(mv(L,y),M)
    assert y==Y and ee==e0
    if a==e and c==g:
        j0=dv(sub(mv(power(a),v[0]),v[1]),M)
        j2=dv(sub(mv(power(c),v[2]),v[3]),M)
        K=dv(sub(mv(C[2],v[0]),mv(C[0],v[2])),M)
        if expected is not None:assert expected==(j0,K,j2)
        assert mv(D,H)==add(mv(mm(power(f+c),ret(p[0])),j0),mv(ret(p[2]),j2))
        assert (H==(0,0))==(j0==j2==(0,0))
        if f==b:
            assert H==add(mv(power(b+c),j0),j2)
            assert K==add(mv(power(b),j0),dv(sub(mv(power(b),v[1]),v[2]),M))
    return (any(z!=(0,0) for z in k),H!=(0,0),Y!=X and Y in xs,X!=(0,0),all(z!=(0,0) for z in v))

def bare_suite():
    count=0
    for v in product((1,2,4),repeat=7):
        matrices(v+(17,))
        count+=1
    print('symbolic_matrix_schedules',count)
    blank=(0,0);counter=Counter()
    for a,b,c,d,f in product((1,11,17),(1,12),(1,13,16),(1,13),(1,2,12,15)):
        lens=(a,b,c,d,a,f,c,35)
        for z0,z2,zmid in product((blank,E) if a>1 else (blank,), (blank,F) if c>1 else (blank,), (blank,E) if f!=b or b>1 else (blank,)):
            root,planted=paired_seed(lens,z0,z2,zmid)
            result=test(lens,root,planted)
            if result is None:counter['skipped']+=1;continue
            internal,out,rot,source,both=result
            counter['checked']+=1
            counter['nonzero_source']+=source;counter['all_jumps_nonzero']+=both
            counter['aligned']+=not out;counter['alternate_rotation']+=rot
            counter['equal_lags' if f==b else 'mixed_lags']+=1
            if internal and not out:counter['invisible_equal' if f==b else 'invisible_mixed']+=1
            if out and not rot:counter['distinct_equal' if f==b else 'distinct_mixed']+=1
    print('rational_periodic_roots',dict(sorted(counter.items())))
    assert all(counter[k]>0 for k in ('invisible_equal','invisible_mixed','distinct_equal','distinct_mixed'))

witness_den=457450618501480417489501786694529290962
witness_data=[
(1,(116203845610061902555830842388217004344,10328249891865504270474562777921918111),(116251937557722391227900628626082276434,10294243749554304210900652483419890305)),
(2,(27617797505377586710088370024626813583,106963834852042063084334480390555247738),(27796079491339920626251961011148263037,106837770450804691898502380220416052360))]
def pieces(v):
    m=len(v)
    return sum((v[(i+1)%m]-v[i]-1)%m!=0 for i in range(m))

def periodic_witnesses():
    for f,X,Y in witness_data:
        lens=(10,1,10,10,10,f,10,50-f)
        M=witness_den
        assert test(lens,(X,M))==(True,True,False,True,True)
        sx=[mod(mv(power(i),X),M) for i in range(101)]
        sy=[mod(mv(power(i),Y),M) for i in range(101)]
        assert len(set(sx+sy))==202
        assert mod(mv(L,sx[-1]),M)==X and mod(mv(L,sy[-1]),M)==Y
        ts=cyclic(lens)
        source_arcs=[list(range(t,t+k)) for t,k in zip(ts,lens)]
        perm=sum((source_arcs[i] for i in cycle(8)),[])
        assert pieces(perm)==8
        assignments=[[i for i in range(101) if 1024*norm(cen(sub(y,sx[i]),M))<=M] for y in sy]
        margin=min(abs(1024*norm(cen(sub(x,y),M))-M) for x in sx for y in sy)
        assert 10000*margin>1024*M
        assert all(i in choices for i,choices in zip(perm,assignments))
        # Verify the computed Y really is the unique close shadow of this reordering:
        # tolerance 1/1024, ||L||_infty=7, so any two allowed trajectories give
        # a boundary-free linear difference at every date and hence coincide.
        i=perm.index(ts[1]);j=perm.index(ts[5])
        perm[i],perm[j]=perm[j],perm[i]
        assert pieces(perm)==(4 if f==1 else 7)
        assert all(i in choices for i,choices in zip(perm,assignments))
        hist=Counter();trial=[-1]*101
        order=sorted(range(101),key=lambda j:len(assignments[j]))
        def go(k,used):
            if k==len(order):
                hist[pieces(trial)]+=1
                return
            j=order[k]
            for i in assignments[j]:
                if not used>>i&1:
                    trial[j]=i
                    go(k+1,used|(1<<i))
        go(0,0)
        best=min(hist)
        print('exact bare period 101: f',f,'bijections',sum(hist.values()),'minimum',best,'attained',hist[best])
        assert best==(4 if f==1 else 7)
# Exact Haar volume check in Q(sqrt(2)). A sum of disjoint rectangle areas,
# not a grid sample. A pair (i,j) represents i+j*sqrt(2) with common denominator.
def quadprod(x,y):
    i,j=x;k,l=y
    return (i*k+2*j*l,i*l+j*k)
def qpos(x):
    i,j=x
    if i>=0:return j>=0 and i+j>0 or j<0 and i*i>2*j*j
    return j>0 and i*i<2*j*j
def qless(x,y):
    return qpos(sub(y,x))
def eigval(A):
    a,b,c,d=A
    assert a==d and b==2*c
    return (a,-c)
def tracepow(k):
    return 2*power(k)[0]

def candidates(n,R,target=(0,0)):
    # |k_s|<=1.5/R, |k_u-target_u|<=1.5*lambda^n/R.
    # After inverse balancing, round the unstable-only center, then enumerate
    # y=s+u and x+sqrt(2)y=2sqrt(2)s with integer outward margins.
    j=n//2
    z=round_unstable(mv(power(-j),target))
    s=tracepow(j)
    boundy=3*(s+tracepow(n-j))//(2*R)+3
    boundx=9*s//(2*R)+4
    for y in range(-boundy,boundy+1):
        center=isqrt(2*y*y)*(-1 if y>0 else 1)
        for x in range(center-boundx,center+boundx+1):
            yield mv(power(j),(x+z[0],y+z[1]))

def one_offset_ok(n,R,v):
    # Necessary by |lambda^{-n} v_start-v_end|_s and analogous unstable.
    x,y=v
    for sign in (-1,1):
        raw=(2*R*y,sign*R*x)
        bound=sc(4,add((1,0),eigval(power(-n if sign>0 else n))))
        if qless(bound,raw) or qless(bound,sc(-1,raw)):return False
    return True

def volume(a,b,c,d,f,R):
    lens=(a,b,c,d,a,f,c,35)
    ts,p,G,D,U,C,B=matrices(lens)
    W=p[0]+f-G
    _,S,T=bez2(p[0],p[2])
    T=mm(T,power(-a-b))
    den=4*R*det(C[0])*det(C[2])
    coeff=[]
    for A in C:
        i,j=eigval(A)
        q=den//(4*R*det(A))
        assert i*i-2*j*j==det(A) and q*4*R*det(A)==den
        coeff.append(((q*i,q*j),(q*i,-q*j)))
    def rectangle_width(offsets,which):
        lo=hi=None
        for line,(x,y) in zip(coeff,offsets):
            w=line[which]
            k=-R*x if which==0 else R*x
            a1=quadprod((-4-2*R*y,k),w)
            a2=quadprod((4-2*R*y,k),w)
            if lo is None or qless(lo,a1):lo=a1
            if hi is None or qless(a2,hi):hi=a2
            if not qless(lo,hi):return (0,0)
        return sub(hi,lo)
    aa=[x for x in candidates(a,R) if one_offset_ok(a,R,x)]
    cc=[x for x in candidates(c,R) if one_offset_ok(c,R,x)]
    counts=Counter();tot=(0,0);off=(0,0)
    for j0,j2 in product(aa,cc):
        target=sub(mv(mm(power(-a),C[2]),j0),mv(mm(power(-c),C[0]),j2))
        for K in candidates(W,R,target):
            v0=mv(T,K);v2=sc(-1,mv(S,K))
            offsets=(v0,sub(mv(power(a),v0),j0),v2,sub(mv(power(c),v2),j2))
            stable=rectangle_width(offsets,0)
            if stable==(0,0):continue
            unstable=rectangle_width(offsets,1)
            if unstable==(0,0):continue
            area=quadprod((0,2),quadprod(stable,unstable))
            assert qpos(area)
            tot=add(tot,area)
            if j0!=(0,0) or j2!=(0,0):
                counts['active']+=1
                off=add(off,area)
            elif K!=(0,0):counts['hidden']+=1
            else:counts['zero']+=1
    assert counts['zero']==1
    # Compare exactly with r^2 times the three factors r^2+lambda^-ell.
    scale=(1,0)
    for n in (a,c,W):
        scale=quadprod(scale,add((1,0),sc(R*R,eigval(power(-n)))))
    target=sc(den*den,scale)
    assert qless(target,sc(4096*R**8,tot)) and qless(sc(R**8,tot),sc(4096,target))
    for label,w in [('total',tot),('active',off)]:
        lo,hi=0,10**18
        while hi-lo>1:
            mid=(hi+lo)//2
            if qless(sc(10**18,w),(mid*den*den,0)):hi=mid
            else:lo=mid
        print(label,'floor(area * 10^18)',lo,end='; ')
    print('gaps',(a,b,c,d,f),'R',R,'W',W,dict(counts))
    return counts

def volume_suite():
    for params in [(3,1,1,1,1,32),(3,1,1,1,2,32),
                   (1,3,1,1,3,32),(1,3,1,1,4,32),
                   (2,1,2,1,1,12),(2,1,2,1,2,12)]:
        counts=volume(*params)
        if params[0]==1:assert counts['hidden']>0 and counts['active']==0
        else:assert counts['active']>0
def arcs(gaps):
    out=[]
    n=0
    for g in gaps:
        out.append(list(range(n,n+g)))
        n+=g
    return out

def enum(gaps,kinds,selector):
    p=arcs(gaps)
    order=[4,1,6,3,0,5,2,7]
    word=sum((p[i] for i in order),[])
    m=len(word)
    fixed={word.index(p[i][selector(i)]):p[i][selector(i)] for i in kinds}
    freeq=[i for i in range(m) if i not in fixed]
    freep=[i for i in range(m) if i not in fixed.values()]
    trial=word[:]
    best=m+1; cnt=0; opt=None
    for perm in permutations(freep):
        for j,k in zip(freeq,perm):trial[j]=k
        val=pieces(trial)
        if val<best:
            best=val; opt=trial[:]
        cnt+=1
    return cnt,best

def anchor_suite():
    total=0;mins=[]
    for f in (1,2):
        for selector in (lambda i:0,lambda i:-1,lambda i:-(i%2)):
            cnt,best=enum([2,1,2,2,2,f,2,2],[4,6,3,0,2,7],selector)
            total+=cnt;mins.append(best)
            assert best==(4 if f==1 else 7)
    cnt,best=enum([2,1,2,1,2,2,2,2],[4,6,0,2,7],lambda i:0)
    total+=cnt;mins.append(best)
    assert best>=5
    cnt,best=enum([2]*8,range(8),lambda i:0)
    total+=cnt;mins.append(best)
    assert best==8
    print('anchor models completions',total,'minimal pieces',mins)

def rotation_suite():
    count=0
    for f in (1,2):
        lens=(16,1,16,16,16,f,16,39-f)
        m=sum(lens);M=-det(ret(m))
        for j in (7,8,9):
            X=mod(sc(-1,mv(adj(ret(m)),mv(power(m-j),E))),M)
            assert test(lens,(X,M))==(True,True,True,True,True)
            xs=[mod(mv(power(i),X),M) for i in range(m)]
            assert len(set(xs))==120
            ts=cyclic(lens)
            word=sum((xs[ts[i]:ts[i]+lens[i]] for i in cycle(8)),[])
            assert all(1024*norm(cen(sub(xs[(i+71)%m],v),M))<=M for i,v in enumerate(word))
            count+=1
    print('primitive period 120 alternate rotations',count,'shift 71')

if __name__=='__main__':
    bare_suite()
    periodic_witnesses()
    anchor_suite()
    rotation_suite()
    volume_suite()
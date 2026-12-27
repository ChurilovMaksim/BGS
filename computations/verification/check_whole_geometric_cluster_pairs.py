"""Exact finite geometric-orbit incidence replays; illustrative Gaussian-integer weights are not W6 amplitudes."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter,defaultdict,deque
from math import gcd,isqrt
import json
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mul(M,x):return(M[0]*x[0]+M[1]*x[1],M[2]*x[0]+M[3]*x[1])
def cen(x,D):return(x+D//2)%D-D//2
def add(x,y,D):return((x[0]+y[0])%D,(x[1]+y[1])%D)
def sub(x,y,D):return((x[0]-y[0])%D,(x[1]-y[1])%D)
def modM(j,x,D):a,b=mul(P[j],x);return(a%D,b%D)
# Gaussian integer arithmetic is exact, with no floating phases in the count and normalization tests.
def wc(y,x):return(y[0]*x[0]+y[1]*x[1],y[1]*x[0]-y[0]*x[1])
def plus(z,w):return(z[0]+w[0],z[1]+w[1])
def integer_vec(M,x,D):v=mul(M,tuple(cen(t,D) for t in x));assert v[0]%D==v[1]%D==0;return(v[0]//D,v[1]//D)
P=[I]
for j in range(7):P.append(mm(P[-1],L))
A=[(v[0]-1,v[1],v[2],v[3]-1) for v in P];adj=[(d,-b,-c,a) for a,b,c,d in A];Dg=[abs(a*d-b*c) for a,b,c,d in A]
full=patterns=cfib=dups=clids=alns=incids=seams=refs=small=0;worst=0
for m in range(2,7):
    D=Dg[m];generators=[(adj[m][0],adj[m][2]),(adj[m][1],adj[m][3])];pts={(0,0)};q=deque(pts)
    while q:
        x=q.popleft()
        for v in generators:
            y=add(x,v,D)
            if y not in pts:pts.add(y);q.append(y)
    assert len(pts)==D;full+=len(pts);cy={};orbits=[];zero={};vm={}
    for x in sorted(pts):
        vm[x]=integer_vec(A[m],x,D);xm=tuple(cen(t,D) for t in x);e=mul(L,xm);zero[x]=all(-D<=2*t<D for t in e)
        if -D//2 in xm:seams+=1
        if x not in cy:
            y=x;O=[]
            while y not in cy:cy[y]=len(orbits);O.append(y);y=modM(1,y,D)
            assert y==x and m%len(O)==0;orbits.append(tuple(O))
    prim=[o for o in orbits if len(o)==m];pr={x for o in prim for x in o};offs={j:{x:sub(modM(j,x,D),x,D) for x in pts} for j in range(1,m)}
    for K in range(1,m):
        S0={x for x in pts if x!=(0,0) and all(zero[modM(j,x,D)] for j in range(m-K))};S=set(x for a in S0 for x in orbits[cy[a]]);assert len(S)<=m*len(S0)
        for g in range(1,m):
            if m%g:continue
            def sig(x):v=mul(adj[g],vm[x]);return(v[0]%Dg[g],v[1]%Dg[g])
            cs=Counter(map(sig,S0));ct=Counter(map(sig,S));assert max(ct.values(),default=0)<=m*max(cs.values(),default=0)
            # In a fixed orientation even a bad even-clock fiber has bounded size when K<=g.
            maxexp=1 if K<g else P[K-g][0]+P[K-g][3];assert max(cs.values(),default=0)<=20*(1+maxexp);worst=max(worst,max(cs.values(),default=0));cfib+=len(cs)
            y=(0,0)
            for j in range(g,m,g):
                for y in pts:
                    assert sig(y)==sig(modM(j,y,D));refs+=1
        if not (m<=4 or (m==5 and K==1)):continue
        negS={sub((0,0),x,D) for x in S};S=S|negS # exercise reflected half-open events
        gt={i:((i*3)%11-5,(2*i+1)%7-3) for i in set(map(cy.get,pr))};Oweights=defaultdict(lambda:(0,0));byO=defaultdict(lambda:(0,0));allr={};direct=0;weights=[]
        for o in prim:
            x0=o[0];gx=cy[x0];yy=defaultdict(list)
            for a in S:
                y=add(x0,a,D);gy=cy[y]
                if gy!=gx and y in pr:yy[gy].append(cy[a]);alns+=1
            for gy,labels in yy.items():
                r=len(labels);allr[gx,gy]=r;z=wc(gt[gy],gt[gx]);weights.append((labels,z))
                for label in labels:byO[label]=plus(byO[label],z)
                if r>1:dups+=1
        for y in pr:
            gy=cy[y]
            for a in S:
                x=sub(y,a,D);gx=cy[x]
                if gx==gy or x not in pr:continue
                Oweights[cy[a]]=plus(Oweights[cy[a]],wc(gt[gy],gt[gx]))
                for j in range(1,m):
                    if add(a,offs[j][y],D) in S:direct+=1
        assert direct==m*sum(r*(r-1) for r in allr.values());incids+=direct
        assert set(byO)==set(Oweights)
        for k,z in byO.items():assert Oweights[k]==(m*z[0],m*z[1]);clids+=1
        # All-or-nothing vs fractional vs multiplicity: any canonical choice has only duplicate excess.
        for key in (min,max):
            ZZ=defaultdict(lambda:(0,0));excess=defaultdict(lambda:(0,0));nex=0
            for labels,z in weights:
                keep=key(labels);ZZ[keep]=plus(ZZ[keep],z);l=list(labels);l.remove(keep);nex+=len(l)
                for t in l:excess[t]=plus(excess[t],z)
            assert nex==sum(r-1 for r in allr.values());assert all(plus(ZZ[t],excess[t])==z for t,z in byO.items());patterns+=1
        # An offset orbit may be smaller than the primitive cycle; never normalize by that smaller size.
        small+=sum(k in Oweights for k,o in enumerate(orbits) if len(o)<m)
assert dups and small and incids and clids and seams
print(json.dumps(dict(status='pass',actual_torus_points=full,negative_seams=seams,quotient_compatibilities=refs,nonempty_fixed_orientation_cosets=cfib,max_observed_fiber=worst,eligible_primitive_relative_alignments=alns,distinct_geometric_pairs_with_multiple_alignments=dups,certified_ordered_double_hit_rootings=incids,exact_signed_orbit_label_identities=clids,shorter_offset_orbits_replayed=small,canonical_assignment_controls=patterns,quantum_asymptotic_simulated=False),sort_keys=True))

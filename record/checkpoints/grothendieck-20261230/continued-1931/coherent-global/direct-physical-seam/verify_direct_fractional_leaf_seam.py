import itertools
import json
import math
import random
from fractions import Fraction as Q
if not __debug__: raise RuntimeError('optimization disabled')
def req(c,m):
    if not c: raise RuntimeError(m)
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def succ(p):
    m=len(p);return tuple((p[(i-1)%m]+1)%m for i in range(m))
def pred(p):
    m=len(p);return tuple((p[(i+1)%m]-1)%m for i in range(m))
def centered(x,m):return (x+m//2)%m-m//2
def slips(p):
    m=len(p);return [centered(p[(i+1)%m]-p[i]-1,m) for i in range(m)]
R=random.Random(243017)
M=dict(line_links=0,mask_det=0,mask_perm=0,det_zero_controls=0,alignment_components=0,alignment_paths=0,alignment_cycles=0,signed_edges=0,chronology=0,sample_permutations=0,sample_schedules=0,short_slip_count=0,large_offset_controls=0,large_individual_slips=0)
def rr():return Q(R.randrange(1,21),R.randrange(1,13))
# Exact scalar kernels of the link covariance and closed product.
for _ in range(1200):
    k=R.randrange(2,15);a=[rr() for i in range(k)];b=[rr() for i in range(k)];h=[rr() for i in range(k)];he=[b[i]*h[i]/a[i] for i in range(k)]
    req(math.prod(he)/math.prod(h)==math.prod(b)/math.prod(a),'line telescope');M['line_links']+=1
# Determinant/permanent mask row/column scaling.
for n in range(1,7):
    perms=list(itertools.permutations(range(n)))
    for _ in range(24):
        a=[rr() for i in range(n)];b=[rr() for i in range(n)]
        mask=[[Q(R.randrange(-2,3)) for j in range(n)] for i in range(n)]
        ratio=math.prod(b)/math.prod(a)
        det=sum(sign(p)*math.prod(mask[i][p[i]] for i in range(n)) for p in perms)
        det2=sum(sign(p)*math.prod(mask[i][p[i]]*b[p[i]]/a[i] for i in range(n)) for p in perms)
        per=sum(math.prod(mask[i][p[i]] for i in range(n)) for p in perms)
        per2=sum(math.prod(mask[i][p[i]]*b[p[i]]/a[i] for i in range(n)) for p in perms)
        req(det2==ratio*det,'mask determinant');req(per2==ratio*per,'mask permanent');M['mask_det']+=1;M['mask_perm']+=1
        if det==0 and per!=0:M['det_zero_controls']+=1
req(sum(sign(p) for p in itertools.permutations(range(2)))==0,'all-ones det control')
req(sum(1 for p in itertools.permutations(range(2)))==2,'all-ones perm control');M['det_zero_controls']+=1
# Alignment graph components, exact signed boundary, nontrivial cycles and paths.
for m in range(2,7):
    perms=list(itertools.permutations(range(m)))
    for keep in (.2,.5,.9,1.):
        valid={p for p in perms if R.random()<=keep};unseen=set(valid);components=[]
        for p in list(valid):
            if p not in unseen or pred(p) in valid:continue
            chain=[];cur=p
            while cur in unseen:
                chain.append(cur);unseen.remove(cur);cur=succ(cur)
            components.append((chain,False))
        while unseen:
            p=next(iter(unseen));chain=[];cur=p
            while cur in unseen:
                chain.append(cur);unseen.remove(cur);cur=succ(cur)
            req(cur==p,'cycle closure');components.append((chain,True))
        for chain,cyc in components:
            M['alignment_components']+=1;M['alignment_cycles' if cyc else 'alignment_paths']+=1
            c=Q(1) if cyc else rr();weights={chain[j]:rr() if j==0 else Q(0) for j in range(len(chain))}
            for j in range(1,len(chain)):weights[chain[j]]=weights[chain[j-1]]*c
            total=Q(0)
            for p in chain:
                q=succ(p)
                if q in weights:
                    req(sign(q)==sign(p),'conjugation sign');req(weights[q]==c*weights[p],'shift covariance')
                    total+=sign(p)*(weights[q]-weights[p]);M['signed_edges']+=1
            want=0 if cyc else sign(chain[0])*(weights[chain[-1]]-weights[chain[0]])
            req(total==want,'signed boundary')
# Exact target chronological uniqueness at distinct cut times.
for _ in range(600):
    m=R.randrange(7,70);k=R.randrange(2,min(m,7)+1);offset=R.sample(range(m),k)
    count=0
    for p in itertools.permutations(range(1,k)):
        order=(0,)+p
        gaps=[(offset[order[(j+1)%k]]-offset[order[j]])%m for j in range(k)]
        req(all(g>0 for g in gaps),'positive distinct gaps')
        if sum(gaps)==m:count+=1
    req(count==1,'unique chronological order');M['chronology']+=1
# Sample code count with arbitrary cumulative offset and total slip budget.
for m in range(3,9):
    perms=list(itertools.permutations(range(m)))
    for L in (2,3,4):
        dates=list(range(0,m,L));q=len(dates)-1
        for C in (1,2,4):
            budget=C*m;sampled=set()
            for p in perms:
                ds=slips(p)
                if sum(abs(d) for d in ds)>budget:continue
                sample=tuple(p[t] for t in dates);sampled.add(sample);M['sample_permutations']+=1
                es=[sum(ds[dates[j]:dates[j+1]]) for j in range(q)]
                req(sum(abs(e) for e in es)<=budget,'sample block slip budget')
                req(all((sample[j]+L+es[j])%m==sample[j+1] for j in range(q)),'sample reconstruction')
                eta=sum(d!=0 for d in ds)
                if eta:
                    R0=math.ceil(2*budget/eta)
                    req(2*sum(0<abs(d)<=R0 for d in ds)>=eta,'short slip count');M['short_slip_count']+=1
            req(len(sampled)<=m*2**q*math.comb(budget+q,q),'sample schedules bound');M['sample_schedules']+=1
for m in (50,100,200,1000):
    p=tuple((-i)%m for i in range(m));ds=slips(p)
    req(sum(abs(d) for d in ds)==2*m and all(d!=0 for d in ds),'dense reflection slips')
    req(max(abs(centered(p[i]-i,m)) for i in range(m))>=m//3,'global offsets unbounded');M['large_offset_controls']+=1
    pp=list(p);pp[m//4],pp[3*m//4]=pp[3*m//4],pp[m//4];ds=slips(pp)
    req(max(abs(d) for d in ds)>=m//3 and sum(abs(d) for d in ds)<=5*m,'large individual slip allowed');M['large_individual_slips']+=1
req(M['alignment_cycles']>0 and M['alignment_paths']>0 and M['det_zero_controls']>0,'nonvacuous controls')
print(json.dumps(M,sort_keys=True))

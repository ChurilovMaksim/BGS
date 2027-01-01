if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, random
r=random.Random(610121)
base=Path(__file__).resolve().parents[2]/'root_bott'
proofs={
'native_full_symmetric_incidence_aligned_tensor_minors.md':'1c662e1210277c28bebafa1a9a337ddf541726d4fdcdd40fd80bd109fbcb601a',
'native_full_multicopy_coincidence_kac_binary_charge.md':'dcfb0ae34de595cff0e2dd4227a94b82214f4c5e1d01229ccf136d6cb14e8d50'}
for src,sha in proofs.items():assert hashlib.sha256((base/src).read_bytes()).hexdigest()==sha

def det(A):
    n=len(A);A=[list(map(F,row)) for row in A];value=F(1)
    for i in range(n):
        p=next((k for k in range(i,n) if A[k][i]),None)
        if p is None:return F(0)
        if p!=i:A[i],A[p]=A[p],A[i];value=-value
        pivot=A[i][i];value*=pivot
        for k in range(i+1,n):
            v=A[k][i]/pivot
            for j in range(i+1,n):A[k][j]-=v*A[i][j]
    return value

def vp5(x):
    if not x:return 10000
    a,b=x.numerator,x.denominator;c=0
    while a%5==0:a//=5;c+=1
    while b%5==0:b//=5;c-=1
    return c

def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def inv(A):
    n=len(A);A=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        j=next(k for k in range(i,n) if A[k][i]);A[j],A[i]=A[i],A[j];v=A[i][i];A[i]=[x/v for x in A[i]]
        for k in range(n):
            if k!=i:
                v=A[k][i];A[k]=[x-v*y for x,y in zip(A[k],A[i])]
    return [row[n:] for row in A]

# Exact rational gauged oblique idempotents. H ≡ I mod 5, so the determinant of
# the matching tensor compression is a unit. Undo gauge, including its inverse
# for transposed slots; determinant must be identical for arbitrary support.
controls=0
for n in (2,3,4,5):
    for rep in range(2):
        H=[[F(i==j)+5*r.randrange(-2,3) for j in range(n)] for i in range(n)]
        B=inv(H);f=[F(5)**i for i in range(n)]
        Pg=[[[H[i][l]*B[l][j] for j in range(n)] for i in range(n)] for l in range(n)]
        P=[[[Pg[l][i][j]*f[i]/f[j] for j in range(n)] for i in range(n)] for l in range(n)]
        assert all(vp5(Pg[l][i][j]-int(i==j==l))>0 for l,i,j in product(range(n),repeat=3))
        def compressed(projs,X,Y,mix):
            out=[]
            for x in X:
                row=[]
                for z in X:
                    total=0
                    for y in Y:
                        value=F(1)
                        for i,j,l,tr in zip(x,z,y,mix):value*=projs[l][j][i] if tr else projs[l][i][j]
                        total+=value
                    row.append(total)
                out.append(row)
            return out
        for k in (1,2,3,5):
            universe=list(product(range(n),repeat=k))
            for _ in range(8):
                X=r.sample(universe,min(len(universe),r.randrange(1,7)));mix=[bool(r.randrange(2)) for _ in range(k)]
                sig=list(range(n));r.shuffle(sig);Y=[tuple(sig[i] for i in x) for x in X]
                # Relabel projectors by inverse sigma to match actual chosen labels.
                PPg=[Pg[sig.index(l)] for l in range(n)];PP=[P[sig.index(l)] for l in range(n)]
                L=compressed(PPg,X,Y,mix);R=compressed(PP,X,Y,mix)
                assert vp5(det(L)-1)>0 and det(L)==det(R);controls+=1

# Fresh independent decoding by testing the signed charge against all tuple labels,
# then an explicit reverse bit-mask algorithm. Nothing assumes exact phase spacing.
charges=adverse=decode=0
for n,kmax in ((2,13),(3,9),(4,7),(5,6),(6,5),(11,4)):
    for k in range(2,kmax+1):
        lookup={};zero=0;weights=[1<<j for j in range(k-1)];total=sum(weights)
        for tup in product(range(n),repeat=k):
            u=[0]*n
            for label,w in zip(tup[:-1],weights):u[label]+=w
            u[tup[-1]]-=total;u=tuple(u);assert sum(u)==0
            if not any(u):assert len(set(tup))==1;zero+=1
            else:
                assert u not in lookup;lookup[u]=tup
                neg=[j for j,a in enumerate(u) if a<0];assert neg==[tup[-1]]
                reverse=[next((j for j,a in enumerate(u) if a>0 and a&w),neg[0]) for w in weights]+neg
                assert tuple(reverse)==tup;decode+=1
            charges+=1
        assert zero==n and len(lookup)==n**k-n
# Repeated positive weights lose injectivity (negative control).
for n in range(2,8):
    for a,b in combinations(range(n),2):
        def bad(tup):
            u=[0]*n
            for j,w in zip(tup,(1,1,-2)):u[j]+=w
            return u
        assert (a,b,a)!=(b,a,a) and bad((a,b,a))==bad((b,a,a));adverse+=1
out=dict(proofs=proofs,exact_gauge_tensor_controls=controls,exact_charge_tuples=charges,reverse_nonzero_charge_controls=decode,repeated_weight_adverse=adverse,scope='independent finite controls; analytic argument and prior full S_N are external to these controls')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')

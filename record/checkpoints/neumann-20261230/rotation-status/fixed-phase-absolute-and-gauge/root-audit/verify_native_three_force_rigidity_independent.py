"""Independent exact finite controls for three-force locality; not the Yu proof."""
import itertools, json, hashlib, pathlib
from collections import defaultdict, Counter
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
src=pathlib.Path(__file__).parent.parent/'signed_giant62'/'native_fixed_physical_stretched_triple_force_erasure_and_seven_impulse_sector.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c3d923eb442629725ad49094da9ce88e7a1cc93530fb21d65faefdb79f3316c4"
# Original source dictionary coefficients, support independent from proof text.
R={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}
raw=set()
for x,y in itertools.product(range(-10,11),range(-1,2)):
    r=R.get(x,0);a,b=((2000*(abs(x)==7)+100*r-400*(x==0),5*(R.get(x+1,0)-R.get(x-1,0))) if y==0 else (-3*r,-4*y*r))
    if a or b:raw.add((x,y))
assert len(raw)==32
norm=lambda d:2*d[0]**2-d[1]**2
assert all(norm(d)%41 for d in raw)
# Integer discriminant from the conjugate eigenforms (factor 4 cleared).
norms=sorted(set(map(norm,raw)))
c=Counter()
for a,b,d in itertools.product(norms,repeat=3):
    D=(a+b-d)**2-4*a*b
    if D==0:c['zero']+=1
    else:
        v=0
        while D%41==0:D//=41;v+=1
        c[str(v)]+=1
assert c=={'0':1632,'1':51,'zero':45}
# Meet-in-middle direct exact vectors; includes repeated dates and negative types.
# A finite range cannot prove uniform asymptotic valuation.
records=[]; queries=0; exact_zeros=0; modular_aliases=0
for n in range(1,9):
    N=41**n; limit=20*n*n
    table=defaultdict(list);seq=[]
    for d in sorted(raw):
        x=d
        for j in range(limit+1):
            table[(x[0]%N,x[1]%N)].append((j,d,x));seq.append((j,d,x))
            x=(3*x[0]+2*x[1],4*x[0]+3*x[1])
    hits=bad=0; example=None
    for d in sorted(raw):
        for a,e,x in seq:
            queries+=1
            for b,f,y in table.get(((-d[0]-x[0])%N,(-d[1]-x[1])%N),()):
                z=(d[0]+x[0]+y[0],d[1]+x[1]+y[1])
                assert z[0]%N==z[1]%N==0
                hits+=1
                if z!=(0,0):
                    bad+=1
                    if example is None:example=[d,e,f,a,b]
    records.append({'n':n,'exponent_limit':limit,'matches':hits,'nonzero_integer_aliases':bad,'adverse_example':example})
    if n>=3:assert hits==518 and bad==0
    exact_zeros+=hits-bad; modular_aliases+=bad
assert records[0]['nonzero_integer_aliases']==21640 and records[1]['nonzero_integer_aliases']==628
print(json.dumps({'source':hashlib.sha256(src.read_bytes()).hexdigest(),'fixed_norm_discriminants':dict(c),'queries':queries,'true_integer_zeros':exact_zeros,'finite_adverse_aliases':modular_aliases,'records':records},indent=2))

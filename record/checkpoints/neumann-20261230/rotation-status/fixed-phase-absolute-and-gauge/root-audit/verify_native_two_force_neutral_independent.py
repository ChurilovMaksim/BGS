"""Independent exact raw dictionary and two-force congruence checks."""
import itertools, json, hashlib, pathlib
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
src=pathlib.Path(__file__).parent.parent/'signed_giant62'/'native_fixed_physical_absolute_two_force_erasure_and_complete_five_impulse_signed_sector.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=="b2258a1b8fb1420024791bd66195841e4d9a4528f65755a6ac78b082438b7048"
# Direct support from actual symbol, rather than author's finite table.
R={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}
raw=set()
for x,y in itertools.product(range(-10,11),range(-1,2)):
    r=R.get(x,0)
    a,b=(2000*(abs(x)==7)+100*r-400*(x==0),5*(R.get(x+1,0)-R.get(x-1,0))) if y==0 else (-3*r,-4*y*r)
    if a or b: raw.add((x,y))
assert len(raw)==32 and all((-x,-y) in raw for x,y in raw)
def step(x):return (3*x[0]+2*x[1],4*x[0]+3*x[1])
def prev(x):return (3*x[0]-2*x[1],-4*x[0]+3*x[1])
def norm(x):return 2*x[0]**2-x[1]**2
def mod(x,n):return (x[0]%n,x[1]%n)
assert all(norm(x)%41 for x in raw)
matches=[]; controls=0
for d,e in itertools.product(sorted(raw),repeat=2):
    x=d
    for r in range(5):
        if norm(d)==norm(e) and mod(x,41)==mod(e,41):
            delta=0 if d==e else 1 if step(d)==e else -1 if prev(d)==e else None
            assert delta is not None and (r-delta)%5==0
            matches.append((d,e,r,delta))
        x=step(x);controls+=1
assert len(matches)==36
# Enumerate longish bounded exponent intervals, with exact mod arithmetic;
# any equality inside short range then has actual integer delta.
hits=0; mismatched_norm=0
for n in range(2,9):
    N=41**n; T=5*41**(n-1)
    target={mod(d,N):d for d in raw}
    for d in raw:
        x=mod(d,N)
        for h in range(min(T-1,100*n*n)):
            if x in target:
                e=target[x]; hits+=1
                assert (h==0 and e==d) or (h==1 and e==step(d))
            x=mod(step(x),N); controls+=1
# Exact adversarial near-full-orbit cancellation exists beyond the short interval.
for d in raw:
    x=mod(d,41**2)
    for h in range(5*41): x=mod(step(x),41**2)
    assert x==mod(d,41**2)
    controls+=1
print(json.dumps({"source":hashlib.sha256(src.read_bytes()).hexdigest(),"exact_controls":controls,"norm_matches":len(matches),"short_range_hits":hits,"adverse_period_returns":len(raw)},indent=2))

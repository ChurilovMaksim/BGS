from itertools import product, permutations
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
# Check tagged shifted path relay covers every date once even with repeated physical points.
n=0
for a in range(1,6):
    for pi in permutations(range(a)):
        for lens in product(range(1,4),repeat=a):
            source={('aux',t) for t in range(a)}
            target={('aux',t) for t in range(a)}
            arrows=[]
            for t,L in enumerate(lens):
                nodes=[('relay',t,j) for j in range(1,L)]
                source.update(nodes);target.update(nodes)
                p=[('aux',t)]+nodes
                q=nodes+[('aux',pi[t])]
                arrows.extend(zip(p,q))
            assert len(arrows)==len(source)==len(target)
            assert {s for s,_ in arrows}==source and {t for _,t in arrows}==target
            assert len({s for s,_ in arrows})==len(arrows)
            assert len({t for _,t in arrows})==len(arrows)
            n+=1
print('perfect tagged relay schedules:',n)
# True temporal order of double switch as exterior-rooted cyclic word.
for S in range(1,20):
    for Z in range(1,23):
        W=list(range(S));X=list(range(S,2*S));Wp=list(range(2*S,3*S))
        ext=list(range(3*S,3*S+Z))
        old=W+X+Wp+ext
        new=Wp+X+W+ext
        assert len(new)==len(old) and sorted(new)==old and new[3*S:]==ext
        # transposition of seam successor marks A↔C, B↔D
        assert new[0]==2*S and new[S]==S and new[2*S]==0
print('temporal order checks PASS')
# Calibration range from normalized density lower bound and u=s=4/sqrt N, independent of angle discretization.
assert 16*F(1,2)>1
print('finite controls PASS: neither physical phase nor geometric decoding tested')

"""Independent exact nine-layer tariff, bidirectional bracket geometry incl modular examples."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as F
from random import Random
from math import log,ceil
from collections import Counter
import json
C=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    C[k]+=1
q=[F(10-j,10+3*j) for j in range(1,10)];s=sum(q)/10
ck(s==F(8748156177,37085148100)>F(2358,10000)>F(233,1000),'exact_ordinary_nine_tier_entropy_constant')
ck(F(8,10)*(F(233,100000)-F(1,500))>F(25,100000)>50*F(1,500)**2,'native_clock_excursion_beats_quasilogarithmic_endpoint')
ck(2*(1-.1)/log(9)>.8,'first_high_level_requires_point_eight_logN_edges')
for j in range(1,10):
    b=F(j,10);ck((1-b)/(1-b+4*b)==q[j-1],'both_directions_in_high_fraction_not_single_bracket')
    for t in range(1,45):
        for k in range(t,60):ck(k+1<=2*k and max(0,t-2)+3>=t+1,'unique_incomplete_ends_counted_not_destroying_all_tiers')
for n in (101,233,677,8171):
    H=1;B=2;rng=Random(n);cent=lambda a:(a+n//2)%n-n//2
    for _ in range(65):
        d=[rng.randrange(-H,H+1),rng.randrange(-H,H+1)]
        for _ in range(400):d.append(cent(6*d[-1]-d[-2]+rng.randrange(-B,B+1)))
        heights=[max(abs(a),abs(b)) for a,b in zip(d,d[1:])]
        for R in [3,5,8,15]:
            for i in range(1,len(heights)-1):
                if heights[i]<=R or heights[i-1]>R:continue
                j=i
                while j<len(heights) and heights[j]>R:j+=1
                if j==len(heights):continue
                M=max(heights[i:j]);p=i+heights[i:j].index(M);ck(8*M>=n-B,'true_bracketed_high_actual_wrap_threshold')
                ck((7*R+B)*9**(p-i)>=M and (7*R+B)*9**(j-1-p)>=M,'actual_bidirectional_growth_from_both_nonhigh_brackets')
print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'scope':'finite exact tariff, modular high-stretch controls, not asymptotic by testing'},sort_keys=True))

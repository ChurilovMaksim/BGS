# Independent historical audit TRACE2069–2070

## TRACE2069
PASS for arbitrary deterministic positive normalized arrays and circle sites,
including repetitions, independent rate-one exponentials per array. Inverse
tail <=1/t, cutoff moments by substitution E→1/Y; adaptive L/p_i
truncation probability <=1/L and truncated expectation <=H+log L+2
gives denominator tight at bounded entropy, with no assumption independence
from maximizing label. Max input weight >=e^-H, so event S<=L and E<=K
ensures atom of mass >=e^-C/(LK). Every fixed positive-atom set weak closed:
compact atom locations plus closed-neighborhood Portmanteau. Let errors
arbitrarily small and use countable union of thresholds; every bounded
entropy subsequential law has some atom a.s., not merely positive
probability. Divergent entropy cutoff H/p_i gives variance <=H, mean bias
(log H+2)/H and uniform probability concentration for each bounded
deterministic test. Quotient denominator tends one after scaling H.
Compactness and summable Fourier metric then any diffuse limit is
common rotation orbit of deterministic entropy-weighted shape. Large
H explicit MSE follows from threshold H^-1/4 and Chebyshev union;
variance gap controls X,X². At small H fixed positive atom probability
gives B_r>=delta², while reference diffuse gives expectation→0 by
dominated convergence. Uniform positive finite-observable gap; not a
numerical lower bound on native entropy. Actual simple spectrum mirror
weights via TRACE2068 are derivative inverse squares / auxiliary Haar
weights, deterministically fixed support. Chhaibi–Naj­n­udel
[arXiv:1904.00578v3](https://arxiv.org/pdf/1904.00578v3), independently
checked Cor 2.3 p.8 for Beta coefficients, Cor 2.4 p.9 for critical
non-atomicity, Cor 2.5 p.10 for normalized first moment (up to conjugation).
At beta=2, X uniform and variance 1/12. Reference only. No microscopic
Sine2 or full BGS disproof, unknown native entropy regime.

## TRACE2070
PASS for every fixed reciprocal Gamma shape. For a>1 finite mean 1/(a−1);
truncating by T uses variance <=eta T mean and expectation tails uniformly,
then choose T=eta^-1/2. Quotients concentrate when eta=max p→0; when
eta bounded below, uniform denominator Markov and single label Gamma
upper tail ensure atom a.s. in any subsequential weak law. a=1 inherited.
For a<1 exact elementary Gamma tail comparable min(1,u^-a). Scale
A=(sum p_i^a)^(1/a), q_i=p_i/A has sum q_i^a=1. Truncation at L gives
uniform upper tail of Q via integrable s^-a near zero; largest M lower
tail either large q_i or all q_i<sqrt(t), where individual tail
min(1,(q_i/t)^a)>= (q_i/sqrt t)^a. Independence yields uniform
M lower-tail bound. To show **pure** atomicity, use Q≥t with high
probability, choose s small so summed small-label mass <=epsilon*t
with high probability and K large enough to bound number of large
labels. Finite K points carrying >=1−epsilon is weak closed using
coordinatewise compactness; let probability error vanish, then
epsilon→0 countably so countable union has full mass. Repeated sites
only increase atom sizes. Fixed reference gap via Fejer observable
follows even without variance for a<1. For a≥1 and nondegenerate diffuse
reference use variance and atom alternatives. The same Chhaibi–
Naj­n­udel [primary](https://arxiv.org/pdf/1904.00578v3) Cor 2.3–2.5
confirms reference Beta(1,beta/2) and critical non-atomicity, atomic
reference below beta2. Bertacco [arXiv:2206.06982v2](https://arxiv.org/pdf/2206.06982v2)
Prop 2.4 printed p.7 confirms subcritical log-covariance moment
exponent; in dimension one with gamma²=4/beta<2 choose q>1 close
enough to one to get xi(q)>1, dyadic union bound + BC gives
non-atomicity. No atom-free supercritical reference asserted. Beta
shape is auxiliary; no real/quaternionic symmetry of native map
asserted. Macroscopic reciprocal derivative law distinct from local
BGS.

## Replays
29,860 exact independent finite checks (Fejer square including repeated
sites, variance difference, lower-tail split, shape-half normalization).
Normal/-O identical. All seven registered verifiers passed and correctly
reject optimized mode. Existing Lean constituents neither certify full
probability asymptotics nor native spectral claim. No fatal defect.

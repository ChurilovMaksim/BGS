# Split primes: universal rare-cluster divergence of all local factorial moments at exact logarithmic exponent

**Stable claim:** BGS-TRACE-1176


## 1. Statement

Use the split model of the preceding weak-process theorem, fixed A hyperbolic integer, odd p with Δ=tr(A)^2−4 nonzero square modp, q=p^n, N=q². For any V∈C∞(T²,R), fixed independently of n, any integer r≥2 and nonnegative compact continuous g on R^{r−1} bounded below by positive constant on some neighborhood of origin, define usual periodicized full distinct-label factorial correlation
R_N^{(r),F}(g)=1/N Σ_{distinct j_0,...,j_{r−1}} Σ_{k∈Z^{r−1}} g(N(θ_{j_i}−θ_{j_0}+k_i)_{i=1}^{r−1}).
Then
lim_{n→∞} log R_N^{(r),F}(g)/log q = r−1,
in particular divergence, even for simple spectra with no exact collisions. For analytic V on fixed complex strip, stronger explicit lower bound R_N≥c q^{r−1}/(log q)^{2r} (constant V trivial, same inequality); universal upper O_g(q^{r−1}) for all smooth V. Full weak Poisson prevalent theorem is not contradicted: these clusters involve vanishing label fraction and vanishing chance of being hit by uniform root.

## 2. Integer character norm height bounds p-adic valutations

Use cyclic lattice basis e,Ae with integer e, determinant p-unit (split eigenlines distinct choose e modp not on either). Position z identified with R=Z_p[λ] as u+v λ in quadratic field K=Q(λ), λ root x²−tr(A)x+1, irreducible over Q because hyperbolic discriminant nonsquare rational (if t²−4 square integer then (t−m)(t+m)=4 gives |t|=2). Trace coefficient c for integer row k is in actual quadratic field: write c=x+y λ, and solve
[2, t; t, t²−2] [x;y] = [k·e; k·Ae],
det Δ=t²−4 p-unit. Therefore x,y∈Δ^−1 Z and |x|+|y|≤C_A ||k||. For k≠0, c≠0 (basis rationally invertible) and rational norm N_K(c) nonzero with Δ²N_K(c) nonzero integer of abs ≤C||k||². Its split p-adic components c_1,c_2 both nonzero (field embeddings injective), p-integral. Write κ_i=v_p(c_i)≥0. Because Δ p-unit,
κ_1+κ_2=v_p(Δ²N_K(c))≤log_p(C||k||²).
In particular |κ_1−κ_2| bounded same. No Diophantine theorem needed, only field norm integrality.

## 3. Exact low-frequency silence of deep imbalance type

Fix small ε>0, e.g. ε=1/8, later allow arbitrarily small. Let R_q=q^ε, b_n an integer with b_n>log_p(C R_q²) and b_n≤2ε n+C' (ceil +2). Then 0<b_n<n−s for all large n provided ε<1/2, and b_n→∞. Select actual split valuation type (a,b)=(0,b_n). Its high precision M0=n, low L0=n−b_n≥s. Every orbit period T_n=d p^{n−s}=c_* q, number M_n=φ(p^{n−b_n}) [units mod p^s:H_s] exactly ∼c q/p^{b_n}, from split orbit decomposition (also valid varying b_n as long L0≥s). Total fraction T_n M_n/N=(1−p^−1)^2 p^{−b_n}→0.

For every nonzero Fourier character k with ||k||≤R_q, bound above gives κ_1−κ_2<b_n, hence effective valuations a+κ1=κ1 < b_n+κ2. This is strict imbalance, not matching. Its orbit character sum vanishes EXACTLY by last-digit argument of split proof, which here remains valid for all growing b and k: effective modulus p^{n−κ1} with n−κ1≥n−b_n+1>s, high u unit parameter modq, low w=t/u mod p^{n−b_n}; coefficient of low term after factoring p^{κ1} is divisible p^{b_n+κ2−κ1}≥p, so only needs low w precision ≤n−b_n. Phase f(u)=unit α u + p^d β t/u has derivative unit modp. Project u to effective denominator repeats p^{κ1}, orbit restricted residue coset p^s invariant under final-digit shifts because effective exponent>s. Each final-digit sum zero. Thus all low nonzero Fourier modes vanish on every selected actual cycle, independent of V coefficients. Constant mode contributes T_n V_bar.

For C∞ V, Fourier tail sup η_q=Σ_{||k||>R_q}|Vhat(k)| ≤C_L R_q^−L for each L>0 (arbitrary via repeated derivative bounds; lattice dimension2 absorbed choosing derivatives high). Choose L>3/ε. Then q³ η_q→0. Every selected orbit action avg a_o(V)/T_n equals V_bar+error |error|≤η_q exactly from silence of low modes. Every eigenphase grid on it is
θ_{o,j}= q V_bar + j/T_n + δ_o mod1, 0≤j<T_n, |δ_o|≤q η_q,
from exact Kelmer weighted-cycle formula. Thus for each tooth j all M_n labels from these distinct cycles lie within qη_q of common offset, and any pair gap has representative unfolded magnitude ≤2N qη_q=2q³η_q→0. No exact degeneracy assumption; potential may be arbitrary fixed analytic or smooth.

For analytic V, Fourier coefficients exponentially decaying, choose R_q=C_V log q large enough q³η_q→0 (strip width positive), b_n=ceil(log_p(C R_q²))+1 gives p^{b_n}≤C' (log q)^2 and still b_n→∞,<n−s. Same exact silence/cluster argument.

## 4. Lower bound and exact logarithmic exponent

For each j, select r distinct orbit labels from same tooth. There are (M_n)_r=M_n(M_n−1)...(M_n−r+1) ordered choices; M_n→∞ since ε<1/2. For any compact g as stated, for all large n every such tuple contributes ≥c_g>0 from one periodic image (select the real differences of δ_o). Anchor label normalization 1/N, T_n teeth, yields
R_N^{(r),F}(g) ≥ c_g T_n (M_n)_r/N ≥ c'_g q^{r−1}p^{−r b_n}
≥ c_{g,ε} q^{r−1−2ε r}.
For arbitrary fixed ε>0 sufficiently small this is valid for same V (choose L smooth tail accordingly), so liminf log R/log q≥ r−1, and choose e.g. ε=1/8 gives positive exponent for all r>=2. Analytic choice yields ≥c q^{r−1}/(log q)^{2r}. Same argument works for g indicating any fixed open neighborhood of origin; all factorial near-zero mass diverges.

## 5. Universal upper bound by total cycle count

For all split positions with both coordinates nonzero valuations a,b∈[0,n−1], number of cycles of type ≤C p^{n−max(a,b)}, constant depends fixed A,p,s not valuations. Proof if high precision M0≥s: same decomposition with u high, t low precision L0 (possibly <s), coset C high modulo p^s independent of t because v=t/u mod lower, no additional constraint; #cycles φ(p^{L0}) × constant. If M0<s, both precisions bounded, #points and cycles bounded by p^{2s}, so same upper with adjusted C. Sum over m=max(a,b): count types 2m+1, total ≤ C q Σ_{m≥0}(2m+1)p^−m=O(q). If one coordinate zero, other valuation a has #cycles φ(p^{n−a})/T_{n−a}≤C fixed, sum O(n); both zero one. Hence all actual cycles O(q), all cycle periods ≤Cq (order mod its high precision). For any compact g support inside [-L,L]^{r−1}, for fixed anchor label and each gap coordinate, each cycle can supply at most one candidate eigenlabel plus periodic copy in interval of physical width 2L/N once n large: within-cycle grid spacing 1/T≥c/q≫1/N. Thus for every anchor ≤(Cq)^{r−1} ordered candidate tuples (ignoring distinct exclusion only increases); g bounded, normalized by N anchors gives |R_N(g)|≤C_g q^{r−1}. Combined with §4 exact log exponent r−1, equivalently N^{(r−1)/2+o(1)}.

For completeness, under the continuous full Fourier probe, simple spectrum holds almost surely: distinct cycles have disjoint position supports, so some real sine or cosine coefficient distinguishes their normalized orbit measures. Conditioning on that one probe coordinate, equality of a pair of eigenphases modulo one is a countable set of coordinate values, hence null. Countably many finite sizes and label pairs preserve this property. Within any given cycle grid the labels are already distinct.

## 6. Compatibility with weak Poisson and scientific distinction

Selected cluster labels fraction T_n M_n/N≈p^{−b_n}→0. Uniform phase root has expected such labels in any compact interval I exactly |I|p^{-b_n}(1−p^−1)^2→0 by intensity, so probability of seeing any selected label tends zero. However conditional on a tooth hit, ~M_n→∞ near-coincident labels, creating factorial mass explosion. This is explicit failure of uniform integrability, not just absence of a proof. Split-prime weak Poisson theorem (prevalent V) remains true and Palm gap weak law follows exact first intensity; no contradiction because all higher-order mean moments diverge. Inert prime full factorial Poisson theorem contrasts structurally: one valuation shell, no unequal component imbalance silence. Both are within same fixed model and even one common prevalent V across split/inert primes, so prime arithmetic qualitatively changes factorial law despite same weak local process. This is a substantive mechanism showing why weak spectral universality and factorial-moment universality must remain distinct. No priority assertion; standard arithmetic eigenvalue clustering known, exact growth result and coexistence with prevalent weak Poisson need specialist review.

Audit requested specifically on field norm coefficient integrality, growing imbalance cancellation uniformly, factorial lower normalization and total-cycle upper. Parent should not claim until independent PASS.

# Actual super-Planck vanishing-coupling arithmetic cluster law and all fixed local factorial moments

**Registry:** BGS-TRACE-1992. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native scope.** Let N=41^n, M_N the native zero-character bare map, A_N the actual unchanged Hermitian kick generator, and U_N(t)=exp(iNtA_N)M_N for deterministic real t. Put u=N²|t| and a=41/5. Eigenangles are unfolded in turns by N/(2π), so local coordinates lie on a circle of circumference N; the common origin is uniform on that circle. The finite bare shift has no effect on a common-origin law.

1. Uniformly on any window u≤b_N=o(N^{1/3}), the common-origin point-process law of U_N(t) converges weakly to the arithmetic cluster process below. Its fixed second factorial local tests (including hard rectangles) converge to those of that same process. The positive canonical scalar V_N also has the bare non-CUE limit of TRACE1977, not 8/3.
2. For every fixed k≥3 and every fixed η<1/k, uniformly on u≤N^η, the fixed compact kth common-origin local factorial tests of U_N(t) converge to the corresponding arithmetic cluster factorial tests. In particular for any deterministic window b_N with log(1+b_N)/log N→0, **every fixed factorial order** transfers simultaneously, in the sense of a separate convergence for each fixed test and order. The window may satisfy b_N→∞; thus even the genuine super-Planck phase perturbation can retain the complete bare local factorial hierarchy.
3. The limiting process, with multiplicities, is
\[
 \Xi=\sum_{j\in\mathbb Z}8\bigl(1+v_{41}(H+j)\bigr)\,\delta_{aj-R},  \tag{1}
\]
where R is uniform on [0,a), H is an independent Haar-uniform 41-adic integer, and v_{41} is its valuation. Here Haar-uniform means the consistent uniform residues modulo each 41^m (equivalently independent uniform base-41 digits); no advanced ergodic theorem is needed. Almost surely H+j≠0 for all integer j, hence there are only finite multiplicities at each lattice tooth. This stationary unit-intensity random counting measure is **not Sine₂**: its void probability in an interval of length L≥0 is (1−L/a)_+, and every occupied tooth has multiplicity at least eight. More precisely, the mean ordered distinct-label pair mass supported at separation zero, per unit length, equals 37/5.

These are exact statements about the specified actual t-dependent native matrices. No statement about local statistics at the fixed literal τ=10^-80 follows. The order k is fixed before the limit; there is no growing-order uniformity claim.

## 1. Quantitative native matching and transfer

The simultaneous endpoint eigenangle matching of TRACE1973, §2–4 (native bare super-Planck canonical stability, equations (6),(9) and the immediately preceding matching estimates), supplies for u=o(N) the maximum a_N^{max} of the unfolded matched displacements Δ_i and their normalized RMS e₂:
\[
 a_N^{max}\le C u,\qquad e_2\le C u(1+u)^{1/2}N^{-1/2}.  \tag{2}
\]
The conversion factor from unfolded radians used there to the present unfolded turns is the fixed 1/(2π). The same matching controls both norms, even at bare multiplicities. For every real s≥2 it follows that
\[
 e_s^s:=\frac1N\sum_i|\Delta_i|^s
   \le (a_N^{max})^{s-2}e_2^2
   \le C_s\frac{u^s(1+u)}N.                                \tag{3}
\]
At u=0 this assertion simply means e_s=0. For s=2 use (2) directly. These bounds are uniform on the stated windows.

By TRACE1458 (also TRACE1973 §3), with T=5·41^{n−1}=N/a, the bare M_N is, up to a common scalar, eight copies of a regular clock of each length T_j=5·41^{j−1}, 1≤j≤n, plus one singleton at the common root 1. Its full grid multiplicities at labels ℓ∈Z/T are exactly
\[
 r_n(\ell)=8(1+\min(v_{41}(\ell),n-1))+1_{\ell=0},           \tag{4}
\]
where v_{41}(0)=∞ and the truncation is well-defined modulo T even when ℓ is a multiple of 41^{n−1}. The extra singleton occurs at ℓ=0 modulo T, not at all such multiples. The unfolded tooth spacing a>1 ensures that every half-open unit bin contains at most one distinct tooth. For every fixed finite p≥1, the normalized p count moment is uniformly bounded because at most T/41^j labels satisfy 41^j|ℓ for 0≤j≤n−1:
\[
 \frac1N\sum_\ell r_n(\ell)^p
 \le \frac{T}{N}\sum_{j\ge0}41^{-j}[8(j+1)+1]^p<\infty.   \tag{5}
\]
The displayed upper bound follows by grouping on truncated valuation j and using its tail count, hence includes the extra singleton without a separate term. The constant may depend on p.

If u≤b_N=o(N^{1/3}), (2) gives e₂→0 uniformly. The sharp cubic source count canonical theorem TRACE1977 and the local hierarchy TRACE1980 with s=2,k=2,p=3 therefore transfer the canonical and every fixed compact second factorial local test, respectively, including origin-averaged hard rectangles. If k≥3 and η<1/k, choose a **fixed** real s>k−1 with s≥2 and η(s+1)<1 (for η≤0 any suitable s works). Choose a fixed finite p≥[k(s−1)+1]/(s+1−k), also p≥1. Equations (3),(5) give e_s→0 and precisely the source hypothesis for TRACE1980. This transfers every fixed compact Lipschitz kth factorial test or hard rectangle. If b_N=N^{o(1)} in the sense specified in statement 2, this argument applies separately to every k because b_N≤N^η for every fixed η>0 eventually. The full fixed-order hierarchy is thus an assertion with correct quantifier order, not a simultaneous limit over k growing with N.

The weak common-origin law transfers already for e₁≤e₂→0, independently of any count moment hypotheses. To see it directly, for each fixed compactly supported nonnegative Lipschitz g on R, periodize g on the unfolded circle for large N. If X_N,Y_N are the two counting measures with the same uniform origin and the matched labels, the mean absolute difference of their g integrals is at most
\[
 \frac1N\sum_i\int_0^N|g_{per}(z+\Delta_i)-g_{per}(z)|\,dz
 \le C_g e_1.                                               \tag{6}
\]
This is the elementary L¹ translation estimate (integrated derivative bound, or compact support plus Lipschitz); periodization cannot enlarge the real-line integral. Since e^{-x} is 1-Lipschitz for x≥0, Laplace functional differences also vanish. This extends to nonnegative continuous compact g by uniform approximation with compact Lipschitz functions, using exact unit intensity at each common origin to bound the mean approximation error. Equivalently, coupled compactly supported Lipschitz test integrals converge in probability to each other; the limiting bare construction below proves weak convergence in the usual vague topology. This argument makes no inference from weak laws to moment convergence.

## 2. Exact bare common-origin limiting law

For each n, write the uniform origin in unfolded coordinates relative to the bare grid as aJ_n+R with J_n uniform on {0,…,T−1} and R uniform on [0,a), independently. Upon taking periodic lifts of the counting measure to R, the local tooth j lies at aj−R and has multiplicity r_n(J_n+j mod T). For an explicit coupling at all n, let H have independent uniform 41-adic digits and choose J_n via the Chinese remainder bijection from H mod 41^{n−1} and an independent uniform integer modulo 5. This indeed gives J_n exactly uniform modulo T; take the same independent R at all n. The truncated first term in (4) at any fixed j is then exactly 8(1+min(v_{41}(H+j),n−1)). Each valuation is finite almost surely (each event H+j=0 has probability zero, and there are countably many j). For a finite local set of j these valuations eventually all fall below n−1. The exceptional extra singleton at J_n+j=0 modulo T then also vanishes for all those j. Thus in this coupling the bare counting measures restricted to any fixed compact interval are eventually exactly equal to (1), almost surely. This proves weak convergence directly. It also shows stationarity of (1): translating a real origin modifies the uniform offset R by a modular shift and the independent Haar residue H by an integer carry, preserving their product law. Each finite bare law is itself stationary under real translation.

Every fixed local factorial test converges in expectation as well. If a compact test is supported in [-L,L]^k, only a fixed finite set F_L of lattice j can occur, irrespective of R. The total local multiplicity is bounded, under the coupling at all n, by
\(\sum_{j\in F_L}[8(1+v_{41}(H+j))+1]\).
For every j, P(v_{41}(H+j)≥m)=41^{-m}. Hence the bound has every fixed finite moment by finite-sum Hölder and the geometric tail, even though different j are not independent. An absolute factorial test sum is bounded by the supremum of its test times the kth power of that local multiplicity. Eventual local equality and this integrable bound prove convergence by dominated convergence also for hard tests (indeed every bounded compact Borel factorial test for the bare sequence itself). The preceding actual transport applies only to compact Lipschitz and hard rectangle tests, as explicitly stated. In particular all these limits can be computed by summing over the finitely many ordered lattice site tuples in the support, allowing repetitions: with m_j occurrences of site j their label multiplicity weight is \(\prod_j (8(1+v_{41}(H+j)))_{\underline{m_j}}\), where \(z_{\underline m}=z(z-1)\cdots(z-m+1)\). Average over H and R. Neither independent tooth weights nor simplicity is asserted.

## 3. Exact signatures, including coincident distinct-label pairs

Let Z=1+v_{41}(H), a geometric random variable on {1,2,…} with tail P(Z≥m)=41^{−(m−1)}. From the elementary sums of a geometric series and its derivative,
\[
 E[8Z]=8\frac{41}{40}=a,\qquad
 E[(8Z)^2]=64\frac{41\cdot42}{40^2}.                         \tag{7}
\]
The uniform offset R gives one lattice tooth per length a on average, with weight independent of R. Thus the intensity of (1) is one, and coincident distinct-label pair mass per unit length is (E[(8Z)^2]−E[8Z])/a=37/5. More generally, the stationary pair measure indexed by separation is purely atomic on aZ: the coefficient of separation ad for each nonzero integer d is
\[
 \frac1a E[8(1+v_{41}(H))\,8(1+v_{41}(H+d))]
   =\frac{42}{5}(1-41^{-1-v_{41}(d)}).                        \tag{8}
\]
Here a separation coefficient is the expected ordered distinct-label pair count with first coordinate in a real interval, divided by its length. To prove (8), expand each 1+v as Σ_{m≥0}1_{41^m|H+j} and use the exact simultaneous congruence probability 41^{-max(m,l)} if min(m,l)≤v_{41}(d), zero otherwise. The excluded double tail where both m,l≥v_{41}(d)+1 is exactly 41^{-1-v_{41}(d)} times the unrestricted sum. The latter is E[Z²] from (7). This demonstrates explicit nonindependence of the tooth weights. Every tooth contains labels, hence for an interval of length L the event of no label is exactly the event of no tooth, of probability (1−L/a)_+ by uniform offset (endpoints have probability zero). The simple diffuse Sine₂ process has no diagonal factorial atom, whereas (1) has the strictly positive one (7), independently of the canonical pair discrepancy. For example its unit-length void probability is \(36/41\); at one tooth spacing \(a=41/5\), the void probability is zero.

**Dependencies and boundary.** TRACE1458 (exact split bare dilation cycle lengths), TRACE1973 (actual simultaneous bare matching), TRACE1977 (sharp cubic canonical stability and native t=o(N^{-5/3}) window), TRACE1980 (sharp deterministic fixed factorial transport hierarchy). Only these maintained results and finite geometric/congruence identities are used; no randomization of the actual kick, external dependence, or fixed-coupling conclusion. The infinite limiting construction, dominated convergence, and use of prior analytic results are covered by independent analytic review; finite controls and Lean cover constituent integer/rational identities, not the full limit proof.

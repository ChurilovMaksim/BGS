# A microscopic spectral-boundary sieve: one static time-coboundary is invisible through the fourth-root corridor on the actual cold map

**Unheated result, all sufficiently large odd dimensions.** Let U=U_N be the literal deterministic map. Choose ONE independent Haar orientation for a deterministic traceless Hermitian rotor G=VQV* with sign-symmetric spectrum, ||Q||op≤C. For example take the centered symmetric (j−1/2)/N semicircle quantiles; do not resample the rotor as the kick varies. There is also the same conclusion for one normalized GUE G. For an integer k≥1 and real parameter h put

    Z_k(h) = exp[ih(G−U^k G U^(−k))] U.

Take k=k_N≤c log N with c>0 sufficiently small (any fixed k is allowed), and any a_N>0 with

    k a_N = o(N^(−1/4)/sqrt(log N)).                                         (1)

At one uniform common origin, for any fixed finite list of bounded unfolded intervals, with probability tending to one the counts of the original closed U in every interval are **exactly unchanged for all |h|≤a_N at once**. Probability is over the one independent frame and common origin. Conditional on the frozen frame the common-origin error probability tends to zero in probability, uniformly over h in this sense. If k a_N≤N^(−1/4−ε) for fixed ε>0, the conditional actual count comparison tends to zero almost surely on the 41-power tower under any joint coupling of frames across dimensions. No local rigidity, spectral simplicity, eigenspace distribution, count-UI, positive-time relaxation, or independently random return phases are assumed. This does not evaluate the unchanged law or its signed pair statistic.

Trace input: main BGS-TRACE-113, fixed_kick_uniform_trace_bound.md, supplies |Tr U_N^j|≤C_0 b^j, 1<b<sqrt(3+2sqrt2), for all sufficiently large odd N. More generally the theorem applies to any prescribed U with (1) and (k a_N)² max_(1≤j≤k)|Tr U^j|→0. For the native claim choose c log b<1/2. For the almost-sure geometric-tower assertion under the power margin one also requires polynomial decay of this mean term, as the chosen native c ensures. A generic full rotor without a time coboundary acts already at scale h≍N^(−1/2): the companion single-rotor theorem compares a full semicircle rotor at that scale to genuine positive microscopic Dyson time. The distinction here is the coherent time correlation in a *single static* nonlinear kick, not just trace covariance of a refreshed noise. We give no sharpness claim for the log factor or for the specific GUE-coboundary exponent.

## 1. Exact no-crossing test, requiring no independence of the perturbation entries

For Hermitian A denote C(A)=(I+iA)(I−iA)⁻¹. Fix a boundary ζ=e^(iθ) not in spec U, where θ is the common uniform origin plus a fixed unfolded endpoint. In any eigenbasis U=diag(e^(iθ_j)), let T=i(ζ+U)(ζ−U)⁻¹, the Hermitian diagonal with entries cot((θ−θ_j)/2). Multiplying the characteristic matrix on the left by I−iA gives

    (I−iA)(ζ−C(A)U) = ζ−U−iA(ζ+U).

It is invertible when 1 is not an eigenvalue of AT. Because T=|T|^(1/2)sign(T)|T|^(1/2), the nonzero spectrum of AT equals that of |T|^(1/2)A|T|^(1/2)sign(T) by cyclic permutation of finite matrix factors. Thus

    || |T|^(1/2) A |T|^(1/2) ||op < 1                                  (2)

guarantees no boundary crossing, including along the whole homotopy A→rA, 0≤r≤1. A continuous family A_h issuing from zero which satisfies (2) uniformly in h likewise has constant arc counts when (2) holds at each endpoint. The signs in T are immaterial for the sufficient norm test, but (2) is not a trace condition and diagonal cancellations are not assumed.

For any deterministic N points and a uniform θ,
    
    max_j |T_j| = O_P(N),       S=Σ_j |T_j| = O_P(N log(2N)).                  (3)

Each marginal cotangent has the standard Cauchy tail, regardless of the initial eigenvalues. The first bound is a union bound. For the second, the event max|T_j|>N² has probability O(1/N), whereas EΣ_j min(|T_j|,N²)≤CN log(2N). Markov gives tightness in the stated scale; the untruncated first absolute moment is infinite and is never used. Both statements are uniform over inputs and any finitely many endpoints translated by the same uniform origin.

For a complex matrix P on this eigenbasis, independent of the origin but not necessarily of U if U is prescribed, if max_(i,j) E |P_ij|²≤b_N² then conditional on θ,

    E || |T|^(1/2) P |T|^(1/2) ||HS²
       = Σ_ij |T_i||T_j| E|P_ij|² ≤ b_N² S².                              (4)

Thus the weighted norm is O_P(b_N N log(2N)), even with arbitrarily dependent entries and without a mean-zero requirement. For a remainder known only in operator norm use instead max|T_j| ||P||op. In particular any independent Hermitian Cayley field with the entry bound and b_N N log(2N)→0 leaves all fixed-window counts **unchanged with probability tending to one**, for its whole linear turn-on. A matched operator comparison of different spectra at the output is not needed. Power scale cannot in general be improved beyond b_N≍1/N from an entry-second-moment bound alone: on a clock take diagonal entries ±d/N with iid fair signs (small fixed d>0); the Cayley phases have unfolded shifts tending to ±d/π. A positive limiting fraction of adjacent gaps changes to 1±2d/π, changing the local law. This elementary example is not an example of a genuine time coboundary.

## 2. Turning the actual time-coboundary into a small Cayley field

Let F=Σ_(l=0)^(k−1) U^l G U^(−l), B=UFU*. Then F−B=G−U^k G U^(−k). Actual unitary conjugation by exp(−ihF) reduces the spectrum of Z_k(h) **exactly** to that of W_h U with
    
    W_h= exp(−ihF) exp(ih(F−B)) exp(ihB).

Earlier BGS-FLOW-002 (coboundary_spectral_flow_bound.md) gives this k=1 normal form and its second-order commutator; BGS-FLOW-003 and 012–017 treat related quadratic noise/refreshed chains. The new input here is microscopic original-window no-crossing for a single frozen kick on the whole corridor, not the invention of that normal form. On ||G||≤C', for |h| k≤c₀, W_h−I=O((hk)²) in operator norm. Its Hermitian Cayley field A_h=−i(W_h−I)(W_h+I)⁻¹ is well-defined and has
    
    A_h=h² P₂ + h³ P₃ + E_h,         ||E_h||op ≤ C (k|h|)^4,                 (5)
    P₂=(i/4)[F,B].

For completeness write D₁=−iF, D₂=i(F−B), D₃=iB. The degree-m coefficient of W is Σ_(a+b+d=m) D₁^a D₂^b D₃^d/(a!b!d!). Their first sum vanishes. The quadratic coefficient is one half the sum of pair commutators, equaling −[F,B]/2; multiplying by −i/2 gives P₂. The cubic coefficient times −i/2 is P₃; the inverse (W+I)⁻¹ correction starts only at fourth order since W−I has no linear term. Thus P₃ is a fixed homogeneous self-adjoint degree-three matrix polynomial; after expanding F,B its total monomial coefficient mass is O(k³), with deterministic unitary powers between copies of G. The remainder is uniform in the whole parameter interval by the exponential and inverse series norm bounds. The rotor has bounded norm surely; for normalized GUE one fixed norm bound holds except with exp(−cN) probability by a Gaussian sphere-net bound and all fixed higher norm moments are uniformly finite.

The sign symmetry of Q (or GUE) gives E P₃=0. For the orbital rotor its second moment is
    
    E(G X G)=c_N[Tr(X) I−X/N],   c_N=Tr Q²/(N²−1) ≤ C/N.                    (6)

Indeed conjugation equivariance gives the scalar and traceless summands of the second tensor, equivalently E G_ij G_kl=c_N(δ_ilδ_jk−δ_ijδ_kl/N). This follows by diagonal/permutation invariance and two-coordinate unitary rotations, or the scalar commutant of conjugation on the traceless matrix algebra: diagonal phase weights distinguish off-diagonal matrix units, permutations give their common scalar, and a 2×2 rotation relates traceless diagonal differences. Tr G=0 and Σ_ij E G_ij G_ji=Tr Q² then determine the two coefficients. For normalized GUE, use E(G X G)=Tr(X) I/N instead. In a product of G_i=U^i G U^(−i) and G_j, (6) gives c_N Tr(U^(j−i)) U^(i−j) plus a scalar, which cancels on taking the commutator. For i=j the entire commutator is zero. Therefore E P₂ commutes with U and
    
    ||E P₂||op ≤ C k² max_(1≤j≤k) |Tr U^j|/N .                              (7)

For r=2,3 the variance of EVERY complex entry in ANY prescribed basis is ≤C_r k^(2r)/N, uniformly over U. Indeed variation of any ⟨e,P_r f⟩ in one factor G is bounded by the HS variation times C_r k^r ||G||op^(r−1), by monomial telescoping and unitary contractions. For Haar V with bounded Q, G=VQV* is 2||Q||op-Lipschitz from HS to HS, giving the variance bound by the Haar Poincaré consequence of Meckes–Meckes, *Spectral measures of powers of random matrices*, [arXiv:1210.2681](https://arxiv.org/abs/1210.2681), Theorem 15 (or its concentration corollary). For normalized GUE the Euclidean Gaussian Poincaré inequality gives 1/N times the expectation of the squared real HS gradient; uniform operator norm moments give the same result. For a complex entry apply to its two real parts. This does not assert entry independence or a Gaussian limiting distribution of the quadratic field.

## 3. Uniform in kick parameter and genuine native readout

In (4) apply P=P_r−E P_r, with b_N=C_r k^r/√N. For any one of the translated spectral boundaries, (3)–(7) show that the supremum of the weighted Cayley norm over |h|≤a_N is bounded in probability by the sum of the following orders:

    (k a_N)² √N log(2N),     (k a_N)³ √N log(2N),
    (k a_N)² max_(1≤j≤k)|Tr U^j|,        N(k a_N)^4.                       (8)

Precisely, divide each contribution by its displayed deterministic bound to obtain a tight family (omit zero terms). In the mean and remainder terms use the operator/max rather than HS/sum form. The remainder in (5) holds uniformly for all h on the *same* norm-bounded event, and there are just two random polynomial coefficients in the centered terms. Thus NO uncountable union of failure probabilities is taken. By (1) and the true prefix bound each quantity vanishes. With probability tending to one all finitely many boundaries avoid every continuous W_h U, in both signs of h. Their exact counts are then identical to those of U for ALL h in the interval. This is stronger than pointwise expectation of a bounded continuous test. It implies equality of weak limits through these local count tests; it does not assert TV for unrounded continuous positions, mean-square motion of every eigenvalue, or transfer of a count moment without tail control.

For the a.s. geometric-tower assertion impose the power margin in the statement. In (3) require max|T_j|≤N^(1+δ) and S≤N^(1+δ) for any sufficiently small fixed δ>0. The union/truncated-mean proof costs O(N^(−δ)log N+N⁻¹). On those events (4) and Markov give polynomially decaying error for the centered terms by taking δ<ε; (7) and the fourth-order remainder vanish deterministically there (GUE also has the exp(−cN) exceptional norm event). Summing those joint error probabilities on N=41^n gives a finite sum. Fubini implies the conditional probabilities of a common-origin error, given the frozen sequence of frames, tend to zero in the following precise sense: for any coupling of frame marginals, summing the individual-frame common-origin error probabilities has finite mean and hence is finite almost surely. No cross-dimension independence is used.

The symmetric midpoint-quantile rotor is itself a legitimate nondegenerate direct microscopic Dyson probe from the preceding source: replacing the j/N quantiles there by midpoint ones changes every rotor eigenangle at t=O(1/N) by O(√t N^(−2/3)), giving o(1) maximum unfolded displacement. The quantile gap bound follows since among intervals of fixed short length ℓ in [−2,2] the least semicircle mass is at an edge and is bounded below by cℓ^(3/2). Thus genuinely the SAME frozen generator class that reveals nontrivial local heat under one direct multiplication is invisible as a temporally correlated difference to dramatically greater single-kick strength on the actual native family. No claim follows about replacing those correlated kicks by independent ones at the physical fixed map.

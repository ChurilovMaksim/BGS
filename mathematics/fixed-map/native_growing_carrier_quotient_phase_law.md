# Growing physical carrier: a majority-good conditional quotient phase law

**Registry:** BGS-TRACE-1920. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


A growing collection of independently selected macroscopic clock frequencies conditioned on the exact balanced signed physical carrier equation has, with relative density one, almost all slots admitting the actual small-denominator conditional trace, complex decoding and power-weighted phase laws. The good slots are treated **without removing the bad clocks from the carrier relation**: condition on the complete character restriction determined by the bad slots and pass to its exact quotient. The new input is an elementary uniform lattice sum bound on the actual signed carrier plus a total-gcd row budget. Combining the already derived actual power-weighted phase harmonic bound and the growing complex decoder then gives energy-weighted approximate winding masks of exponential complexity in the summed clocks, and joint decoded phase boxes at growing order without an exponential Fourier-error loss. This is native common-dual and marked information, not a result at the designated zero twist.

## 1. Carrier clock counts and majority-good rows

Fix a positive nondegenerate macroscopic band \(0<a<b\le5\), \(\mathcal I_N=[aN,bN]\cap\mathbb Z\), \(n=|\mathcal I_N|\asymp N\), and fixed \(0<\varepsilon<1\). Let \(s=2k\) be even, \(4\le s\le N^{1-\varepsilon}\), with any predetermined sign vector of k plus and k minus signs. Choose the s clocks independently and uniformly from \(\mathcal I_N\) with replacement and condition on the **exact physical carrier**
\[
 E=\{\sum_j\epsilon_j m_j=0\}.
\]
This is the uniform counting law on the actual balanced signed clock hyperplane, not a new randomization of the map; relative density assertions below concern clock tuples only. It also covers fixed s>=4, without needing that s grow at a particular rate. We do not assume tuples in this hyperplane have distinct clocks.

For m_j define \(g_j=\sum_{u\ne j}\gcd(m_j,m_u)\). Call slot j good if \(g_j\le N^{1-\varepsilon/2}\), bad otherwise. Write J for the good indices, J^c for the bad indices, l=|J| and b_*=s-l. Then
\[
  \boxed{\quad \Pr\{b_*/s>N^{-\varepsilon/4}\mid E\}
                \le C N^{-\varepsilon/4}\log(2N)=o(1).\quad}       \tag{1}
\]
For every such good slot its period differs from **every** other original period (if equal, one gcd is at least aN, too large for threshold at large N). In particular all good primitive orbits are mutually distinct and cannot have the same least period as any primitive bad slot. No distinctness of the bad slots is required.

Here are explicit elementary integer-clock probability bounds. If U is uniform on n consecutive integers and p_k the mass function of the sum of k independent copies, balanced signs give \(\Pr(E)=\sum_t p_k(t)^2\). Since \(\operatorname{Var}U=(n^2-1)/12\), Chebyshev puts at least a fixed positive mass of that sum in an interval of O(n sqrt(k)) integer points. Cauchy yields
\[
                         \Pr(E)\ge c/(n\sqrt k).                    \tag{2}
\]
For any signed sum of d>=2 independent copies of U (the signs need not be balanced), the mass at any integer is at most
\[
             (2\pi)^{-1}\int_{-\pi}^\pi |\phi_n(t)|^d\,dt
                             \le C/(n\sqrt d),                    \tag{3}
\]
where \(\phi_n\) is the uniform integer characteristic function. The shift of the interval only changes unit phase. For completeness, on |t|<=1/n,
\(1-|\phi_n(t)|^2=\mathbb E[1-\cos(t(U-U'))]\ge c t^2 n^2\), using the variance and |t(U−U')|<=1. Thus |phi|^d<=exp(−c' d n² t²) there. On 1/n<=|t|<=2pi/n, the difference U−U' lies in the integer interval [n/8,n/4] with a fixed positive probability for n sufficiently large; the corresponding absolute angles are in [1/8,pi/2], so |phi|<=rho<1 uniformly. On 2pi/n<=|t|<=pi, the exact sine quotient gives |phi|<=pi/(n|t|), since |sin(t/2)|>=|t|/pi. Integrating the three bounds gives (3): the Gaussian integral is O(1/(n sqrt d)), the middle has length O(1/n) times rho^d, and the last part is O(2^{1-d}/(n(d−1))). All constants absolute once n large. Ordinary Fourier inversion of an integer-valued variable proves the first inequality in (3).

Given any two specified clock positions i≠j, use independent uniform factors, (2) and (3) on the other s−2 positions. For every u,v∈I_N,
\[
 \Pr(m_i=u,m_j=v\mid E)
   \le n^{-2}\frac{C/(n\sqrt{s-2})}{c/(n\sqrt k)}
   \le C' n^{-2}.                                               \tag{4}
\]
The bound holds for every pair of sign choices and s>=4. No local central limit theorem, asymptotic dependence assumption, or growing s constant is needed. The elementary identity gcd(u,v)=sum_{d|u,d|v}phi(d), with \(\phi\le d\), gives for two unconditional copies \(\mathbb E\gcd(U,U')\le C\sum_{d\le bN}d^{-1}=O(\log(2N))\): the proportion of multiples of d in I_N is <=bN/(dn)<=C/d. By (4) the same upper bound, with new constant, holds for every distinct pair of positions conditional on E, including repeats. Hence \(\mathbb E(\sum_j g_j\mid E)\le C s(s-1)\log(2N)\). The number of bad rows is at most \(N^{-(1-\varepsilon/2)}\sum_j g_j\). Thus \(\mathbb E(b_*/s\mid E)\le C N^{-\varepsilon/2}\log(2N)\), and Markov proves (1).

The balanced sign requirement is for this relative-density proof, not for the deterministic conditional theorem below. Unbalanced carriers may have different conditioning rarity; we assert no probability bound (1) for them. The canonical s=2 opposite-sign carrier has equal clocks, hence both rows bad, not covered. The deterministic previous short-calendar condition of distinct periods with diameter floor(N^{1−epsilon}) implies all rows have a comparable total-gcd budget by (3) of the ninth-wave theorem; any fixed constant in that budget may be absorbed below. Thus it applies also to arbitrary sign patterns that satisfy the carrier. Such distinct growing resonances genuinely exist: divide s=4q consecutive available clocks into q disjoint successive quartets offsets (0,1,2,3) relative to their starts; assign plus signs to the outer two and minus to the inner two, or reverse in each quartet. Each quartet balances exact sums, and yields \(2^q((2q)!)^2\) distinct ordered compatible assignments for any specified balanced sign positions. Their existence does not imply the narrow-calendar family has full relative density in the whole macroscopic carrier. Even without a carrier, the same expected total gcd argument is easier, but (1) is specifically its genuine balanced signed version.

## 2. Deterministic good-slot theorem, conditioned on all bad images

Use exactly the maintained native W6 map, tau=10^-80, odd N, intended tower 41^n, L=S^{-1}, lambda=3+2 sqrt2, H=log lambda, kappa=3·10^10 tau, G_m=ker(L^m-I), actual root arrays f_j and monomial columns C_j of the ninth-wave growing-calendar theorem. Take any deterministic clock tuple in the band, with s<=N+1, and any set J of l>=1 indices satisfying \(g_j\le C_0' N^{1-\varepsilon/2}\) for all j∈J, where the sum in g_j is over **all other original positions, including J^c**. No probabilistic input is needed from now on; in particular this handles all-good nearby calendars, and every good subcollection on carriers in (1). Columns C_{ij}=c_{ij}L^{t_{ij}} with |c_{ij}|<=fixed C_0, at least one nonzero entry per column, r fixed, arbitrary dates and allowed character/conjugate/primitive or full-root arrays as before. Let Gamma=G_M^r, M=lcm of all original periods, A_j=C_jG_{m_j}, B_bad=sum_{u∈J^c}A_u. Fix ANY attainable character theta of B_bad and choose one extension gamma_0 to Gamma. Under uniform characters on hat Gamma conditioned on their restriction theta to B_bad, the remaining character is gamma=gamma_0 gamma' with gamma' uniform on the dual of the quotient \(\Gamma'=\Gamma/B_{\rm bad}\). Set \(\bar A:X_J=\prod_{j\in J}G_{m_j}\to\Gamma'\) by the sum of original good columns followed by quotient, and modify each good array by multiplying it by the fixed character conjugate(gamma_0∘C_j), preserving all native input norms and pointwise moduli. The conditional good transform product is exactly the product of those modified arrays' transforms on the quotient dual. All its phase assertions are in that chosen fixed character convention; squared return traces do not depend on a harmless scalar gauge.

For each j∈J the preimage of all other good image groups in this quotient is precisely
\[
 K_j=C_j^{-1}\left(B_{\rm bad}+\sum_{u\in J\setminus\{j\}} A_u\right),
\]
the preimage of the sum of all other ORIGINAL columns. The exact commuting period-annihilator/gcd argument from TRACE1910 gives \(|K_j|,\operatorname{ord}(v)\le C_0^2 e^{H g_j}\le\exp(C N^{1-\varepsilon/2})\) for v∈K_j. The kernel \(\ker\bar A\subset\prod_{j\in J}K_j\). The same explicit mixed-rational-order actual Hellinger formula as ninth-wave (1),(5), now with log denominator O(N^{1−epsilon/2}), yields a uniform \(\delta_N=Ce^{-cN^{\varepsilon/2}}\) upper bound for the sum of overlaps over all nonzero elements of each preimage and for the diagonal energy error. No bound on exponent or cardinality of B_bad itself is needed. The hypothesis on g_j is what makes its actual preimage small. This is not an arbitrary quotient theorem without that hypothesis.

All proof steps of the growing-calendar conditional theorem, sections 3–5, depend solely on these preimage and Hellinger estimates and exact character extension, not on how the period gcd sum was obtained. They therefore apply verbatim on the quotient dual, for every theta, with l in place of s and m_J=sum_{j∈J}m_j. In particular:

- Conditional first/same-sign degree-two means of any allowed good-slot transforms are O(e^{-cN}), balanced second/cross means equal actual one-slot inner products to O(delta_N), condition on all other original slot image restrictions. Every good product of per-slot degree<=2 has expectation as in ninth-wave (7), with error O(e^{-cN^{epsilon/2}}) in the all-balanced case and O(e^{-cN}) if any good factor unbalanced. The conditional absolute product bound is \( (1+C\delta_N)^l \). These results hold uniformly for every fixed theta and follow by iterating outside-image conditional Cauchy/mean estimates, no N^l loss.
- Conditional on B_bad, good high-trace occurrence counts satisfy exactly the binomial upper Chernoff (9) of that theorem with l instead of s and p_N=(1+C delta_N)/B; truncated mean upper tails are exp(-c_eta l/B). These hold uniformly in the chosen bad-character restriction and for the actual native squared returns. They do not prove an untruncated lower tail.
- The entire quotient Fourier array S_eta^J (the product of the actual modified good amplitudes with its exact phases) satisfies the phase-preserving decoder theorem there: root product p independent positive p_j, actual energy intensity R=|S_eta^J|²/sum_eta|S_eta^J|², q=bar A_*p, deterministic max-p decoder d(eta), E_N<=C e^{-cN^{epsilon/2}}, ||R−q||_1<=2E_N, ||d_*R−p||_1<=3E_N, and complex residual (normalized root amplitudes a_j)
\[
 \sum_\eta\left|\sum_{\bar A x=\eta}\prod_{j\in J} a_j(x_j)
                   -\prod_{j\in J}a_j(d(\eta)_j)\right|^2\le E_N.
\]
The positive p_j, the fibers of bar A and the max-p decoder do not depend on theta, although the complex phases of the selected products generally do. Shannon entropy is chi m_J+O(l), fixed-fraction typical information tails O_delta(e^{-c_delta N^{epsilon/2}}). All alphabet logs are O(Nl). The complete compatible-dual original product conditional on theta is this good product multiplied by the fixed value of the bad trace product; if that scalar is zero, the good law still exists but no conditional normalized law for the zero whole product is asserted.

One useful signed consequence of the uniform conditioning: for any integrable complex multiplier G depending only on the bad-image restriction and any chosen per-good-slot degree<=2 monomials, the all-balanced factorization error after multiplication by G is bounded by O(e^{-cN^{epsilon/2}}) E|G|, and the unbalanced conditional product expectation multiplied by G is bounded by O(e^{-cN}) E|G|. This follows by the tower law and uniform conditional estimates, not by dividing by a bad expectation. For example on the density-one balanced carrier event (1), l=s−o(s)>0 and b_* log N = o(N) since b_*<=s N^{-epsilon/4}<=N^{1-5epsilon/4}. Taking G to be the product of actual bad-slot transforms of total degree<=2 each incurs sup <=(N+C)^{2b_*}=exp(o(N)); if any good slot is unbalanced the complete common-dual signed product average is still O(e^{-c'N}). In particular the signed one-factor-per-original-slot product (both physical trace signs) has this small average, without changing its carrier constraint. This is a common-dual / marked zero-offset estimate, not the physical trace product at the pin.

## 3. Direct raw affine-library suppression on the majority-good carrier

For the original map A=sum of ALL original column homomorphisms in Gamma (not the quotient), fix any attained offset eta and one feasible root tuple x^0. For every other feasible tuple x, A(x−x^0)=0, thus each good x_j lies in the single coset x_j^0+K_j with |K_j|<=exp(C N^{1−epsilon/2}). Bound the feasible absolute sum by removing all other restrictions after these good coset inclusions:
\[
 \left|\sum_{Ax=\eta}\prod_{j=1}^s f_j(x_j)\right|
 \le\prod_{j\in J}(|K_j|\|f_j\|_\infty)\prod_{u\in J^c}\|f_u\|_1.
\]
Uniform actual pointwise and L² bounds give \(\|f_j\|_\infty\le C e^{-(H-\kappa)m_j/2}\), \(\|f_u\|_1\le\sqrt{D_{m_u}}\|f_u\|_2\le C e^{H m_u/2}\). Therefore on (1)'s majority-good tuples,
\[
 |S_\eta|\le\exp\left[-(H-\kappa)m_J/2+H m_{J^c}/2
                          +C l N^{1-\varepsilon/2}+O(s)\right]
             \le e^{-c Ns}.                                    \tag{5}
\]
Here m_{J^c}<=bN b_*=o(Ns), m_J>=aN(s−b_*), and H−kappa>0. Constants uniform all offsets and carrier tuples satisfying (1). Nonattained offset gives zero. Since estimate is on an absolute root sum, additional root restrictions only improve it (not an arbitrary signed cancellation inference). Any deterministic bounded mask selecting at most exp(c' Ns) distinct exact attainable offsets for sufficiently small c'<c has exponentially small absolute sum, even depending on the tuple and N. This is direct suppression of exponentially many raw marked affine terms on the actual density-one growing balanced carrier, irrespective of how the bad slots repeat. It does not assert deletion for all attained offsets or on the exceptional clock tuples outside (1); their unweighted raw amplitude sums are not controlled by relative counting density alone. In particular no full carrier moment limit is inferred.

## 4. Actual growing decoded-phase angular laws and exponential approximate masks

Use also the separately independently checked ninth-wave real-power phase theorem, equation (5) at q=2, with actual TRACE625 (W1)–(W6) full native sector harmonics. For every slot with true energy law p_j and any structure character xi, including character-multiplied/conjugated/primitive arrays, all harmonics 1<=|h|<=c_1 N satisfy
\[
         |\mathbb E_{p_j}[\xi(x)\zeta_j(x)^h]|\le e^{-c_2N}    \tag{6}
\]
for fixed positive constants c_1,c_2 and sufficiently large N uniform on the band. Absorb the fixed prefactor by reducing c_2. Here zeta_j is the modified actual phase under any fixed bad-character theta, with arbitrary unit convention at zero amplitude. The finite-group extension and Fourier norm used below are exact probability-normalized Fourier coefficient norms with convolution algebra convention, not counting norms.

Under the independent positive product p of good root energies, for any character xi of im bar A, factor the expectation of xi(bar A x) prod_j zeta_j(x_j)^{h_j}. If **k_0** of the good charges h_j lie in the range 1<=|h_j|<=c_1N, each of those k_0 factors contributes e^{-c_2N}, all other factors at most 1 regardless of their possibly enormous charges. Consequently for any mask D on im bar A,
\[
 \left|\mathbb E_R[D(\eta)\prod_{j\in J}\zeta_j(d_j(\eta))^{h_j}]\right|
       \le e^{-c_2 N k_0}\|D\|_{\mathcal A}
                       +3E_N\|D\|_\infty,\qquad k_0\ge1.         \tag{7}
\]
Indeed factor under p, Fourier invert D, transport the entire bounded test once by the decoder L1 estimate. This allows Fourier cost exponential in the number of genuinely charged clocks times N, not merely exponential in N. Uniform for every fixed bad-character restriction. No growing prefactor from uncharged or large-charge slots, since their normalized actual expectations are bounded by one.

For the actual normalized complex quotient coefficients s_eta=S_eta^J/||S^J||_2, z= s_eta/|s_eta| its actual phase (arbitrary unit at zero), and the chosen native product amplitude u_eta=prod_j a_j(d_j(eta)), equation (12) of the growing theorem gives ||s−u||_2<=C sqrt(E_N) after normalization. The pointwise inequality |s_eta||z−z_u|<=2|s_eta−u_eta| and Cauchy yield E_R|z−z_u|<=C sqrt(E_N), including zero coefficients. Take all charges h_j=h with 1<=|h|<=c_1 N; then k_0=l, z_u=product chosen phases (zeros contribute only O(E_N) probability). The unit-circle telescoping bound |z^h−z_u^h|<=|h||z−z_u| and (7) give
\[
       |\mathbb E_R[D(\eta) z(\eta)^h]|
           \le e^{-c_2 N l}\|D\|_{\mathcal A}
                    +C(E_N+|h|\sqrt{E_N})\|D\|_\infty.           \tag{8}
\]
For bounded masks ||D||_infty<=1 of Wiener cost <=exp(c' Nl), fixed c'<c_2, this is stretched-exponentially small in N uniformly in l<=N+1 and all such h. In particular an angular Fejér peak for D=1 of degree K~c_1N/3 bounds every short arc of 1/K by O(1/K), and the same positive Jackson smoothing as ninth-wave gives, for every 0<=D<=1 of this cost and every circle arc I,
\[
  |\mathbb E_R[D(\eta)1_{\{z\in I\}}]-\mathbb E_R D\ |I||=O(1/N). \tag{9}
\]
Here |I| normalized Haar length. The smoothing error in actual R is O(1/K) by marginal arc bounds and quartic-tail Jackson kernel; multiplying by D does not increase it. At most O(K) Fourier terms up to degree <2K, each obeys (8), and their sum remains negligible. These are **unnormalized selected energy** discrepancies, not conditional estimates after dividing by an arbitrary tiny mask probability.

When B_bad is trivial, actual winding image is a finite subgroup of a fixed 2r-dimensional toral grid with integer denominator D_grid=prod_{j∈J} |G_mj| and log(2D_grid)=O(Nl). For a half-open interval of a representative grid coordinate, its normalized finite Fourier coefficients have sum O(log(2D_grid)) by the geometric-sum quotient; products give rectangle norm O(log(2D_grid)^{2r}). Wraps split a fixed number of boxes. Once-counted unions of K_0 arbitrary such rectangles partition into O_r((K_0+1)^{2r}) disjoint product cells by all endpoints (including singleton endpoints if necessary), so their exact norm is <=C_r(K_0+1)^{2r}(log(2D_grid))^{2r}. Restriction decreases this norm; precomposition with any fixed common date on each row preserves the ambient grid norm before restriction. Thus (8)–(9) allow even K_0<=exp(c' Nl/(2r)) arbitrary boxes with fixed c'<c_2 and slack for the polynomial factor. This is a geometric approximate mask class at arbitrary widths and endpoints, containing arbitrary numbers of actual offsets, with complexity exponential in summed clocks for growing l. If B_bad nontrivial, the quotient does not come with those representative physical coordinates; (7)–(9) assert the finite-quotient Fourier norm criterion only. A geometric mask in the original carrier descending to the quotient may use this criterion if its norm is controlled; no arbitrary quotient-coordinate rectangle count is presumed.

### Joint decoded phase boxes at growing order

Unlike a direct summation of the decoder transport error over exponentially many joint Fourier modes, one can transfer a bounded joint box test only once, then use a factorized estimate on the true independent positive root law. This gives a growing-dimensional joint angular result. For any arcs I_j, a nonnegative mask 0<=D<=1 of ||D||_A<=exp(c' N) (fixed c'<c_2, independent of l),
\[
 \left|\mathbb E_R[D(\eta)\prod_{j\in J}1_{\{\zeta_j(d_j(\eta))\in I_j\}}]
               -\mathbb E_R D \prod_{j\in J}|I_j|\right|
          \le C l/N + C e^{-cN^{\varepsilon/2}}.              \tag{10}
\]
For proof transfer the entire bounded event and its uncharged mask to p at cost O(E_N) by (11) of the growing theorem. On p each marginal actual angle has O(1/N) smoothing error by (6) and the one-dimensional Fejér/Jackson argument. Replace each arc indicator by its convolution with normalized positive Jackson kernel of degree <2K, K~c_1N/3. Each smoothed factor lies in [0,1], so telescoping products shows total expectation error O(l/N) even after multiplication by D. Its Fourier constant term is |I_j|, and sum of absolute nonconstant coefficients <=C log(2N) by the explicit arc Fourier coefficient bound 1/(pi |h|) and the kernel coefficient bound 1. Expand the smoothed product under p and group terms by the number k of nonzero charges. The exact factorization and (6) bound total nonconstant contribution by
\[
 \|D\|_{\mathcal A}\left[(1+C\log(2N)e^{-c_2N})^l-1\right]
                    \le C e^{-c''N}                            \tag{11}
\]
for l<=N+1 and fixed c'<c_2. Zero coefficients for some arcs or their endpoints cause no issue; the bound uses |I_j|<=1. This is crucial: we do **not** sum transport errors over O(N^l) Fourier modes. The bounded event was transferred once before expansion. Restoring the uncharged expectation from R costs O(E_N) only. In the growing calendar l<=N^{1−epsilon}+1, and in the balanced carrier l<=s<=N^{1−epsilon}, (10) tends uniformly to zero even with l growing. It is an absolute discrepancy for rectangular angular events, not a relative estimate for boxes of exponentially tiny probability and not total variation to a continuous product Haar distribution. No full phase independence is asserted. For B_bad trivial exponential-rectangle-window cost exp(c'N) suffices for (10) as above, while (8) allows the much larger exp(c' Nl) cost for the single product winding phase. This distinction follows from number of good charged factors, not any independence hypothesis on the actual phases.

## Scope and remaining pin obstacle

The density statement (1) concerns actual growing balanced signed clock tuples across the full macroscopic band (with replacement). Good-slot conditional theorems are deterministic for every tuple satisfying the row budget, including arbitrary sign patterns, and retain every bad slot's character restriction and the original carrier relation. The controlled phase observables are those of actual native rooted/decoded winding coefficients under positive energy laws. All Fourier masks on the quotient are tested by their precise normalized Wiener norm. The direct original affine bound (5) covers exponentially many but not all offsets and not exceptional carrier tuples; density-one alone does not control their raw trace weights. The unbalanced good conditional product suppression is a common-dual average, not evaluation of F at a specified character. No convergence of the unweighted full factorial moment at growing order, canonical equal-time pair, or BGS is asserted. Equal-clock pairs are specifically non-good; at the canonical s=2 physical resonance there are no good slots. The physical pin still requires summation of the real native phases with their raw amplitude weights over all offsets, a task neither energy discrepancy nor the available L² decoder precision certifies pointwise. No new external mathematical theorem is invoked: the carrier bound and all remaining algebra/conditioning/smoothing follow directly from the maintained and independently reviewed native inputs cited above.

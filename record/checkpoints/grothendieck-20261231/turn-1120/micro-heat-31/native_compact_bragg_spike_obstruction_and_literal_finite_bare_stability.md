# A fixed compact Fourier spike obstructs scalar Lévy relaxation to Haar at finite time: actual native bare/perturbed controls

This note gives a concrete measurable compact-clock obstruction and an explicit literal finite-dimension lower bound. On the actual native 41-power family, the bare full revival trace is an obstruction to equality of the complete one-ratio scalar law with Haar at **any fixed finite** auxiliary Lévy age. The same obstruction persists for genuinely perturbed native matrices with coupling in a quantified vanishing-coupling window extending beyond the previously proved canonical pair stability window. At the prescribed literal fixed coupling τ=10^-80, the explicit finite revival bound below holds through all n≤29 directly, then the maintained sharper native controls extend a weaker single scalar excess to every n≤33; it is not an asymptotic obstruction at fixed τ and we do not claim literal BGS failure. No second-moment UI of the perturbed spectra is assumed.

## 1. Compact normalized Fourier-spike condition necessary for scalar Haar at one fixed Lévy time

Let U_N be deterministic finite spectra, q_m=N^-1 Tr U_N^m, and let m_N/N→α∈(0,∞). Suppose limsup_N |q_(m_N)|>0. We prove that the entire positive **one-ratio family** of the actual finite central cot-level Lévy flow at any fixed t≥0 cannot converge to the unit Sine/Haar one-ratio reference. This statement concerns equality of the scalar family at that time, not an obstruction to an isolated one-parameter observable accidentally having its Haar value.

Indeed pass to a subsequence with |q_(m_N)|≥c>0. Write V_N for the flowed finite random unitary, whose multiplier is independent of one retained uniform origin X. The exact holomorphic trace identity from the raw low-band Lévy conservation theorem gives

    E q_m(V_N)=exp(−2π t m/N) q_m(U_N).                      (1)

At a fixed positive height h define the normalized positive microscopic Cauchy-smoothed density X_(N,h)(X+u/N) at root displacement u. Choose the Fourier sign convention

    X_(N,h)(X+u/N)=1+2 Re Σ_{m≥1} e^−hm/N q_m(V_N) e^(2π i m(X+u/N)).

(The opposite root convention only conjugates the following identity.) Put α_N=m_N/N and define the local modulated average over a fixed real length L>0,

    Y_(N,L)(X) = L^-1 ∫_0^L e^(−2π i α_N u) X_(N,h)(X+u/N) du.

The common-origin Fourier coefficient at m_N is exact:

    E_X [Y_(N,L)(X)e^(−2π i m_N X)] = e^−hα_N q_(m_N)(V_N),

since the modulation cancels the unfolded root shift of just that frequency. Thus (1) and the elementary triangle inequality give, for every L,N,

    E_{V,X}|Y_(N,L)| ≥ e^(−(h+2πt)α_N) |q_(m_N)(U_N)|.   (2)

The prelimit rooted processes have first intensity exactly one and are tight. Suppose their one-ratio scalar family converges to the unit Sine reference and pass to any weak rooted subsequential law Q. Bounded positive-ratio weak continuity implies Q has all unit Sine scalar ratios. In particular Q has intensity one and the unit Sine ordinary second-difference measure: to recall the prior scalar uniqueness argument, take small positive contrast d=H−h at a fixed lower height h, use the exact mean of the positive contrast integral S_d=∫_h^(h+d) X_r dr to recover intensity from (1−E e^−S_d)/d. Then equality of ratios, Fatou for 2(e^−S_d−1+S_d)/d², and domination S_d/d≤C X_h first establish finiteness and then equality of E X_h² with unit Sine, for every h. The positive Cauchy convolution converts these to Stieltjes transforms of the symmetric ordinary second-difference measure, whose uniqueness identifies the measure (as explicitly proved in the earlier scalar source dc2cc3be). This deduction is from equality of the bounded scalar family; it never assumes prelimit second UI.

For completeness the fixed-L first absolute moment in (2) passes to Q. The modulated average is integration of a continuous integrable kernel (average of translates of the Cauchy kernel with bounded complex modulation), whose expected absolute tails are small uniformly N by exact first intensity, since α_N→α and L is fixed. It therefore converges in law to

    Y_L=L^-1 ∫_0^L e^(−2π i α u) X_h(shift_u ξ)du, ξ∼Q.

Its absolute value is dominated by the same average with no modulation. That nonnegative average converges weakly by the same kernel argument, has finite-N mean one and limiting mean one because Q retains intensity. Hence it is uniformly integrable (elementary matching-means criterion), and E|Y_(N,L)|→E_Q|Y_L|. Equation (2) gives the nontrivial lower bound

    E_Q |Y_L| ≥ c e^(−(h+2πt)α)                         (3)

for every L>0. In particular any intensity-preserving Q with finite second Poisson moment and with this spike must have a nontrivial Bragg atom at frequency α in the Cauchy-field covariance spectrum: the modulated Cesàro kernel squared converges to the indicator singleton α in that finite spectral measure. The mean-one constant component contributes zero as L→∞ since α>0, so its atom mass is at least c² e^−2(h+2πt)α. This observation is optional; the contradiction here can be proved directly with the known Sine covariance.

Because Q's ordinary second-difference measure is the unit Sine measure, its Poisson field covariance equals that of unit Sine, whose continuous Fourier spectral density is

    e^−2h|k| min(|k|,1), k∈R.

Indeed the sine kernel sin(πx)/(πx) has Fourier indicator of [-1/2,1/2], so the Fourier transform of its squared modulus is the triangular (1−|k|)_+, the ordinary self term contributes one, and Cauchy convolution multiplies by e^−2h|k|. Thus

    Var(Y_L)=∫ e^−2h|k| min(|k|,1)
          | L^-1 ∫_0^L e^(2π i(k−α)u)du |² dk →0

by dominated convergence: pointwise decay except at the Lebesgue-null singleton k=α and integrable density. Its mean likewise tends zero. Hence E|Y_L|→0, contradicting (3). We have proved the necessary condition

    q_(m_N)(U_N) →0 for every m_N/N→α>0

if the full scalar one-ratio family at any one fixed finite Lévy time is Haar. It remains meaningful even though weak Sine does not in general control unbounded prelimit pair moments. This condition is not sufficient for scalar equality.

## 2. Actual bare arithmetic and an explicit native perturbation norm bound

Use the exact original finite A_N and bare M_N on N=41^n, n≥1, with variable coupling κ, U_N(κ)=exp(iNκ A_N)M_N. Let T=5·41^(n−1)=α_0 N, α_0=5/41. Native exact bare arithmetic TRACE1458 gives M_N^T scalar and the bare Weyl action's orbit length T for every primitive support frequency. Thus |q_T(M_N)|=1 exactly. The literal A_N has fixed 32 nonconstant raw Weyl coefficients c_ell=a_ell/4000, as in FM001/TRACE1516 and native_bare_revival_scalar_intensity_mark_rigidity.md. From the displayed Gaussian-integer numerators,

    Σ_ell (|Re a_ell|+|Im a_ell|)=4744,
    Σ|c_ell|≤4744/4000<2.                                 (4)

All original support labels are distinct and primitive mod41 at every level n≥1 (their coordinates have |a|≤1,|b|≤9). Thus the bound and exact orbit arithmetic need no dimension-dependent alias exclusions.

Let δ=Nκ and Q_b=Ad M_N. For 1≤H≤T define the exact finite averages

    A_H=H^-1 Σ_{j=0}^{H−1} Q_b^j A_N,
    B_H=H^-1 Σ_{j=0}^{H−2}(H−1−j)Q_b^j A_N.

The exact coboundary identity A_N=A_H+B_H−Q_b B_H is elementary. For any two original support frequencies, since each has orbit length T, at most H pairs of time indices j,k∈[0,H−1] can bring their bare iterates together: for each j there is at most one k in the interval satisfying the required residue modulo T. Exact raw Weyl orthogonality and (4), also for any time weights of modulus at most one, thus give

    ||A_N||op,||A_H||op≤2,
    ||A_H||_(2,N)≤2/√H,      ||B_H||_(2,N)≤2√H,
    ||Q_b B_H−B_H||op≤4.                                 (5)

Here ||·||_(2,N)=N^-1/2||·||HS. Constant scalar Weyl phases do not affect any norm bounds. This is the explicit-constant version of the genuine arithmetic average in TRACE1973, valid through all H≤T, not just logarithmic clocks.

Using bare covariance, the exact conjugated kicked map is

    U'_N=e^(−iδ B_H) U_N(κ)e^(iδ B_H)
        =e^(−iδ B_H)e^(iδ A_N)e^(iδ Q_b B_H)M_N.

For Hermitian X,Y and any real δ, the exact Duhamel bound in unitarily invariant norm is
||e^(iδX)e^(iδY)−e^(iδ(X+Y))||≤δ²||[X,Y]||/2; it comes by twice integrating the unitary product derivative. Combine the first two factors: ||[B_H,A_N]||_(2,N)≤8√H by (5), costing 4δ²√H. Combine the resulting exponent A_N−B_H with Q_b B_H: use [A_N−B_H,Q_b B_H]=[A_N,Q_b B_H]−[B_H,Q_b B_H−B_H]. The norms are ≤8√H and ≤16√H respectively, costing 12δ²√H. The sum exponent is A_H by the exact coboundary. Finally ||e^(iδA_H)−I||_(2,N)≤|δ| ||A_H||_(2,N). Therefore

    ||U'_N−M_N||_(2,N)
        ≤ 2|δ|/√H +16δ²√H.                               (6)

No small-δ operator exponential expansion is used in this bound. Telescope the two unitary Tth powers and test their normalized traces; the conjugation leaves the native spectrum unchanged and the bare trace modulus equals one. This yields the explicit actual revival estimate

    |q_T(U_N(κ))|
       ≥ 1−T [2|δ|/√H+16δ²√H],       every 1≤H≤T.         (7)

This is a quantitative bare/perturbed estimate at one exact compact complementary-frequency clock, not a phase-averaged surrogate.

## 3. Wider vanishing-coupling obstruction and literal finite range

If |κ_N|≤a_N/N² and a_N≥0 with a_N=o(N^(1/3)), choose H=floor(T/(1+a_N)). For all large tower levels H≥T/[2(1+a_N)] and H≤T/(1+a_N). With α_0=5/41<1/8, insert |δ|≤a_N/N into (7) to get

    1−|q_T(U_N(κ_N))|
      ≤ [2√(2α_0)+16 α_0^(3/2)] a_N√(1+a_N)/√N
      <2 a_N√(1+a_N)/√N →0.                              (8)

This extends the known vanishing-coupling canonical stability condition a_N=o((N²/log N)^(1/7)) insofar as the **normalized revival spike**, not the entire canonical pair statistic, is concerned. More generally if |κ_N|≤c N^−5/3 for a sufficiently small fixed c>0, then choose a_N=c N^(1/3): the limiting lower bound in (8) is 1−2 c^(3/2)>0. Thus the scalar obstruction in §1 applies to these actual quantizations at every fixed finite auxiliary Lévy time. The zero-kick bare case is immediate as well.

For the literal fixed τ=10^-80, take the exact rational a=N²/10^80, δ=N/10^80, T=5·41^(n−1), H=floor(T/(1+a)). For each integer 1≤n≤29 the conservative rational enclosure

    T[2δ/floor√H + 16δ² ceil√H] < 1/500                 (9)

is verified by the independent finite integer replay, using exact fractions, integer division and integer square root. In each case H≥1. Consequently the **actual literal unmarked** normalized revival spike satisfies

    |Tr U_(41^n)(τ)^T|/41^n >499/500,      1≤n≤29.         (10)

The bound remains a large finite range (at n=29 N≈5.9·10^46); it does not assert an infinite stable subsequence. At n=30 the particular bound (9) is no longer useful, and the prescribed τ>0 eventually lies outside every vanishing-coupling window in (8). No actual trace lower bound or BGS disproof at arbitrarily large fixed-τ dimensions follows.

At each of the certified finite dimensions the exact flowed holomorphic mean in (1) therefore retains magnitude > (499/500) exp(−2πt α_0) at every finite t. This is an actual finite compact-frequency Bragg precursor, not a claim that the finite scalar ratio equals its weak limit.

## 4. Scalar ratio stability under the same central flow, uniformly in its time

A complementary signed scalar comparison holds for every finite t, indeed uniformly t≥0. Couple the flows by the SAME random central left multiplier V. Conjugation of U_N(κ) to U'_N does not change its flowed spectral law because the central multiplier distribution is invariant under that conjugation. Then ||V U'_N−V M_N||_(2,N)=||U'_N−M_N||_(2,N). Use the exact finite eigenangle path lemma from TRACE1973 §2: choose the Hermitian principal logarithm K of the unitary relative to VM_N, whose normalized Hilbert–Schmidt norm satisfies ||K||_(2,N)≤(π/2)||VU'_N−VM_N||_(2,N) by the scalar principal-angle bound. Along the path e^(isK)VM_N the squared eigenangle velocities in radians, averaged over labels, are at most ||K||_(2,N)^2 by spectral-block compression; integrating gives one RMS endpoint matching including all crossings. In unfolded turns this is at most N||U'_N−M_N||_(2,N)/4. No simple spectrum is required.

For the real positive one-ratio the root potential is the periodization of g(x)=log(((b+a)²+4π²x²)/((b−a)²+4π²x²)). It is even and decreasing on x>0, with derivative L¹ norm 4 log((b+a)/(b−a)). The periodized derivative over the root circle has no larger L¹ norm. For a matched pair of label coordinates differing by unfolded d, root-averaged absolute potential difference is at most |d| ||g'||_1/N, by periodic translation and the fundamental theorem of calculus. Sum all labels, use the one-Lipschitz exponential on nonnegative arguments, then RMS ≥ mean absolute displacement. This gives the exact comparison of the full actual flowed scalar means

    |Z_(N,t)(U_N(κ);a,b)−Z_(N,t)(M_N;a,b)|
       ≤ log((b+a)/(b−a)) N [2|δ|/√H+16δ²√H].            (11)

The right side is independent of t and preserves the actual spectra (the common central noise is only a comparison). Thus the vanishing-coupling window in (8) indeed preserves every fixed bounded one-ratio probe under *arbitrary joint auxiliary flow times*, not only the unheated revival spike. For the fixed literal τ at n≤29 use (9) to obtain the explicit bound < (41/2500) log((b+a)/(b−a)); it is finite-dimensional, not an asymptotic fixed-coupling conclusion.

## 5. A single explicit scalar excess at genuine positive microscopic Lévy age in the literal finite range

We can strengthen the finite spike into a direct signed scalar inequality, without count UI, for the actual literal matrices at every n=1,...,29. Fix

    α=5/41,  h=41/5=1/α,  d=1/10,
    a=d/2=1/20,  b=h+d/2=33/4,  0≤t≤1/2.

Here t is the auxiliary microscopic Lévy age and the physical kick remains exactly τ=10^-80. At each finite output let

    G=d^-1 ∫_h^(h+d) X_s ds.

It is positive with exact mean one under the common origin and flow, and the actual normalized one-ratio expectation is Z_(N,t)(a,b)=E exp(−dG). Its Fourier coefficient at the exact compact revival T=αN, using (1) and (10), gives

    E|G−1| ≥ |E[(G−1)e^(−2π i T X)]|
       ≥ r := (499/500) exp[−hα−2πtα]
                    (1−exp(−dα))/(dα).                     (12)

No spectral second-moment convergence is involved: the coefficient is a linear normalized trace mean.

For any nonnegative random G of mean one the pointwise convex Taylor remainder on G≤1 satisfies

    exp(−dG)−exp(−d)+d exp(−d)(G−1)
         ≥ (d² exp(−d)/2)(1−G)_+²,

and on G>1 its left side is nonnegative by convexity. This is simply the lower bound d² exp(−d) on the second derivative between G and 1 when 0≤G≤1. Since E(G−1)=0, E(1−G)_+=E|G−1|/2, and ordinary Jensen gives E(1−G)_+²≥r²/4, we get the dimension-uniform actual lower bound

    Z_(N,t)(a,b) ≥ exp(−d)+ d² exp(−d) r²/8.                (13)

For the finite Haar reference, the exact unitary trace moments E|Tr U^m|²=min(m,N) give

    Var_Haar X_s= (2/N²) Σ_(m≥1) e^−2sm/N min(m,N)
             ≤ (2/N²) Σ_(m≥1) m e^−2sm/N
             =1/[2N² sinh²(s/N)] ≤ 1/(2s²).

Thus Var_Haar G≤1/(2h²) by averaging and Jensen for the square. The convex Taylor upper remainder of exp(−dG) has bound d²(G−1)²/2 on all G≥0, so

    Z_Haar,N(a,b) ≤ exp(−d)+d²/(4h²).                      (14)

Subtract (14) from (13). Since (1−exp(−dα))/(dα)≥exp(−dα), hα=1 and t≤1/2,

    exp(−d) r² ≥ (499/500)^2 exp[−d−2−2πα−2dα].

Using the elementary standard bounds π<22/7 and e<3, the absolute value of this exponent is at most 1/10+2+220/287+1/41<3, so exp(−d)r²>(499/500)^2/27. The finite scalar difference is therefore strictly bounded below by the following explicit positive rational number:

    Z_(N,t)(actual U_N(τ);1/20,33/4) − Z_Haar,N(1/20,33/4)
      > (1/800)[(499/500)^2/27 − 50/1681]
      = 81070681/9077400000000 > 1/120000.                  (15)

The inequality concerns one fixed bounded positive scalar probe at every genuine positive microscopic Lévy age up to 1/2 and every certified literal dimension 41^n, 1≤n≤29. It is not a form-factor variance inferred by an unjustified small contrast limit at growing N. It applies as well in the bare limit and asymptotically in the vanishing-coupling subwindow where the revival bound is at least 499/500 eventually. At the fixed τ the finite certificate stops at n=29; (15) is NOT a disproof of scalar Haar at fixed τ as n→∞. It quantifies why the actual weak bare-perturbation regime is not a useful numerical proxy for asymptotic fixed-coupling microscopic universality.

## 6. Existing sharper literal return controls extend the scalar excess to all tower levels through 33

Three maintained actual finite-level estimates cover the four remaining levels. Their hypotheses are the identical literal fixed zero-character operator and exact Cartan revival clock T=5N/41, with the original bare scalar phase ω retained. We use only their proved full matrix/trace estimates, not another ensemble or an all-dimension extrapolation.

- **n=30:** TRACE806 source `physical_native_41power_double_abel.md` SHA256 `9ee7fdf37ee76e5f61427aa7eb0be2d8f96462f42cd65b2b5c6928bc8850735e`, exact double Abel summation, gives an ordered block bound Δ and the concatenation estimate (m+L)Δ/L for m physical dates, uniformly including a shorter last block. Its guarded upper bound <.024 uses only m+L<1.708N and fixed block parameters at this n; that inequality holds also for the shorter actual clock m=T. Thus the same proof at m=T gives ||ω^-1 U_N^T−I||_(2,N)<.024. The elementary normalized unitary chord identity 1−Re(ω^-1 q_T)=||ω^-1 U_N^T−I||²_(2,N)/2 then gives |q_T|>1−.024²/2>.9997. This uses the all-length block estimate, not an inference from the four longer canonical return values.

- **n=31,32:** TRACE807 source `physical_native_41_cayley_spectral_barriers.md` SHA256 `7d13f95f71d972a9b452d58effeb813f984a7be72e5abd5fcd331915099cb7e6`, proves genuine one-step spectral barriers about each bare tooth, with missing label mass L_bad independent of the test clock. Its bound at m=kT is Re(ω^-k q_m)≥1−(2πkε)^2/2−2L_bad with the original ε and bad mass. For n=31 the verified constants give >.99666 uniformly up to k=14, hence in particular k=1. For n=32 use its verified ε=1/200 and L_bad<.122, but k=1 rather than charging the worst canonical k=14. The rational π<22/7 gives

      |q_T| > 1−2(.122)−((44/7)/200)^2/2
             =185099/245000 >1511/2000=.7555.

  This is a genuine sharpened first-revival use of the already verified actual spectral barrier controls, not rotation averaging.

- **n=33:** TRACE825 source `physical_native_41_n33_full_first_period_two_energy_gauges.md` SHA256 `2bf2bc6fa153f9b5672c295a0df1132f9f531baa5a003c1408c74200b1ebb35b` proves directly 1−Re(ω^-1 q_T)<.0751, hence |q_T|>.9249. Independently TRACE1600 source `native_n33_cartan_transport_upper_palm_tails.md` SHA256 `d234fd2569d6e9528f340d777bc4b7e1278e055afe0d4c5228cb4528e2b93944` gives unfolded W1<.24914 to the exact bare angle measure. The T-grid Fourier character is constant on bare teeth and is 2πα-Lipschitz in unfolded units, so this independent control also gives |q_T|>1−(44/7)(5/41)(.24914)>.8. The direct TRACE825 return lower is stronger.

Combining with (10), the uniform actual literal finite-dimensional statement is

    |q_T(U_(41^n)(τ))|>c_*:=1511/2000,        ALL 1≤n≤33.    (16)

This covers even the levels where the simple perturbative bound (9) is no longer useful. It does not cover n≥34.

Repeat exactly §5 with c_* in place of 499/500. The exponent in the lower bound is <29/10 by π<22/7, since 1/10+2+220/287+1/41<29/10. The elementary strict bound e<11/4 follows, e.g., from the first four terms of the exponential series and the tail starting at 1/24 bounded by a geometric series with ratio 1/5. Also e^(1/10)>11/10. Therefore e^(29/10)=e³/e^(1/10)<(11/4)³(10/11)=605/32. Equations (13)–(14), now with the weaker uniform actual c_*, yield

    Z_(N,t)(actual U_N(τ);1/20,33/4) − Z_Haar,N(1/20,33/4)
      > (1/800)[(1511/2000)^2 ·32/605 −50/1681]
      =56676401/101700500000000 > 1/2,000,000,

    every N=41^n, 1≤n≤33, and every microscopic Lévy t∈[0,1/2].          (17)

At n=33 alone the stronger direct c=.9249 and e³<21 give lower excess 12933155227/941360000000000 >1/75000 for the same scalar probe and age interval. Both are finite rational bounds, not statements about fixed-coupling limits. The added trace lower controls are imported from the exact maintained sources; the earlier n≤29 simple independent arithmetic and matrix bounds are unchanged.

**Remaining native obstruction.** To extract scalar Haar at a finite positive Lévy age for the literal fixed coupling, an exact necessary condition is q_(m_N)→0 for every compact positive frequency α, in particular the revival clock T/N=5/41. The available bare arithmetic and finite perturbed controls above hold either at vanishing coupling or within the finite literal range through n=33 only. Existing native marked revival rigidity distinguishes finite intensities of sparse marked words but does not bound the unmarked |q_T| asymptotically. Existing W6 projected primitive matching is a Haar reference selection, not an estimate of the actual signed unmatched compact interference. Thus neither this compact spike obstruction nor the auxiliary flow alone proves or disproves the actual fixed-τ BGS or J₂.

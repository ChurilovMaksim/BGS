# Full microscopic-total relative annulus contraction, including all center-difference scales

**Registry:** BGS-TRACE-1273.

**Theorem.** Fix any total-label bandwidth R (independent of dimension). Let \(r\to\infty\), \(r/N\to0\), and take the exact positive smooth relative annulus monitor \(D_N=q(u/r)\), \(0\le q\le1\), supported in \(1\le |u/r|_\infty\le2\) (or any fixed compact annulus bounded away from zero). Use the actual P_R on the centered integer total label. Write \(\widetilde Q_N=D_A T_K\) for the exact native tensor strobe with the bare ordinary Weyl permutation D_A *after* the actual kick T_K; it is unitarily conjugate by D_A to the ordinary actual strobe \(Q_N=T_KD_A\). Then there are fixed M,c>0 such that for all sufficiently large dimensions
\[
                 \|(D_NP_R\widetilde Q_N)^M D_NP_R\|²
                                \le 1-c/\log(2+r).        \tag{1}
\]
This controls the **entire** microscopic total and mesoscopic relative annular transfer, without any restriction on the physical center difference, including the bounded-product intersection where neither one-step high-product estimate alone applies. Conjugating all factors gives the corresponding literal ordinary-strobe statement with its exact bare-conjugated annular and total masks. For m∼N, the complete repeated selected monitor contracts exponentially in m/log r. An exact signed expansion permits deletion also of histories with a sufficiently small O(1/(log r loglog r)) proportion of complementary marks. This is a fixed annulus and microscopic R; it is not the broad Green aperture or arbitrary radial movement. The actual near-pair tangent pseudospace survives by traversing many rescaled radii and is not a contradiction.

We combine three independently audited inputs: the relative rescaled (macro center-separation) shell estimate native_relative_tensor_rescaled_chord_shell_escape, the both-near effective scale theorem [localized paired effective-scale appendix](native_relative_tensor_double_near_pair_rescaled_escape.md#appendix-localized-paired-effective-scale-calculus-without-polynomial-alias-assumption), and the bounded-product uniform radial exit native_bounded_product_radial_annulus_uniform_exit.

## 1. Dyadic shell escape for every center difference outside a fixed bounded-product band

Let ψ be any unit vector in the actual P_R and exact compact relative annulus support. Put b for the physical relative center difference, the discrete Fourier variable conjugate to u. Let
\[
                       \ell=\|(I-P_R)\widetilde Q_N\psi\|² .
\]
Choose a small fixed \(\beta_0>0\) valid for the both-near theorem, and a sufficiently large fixed B>1 to be specified. We will compare the high center-difference mass to ℓ uniformly.

For each dyadic \(\beta_j=2^j B/r\le\beta_0\) take the fixed smooth rescaled center test \(s(b/\beta_j)\) between zero and one, supported where \(1/2\le|b/\beta_j|\le3\) and equal to one on \(1\le|b/\beta_j|\le2\). Use the same smooth profile in the common center chart. There are O(log(2+r)) such j; the scaled effective product \(L_j=r\beta_j=2^j B\) is at least B. The quantitative proof of the both-near theorem is uniform in its parameters for all sufficiently large L_j (not just a fixed sequence tending to infinity): its exact finite rescaled midpoint paired commutator error is O(L_j^-2), its squeezed positive AW comparison is O(L_j^-1/2), all support/alias guard inequalities hold once L_j is sufficiently large, and its discrete Remez coefficient for fixed R is a fixed positive κ_R. Take B large enough for these quantitative conditions, including the incoming c=w/L_j within the necessary fixed small interval, the actual output radius c'τ L_j large relative to \(\|A^{-1}\|R\), and the fixed finite Remez grid bound. No error tending to zero is required of the smallest L_j; it will be absorbed by a large fixed B below. The same proof allows our fixed compact annulus by adjusting its compact support and nonzero lower a bound (precisely those used in the classical mixed Fourier witness).

Consequently the both-near bound gives
\[
            \ell\ge\kappa\langle\psi,B_{\beta_j,r,N}\psi\rangle
                                -C L_j^{-1/2},              \tag{2}
\]
with uniform positive κ for fixed R. The actual loss after the bare relabeling bounds the kick's loss outside its shrinking output cutoff: any input total label w whose bare image is in P_R has its centered magnitude ≤\(\|A^{-1}\|R\) (the integer inverse is fixed and R fixed, so no seam). This set is contained in the output cutoff's region of value 1 by the choice B, which gives (2) with precisely ℓ. We use the relabeled strobe so no relative-shell decomposition precedes the kick.

We need exact relative Fourier mass rather than different squeezed AW windows. For any center-only test s(b/β) in that theorem, its AW operator is the discrete Fourier multiplier convolved with the squared translated window's Fourier profile. Equivalently summing all position centers in its finite tight frame gives the ordinary Fourier shift coefficients multiplied by the window overlap. The relative window's u width is \(r/\sqrt L\); its integer shift overlap differs from one by at most \(C|l|\sqrt L/r=C|\beta l|/\sqrt L\). The test's ordinary Fourier coefficients are \(\beta²\sigma(\beta l)\) with Schwartz σ. Their weighted sum with |βl| is uniformly bounded by the scaled Riemann sums, and aliases outside the centered grid are negligible at the same order since Nβ≥L/c. Thus the AW operator differs from the exact relative Fourier multiplier by O(L^-1/2) in op norm. This is the zero-position-frequency specialization of the same direct AW convolution proof in the both-near theorem. It is valid for this globally noncompact-in-label test because its coefficients are independent of u,w, so no compact chart derivative or alias multiplier by the generator is involved. Hence (2) also bounds the exact Fourier shell test, after increasing C.

The remaining macro center difference is covered by a fixed smooth nonnegative test equal to one outside \(\beta_0\), supported at distance ≥\(\beta_0/2\). The audited one-shell macro estimate gives the identical bound with positive fixed κ' and error O(r^-1/2), and output cutoff radius ∼r≫R. Its independent per-leg squeezed window comparison for the center-only test is again exact Fourier convolution with shift-overlap error O(r^-1/2) (the test is smooth on the fixed center-difference torus). In the ordinary (u,w) integral coordinates this test depends only on the Fourier variable conjugate to u; the original two-chord center difference has exactly that pairing. Thus it too is an estimate for the same actual Fourier mass.

The nonnegative shell tests and the final macro test cover every frequency with centered distance |b|≥B/r, since successive dyadic shells overlap and their last inner radius reaches at least β0/2. Taking the minimum of the fixed positive Remez coefficients, summing (2) and the macro estimate, and using \(\sum_j L_j^{-1/2}\le C B^{-1/2}\), yields
\[
        \|\mathbf1_{|b|\ge B/r}\psi\|²
               \le C_R\log(2+r)\,\ell+C_R B^{-1/2}
                                      +O_R(r^{-1/2}).       \tag{3}
\]
Here the notation on the left denotes the exact discrete relative Fourier projection. Fix B sufficiently large that its term on the right is <1/100; all previous lower guard requirements can be included in this choice. Constants in (3) do not deteriorate with dyadic β or B; they are the uniform both-near constants. Let \(B_{N,r}\) be a fixed-profile exact relative Fourier multiplier equal to one for |b|≤B/r, between zero and one, and supported |b|≤2B/r; then \(\|(I-B_{N,r})\psi\|²\) is bounded by the left side of (3).

## 2. A true finite-step contradiction to nearly norm-preserving full annular monitoring

The bounded-product annular exit theorem also applies to the conjugated strobe \(\widetilde Q_N=D_A T_K\): its same exact finite sampled-generator estimate and bare permutation comparison can simply be composed in this opposite order (the compact family and seminorms are changed only by a fixed linear step), and the limit is the conjugate actual cotangent map. It is uniformly hyperbolic in the same sense of its stable/unstable covectors. Its radial itinerary cannot stay in the compact annulus for more than a fixed M, as in the earlier theorem. Therefore
\[
                  \|(D_N\widetilde Q_N)^M D_N B_{N,r}P_R\|
                                      =o(1).                \tag{4}
\]
Here R is fixed, B is the fixed large constant chosen in §1, and M remains independent of N and r.

Suppose a unit input g has squared norm at least 1−δ after the actual product on the left of (1). Let \(\psi_0=D_NP_R g/\|D_NP_Rg\|\), a normalized state in the exact annulus/P_R. Its subsequent monitored M-step trajectory has squared norm deficit ≤δ, since initial norm ≤1. Moreover \(\|D_NP_Rg\|²≥1−δ\) and the scalar inequality \((1-q)^2\le1-q²\) give
\(\|(I-D_N)\psi_0\|\le (\delta/(1-\delta))^{1/2}\).
The first step's P_R loss is ≤δ by contractivity and commutation of D_N with P_R. Apply (3) with ℓ≤δ to obtain
\[
 \|\psi_0-D_NB_{N,r}P_R\psi_0\|
       \le (\delta/(1-\delta))^{1/2}
                     +[C_R\log(2+r)\delta+1/100+o(1)]^{1/2}.
\]
There is no assumption that D_N and B_{N,r} commute, since this is just the identity subtraction first of D_N and then of its multiplied B term. Choose \(\delta=c/\log(2+r)\) with small fixed c>0 so that the right side is <1/4 eventually.

Compare the actual M-step monitored trajectory from ψ_0 to the free-in-total but still annular one \((D_N\widetilde Q_N)^M\psi_0\). At each date the missing P_R projection contributes a vector of norm at most the square root of its actual P_R squared loss (because D_N commutes with the projection and contracts). These actual pre-projection losses are bounded in total by δ, since at each step the D_N attenuation can only further lower the norm. Exact telescoping with contractive products therefore bounds the trajectory difference by \(\sqrt{M\delta}\). By (4), the free-in-total end vector has norm at most the entry error <1/4 plus o(1); hence the actual monitored end norm is <1/2 eventually. This contradicts its assumed squared norm ≥1−δ. Thus (1) follows.

## 3. Full-clock repeated and signed high-density microscopic annulus deletion

Set A_N=D_NP_R, a genuine positive contraction because both are exact commuting diagonal multipliers, and let h_0=M+1 (fixed). Equation (1) yields
\[
       \|(A_N\widetilde Q_N)^{h_0}\|
                           \le1-c'/\log(2+r)
\]
with fixed c'>0 eventually, since the last unitary has no norm cost. Iterating complete blocks proves the uninterrupted selected monitor norm ≤\(C\exp[-c'' m/\log(2+r)]\). For the exact signed mark polynomial
\[
     \mathscr P_{N,m}(z)=[(z A_N+(I-A_N))\widetilde Q_N]^m
                                    =\sum_{k=0}^m z^k C_k ,
\]
take \(\mathcal R=C_0\log(2+r)\) with C_0 fixed sufficiently large. For \(|z|=\mathcal R\), the normalized one-step factor \(T_z=\mathcal R^{-1}(zA_N+(I-A_N))\widetilde Q_N\) contracts by exact positive spectral calculus. Expanding just h_0 steps, the all-active pattern has norm ≤1−c'/log(2+r); every other pattern contributes at most \(\mathcal R^{-1}\) (its ordinary norm ≤1). Since h_0 fixed, choose C_0 so their aggregate ≤c'/(2log(2+r)), obtaining \(\|T_z^{h_0}\|\le1-c'/(2\log(2+r))\) uniformly on the circle. Iterating and taking Cauchy coefficients as in the earlier signed diagonal HDE deletion, for any subset of k with
\[
            k\ge m-\frac{c_2 m}
                   {\log(2+r)\log\mathcal R}
\]
and fixed sufficiently small c_2>0, their signed sum satisfies
\[
              \left\|\sum_k C_k\right\|
                             \le C e^{-c_3 m/\log(2+r)} .
\]
Indeed the geometric coefficient bound is at most \((1-\mathcal R^{-1})^{-1}\mathcal R^{m-\min k}\) times the normalized full-power bound. For m∼N this is exponentially small on the m/log r scale, even after the full tensor trace of dimension N⁴. The mark polynomial is exact and includes the full signed coherent chronological sums by distributing A_N+(I−A_N)=I. Its selected patterns remain in the same relative annulus under a fixed microscopic total cutoff for an extremely high fraction of dates. There is no implication for patterns traversing arbitrary relative radii, wider total apertures, or the full unmarked fourth moment.



## 4. Full logarithmic total bandwidth and signed deletion

The preceding result has a useful uniform quantitative upgrade: there are fixed positive a,c,C and fixed M such that
\[
 R\le a\log(2+\min(r,N/r))
        \quad\Longrightarrow\quad
 \|(D_NP_R\widetilde Q_N)^M D_NP_R\|²
             \le 1-\frac{c e^{-C R}}{\log(2+r)} .         \tag{5}
\]
All other hypotheses are unchanged, including r→∞ and r/N→0. Here constants a can be made sufficiently small, depending on the literal map, fixed relative annulus and the already proved effective-scale constants. Both the improved macro and both-near Remez estimates give a common lower coefficient \(\kappa_R\ge c_0 e^{-C_0 R}\), with the same uniform O(L^-1/2) and O(r^-1/2) additive errors. The incoming bandwidth guard requires R≤a_1 log L and sufficiently small R/L, with a_1 fixed; the macro guard similarly holds with log r. The chosen output cutoff must contain the inverse-bare P_R of radius C'R in its region of value 1. All these guards are ensured on every dyadic effective scale by taking
\[
      B=B_0\exp(D(1+R)),\qquad L_j=2^j B,
\]
where D is one sufficiently large fixed constant, e.g. larger than \(4C_0+2/a_1\), and B_0 sufficiently large to absorb the fixed literal τ and every initial finite lower guard. For small a, B/r→0, so the dyadic shells are available and their count is still O(log r). Their uniform sum as in (3) now yields
\[
 \|\mathbf1_{|b|\ge B/r}\psi\|²
       \le C_1 e^{C_0 R}\log(2+r)\ell
                   +C_1 e^{C_0 R}(B^{-1/2}+r^{-1/2}).    \tag{6}
\]
Choose B_0 so the B term is <1/100 uniformly, and a sufficiently small so the r term tends to zero. The new entry B_{N,r} multiplier uses a fixed smooth profile at scaled radius B (equal to one up to B, supported up to 2B).

To verify the bounded-product radial exit **uniformly also with growing B**, repeat the exact band Fourier interpolation proof there: the active frequency count is \(O((1+B)^2(N/r)^2)\), and each scaled derivative of order k costs at most \(C_k(1+B)^k\). Hence the sup bound becomes \(C_k(1+B)^{k+1}\|v_w\|\), and the weighted compact-input seminorm \(\mathfrak p_D\) is bounded by \(C_D(1+B+R)^{K_D}\) for a fixed K_D. The same finite M continuum iterate remains identically zero after all annular masks (the empty itinerary is independent of B,R). The true sampled-generator/Duhamel telescope consequently bounds the operator in (4) by
\[
          C_M(1+B+R)^{K}
                             (r^{-1}+(r/N)^2+N^{-1})
\]
for one fixed exponent K; its support stays in fixed compact rescaled a sets. Take a small enough that \(a D K<1/4\). If \(s_r=\min(r,N/r)\to\infty\), the polynomial factor is then at most \(C s_r^{1/4}\) (after an arbitrarily small further reduction of a if needed), and the parenthesis at most \(3/s_r\), so the error tends to zero. In particular the central dual band has B/r→0, ensuring the exact sampling and no dual seam. No intermediate center band is inserted.

Now repeat the exact near-norm contradiction of §2 with \(\delta_N=c e^{-C_0 R}/\log(2+r)\). Equation (6) makes the entry-band error uniformly small if c is small; the exact initial-soft-monitor difference and the M-step removal of P_R cost \(O(\sqrt\delta_N)\), and the just-proved uniform entry-band radial exit is o(1). The contradiction proves (5), with C possibly enlarged. This upgrades the entire microscopic relative annulus contraction to a genuinely growing logarithmic total strip.

As in §3, exact complete repeated blocks have norm bound \(C'\exp(-c' m\delta_N)\) and the normalized complex marking factor has a strict complete-block loss of order δ_N on the circle \(\mathcal R=C_2/\delta_N\) for a sufficiently large fixed C_2>0, by expanding just the fixed M+1 dates and paying at most \((2^{M+1}-1)/\mathcal R\) for all non-all-active patterns. The signed coherent sum over any subset of coefficient counts
\[
                k\ge m-c_3 m\delta_N/\log\mathcal R
\]
therefore has operator norm \(O(\exp(-c_4 m\delta_N))\) by the same exact Cauchy geometric bound. For m∼N this is superpolynomially small, even including the full trace N⁴: \(s_r\le\sqrt N\) and a can also be chosen with aC_0≤1/2, giving \(m\delta_N\ge c' N^{3/4}/\log N\). Thus these are actual full-clock signed removals also in the growing logarithmic total band, with allowed complementary incidence fraction of order \(e^{-C R}/[\log r\,(1+R+\log\log(2+r))]\). The conclusion is still about the fixed relative annulus rather than the union of all annuli or the broad physical Green aperture.

## 5. Constant full-annulus contraction with polynomial total bandwidth: sum positive localized outputs

The logarithmic factor in (1),(5) can be removed, and moreover the polynomial bandwidth local-density estimates of native_polynomial_total_band_macro_escape_local_sublevel §§4–5 give a fixed loss coefficient independent of R. The resulting strongest version is:
\[
 \boxed{\quad R\le \min(r,N/r)^a\quad\Longrightarrow\quad
      \|(D_NP_R\widetilde Q_N)^M D_NP_R\|\le\vartheta<1\quad}       \tag{7}
\]
for a sufficiently small fixed positive a, fixed M and θ, uniformly on all the indicated dimensions, mesoscopic radii and bandwidths. Here r→∞ and r/N→0 as before. Every center difference is allowed at entry. In particular fixed R has a strict constant gap, notwithstanding the known near-pair pseudoeigenspaces that move across many radial shells. The exact signed high-incidence deletion now permits a **fixed positive fraction of complementary marks** and has error \(O(e^{-c m})\) for m∼N. This supersedes the weaker logarithmic-norm-loss results above, using a genuinely positive sum rather than the same loss repeated once per dyadic shell.

### Positive output localization in the small center-difference scales

In each both-near shell proof use its compact output loss symbol \(s_o=\chi_o(a,c,b')[1-q_o(c\,\mathfrak r^{D_*}/c_*)]\), with \(\mathfrak r=\max(R,R_0)\), (L_j=r\beta_j), (c=w/L_j), (b'=b/\beta_j). Here and below the fixed exponents and constants (D_*,\gamma_*,c_*) are those of the independently constructed polynomial local-density theorem. We may choose \(\chi_o\) so that as well as its usual fixed compact label support, it is supported in \(1/4\le |b'|\le4\) and equals one on every outgoing image of the input shell \(1/2\le|b'|\le3\), \(|a|\in[1/2,3]\), and small incoming c. Indeed the actual fixed-time rescaled flow in the paired effective-scale theorem is uniformly near identity by the explicit divided-difference Hamiltonian (2) there, on a common compact neighborhood of these shells. To make the numerical margin explicit, its first derivatives on \(|a|,|b'|\le5, |c|\le2\) are bounded by a coarse constant <10^6: use \(\sum|g_k|<2, |k|_1\le10\),
\[
  |\partial_a A_k|\le 2\pi |g_k||k|,qquad
  |\partial_a^2 A_k|\le C |g_k||k|²,qquad
  |(e(\beta k\cdot b')-1)/\beta|\le 2\pi |k||b'|,
\]
and the integral divided differences defining C_k and their first derivatives. All these bounds are uniform at both zero scales (fixed numerical factors in the convention are harmless). Since the physical kick time is the fixed literal τ=10^-80, the effective flow starting in those shells stays in this neighborhood and changes b' by <1/100, by integrating the uniform vector-field bound (or a first-exit argument). Thus the indicated output center support is valid with margin for Euclidean or sup shell norms. Choose β_0 small enough throughout that its expanded physical center shell has no modular seam.

In the polynomial local-density proof §§4–5, keep the positive output AW observable **before** the final domination by the global outside-total diagonal mask. All preceding estimates in that proof apply to this chosen fixed output cutoff. Specifically the local density bound gives three-quarter input shell mass up to the small input total tail; actual fixed-time paired Egorov and AW comparison give, with a relaxed factor,
\[
  \langle T_K\psi,\mathrm{AW}_j(s_o) T_K\psi\rangle
              \ge\tfrac12\langle\psi,B_{*,j,N}\psi\rangle
                                      - C L_j^{-1/4} ,     \tag{8}
\]
whenever R≤L_j^γ*, with constants uniform in β_j and η. As in that theorem, \(B_{*,j,N}\) is the positive squeezed input AW test with fixed joint compact a,b' shell. Choose its a cutoff equal to one on the actual hard input annulus, and its b' test equal to one on the dyadic core (1\le |b'|\le2) as before. On the exact annulus input, its expectation differs from the center-only shell test by at most O(L_j^-1/2): the pointwise AW difference is bounded by AW of 1 minus the a cutoff, whose expectation is that small by the Gaussian diagonal convolution. The exact center Fourier comparison in §1 then gives the same bound to the relative Fourier multiplier s(b/β_j). Thus (8) is a lower bound on the positive individual output losses in terms of the exact Fourier shell masses.

Let \(0\le\phi\le1\) be a fixed smooth function in b' equal to one on the just-chosen output center cutoff support and supported in a slightly enlarged fixed annulus, e.g. [1/8,5]. All fixed supports may be shrunk in physical β_0 to keep the expanded chart ordinary. By pointwise positivity,
\[
  0\le\mathrm{AW}_j(s_o)
     \le\mathrm{AW}_j(\phi(b/\beta_j)
                        [1-q_o((w/L_j)\mathfrak r^{D_*}/c_*)]) .
\]
The finite squeezed frame factors exactly as the relative (u,b) and total (w,x) shift/modulation frames. Therefore the right side is exactly the product of the relative Fourier-only AW multiplier and the total coordinate-only AW multiplier (tensor product on u,w). Each is a positive contraction. The first differs from the exact Fourier multiplier \(\Phi_j=\phi(\widehat b/\beta_j)\) by (O(L_j^{-1/2})), by the exact shift-overlap/scaled Riemann proof in §1. The second differs from its exact positive diagonal multiplier (V_j(w)=1-q_o((w/L_j)\mathfrak r^{D_*}/c_*)) by (O(L_j^{-1/2}\mathfrak r^{C_*})=O(L_j^{-1/4})), by the uniform zero-frequency squeezed comparison and the guard choices of the polynomial theorem. These two exact multipliers commute, and
\[
                 V_j\le I-D_A^*P_R D_A
\]
whenever the actual output cutoff's region of value one contains the pre-bare total labels; this requires only (c_* L_j \mathfrak r^{-D_*}\) larger than a fixed multiple of R, with the centered inverse-bare labels as in §1. Hence, in exact operator order up to the indicated norm error,
\[
            \mathrm{AW}_j(s_o)\le
                   \Phi_j(I-D_A^*P_RD_A)+C L_j^{-1/4} I.
\]
The dyadic exact nonnegative Fourier multipliers \(\Phi_j\) have **bounded overlap**, since their supports in physical center difference lie between fixed positive multiples of β_j. Thus \(\sum_j\Phi_j\le C I\) with a universal constant for these fixed profile ranges, independent of how many scales occur. Summing the preceding operator bound yields
\[
       \sum_j \mathrm{AW}_j(s_o)\le
              C (I-D_A^*P_R D_A)+C B^{-1/4} I,            \tag{9}
\]
as (sum_j L_j^{-1/4}\le C B^{-1/4}). There is no sum of uncontrolled Fourier tails times the actual generator; all AW domination is at the output after the exact actual Egorov estimates, and the different squeezed windows are handled by their separate comparison to the commuting multipliers. This is the key improvement.

For the macro center-separation test retain the one fixed test from §1 and apply the polynomial single-near local-density theorem (3) of the cited note. Its fixed coefficient is also one half, with error O(r^-1/4); its output cutoff (c r\mathfrak r^{-D_1}) contains the pre-bare P_R under the small bandwidth guard below. There is only one such macro test, so its loss is directly bounded by ℓ and no dyadic localization is needed. Combine it to (8),(9), using the same covering of the physical relative Fourier complement of B/r as before. This proves the improved **uniform Fourier mass** estimate
\[
        \|\mathbf1_{|b|\ge B/r}\psi\|²
                  \le C\ell+C B^{-1/4}+O(r^{-1/4}),       \tag{10}
\]
with a fixed C, not exponential in R or logarithmic in the number of shells.

### Joint polynomial bandwidth and exact all-center gate

Choose (B=B_0\mathfrak r^{D_0}) with fixed (D_0>\max(1/\gamma_*,D_*+1)), B_0 large enough to ensure the initial effective scale is always above every alias/local-density guard, the output value-one guard, and (C B^{-1/4}<1/100) uniformly. For all dyadic (L_j\ge B), (R\le L_j^{\gamma_*}) and (L_j\mathfrak r^{-D_*}\) dominates R. Set (s_r=\min(r,N/r)\). Under (R\le s_r^a), with a>0 sufficiently small we have (B/r\to0); also the macro guards (R\le r^{\gamma_1}) and (r\mathfrak r^{-D_1}\gg R) hold after reducing a. The polynomial variable-B interpolation cost in §4 is now (C(1+B+R)^K\le C' s_r^{1/4}) for a chosen with (aD_0K<1/4) (make the inequality strict); times the (O(r^{-1}+(r/N)^2+N^{-1})) exact cotangent sampling error it tends to zero. Thus the single-entry bounded-product annular exit (4) still holds uniformly. No growing-frequency asymptotic for a fixed profile alone is being used; the explicit arbitrary-vector band interpolation was essential.

Apply the same near-norm contradiction as in §2 with a sufficiently small **fixed** squared norm deficit δ>0. In (10), the first P_R loss ≤δ yields exact entry-band error at most (sqrt{C\delta+1/100+o(1)}). The additional initial soft D_N error is (O(\sqrt\delta)), and removing the M fixed P_R observations costs at most (\sqrt{M\delta}) by the true discarded-norm telescope. Choose δ so their sum is <1/2, then use the uniform zero-limit (4); this contradicts squared norm ≥1−δ. This proves (7), with fixed θ<1 independent of r,N,R.

For signed deletion take (A_N=D_NP_R), fixed block length M+1, and the same exact polynomial (\mathscr P_{N,m}) of §3. Uninterrupted active block norm is ≤θ<1 by (7). On a sufficiently large **fixed** complex radius \(\mathcal R\), the normalized one-step factor is contractive, and expansion of the fixed-length block pays at most \((2^{M+1}-1)/\mathcal R\) for all patterns except all-active. Hence its uniform norm is bounded by a fixed θ_1<1. Power block grouping and the exact Cauchy coefficient bound prove (O(e^{-cm})) for the coherent signed sum over any subset of all mark counts (k\ge(1-\delta_*)m) with a sufficiently small fixed δ_*>0. The actual full trace costs only dimension N^4. This is valid also with the stronger polynomial total bandwidth in (7). As before the ordinary strobe statement follows by exact unitary conjugation; no arbitrary radial motion or broad physical Green aperture is included.

## Independent bounded-product entry lemma

**Theorem.** Use the same exact relative and total finite integer Weyl coordinates \(u=v_1,\ w=v_1+v_2\) as in the independently audited bounded-product tangent-lift theorem. Let \(r\to\infty,\ r/N\to0\), \(R\le a\log(2+\min(r,N/r))\) for any fixed a, and choose fixed smooth \(0\le q\le1\) supported in a compact relative annulus \(0<c\le|a|\le C<\infty\), with q(a) not necessarily radial. Write \(D_N\) for its exact diagonal multiplier q(u/r) in the central relative Weyl coordinates. Let \(P_R\) select the actual centered total labels \(|w|\le R\) and let \(B_{N,r}\) be the actual relative Fourier multiplier, in the u coordinate, by any fixed smooth \(0\le b\le1\) supported in \(|r\ell/N|\le B\) (where \(\ell\) is the centered dual integer label). Thus B selects a bounded-product center-difference aperture of physical radius O(1/r). There is a fixed integer M, depending only on the map and annulus, such that
\[
                   \|(D_NQ_N)^M D_N B_{N,r} P_R\|
                              \longrightarrow0 .          \tag{1}
\]
This is a uniform full finite operator estimate on arbitrary band-limited entry vectors (not merely a fixed smooth continuum profile). No center-band mask or low-total mask is imposed at subsequent dates, but the same exact relative-annulus mask D_N is used at each of the M dates. It complements fixed-shell both-near high-product escape and the bounded-product tangent pseudoeigenspaces: the latter must move across growing rescaled annuli and are not counterexamples to (1). No arbitrary-horizon annular recurrence or unmarked fourth moment is evaluated.

### 1. Exact empty annular itinerary of the native cotangent-limit dynamics

Let \(\mathcal Q_\infty\) be the exact native cotangent lift pullback in the audited bounded-product limit. In its uniformly bounded determinant-one continuous covector basis stable/unstable expansion factors are reciprocal and the unstable growing factors are bounded below by \(\rho_0>1\). Suppose a cotangent orbit has \(|a_j|\le C\) at both endpoints j=0 and j=M. Decompose a_j at each point into its oriented stable and unstable coefficient coordinates. The bounded-angle frame gives a fixed uniform upper bound on the initial stable and final unstable coefficients. Thus in the middle,
\[
          |a_j|\le C'\big(\rho_0^{-j}+
                                  \rho_0^{-(M-j)}\big).
\]
The same statement holds with time reversed, interchanging the two components. Choose fixed M large enough that at j=floor(M/2) the right side is <c. No orbit can then lie in supp q at every date 0,..,M. Since \(\mathcal Q_\infty\) is the exact pullback by the cotangent classical map, its product with the multiplication operator q has exact identity
\[
             (q\mathcal Q_\infty)^M q=0 .                 \tag{2}
\]
This is independent of any regularity of the covector basis beyond bounded angle and uniform hyperbolicity.

### 2. Uniform interpolation of the entire actual finite entry subspace

The difficulty is that the fixed smooth profile convergence in the tangent theorem is not by itself an operator norm comparison. It becomes uniform after the actual entry relative Fourier band. Let \(v_{w,u}\) be an arbitrary unit finite tensor vector; apply P_R. For its centered relative dual Weyl variable use normalized discrete two-dimensional Fourier transform \(\widehat v_{w,\ell}=N^{-1}\sum_u e(-\ell\cdot u/N)v_{w,u}\), so it is unitary (the normalization is one over N, not one over N²). Define the exact trigonometric interpolation, periodic in a with side N/r,
\[
          f_w(a)=\frac rN\sum_{\ell\in(\mathbb Z/N)^2}
                \widehat v_{w,\ell}\,b(r\ell/N)
                         e(\ell\cdot r a/N),\quad |w|\le R,
\]
zero on other integer w. Sampling as in the tangent theorem gives
\(r^{-1} f_w(u/r)=(B_{N,r}P_Rv)_{w,u}\) exactly, including the modular Fourier indices. The active ordinary ℓ have \(|\ell|\le B N/r=o(N)\), hence no dual seam. On one period in a, Parseval gives \(\|f_w\|_{L²}\le\|v_w\|_{\ell²}\). For any fixed derivative α, Cauchy–Schwarz in the frequency sum also gives a uniform sup bound
\[
                  \sup_a|\partial_a^\alpha f_w(a)|
                              \le C_{B,\alpha}\|v_w\|_2 ,
\]
because active frequencies are bounded in the actual scaled frequency \(r\ell/N\), their count is \(O_B((N/r)^2)\), and the factor r/N cancels its square root.

Multiply by q(a) as a fixed compactly supported real-plane symbol (choose the central periodic representative; its support is inside one cell eventually since N/r→∞), and define the actual continuum profile
\(g(\theta,a)=q(a)\sum_w f_w(a)e(w\cdot\theta)\).
For the exact sampling map of that theorem,
\[
           J_{N,r}g=D_N B_{N,r}P_R v
\]
with no approximation. Its weighted seminorm \(\mathfrak p_D\) as defined there is bounded by \(C_{B,q,D}(1+R)^{D+1}\): the a derivative weights cost fixed constants on the q support, and \(\sum_{|w|\le R}(1+|w|)^D\|v_w\|\le C(1+R)^{D+1}\) by Cauchy–Schwarz and \(\sum_w\|v_w\|²\le1\). Thus all such profiles have common compact a support and polynomial-in-R smooth constants, uniformly over arbitrary input v.

### 3. Exact finite M-step annular product

The audited quantitative generator/Duhamel estimates in tangent-limit §§1–2 give, for any smooth compact-a profile g,
\[
 \|Q_NJ_{N,r}g-J_{N,r}\mathcal Q_\infty g\|
     \le C\big(r^{-1}+(r/N)^2+N^{-1}\big)
           \left(\mathfrak p_D(g)+
            \sup_{0\le t\le\tau}\mathfrak p_D(
                 \mathcal K_\infty(t)\mathcal D_\infty g)\right),
\]
with the central-support requirement automatic for fixed compact supports as r/N→0. This is the same proof as their displayed (6), before specializing r to floor √N: the generator error is precisely the three terms displayed in their (5). Finite bare tail and sampling remainders of arbitrarily high inverse powers of N are absorbed by this bound after enlarging a fixed D. The constants are uniform for all profiles with the specified seminorm bounds. For fixed M the continuum iterates \((q\mathcal Q_\infty)^j g\), and the intermediate kick-flow profiles, have common compact a support and all needed seminorms bounded by \(C_M(1+R)^K\) for some fixed K. This follows by the ordinary chain rule for the finite number of smooth cotangent maps and fixed smooth q multipliers, exactly as in tangent §2, using a sufficiently high initial seminorm.

Diagonal multiplication by q agrees exactly with sampling, i.e. \(D_N J_{N,r}F=J_{N,r}(qF)\) on central compact supports. True finite Q_N is unitary and D_N contractive, so the operator error telescopes over M steps on these explicit continuum iterates with norm at most
\[
        C_M(1+R)^K\big(r^{-1}+(r/N)^2+N^{-1}\big)=o(1).
\]
Indeed r and N/r both diverge and R grows at most logarithmically in their minimum; a power of a logarithm times any fixed negative power of that minimum tends to zero. By (2) the final continuum profile is zero, so the same estimate bounds the actual vector \((D_NQ_N)^M D_NB_{N,r}P_R v\). It holds over every unit v and proves (1). The theorem would not follow if one additionally inserted the relative Fourier band between dates: its continuum Fourier cutoff is convolution in a and can refill radial annuli. The exact finite pattern here is the single entry band followed by genuine actual relative radial monitors.

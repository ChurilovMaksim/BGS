# A genuine distinct, everywhere-nonradical homoclinic graph prevents a uniform two-shore exponential lift

The fixed-target hard contact estimate `25b89762` does not extend to an exponential bound for all two-shore joint Wiener tests, **even after** deleting every common geometric orbit and every radical relative reroot. We give native polynomial lower bounds on a specific one-pulse translation graph at Heisenberg time. One lower bound is at the original zero pin, with a preassigned small positive observation aperture; another uses a single fixed macroscopic aperture and an actual matched opposite deck pin of polynomial height. Neither asserts a sign or size for the unfiltered sum.

Fix \(A N\le m\le BN\), \(N=41^n\), \(\tau=10^{-80}\), with the original canonical band as a case. Use the genuine forward bare convention of TRACE1250: \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(L=S^{-1}\), \(G_m=\operatorname{Fix}S^m=\operatorname{Fix}L^m\). The inverse chronology traverses the same finite cycles; a consecutive sequence of coherent centered lifts remains so on reversing its order and replacing \(S\) by \(L\). The rooted coefficients have \(\beta_{Sz}=\beta_z\). Set \(n_0=(0,1)\) and
\[
              v_m=(S^m-I)^{-1}n_0\pmod1,\qquad z=S(w+v_m).          \tag{1}
\]
Only native roots are used. The indicator of (1) on \(G_m^2\) has normalized Fourier-Wiener norm one: it is the indicator of a coset of the graph subgroup of \(S\). Call \(w\) **good** if both roots have least period \(m\), their geometric orbits are different, every independent reroot has displacement outside \(K_N=G_m[N]\), and this ordered geometric pair has exactly one rooted representation (1). All but exponentially small **absolute graph weight** is good.

**Two witnesses.** There are finite constants \(c,C,D,b_*>0\) independent of band clock and large tower level such that:

1. Fix the bare observation center to be 0, not chosen from phases. Put \(r_N=N^{-b_*}\). For a nonnegative bare autocorrelation aperture \(b_{r_N}\) about 0 of radius \(r_N\), \(\|b_{r_N}\|_{\mathcal A}=1\),
\[
       \left|\sum_{w\ \mathrm{good}} b_{r_N}(w)
                  \beta_{S(w+v_m)}\overline{\beta_w}\right|
                   \ge c N^{-C}.                                  \tag{2}
\]
The same lower holds with the **unweighted hard indicator of the bare square** of radius \(r_N\) at zero in place of \(b_{r_N}\). Thus the original once-counted sum of \(a_\gamma\overline{a_\eta}\), on the ordered geometric pairs having a good pulse-graph witness in that fixed-center square, has magnitude at least \(c m^2N^{-C}\). The graph and the **soft nonnegative** aperture in (2) together form a single joint mark of Wiener norm at most one before the geometric exclusions. The hard square has polynomial finite Wiener cost by the planar comparison lemma, not necessarily norm one.
2. There is a nonnegative smooth **fixed** bare aperture \(B\) about zero, independent of \(N,m\) with normalized Wiener norm at most one, such that for every clock there exists a genuine integer torus frequency \(k\) of size \(\le N^D\) with
\[
 \left|\sum_{w\ \mathrm{good}} B(w)
       \beta_{S(w+v_m)}\overline{\beta_w}\,
       e\big(k\cdot[S(w+v_m)-w]\big)\right|
                   \ge c N^{-D}.                                   \tag{3}
\]
Here \(e(t)=e^{2\pi it}\). This is a true opposite pair \((k,-k)\) on the two roots, not an unconstrained independent output pin. We need not assert that the maximizing character is nontrivial. The witness \(k\) may change with the clock. In both (2) and (3), all selected pairs have at least \(m-C_0\) consecutive clean carries at one relative offset, and similarly have a small-box track of length \(m-C_0\), after a fixed adjustment of \(C_0\). Thus their total covered source dates are near the entire clock whenever the reporting threshold \(u\le m-C_0\). This is precisely where a uniform two-shore estimate \(N^{O(1)}e^{-c(m-C_0)}\) with arbitrary bounded joint tests would fail.

## 1. Localized true pulse phase and the positive measure

The pointwise full-coefficient formula in TRACE1250, `native_full_quantum_corrected_joint_homoclinic_exact_haar_phase.md` blob `efee3c938d2957860428806b094388465859daaa`, §§1–3, especially (2), (5) and the uniform bullets after (6), is essential. Its \(a_m(n_0)=v_m\) converges exponentially to \(d=-P_s n_0=(1/\sqrt2,-1/2)\) modulo integers. The finite cyclic displacement has torus-distance envelope \(C(\lambda^{-t}+\lambda^{-(m-t)})\) at \(0\le t\le m\), by its stable and unstable projection formula and \(S^m v_m=v_m+n_0\) for the stated lift. Equivalently the forward and backward tails from its center decay exponentially up to the middle of the cyclic word. Outside a fixed number of dates at the two ends these displacements are in any given small box and their consecutive centered representatives obey the exact no-integer-jump recurrence. The nonzero \(v_m\) consequently has a clean interval of length \(m-C_0\). It is nonzero for large \(m\) because of its nonzero irrational limiting displacement. It has least period \(m\): a proper period divides \(m\) and is \(\le m/2\), so that clean interval would contain a full smaller cycle, forcing its centered lift to satisfy \(S^d v=v\) and hence \(v=0\). It is nonradical for large \(N\), also directly since a rational coordinate of denominator at most \(N\) cannot be within \(Ce^{-cm}\) of \(1/\sqrt2\): on a bounded interval \(|p/q-1/\sqrt2|\ge c/q^2\) follows by rationalizing \(|2p^2-q^2|\ge1\). Equalities with translates modulo one are handled by shifting the integer numerator.

Let \(h=(2\pi N)^{-1}\). Use the actual \(p_h,\theta_h,V_\tau\), bare quadratic parity refinement \(Q_m=\frac12(\omega(v_m,n_0)-n_{0,q}n_{0,p})\pmod1\), and full homoclinic differences \(C_f(w,d)\) from the exact source. There are a fixed \(\eta>0\), numbers \(b,C>0\), and unimodular functions
\[
     g_N(w)=e(N[\omega(w,n_0)+C_{V_\tau}(w,d)])\,
                       \exp(i C_{\theta_h}(w,d)),\qquad
                   \|g_N\|_{C^\eta}\le C(1+N),                      \tag{4}
\]
such that the true oriented product in (1) is
\[
  \beta_{w+v_m}\overline{\beta_w}
      = e(NQ_m)\ e^{S_m p_h(w)} b_{m,h}(w)
                  \big(g_N(w)+O((1+N)e^{-b m})\big),                \tag{5}
\]
with \(c\le b_{m,h}\le C\). Indeed (5) of that source has the exact real factor \(b_{m,h}=\exp(\Delta_m p_h/2)\); the periodic displacement is a permutation of \(G_m\). At fixed pulse \(n_0\), all centered periodized differences are within \(Ce^{-b m}\) of the infinite homoclinic differences, uniformly on all roots, with uniformly bounded sup norms of those differences. The weaker fixed Hölder bound follows by interpolation of the forward/backward exponential tails there. Multiplying the phase errors costs \(O(1+N)\), not an uncontrolled branch of an argument. Formula (5) includes the genuine Gaussian ground subprincipal phase and the exponentially small transverse correction. One cannot replace it by the bare chirp at fixed strength. The exact zero in the limiting **untested** translation coefficient of TRACE1250 is compatible with (2)–(3): both retain an actual additional observation.

The positive normalizer \(\sum_{G_m} e^{S_m p_h}=1+O(e^{-c m})\) and its uniform Hölder-potential Gibbs coding are from TRACE1249/1250. At radius \(r=N^{-b_*}\) around the preassigned bare fixed center, this positive measure gives at least \(N^{-C(b_*)}\) to the inner square of any fixed multiple of \(r\). Here is a direct uniform proof. In a finite mixing Markov code take a periodic symbolic preimage of zero (the shift permutes its finite fibre). Force its symbols for \(2j+1\) consecutive dates centered at the designated root, \(j=\lceil C_1\log(2/r)\rceil\). By uniform exponential continuity of the coding projection in the bare metric, every completion at that root lies in the desired inner square if \(C_1\) is sufficiently large, with an additional fixed collar if needed. Attach bounded bridges to/from one common vertex, and fill the remaining exact length by arbitrary loops there. Their pressure-zero \(p_h\)-weighted partition is bounded below uniformly, using the code's bounded distortion, the uniform Hölder ball about the fixed classical potential, and the already established Ruelle estimate. Alternatively \(p_h=p_0+O(h^2)\) in the period sums up to a bounded-endpoint coboundary by TRACE1249/1250, and \(m=O(N)\), so the corresponding uniform lower follows from the one fixed potential. The prescribed \(O(\log(2/r))\) dates cost \(\exp[-C\log(2/r)]\); division by the bounded coding multiplicity gives the stated lower. For a fixed inner square the same argument gives a fixed positive mass. These are inequalities on the actual finite root set, not weak-limit heuristics for shrinking balls.

## 2. Every reroot, multiplicities and exceptional sets

The root weights are individually \(\le C 5^{-m/2}\) in modulus on this band (native uniform hyperbolicity with unstable multiplier \(\ge5^m\), plus the true modulus comparison). There are \(O(m\lambda^{m/2})\) roots of proper period, with \(\lambda=3+2\sqrt2\); the same bound holds on translating the set by \(-v_m\). Distinctness and uniqueness require more than excluding the diagonal at the selected root. For any \(i\not\equiv j\pmod m\), the kernel of \(S^i-S^j\) on \(G_m\) has size \(|G_{\gcd(i-j,m)}|\le C\lambda^{m/2}\), by Bézout and invertibility. Thus each nonempty affine fibre has at most that many points.

If \(w+v_m\) lies on the geometric orbit of \(w\), then \((S^j-I)w=v_m\) for some nonzero \(j\), since \(v_m\ne0\). If any of the independent reroots of the two graph endpoints have radical difference, then
\[
      (S^{i+1}-S^j)w+S^{i+1}v_m\in K_N
\]
for some \(i,j\); when \(i+1\equiv j\), this is impossible since \(K_N\) is \(S\)-invariant and \(v_m\notin K_N\). The other cases cost at most \(C m^2N^2\lambda^{m/2}\) roots. Finally another rooted representation on the same ordered pair would satisfy
\[
                   (S^i-S^j)w=(I-S^i)v_m.
\]
If \(i\ne j\) the same fibre count applies; if \(i=j\), only the trivial reroot is possible by the least period of \(v_m\). In total the excluded absolute graph weight is at most \(C m^2N^2(\sqrt\lambda/5)^m=O(e^{-c m})\). This is much smaller than the inverse polynomial in (2) or (3). The hard unweighted witness sum can therefore select good ordered orbits once, and its geometric normalization is precisely \(m^2\) times its uniquely rooted sum.

## 3. Zero pin with a small deterministic aperture

Take any fixed \(b_*>2/\eta\), so (4) differs from its value at zero by \(o(1)\) uniformly on the square of radius \(r_N=N^{-b_*}\). After multiplying the summed value by the fixed-clock unit scalar \(\overline{e(NQ_m)g_N(0)}\), every unaltered coefficient on this support has positive real part at least a fixed multiple of \(e^{S_m p_h(w)}\) for large \(N\), by (5); this is only an estimate of the modulus of the **original** sum, not a physical rephasing. Use a normalized autocorrelation of a scaled nonnegative smooth bump, \(b_r=\phi_r*\check\phi_r/\|\phi_r\|_2^2\). It is supported in the chosen radius, nonnegative, at least \(1/2\) on a smaller square of fixed-proportion radius and has \(\|b_r\|_\mathcal A=\sum|\widehat\phi_r|^2/\|\phi_r\|_2^2=1\) by Parseval. The constant-fraction support and lower are uniform under the small Euclidean scaling before periodization. Apply the positive lower in §1 and discard the exponentially small exceptions in §2. This proves (2) and the assertion for the genuinely unweighted aperture. The test is independent of observed phases: it is a hard affine translation relation and a preassigned centered spatial neighborhood.

## 4. A single fixed aperture at a polynomial-height matched pin

Choose a fixed nonnegative bare smooth bump \(B\) about zero, positive on an inner square and of Wiener norm at most one after a constant rescaling. Since \(G_1=\operatorname{Fix}S\) has four elements, its support can be made disjoint from all nontrivial \(G_1\) translates of the support. Form the proof-only periodic comparison function
\[
          F_N(w)=\sum_{d_0\in G_1}
                     B(w+d_0)\overline{g_N(w+d_0)}.
\]
It is \(G_1\)-invariant with \(\|F_N\|_\infty\le C\), \(\|F_N\|_{C^\eta}\le C N\), and on the support of the *observed fixed* \(B\) it equals \(B(w)\overline{g_N(w)}\). Choose a normalized product Jackson kernel (or a squared Fejér kernel normalized to integral one) on the two-torus with frequency cutoff \(O(Q)\). Its total \(\eta\)-moment is \(O(Q^{-\eta})\) for \(0<\eta<1\), by the standard pointwise bound \(C Q(1+Q\|t\|)^{-4}\) in one dimension. The convolution \(P_N\) approximates \(F_N\) uniformly to any prescribed small constant with \(Q=N^{D_0}\) for fixed sufficiently large \(D_0\), has sup norm \(O(1)\), and Wiener norm \(O(Q)\) by Cauchy–Schwarz on its \(O(Q^2)\) coefficients and normalized torus Parseval. Invariance leaves only integer frequencies
\[
             t\in G_1^\perp\cap\mathbb Z^2=(S^t-I)\mathbb Z^2 .
\]
Here \(S^t\) denotes transpose; the equality follows from \(G_1=(S-I)^{-1}\mathbb Z^2/\mathbb Z^2\). For each such \(t\) there is an integer \(k=(S^t-I)^{-1}t\) of size \(O(Q)\).

In the true sum against \(B(w)P_N(w)\), (5) and the disjoint translates produce \(e(NQ_m)\) times \(\sum e^{S_mp_h} b_{m,h} B^2\), up to a small constant error and exponentially small finite-root corrections. Its modulus is bounded below by a fixed positive constant via the fixed inner square. Removing nongood roots is harmless even against this polynomial since its sup is bounded. Expand \(P_N\); one of its allowed \(t\)'s must therefore have a true signed \(B(w)e(t\cdot w)\) subtotal at least \(c/Q\), since the coefficient norm is \(O(Q)\). On graph (1),
\[
        e(k\cdot[z-w])=e(k\cdot S v_m)\,e(((S^t-I)k)\cdot w).
\]
This proves (3). The auxiliary inverse phase appears *only* to prove existence of a single genuine deck frequency: the actual observable at that frequency contains no such function.

**Limits and source credit.** The pointwise true Gaussian/pulse representation, fixed normalized Gibbs input, and Hölder regularity come from TRACE1249–1250; physical radical suppression and \(K_N=G_m[N]\) from TRACE1958. Long aligned translation graphs and nontrivial original large-phase homoclinic effects are prior art; the new assertion here is a **lower** for native, genuinely off-diagonal, all-reroot-nonradical observations that rules out a blanket two-shore exponential lift of the uniform all-target column theorem. It does not contradict the true global signed cancellation for tests of one aligned displacement's long-run *pattern alone* (`physical_logarithmic_blank_winding_suppression_2026-12-04.md`), since the extra fixed/shrinking spatial test and/or opposite character reads another variable. Nor does a polynomial lower for this selected graph imply a nonzero limiting canonical contribution or failure of an unweighted unfiltered BGS limit.

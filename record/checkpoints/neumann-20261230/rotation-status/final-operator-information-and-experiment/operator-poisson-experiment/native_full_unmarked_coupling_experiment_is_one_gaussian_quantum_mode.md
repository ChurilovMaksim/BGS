# The entire true W6 coupling experiment is one Gaussian quantum mode: uniform two-way simulation and sign information invisible to charge counts

Keep the native unheated \(N=41^n\) map \(U_s=e^{isA}M\), its original full signed winding state \(\beta_s\) at \(5N/4\le m\le7N/4\), and \(\nu=6603188/4000^2\). The unknown parameter is the real coupling \(s=N\tau_N\); a single measurement rule must work for all its values. Write \(\rho_s=|\beta_s/\|\beta_s\|\rangle\langle\beta_s/\|\beta_s\||\); the known bare chirp/Fourier unitaries between this basis and the proof's charge coordinates are independent of \(s\). On a scalar sequence space with the number basis \(e_k,\ k\ge0\), define
\[
 v_u=e^{-u^2/2}\sum_{k\ge0}{(iu)^k\over\sqrt{k!}}e_k,\qquad
             \omega_u=|v_u\rangle\langle v_u|,\qquad u=\sqrt{\nu m}\,s .
\]
This is a single one-dimensional bosonic coherent mode, not \(30m\) freely fitted Poisson channels or a random perturbation of \(U_s\).

**Theorem.** For every \(N,m\) there are two explicit parameter-independent quantum channels, one from the full W6 winding data to this one-mode space and one in the reverse direction, such that for every prespecified family \(\mathcal S_{N,m}\) with \(\sup_{s\in\mathcal S_{N,m}}m s^4\to0\),
\[
 \sup_{s\in\mathcal S_{N,m}}\max\left\{
       d_{\rm tr}(\mathcal D_{N,m}\rho_s,\omega_{\sqrt{\nu m}s}),
       d_{\rm tr}(\mathcal C_{N,m}\omega_{\sqrt{\nu m}s},\rho_s)\right\}
                         \longrightarrow0.                                \tag{1}
\]
Here \(d_{\rm tr}=\|\cdot\|_1/2\). The same channels work on *every* such parameter family, without knowing its size or sign. In particular every measurement experiment on either side can be simulated on the other with uniformly vanishing total variation error. This gives an actual operational Gaussian shift experiment under local recentering \(s=s_0+h/\sqrt{\nu m}\), and a direct, phase-coherent original two-coupling fidelity law. Neither a quantum Fisher information limit (which would require derivatives) nor an efficient implementation of the physical measurement is asserted.

A concrete consequence at the original magnitude \(10^{-80}\): take the two true hypotheses \(\tau_N=\pm10^{-80}\) with equal priors. At \(n=39\) **even the complete bare-chirp Fourier charge measurement has success \(<.50027\)** for any decision function, while a phase-sensitive optimal one-shot measurement of the same original winding state has **success \(>.9995\)**. At \(n=38\) these bounds are \(<.500000025\) versus \(>1-3\cdot10^{-8}\). These are not limits inferred from a simulation. The unknown unmarked eigenangle law of the deterministic map is not evaluated.

## 1. A fixed sufficient quantum coordinate, not parameterwise matching

Use good dated catalogs with pairwise circular spacing \(>200\) as in 5b6a8a3d, and \(m>200\); smaller finitely many levels can use arbitrary channels in (1). A singleton has gap \(m\). All good charges \(\xi_L\) are distinct across *all* good lists, including those of different lengths (48e55606 §1). There exist good \(k\)-lists exactly for \(0\le k\le K=\lfloor m/201\rfloor\) (choose dates \(0,201,\ldots,201(k-1)\) when \(k\ge1\)). Let \(p_k\) be the conditional probability of good spacing on \(k\) independent uniformly sampled dates with the prescribed orbit-type probabilities \(c_O/\nu\); \(p_k\) is independent of \(s\), and \(p_0=1\). If a good list \(L\) has \(k\) elements, the probability of the unordered list conditional on \(k\) is \(k!\prod_{(j,O)\in L}c_O/(m\nu)^k\). Dates are distinct, so there is no further multiplicity. Therefore the following are mutually orthonormal, including their actual reference affine phases \(q_L\):
\[
 g_k=\sqrt{\frac{k!}{(m\nu)^k p_k}}\sum_{L\ {\rm good},\,|L|=k}
            q_L\prod_{(j,O)\in L} A_O\,|\xi_L\rangle,\qquad k=0,\ldots,K .
 \tag{2}
\]
The entire dependence of the coherent reference in 5b6a8a3d (1) is along this single copy of the number space:
\[
      \psi_s=e^{-u^2/2}\sum_{k\le K}{(iu)^k\over\sqrt{k!}}\,\sqrt{p_k}\,g_k.
 \tag{3}
\]
In particular postselecting a genuine *number* sector leaves the same coherent spatial/calendar direction for every \(s\) (a statement here about the approximate reference, not about rare outcomes of the true state).

For an explicit common embedding, take \(\mathcal W:\ell^2(\widehat G)\to\ell^2(\mathbb N_0)\oplus\ell^2(\widehat G)\) sending \(g_k\mapsto e_k\oplus0\) and its orthogonal complement isometrically to the second summand. Include the fixed true bare-chirp Fourier change before \(\mathcal W\) for the physical winding basis. Write \(p_s=1-\|\psi_s\|^2\le(401/2)\nu^2 m s^4\) and let \(H_s\) be the explicit Hilbert upper in 5b6a8a3d (8). Then
\[
 \big\|\mathcal W(\beta_s/\|\beta_s\|)-\zeta_s(v_u\oplus 0)\big\|
             \le H_s+\sqrt{2(1-\sqrt{1-p_s})}=:\Delta_s .                 \tag{4}
\]
Indeed the overlap of normalized (3) after embedding with \(v_u\) equals
\((1-p_s)^{-1/2}\sum_k e^{-u^2}u^{2k}\sqrt{p_k}/k!\ge\sqrt{1-p_s}\), since \(\sqrt{p_k}\ge p_k\). The phase \(\zeta_s\) is the explicit single phase of 5b6a8a3d (6), and cancels in \(\rho_s\). Inequality (4) simultaneously for all \(s\) is stronger than unspecified near-isometries allowed to depend on the unknown parameter.

Here are channels achieving trace error at most \(\Delta_s\). Map the physical state by \(\mathcal W\), compress onto the first summand, and replace the trace lost in the complementary projection by the fixed state \(|e_0\rangle\langle e_0|\). In reverse, embed the mode in the first summand, compress onto the range of \(\mathcal W\) and apply \(\mathcal W^*\), replacing lost trace by \(\mathcal W^*(e_0\oplus0)\)'s pure state. These are completely positive trace preserving maps (orthogonal compression plus fixed positive state times discarded trace). Applied to the respective exact embedded targets these recover those targets perfectly. Trace distance bounds every effect's probability discrepancy and contracts under the channels since their adjoints send effects to effects; for normalized vectors it is at most the Hilbert distance after arbitrary common-phase adjustment (diagonalize on their span, or use Cauchy--Schwarz). This proves (1), uniformly since all errors are controlled in terms of \(m s^4,t=|s|\) and an exponentially small \(m\)-remainder. The endpoints and rare modes need not be separately postselected.

## 2. A real Gaussian observable, complete fidelity and local decision experiments

The Gram kernel of the number vectors is \(\langle v_u,v_w\rangle=e^{-(u-w)^2/2}\) by the exponential series, even with opposite signs. The same kernel holds for
\[
            \gamma_u(x)=(2\pi)^{-1/4} e^{-x^2/4}e^{iux}
               \quad \text{in }L^2(\mathbb R,dx)
\]
by elementary Gaussian integration. Equality of all finite Gram matrices defines an isometry between their closed spans taking \(v_u\mapsto\gamma_u\); on the complement use the same fixed erasure-state convention if needed. The spans themselves suffice for either direction. A known shift \(u_0\) is removed by multiplying \(\gamma_u\) by \(e^{-iu_0x}\), with no parameter-dependent measurement. Its unitary Fourier transform has squared modulus equal to the real Gaussian density of mean \(u\) and variance \(1/4\). Thus a *single* W6 measurement, independent of \(s\), has after scaling a real output law at TV distance \(\le\Delta_s\) from \(\mathcal N(s,(4\nu m)^{-1})\). In the local parameter \(h=\sqrt{\nu m}(s-s_0)\) it yields \(\mathcal N(h,1/4)\) uniformly on bounded \(h\) whenever \(m s_0^4\to0\). The full quantum experiment on the Gaussian waves in (1) is stronger than this particular classical readout. No unbounded-risk inference follows from TV alone.

More sharply the actual pair overlap, with the original known winding phases restored, obeys (inner product antilinear first)
\[
 \left|\ \langle\beta_s/\|\beta_s\|,\beta_t/\|\beta_t\|\rangle
       -\overline{\zeta_s}\zeta_t e^{-\nu m(s-t)^2/2}\ \right|
 \le H_s+H_t+
 \frac{\sqrt{p_s p_t}+[1-\sqrt{(1-p_s)(1-p_t)}] e^{-\nu m(s-t)^2/2}}
 {\sqrt{(1-p_s)(1-p_t)}} .                                                 \tag{5}
\]
To see this sum the normalized reference waves on good lists. On *all* dated multisets the cross product of the full configuration-vector coefficients equals the single-mode Gram above: multiply the independent labeled exponential series, with the sign \(\operatorname{sgn}(st)^k\); both vacuum cases follow by continuity. The missing bad cross sum has modulus \(\le\sqrt{p_s p_t}\) by Cauchy--Schwarz since the magnitudes squared are precisely the two Poisson catalog laws. The bare affine phases cancel on every common good list. Normalize and use the exact Hilbert errors. Equivalently one can sum the number weights \(\sqrt{p_k}^2\) in (3). Thus the genuine fidelity squared tends to \(e^{-\nu m(s-t)^2}\) in absolute error uniformly in the whole corridor, including widely separated or opposite hypotheses. It is not a relative approximation to exponentially small overlaps.

## 3. Literal coherent sign separation

At \(n=39\) and \(s=-t=41^{39}10^{-80}\), both full chirp-removed unmarked Born distributions are within \(.000269\) of the *same* quadratic Poisson net-charge law by ec3cbfd8 (4) and the Hellinger term of 48e55606. The best equal-prior decision from these complete classical labels has success \((1+\mathrm{TV})/2<.50027\). In contrast, the modulus of the physical quantum overlap is at most
\[
           2 H_s+\frac{p_s+e^{-2\nu m s^2}}{1-p_s}<.0442 :
\]
use \(p_s<.000186,\ H_s<.022,\ \nu m s^2>2.56\cdot10^{28}\) (the same bounds apply to negative \(s\)). On the span of two pure states with absolute overlap \(a\), subtracting their rank-one projectors gives eigenvalues \(\pm\sqrt{1-a^2}\); projection onto the positive eigenspace yields equal-prior error \(a^2/[2(1+\sqrt{1-a^2})]\). Thus success is \(>.9995\). At \(n=38\), \(\delta_s<2.4811\cdot10^{-8},p_s<1.61\cdot10^{-12},H_s<.00016,\ \nu m s^2>3.7\cdot10^{23}\), giving the stated bounds. These results concern a specific pair of actual unheated W6 winding states, not imaginary independent trajectories, physical computational complexity, an arbitrary number of copies, or a sine-kernel assertion.

**Direct sources.** 5b6a8a3d strong coherent original state approximation with common reference phases and explicit global phase; 48e55606 full unchanged positive Poisson net law, true shortest uniqueness; ec3cbfd8 original connected literal corrections. The parameter-independent collective number vectors, two-way experiment equivalence, signed coupling readout, genuine fidelity, and literal coherent-versus-count discrimination are the new assertions. No new external scientific contract.

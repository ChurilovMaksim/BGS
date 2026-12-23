# Actual vertical caustic forces a lower bound on Weyl purity

**BGS-TRACE-1027.**

Let \(K_N=e^{iN\tau A_N}\), \(\tau=10^{-80}\), with the original ordinary-half Weyl symbol \(g(q,p)\) and \(K_N=\sum_v\kappa_v D_v\) (TRACE-728 and TRACE-835), with D_v the unitary ordinary midpoint Weyl basis, not the weighted sewing letters. There is a native lower bound \(\sum_v|\kappa_v|^{2r}\gtrsim_{\tau,r}N^{1/2-r}\) for each fixed real \(r\ge1\), using only the horizontal frequency line v=(k,0). In particular \(\gamma\gtrsim N^{-3/2}\) and \(\sum_v p_v^3\gtrsim N^{-5/2}\). This is an obstruction to treating the full weighted Weyl insertion \(B=\sum_v|\kappa_v|^2\kappa_vD_vM_N\) as if all coefficients had size \(N^{-1}\), not a sign for its mixed spectral kernel.

## Exact invariant line in the physical eikonal

Write \(\theta=2\pi q\). The p-dependent part of the actual symbol is \(a(q)\cos(2\pi p-\alpha_0)\), with \(a(q)=(1+\cos 7\theta)(1-\cos\theta)/100\). Fix \(q_0=1/14\), so \(a(q_0)=a'(q_0)=0\). Consequently \(g(q_0,p)=g_0\), \(g_q(q_0,p)=g_1\), and \(g_p(q_0,p)=0\), for all p. The actual center eikonal equation from the one-kick specialization of TRACE-659 is \(S_t=h(q,p,\nabla S)\), \(h(z,\xi)=g(z+J\xi/(4\pi))\), starting at zero. The smooth short-time characteristics satisfy \(\dot z=-h_\xi\), \(\dot\xi=h_z\), \(\dot u=h-\xi\cdot h_\xi\). On initial q=q0, ξ=0, they stay on q=q0, ξ_p=0: the displaced q is still q0, g_p=0, and g_q=g1 independently of the displaced p. Thus \(\xi_q=t g_1\), \(p(t)=p(0)+ctg_1\) for a fixed sign/convention constant c, and \(u=t g_0\). The endpoint p traverses the whole circle. The characteristic action and slope identities yield exactly
\[
 S(q_0,p)=\tau g_0,\qquad S_q(q_0,p)=\tau g_1,\qquad S_p(q_0,p)=0.
\]
The same WKB certificate gives \(\|B_0-1\|_\infty<10^{15}\tau\) (enlarging the absolute constant harmlessly) and \(\|K_N-\mathrm{Op}(e^{iNS}B_0)\|_{2,N}\ll_\tau N^{-1}\), with bounded fixed derivatives and \(\|\nabla S\|_\infty<.001\). These are actual one-kick inputs, not an approximation of the perturbed map by its bare cat.

## Localized Fourier duality: no cancellation assumption

Take nonnegative fixed smooth \(\chi\) supported in a sufficiently small interval about zero, nonzero. Put
\[
 h_N(q)=\chi(\sqrt N(q-q_0))\exp(iN(\tau g_0+\tau g_1(q-q_0))).
\]
Use its periodic extension through the small support. For \(a_N(q)=\int_0^1e^{iNS(q,p)}B_0(q,p)\,dp\), Taylor in q at q0 gives uniform bound \(|N(S(q,p)-\tau g_0-\tau g_1(q-q_0))|\le C_\tau N(q-q_0)^2\). Choosing the support of χ small ensures the real part of \(a_N(q)\overline{h_N(q)}\) is at least \(c\chi(\sqrt N(q-q_0))\). Hence \(|\langle a_N,h_N\rangle|\gtrsim_\tau N^{-1/2}\). Its Fourier form is exact on the circle. The nonzero alias coefficients of the smooth WKB symbol are superpolynomially small uniformly in the centered zone (since |∇S|<.001 and the symbol amplitude has fixed derivative bounds); the tails of the test h have the same property outside the centered zone (its carrier τg1N/(2π) is strictly inside). The matrix WKB error has coefficient ℓ² norm \(O(N^{-1})\); pairing the line ℓ=0 against the test costs \(O(N^{-1}\|h_N\|_2)=O(N^{-5/4})\). Consequently the actual Fourier pairing satisfies
\[
 \left|\sum_{k\,{\rm centered}}\kappa_{k,0}\overline{\widehat h_N(k)}\right|\gtrsim_\tau N^{-1/2}.
\]
This argument isolates the invariant line in q *before* estimating individual Fourier coefficients. It requires no absence of other stationary branches and no noncancellation assumption at individual k.

The Fourier transform of h_N is, up to a unit-modulus factor,
\(N^{-1/2}\widehat\chi((k-N\tau g_1/(2\pi))/\sqrt N)\), using the 2π convention. For fixed r≥1, put \(p=2r/(2r-1)\). Schwartz decay gives \(\sum_k|\widehat h_N(k)|^p\ll_{p,\chi}N^{(1-p)/2}\), uniformly in the carrier offset. Hölder gives
\[
 N^{-r}\ll\left|\sum_k\kappa_{k,0}\overline{\widehat h_N(k)}\right|^{2r}
 \le\left(\sum_k|\kappa_{k,0}|^{2r}\right)
        \left(\sum_k|\widehat h_N(k)|^p\right)^{2r-1}
 \ll N^{-1/2}\sum_k|\kappa_{k,0}|^{2r}.
\]
This proves the claim without any global stationary-phase classification. Finally orthonormality gives \(\operatorname{tr}_N(BU^*)=\sum_vp_v^2=\gamma\), \(\|B\|_{2,N}^2=\sum_vp_v^3\). Therefore \(\|B\|_{1,N}\ge cN^{-3/2}\), \(\|B\|_{2,N}\ge cN^{-5/4}\). In particular an unconditional global \(O(N^{-2}\log^a N)\) trace-norm assumption on B is false for every fixed a. A proof of cancellation of the four-cycle spectral insertion must exploit signed spectral information or remove this native caustic contribution, rather than invoke such a norm bound. This lower bound does not by itself establish the sign or size of the physical four-cycle term.

A stronger frequency-local statement follows by choosing \(\chi=|\check\psi|^2\), for a nonzero smooth compactly supported Fourier-space bump ψ, rescaled so that \(C_\tau\int u^2\chi(u)du<\tfrac14\int\chi\). Periodize the oscillatory function h_N on the real line rather than cutting it off spatially. Unfolding the pairing gives the same real-part lower bound: for every real u use a Taylor bound modulo the torus lift and \(|e^{ix}-1|\le |x|\), integrate the quadratic error against χ, and use the uniform amplitude estimate. Its exact Fourier coefficients are supported in \(|k-N\tau g_1/(2\pi)|\le C_\chi\sqrt N\). All support is in the centered zone for large N. The same Hölder inequality yields the lower bound on this O(√N)-wide horizontal frequency interval alone, for every fixed r≥1. The O(N^-1) WKB coefficient error is still paired against \(\|h_N\|_2=O(N^{-1/4})\); this follows either from its exact coefficients or by periodization. This compact Fourier version turns the native lower bound into a localized obstruction without asserting a uniform pointwise Fourier asymptotic.

The argument is identical on every vertical line where a=a'=0 (q=0 and q=(2j+1)/14, j=0,…,6, modulo 1). In each case g0 and g1 are evaluated on that line; no global uniqueness of the associated Fourier carrier is asserted. At q=0, g_q=0, while at q=1/14 the derivative in θ is −sin(π/7)/5+(cos(π/7)+cos(2π/7))/50<0, using the chord bound sin(π/7)≥2/7 and |cos|≤1. Thus at least two of the O(√N) frequency windows are disjoint for all sufficiently large N, since their centers differ by a nonzero fixed multiple of N. The theorem supplies separate native obstructions on the two windows. The q=0 lower exponents also follow from the exact zero-hop argument below; this eikonal version independently verifies and extends the argument to all actual invariant lines, not a stronger global exponent.

## A second proof directly from the finite nearest-neighbor generator

There is an alternative exact argument which also applies to every double-zero line and avoids WKB. Let x0 be a nearest mesh position to Nq0 and let k0 be the nearest integer to Nτg1/(2π). In position space A_N has diagonal V(q) (all q-only terms of g), and only two off-diagonal entries in column x, of modulus |a((x±1/2)/N)|/2. For |x−x0|≤√N (centered), Taylor at q0 and a=a'=0 give both off-diagonal moduli O(N^-1). Hence Duhamel gives
\[
 \|K_N e_x-e^{iN\tau V(x/N)}e_x\|\le N\tau\|(A_N-V(x/N)I)e_x\|\le C\tau.
\]
All symbol derivatives have fixed explicit finite-Fourier bounds (e.g. C<10^8 here), and τ=10^-80. The phase V(x/N)=V(q0)+g1(x/N−q0)+O((x/N−q0)^2) differs from its affine approximation by O(N^-1) on the same window. Removing the constant phase and integer carrier e(k0(x/N−q0)) therefore makes the diagonal K_N(x,x) uniformly within Cτ+O(N^-1/2) of 1 in the window. Outside, |K_N(x,x)|≤1 by unitarity.

Use the nonnegative Fejer kernel F_L(s)=L^-1|Σ_{h=0}^{L−1}e(hs)|² with L=ceil(100√N), centered at x0/N. For L<N/2 its normalized grid mean is exactly 1; the total mean outside the centered window |x−x0|≤√N is bounded by N/(2L)Σ_{d>√N}d^-2<.01 eventually (the two tails have been included). Multiplying by the conjugate integer carrier, the corresponding normalized Fourier pairing with the actual diagonal has absolute value >.9 for all sufficiently large N. Ordinary midpoint Weyl orthogonality identifies this pairing exactly with a linear combination of κ_(k,0) for |k−k0|<L, all coefficients of modulus ≤1. Hölder gives
\[
 .9^{2r}\le (2L-1)^{2r-1}\sum_{|k-k_0|<L}|\kappa_{k,0}|^{2r}.
\]
This is the same N^{1/2−r} lower bound with no smooth-symbol or asymptotic Fourier input except the explicit finite trigonometric generator and N large enough to keep the frequency window centered. It generalizes the exact zero-hop argument to all the vertical lines, and independently certifies the eikonal interpretation above.

In each such window, the same Fejer pairing shows \(\sum_{|k-k_0|<L}|\kappa_{k,0}|>.9\). The uniform rank-one Hessian bound in Appendix A(a) of [the one-mark ridge theorem](physical_one_mark_ridge_collective_20261208.md) gives \(|\kappa_v|\ll_\tau N^{-1/2}\), stronger than the column bound in TRACE-728. Choose a fixed c>0 so small that fewer-than-c/√N terms in the O(√N) window contribute at most .4 to this ℓ¹ sum. The remaining terms must number \(\gtrsim_\tau\sqrt N\), each of squared mass at least c²/N. Thus the obstruction is genuinely a growing group of high-amplitude coefficients, rather than a single exceptional coefficient. Combining the uniform upper bound and O(√N) cardinality with the localized lower bound proves exact order \(\Theta_{\tau,r}(N^{1/2-r})\) of every fixed r≥1 moment restricted to each such window. Their total mass is of order N^-1/2; this does not contradict the full two-dimensional dispersion of any fixed positive Weyl mass.

## Global high moments: exact exponent for all sufficiently large fixed orders

The existing [one-mark ridge theorem](physical_one_mark_ridge_collective_20261208.md), §2, has a stronger input than its final fixed-threshold localization statement. Use its finite fixed-width smooth partition into rails and complement on the ordinary mixed graph (the Weyl coefficients differ only by unit phases). There are fixed positive σ,c such that the complement integrals are uniformly O(N^-1/2−σ), while each rail integral, with p-frequency a and q-frequency b, is O(N^-1/2 T_b^-c)+O(N^-1), where T_b=1+(b−Nβ_i)^2/N up to fixed constants. If the q carrier is outside the fixed rail slope tube, nonstationarity instead gives O_A(N^-A). Inside the tube the leading stationary phase p-integral also has rapid decay O_m(N^-1/2 |a|^-m) whenever |a|≥C T_b: this is exactly the stated repeated reduced-phase integration by parts, whose higher phase derivatives are O(T_b) while its first derivative is bounded below by a fixed multiple of |a|. The O(N^-1) stationary-phase remainder is uniform in a, since the e(−ap) carrier is independent of the q variable used in the stationary phase. Use the actual finite centered frequency square, with alias remainders superpolynomial and overall WKB ℓ² error O(N^-1).

For fixed real r≥2, the off-rail contribution has bounded ℓ² norm by Parseval on the smooth cut-off graph (the uniformly summable alias error does not change it). Thus its 2r moment is bounded by
\[
 \sum_v|I_{\rm off}(v)|^{2r}\ll N^{-(r-1)(1+2\sigma)}.
\]
For any rail i, after dropping its O(N^-1) stationary-phase remainder, sum over |a|≤CT_b using the first bound, and over the complement using an integer m>max(c,1). This gives
\[
 \sum_a|I_{i,\rm lead}(a,b)|^{2r}\ll_{r,m} N^{-r}\{T_b^{1-2cr}+T_b^{1-2mr}\}.
\]
The sum over centered b is O(√N) for each term when 2cr>3/2 and 2mr>3/2; the carrier may have an arbitrary noninteger offset. The uniform stationary remainder contributes O(N^{2-2r}), and the matrix WKB error contributes O(N^{-2r}). The finite partition is combined by the fixed-order convexity inequality \(|\sum_{i=1}^{J}u_i|^{2r}≤J^{2r-1}\sum_i|u_i|^{2r}\), with J independent of N.

Choose any fixed r sufficiently large that r≥2, 2σ(r−1)≥1/2, and 2cr>3/2. Then the above estimates prove
\[
 \sum_vp_v^r\ll_{\tau,r}N^{1/2-r}.
\]
Together with the direct lower bound at any invariant line, this is the exact global exponent \(\sum_vp_v^r\asymp_{\tau,r}N^{1/2-r}\) for all sufficiently large fixed moment orders. No claim is made that the unknown positive rates σ,c are sufficient at r=2 or 3. The lower bound at these two smaller orders remains unconditional. This clarifies why high moments are caustic-dominated even though the fixed positive total squared Weyl mass is two-dimensionally dispersed, and does not determine the signed four-cycle spectral contribution.

---

## Stronger result: Sharp global Weyl moments of the literal fixed kick for every fixed \(r\ge2\)

For \(K=e^{iN\tau A_N}\), \(\tau=10^{-80}\), in the physical odd-dimensional midpoint model, write \(\kappa_v\) for the normalized orthonormal Weyl coefficients and \(p_v=|\kappa_v|^2\). For each fixed real \(r\ge2\),
\[
  \sum_v p_v^{\,r}\asymp_{\tau,r}N^{1/2-r}.                    \tag{1}
\]
In particular the actual collision energy is \(\gamma=\sum p_v^2\asymp N^{-3/2}\), and \(\sum p_v^3\asymp N^{-5/2}\). For the weighted insertion \(B=\sum_vp_v\kappa_vW_vM\), this gives \(\|B\|_{2,N}\asymp N^{-5/4}\), not a sign in the form factor. The lower bound in (1) is the fixed vertical-window lower bound just proved above (equivalently the exact finite Fejér argument). We prove the upper bound. The proof does not classify all off-rail higher caustics.

Use the actual mixed position/input-momentum phase \(S\) of the native plane-wave WKB, and write \(G=S/\tau\). Its exact finite mixed symbol has normalized mesh \(\ell^2\) WKB error \(O_\tau(N^{-1})\); after the ordinary midpoint coefficient phase (unit modulus) and finite Parseval this is an \(\ell^2\)-coefficient error \(O_\tau(N^{-1})\). Its \(2r\) moment is \(O(N^{-2r})\). Noncentered aliases for the smooth WKB amplitude and fixed smooth cutoffs are superpolynomial uniformly on the centered square, by nonstationarity of the small mixed graph slope. Thus we estimate ordinary Fourier integrals. The mixed graph strip construction gives \(\|G-g\|_{C^3}<10^{-67}\) in angular variables, since \(\|S-\tau g\|_{.007}\le5\cdot10^3\tau^2\) in q,p and a three-derivative Cauchy bound is far below the stated tolerance. All constants may depend on the fixed \(\tau\).

Partition real q smoothly into small vertical rails and the complement. Each rail cutoff is supported at q-distance at most \(2\cdot10^{-16}\) from its rail; the complement is separated by \(10^{-16}\), with its enlarged stationary charts still separated by at least \(5\cdot10^{-17}\). All widths are fixed, not varying with N.

## 1. Actual determinant transversality off the rails

In angles \(\theta=2\pi q,\ \varphi=2\pi p-\alpha_0\), write \(g=V+a\cos\varphi\), \(a=(1+\cos7\theta)(1-\cos\theta)/100\). On the enlarged complement \(a\ge10^{-34}\): if \(d\) is the minimum q-distance to all vertical zeros, use \(1+\cos7\theta\ge392d_1^2\), \(1-\cos\theta\ge8d_0^2\) where \(d_1,d_0\) are the nearest odd-line and zero-line distances respectively; one of them is at least \(1/28\), because the two zero sets are separated by \(1/14\). Thus \(a\ge.04d^2\). Also
\[
 |a'|/\sqrt a\le1.6,\qquad |a''|\le1.14,\quad |a'''|\le8.56 .
\]
The ratio bound follows by differentiating the product and using \(|(1+\cos7\theta)'|/\sqrt{1+\cos7\theta}\le7\sqrt2\) and its frequency-one analogue.

Put \(c=\cos\varphi,\ s=\sin\varphi,\ D=-a(\log a)''\), so \(25a<D\le4\) by the strict log-concavity of a and \(D=a'^2/a-a''\). The angular determinant \(J_g=\det D^2g\) has exact form
\[
 J_g/a=P=Dc^2-V''c-a'^2/a.
\]
Its quadratic discriminant obeys
\[
 V''^2+4D a'^2/a\ \ge\ 1.96\cdot10^{-6}.
\]
Indeed the existing exact rank-one mesh certificate in the one-mark ridge theorem, Appendix A(a), gives either \(|V''|>|a''|+.05\), or \(|a'|\ge .00014\); use \(D>25a\) in the latter. These margins are only needed off the rails.

At any zero of \(J_G=\det D^2G\), \(|J_g|\le3\cdot10^{-65}\) and \(|\nabla J_G-\nabla J_g|\le10^{-62}\) by the indicated \(C^3\) closeness and the fixed symbol derivative bounds. Thus \(|P|\le3\cdot10^{-31}\), and \((2Dc-V'')^2=V''^2+4Da'^2/a+4DP\) gives \(|2Dc-V''|>.0013\). If \(|s|\ge\sqrt a/100\), then
\[
 |\partial_\varphi J_g|=a|s||2Dc-V''|>1.3\cdot10^{-5}a^{3/2}
 \ge1.3\cdot10^{-56}.
\]
Otherwise write \(J_g=AC-B^2\), \(A=V''+a''c,\ C=-ac,\ B=-a's\). Now \(|s|^2<a/10^4\), \(|c|>.99999\), hence \(|A|\le1.01(2.56a/10^4+3\cdot10^{-65}/a)<1.1\cdot10^{-5}\). From \(|A+49\cos7\theta|<15\) get \(|\cos7\theta|<.307\), and \(|A'|>219\) using \(|V'''+a'''c-343\sin7\theta|<107\). The term \(A'C\) dominates \(\partial_\theta J_g=A'C+AC'-2BB'\): the latter two terms together are \(O(10^{-3}a^{3/2}+10^{-64}/\sqrt a)\ll a\) by \(|a'|\le1.6\sqrt a\), \(|a''|\le1.14\), and the previous bound on A. This yields \(|\partial_\theta J_g|>200a\). After transfer to G, in both cases \(|\nabla J_G|\ge10^{-56}\) on its off-rail zero set. Consequently the area of its off-rail sublevel set \(\{|J_G|\le t\}\) is \(O_\tau(t)\). Indeed cover that compact zero set by finitely many coordinate boxes where a single nonzero directional derivative has one lower margin and sign, slice and use monotonicity on each; the rest of the compact chart has a uniform value margin. Scaling back to \(S\) and q,p leaves a fixed constant.

## 2. Off-rail moment by a discretely averaged sublevel

The uniform rank-one Hessian bound permits a finite stationary-phase cover whose transverse direction is one of the primitive integer vectors \(e_1,e_2,e_1+e_2\): polarization guarantees one of their quadratic Hessian evaluations is bounded away from zero. Complete each to an integer determinant-one basis. In its coordinates (u,v), the Fourier labels transform by an integral unimodular bijection, so their two components (b,\ell) remain integers with \(|b|,|\ell|\le C N\). No irrational coordinate rotation or arithmetic thinning of a fiber is used. Work after the original centered Poisson step, so no additional torus alias assertion is needed.

At a stationary root in u, the derivative margin and implicit function theorem give a smooth analytic root \(u(v,b/N)\) on a parameter box and a larger box still off the rails; choose a finite fixed parameter/local coordinate cover. Partition the integrals accordingly with bounded smooth derivatives in position and the normalized slope parameters. Use first-derivative integration off such root neighborhoods; stationary phase on the remaining terms gives \(N^{-1/2}\) times
\[
 I_{b,\ell}=\int A_b(v)
          \exp\big(iN\psi_b(v)-2\pi i\ell v\big)\,dv,             \tag{2}
\]
with uniform fixed smooth amplitudes, plus an \(O(N^{-3/2})\) remainder before Fourier transform in v. The cutoff used to separate stationary/nonstationary directions is independent of the complementary linear carrier \(\ell\), since that carrier does not enter the u derivative; the cover and partition may consequently be chosen with this same independence. Fourier Parseval in v (periodize fixed compact real charts with bounded overlap if needed) makes this remainder \(O(N^{-3/2})\) in \(\ell^2\) per b, hence \(O(N^{-1})\) over all b. All assertions remain valid when a root lies in the enlarged chart outside the amplitude support, where the corresponding leading amplitude vanishes.

In the reduced phase \(\psi_b''=\det D^2 S/S_{uu}\), evaluated at that root, by the Schur-complement differentiation formula. The root chart \((u,v)\mapsto(b/N,v)=(S_u/(2\pi),v)\) is a smooth bounded-Jacobian change in both directions. For \(0<t\le1\) set
\[
  L_b(t)=\big|\{v\text{ in the fixed }v\text{ interval}:|\psi_b''(v)|<t\}\big|.
\]
For \(t\gg N^{-1}\), thickening each parameter mesh point \(b/N\) to its disjoint mesh cell shows \(\sum_b L_b(t)\ll_\tau Nt\): joint smoothness on the enlarged box sends each point counted into a determinant sublevel of width \(O(t+N^{-1})\), the coordinate change preserves area up to a constant, and §1 gives area \(O(t)\). A finite enlargement deals with endpoints. This is a joint sublevel statement, not a bound for the worst individual b.

There is a uniform bounded number of good intervals \(\{|\psi_b''|\ge t\}\) within each fixed analytic patch, after subdividing into finitely many uniformly described boxes. In fact no \(\psi_b\) can be affine on an interval: the root fixes \(S_u\), so an affine reduced phase would give constant \(S_v\) along a real analytic curve of constant full mixed gradient off the rails, excluded by the one-mark ridge theorem §1. At every base point some finite derivative of \(\psi_b''\) therefore has a value lower margin in a parameter/position box. Compactness gives a finite such cover; Rolle bounds the number of roots of \(\psi_b''=\pm t\) in each v interval where a selected positive-order derivative is bounded away from zero. If derivative order zero suffices then \(|\psi_b''|\) stays bounded away from zero for all sufficiently small t. Refining with finitely many box endpoints preserves the claimed bound.

Now split (2) by indicator functions of the good and bad subsets of v. The good integrals have uniform supremum \(O_\tau((Nt)^{-1/2})\) by the second derivative estimate on their uniformly many intervals: restricting the original smooth amplitude to an interval changes total variation by at most two endpoint jumps, independently of t. The bad integrals have supremum \(O(L_b(t))\). Fourier Parseval for these integrable restricted amplitudes gives squared \(\ell^2\) norms \(O(1)\) and \(O(L_b(t))\), respectively. Therefore
\[
 \sum_\ell |I_{b,\ell}|^{2r}
 \ll_{\tau,r}(Nt)^{-(r-1)}+L_b(t)^{2r-1}.
\]
The same uniform finite-type cover also gives \(L_b(t)\ll_\tau t^\nu\) for some \(\nu>0\): on an interval where derivative order \(j\ge1\) of \(\psi_b''\) is separated, apply the one-dimensional divided-difference sublevel bound, and if order zero suffices the small-t sublevel is empty there. We may take the minimum exponent over finitely many boxes. Combining this weak individual bound with the sharper discrete average gives
\[
 \sum_b L_b(t)^{2r-1}
       \ll_{\tau,r}Nt^{1+2\nu(r-1)} .
\]
Thus choose \(t=N^{-(r-1)/(r+2\nu(r-1))}\), larger than \(N^{-1}\) by a power. After multiplying by \(N^{-r}\) from q stationary phase, the off-rail moment is
\[
 \ll_{\tau,r}N^{1-r}\{(Nt)^{-(r-1)}+t^{1+2\nu(r-1)}\}
   =O_{\tau,r}(N^{1-r-d_r}),
 \qquad d_r=\frac{(r-1)(1+2\nu(r-1))}{r+2\nu(r-1)}>\frac12
 \quad (r\ge2).                                                 \tag{3}
\]
The strict inequality follows after cross-multiplication from
\(r-2+2\nu(r-1)(2r-3)>0\). This handles all off-rail slopes, including isolated higher catastrophes, without a stronger pointwise phase type. Ignoring the individual factor \(t^\nu\) would give \(O(N^{-r+1/r})\), sufficient for exponents but not strict dominance at \(r=2\).

## 3. Rail moments at the full growing transverse scale

Let \(\theta_i\) be a true rail and set \(\beta=V'(\theta_i)\) in normalized angular slope, so the exact q Fourier center is \(k_0=N\tau\beta\). The mixed phase \(G\) has \(G(\theta_i,\varphi)\) and \(G_\theta(\theta_i,\varphi)\) constant, and
\[
 H_i(\varphi):=G_{\theta\theta}(\theta_i,\varphi)=C_i+D_i\cos(\varphi+\text{constant}),
 \qquad 37.9<|C_i|\le64,\quad .019<|D_i|\le.98 .
\]
At q=0 use the exact direct curvature \(-39.2\) and modulation .02 in angles; at other rails use the leading \(49\) and correction bounded by \(11.08\) and modulation \(0<D_i\le.98\), whose minimum occurs at \(\theta=\pi/7\) or \(13\pi/7\) and exceeds .048 before the negligible sinc. The curvature formula is exact by twice differentiating the mixed HJ on the invariant rail. For the normalized q slope \(\beta+\delta=k/(N\tau)\), the reduced phase, after subtracting its constant and the trivial \(-\delta\theta_i\), is \(\delta^2 h_\delta(\varphi)\), with \(h_0=-1/(2H_i)\). Here the q root is defined on a larger fixed strip even when outside cutoff support. To quantify uniformity: on \(|\Im\varphi|\le.02\), \(|\theta-\theta_i|\le10^{-4}\), the bound \(|G_{\theta\theta\theta}|<3000\) and the displayed H bounds ensure \(|G_{\theta\theta}|>30\) and contraction for the q root. The third slope derivative of the critical value is \(G_{\theta\theta\theta}/G_{\theta\theta}^3\), bounded by .112. Taylor then gives \(|h_\delta-h_0|\le.02|\delta|\) on that complex p strip, and Cauchy with radius .019 bounds the real C³ difference by \(2\cdot10^4|\delta|\). A stationary slope from an actual rail cutoff necessarily has \(|\delta|<10^{-13}\); use the q chart for \(|\delta|\le10^{-12}\) and integration by parts otherwise.

After shifting \(\varphi\) by the constant in \(H_i\), the zeros of \(h_0''\) are precisely the zeros of \(C_i\cos\varphi+2D_i-D_i\cos^2\varphi\); the latter is strictly monotone in \(\cos\varphi\) and has its root within \(|\cos\varphi|<.055\). On \(|\cos\varphi|\ge .1\), \(|h_0''|>6\cdot10^{-8}\) by the stated constants; on \(|\cos\varphi|\le.1\), \(|h_0'''|>10^{-6}\), from differentiating that numerator (derivative has modulus \(>37\)), with the denominator-derivative loss less than .7 inside the parenthesis. The \(2\cdot10^{-8}\) C³ error ensures exactly two simple folds for \(h_\delta\), uniformly with this fixed slope cutoff. The amplitude after q stationary phase has uniformly bounded fixed derivatives. Its remainder has \(\ell^2=O(N^{-3/2})\) per k by p Parseval as before.

Write \(\Lambda=1+N\tau\delta^2\), which is comparable, with fixed \(\tau\)-dependent constants, to \(1+(k-k_0)^2/N\). The remaining p Fourier integral is an amplitude times \(e^{iN\tau\delta^2 h_\delta(\varphi)-i\ell\varphi}\). Uniform simple-fold estimates give supremum \(O(\Lambda^{-1/3})\) within \(O(\Lambda^{1/3})\) labels of each moving fold value, and \(O(\Lambda^{-1/4}h^{-1/4})\) at distance \(h\ge\Lambda^{1/3}\) in the \(O(\Lambda)\) band. To verify the latter bound, split at p-distance a small multiple of \((h/\Lambda)^{1/2}\) from the fold; on the inner piece the first derivative is bounded below by \(c h\), on the outer pieces the second derivative is bounded below by \(c(\Lambda h)^{1/2}\). Monotone splitting and uniformly bounded amplitude variation give the bound. Off the fold charts use \(O(\Lambda^{-1/2})\) inside the same band. Outside a larger fixed multiple of this band, repeated integration by parts has \(O_j((1+|\ell|)^{-j})\) because all nonlinear phase derivatives are \(O_j(\Lambda)\) and the full first derivative has size comparable to \(|\ell|\). The argument also covers bounded \(\Lambda\) by smoothness.

For \(r>2\), summing the \(2r\) powers over \(\ell\) gives \(O_r(\Lambda^{-(2r-1)/3})\): in the separated part sum \(\Lambda^{-r/2}h^{-r/2}\) from \(\Lambda^{1/3}\) upwards. At \(r=2\) this sum instead gives \(O(\Lambda^{-1}\log(2+\Lambda))\). Both bounds are summable over k with overall sum \(O_\tau(\sqrt N)\), since \(\Lambda\asymp_\tau1+(k-k_0)^2/N\). Including the q stationary factor gives \(O_{\tau,r}(N^{1/2-r})\) for each rail. More explicitly the cubic moment on a single rail outside \(|k-k_0|\le R\sqrt N\) is at most \(O_\tau(N^{-5/2}(1+R)^{-7/3})\), plus the \(O(N^{-6})\) global moment of its \(O(N^{-1})\) stationary/alias \(\ell^2\) remainder. This is a bound for the smooth real-space rail-localized contribution, not a separate claim about removing all remaining Weyl terms from the timed spectral insertion.

The off-rail exponent in (3) is strictly smaller than \(1/2-r\), even at \(r=2\). Apply the finite-sum convexity inequality to combine the rails, off-rail part and exact WKB error. The already proved lower bound in any fixed caustic window completes (1). In particular the off-rail cubic moment is \(O_\tau(N^{-8/3})\) or better, compatible with the actual nonvertical Airy lower bound on its insertion Hilbert--Schmidt norm. Neither statement gives the normalized nuclear norm or timed signs needed for c=4.

## 4. Exact leading profile of every moment and oscillating purity

Let \(F_{i,\ell}(s)\) be the explicit profile in the all-transverse-windows proof (its equation (4)), and put \(\zeta_N=e^{-2iN\tau}\). Summing inside fixed \(|s|\le R,\ |\ell|\le A\) windows by Riemann sums gives
\[
\begin{split}
 N^{r-1/2}\sum_v p_v^r
  =&\sum_{i\ne0,1/2}\int_{\mathbb R}
        \sum_{\ell\in\mathbb Z}|F_{i,\ell}(s)|^{2r}\,ds\\
   &+\frac12\int_{\mathbb R}\sum_{\ell\in\mathbb Z}
       \left(|F_{0,\ell}(s)+\zeta_NF_{1/2,\ell}(s)|^{2r}
            +|F_{0,\ell}(s)-\zeta_NF_{1/2,\ell}(s)|^{2r}\right)ds
     +o(1).                                                      \tag{4}
\end{split}
\]
Indeed off-rail (3) and the matrix error are little-o in the coefficient \(\ell^{2r}\) norm at the principal scale; the effect on the \(2r\) power of the norm is little-o by the triangle inequality and the corresponding upper norm bound. The same holds for the stationary-phase remainder. The dyadic rail estimates above make the normalized moment outside \(|s|\le R\) arbitrarily small uniformly as \(R\to\infty\), and for fixed R the rapid transverse Fourier tail, by integration by parts before the transverse sum, makes the part \(|\ell|>A\) arbitrarily small as \(A\to\infty\). The limiting profiles have the same integrated Airy and tail bounds, using \(h_0\). Within fixed windows stationary phase is uniform, the six nonzero carriers separate, and the zero carrier uses even/odd k sums of mesh \(2/\sqrt N\), with the coefficient formula \(F_{0,\ell}+\zeta_N(-1)^kF_{1/2,\ell}\). Riemann convergence is uniform in \(|\zeta_N|=1\) on compact s ranges; hence both truncations can be removed without any distribution assumption on that phase.

For \(r=2\) define
\[
  D_*=\int_{\mathbb R}\sum_\ell
               \big(F_{0,\ell}(s)\overline{F_{1/2,\ell}(s)}\big)^2\,ds .
\]
The parity average in (4) has \(\zeta_N\)-dependent part \(2\operatorname{Re}(\overline{\zeta_N}^{\,2}D_*)\), by expanding \(\frac12(|x+y|^4+|x-y|^4)\). In fact
\[
                 D_*=-e^{i\pi/4}d_*,\qquad d_*>0.              \tag{5}
\]
To see this, insert \(e^{-\varepsilon s^2}\) in the s integral. The q=0 profile has negative curvature and Maslov factor \(e^{-i\pi/4}\), multiplying a positive density \(\sqrt{2\pi/|H_0(p)|}\) times \(\exp(+i\,2\pi^2s^2/|H_0(p)|)\). The conjugated q=1/2 profile also has Maslov factor \(e^{-i\pi/4}\), a positive density \(\sqrt{2\pi/H_{1/2}(p)}\), and \(\exp(+i\,2\pi^2s^2/H_{1/2}(p))\). Their transverse Fourier carriers have opposite signs. The product of four Maslov factors is \(-1\); summing the transverse \(\ell\) imposes \(p_1+p_2-p_3-p_4=0\bmod1\), by Fourier convolution on the circle. Equivalently set \(p_4=p_1+p_2-p_3\bmod1\) and integrate the other three coordinates with Haar measure. The remaining integrand is a strictly positive real amplitude times \(-\exp(i\,C(p_1,p_2,p_3)s^2)\), where \(C\) is the sum of four strictly positive quadratic coefficients and is bounded above and below by positive constants. For fixed \(\varepsilon>0\) the interchange follows from Fourier convolution and absolute bounds after the Gaussian (or from Parseval on the p-convolution); then the Gaussian integral gives \(\sqrt\pi(\varepsilon-iC)^{-1/2}\). Dominated convergence on the compact three-torus gives the phase \(e^{i\pi/4}\) times a strictly positive finite integral. The original \(\varepsilon\to0\) limit is justified by \(\sum_\ell |F_{0,\ell}\overline{F_{1/2,\ell}}|^2\le\frac12\sum_\ell(|F_{0,\ell}|^4+|F_{1/2,\ell}|^4)\), integrable by the preceding Airy bounds. This proves (5).

In particular, on \(N=41^n\) the literal normalized purity satisfies
\[
 N^{3/2}\gamma=C_*-2d_*\cos(4\tau41^n+\pi/4)+o(1),\qquad d_*>0,
\]
and **does not converge**. For completeness, if the cosine of \(2\pi x_n+\pi/4\) converged for \(x_n=(2\tau/\pi)41^n\bmod1\), its set of limit points would lie in a level set of cosine of cardinality at most two. The actual compact limit set is nonempty and forward invariant under multiplication by 41. The distance from \(x_n\) to that finite set tends to zero; for all sufficiently late n its nearest point is unique and the nearest point at the next step must be its prescribed image under multiplication by 41, by fixed positive separation of distinct limit points. For a one-point set the same assertion is immediate. Taking very small signed distances to avoid modular wrap, the error is multiplied by exactly 41 at each such step. Convergence of these errors to zero forces eventual exact membership in the finite set; this gives an eventually periodic orbit and rational initial \(x_0\), which is impossible since \(\tau\ne0\) is rational and \(\pi\) irrational. This result is for the single-kick Weyl purity, not its c=4 spectral insertion or the full form factor.

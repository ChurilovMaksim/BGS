# Exact multiplication of native pulse-chain gain and all-character Bloch cap after root summation

Registered scope: **BGS-TRACE-944**.

Uses the uniform true periodic [ground pulse-chain transfer](physical_native_pure_pulse_chain.md), not a conditional echo saddle extension. Gives a reduced \(\ell^1\) pressure of one EXACT translation-averaged representation of the canonical residual, not an improved scalar upper bound versus unitarity or a limit theorem. The unitarity cap is used AFTER transfer on one ground shore and before summing displacements, so this is not multiplying unrelated pre-root and post-root estimates.

Let \(G=\mathrm{Fix}L^m\simeq\mathbb Z^2/(L^m-I)\mathbb Z^2\), \(D=|G|<\lambda^m\). All functions below use the original rooted labels. Write \(b(x)=b_{0,h}(x)\) for the true Gaussian ground W6 coefficient with its exact action/winding and scalar. Uniformly \(m\asymp N\), \(\|b\|_{\ell^2(G)}\le C\) by the true weight modulus law. The exact all-character Bloch cap for the FULL \(\beta\) is
\[
 \left|\sum_{x\in G}\beta(x)\overline{\chi(x)}\right|\le N,\qquad \chi\in\widehat G,
\]
by physical_uniform_twist_full_primitive_shadow_20261206.md §7 and physical_logarithmic_blank_winding_suppression_2026-12-04.md §1 (the arbitrary full compatible character, not just 4 mod-two fibres). The physical Bloch return closes in m, is unitary, and all common phases harmless in this cap. The exact root-summed Gaussian residual \(O((.421)^m)\) then gives the same cap \(N+O(e^{-c_0m})\) for b, uniformly ALL characters. For a winding color \(a\in(\mathbb Z/2)^2\) put \(b_a=b\,1_{\{c=a\}}\); the four-term parity Walsh formula expresses each \(\widehat b_a(\chi)\) as \(1/4\) times a sum of four true character transforms, so cap unchanged. The parity character is well-defined on G since \(L\equiv I\bmod2\). This allows any ordered color block; omit marks for the original uncoloured one.

Choose \(M\asymp N^{.1}\) and r momentum pulses at physical times equally separated by \(L_{\rm pulse}=\lfloor1.10\log_\lambda N\rfloor\) in the middle third. Use the even menu \(s\in\{0,2,\ldots,2(M-1)\}\) if keeping colors; this only changes fixed constants in the true pulse transfer: real amplitude range \(2M\), unit mesh replaced by mesh two, separated sampling still applies and exponent margins unchanged. Integer displacement shifts from the full menu form a DISTINCT translated-root box of \(|\mathcal B|=M^r\) labels \(\eta\in G\); even menu has \(c(\eta)=0\), by exact label winding sum and L≡I mod2. Let \(\mu\) be the uniform probability on the box (choose inverse signs if using the opposite convolution convention). The entire exact pure-pulse chain bound is uniform FOR EVERY physical integer winding x, not only echo chart roots, since its generating action strict concavity and Jacobi estimates are uniform on the real plane and fixed frozen background. Thus
\[
 |(\mu*b_a)(x)|\le C e^{-c_1m}|b_a(x)|,\qquad
 \|\mu*b_a\|_{\ell^2(G)}\le C e^{-c_1m},\quad c_1=.024
\]
for all large N. If color excluded at x, every shifted label still has same c and the statement is zero. This uses exactly the phase/weight result for the integer pure-pulse box; no FIO stationary remainder or natural-mask invariance. The rate \(c_1\) leaves slack under the proved .025 relative box bound and counts the positive absolute box variation by \(e^{O(\epsilon_\tau r\log M)}\).

Define true ground displacement block \(C_{ab}(v)=\sum_x b_a(x+v)\overline{b_b(x)}\). With unnormalized transform \(\widehat f(\chi)=\sum_x f(x)\overline{\chi(x)}\), Fourier of this block is \(\widehat b_a(\chi)\overline{\widehat b_b(\chi)}\), and Plancherel has factor \(D^{-1}\). In particular \(\|C_{ab}\|_2\le C N\). More importantly use exact convolution on one already-transferred shore:
\[
 \|\mu*C_{ab}\|_2^2
   =D^{-1}\sum_\chi|\widehat{\mu*b_a}(\chi)|^2|\widehat b_b(\chi)|^2
   \le (N+O(e^{-c_0m}))^2 \|\mu*b_a\|_2^2
   \le C N^2 e^{-2c_1m}.
\]
Thus \(\|\mu*C_{ab}\|_1\le C N\sqrt D\,e^{-c_1m}\). This multiplication is genuine because the pure pulse shift is made on \(b_a\) first, with a uniform pointwise bound on that ONE function and exact group convolution algebra. It is not a rootwise multiplication of an echo estimate by an unrelated pressure bound.

Construct the actual ground-only canonical natural complement displacement coefficient \(C^{\rm comp}_{ab}(v)\) by inserting the original \((1-W_s)\) in the aligned \((x+v,x)\) pair (phase space TRACE-897 or q-only TRACE-898), and any already justified named removals. The difference \(C^{\rm comp}_{ab}-C_{ab}\) has ℓ¹ at most \(\mathrm{poly}(N)+\exp(o(m))\): W_s has polynomial absolute mass before signed summation, and each named removal is either termwise absolutely negligible or a subexponential deterministic displacement list saturated over all relative origins, whose absolute mass is bounded by \(m|V|\sum |b|^2\) by root permutations and Cauchy. Same cyclic code removal is at most O(m) plus its verified negligible part. Positivity/absolute bound allows both shores, both natural marks, all colour indicators and overlaps, without multiplying a signed estimate by a new mask. The exponential transverse-to-ground replacement for this exact canonical complement was established separately. Since \(\|\mu\|_2=M^{-r/2}\), elementary Young (sum of translates times coefficients) gives
\[
 \|\mu*(C^{\rm comp}_{ab}-C_{ab})\|_2
 \le M^{-r/2}\exp(o(m))=O(e^{-c_1m}),
\]
for the same slack c1. Therefore this EXACT averaged representation satisfies
\[
 \|\mu*C^{\rm comp}_{ab}\|_1\le C N \exp[(\tfrac12\log\lambda-c_1)m],
 \qquad
 \sum_v(\mu*C^{\rm comp}_{ab})(v)=\sum_v C^{\rm comp}_{ab}(v).
\]
The latter identity uses only \(\sum\mu=1\), NOT tiling the group, NOT pointwise invariance of any mask under a translation, and NOT an implication about arbitrary other masks. Guarded echo saddles have their own distinct local proof; none needed here.

This improves the \(\ell^1\) **pressure of a representation** from raw pair pressure and from plain post-root Bloch \(\frac12\log\lambda\) to \(\frac12\log\lambda-c_1\). It does not improve the scalar total upper \(O(N^2)\) already furnished by exact unitarity plus controlled marked term, and is not sufficient for the required \(O(1)\) normalized signed limit. The pulse probability always fixes the trivial character, \(\hat\mu(1)=1\). Blind repetitions of the same (or different) averaging do NOT multiply the pointwise pulse gain on b unless a fresh coupled ground coefficient bound is proved: the first filtered function is no longer the native single-root weight. Pure Fourier Cauchy gives \(\|\mu\|_2\ge D^{-1/2}\) for any such probability, so this bound alone cannot swallow the trivial mode.

## Finite-N projector caution

A pure integer momentum pulse is \(R_{s e_p}=I\) on the original zero Bloch fibre. It is still identity with ANY interleaved original-fibre projector, and pointwise on raw paths at positions \(q=j/N\) its multiplier \(e^{2\pi iN s q}=1\). It commutes with the exact quantum chord \(T_{k/N}\) since the symplectic commutator phase is integer. Transporting through U just relabels the integer deck operator. Thus one cannot directly re-interpret these very pulse boxes as a contracting quantum prefix or echo after inserting a zero-fibre projector. A fractional pulse ordinary Weyl phase could produce a nontrivial exact q projector, but it is a different operation and needs an independent canonical compatibility proof. On the full compatible-family Fourier side a mask \(f(v)\) multiplies the squared-trace fibres by \(\hat f(\chi)\), not by an orthogonal projector generally. There is no nontrivial trivial-mode cancellation furnished by plain deck averaging.

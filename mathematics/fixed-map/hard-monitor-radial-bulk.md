# Algebraic resonance bulk collapse and a Bernoulli singular law for the literal hard Green monitor

**Registry:** BGS-TRACE-1824. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Research candidate for independent verification.** This concerns the hard *monitored* two-copy map in the literal fixed-coupling tower, not the unmonitored form factor or BGS universality. The second section is an elementary finite-dimensional principle. The third section verifies its hypotheses for the actual sharp projector, including its boundary. No normality, diagonalizability, random phases, random matrices, or growing-order Egorov assumption is used.

## 1. Statement

Let \(N=41^n\), \(\tau=10^{-80}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(Q=(\mathrm{Ad}\,U_N)^{\otimes2}\), on the physical four-endpoint Hilbert space of dimension \(d_N=N^4\). In the ordinary signed total-label coordinates, \(P\) is the exact projection onto residues having the unique small lift satisfying \(\max(|k_1+k_2/\sqrt2|,|k_1-k_2/\sqrt2|)\le2048\tau N\), as in TRACE-1603. Write \(D=PQP\), padded by zero on the exterior. All algebraic eigenvalues are counted with algebraic multiplicity. These conclusions apply unchanged to the nonzero spectrum with the two exact permutation invariants removed, up to their rank-two contribution.

Let \(F\) be the actual physical area-preserving map in the signed endpoint convention, \(X=(\mathbb T^2)^4\), \(F_4=F^{\times4}\) in physical endpoint coordinates, \(m\) product invariant area; use conjugate coordinates on the incoming legs. The ordinary physical total \(v(X)\) is the balanced signed sum of the four physical endpoints with the fixed Weyl coordinate identification, a fixed area-preserving coordinate rotation/sign change as appropriate. Denote the fixed physical aperture by \(G\). Set
\[
  p_T=m\{x:v(F_4^j x)\in G,\quad 0\le j\le T\}.
\]
It is the volume of a finite survivor set, **not** a quantum probability measure on algebraic eigenvectors. Denote by \(D_2\) the exponent of the structural four-endpoint collision in TRACE-1307.

1. For every fixed \(s>0\),
\[
 d_N^{-1}\#\{z\in{\rm Spec}_{\rm alg}(D):|z|\ge N^{-s}\}\longrightarrow0 .
\tag{1}
\]
The same is true with \(\dim P\) in the denominator because \(\dim P/d_N\to {\rm area}(G)>0\) at the literal, fixed coupling: each allowed total residue has exactly \(N^2\) ordered Weyl-pair labels. This statement concerns density, not the largest resonance.
2. For every fixed \(0<r<1\), there are \(\delta_r>0\) and \(C_r\) such that at all sufficiently large tower levels
\[
 \#\{z\in{\rm Spec}_{\rm alg}(D):|z|\ge r\}\le C_r N^{4-\delta_r}.
\tag{2}
\]
The elementary boundary proof below does not assert a uniform exponent for all \(r\), a sharp fractal Weyl exponent, a matching lower bound or an effective onset.
3. For each fixed integer \(T\ge1\), with all \(N^4\) singular values included,
\[
 \frac1{d_N}\sum_{j=1}^{d_N}\delta_{\sigma_j(D^T)^2}
 \ \Longrightarrow\ (1-p_T)\delta_0+p_T\delta_1 .
\tag{3}
\]
On the retained space the nonzero atom has weight \(p_T/{\rm area}(G)\). Moreover,
\[
 \liminf_{N\to\infty}d_N^{-1/2}\|D^*D-DD^*\|_{\rm HS}>0 .
\tag{4}
\]
In particular the distance, in normalized Hilbert--Schmidt norm, to the set of normal contractions stays bounded below. (3) and (4) are assertions about the actual nonnormal monitored matrix, not about an auxiliary positive transfer. No inference about unmonitored pinned signed cancellation follows.

## 2. Positive-frame rank localization and exterior powers

Let \(\{\Gamma_z,w_z\}\) be any unit-norm Parseval frame on a \(d\)-dimensional Hilbert space, so \(\sum_z w_z|\Gamma_z\rangle\langle\Gamma_z|=I\) and \(\sum_z w_z=d\). Let \(C\) be a contraction. Suppose \(\|C\Gamma_z\|\le e\) off \(S\). Set \(M=\sum_{z\in S}w_z|\Gamma_z\rangle\langle\Gamma_z|\) and \(E=\mathbf1_{[1/2,1]}(M)\). Positivity gives
\[
 {\rm rank}(E)\le2\,{\rm Tr}\,M,\qquad
 I-E\le2(I-M),\qquad \|C(I-E)\|\le\sqrt{2d}\,e .
\tag{5}
\]
Indeed \(\|C(I-E)\|^2\le{\rm Tr}[C(I-E)C^*]\le 2\sum_{S^c}w_z\|C\Gamma_z\|^2\). Thus the approximation is by **operator norm** at rank \({\rm rank}E\); the number of frame centers itself is not a rank. The trace loses \(\sqrt d\) in (5), which will be paid before any limit.

If \(C=D^T\), and \(\sigma_{q+1}(C)\le e_0<1\), let \(k=\#\{|z(D)|\ge r\}\). For \(k>q\), triangularization of \(D\) and the singular value decomposition give
\[
 r^{Tk}\ \le\ \|\bigwedge^k D^T\|
       =\prod_{j=1}^k\sigma_j(D^T)\ \le\ e_0^{k-q}.
\tag{6}
\]
In particular \(k\le2q\) whenever \(-\log e_0\ge2T\log(1/r)>0\). The rank need not be an invariant subspace. This condition on \(T,r,e_0\) cannot be omitted: a weighted cyclic shift of length \(T\), with one weight \(e_0\) and all others one, has \(D^T=e_0I\) and all eigenvalues of modulus \(e_0^{1/T}\).

## 3. Native hard-aperture input, including a shrinking collar

Let \(\Gamma_z\) be the true product Gaussian coherent frame, including the conjugate incoming factors. Its \(N^8\) centers have weights \(N^{-4}\). Let \(\Lambda>1\) bound the one-step physical Lipschitz constant in a fixed adapted norm (or the exponential bound \({\rm Lip}(F_4^j)\le C\Lambda^{|j|}\)); let \(\Lambda_u>1\) bound the one-step expansion in the frozen moving line metric of TRACE-1312. Choose a fixed \(a>0\) so small that
\[
 a\log\Lambda/H<1,\qquad a\log\Lambda_u/H<1/2.
\tag{7}
\]
For \(T\le a\log_\lambda N\) every free endpoint at every date \(0\le j\le T\) satisfies the TRACE-1312 cumulative expansion condition \(\sum_{i<j}\phi(F^i z)\le(1/2-\mu)\log N\) for some uniform fixed \(\mu>0\). Fixed times also qualify for large \(N\).

**Sharp projectors at a shrinking buffer.** Given any fixed \(B>0\), there is \(\beta>0\) such that the following holds uniformly for all such dates and initial centers. If \(v(F_4^jz)\) is outside the width \(w=N^{-\beta}\) neighborhood of \(\partial G\), then the norm of the wrong-side projection of \(Q^j\Gamma_z\) is \(O_B(N^{-B})\). Here and below either convention at equality of a lattice threshold is allowed inside the discarded collar.

To verify this enlargement of TRACE-1312's fixed-buffer statement, let \(s_N\) be a smooth positive majorant for the wrong-side hard mask in the commuting physical total functional calculus. Convolve the indicator of its \(w/3\)-enlargement with a nonnegative compactly supported smooth mollifier of radius \(w/10\). The result equals one on the given side, vanishes on a \(c w\)-neighborhood of the buffered opposite center, is between zero and one and obeys \(\|s_N\|_{C^j}\le C_jw^{-j}\); corners cause no problem. The same holds after pullback by the linear signed physical total, shrinking \(c>0\) by a fixed tensor-dimensional factor. TRACE-1312 proves for every fixed \(p\) and sufficiently small \(\nu>0\) that the positive Husimi mass of each actual freely propagated leg outside \(CN^{-\nu}\) is
\[
 O_p((1+\log N)^p N^{-2p(\mu-\nu)}).
\]
Choose \(p\) large enough for \(2p(\mu/2)>2B+2\), then \(\nu<\mu/2\) sufficiently small for that fixed \(p\). Choose inverse-heat order \(k>2B+2\) and then
\[
 0<\beta<\min\{\nu/2,\,1/2,\,(k+1-2B-1)/L_k\}.
\]
Here \(L_k\) is the fixed tensor-dimensional derivative index in TRACE-1312's finite inverse-heat formula. It gives the Weyl observable \({\rm Op}_N(s_N)\) as the anti-Wick quantization (a positive map) of \(\sum_{\ell=0}^k(-h_c\Delta)^\ell s_N/\ell!\), up to \(O(N^{-k-1+\beta L_k})\), \(h_c=1/(8\pi N)\). The finite symbol has bounded sup norm since \(N^{-1}w^{-2}=o(1)\), and vanishes on the product neighborhood in question. The free tensor state is an exact product of its propagated legs, and in any case the union bound controls the complement by the sum of the four positive Husimi tails. Exact positive ordering in the commuting total-residue functional calculus bounds the squared wrong-side norm by the expectation of this observable, \(O(N^{-2B})\). This estimate needs neither an inverse heat operator of infinite order nor Gaussian shape after nonzero time.

**Classical volume.** For a fixed slight enlargement \(G'\supset G\),
\[
 m\{v(F_4^jz)\in G',\ 0\le j\le T\}
 \le C\lambda^{-D_2\lfloor T/2\rfloor}.
\tag{8}
\]
Indeed \(gF=Lg\) for the actual \(C^0\)-near-identity structural conjugacy \(g\). The structural total \(u=\sum_i\pm g(z_i)\) evolves by \(L\). The ordinary total staying in \(G'\) implies that \(L^j u\) has a lift of norm at most a fixed small \(R\) for every \(j\). Choose the constant enlargement so small that \((1+\|L\|)R<1\) in standard lattice coordinates, possible by the native TRACE-1315 margins at the literal aperture and coupling. Consecutive small lifts then satisfy exactly \(u_{j+1}=Lu_j\) in \(\mathbb R^2\). At \(j=\lfloor T/2\rfloor\) the stable and unstable coordinates are both \(O(\lambda^{-\lfloor T/2\rfloor})\), using opposite endpoints. Since \(m\) is invariant under \(F_4\), TRACE-1307's signed collision-ball upper bound for four independent \(g_*m_{\rm area}\) variables proves (8), with a fixed constant also covering bounded small \(T\). The nonlinear push-forward is not replaced by ordinary area.

Let \(S\) consist of all grid centers surviving \(G\) for all dates, **together with** any center that comes within \(w\) of \(\partial G\) at some date \(0,\ldots,T\), even if it had exited previously. Couple uniform product grid to independent product area by equal-area cells; the displacement at date \(j\) is \(O(\Lambda^T/N)\). By (7), the cells over the survivor set are inside the fixed enlargement in (8) eventually. At any one date the unrounded physical endpoints are independently uniform in area, so their ordinary signed total is exactly uniform in area. The area of a width \(b\) collar of this fixed polygon is \(O(b)\). A union bound gives
\[
 g_N:=N^{-8}|S|
 \le C\lambda^{-D_2\lfloor T/2\rfloor}
     +C(T+1)\big(N^{-\beta}+\Lambda^T/N\big).
\tag{9}
\]
This grid coupling uses the physical Lipschitz bound, not a replacement of the structural Gibbs distribution by Haar.

For a center outside \(S\) there is a first exit date \(q\) without any grazing date. Up to that date telescope the difference between the iterated \(PQP\) path and the free path, keeping earlier errors multiplied only by contractions. At dates \(j<q\), \(\|(I-P)Q^j\Gamma_z\|=O_B(N^{-B})\). At \(q\), \(\|P Q^q\Gamma_z\|=O_B(N^{-B})\). This includes \(q=0\) via the initial \(P\); after \(q\) all operations are contractions. For \(T\ge1\),
\[
                 \|D^T\Gamma_z\|\le C_B(T+1)N^{-B}.
\tag{10}
\]
An exit without the preceding buffer condition would not justify (10) for a hard repeatedly applied projector.

## 4. Limits and nonnormality

Fix \(K>0\) and choose \(B>K+4\). Equations (5), (9), (10) supply an operator-norm approximation to \(D^T\) of error at most \(N^{-K}\) at rank \(q\le2d_Ng_N\). For (2) put \(T=\lfloor a\log_\lambda N\rfloor\) and choose \(K>2a\log(1/r)/H\). Equation (6) gives \(k\le4d_N g_N\). Any strictly positive \(\delta_r<\min\{aD_2/2,\beta,1-a\log(\Lambda)/H\}\) works after absorption of the logarithm. For (1), fix \(s>0\), then an arbitrary fixed integer \(T\ge1\), then \(K>2sT\). With \(r=N^{-s}\), (6) yields
\[
 \limsup_N k/d_N\le4C\lambda^{-D_2\lfloor T/2\rfloor}.
\]
The constant in (8) is independent of \(T\); the other constants may depend on the previously fixed \(s,T,K\). Letting \(T\to\infty\) now proves (1). This order of limits supplies no power rate in (1). An integer part, short unobserved endpoint or an \(O(1)\) change in clock cannot replace the order of limits.

For (3), take an arbitrary fixed \(T\) and exclude a collar at every date. Its grid mass is \(o(1)\) by the same equal-area coupling. For a surviving center, \(D^T\Gamma_z=Q^T\Gamma_z+o(1)\), uniformly away from the collars by telescoping. Applying \((D^T)^*\) to the free final packet retraces \(Q^{T-j} \Gamma_z\) at each date, so \((D^T)^*Q^T\Gamma_z=\Gamma_z+o(1)\) by the *same* estimates. For an exiting center \(\|D^T\Gamma_z\|=o(1)\) by (10). Thus for \(C_T=(D^T)^*D^T\), every fixed positive moment \(C_T^\ell\) acts on these respective packets as \(I+o(1)\) or \(o(1)\) by contraction. The fraction of surviving grid centers tends to \(p_T\), since a bounded finite union of preimages of \(\partial G\) is \(m\)-null. Apply the tight-frame trace identity and polynomial approximation of continuous functions on \([0,1]\) to obtain (3).

We have \(p_1>0\): take all four endpoints identical; at both dates their sums are exactly zero in the interior, and continuity gives a nonempty open neighborhood. By (8) the sequence \(p_T\to0\). Fix \(T\ge2\) with \(p_T<p_1\). Comparing the words \((D^*)^T D^T\) and \((D^*D)^T\) requires \(L=T(T-1)/2\) neighboring interchanges. An interchange changes the normalized trace by at most \(d_N^{-1/2}\|D^*D-DD^*\|_{\rm HS}\), by the HS trace inequality and contractions to both sides. By (3) the limiting difference of the two normalized traces is \(p_T-p_1\), which is nonzero. This gives
\[
 \liminf d_N^{-1/2}\|D^*D-DD^*\|_{\rm HS}\ge(p_1-p_T)/L .
\]
If \(V\) is a normal contraction, \(\|D^*D-DD^*\|_{\rm HS}\le4\|D-V\|_{\rm HS}\) by inserting \(V^*V=VV^*\). Removing the two-dimensional reducing permutation block affects normalized moments by \(O(N^{-4})\), not these limits.

## Source and novelty boundaries

TRACE-1307 supplies the structural collision exponent; TRACE-1312 the actual all-fixed-order positive packet bounds, inverse-heat formula, tensor frame and exact hard ordinary total functionality; TRACE-1315 the small-lift geometry; TRACE-1603 the precise monitor. TRACE-1318 and the predecessor's logarithmic pressure checkpoint concern low-rank powers or near-one singular thresholds; a bound at a polynomial clock and inverse-power singular accuracy alone cannot imply (1) or (2) by (6). None of the preceding singular lower bounds yields a true algebraic resonance lower bound. Open-map fractal Weyl counting is established prior literature: S. Nonnenmacher and M. Zworski, *Fractal Weyl laws in discrete models of chaotic scattering*, J. Phys. A 38 (2005), 10683–10702, [primary preprint](https://arxiv.org/abs/math-ph/0506045); S. Nonnenmacher, J. Sjöstrand and M. Zworski, *Fractal Weyl law for open quantum chaotic maps*, Ann. Math. 179 (2014), 179–251, [primary publication](https://annals.math.princeton.edu/2014/179-1/p03). They are context, not black-box hypotheses or a claim that the general fractal Weyl principle originates here.

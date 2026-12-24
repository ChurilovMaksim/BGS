# Near-balanced local Weyl covariance and a polynomial tight holonomy frame

**Registry:** BGS-TRACE-1255.

## Part I. Exact Fourier aperture, common smoothing, and polynomial holonomy frame

The full all-Bloch Weyl Gram and its zero-deck proof are given in [the preceding theorem](native_uniform_marked_weyl_cross_gram_all_bloch.md), §§1–3.

## 4. Near-balanced exponential Fourier aperture for the complete marked matrix

For any prescribed D>0 there exists K=K(D) such that, uniformly \(N\le m\le2N\), the full cross matrix tested against a scalar dual-twist Fourier character,
\[
 G_{N,m}^{(r)}(l,k)=D_m^{-1}\sum_{\xi\in\operatorname{Fix}B^m}e(r\cdot\xi)
      \operatorname{Tr}(V_l^\xi U_{\xi,m})\overline{\operatorname{Tr}(V_k^\xi U_{\xi,m})},
\]
satisfies
\[
 \|G_{N,m}^{(r)}-\mathbf1_{r=0}I\|_{\mathrm{op}}\le C_D N^{-D}
 \quad\text{for all }r\in\mathbb Z^2,\quad |r|\le \lambda^{m/2}N^{-K}.        \tag{4}
\]
Thus the complete uniform matrix Fourier decay reaches the balanced exponential dual lattice size up to an arbitrarily fixed polynomial loss. This is still an individual Fourier bound, not a relative fine sampling estimate or the sum of all these coefficients.

In the exact source convention \(\xi=-N Jz\), so the new character contributes \(e(N(Jr)\cdot z)\). Thus the unique integer closed relift of §1 now has one additional closing shift \(b=l-k+N Jr\) at the final marked step (the opposite consistent dual convention changes the sign of the r term only). Although the final lifted mark after this larger shift may carry an additional exact Weyl phase, its modulus is one, and it is unnecessary to use it for the following projected estimate. Indeed we can retain the original marked product on every physical fibre and use the unique lift purely to certify that a fixed common aperture deletes no selected path.

Cut every total kick jump to \(|u|_*\le J_0=\lceil240\tau N+100(D+40)\log(2N)\rceil\), exactly as in physical_logarithmic_blank_winding_suppression_2026-12-04.md §§2,5. The true sup error before full normalized twist extraction is at most \(N^2m\delta(1+\delta)^m\), \(\delta\le e^{-12\tau N}(2N)^{-10(D+40)}\), because the final physical mark is a unitary on End and the scalar Fourier character has modulus one. At a selected integer loop after the cutoff the recurrence is
\[
 w_{t+1}=Aw_t+u_t\ (0\le t<m-1),\qquad
 w_0=Aw_{m-1}+u_{m-1}+b.
\]
Solve it periodically by the stable and unstable Green formula. The part due to the u's has \(|w_t|_*\le2J_0\), as in the source. The isolated b contribution is exactly \(A^t(I-A^m)^{-1}b\). Its stable component has magnitude at most \(\lambda^{-t}|b_s|/(1-\lambda^{-m})\), and unstable component at most \(\lambda^{-(m-t)}|b_u|/(1-\lambda^{-m})\). Hence
\[
 |w_t|_*\le2J_0+2|b|_*\lambda^{-\min(t,m-t)} .
\]
Choose \(T=\max(0,\lceil\log_\lambda(2|b|_*/J_0)\rceil)\) (T=0 for b=0). In the central block \(T\le t\le m-T\) every retained selected path has \(|w_t|_*\le R=3J_0\). Set \(H=m-2T\). For r in the aperture of (4), \(|b|_*\le C N(1+\lambda^{m/2}N^{-K})\); as \(m\ge N\) and \(J_0\ge1\), this implies for all sufficiently large N
\[
 H\ge 2(K-1)\log N/\log\lambda-O(1),
\]
with the bound automatic when T=0. In particular the block is nonempty.

Now insert the same physical centered Weyl aperture \(P_R\) before and after every central block step in every twisted product, before extracting the Fourier mark. The exact integer relift just proved makes its residue representable inside this aperture, so the projector removes no terms for the selected coefficient. For N sufficiently large \(\sqrt2(7R+J_0)<N\) because \(\tau=10^{-80}\) is fixed. Thus inside this block the actual finite projected kick-cut transfer has no modular aliases and is precisely the ordinary zero-deck compressed lattice transfer with the translated Fourier phases. The dyadic block weight proof of the cited source §4 gives weighted non-scalar \(\ell^2\) norm at most 1/8, uniformly over all twist phases and steps, undoing the weight only at the two block endpoints at cost \((8R)^8\). All remaining truncated physical factors have norm at most \(1+\delta\); the final mark is unitary and need not preserve the scalar subspace. Before that mark, the scalar and nonscalar sectors are exact invariant blocks. The scalar contribution after the mark is exactly \(\mathbf1_{l=k}\) in each twist (centered reps), and the nonscalar trace with mark is bounded in sup norm by \(N^2(8R)^8 8^{-H}(1+\delta)^m\). Normalized Fourier extraction of the scalar gives \(\mathbf1_{l=k}\mathbf1_{r\in\Gamma_m}\), with \(\Gamma_m=(B^m-I)^T\mathbb Z^2\). For the stated aperture only r=0 can lie in \(\Gamma_m\): the eigencomponents of a nonzero integer v of the quadratic-irrational eigenframe have product bounded below in absolute value by a fixed positive constant (an integer nonsquare norm, up to fixed factors). Thus \(|(B^{mT}-I)v|\ge c\lambda^{m/2}\) by the product of its expanded and contracted components, and \(N^{-K}<c\) for all sufficiently large N. This also checks the true finite-grid annihilator instead of implicitly treating the twists as continuous Haar.

As \(R<N\), the dimension and weight cost is \(O(N^{10})\) and \(H\log8\ge [2(K-1)\log8/\log\lambda]\log N-O(1)\). Choose for example \(K=D+30\); the combined true cutoff and projected trace errors are \(O_D(N^{-D-2})\) per entry, and row/column Schur gives (4) for the entire \(N^2\)-dimensional Gram. All marks and the final clock are retained exactly.

A fixed finite family of scalar twist Fourier modes in this aperture, with bounded coefficient Wiener norm, may be summed against (4). One cannot multiply by the exponentially many frequencies of a fine normalized sampling kernel using merely (4); such a kernel has relative normalization cost \(D_m/\operatorname{poly}(N)\) at the balanced-grid scale. Nor is a single exceptional twist excluded by the absolute matrix bound. This theorem is about uniform native marked cross Fourier cancellation, and does not infer a fixed zero-twist plateau.


## 5. Common-aperture local matrix covariance (no exponential summation loss)

Choose the central block T in §4 using the maximum of \(|b|_*\) over **all** \(r\) with \(|r|\le R_{\rm F}:=\lambda^{m/2}N^{-K}\) and all centered l,k. Then the same fixed physical aperture, at the same dates and with the same cutoff, retains every selected coefficient in this entire Fourier window. For each l,k denote the projected marked physical trace as a function of the twist by \(F_{lk}(\xi)\). The normalized Fourier extraction of this one function agrees exactly with that of the cut native marked trace for every \(r\) in the window. Uniformly in the twist,
\[
 |F_{lk}(\xi)-\mathbf1_{l=k}|\le N^2(8R)^8\,8^{-H}(1+\delta)^m .
\]
This is the same projected-product estimate already established in §4, now with one common H. The true cut-dependent physical trace differs from the native uncut trace in sup by \(N^2m\delta(1+\delta)^m\), also uniformly for all l,k. Thus for any scalar kernel \(\mathcal K\) on the finite twist group whose Fourier expansion has support in this window, the normalized convolution of the original marked matrix with \(\mathcal K\) differs from convolution of this single projected matrix by at most \(C_D N^{-D}\|\mathcal K\|_{1,\mathrm{av}}\) in operator norm, after the same \(N^2\) Schur factor and margin used above. This conclusion uses exact Fourier identity of the common aperture, not summation of separate pointwise Fourier errors.

In particular take the two-dimensional positive product Fejér kernel
\[
 \mathcal K_R(\xi)=F_q(\xi_1)F_q(\xi_2),\qquad
 F_q(t)=q^{-1}\left|\sum_{j=0}^{q-1}e(jt)\right|^2,\quad
 q=\lfloor R_{\rm F}/4\rfloor .
\]
Its frequencies lie strictly inside the window. By the shortest annihilator estimate of §4, every translate has exact normalized integral one on the finite group. Its nonnegativity gives exact normalized \(L^1\) norm one for every translate. Then for every center \(\xi_0\in\mathbb T^2\),
\[
 \left\|D_m^{-1}\sum_{\xi\in{\rm Fix}B^m}\mathcal K_R(\xi-\xi_0)
      \,v(\xi)v(\xi)^*-I\right\|_{\rm op}
    \le C_D N^{-D},\quad
      v_l(\xi)=\operatorname{Tr}(V_l^\xi U_{\xi,m}).             \tag{5}
\]
Indeed convolving the projected sup estimate costs just one, and even the true cutoff error is estimated before the convolution, with normalized \(L^1\) one. This is genuine local relative matrix covariance on near-balanced neighborhoods of radius \(N^K\lambda^{-m/2}\). Since \(\|v(\xi)\|^2=N^2\) by complete fibre Weyl orthogonality, the normalized covariance has trace \(N^2\), correctly matching identity. A point mass has rank one; positivity of (5) for large N implies at least \(N^2\) effective marked vectors to span the matrix space. For an individual grid point \(\xi_0\), the elementary estimate from positivity and the kernel peak \(q^2\) is \(|v_l(\xi_0)|^2\le (1+o(1)) D_m/q^2=O(N^{2K})\), not an improvement on the native scalar \(N^2\) cap at this K. The theorem cannot be read as relative sampling at the size of just one grid point. No exponentially large coefficient sum is used.

## 6. Actual polynomially bounded complete tight holonomy frame at the distinguished twist

Combine (5) with the exact dual Bloch holonomies of native_dual_bloch_holonomy_cross_spectral_multiplicity.md §§1–2. The following is uniform for odd N sufficiently large, \(N\le m\le2N\), and any prescribed D>0: there is a finite set \(\mathcal L_{N,m}\subset\mathbb Z^2\), contained in \(|l|\le C_D N^{K+D+10}\), and positive weights \(p_l\) summing to one, such that for the **literal actual** homoclinic matrices \(W_l(0)\) on the fixed zero-twist fibre, the complete Weyl coordinate vectors \(w_l=(\operatorname{Tr}(V_a^0 W_l(0)))_{a\in\mathcal R_N}\) satisfy
\[
                 \left\|\sum_{l\in\mathcal L_{N,m}}p_l w_lw_l^*-I\right\|_{\rm op}
                     \le C_D N^{-D}.                         \tag{6}
\]
Thus the full finite-dimensional holonomy span has an explicit polynomial-size well-conditioned weighted library at the distinguished physical twist, not only an existence statement or unknown fixed-N condition number. The weights may depend on N,m (they are explicit finite Fejér weights), and the unitary loop matrices depend on the actual native map. This does not estimate the trace of one untreated loop or the unmarked return.

**Exact local tail control.** The finite twist lattice has uniform point separation \(\ge c\lambda^{-m/2}\) in the flat torus. Indeed a nonzero torus displacement can be lifted to \(\xi\in[-1/2,1/2)^2\) with \((B^m-I)\xi=n\in\mathbb Z^2\setminus\{0\}\). The two eigencomponents of n have absolute product bounded below by a fixed positive constant by their quadratic integer norm. Hence the product of the two eigencomponents of \(\xi\) has magnitude at least \(c\lambda^{-m}\), and its norm is at least \(c'\lambda^{-m/2}\). This applies to differences of distinct grid points as well. Partition the torus into coordinate bins of width \(1/q\) about zero (with harmless partial edge bins). By packing, each square contains at most \(C D_m/q^2\) grid points, since \(q\ll\lambda^{m/2}\), \(D_m\asymp\lambda^m\). On coordinate bins i,j counted by their signed distance in bin units from zero the Fejér bound is
\[
 \mathcal K_R(\xi)\le C q^2(1+i^2)^{-1}(1+j^2)^{-1}.
\]
Consequently the normalized mass of the kernel outside \(\|\xi\|_\infty\le L/q\) is \(O(1/L)\), by summing the two convergent reciprocal-square tails. Choose \(L=N^{D+10}\) (for large N this is smaller than q). Since every \(v(\xi)v(\xi)^*\) has norm \(N^2\), removing this tail changes the covariance in (5) by \(O(N^2/L)\). Renormalizing the retained weights, which have total mass \(1-O(1/L)\), preserves the \(O(N^{-D})\) covariance estimate. Zero weights can be removed. The retained twists are all exponentially close to 0 and have unique small real chart representatives \(\xi\). This discrete packing proof does not assume a product grid.

**Exact centered return conjugation, not just scalar trace comparison.** Let \(j=\lfloor m/2\rfloor\), set \(u_m=B^{-j}\xi\) as a real vector, and \(l=-(B^m-I)u_m\in\mathbb Z^2\). Integrality follows since \((B^m-I)\xi\) is integer and \(B^{-j}\) is integral. The map from the chosen representatives to l is injective, and
\[
 |l|\le C\lambda^{m/2}|\xi|\le C_D N^{K+D+10}.
\]
The shifted middle twist is \(u_m\bmod1\); j forward steps take it to \(\xi\). Use the exact seam notation of the dual Bloch holonomy proof, now at unshifted twist 0: \(P=V_0^j\) is the j-step unshifted operator, \(P'\) the j-step shifted operator from \(u_m\bmod1\) to \(\xi\), \(Q,Q'\) the remaining products, and the common physical middle Weyl is \(I=T_{B^ju_m}=T_\xi\). The finite stable and unstable comparison maps are \(S_m=P'^*IP\), \(U_m=Q'IQ^*\). The proof's exact product identity gives
\[
 S_m^*(Q'P')S_m=W_{l,m}(0)(QP),\qquad W_{l,m}=S_m^*U_m .
\]
Because the actual cyclically shifted return at \(\xi\) is \(P'(Q'P')P'^*\), this is equivalently
\[
    T_\xi^*U_{\xi,m}T_\xi=P W_{l,m}(0)\,U_{0,m}\,P^* .          \tag{7}
\]
All scalar phases are controlled by the same exact fractional Weyl seam in that proof; in particular (7) is an operator identity on the physical fixed fibre. The norm comparison before its displayed trace bound (6) gives
\[
 \|W_{l,m}(0)-W_l(0)\|\le C(\tau |l|+|l|^2/N)\lambda^{-m/2}.
\]
The right side is exponentially small uniformly on our polynomial library (broader fixed constants suffice). There is no replacement of long powers of the native operator by a classical propagation.

In the small real chart the global Weyl frame conjugated by \(T_\xi\) differs from \(V_a^0\) only by scalar phases \(e(a\cdot z)\) with \(|z|=|\xi|/N\), so the uniform difference of these phases from one is \(O(|\xi|)\) for centered a. This follows directly from the fractional Weyl product; the opposite global sign is irrelevant to the estimate. For an operator difference of norm \(\varepsilon\), its full unnormalized Weyl trace-coordinate difference has Euclidean norm at most \(N\varepsilon\) by the normalized HS Parseval identity. All unitary trace-coordinate vectors have norm N, so replacing (7) by its W_l limit and these local phases by one costs at most \(C N^2(\varepsilon+|\xi|)\) per rank-one Gram in operator norm. This is exponentially small uniformly on the retained cell. Hence (5) after tail removal gives the tight frame bound for the trace-coordinate vectors of \(P W_l(0)U_{0,m}P^*\). The fixed operator map \(X\mapsto P X U_{0,m}P^*\) is unitary in the HS metric, independent of l; its induced coordinate change is unitary. Conjugating the covariance by that fixed unitary removes P and \(U_{0,m}\), proving (6).

The polynomial library has at most \(O_D(N^{2(K+D+10)})\) indices, and the weights have the explicit form \(p_l=\mathcal K_R(\xi_l)/(D_m p_{\rm ret})\), where \(p_{\rm ret}\) is the retained total normalized mass. In particular every N-dependent matrix has the correct average squared linear readout against this actual library, with relative \(O(N^{-D})\) error. This establishes a controlled polynomial family of holonomy loops and uniform matrix sampling at a near-balanced *smoothed* scale. An individual untreated zero twist can still be exceptional; neither the local frame nor (6) bounds its scalar trace at order one. A further step would have to control its position among these actual loops beyond their average tightness.

## 7. Logarithmic reference clocks already suffice for the complete local holonomy frame


The construction of the actual polynomial tight frame in §6 does not require a Heisenberg reference clock, only a sufficiently large **logarithmic** reference clock. More precisely for any D>0 choose the same \(K=D+30\) as in §4, increased by a fixed amount if a stricter intermediate error is desired, and let \(P=D+10\). Fix a real constant \(M>2K+2P+D+5\). For the even reference clock
\[
                         m_0=2\lceil M\log_\lambda N\rceil ,
\]
all conclusions of §§4–6 hold at that clock with the same prescribed inverse-power accuracy, in particular an actual polynomial-size tight library of \(W_l(0)\) with \(|l|\le C_D N^{K+P}\). This shortens the reference clock in the controlled local sampling construction from order N to order log N, without an independence claim for successive blocks.

Indeed inspect the single-impulse Green estimate and common aperture proof: the lower bound \(H\ge2(K-1)\log N/\log\lambda-O(1)\) only needs \(R_{\rm F}=\lambda^{m/2}N^{-K}\ge1\) and the common maximum \(|b|_*\le C N(1+R_{\rm F})\); it does not need \(m\ge N\). The true cutoff error remains \(N^2m\delta(1+\delta)^m\) and is smaller at \(m_0\le2N\) for large N. Thus the Fourier coefficient and single common projected-sup estimates prove (4),(5) unchanged. The Fejér degree \(q=\lfloor R_{\rm F}/4\rfloor\) is now comparable to \(N^{M-K}\); in particular \(q\gg N^P\), while the dual finite grid packing and exact annihilator separation still scale as \(\lambda^{m_0/2}\asymp N^M\). The discarded normalized tail outside \(\|\xi\|_\infty\le N^P/q\) remains \(O(N^{-P})\), which costs at most \(O(N^{2-P})\) in the full rank-one Gram. On retained local twists the chart displacement is \(O_D(N^{K+P-M})\) and the centered l-index bound is \(O_D(N^{K+P})\), exactly as before. The true finite dual seam operator error is now bounded by
\[
 C(\tau |l|+|l|^2/N)\lambda^{-m_0/2}
      \le C_D (N^{K+P}+N^{2K+2P-1})N^{-M}.
\]
Multiplying by the \(N^2\) HS Gram cost, and including the chart displacement \(N^2|\xi|\), leaves \(O_D(N^{-D})\) by the chosen strict inequality for M. The exact operator identity (7), finite weights and coordinate unitarity are unchanged. Hence the same all-matrix frame conclusion (6) holds with this logarithmic reference period. All these estimates use actual finite fibre returns and actual infinite holonomies; they do not assert a higher tensor gap, nor that consecutive short reference blocks are independent in the original return.

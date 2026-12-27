# Signed removal of all cyclic finite-grid shadow tracks in the actual pinned winding return

**Review draft, 27 December 2026.** This is a new implication of the unchanged physical compression estimate (8) of [TRACE-1613 at the reviewed PR head](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md), together with the [existing exact winding and total-jump calculus on main](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_logarithmic_blank_winding_suppression_2026-12-04.md), §§1–2 and 5. It uses the moving-aperture norm bound, not just the conditional-energy conclusion of TRACE-1613. The physical conditional-energy trace there is not identified with a pinned winding coefficient. No assumption from PR 508 is used in Theorems 1 and 2 below. The final optional corollary has additional explicit dependencies.

## 1. Statement

Let \(N=41^n\to\infty\), \(\tau=10^{-80}\), \(5N/4\le m\le7N/4\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(L=S^{-1}\), \(A=S^t\), and \(J(q,p)=(p,-q)\), so \(AJ=JL\). Put \(D_m=\operatorname{Fix}_{\mathbb T^2} L^m\) and \(X_N=(N^{-1}\mathbb Z/\mathbb Z)^2\). Write \(e(t)=\exp(2\pi i t)\), use the torus maximum distance, and take \(\rho=1/100\). Denote by \(T_N=\lceil C_*(\log(2N))^3(1+\log\log(3N))^3\rceil\) any upper block length for which (8) of TRACE-1613 holds (enlarging the constant only improves the bound); finitely many initial dimensions are irrelevant. For each fixed \(D>0\), take
\[
  M_D=100(D+20),\qquad H=H_{N,D}=\lceil 20(M_D+2)T_N\log(2N)\rceil .
\]
Thus \(H=o(m)\). Select an actual winding direction whenever its bare orbit shadows a nonzero congruence orbit throughout *some* cyclic interval of \(H\) edges:
\[
 {\cal S}_{N,m}=\{a\in D_m:\exists j\in\mathbb Z/m,\ b\in X_N\setminus\{0\}
 \quad d_\infty(L^{j+s}a,L^s b)\le\rho\quad(0\le s\le H)\}.
 \tag{1}
\]
A reference \(b\) need **not** close at \(m\).

For every original compatible characteristic let \(T_{k,\chi}=\operatorname{Tr}(W_k^{(\xi)}U_{\xi,m})\) be its exact one-body return with the integer Weyl mark; at \(k=0,\chi=1\) this is the literal unmarked \(\operatorname{Tr}(U_N^m)\). Use exact finite Fourier coefficients
\[
 F_k(\chi)=|T_{k,\chi}|^2,\qquad
 A_\beta(k,a)=\operatorname{mean}_{\chi\in\widehat D_m}F_k(\chi)\overline{\chi(a)} .
\]
The complete Weyl-coordinate fields and compatible convention are those of [TRACE-1254](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_marked_weyl_cross_gram_all_bloch.md). At \(k=0\) the established full winding identity is \(A_\beta(0,a)=\sum_z\beta_{z+a}\overline{\beta_z}\), choosing the winding convention above. An overall inversion of \(a\) does not affect (1).

**Theorem 1 (complete selected signed subtotal).** Uniformly in the stated corridor, \(k\pmod N\), and \(\chi_0\in\widehat D_m\),
\[
 \left|\sum_{a\in{\cal S}_{N,m}}A_\beta(k,a)\chi_0(a)\right|=O_D(N^{-D}).
 \tag{2}
\]
This is the once-counted *signed* union. In particular (2) at the pin removes this contribution from the actual full rooted squared trace, with all repetitions and genuine phases. No independence, average over the observed characteristic, or removal of only a primitive submatrix is involved. The earlier main winding note already bounds each individual unmarked nonzero coefficient more sharply, by \(Ce^{-c_\tau m/\log(2N)}\). That estimate cannot be multiplied by this exponential-size library; the new assertion is the once-counted signed sum. It does not bound \(\sum_{\cal S}|A_\beta|\), the whole complement, or the value of the canonical variance. The label zero cannot satisfy (1) at large \(N\), by the overlap estimate below.

## 2. Cylinder geometry and polynomial Fourier cost

Set \(x_s=\operatorname{center}(L^{j+s}a-L^s b)\). Within a successful cylinder, \(\|x_s\|_\infty\le\rho\), and \(x_{s+1}-Lx_s\) is an integer vector of norm at most \(8\rho<1\). Hence \(x_s=L^s x_0\) in \(\mathbb R^2\) throughout. Conversely, in the centered chart
\[
 \text{success} \iff \|x_0\|_\infty\le\rho,\quad\|L^H x_0\|_\infty\le\rho
 \quad\text{(second test on the unwrapped real vector)}.
\]
Indeed \(L^s=\alpha_{s,H}I+\beta_{s,H}L^H\), with coefficients
\(\sinh((H-s)\log\lambda)/\sinh(H\log\lambda)\) and \(\sinh(s\log\lambda)/\sinh(H\log\lambda)\), both nonnegative of sum at most one; \(\lambda=3+2\sqrt2\). Stable propagation from the left and unstable propagation from the right also give
\(\|x_s\|_\infty\le C\rho(\lambda^{-s}+\lambda^{-(H-s)})\).
After trimming a fixed \(d_\tau\) at each end the discrepancy is at most \(\tau\); at the midpoint it is \(O(\lambda^{-H/2})\).

An entrance at \((j,b)\) is success as above **and** failure of closeness at \(j-1\) for the backwards extension \(L^{-1}b\). Its indicator has Wiener norm \(O(m^{10})\) uniformly. Here the Wiener norm of a finite group function is the sum of absolute values of its normalized Fourier coefficients. To verify the bound, take the auxiliary ambient finite grid of denominator \(M=N|\det(L^m-I)|\), containing both \(a\) and \(b\), with \(\log M=O(m)\). In the centered square the first two coordinate interval tests cost \(O(\log^2(2M))\). Each unwrapped final row \(r\) of \(L^H\) can be tested on a cycle of size \(P=1+\lceil4M(1+\|r\|_1)\rceil\), so \(\log P=O(m+H)=O(m)\); its physical interval has Fourier absolute sum \(O(\log(2P))\). Pulling each fractional character of the row back to the centered two-coordinate \(M\)-grid costs \(O(\log^2(2M))\) by the elementary geometric-series bound, as in §5 of the winding source. The two row tests thus cost \(O(m^6)\); the entire cylinder costs \(O(m^8)\). The preceding translated torus-square test costs \(O(m^2)\), since \(L^{-1}\) is an integral torus automorphism. Translation by \(b\) occurred on the ambient grid where it is lawful. Restricting to \(D_m\) only coalesces frequencies, and \(L^j\) permutes that group. Complements and all boundary ties in closed as well as half-open intervals obey the same bounds.

If two nonzero templates shadow the same \(a\) on an overlap of \(u\) consecutive dates, their difference has size at most \(2\rho\) there. Because \(8(2\rho)<1\), the same no-wrap and two-ended estimates apply with \(2\rho\). For \(u\ge u_N=C_0\lceil\log(2N)\rceil\) with \(C_0\) sufficiently large, their midpoint distance is \(<1/N\), hence the two congruence points coincide there, and their full lifted-in-time template orbits are identical by invertibility. It follows that compatible *distinct entrances* have start times cyclically spaced by at least \(H-u_N\): for a nearer later start the templates agree, contradicting its preceding failure. Coincident start dates with distinct references are impossible by the same test. Thus a nonempty \(q\)-fold intersection satisfies \(q\le m/(H-u_N)\) for \(q\ge2\), and the bound is harmless also at \(q=1\). Remove \(u_N+d_\tau+3\) sites at each end of every successful interval; the retained interiors are pairwise disjoint on the circle. From each choose a contiguous ordinary interval of at least \(H/3\) edges avoiding the physical terminal cut (discard its incident edge as well if necessary). Indeed there can be at most one split into two intervals at that cut, and \(u_N+d_\tau=o(H)\). The choices may be made from the prescribed starts alone, not from individual \(a\)'s.

If a success is never preceded by a failed date upon extending its reference backwards, closeness holds on the entire negative orbit. The pair lies on a finite periodic orbit (the reference need not initially have period \(m\)), so closeness holds for all integer dates, and hyperbolic expansivity forces \(a\) to be the exact same congruence orbit at the original date. Thus the no-entrance exceptions are contained in \(D_m\cap (X_N\setminus0)\). Conversely a success on such an exact orbit cannot arise from another template, by the midpoint uniqueness test; its own template has no entrance. The exceptional set is disjoint from the entrance union. There are at most \(N^2\) such directions.

## 3. Correct finite Fourier coefficient and common hard apertures

Fix a nonempty intersection of \(q\) entrances, with all references specified. Before projecting any Fourier coefficient cut the **total raw kick jump per date** in the real twisted End product at
\[
 J_q=\left\lceil 240\tau N+10M_D(q+1)\log(2N)\right\rceil,\quad
 R_q=2(J_q+4),\quad
 \delta_q=\exp(12\tau N-J_q/10)
 \le e^{-12\tau N}(2N)^{-M_D(q+1)} .
 \tag{3}
\]
The two-sided absolute exponential moment is the established midpoint bound (§2 of the winding source); all uncut steps have norm one and cut steps norm at most \(1+\delta_q\). The complete finite trace truncation error in sup norm on the **whole** character group is at most \(N^2m\delta_q(1+\delta_q)^m\), including the closing Weyls. From the intersection spacing and (1), \(q\log(2N)/N=O_D(1/T_N)\to0\), so uniformly \(J_q\le 241\tau N\) for sufficiently large \(N\). The necessary onset can be extraordinarily large. This is the reason for using a polylogarithmic shadow length of order \(T_N\log N\).

Write the centered lift \(a_t\) of \(L^ta\), \(n_t=a_{t+1}-La_t\), \(d_t(a)=\operatorname{round}(NJa_t)\), and let \(a_0\) denote its chosen real initial lift. Each cut Fourier monomial contributing to \(A_\beta(k,a)\) lifts **uniquely** to
\[
 w_{t+1}=A w_t+v_t,\qquad w_m-w_0=N\kappa,\qquad
 \kappa=J(L^m-I)a_0,\qquad |v_t|_*\le J_q ,
\]
where \(|x|_*=\max(|x_1|,|x_2|/\sqrt2)\). This is the full-character orthogonality calculation of §1 of the winding source: \(b_0=(\sum_t A^{m-1-t}v_t+(A^m-I)w_0)/N\) equals \(\kappa\) modulo \((A^m-I)\mathbb Z^2\); the lift is changed by the unique \(N\mathbb Z^2\) vector enforcing the equality, since \(A^m-I\) is nonsingular over \(\mathbb R\). More explicitly, with \(Y=Nz\in\operatorname{Fix}S^m\) and \(k_{\rm ret}=(S^m-I)Y\in\mathbb Z^2\), the twist-dependent closing Weyl contributes \(e(k_{\rm ret}\cdot w_0/N)\), while the internal jumps contribute \(e((\sum_t A^{m-1-t}v_t)\cdot z)\); together these are \(e(N b_0\cdot z)\). The supplementary observable index \(k_{\rm mark}=k\) is distinct from \(k_{\rm ret}\). For physical \(k\ne0\) transport its integer guiding Weyl to the translated characteristic chart. It changes by a scalar that cancels on End; its adjoint is an additional diagonal unimodular factor at the original terminal, independent of the twist in that chart. It changes no jump, Fourier constraint or finite representative sign.

To avoid moving the original terminal, set
\(c_t=NJ(a_t-L^ta_0)-d_t(a)\in\mathbb Z^2\) and \(\ell_t=w_t+c_t\).
Then \(c_t\equiv-d_t(a)\pmod N\), \(c_m-c_0=-N\kappa\), and
\[
 \ell_m=\ell_0,\qquad
 \ell_{t+1}=A\ell_t+v_t+E_{t+1}-AE_t,\qquad
 E_t=NJa_t-d_t(a).
\]
Here \(|E_{t+1}-AE_t|_*<4\); the stable-forward/unstable-backward geometric series for this periodic linear recurrence gives \(|\ell_t|_*\le(\lambda+1)(J_q+4)/(\lambda-1)<R_q\). In particular the *physical* finite Weyl label is congruent to \(d_t(a)+\ell_t\), not to \(\ell_t\) itself. The original modular endpoint sign is unchanged in the finite product.

For one retained interval let \(b_t\) denote the given reference at actual date \(t\), and \(r_t=NJb_t\pmod N\); then \(r_{t+1}=Ar_t\). The selected \(a\)'s satisfy \(d_\infty(L^t a,b_t)\le\tau\) at every retained site. Their labels therefore all lie in the same genuine finite hard aperture \(r_t+G\) used by TRACE-1613,
\[
 G=\{h\in\mathbb Z^2:\max(|h_1-h_2/\sqrt2|,|h_1+h_2/\sqrt2|)\le2048\tau N\}.
\]
Indeed its norm is at most \(2|\cdot|_*\); hence a representative of the label minus \(r_t\) has this norm at most \(2R_q+2N\tau+2<2048\tau N\). Insert the actual finite coordinate projections \(P_{r_t}\) at all retained sites of all \(q\) intervals, identically in every twist. They remove **no** monomial belonging to any selected Fourier coefficient after the common cutoff, and add none. There is no multiplication of a per-direction error by \(|D_m|\). No assertion that the full cut trace is approximately its projected trace is used.

## 4. Why the actual pinned contraction, not a surrogate, controls the twist

The finite untwisted-chart step at date \(t\), in the physical propagation order, multiplies a term of total raw innovation \(v_t\) by \(e(v_t\cdot s_t)\), with \(s_t=S^{m-1-t}z\) for the genuine full characteristic \(z\); thus \(s_{t-1}=Ss_t\). In one retained moving aperture use the same finite pinned Weyl basis, labeling its coordinates by \(r_t+p,\ p\in G\) modulo \(N\); fix integer representatives of \(r_t\). For endpoints \(r_t+p,r_{t+1}+p'\), the cut innovation must equal
\[
 v_t=p'-Ap \quad\text{as an integer, not just modulo } N .
\]
The congruence holds since the centers track exactly, and the difference has infinity norm \(<N\) by the fixed aperture \(2048\tau N\), the fixed norm of \(A\), and (3). Thus *all* terms of this entry have the same twist multiplier. The finite alias signs of the ordinary Weyls are identical in the twisted and pinned chart, and were never deleted. Consequently the twisted cut matrix entry equals
\[
 e(p'\cdot s_t)\;K^{\rm cut,pin}_t(p',p)\; e(-p\cdot s_{t-1}).
 \tag{4}
\]
The diagonal endpoint unitaries telescope throughout the compressed contiguous block. This is exact only on the indicated aperture and after net-jump truncation; it is not a global identification of a fractional-twist step with a pinned step. The remaining matrix is precisely a compression of the fixed \(Q=\operatorname{Ad} U_N\) from TRACE-1613, not an operator obtained by translating the physical potential, and its center stays nonzero at every date. No holonomy anchor has been independently translated, randomized or replaced.

By TRACE-1613 (8), the corresponding length-\(h\) **uncut** pinned compression has norm at most \(2^{-\lfloor h/T_N\rfloor}\). The norm of its difference from its cut compression is at most \(h\delta_q(1+\delta_q)^h\). For the chosen disjoint blocks \(h\ge H/3\), (1),(3) imply that the norm per block is at most \(2(2N)^{-M_D}\) for all large \(N\), uniformly in \(q\). In the product for the projected scalar trace everything outside these blocks, including the original Weyl terminal, has norm at most \(1+\delta_q\) per step (the terminal has norm one). Taking the ordinary End trace gives
\[
 \|F_{\mathrm{proj},q}\|_\infty
 \le N^2(1+\delta_q)^m [2(2N)^{-M_D}]^q .
 \tag{5}
\]
There is no scalar subtraction hidden in (5): the moving-compression theorem is for the *entire* one-copy space at nonzero congruence center, including when some of its individual apertures contain the identity coordinate.

## 5. Signed inclusion–exclusion with the growing cutoff cost

For any mask \(M\) on \(D_m\) and function \(G\) on its character group, the shifted Fourier pairing satisfies
\[
 \left|\sum_a M(a)\widehat G(a)\chi_0(a)\right|
 \le \|M\|_{\mathcal A(D_m)}\|G\|_\infty
\]
by Fourier inversion and the triangle inequality *after* convolution. For a prescribed \(q\)-intersection, take \(M\) to be the product of entrance indicators. Its norm is \(\le(Cm^{10})^q\le N^{11q}\) eventually. The cut and projected cut traces have identical Fourier coefficients on \(\operatorname{supp}M\), by §3; hence the intersection contribution is at most
\[
 N^{11q}\Big\{ N^2(1+\delta_q)^m[2(2N)^{-M_D}]^q+
                         N^2m\delta_q(1+\delta_q)^m\Big\}.
 \tag{6}
\]
There are at most \((mN^2)^q\le N^{4q}\) possible choices of starts and templates, overcounting harmlessly. Infeasible intersections are exactly empty. The geometric series of (6) after these factors is \(O_D(N^{-D})\); this includes the cutoff error, whose \(q\)-dependent decay in (3) is essential. Finite ordinary inclusion–exclusion therefore proves the uniform claim on the once-counted entrance union regardless of how many compatible events one direction has. The at most \(N^2\) remaining fully shadowed exact congruence directions are individually \(O(N^{-D-3})\) by the same single-block comparison with \(q=1\) (for just one Fourier coefficient, no mask norm is needed). This proves (2). In the canonically weighted sum the error from this chosen signed library is \(O_D(N^{-D-1})\) with bounded tent weights; if desired \(D\) may be increased.

## 6. Exponentially many actual dense directions lie in the selector

**Theorem 2.** On canonical \(m\)'s divisible by 5, (1) contains \(\exp(c m)\) distinct \(a\)'s whose longest cyclic bare *zero-digit* run is bounded by an absolute constant, uniformly as \(N\to\infty\). This is a count showing genuine scope; it is **not** a claim that the signed contribution of the constructed subfamily can be removed separately.

Indeed \(b=(1/41,0)\in X_N\) has orbit period dividing 5 since \(L^5=I\bmod41\), and \(d_\infty(L^t b,0)\ge1/41\). Fix a sufficiently large integer \(R\) independent of \(N\). Choose \(R\)-separated dates in \([H+2R,m-2R]\) spaced by \(R\), keeping their cyclic translates \(R\)-separated. Assign independent bits \(f_s\in\{0,1\}\) there, zero elsewhere, extending \(m\)-periodically. With \(v=(1,0)\), and the real stable/unstable projections \(P_s,P_u\) of \(L\), put
\[
 y_t=\sum_{j<t} L^{t-1-j}P_s v\,f_j-
          \sum_{j\ge t} L^{t-1-j}P_u v\,f_j .
\]
Both series converge; \(y_{t+1}=Ly_t+f_t v\) and \(y\) is \(m\)-periodic. Thus \(a=b+y_0\bmod\mathbb Z^2\) belongs to \(D_m\); \(L^t a=L^t b+y_t\) on the torus. By fixed geometric tails, at any site of circular distance \(d\) from all candidate pulse dates, \(\|y_t\|_\infty\le C\lambda^{-d+1}\). Thus every bit pattern shadows \(b\) through \(0,\ldots,H\) for \(R\) large. Every interval of \(2R\) sites contains a site at least \(R/3-O(1)\) from all candidate pulses (the candidate centers are \(R\)-separated); there \(d_\infty(L^t a,0)\ge1/82\). A zero digit run has centered bare lifts propagating by \(L\) without wraps, with both endpoints in the centered unit square. Two-ended hyperbolicity forces every site a fixed \(r_0\) from both ends of that run to have norm \(<1/100\). Hence no run can exceed \(2R+2r_0+O(1)\). Distinct bit patterns differ at a candidate \(s\); at \(s+1\) their state difference is \(\pm P_s v + O(\lambda^{-R+1})\), where \(P_s v=(1/2,1/(2\sqrt2))\) is a fixed distance from the lattice. (The contributions of periodic copies of the distinguished pulse are included in the tail.) Thus the patterns give distinct actual directions. Their number is \(2^{\lfloor(m-H-O(R))/R\rfloor}=\exp(\Omega(m))\).

## 7. Optional branch-dependent central physical near-mask corollary

The following is conditional on independently accepting the higher-corrected comparison and terminal-local marked estimates of [PR 508 at 7949032](https://github.com/ChurilovMaksim/BGS/tree/79490327f8314b3eb9a7bea78bb1030dbd0504b2), specifically TRACE-1539,1543,1546, together with the TRACE-1531 near mask. It is not a premise or registry dependency of either primary theorem above. Use exactly the notation and the normalized physical \(k\)-mean of TRACE-1546. For the set (1), the analogues of its (7)–(9) hold:
\[
 N^{-2}\sum_{k\bmod N}\sum_{a\in{\cal S}}\lvert A_q^\sharp(k,a)\rvert^2
       \le C(N^{-1/2}|q|)^2+C N^{-2}+O_D(N^{-D})\quad(N^{-1/2}|q|\le1),
\]
where the displayed joint sum means all \(k\) and only \(a\in{\cal S}\), and the signed Gaussian-smoothed **central** four-distinct subtotal on those charges is \(o(1)\). Here the threshold coefficient in \(H\) can be further increased for the fixed local word exponents.

For completeness: individual prescribed cylinders have a common projected twist function whose Fourier coefficients on the cylinder equal the cut coefficients. The sum of their squared moduli on that cylinder is bounded by the *full* squared Fourier norm of the projected function, hence its sup norm squared, with no Wiener multiplier. Use the genuine terminal-local expansion of TRACE-1543 off its \(O(\log N)\) guard; every selected successful block has a disjoint-from-the-terminal contiguous subinterval of length at least \(H/3\) after trimming, and (4)–(5) apply there. The common raw cutoff for each retained local word may be taken as \(240\tau N+C_D\log^2(2N)\): the weighted absolute jump sum from all partial true kicks on both legs at a single date has exponential coefficient at most \(2\cdot2e^{0.9}<10\) multiplying \(\tau N\), by the actual Fourier support, Fourier norm \(<2\), and total kick time \(\tau\) on each leg. The \(O_D(\log N)\) finite Weyl insertions per such date cost \(\exp(O_D(\log N))\) in the weighted sum. This cutoff also covers the ordinary \(12\tau N\) bound. All discarded whole-function errors and the \(O(N^{-1/2}|q|)\) scalar/mark terms are charged once on the full-group squared norm as in TRACE-1543/1546; they are not paid once per each of the \(mN^2\) positive-union certificates. The remaining projected per-certificate sup norm is arbitrarily polynomially small after paying the local coefficient factors. Positivity, not signed monotonicity, permits summing over the \(mN^2\) certificates.

For collision removal, let \(P_z\) be the actual positive inverse determinant weight in the ordinary root label and let \(H_{\rm cl}\) denote structural conjugacy from bare to physical coordinates. At each successful midpoint date \(i\), a paired label \(z+a\) is then physical-distance at most \(r=C\lambda^{-\gamma H/2}\) from \(H_{\rm cl}(L^i z+L^i a_*)\), where \(a_*\) is the corresponding reference continued to the common global origin and \(\gamma>0\) is a Hölder exponent for \(H_{\rm cl}\). Condition on \(z\). The cited uniform physical weighted small-ball bound is \(C(r^2+e^{-cm}/r)\) at this arbitrary center; the permutation \(L^i\) leaves the ordinary weights invariant. Sum positively over at most \(mN^2\) midpoint references. The result is \(o(1)\) since \(H\gg\log N\), \(H=o(m)\); the two same-sign collision sums obey the same bound by Cauchy–Schwarz and translation of \(z\) separately at each fixed \(a\). The actual Fourier absolutely summable Gaussian/Gevrey tail analysis and \(\epsilon|q|=o(1)\) low-mark estimate of TRACE-1546 conclude the stated central physical deletion. This does not control generic noncentral bare classes or all unshadowed dense directions, and does not prove bounded canonical \(V_N\), its proposed \(8/3\) limit, or any all-order universality.

## 8. Exact signed deletion *inside* the no-long-zero-blank complement (direct, main + TRACE-1613)

For some fixed sufficiently large \(C_D'\), let \({\cal B}_0\) be the actual union of nonzero winding directions with a cyclic centered *zero-wrap-digit* run of length \(B_0=\lceil C_D'\log(2N)\rceil\). Then (2) also holds when \({\cal S}_{N,m}\) is replaced by \({\cal S}_{N,m}\setminus{\cal B}_0\). This is a separate signed theorem, not an inference from inclusion. The exponential bit library of §6 is in this difference at sufficiently large \(N\).

Indeed expand the intersection of the finite nonzero-shadow entrance union and the old zero-blank union by the two ordinary inclusion–exclusions. The old markers used here consist of a nonzero preceding *digit* and the next \(B_0\) zero digits, not torus-radius tests. Their \(r\) nonempty simultaneous occurrences have disjoint blocks and \(r\le m/(B_0+1)\), and a prescribed intersection of \(r\) such markers has Wiener norm \((C m^{12})^r\) by §6 of the main winding source. Their scalar at \(a=0\) vanishes. For \(q,r\ge1\) use the common raw cutoff (3) with \(q+1\) there replaced by \(q+r+1\). All mask norms and counts of starts plus the \(N\)-grid references together cost at most \(N^{16(q+r)}\) eventually. If \(r<q\), the added jump margin is \(o(\tau N)\) as before. Insert only the \(q\) new disjoint moving hard intervals; all old markers remain as Fourier masks, and (5) with \(q\) powers beats the costs in \(q+r<2q\). If \(r\ge q\), choose \(C_D'\) sufficiently large that \(J_{q+r}<N/100\) uniformly, using \(r\le2N/B_0\); this needs no comparison of \(J_{q+r}\) to \(\tau N\). Insert **only** the \(r\) old trimmed clean intervals, with standard aperture \(R=2(J_{q+r}+4)\) and in-aperture nonalias inequality \(\sqrt2(7R+J_{q+r})<N\). At each trimmed block the selected raw carriers are the low centered labels; the finite steps with their actual translated phases satisfy the old dyadic contraction on the traceless subspace. This conclusion requires no moving-template estimates at the larger aperture. Subtract the projected scalar 1 (the additional guiding \(W_k\) fixes it); every included entrance mask has zero coefficient weight at the direction 0. Keep the original terminal date: its End diagonal commutes with the Weyl aperture and dyadic weight; alternatively choose a contiguous ordinary subblock of at least \(B_0/3\) avoiding it. The resulting sup bound is at most \(N^2(1+\delta_{q+r})^m[(8R)^8\,8^{-B_0/3}]^r\) after fixing \(C_D'\) sufficiently large to allow the \(O(\log N)\) trimmings. This beats all costs in \(q+r\le2r\). The unprojected cutoff error decays in \(q+r\) in both cases. Sum the resulting double geometric series; \(t=\max(q,r)\) has at most \(2t\) pairs. The exact no-entrance exceptions cost at most \(N^2\) individual one-block bounds, also after intersection with \({\cal B}_0\). Subtracting the bounded signed intersection from (2) proves the stated dense difference. **Do not** replace this argument by the assertion that a subset of a small signed sum is small. This proof works for a sufficiently large chosen constant \(C_D'\), not every short blank threshold.


## 9. Quantitative size of the full selector (all clocks, unweighted)

Uniformly in all canonical \(m\), including those not divisible by 5,
\[
 c |D_m|\lambda^{-H}\ \le\ |{\cal S}_{N,m}|\ \le\
                 C m N^2 |D_m|\lambda^{-H}.
\]
In particular its relative density tends to zero, but its exponential-in-\(m\) growth rate is the full \(\log\lambda\). This is only a count, not the proof of (2) or a comparable bound on a signed subfamily.

To prove the mesh statement explicitly, for \(m=2t\) write
\(L^m-I=L^t(L^t-L^{-t})=c_tL^t(L-L^{-1})\), where \(c_t=(\lambda^t-\lambda^{-t})/(\lambda-\lambda^{-1})\) is an integer by the trace-six recurrence. For odd \(m=2t+1\),
\(L^m-I=L^t(L-I)\sum_{j=-t}^t L^j=d_t L^t(L-I)\);
\(d_t=1+\sum_{j=1}^t(\lambda^j+\lambda^{-j})\in\mathbb Z\) because \(L^j+L^{-j}=(\lambda^j+\lambda^{-j})I\). Both \(q=c_t,d_t\) in the applicable parity satisfy \(q\asymp\lambda^{m/2}\) (for canonical large \(m\)). Thus \(D_m\) contains the entire \(q^{-1}\mathbb Z^2/\mathbb Z^2\) mesh, of bounded index since \(|D_m|=\lambda^m+\lambda^{-m}-2\asymp q^2\). Coordinates centered at a template form the intersection of \([-\rho,\rho]^2\) with the inverse \(L^H\)-image of the same square. In the fixed stable/unstable eigenframe the stable extent is of order \(\rho\) and unstable extent is of order \(\rho\lambda^{-H}\): an inscribed rectangle of these sizes follows from norm equivalence, and containing bounds follow from the first/last coordinates in that frame. Its area is \(\asymp\lambda^{-H}\); it is convex with bounded perimeter and a bounded number of sides. On each mesh coset the count differs from \(q^2\) times area by \(O(q+1)\), uniformly after translation, by tiling and bounding the area of squares within \(O(q^{-1})\) of those sides. Since \(H=o(m)\), the error is negligible relative to \(q^2\lambda^{-H}\). For each start perform the permutation \(a\mapsto L^j a\) before the estimate; it is not necessary to bound the perimeter of a pulled-back long start mask. Use one fixed nonzero reference for the lower bound and at most \(mN^2\) certificates for the upper bound.

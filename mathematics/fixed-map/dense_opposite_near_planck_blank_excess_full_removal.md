# Near-Planck blank excess removes complete native dense opposite-sign windings

**Claim:** BGS-TRACE-1151.

**Scope.** Original \(U_N=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\); use the literal canonical band \(N<m<2N\) and the exact full rooted opposite-sign winding coefficient \(C_m(a)\) of the native all-twist representation. Result is for whole \(C_m(a)\), with **unconstrained macro corridors** and every path included. No root subsets or primitive-only projection. It goes from the deterministic centered-blank envelope, which alone is only a path-geometry constraint, to exponential signed suppression using the exact small-aperture nonzero-Weyl contraction at interior dates.

Fix \(\eta=10^{-70}\), \(\theta=\lambda^{-1}+4\eta\), \(\lambda=3+2\sqrt2\), and set
\[
 t_N=\left\lceil\frac{\log(2N)}{|\log\theta|}\right\rceil,\qquad
 h_N=\lceil 20\log\log(2N)\rceil .
\]
For \(a\in G_m=\operatorname{Fix}L^m\) let \(r(a)\) count its nonzero centered bare wrap digits, and define the excess budget over maximal zero runs:
\[
 E_N(a)=\sum_{\mathrm{maximal\ zero\ blanks}\ L}\big(L-2t_N-h_N\big)_+ .
\]
Use any fixed sufficiently large B in the already audited dense split, so dense nonzero directions have no blank of length \(L_0=\lceil B\log(2N)\rceil\) and \(r(a)\ge m/L_0\). Then for an absolute large K, e.g. \(K=100\),
\[
 \sum_{\substack{a\ {\rm dense}\\E_N(a)\ge K r(a)\log\log(2N)}}
          |C_m(a)|\ \le\ C \exp\big[-cN\log\log(2N)/\log(2N)\big].
\tag{1}
\]
The inner threshold \(2t_N\) is just above the two-ended exact-deck Planck length \(2\log_\lambda N\), not the large logarithmic blank in the existing dense split. No finite onset near present computable N is claimed. Section 3 gives actual eligible families of size \(\exp(\Omega(r\log\log N))\) outside both earlier long-blank and low-count families.

## 1. Complete operator norm contraction of one sufficiently long blank

Use the audited exact affine Weyl lift of the full Bloch coefficient (the long-blank source §§1–2 and the macro recentering theorem): \(\ell_{j+1}=A\ell_j+u_j+b_j\), \(A=S^T\), \(AJ=JL\), \(|b_j|_*<4\); the exact unimodular endpoint diagonal remains. At proportional jump cutoff \(J_0=\lfloor10^{-3}N\rfloor\) all closed lifted paths lie in \(|\ell|_*\le R=2(J_0+4)\), and a cut matrix transfer at any date has norm \(\le1+\delta_N\), \(\delta_N\le e^{-c_0N}\). At a nonzero winding every loop avoids the physical scalar residue at **all** dates: each exact elementary reflection coefficient to or from a residue zero has its Weyl sine zero, and an all-zero residue path can only take zero jumps and contributes solely to the trivial full Bloch character. This remains exact after jump cutoff. Thus we can compress at every date also to the nonscalar residues while leaving the complete nonzero cut winding coefficient unchanged.

Within any prescribed bare blank of length L, consider its full aperture-product block \(Q\), with no path restriction. Use the auxiliary good-edge expansion only to estimate \(Q\). Set \(H=(\log(2N))^2\). At each date take as bad those jumps satisfying
\[
 |u|_*>\eta\max(r_j,r_{j+1})+10^6\tau D_j+H,
\]
where \(r_j=\max(|\ell_{j,s}|,|\ell_{j,u}|)\) and \(D_j\) is the shortest deck size before kick in the \(A c_j\) chart. The reviewed centered-envelope proof's Schur estimate holds for these parameters: relative Dyson growth is \(\exp[1200\tau(|l|_*+D_j)]\) with \(|l|_*\le12r_j\) for columns and \(\le2r_{j+1}+4\) for rows; the charged jump gauge \(1/10\) gives \(\eta r/10+10^5\tau D_j+H/10\), larger than both growth terms since \(\eta/10=10^{-71}>14400\tau\). Thus the bad operator has norm \(x\le e^{-H/20}\), and the good operator norm at most \(1+\delta_N+x\). Nothing here requires polynomial H: the single-step estimate holds, and all later costs are \(O(N)\) times \(x\) or only polylogarithmic. Telescope once to compare the actual full blank with the product of its good matrices:
\[
 \|Q-Q_{\rm good}\|\le Lx(1+\delta_N+x)^{L-1}\le e^{-c_1(\log N)^2}
\tag{2}
\]
uniformly \(L\le m\). This handles **all** bad paths inside this blank in operator norm; no global signed union inference is used.

Along fully-good paths, the same centered-envelope maximum principle gives (uniform endpoint radius \(R\))
\[
 r_j\le C_1(R+\tau N)(\theta^j+\theta^{L-j})+C_2H .
\tag{3}
\]
For clarity, the incoming stable component and outgoing unstable component respectively give the neighboring max coefficient \((\lambda^{-1}+\eta)/(1-\eta)\) or \(\lambda^{-1}(1+\eta)/(1-\lambda^{-1}\eta)\), both \(\le\rho=\lambda^{-1}+2\eta\). The bare homogeneous deck gives \(D_j\le C N(\lambda^{-(j+1)}+\lambda^{-(L-j-1)})+C\). Hence the bound in (3) is a supersolution by \(\rho<\theta\), after choosing \(C_1,C_2\) using \(1-\rho/\theta\) and \(1-\rho\). Constants can be large but are fixed. Every central vertex \(t_N\le j\le L-t_N\) has \(|\ell_j|_*\le R_c=C H\) by (3). Also its centered bare lift satisfies
\[
 |NJ a_j|_* \le C N \lambda^{-t_N}\to0
\]
since \(|\log\theta|<\log\lambda\). Thus its rounded \(d_j=0\) exactly for sufficiently large N. The corresponding kick deck is an integral multiple of N, the affine shift is zero between such vertices, and the physical-nonscalar condition is precisely \(\ell_j\ne0\) in the \(o(N)\) central aperture. This exact zero-deck fact is why the result does not apply to a blank shorter than the Planck threshold.

Insert the smaller projection \(1_{0<|\ell|_*\le R_c}\) at every one of these central vertices of \(Q_{\rm good}\), **without changing the entire product**: all its paths already obey (3), with no source-dependent filtering. At one interior clean step the prior long-blank dyadic weighted \(L^2\) contraction is \(\le1/8\) on this exact nonscalar aperture for the original cut transfer. An integral N-deck sign is a diagonal unitary gauge on the step commuting with the weights; it does not change this norm. The dyadic weight condition number \((C R_c)^8\) is \(\le(\log N)^{17}\) for large N. Passing to each good-masked step costs weighted norm at most \((\log N)^{17}x=o(1)\), so the central good block has weighted step norm \(\le1/7\). Undo the weight at its two ends *only*, and use the good norms outside the central block. For \(k=L-2t_N>0\),
\[
 \|Q_{\rm good}\|\le (\log N)^{17} 7^{-k}(1+\delta_N+x)^L.
\]
If \(k>h_N\), the \((\log N)^{17}\) loss is absorbed with room into \(e^{-k}\), and (2) is much smaller than \(e^{-k}\) since \(k\le L_0=O_B(\log N)\) on the dense family. For all other L use the original unconditioned norm. In particular at large N the complete block obeys
\[
 \|Q\|\le(1+\delta_N)^L \exp\!\big[-\tfrac12(L-2t_N-h_N)_+\big].
\tag{4}
\]
The small-core good estimate is *not* an assumption of harmless arbitrary entrywise truncations; both approximate comparisons are explicit norm telescopes. No bound on a masked cut error was used.

## 2. Aggregate all complete windings in (1)

The maximal zero blanks are disjoint groups of consecutive steps; the intervening macro steps are left literally unconditioned and bounded by \(1+\delta_N\). Multiply (4), include aperture rank \(O(N^2)\) and keep the final diagonal unitary. This bounds the absolute value of each full cut coefficient by \(C N^2(1+\delta_N)^m e^{-E_N(a)/2}\). At given r the exact digit recurrence makes \(a\) inject into its centered digit word; there are at most \((80em/r)^r\le\exp(2r\log\log(2N))\) dense labels. The proposed excess condition gives exponential margin in \(r\log\log\), enough for the rank and the sum over possible r since \(r\ge m/L_0\).

The uniform per-direction full physical cut error from the exact Bloch expansion is \(N^2 m\delta_N(1+\delta_N)^m\). It may be summed **absolutely over this entire family**, because \(E_N(a)\le m\) forces \(r\le m/(K\log\log(2N))\). Thus the total number of labels of all possible counts is
\(\le\exp[O(m\log\log\log N/\log\log N)]=e^{o(N)}\) by the same count before restricting direction. This ensures exponential error and removes the need to build a discontinuous Wiener mask for the new selection. The resulting \(\ell^1\) bound is exactly (1). In particular all polynomially many original clock weights are harmless. This does not estimate directions whose blank-excess budget is below (1)'s threshold, or any primitive-only coefficient.

## 3. Actual high-entropy eligible winding family

Take \(r\) even and \(\asymp m/(4\log N)\). Put pulses of bare digits \(n_j=(1,-1)\) or its negative at r dates, starting with a pulse at j=0, with each successive gap in \([3\log N,5\log N]\). Gaps can be chosen in pairs with prescribed sums \(M_i\in\{\lfloor m/(r/2)\rfloor,\lceil m/(r/2)\rceil\}\) totaling m (take r the nearest admissible even count and use either integer sum as needed); in each pair the first gap can vary over \(\Theta(\log N)\) integers near half the sum, with the second its complementary gap. Thus there are \(\exp(\Omega(r\log\log N))\) distinct labeled schedules even ignoring pulse signs.

These are actual centered digits, not just formal words. In the adapted \(L\) eigenbasis \((1,1/\sqrt2)\) stable, \((1,-1/\sqrt2)\) unstable, a single impulse \((1,-1)\) at time 0 gives the real bounded two-sided Green solution with stable endpoint at time 1 of magnitude \((\sqrt2-1)/2\), unstable endpoint at time 0 of magnitude \(\lambda^{-1}(1+\sqrt2)/2=(\sqrt2-1)/2\), and geometric tails on the corresponding sides. All its ordinary coordinate sup norms are \(\le .208\). Sum those isolated responses over the periodic pulse schedule; each date is influenced by at most one nearest impulse plus geometric tails from impulses at least half the minimum gap away, of total uniformly \(o(1)\). The resulting exact periodic lift therefore lies strictly in the centered cell at every step. Since integer digits are the prescribed ones, it represents \(a\in\operatorname{Fix}L^m\); different digit words yield different a. Its longest blank is \(<L_0\), \(r\gg m/(1000\log(2N))\), and since \(\min L\ge3\log N-O(1)\) while \(2t_N=(1.13459\ldots)\log N+O(1)\), it has \(E_N(a)\gg r\log N\), hence passes (1). The previously known low-count absolute estimate and long-blank signed theorem do not cover these directions at their stated thresholds. No assertion is made for all short blank arrangements or for the unmarked BGS limit.

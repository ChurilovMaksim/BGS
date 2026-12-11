# A nearly grid-scale exponential radius for native Weyl deck cancellation

**BGS-TRACE-501 (scoped).**

Use the exact Hilbert–Schmidt lift, physical sine generator, and deck-class definition of [the exponentially many classes theorem](physical_native_weyl_small_deck_classes.md). At the literal \(\tau=10^{-80}\), odd \(N\ge3\), all sufficiently large \(m\ge N\), put
\[
   D=e^{4m/5},\quad r(v)=\max(|u(v)|,|s(v)|)=|v_1|+|v_2|/\sqrt2,
   \qquad u(v)=v_1+v_2/\sqrt2,\quad s(v)=v_1-v_2/\sqrt2 .
\]
For each \([w]\in\mathcal D_m=\mathbb Z^2/(T^m-I)\mathbb Z^2\) with a representative \(r(Nw)\le D\), take that representative (unique for all large clocks). Then
\[
  \sum_{r(Nw)\le D}\ \sum_{\alpha\notin N\mathbb Z^2}
       |(\mathcal V^m)_{\alpha+Nw,\alpha}|\le C e^{-m/20}.                           \tag{1}
\]
Here \(\mathcal V=e^{\tau\mathcal L_N}\mathcal T\) is the genuine unitary on the integer Weyl cover, and \(\mathcal T\) pushes labels forward by \(T=S^T\). Equation (1) controls the actual nonidentity contribution from \(\asymp e^{8m/5}/N^2\) distinct classes in the unmodified trace square, before adding the phases of their initial carriers. It does not bound the remaining classes or individual insertion histories inside the coherently summed end intervals. In particular \(8/5<\log(3+2\sqrt2)\): the controlled classes, though exponentially numerous, still form a vanishing fraction of the full group. The [bare prime example](physical_native_weyl_small_deck_classes.md) protects classes at radius comparable to \(\lambda^{m/2}/N\) up to cyclic rooting. It is an obstruction at the bare coupling, not a lower bound at literal coupling.

## Stronger central column estimate from the arithmetic lattice

Let \(h(v)=\exp(8(|s|-|u|))\) and \(\lambda=3+2\sqrt2\). The bare flight decreases \(\log h\) by \(8D(v)\) with
\[
  D(v)=(\lambda-1)|u|+(1-\lambda^{-1})|s|\ge
                2\sqrt{4|us|}\ge2\sqrt2 .
\]
The final inequality holds at every nonzero integer frequency because \(us=k^2-c^2/2\) is a nonzero half-integer. Also \(D(v)\ge(4/5)\|v\|_\infty\). Repeat the [weighted absolute native Lie bound](physical_native_weyl_null_deck_class.md), now paying \(e^{144}\) per generator insertion. With \(W<50\), the resulting perturbation logarithm is at most \(2W e^{144}|t|\,\|Tv\|_\infty <10^{-12}\|v\|_\infty\) at the literal coupling. Indeed \(e^{144}<10^{63}\) and \(9W e^{144}|t|<1/2\). Since \((8-1/7)2\sqrt2>22\) and \((1/7)(4/5)>1/10\), the weighted column sum of exact absolute lift histories is at most
\[
                     e^{-22} e^{-\|v\|_\infty/10}                                      \tag{2}
\]
for each nonidentity input. It applies as well after truncating each kick Taylor series; it does not require unitary cancellation in the middle interval.

## Same projected operator for all short representatives

Put \(J=\lceil m/100\rceil\), and truncate each lifted kick at degree \(J\), writing \(\mathcal V_J\) as in the companion note. For every integer \(K\ge J\) its operator error is
\(\delta_K\le2\cdot10^{-75(K+1)}\), since \(e\,104N|t|/(K+1)<10^{-75}\). Thus \(\|\mathcal V_J\|^m\le(1+\delta_J)^m\le2\) at large clocks. The actual native finite generator support satisfies **both** \(|n_s|,|n_u|\le9\): any mode with first index \(\pm9\) is horizontal and the mixed rows have \(|a|\le8,|l|=1\). Thus every realized one-step forcing of the truncated transfer has absolute stable and unstable coordinates at most \(9J\).

For endpoint difference \(d=Nw\), put \(b_d=(T^m-I)^{-1}d\). The same exact periodic forced-orbit subtraction \(\zeta_j=\alpha_j-T^j b_d\) gives
\[
 \max_j|s(\zeta_j)|\le 9J/(1-\lambda^{-1}),\qquad
 \max_j|u(\zeta_j)|\le 9J/(\lambda-1),\qquad r(\alpha_0-b_d)\le13J .             \tag{3}
\]
At the two clocks \(q=\lceil\log_\lambda(2+2D)\rceil\) and \(m-q\) the homogeneous trajectory has radius at most one. Let \(P\) be the fixed finite-rank projection onto all nonidentity integer labels satisfying \(|s|\le9J/(1-\lambda^{-1})+1\) and \(|u|\le9J/(\lambda-1)+1\). The projection is identical for all representatives and both cap positions. With \(k=m-2q\), define the single operator
\[
             Y=\mathcal V_J^q P\mathcal V_J^k P\mathcal V_J^q .
\]
For every \(r(d)\le D\) and every starting label,
\((\mathcal V_J^m)_{\alpha+d,\alpha}=Y_{\alpha+d,\alpha}\), exactly: every contributing truncated path hits the two designated projections by (3). For \(P\mathcal V_J^kP\) the weight penalty uses only \(|s|\) at its initial endpoint and \(|u|\) at its final endpoint, rather than both maxima at both ends:
\[
 \frac{h(\mathrm{initial})}{h(\mathrm{final})}\le
  \exp\!\left\{8\left(\frac{9J}{1-\lambda^{-1}}
                  +\frac{9J}{\lambda-1}+2\right)\right\}=e^{72\sqrt2 J+16}.
\]
Using (2) and summing the first source column, \(\|Y\|_{\rm HS}\le\|Y\|_1\le2A' e^{72\sqrt2 J+16-22k}\), with \(A'=\sum_{v\ne0}e^{-\|v\|_\infty/10}<\infty\).

For a fixed \(d\) there are at most \(C(J+1)^2\) potentially nonzero truncated entries in (1), since their starting labels belong to the ball centered at **\(b_d\)** in (3); this count is independent of its position. There are \(O((1+D)^2)\) possible representatives. Different \((d,\alpha)\) produce *distinct matrix entries* \((\alpha+d,\alpha)\): the column recovers \(\alpha\) and row minus column recovers \(d\). Consequently Cauchy–Schwarz bounds the sum of all absolute selected entries of the SAME \(Y\) by
\[
                      C(J+1)(1+D)\|Y\|_{\rm HS}.
\]
Using a different capped operator for each representative would not justify this square-root saving in the family size.

## Uniform truncation errors even for very distant classes

For each representative use the near set \(r(\alpha-b_d)\le100J\) with only \(O((1+J)^2)\) labels; its summed error is \(O(m(1+J)^2\delta_J)\). Outside it, set \(r_*=r(\alpha-b_d)\) and \(K=\lfloor r_*/50\rfloor\ge J\). Formula (3) with \(K\) makes the \(K\)-truncated entry zero because \(r_*>13K\), independently of the size of \(d\). Thus each true entry is at most \(2m\delta_K\le4m e^{-3r_*}\), using \(75\log(10)/50>3\). Uniformly in the real center \(b_d\), summing the far tail costs \(O(m e^{-200J})\), by elementary lattice shell bounds. The original \(J\)-truncated entry there is already zero.

Finally \(k/m\to1-(8/5)/\log\lambda>0.09\). The truncated aggregate exponent divided by \(m\) is at most \(4/5+72\sqrt2/100-22(0.09)+o(1)<-0.15\). The near error over all classes has exponent at most \(8/5-(75/100)\log10+o(1)<-0.12\); the far error gives \(8/5-2+o(1)<-0.39\). All imply (1) with margin. The spacing argument of the companion proof still applies since \(4/5<(\log\lambda)/2\). This proves the claimed distinct-class count, not nonvanishing of every individual class.

[Exact controls](../../computations/verification/replay_native_strong_deck_bloch.py) cover finite arithmetic, constants and finite Fourier identities. The Hilbert–Schmidt argument, infinite-lattice tail and large-clock bounds are analytic, not inferred from a scan.

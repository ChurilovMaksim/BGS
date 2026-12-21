# A full four-clock form-factor bound at \(N=41^{33}\)

**BGS-TRACE-834.** We prove a strict finite-dimensional comparison for the original zero-character, fixed-coupling quantum map. The proof only needs four actual traces and does not compute their values: it obtains certified lower bounds by comparing the full physical operator with an onsite operator, then controlling all discarded interactions. Its scalar replays do not build, diagonalize, or sample the \(41^{33}\)-dimensional matrix. No statement is made about the limit as \(N\to\infty\).

An [independent geometric verification](native_n33_independent_geometric_sign.md) gives the weaker bound \(V_N>2.6715>8/3\) at the same dimension without the special-clock trace floors. It does not replace the stronger theorem below.

## 1. Fixed map and statement

For odd \(N\), let \(e_N(u)=\exp(2\pi i u/N)\), with inverse integers in subscripts understood modulo \(N\). On \(\mathbb C^{\mathbb Z/N\mathbb Z}\) set
\[
 (T_N(a,b)u)_j=e_N\bigl(b(j+2^{-1}a)\bigr)u_{j+a},\qquad
 W_N(a,b)=(-1)^{ab}T_N(a,b),\qquad
 (M_N)_{jk}=N^{-1/2}e_N\bigl(-8^{-1}(3j^2-2jk+3k^2)\bigr).
\]
The literal kick symbol is
\[
\begin{split}
 r(q)&=(1-\cos14\pi q)(1+\cos2\pi q),&
 \cos\alpha&=-3/5,\quad \sin\alpha=4/5,\\
 g(q,p_{\rm pos})&=\cos14\pi q+\frac{r(q)}{10}
   +\frac{r(q)\sin2\pi q}{100}
   +\frac{r(q+1/2)\cos(2\pi p_{\rm pos}-\alpha)}{100}-\frac1{10}.
\end{split}
\]
Here \(p_{\rm pos}\) denotes the classical momentum; we reserve \(p\) below for the split prime. For \(g(q,p_{\rm pos})=\sum_{b,\ell}c_{b\ell}e^{2\pi i(bq+\ell p_{\rm pos})}\), put \(A_N=\sum c_{b\ell}W_N(\ell,b)\) and \(U_N=e^{iN\tau A_N} M_N\), with \(\tau=10^{-80}\). This is exactly the fixed zero-character convention in [Fixed model and normalization](fixed_map_path_model.md). Its classical pullback map is \(S\circ\Phi_g^{\tau/(2\pi)}\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(X_g=(g_p,-g_q)\).

Let \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), and define the canonical statistic by
\[
 w(x)=(4-16|x-3/2|)_+^2,\qquad
 V_N=\sum_{m\in\mathbb Z}w(m/N)\,|\operatorname{tr}_N(U_N^m)|^2 .             \tag{1}
\]
The support is \([5/4,7/4]\), so only positive post-Heisenberg clocks contribute. The finite CUE expectation is \(N^{-1}\sum_m w(m/N)\), by the CUE trace identity at \(m>N\). For \(N\equiv1\pmod4\) this equals \(8/3-32/(3N^2)+8/N^3<8/3\), by summing the two copies of the squared tent at half-integer distances from \(3N/2\); see [TRACE-672](physical_native_plateau_deficit_7power.md). The comparison at the two preceding 41-adic levels is proved in [TRACE-807](physical_native_41_cayley_spectral_barriers.md).

**Theorem.** For \(N=41^{33}\), the original fixed-map statistic (1) satisfies
\[
 V_N>\frac{3668326628445241703}{1278400500000000000}>2.86946>\frac83.           \tag{2}
\]

## 2. The physical return reduction and the common diagonal

Put \(p=41\), \(s=N\tau\), \(T=5p^{32}\), and \(\Gamma=2^{80}\). The split conjugate of the bare map is dilation by \(\lambda=3+2\sqrt2\) with \(\sqrt2\equiv17\pmod p\), up to inversion and a scalar. The order of \(\lambda\) modulo \(p^j\) is \(5p^{j-1}\): its reduction has order five, and \(\lambda^5-1\) has valuation exactly one. Thus \(M_N^T=\omega I\) for a unit scalar. The multiplicity of phase \(e^{2\pi i r/T}\), after removing the bare scalar, is
\[
 d_r=8\sum_{a=0}^{32}\mathbf1_{p^a\mid r}+\mathbf1_{r=0}.                  \tag{3}
\]
Indeed each coordinate annulus of valuation \(a\) has eight cycles of length \(T/p^a\); the zero coordinate supplies one extra vector. We use the whole phase block of multiplicity \(d_r\), not a preferred one of its cycles. Write
\[
 q_k=\bar\omega^{\,k}\operatorname{tr}_N(U_N^{kT}),\qquad
 V_h=sT\Pi_h(A_N),
\]
where \(\Pi_h\) is the bare phase-difference mode \(h\) modulo \(T\). On an open seam \(D\) is the unwrapped bare energy \(2\pi r\); opening a mode means retaining the entries whose signed hop agrees with this unwrapped difference. The norms below are normalized Schatten norms.

We use the whole physical normal form of [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md) and the hard-band recurrence of [TRACE-825](physical_native_41_n33_full_first_period_two_energy_gauges.md). Applied through the widths
\[
 \Gamma=2^{80},\,2^{75},\,\ldots,\,2^{20},\,27552,\,2000,
\]
the antecedent and rational stage checks give, at \(kT\), cost at most \(k/13\) times \(.011906\) from \(q_k\) to the complete retained width-2000 trace. This width is not obtained by dropping matrix elements from the trace. It retains the previous quadratic corrections; all comparisons use the same seam and then average. The finite native modal fourth-moment and signed-cut bounds used below are those of [TRACE-815](physical_native_41_n33_two_energy_signed_cutoff.md). In particular \(\|V_h\|_4^4<1.443\). Write \(\kappa=s^2T\), \(\sigma=66037/160000\); the short linear Hilbert–Schmidt modal estimates use \(\|V_h\|_2^2\le\kappa\sigma\).

For later widths \(S>C\), let \(\mathcal I(X)_h=-X_h/(2\pi h)\) for \(h\ne0\), and \(\mathcal I(X)_0=0\). If \(G=V_{(C,S]}\) (the two-sided nonzero band) and \(F=V_{\le C}\), the retained quadratic correction at this step is
\[
 Z(S,C)=\Pi_{\le C}\bigl([F,\mathcal I G]+\tfrac12[G,\mathcal I G]\bigr).
\]
For either a direct step or a succession of steps an output \(\nu=a+b\) is obtained by an ordered product of original modes. For \(|a|<|b|\) both above \(C\), a cut separating the two changes the coefficient of \([V_a,V_b]\) from \(-(1/b-1/a)/(4\pi)\) to \(-2/(4\pi b)\). Its difference is \(-\nu/(4\pi ab)\). It is counted only once: the larger \(|b|\) is removed at just one stage. In the path used here the gaps between successive internal cut widths exceed the final output width, so two such cuts cannot separate a contributing pair. For \(\nu>0\), the separating pair is \(b=h>0\), \(a=\nu-h<0\), \(S<h\le S+\nu\). In particular the defect has identically zero diagonal output. All widths therefore share the following **exact common onsite quadratic coefficient**, after their final short Born zero is included:
\[
 Q_{\rm all}=-\frac1{4\pi}\sum_{0<|h|\le\Gamma}\frac{[V_{-h},V_h]}h.          \tag{4}
\]
The original first-stage flat correction remains a separate common term. Equality (4) does not identify offsite corrections between different paths.

### Wide-to-short comparison

The [wide-to-short Cartan certificate](physical_native_41_n33_wide_to_short_padic_certificate.md) supplies the full phase-fiber enumeration, positive norm bounds and seam comparison used here.

Append the step \(2000\to J=100\) to the preceding optimized path. The target is this appended short model, not a model obtained by a different path to width 100. For one seam put \(F=V_{\le100}\), \(G=V_{(100,2000]}\), \(K=\mathcal I G\), and \(B=B_{2000}\). Exact conjugation of \(D+F+G+B\) gives \(D+F+B+Z+R_1\), with
\[
 Z=[F,K]+\tfrac12[G,K],\qquad
 \|R_1\|_1\le\|K\|_2
  \left(2\|FK\|_2+\tfrac43\|GK\|_2+2\|B\|_2\right).                      \tag{5}
\]
For example, integrate the adjoint orbit of \(F+B\) once and of \([G,K]\) with weight \(t\); \([D,K]=-G\) cancels the linear high band, and the nuclear remainder follows from \(\|[X,K]\|_1\le2\|X\|_2\|K\|_2\). Put \(W=B+Z\) and gauge its high-output part by \(\mathcal I W_{>100}\). A second exact integral leaves \(D+F+W_{\le100}\) with
\[
 \|R_2\|_1\le\|\mathcal I W_{>100}\|_2
       \left(2\|F\|_2+\sqrt5\|W\|_2\right).                             \tag{6}
\]
Here \(W_{\le100},W_{>100}\) are orthogonal in normalized HS. Output-open \(W_{\le100}\) is exactly the appended inherited correction after the following seam bound.

For fixed \(a,b\), the two open hops and the net open hop differ by input-phase masks on \(V_aV_b\). For an individual input phase the fraction of seams in the crossing union is at most \((|a|+|b|+|a+b|)/T\). Thus the common-seam RMS error is at most \(\sqrt{4L/T}\|V_aV_b\|_2\) for width \(L\). This is a bound on the product difference, not an assertion that separate opening masks contract a product. Triangle over the harmonics and the fourth moments give \(2\cdot10^{-18}\) for a one-product sum at \(L\le2000\). The proof of the same estimate for three regular hops uses \(\sqrt{6J/T}\).

For reproducibility, the HS norms in (5)–(6) use the two-sided mode filters and an orthogonal Weyl-label decomposition. For one ordered raw pair, a relative Cartan multiplier \(z\) gives split output label \((uz+x,v/z+y)\), whose norm is \(uv+xy+uyz+xv/z\). Partition its primitive outputs by this norm modulo \(p^2\), with a *separate* bin for divided outputs. Regular lag classes modulo \(5p=205\) have exact unaliased progression Parseval. The only possible additional regular lag is the reflected root of the same quadratic; use multiplicity two only when its reduced label is on the same Cartan orbit. The tangent class lands in a distinct critical norm bin and uses the exact ordered-product character filter \(h=\nu\theta\pm\rho\bmod p^t\), \(1\le t\le16\). Reversal makes the two signs equinumerous on symmetric harmonic supports. At exact inverse alignment, a divided exact depth \(e\) contributes precisely \(p^e(1/(5p^{e-1})-1/(5p^e))=8\) when \(p^e\mid\nu\), by subtracting the two alias-free nested progression masses. This includes depth two where it can occur. No nonzero-output estimate counts or discards the zero Weyl term.

For \(B\), recombine to one direct \(\Gamma\to L\) correction plus the separated cuts and the flat term. The direct nonzero kernel has squared majorant \(h^{-2}\) on \(|h|>L\) plus \(3h^{-2}\) on \(|h|>L,\ |\nu-h|\le L\). The true support has width below \(2\Gamma<p^{16}\), so Parseval is applied to that finite support before any nonnegative scalar tail is enlarged to infinity. Each separated-cut kernel is \(\nu/((\nu-h)h)\) on the actual interval \(S<h\le S+\nu\). The few common cuts of size at least \(2^{20}\) are also charged in the **absolute** \(B\) norm, using the modal fourth moments. In the wide-only \(Z\) above, use the two exact one-product filters at \(J<|h|\le L\), and use weights 2 and 1 on the \(F\) and \(G\) legs respectively for \(\mathcal I Z_{>J}\) before squaring. These factors account for the adjoint and the half commutator. The zero part of \(GK\) uses the separate signed scalar zero bound, not a nonzero bin. The p-adic replay performs all these bin counts and upper norm arithmetic with directed integers.

Equations (5)–(6), the upstream stage, and their common-seam trace comparison give
\[
 |q_k-\langle\operatorname{tr}_N e^{ikH_J}\rangle_{\rm seams}|
   <\frac{k}{13}\,.02060,\qquad
 H_J=D+V_{\le J}+B_J,\qquad J=100.                                      \tag{7}
\]
For example the direct width-2000-to-100 comparison (including the earlier \(.011906\)) has total certificate \(0.0205859692\ldots\) at \(k=13\); the high inverse here is over \(|\nu|>100\), not \(|\nu|>200\). The inherited nonzero correction at \(J=100\) can then be eliminated without changing the inherited diagonal \(B_0\), by the same homological primitive. Its entire comparison costs less than \((k/12)\,.015785\). Indeed its error is at most \(k\|\mathcal I B_{\rm off}\|_2(2\|V_{\le100}+B_0\|_2+\|B_{\rm off}\|_2)\). The inherited correction, as well as the modal product, still includes all old multiplicities in (3).

## 3. Onsite lower estimates and complete short trace transfer

The full common onsite reference is \(D+V_0+B_{\rm flat,0}+Q_{\rm all}\). Its real trace floors at \(k=11,12,13,14\) are strictly above
\[
 f=(.4748,\ .4747,\ .4862,\ .5079).                                      \tag{8}
\]
These are whole-reference floors, from the signed diagonal calculation described in the companion [common diagonal certificate](physical_native_41_n33_common_diagonal_certificate.md). The diagonal calculation uses the common coefficient (4), including both mixed and dominant raw rails, and the signed continuation beyond its analytic onset width \(200\). Here are the controlling quantities of that calculation. If \(B_{\mathrm d}\) is the onsite from the raw rails \((\ell,b)=(0,\pm7)\), put \(w_0=(9/20)s\sqrt N\) and \(D_0=N/T=p/5\). The bare native onsite incidence gives
\[
 \Re\operatorname{tr}_N e^{ikB_{\mathrm d}}
 \ge 1-\frac{64(1-\cos(kw_0))+8(1-J_0(2kw_0))+4}{D_0p}
       -\text{the explicit alias and deepest-rank charges}.
\]
This uses the 64 paired branches, eight eigenvalues in four angular-average classes, and a crude charge for the remaining singular class. \(J_0\) is the usual zeroth Bessel function. Its angular average is justified on the actual Cartan character progression, using the power-series terms below Fourier order \(p\) and the exact remaining tail bound. With \(E_0=V_0-B_{\rm d}\), retain \(Q_{\rm RR}\) through width 200 and the full signed long zero \(L_0\) up to \(2^{40}\). The \(k\)-dependent cosine tangent inequality is applied with Hessian weight \(W_k=I-(1-2c_k)P_{\rm act}\), where \((c_{11},c_{12},c_{13},c_{14})=(.040,.100,.165,.232)\) on the active ports. This weighted second-order inequality follows by summing the scalar tangent bound in the two eigenbases: for a \(B_{\rm d}\)-eigenvector \(u\) of eigenvalue \(b\), the weighted scalar second moment of \(B_{\rm d}+X-b\) is exactly \(\|Xu\|^2\). There is no eigenvector alignment assumption.

In the fully regular short coefficient write \(Q_{\rm RR}=M+X\) (signed matched part plus other contractions). The joint entrywise Gram calculation gives \(\|Q_{\rm RR}\|_2<.018997\), \(\|M\|_2<.013253\), \(\|X\|_2<.012906\), and \(\|X_{\rm div}\|_2<.003774\) for the entries which can pair with a divided label. The actual active squared norm exceeds \(.0000319\). Primitive, divided, and deepest-divided long caps are \(.001635,.004880,.000339\); they are paired only with their admissible short entries, with the signed-norm fibers making the remaining weighted \(E_0\)-long cross negligible. The regular-mixed real derivative charges are \((.003799,.006962,.010069,.012789)\). The signed dominant and long derivatives, the paid regular-to-full caustic reference change, and the separately charged \(2^{40}\to\Gamma\) tail give the exact directed displays \(.474897155434,.474754830650,.486224185817,.507957951306\). This explains the rounding in (8); the separate diagonal replays preserve all these correlations rather than summing unrelated model floors. It does not equate the width-200 and width-100 offsite operators. For the remainder dynamics the inherited \(B_0\) at width 100 satisfies \(\|B_0\|_2<.007293\), including the common far tail and flat zero; in particular \(\|V_0+B_0\|_2<.160\).

Take \(O=V_{\rm off}\) for the short linear band. Let \(K=\mathcal I O\) and choose \(Q\) as its fully regular short Born zero, with only the rare deepest and seam strips treated separately. Its difference from the full short Born zero is \(Q_c=\Pi_0[O,K]/2-Q\). For \(0\le t\le1\) define
\[
 P_t=V_0+B_0+tO+(1-t^2)Q,\qquad H_t=D+P_t .
\]
For any differentiable scalar test used here, the trace derivative has testing operator \(g'(H_t)\), which commutes with \(H_t\). Since \([D,K]=-O\),
\[
 \frac{d}{dt}\operatorname{tr}_N g(H_t)
 =\operatorname{tr}_N g'(H_t)\bigl[2tQ_c+[B_0,K]+(1-t^2)[Q,K]+M_t\bigr],
 \quad M_t=[V_0,K]+t[O,K]_{\rm off}.                                     \tag{9}
\]
In (9) the first brackets separate actual sources, not guesses at cancellations. Put \(L_t=\mathcal I M_t\); its tested trace equals that of \([P_t,L_t]\). The outer onsite term \([B_0+(1-t^2)Q,L_t]\) is paid in full. The remaining pure term is \(W_t=[V_0+tO,L_t]\). Its diagonal is exactly
\[
 \Pi_0 W_t=t\,\Pi_0[[V_0,K],K]+t^2\,\Pi_0[[O,K],K],
\]
and its nonzero output is tested through \([P_t,\mathcal I(W_t)_{\rm off}]\). Thus there is no unidentified short interaction or selected-family replacement in the trace.

The only projection used inside the stationary-word estimate removes linear couplings to the very deep coordinate shells and the five deepest bare phases. Its projector \(E\) commutes with \(D\), and \(\operatorname{tr}_N E\le p^{-24}+1325/N\). Replacing \(V\) by \((1-E)V(1-E)\) costs at most \(2\sqrt{\operatorname{tr}_N E}\,\|V\|_2\) in normalized nuclear norm. The induced quadratic zero difference is bounded by the same rank factor times the modal fourth-moment sum, by expanding the two external and one internal \(E\) insertions. The regular proof is on a subgraph after this projection. Its use in the \(L_t\) bound is also accounted for: \(\|V_h E\|_\infty,\|E V_h\|_\infty<30000\) on the literal short band. Very old source elements have either a simple divided linear stationary derivative or a conductor of length at most \(p^3\); a deepest primitive endpoint cannot participate in a primitive double root, since this would make the coarse root \(0\) or \(-1\). At least one endpoint in each raw block is primitive, so there are at most \(2\cdot8\cdot265\) possible nonzero phase-block entries. Bounding each by \(2p^{3/2}|c|s\sqrt N\) proves the restricted norm. Its effect on \(\|L_t\|_2\), using fourth–fourth to second and the two homological divisors, is less than \(.000027\). The pure short quadratic bound is \(\|L_t\|_2<.00738\) before projection and \(<.00742\) after. No ordinary or secondary caustic is deleted from the surviving phase graph. All exceptional projection effects on endpoint comparisons, \(Q_c\), and the \(\|Q\mathcal I K\|_2\) estimate are covered by \(10^{-6}\) per clock.

### Short costs

The [short-transfer certificate](physical_native_41_n33_short_transfer_certificate.md) gives the phase/rank calculations for the arbitrary contraction and the graded regular/caustic bounds.

All entries below are strict. The fixed-scale column is at \(k=12\) and scales by \(k/12\).
 
| Term | Cost |
|---|---:|
| Complete removal of inherited \(B_{\rm off}\) after (7) | .015785 |
| Direct inherited source \([B_0,K]\) | .00772 |
| Outer onsite \([B_0+(1-t^2)Q,L_t]\) | .00346 |
| \(\Pi_0 W_t\), with its actual arbitrary block contraction | .023364 |
| Nonzero output of \(W_t\), three regular raw legs | .0140 |
| Nonzero output of \(W_t\), one or more caustic raw legs | .01565 |
| **Sum** | **.079979** |

For the second row use \(\|K\|_2^2<.001943\). For the third use the \(L_t\) bound above and \(\|Q\|_2<.018131\). The diagonal fourth row uses the actual ordered three-branch incidence and literal harmonics, including old and primitive caustics, against an arbitrary block contraction. Its three types of harmonic denominators are those obtained before any sine-test insertion; there is no fixed-test replacement. Orthogonal mode counting in the proof of \(\|L_t\|_2\) is valid for all \(t\): multiplying the first \(O\)-leg by \(t\) decreases the underlying positive squared harmonic weights, not a signed norm evaluated at \(t=1\).

The **entire Q-source term** in (9), including \(2tQ_c\) and the adjustment from (8) to the regular onsite reference, is a separate clock-specific cost
\[
 e_Q=(.008853,\ .009869,\ .010885,\ .012066).                              \tag{10}
\]
To see why no term of (10) is counted twice, put \(S_2=\mathcal I K\). The tested \((1-t^2)[Q,K]\) is exactly tested as \((1-t^2)[P_t,[Q,S_2]]\); this covers both outputs of that source. The conditional regular Schur calculation gives \(\|Q S_2\|_2<.000213568\) with all old and primitive components of \(S_2\). The dynamic contribution is at most
\[
 4k\,\|Q S_2\|_2\Bigl(\tfrac23\|V_0+B_0\|_2+\tfrac14\|O\|_2+\tfrac8{15}\|Q\|_2\Bigr).
\]
Here \(\|O\|_2<2.159\). The remaining entries in (10) are the exact nuclear comparison for \(Q_c\), with the **onsite dominant-caustic charge already in (8) refunded once**, plus the excess small-clock rank-refinement cost and both endpoints of the short mixed-caustic comparison. In particular (10) is not to be added to a second estimate of the \(Q\) double commutator or to a second complete \(Q_c\) charge. The short fully mixed caustic nuclear norm is \(<.0000500\). This bookkeeping is for the four ordinary clocks, not an assertion that the same rank refinements apply to an arbitrary spectral test.

### Nonzero-output branch calculation

For the last two rows write \(\nu=a+b+c\ne0\). Expansion of the commutators gives a cubic coefficient with absolute value
\[
 \frac{|\ell(b,c)-\ell(a,b)|}{(2\pi)^3|\nu|},\qquad
 \ell(a,b)=\frac{a-b}{ab(a+b)}
\]
when the displayed denominator is nonzero, extended by \(\ell(0,b)=b^{-2}\), \(\ell(a,0)=-a^{-2}\), and \(\ell(a,-a)=\ell(0,0)=0\). A triple with \(m\) nonzero hops has interpolation power \(t^{m-1}\). The coefficients of distinct powers of \(t\) are bounded separately, and their full Gram is included before integrating \(2k\,\|P_t\|_2\|\mathcal I(W_t)_{\rm off}\|_2\).

In split coordinates use \(u=-\ell-\sqrt2\,b\), \(K_0=\eta(\ell^2-2b^2)/(2\sqrt2)\), \(\eta=p^{-1}\log(\lambda^5)\). A regular raw branch \(r\to r+h\) has normalized position \(y=x/u\bmod p\) satisfying \(K_0y^2+(h+K_0)y-r=0\) with nonzero derivative. Its primitive ports are the residual Cartan cosets of \(uy\) and \(u(y+1)\); at \(y=0,-1\) use the normalized old ports \(u/(h+K_0)\), \(u/(h-K_0)\), respectively. Each simple amplitude has modulus \(|c|s\sqrt N\). On shifting \(r\) by \(T/5\), each regular branch gains a fifth character equal to its two port-index difference. This also holds at a regular old shell: the phase shift divided by its shell factor \(p^a\) is again one step on the mod-five character circle, and normalization of an old orbit basis gives a fixed endpoint factor. Grades telescope at intermediate ports. Orthogonal averaging over the five grades, with positive envelopes in each degree and grade, gives the regular row \(.0140\). The rational-degree integration with supplied outward Gram caps is \(0.0137729015\ldots\); the original directed enclosure is \(0.0137975716\ldots\). The finite difference between cyclic and open three-hop products is charged by the input-mask seam estimate after the grade averaging.

At a primitive fold, the supported class modulo \(p^2\) is \(r_*=- (h+K_0)^2/(4K_0)\), with its unique double-root primitive edge. The old caustic at \(y=0\) or \(-1\) instead enters one singular old vector port, with a known primitive partner. It cannot match a simple old shell at the same vertex. Conditioned on this supported mod-\(p^2\) class each caustic edge has RMS amplitude at most \(\sqrt p |c|s\sqrt N\). For the primitive fold this is exact modular Parseval. For the singular old macro, sum the per-depth conditional masses \(40 p^{2-a-1}\) over \(a\ge1\), giving \(p\) in squared-amplitude units. In a one-caustic path, multiply that conditional RMS by the two uniform simple amplitudes, preserving any actual intermediate port match. Count the first, middle, and last caustic locations.

For two or three caustics it is insufficient to use a typical fold or a single assumed moment. Use the exact nested stationary-support envelope for the squared primitive amplitude:
\[
 \sum_{t=1}^{11} d_t\,\mathbf1_{r\equiv r_\ast\bmod p^{2t}},\quad
 d_1=4p,\quad d_t=4(p^t-p^{t-1})\ (2\le t\le10),\quad d_{11}=p^{11}-4p^{10}.
\]
This follows from the two simple stationary centers at level \(t<11\), and the deepest conductor-\(33\) ball. For an old caustic with \(b=v_p(h\pm K_0)\in\{1,2\}\), split the ordinary-in-secondary part and the secondary fold at old depth \(a=b\). The former is bounded pointwise by \(\sqrt5p^{b/2}\): at most two simple branches in the \(a=b\) shell and one in a distinct shell \(a>b\) (orthogonal in old depth), or at most two simple branches in \(a<b\). A remaining ordinary old factor has the \(\sqrt p\) conditional RMS above. The secondary fold has original center \(r_*\) again, conductor \(33-2a\), and squared supports at the absolute levels \(a+t\) up through level 11. Its shallow cap is \(4p^{a+t}\), deepest \(p^{11+a}\). Thus its positive differences have the same form with starting index \(a+1\) and that final cap. This includes the actual old secondary folds; their largest terms are not discarded or assigned zero.

In each joint product the shifted centers must agree modulo \(p^{2\min(t_i,t_j)}\) for every pair; if compatible, the conditional mass of their indicators equals \(p^{2-2\max_i t_i}\). Hence the two- and three-caustic conditional product bounds reduce to finite sums from the centers modulo \(p^{22}\), calculated in directed integers. Keep the same coarse port tests, including the vector Cauchy bound at an internal singular old vertex. The confirmed bounds at \(k=12\) are \(.00116\) for exactly one caustic and \(.01448\) for two or three. The 1024-cell rational quadrature on the outward Gram caps actually gives \(.0011510996\ldots+.0144756627\ldots=.0156267623\ldots\). One may use \(.01565\) jointly. This positive graph argument already allows an arbitrary opening mask, which only deletes terms. It does not average away a sign required for the physical comparison and it does not replace an actual tested unitary by its diagonal part.

## 4. Exact combination

For the four ordinary real traces use (7), (8), the fixed budget \(.079979\), the Q vector (10), and \(10^{-6}\) per clock for the exceptional charges. Exact rational subtraction gives
\[
\begin{array}{c|c|c}
 k&\text{strict lower bound on }\Re q_k& w(kT/N)\\ \hline
 11&58531379/156000000&3600/1681\\
 12&4755863/13000000&19600/1681\\
 13&4416841/12000000&11664/1681\\
 14&5933297/15600000&784/1681
\end{array}
\]
Explicitly each row subtracts \(.02060\,k/13+.079979\,k/12+e_{Q,k}+10^{-6}\) from \(f_k\). The weights follow by substituting \(kT/N=5k/41\) in (1). All four lower bounds are positive, and the remaining canonical summands are nonnegative. Since demodulation does not change a trace modulus, (1) is bounded below by the weighted sum of these four squared real lower bounds. Its exact fraction is (2).

This settles the sign of the **full** original statistic at this dimension. It neither asserts that the four returns exhaust the statistic nor upgrades this finite comparison to the fixed-\(\tau\) asymptotic BGS conjecture. In particular the proof uses neither the separate first-return inequality nor any additional sideband.

## Verification and public dependencies

The following files live in [computations/verification](../../computations/verification/). They certify finite bounds, not values of the native traces.

| Role | Replay |
|---|---|
| Exact stage recurrence to 2000 | [replay_native_41_width_optimized_physical_stages_20261218.js](../../computations/verification/replay_native_41_width_optimized_physical_stages_20261218.js) |
| p-adic bin arithmetic for the appended short model | [replay_native_wide_to_same_short_padic_norm_bins_20261218.js](../../computations/verification/replay_native_wide_to_same_short_padic_norm_bins_20261218.js) |
| Conjugation and common-seam scalar receipt | [replay_native_41_n33_wide_to_short_J100_certificate_20261218.py](../../computations/verification/replay_native_41_n33_wide_to_short_J100_certificate_20261218.py) |
| Common onsite floors, joint signed diagonal | [common diagonal certificate](physical_native_41_n33_common_diagonal_certificate.md); [branch Gram](../../computations/verification/replay_native_joint_common_diagonal_regular_Gram_and_cross_20261218.js), [real derivative](../../computations/verification/replay_native_joint_common_diagonal_regular_derivative_20261218.js), [long norms](../../computations/verification/replay_native_joint_common_diagonal_inherited_long_norms_20261218.js), [four floors](../../computations/verification/replay_native_41_n33_common_diagonal_floors_only_20261218.js) |
| Whole short Q-source, rare-mask and refund | [replay_native_J100_whole_Q_source_homological_cost_20261218.js](../../computations/verification/replay_native_J100_whole_Q_source_homological_cost_20261218.js) and the companion common-diagonal/Q calculations |
| Full signed inherited Born zero tail | [replay_native_J100_inherited_common_Born_signed_tail_20261218.js](../../computations/verification/replay_native_J100_inherited_common_Born_signed_tail_20261218.js) |
| Direct short quadratic norm, \(L_t\) | [replay_bgs_native_linear_two_gauge_Y_norm_mod_p2_bins_20261218.js](../../computations/verification/replay_bgs_native_linear_two_gauge_Y_norm_mod_p2_bins_20261218.js) |
| Pure diagonal arbitrary test | [replay_native_41_n33_caustic_cubic_real_test_budget_20261218.py](../../computations/verification/replay_native_41_n33_caustic_cubic_real_test_budget_20261218.py) |
| Pure regular nonzero output | [replay_native_J100_Woff_linear_regular_grade5_20261218.py](../../computations/verification/replay_native_J100_Woff_linear_regular_grade5_20261218.py) |
| One caustic, all positions and old ports | [replay_native_J100_Woff_untrimmed_one_caustic_20261218.js](../../computations/verification/replay_native_J100_Woff_untrimmed_one_caustic_20261218.js) |
| Two or three caustics, all nested moments | [replay_native_J100_Woff_untrimmed_multi_caustic_20261218.js](../../computations/verification/replay_native_J100_Woff_untrimmed_multi_caustic_20261218.js) |
| Rational Gram integration and finite theorem | [replay_native_J100_full_four_clock_sign_from_audited_caps_20261218.py](../../computations/verification/replay_native_J100_full_four_clock_sign_from_audited_caps_20261218.py) |

For the appended path the bin replay's arguments are \(100,2000\); pipe its JSON to the accompanying Python conjugation verifier. Run the regular grade replay with arguments \(100,\mathrm{all}\). The two untrimmed caustic replays are standalone and require no model data; their moment/Gram guards are directed and their final values are integrated with rational arithmetic by the last script. The ordinary and optimized Python regular runs give the same receipt. The floating regular grade grouping uses verified algebraic fifth-root approximation and an error budget against its positive recurrence; the caustic groupings use positive sums, directed amplitude/kernel and phase-moment guards, and outward rational Gram caps. The phase counts, moment bounds, and final finite arithmetic were independently audited.

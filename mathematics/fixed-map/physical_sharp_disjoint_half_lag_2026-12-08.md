# Bounded signed sum for two prescribed sharp half-return blanks

Consider the [fixed midpoint kicked map](fixed_map_path_model.md) \(U_N=\exp(i\tau N A_N)M_N\) at the literal coupling \(\tau=10^{-80}\). Let \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(L=S^{-1}\), \(A=S^T\), and \(\lambda=3+2\sqrt2\). Assume \(N\) is odd and \(N<m=4g<2N\). Write \(G_m=\operatorname{Fix}_{\mathbb T^2}(L^m)\), and let \(\beta_x\), \(x\in G_m\), be the exact rooted physical amplitudes of the [plane sector identity](physical_dense_winding_mass_and_sign_20261202.md), with repetitions and phases retained.

For \(d\in G_m\) let \(W_b(d)\) indicate that its centered lift stays unwrapped in \([-1/2,1/2)^2\) at every clock \(0,\ldots,b\). For two marks use \(d=y-x\) and \(d'=L^g(y-L^{2g}x)\), and set
\[
 \mathcal M(F_1,F_2)=
 \sum_{x,y\in G_m}\beta_y\overline{\beta_x}\,F_1(d)F_2(d').
\]
The second window corresponds to the prescribed root clocks \((3g,g)\); the first is at \((0,0)\). Simultaneous recutting gives the same statement at a common cyclic translate, not a bound for a union over placements.

**Theorem.** For every \(D>0\), the constant \(C_D\) in \(b=\lceil C_D\log(2N)\rceil\) can be chosen so that
\[
 \mathcal M(W_b,W_b)=\mathcal M(V_b,V_b)+O_D(N^{-D}),
 \qquad |\mathcal M(W_b,W_b)|=O_D(1),
 \tag{1}
\]
where \(V_b\) is the explicitly defined fixed-width taper below, of the same physical unwrapped window and at the same center. In particular the sharp subtotal is \(o(N)\). The bounded smooth subtotal is not evaluated. The theorem does not assert cancellation for the union of disjoint windows, the full signed pair law, or a local Sine₂ limit.

The proof uses the [mixed-fibre estimates](physical_sharp_disjoint_half_lag_transfer_2026-12-08.md), referred to as **Transfer**. Absolute Fourier sums are taken with the normalized Fourier inversion convention. We write \(\|\cdot\|_{\mathcal A}\) for the torus or finite-group Wiener norm as indicated; restriction to a finite subgroup can only decrease it.

## 1. Physical endpoint coordinates and Fourier carriers

Write \(L^b=\left(\begin{smallmatrix}a_b&-2u_b\\-u_b&a_b\end{smallmatrix}\right)\), \(D_b=2u_b\), with \(a_n+u_n\sqrt2=\lambda^n\). On the real native lift use \((q_0,q_b)=(q,a_bq-D_bp)\). The initial and terminal momenta are
\[
 p_0=(a_b q_0-q_b)/D_b,\qquad p_b=(q_0-a_b q_b)/D_b .
\]
For \(b\ge2\), \(D_b>a_b+1\) from the Pell formulas (or by recurrence). Therefore the exact half-open blank is the parallelogram \(-1/2\le q_0,q_b<1/2\). Indeed both endpoint momenta lie strictly inside the centered interval, and intermediate positions are positive linear combinations of the two endpoint vectors, with coefficients \(\sinh((b-i)h)/\sinh(bh)\) and \(\sinh(ih)/\sinh(bh)\), \(h=\log\lambda\), whose sum is at most one. This also fixes the physical lift on which the detector is imposed. The same interpolation gives a uniform bound \(<1/4\) in both coordinates at every interior vertex \(1\le i\le b-1\), for *any* endpoints in the closed centered square: the maximum coefficient sum is \((\sinh((b-1)h)+\sinh h)/\sinh(bh)<1/2\).

Let \(H=1_{[-1/2,1/2)}\). For \(0<\epsilon<1/4\) define the real trapezoid \(h_\epsilon\) as the convolution of \(1_{[-1/2+\epsilon/2,\,1/2-\epsilon/2]}\) with the mass-one uniform box on \([-\epsilon/2,\epsilon/2]\). Its values are in \([0,1]\), it is one on \([-1/2+\epsilon,1/2-\epsilon]\), and zero at the endpoints. A product of two profiles of \((q_0,q_b)\) is transported by the native coordinate change above and periodized on \(\mathbb T^2\). In the proof we use products supported in the original blank; in particular \(W_b=H\otimes H\) and \(V_b=h_{1/8}\otimes h_{1/8}\), where these products always include this transport and periodization.

For a product \(f(q_0)h(q_b)\) its Fourier coefficient at \(\ell=(k,n)\) is
\[
 D_b^{-1}\widehat f(\xi_0)\widehat h(\xi_b),\qquad
 \xi_0=k+a_b n/D_b,\quad \xi_b=-n/D_b .
 \tag{2}
\]
Use \(n=n_0+D_b v,\ k=k'-a_b v,\ 0\le n_0<D_b\). For each fixed \(n_0\), the two variables are independent translated unit grids, \(k'+a_b n_0/D_b\) and \(-v-n_0/D_b\); averaging over \(n_0\) is normalized. Their integer carrier directions are \(e_1\) and \(A^{-b}e_1=(a_b,-D_b)\), up to sign. In particular
\[
 \ell=\xi_0 e_1+\xi_b A^{-b}e_1 .
 \tag{3}
\]
The trapezoid satisfies \(|\widehat h_\epsilon(t)|\le C\min(1,(1+|t|)^{-1},\epsilon^{-1}(1+|t|)^{-2})\). Hence its absolute sum on any translated unit grid is at most \(C(1+\log(1/\epsilon))\). Products have the product norm bound by (2); notably \(\|V_b\|_{\mathcal A}\le C\) uniformly in \(b\). The sharp cylinder has finite-group norm \(O(m^6)\) by [logarithmic blank suppression](physical_logarithmic_blank_winding_suppression_2026-12-04.md), §5. For tapers with widths at least \(\epsilon\), the sum of absolute two-dimensional coefficients with \(\max(|k|,|n|)>T\) is at most \(C D_b(1+\log(1/\epsilon))/(\epsilon T)\) once \(T\gg D_b/\epsilon\). Indeed then (2) forces either \(|\xi_0|\) or \(|\xi_b|\) to exceed \(cT/D_b\), and one uses the square tail in that variable and the translated-grid logarithmic bound in the other.

## 2. Removing the exactly sharp edges at the finite mesh

Put \(Q=2a_g\) and \(M=2u_{2g}=Q(2u_g)\). Then \(Q\asymp\lambda^g\), \(M\asymp Q^2\). The exact \(q\)-grid of \(G_m\) has mesh \(1/M\): \(L^{4g}-I=M L^{2g}\left(\begin{smallmatrix}0&-2\\-1&0\end{smallmatrix}\right)\), which gives \(q\in M^{-1}\mathbb Z/\mathbb Z\) and \(p\in(2M)^{-1}\mathbb Z/\mathbb Z\). In a blank each unwrapped \(q_b\) is the corresponding torus endpoint reduced into the half-open interval, so these mesh statements apply to both profile coordinates without omitting their boundary conventions.

Consider a single specified \(q\)-line at either endpoint of either mark, with the two sharp blank constraints. After reciprocal rooting if required, it is an exact finite Fourier filter for the secondary endpoint. Its one-dimensional DFT on the \(M\)-cycle has moduli \(1/M\) and traverses complete rank-one \(Q\)-cycles because \(Q\mid M\). By **Transfer**, §3, the total selected signed mass is \(O_D(N^{-D})\) with \(b=C_D\log(2N)\). One may include additional polynomial-Wiener factors of either mark: an additional primary factor changes its Wiener cost, and a secondary factor only translates the relative cycle mode-by-mode. No pointwise smallness at the nearly scalar mode is assumed. This argument includes intersections with a second such line, since that filter has finite Wiener norm one.

Set \(\epsilon_{\mathrm f}=1/(10M)\). The two products \(W_b\) and \(h_{\epsilon_{\mathrm f}}\otimes h_{\epsilon_{\mathrm f}}\) agree everywhere on the finite grid except possibly on the two lines at \(q=-1/2\), on which the tapered product vanishes. Accordingly in the bilinear expression the sharp product can be replaced on each mark by the fine product at negligible signed cost. The replacement uses line inclusion–exclusion, not an estimate of the count of grid points.

Next take \(\epsilon_-=N^{-K}/Q\) for a sufficiently large fixed \(K\). Each \(h_{\epsilon_{\mathrm f}}\) may be replaced by \(h_{\epsilon_-}\) at negligible signed cost. The difference profile is supported in edge strips of width \(\epsilon_-+\epsilon_{\mathrm f}\), has bounded variation, and has derivative variation \(O(M)\). Its Fourier envelope is
\[
 C\min(\epsilon_-+\epsilon_{\mathrm f},\, (1+|\xi|)^{-1},\,M(1+|\xi|)^{-2}).
 \tag{4}
\]
Use (2), taking this difference as the secondary carrier. Within \(|\xi|<2Q\), its total Fourier mass costs at most \(CQ(\epsilon_-+\epsilon_{\mathrm f})\); use the crude \(N^2\) mixed bound and the polynomial common-mask and companion Fourier costs. Taking \(K\) large absorbs those costs. Outside that range, partition into complete blocks of \(Q\) consecutive carrier integers (with endpoints adjusted by at most \(O(Q)\), at the same low-frequency cost). The positive average in **Transfer**, (3), bounds each block by its length times the envelope maximum times the averaged bound. Summing those lengths times maxima costs \(O(1+\log M)=O(N)\) by (4); the independent companion sum and primary norm are polynomial. Choose \(b\) large enough for the prescribed accuracy. All the remaining products after this step have smooth profiles, so (2) applies with absolute convergence.

## 3. Isolating the moderate and transition contributions

Set \(\epsilon_+=N^K/Q\), enlarging \(K\) to meet the conditions below. Write each \(h_{\epsilon_-}=H_++P\), where \(H_+=h_{\epsilon_+}\) and \(P=h_{\epsilon_-}-h_{\epsilon_+}\). Then \(P\) vanishes near the central value \(q=0\), is supported within \(\epsilon_+\) of an edge, and obeys
\[
 |\widehat P(\xi)|\le C\min\left(\epsilon_+,\,(1+|\xi|)^{-1},
                      \epsilon_-^{-1}(1+|\xi|)^{-2}\right).
 \tag{5}
\]
The absolute grid sum in (5) is \(O_K(\log(2N))\): split at \(1/\epsilon_+\) and \(1/\epsilon_-\). A mark with both factors \(H_+\) is moderate for **Transfer**, §4: for \(T=cQ N^{-K_{\mathrm{sc}}}\) the two-dimensional tail derived from (2) is smaller than any required polynomial order by taking \(K\) sufficiently large, since \(D_b\) is polynomial in \(N\). When the opposite mark contains \(P\), its mask is zero on the central neighborhood in the scalar support. The moderate term therefore pairs with it at cost \(O_D(N^{-D})\). The product of two moderate marks equals \(\mathcal M(V_b,V_b)+O_D(N^{-D})\): expand each moderate mark as \(V_b\) plus its difference, which vanishes near the center and is itself moderate when used as the secondary expansion. Finally \(|\mathcal M(V_b,V_b)|\le C\) by the uniform second-singular-value bound of **Transfer**, §2, and bounded Wiener norms. The only terms still at issue have a \(P\) on each mark.

For such a term choose a designated \(P\) on each mark. If a mark has two \(P\)'s, it is supported near a corner of the real parallelogram. If its companion is \(H_+\), split it as \(h_c+(H_+-h_c)\), where \(h_c=h_\eta\) at a polynomially small \(\eta=N^{-K_c}\). The second term is also corner-supported, as \(\eta>\epsilon_+\) for large \(N\). Section 4 proves that all terms with at least one corner contribute \(O_D(N^{-D})\); the only term left has one \(P\) and one \(h_c\) on each mark. Its direct Wiener cost would give \(O_D(\log^4(2N))\) by the second-singular-value estimate. Section 5 will instead make this last term negligible.

## 4. Corner terms and a genuine shifted blank

Let \(c\) be an exact corner with \(q_0=\sigma/2,\ q_b=\sigma'/2\), \(\sigma,\sigma'\in\{-1,1\}\). Its two momenta are \((a_b\sigma-\sigma')/(2D_b)\) and \((\sigma-a_b\sigma')/(2D_b)\). Thus on the torus \(L^bc=-c\) when \(\sigma'=\sigma\), and \(L^bc=c\) when \(\sigma'=-\sigma\). The interior vertices of either signed repeat are within \((-1/4,1/4)^2\) by the interpolation of §1. A point in the two \(\eta\)-collars has a lift at distance \(O(\eta)\) from one \(c\), since the inverse endpoint change has uniformly bounded norm. For any fixed \(r>0\), if \(\lambda^{(r+1)b}\eta=o(1)\), that point has a genuine unwrapped clean blank through clocks \(rb+1,\ldots,rb+b-1\). At the left of that interior interval reduce the close real lift to its centered representative; all subsequent real points stay in the centered square with margin, so there are no intervening deck changes. The exact corner's excluded endpoints are not imposed.

Make this corner mark primary (by reciprocal rooting if needed). Its old mask pulled back to the shifted block has the same finite Wiener norm; its support suffices for the exact projection of **Transfer**, §1. The opposite mark has a designated \(P\) as one carrier. For fixed companion index and fixed shear residue of (2), let \(L_*=\lfloor QN^{-K_*}\rfloor\) with \(K_*>K\) by a sufficiently large polynomial-loss margin. Frequencies \(|\xi|\le 2L_*\) cost \(O(\epsilon_+L_*)\) before the polynomial losses and are negligible. For larger frequencies, split into dyadic intervals on either side up to \(Q\), then into complete \(Q\)-blocks. A fragment can be dominated by a full interval of comparable length, at most doubling the envelope cost; all intervals used below have length at least a fixed multiple of \(L_*\). Choose the fixed integer \(r\) so large that every retained clock in the new interior block has \(a_{|i+rb+1-j|}\gg Q/L_*\) for either original carrier endpoint \(j=0,b\); this is possible since \(a_k\asymp\lambda^k\). Now choose \(K_c\) after \(r\) for the corner approximation just used. **Transfer**, §3, applies to every partial interval and every complete cycle, with arbitrary affine phase offsets from companion frequencies. Summing length times the envelope over these bands costs at most \(O(1+\log M)\), using (5); the companion and primary factors have polynomial Wiener costs. The averaged bound has the same exponential in the retained logarithmic length, with a constant independent of this cutoff and of clock starts. Taking the original \(C_D\) large suppresses the total to \(O_D(N^{-D})\). Dependence of \(r,K_c\) on \(b/\log(2N)\) only affects fixed constants: product norms are \(O_D(N^2)\) (or \(O(N^6)\) for the original sharp mask), and clock indices remain \(O_D(\log N)\).

## 5. Reflection eliminates the final two single-edge terms

Suppose the primary mark is \(P\otimes h_c\) or \(h_c\otimes P\) with designated endpoint \(j\in\{0,b\}\), and the other mark has designated endpoint \(k\in\{0,b\}\). We refine (5) by using the anisotropy of the two carrier directions and then reflecting the actual primary blank, without reflecting the quantum evolution.

**Short scalar support.** Fix in advance \(b_0=\lceil C'_D\log(2N)\rceil\) sufficient for **Transfer**, §4, independently of the longer full \(b\). The primary mask vanishes whenever its one designated \(q_j\) is close to zero. It is supported in the short genuine blank starting at \(t_0=0\) if \(j=0\), or \(t_0=b-b_0\) if \(j=b\). In the new common coordinate the designated coordinate is a short blank endpoint. Thus the scalar support of **Transfer**, (4), kills the primary mask in this short block. It suffices that the *actual rotated* secondary coset be small. By (3) it is represented, up to the reciprocal sign and reduction modulo \(Q\), by
\[
 A^{t_0}\ell=\xi_k A^{t_0-k}e_1+
              \xi_{\mathrm{other}} A^{t_0-\mathrm{other}}e_1.
\]
Since \(|t_0-k|\le |j-k|+b_0\), short transparency applies when
\[
 |\xi_k|\le T_*=Q\lambda^{-|j-k|}N^{-K_s},
 \qquad |\xi_{\mathrm{other}}|\le N^J,
 \tag{6}
\]
where \(K_s\) is independent of the full \(b\). Indeed choose \(K_s\) larger than the short scalar threshold exponent plus \(b_0\log\lambda/\log N+O(1)\). The contribution from a companion frequency of size \(\le N^J\) after rotation is \(O(N^J\lambda^b)=o(QN^{-K_{\mathrm{sc}}})\) for every fixed \(J\). The exponent \(J\) may therefore be chosen after \(K_c\) to make the tail of \(\widehat h_c\) negligible, without affecting \(K_s\).

**Refined edge scale.** Choose constants \(K_2>K_1>K_s\) with the differences exceeding the fixed polynomial losses in the proof, and put
\[
 \epsilon_*=N^{K_1}\lambda^{|j-k|}/Q .
\]
Choose the full \(b/\log(2N)\) large compared with these constants and with \(b_0/\log(2N)\). We may then choose \(K\) in §3 so that \(\epsilon_-<\epsilon_*\le\epsilon_+\) for both possibilities \(|j-k|=0,b\). Split
\[
 P=P_*+P_{\mathrm{out}},\qquad
 P_*=h_{\epsilon_-}-h_{\epsilon_*},\quad
 P_{\mathrm{out}}=h_{\epsilon_*}-h_{\epsilon_+}.
\]
Both parts still vanish near \(q=0\). For a secondary \(P_{\mathrm{out}}\) with the companion \(h_c\), the Fourier tail outside (6) is negligible: the carrier tail is \(O((\epsilon_*T_*)^{-1})=O(N^{K_s-K_1})\) times the companion sum, and the companion tail \(O((\eta N^J)^{-1})\) can be made arbitrarily small. These are sums over the independent translated grids in (2), not a two-dimensional Euclidean cutoff with a \(D_b\) loss. The moderate part is killed by short scalar support on the other mark, no matter whether its designated edge factor is \(P\) or \(P_*\). By reciprocity all terms with \(P_{\mathrm{out}}\) are negligible. It remains to pair \(P_*\) with \(P_*\), with companions \(h_c\) on both marks.

**A more distant clean block.** If \(j=k\), take a block of length at least \(b/5\) (up to integer rounding) in the far half of the original primary blank, with distance at least \(b/3\) from \(k\) on its retained clocks. For example the intervals in \([b/2,3b/4]\) if \(j=k=0\), or \([b/4,b/2]\) if \(j=k=b\), have this property before the usual \(O(\log N)\) trim; choose the full \(b\) so the retained portion still has the required fixed proportion up to a harmless change of constants.

For \(j\ne k\) set \(R(q,p)=(-q,p)\). Then \(RLR=L^{-1}\) exactly. At the selected boundary point \(z=L^j d\), the torus distance between \(Rz\) and \(z\) is at most \(2\epsilon_*\) because \(q_j\) is within \(\epsilon_*\) of \(\pm 1/2\). If \(j=0\), it follows for \(1\le v<b\) that \(L^{-v}z\) is within \(C\lambda^b\epsilon_*=o(1)\) of \(R L^v z\) on the torus. If \(j=b\) use the same identity in the reversed direction, so \(L^vz\) is within that error of \(R L^{-v}z\). The reference points on those interiors are uniformly in \((-1/4,1/4)^2\) by §1, and the reflected reference points follow the actual linear dynamics there. Starting at the first chosen interior vertex, choose the small real lift of the difference; it continues by the corresponding linear steps and stays small throughout the segment. Hence in that reflected segment the **actual** trajectory has no deck change. This is a statement about a displacement blank, not a change in the map or in \(\beta\).

For \(j=0,k=b\) use a portion in times \([-3b/4,-b/2]\). For \(j=b,k=0\) use one in \([3b/2,7b/4]\). In either case the retained block can have length a fixed positive fraction of \(b\) and all its clocks have distance at least \(3b/2\) from \(k\). These choices allow negative recuts, operation by \(A^t\) modulo \(Q\) being unambiguous, with \(a_{-n}=a_n\). In both the matched and unmatched cases the full \(b\) can be chosen so all retained frequencies \(a_{|i+t-k|}\gg \lambda^{|j-k|}N^{K_2}\). The \(b_0\) used in (6), and hence \(K_s,K_1,K_2\), were fixed before this full length; there is no threshold depending on that same longer window in this comparison.

Now apply the carrier band argument of §4 with \(L_*=\lfloor Q\lambda^{-|j-k|}N^{-K_2}\rfloor\). The low carrier costs \(O(\epsilon_*L_*)=O(N^{K_1-K_2})\), and every middle interval has the partial quadrature hypothesis by the distance just established. Outer complete cycles, polynomial extraction factors, and the independent companion sum are handled exactly as in §4. The resulting \(P_*h_c\)-against-\(P_*h_c\) contribution is \(O_D(N^{-D})\). This proves (1) after recombination.

The parameter order is: fix \(D\) and polynomial loss margins; choose \(b_0\), the short scalar threshold, and \(K_s,K_1,K_2\); choose the full \(b/\log(2N)\); then take \(K\) for \(\epsilon_\pm\), the corner clock \(r\), \(K_c\) for \(\eta\), and \(J\) for the companion tail. All these choices are fixed as \(N\to\infty\). The powers in the coarse polynomial Fourier costs are uniform in these choices, which can affect the constants. An [exact integer replay](../../computations/verification/physical_sharp_half_lag_replay.py) checks the Pell seam identities, corner period and sampled reflected interior geometry. The proof does not depend on these finite checks.

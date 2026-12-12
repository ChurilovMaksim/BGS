# All feasible separated transpositions: the whole completed union is o(N)

12 December 2026. **BGS-TRACE-612.** Companion to the [exponential cap theorem](physical_native_exponential_cap_completion.md) (X). The rebase method for a *single* completed transposition also uses the normalized axis change in the [moving stable wall](physical_native_triangle_movable_wall.md) (T). It dispenses with critical quantum jets, critical classical derivatives and moving-anchor finite differences for the elementary version. Keep X's exact physical map, coefficients, good sources, canonical least-midpoint indexing and \(C,D,E=D\setminus C\) definitions. This addendum covers all feasible transposition orders at a common separation, not arbitrary permutations or close cuts.

## 1. Statement

Use fixed \(\tau=10^{-80}\), odd \(N\to\infty\), \(a_*N\le m\le b_*N\), \(h=1/(2\pi N)\), \(\gamma=4/5\). Fix \(C_*\) sufficiently large for the uniform observation precision. Unlike X, use the common auxiliary ceiling
\[
 S_+=2\left\lceil \frac12\sqrt{\frac{b_*N}{40C_*\log N}}\right\rceil,\quad
 J=\lceil C_* S_+\log N\rceil,\quad L=20J,\quad
 R=2\left\lfloor\frac{m}{4L}\right\rfloor .
\tag{1}
\]
Then \(2S_+L\ge b_*N\); every feasible order \(s\) of disjoint transpositions satisfies \(s\le S_+\), and the largest admissible even order is \(R\asymp\sqrt{N/\log N}\). All \(2\le s\le R\) even are included, with no extra order cutoff. The same \(J,L\) and the same good-source definition apply at every order.

Take \(\kappa d=2\pi\), \(M=\lfloor N^{1/8}\rfloor\), \(\Delta=\sqrt{M h}\). At every transposition take \(d\Delta\le |u|\le2d\Delta\) in the ordinary normalized product chart, cap \(C\) given by \(|v|\le\kappa\Delta\), completion \(D\) running from the exact lower cap action \(l\) to \(l+2\pi\lceil(r-l)/(2\pi)\rceil\) in \(z=j/h\), and \(E=D\setminus C\) as in X. No separate area clip is present. Use \(\mathscr C_s,\mathscr D_s\) for the corresponding all-cap and all-completed rooted pair sets at order \(s\), and write \(\mathscr C_{\rm all},\mathscr D_{\rm all}\) for their unions over all feasible orders. Distinct orders and distinct sliver patterns are disjoint by the common-clock, common-goodness proof in X §3. These are literal inclusions and disjoint unions in the actual trace expansion.

Then
\[
 \boxed{
 \sum_{\substack{2\le s\le R\\s\text{ even}}}|W(\mathscr D_s)|
   \le C N^{4/5}=o(N),\qquad
 |W(\mathscr D_R)|\le\exp\big((-3/5+o(1))R\log N\big).
 }
\tag{2}
\]
The first bound still holds for the finer sum of absolute values over matchings, ordered gaps and exterior clock placements, with the complex source-root sum at each such schedule taken **before** its magnitude. It is not a bound for sums of termwise magnitudes. The inner family satisfies
\[
 \boxed{ W(\mathscr C_{\rm all})=(1+o(1))\Lambda_{\rm all},
 \qquad
 \log\Lambda_{\rm all}=(3/8+o(1))R\log N ,}
\tag{3}
\]
where the relative error can be complex and the following main term is strictly positive:
\[
 \Lambda_{\rm all}
  =e^{mP_h}m\sum_{\substack{2\le s\le R\\s\text{ even}}}
       P_s\,\frac{(m^2 h H_M)^s}{(s+1)!},\quad
 P_s=\prod_{j=1}^{2s-1}\left(1-\frac{2sL-j}{m}\right),
 \quad H_M=2\int_d^{2d}\frac{\sin(\kappa M t)}t\,dt .
\]
For every feasible order, each prescribed \(E\)-pattern \(A\subseteq[s]\) has the signed asymptotic \((-1)^{|A|}(1+o(1))\) times the corresponding single-order summand, uniformly. The positive mass comparisons of X §7 hold with these common gaps too.

In particular,
\[
 \begin{split}
 W(\mathscr D_{\rm all}\setminus\mathscr C_{\rm all})
      &=-W(\mathscr C_{\rm all})+O(N^{4/5}),\\
 W(\mathscr U\setminus\mathscr D_{\rm all})
      &=|\operatorname{Tr}U_N^m|^2+O(N^{4/5}),\\
 W(\mathscr U\setminus\mathscr C_{\rm all})
      &=-\Lambda_{\rm all}(1+o(1)),
 \end{split}                                                     \tag{4}
\]
where \(\mathscr U=({\rm Fix}\,F^m)^2\) is the full ordered pair set. The first equality is a localized cancellation to **sub-Heisenberg additive precision**, not a comparison of two bare leading asymptotics. The last equality uses the exact trace identity (7.8) of [the odd trace identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) and unitarity only after proving (3). There is no lower bound for the full trace; there is no assertion that each remaining term is negative. The second equality removes a selected completed union at \(o(N)\) cost but does not estimate its exterior independently.

## 2. A single completed row: elementary rebase estimate

Use the \(C^{1,\gamma}\) product charts and mixed classical estimate (5) in the [natural intrinsic cell](physical_native_natural_intrinsic_cell.md), denoted B. In any small chart the four-corner observable of \(\phi\) on a rectangle of side lengths \(U,V\) is bounded by
\[
 C(U V^\gamma+V U^\gamma).
\tag{5}
\]
The normalized chart satisfies \(\log\rho_a=D_\phi\). Put \(\delta_N=\Delta^{1+\gamma}\). On the cap and its full completion, \(\rho_a=1+O(\delta_N)\), and a vertical movement \(O(\Delta\delta_N)\) at fixed horizontal coordinate \(O(\Delta)\) changes \(\log\rho_a\) by \(O(\delta_N^{1+\gamma})\) by (5) on the intervening strip. Since \(\gamma(1+\gamma)>1\), this is \(O(\delta_N\Delta)\).

The key improved estimate for the actual local integral in X (7) is
\[
                   \boxed{|I_D|\le C h M\Delta^{2+\gamma}.}   \tag{6}
\]
Here the representative density is at the common long resolution \(S_+\), not only the fixed-order law. Its deviation from area is \(O(S_+\log N/N^2)=O(N^{-3/2}\sqrt{\log N})=O(\Delta^{2+\gamma})\). The actual quantum correction differs from one by \(O(h\Delta^\gamma+h^2\log N)=O(\Delta^{2+\gamma})\) by the original first-jet Hölder bound and the sup/tail split of the [intrinsic chart](physical_native_four_switches_intrinsic_cell.md) (13). No stronger regularity of that jet is needed. The dimensionless row length is \(O(M)\), so replacing the two densities and this correction by one costs \(O(M\Delta^{2+\gamma})\) in \(I_D/h\).

At a fixed base \(a\), set \(u=\Delta t,\ t\in I=[d,2d]\) or \([-2d,-d]\), \(w=v/\Delta\), \(z=j_a(\Delta t,\Delta w)/h\). Put \(D_a(t,w)=\log\rho_a(\Delta t,\Delta w)\). The geometric mean to horizontal-average ratio in X §5 has expansion
\[
 \frac{\sqrt{\rho_a(\Delta t,\Delta w)}}{\int_0^1\rho_a(\alpha\Delta t,\Delta w)d\alpha}
 =1+\tfrac12D_a(t,w)-\int_0^1D_a(\alpha t,w)d\alpha
                  +O(\delta_N^2).
\]
The constant integrates to zero on every completed action interval; the total quadratic cost in \(I_D/h\) is \(O(M\delta_N^2)=O(M\delta_N\Delta)\). The linear part is exactly
\[
 \int_0^{1/2}
 \left[D_a(t,w)-D_a((1-\alpha)t,w)
               -D_a(\alpha t,w)+D_a(0,w)\right]d\alpha .
\tag{7}
\]
Each of the two differences of horizontal endpoints has sup \(O(\delta_N)\). We compare their integrals over \(a,t,z\) with measure \(dm_0(a)\,dt/|t|\,e^{-iz}dz\) on the completed action intervals. Only a fixed \(\alpha\) is needed below; estimates are uniform.

### 2.1 Exact measure-preserving horizontal rebase

If \(a'=\Psi_a(u_*,0)\), the two normalized product coordinates are related by
\[
 u'=c(u-u_*),\quad v'=c^{-1}\int_0^v\rho_a(u_*,r)\,dr,\quad
 \rho_{a'}(u',v')=\rho_a(u,v)/\rho_a(u_*,v),
\tag{8}
\]
where \(\partial_u\Psi_a(u_*,0)=c e^u(a')\). This follows from the separated coordinate changes and both axis density normalizations. In particular any horizontal difference of log densities is invariant, and the oriented action on the same rectangle is unchanged. For \(|u_*|\lesssim\Delta\), **\(c=1+O(\Delta)\)**, stronger than a generic transverse Hölder estimate. Indeed on the horizontal axis \(\partial_u\Psi=Ae^u,\ \partial_v\Psi=B_1e^s,\ AB_1=1\). The backward contracting-pair formula \(B_1(a)/B_1(a')=\exp(\sum_{i<0}[\phi(F^ia')-\phi(F^ia)])\) gives \(1+O(|u_*|)\) by Lipschitz \(\phi\) and geometric contraction. Thus \(c=A(a')=1+O(\Delta)\). This is the same normalized-axis calculation used in T.

Choose \(u_*=(1-\alpha)\Delta t\) in (8) when rebasing the **first** difference in (7). To see the correct measure preservation, use a smooth partition of unity supported inside fixed product patches \(\Psi_*(\xi,\eta)\). Let \(\rho_*\) be the area density, \(B_*(a)>0\) the vertical frame scale \(\partial_\eta\Psi_*=B_* e^s\), and
\[
 Y(\xi,\eta)=\int_{\xi_0}^{\xi}\rho_*(s,\eta)\,ds,\qquad
 \ell=\Delta t B_*(a).
\]
On the horizontal axis through \(a\), its normalized \(u=(Y-Y_a)/B_*(a)\) by the tangent condition and the axis normalization. Thus \(dm_0(a)\,dt/|t|=dY_a\,d\eta\,d\ell/|\ell|\) by Fubini, first changing \(t\) at fixed base. The shear \((Y_a,\ell)\mapsto(Y_a+(1-\alpha)\ell,\ell)\) preserves this measure exactly. It gives the new \(t'=ct=t B_*(a)/B_*(a')\). No derivative of the transverse scale is taken, and there is no assertion that a fixed-\(t\) rebase preserves area by itself. The cutoff changes by \(O(\Delta)\), and the two \(t'\)-domains differ only in \(O(\Delta)\) strips at the endpoints of the sign interval, because \(c=1+O(\Delta)\) in both directions. Each difference in (7) has integrated absolute bound \(O(M\delta_N)\) at fixed base and width. These changes therefore cost only \(O(M\delta_N\Delta)\).

### 2.2 Comparison of inverses and ceiling seams

In the new variables the rebased first difference in (7) is \(D_{a'}(\alpha t',w')-D_{a'}(0,w')\). Its **whole horizontal action interval** starts at \(-(1-\alpha)t'\) and ends at \(\alpha t'\), not at zero. At fixed \(z\) the dimensionless phase divided by \(M\) on this whole interval is \(t'w'+O(\delta_N)\), and on the comparison interval \([0,t']\) it is \(t'w+O(\delta_N)\). Since \(|t'|\ge d\) on the common domain, the inverse arguments differ by \(O(\delta_N)\) in scaled units, or \(O(\Delta\delta_N)\) physically. The difference of the two strip amplitudes therefore costs \(O(\delta_N^{1+\gamma})=O(\delta_N\Delta)\) by (5). Integration over the \(O(M)\) action length costs \(O(M\delta_N\Delta)\).

By (8) the transformed cap walls satisfy \(w'_\pm=\pm\kappa+O(\Delta)\) since \(c=1+O(\Delta)\) and \(\rho_a=1+O(\delta_N)\). Thus the two cap endpoints in dimensionless action differ by \(O(M\Delta)\) from their comparison values. Here \(M\Delta\to0\). At the same ceiling count the translated intervals differ by total length \(O(M\Delta)\), costing \(O(M\Delta\delta_N)\). The count can change by at most one and only within \(O(M\Delta)\) of an integer multiple of \(2\pi\) in the **unrebased** cap width at the new base. At fixed \(a'\) this width has derivative in \(t'\) with modulus between \(c_1M\) and \(c_2M\), by the integral of the positive density at the moving endpoint. There are \(O(M)\) seams, so their total affected \(t'\)-measure is \(O(M\Delta)\). One extra period costs \(O(\delta_N)\) even by absolute values. No derivative of the rebased wall as a function of \(t'\) is required. The same bounds hold for the negative branch by sorting the action endpoints. Combining these estimates proves (6).

## 3. From a single row to every feasible order

The actual-\(h\) transfer proof of X §4 with \(S_+\) in the observation precision and \(s\le S_+\) in the number of transpositions gives, for every feasible even \(s\), formula X (9) with \(S\) replaced in the product and packing by \(s\), and cumulative absolute error \(O(N^{-10S_+})\) even after all orders are summed. All diameters and wall widths are polynomial in \(N\), the same \(4s\) separated observations are used, and every scheduling error \(O(N^{-20S_+})\) is paid before any local signed comparison. This also applies to the sum of magnitudes of signed source-root subtotals at fixed matching and schedule by taking absolute values after the individual formula X (8).

At \(M=\lfloor N^{1/8}\rfloor\), \(M\Delta^{2+\gamma}=O(N^{-11/10})\). By (6), \(z_D=m^2|I_D|/2=O(N^{-1/10})\). The packing factors are at most 1, so the entire completed variation is bounded by
\[
 C m\sum_{s\ge2}\frac{z_D^s}{(s+1)!}+O(N^{-10S_+})=O(N^{4/5}).
\]
At \(s=R\), \(\log((R+1)!)=(1/2+o(1))R\log N\), giving the exponential upper bound in (2). The single-pair estimate (6) is for the integral against the physical-resolution representative under which every factor has separated; no unstructured polynomial error is multiplied by an exponential schedule count.

For the caps and added strips use X (10)–(11) with the same \(M\). Uniformly in every feasible \(s\), \(s M^2\delta_N=O(S_+N^{-43/80})=o(1)\). Hence the relative errors after all powers tend to zero uniformly. Even at the last feasible packing the additive \(N^{-10S_+}\) is negligible relative to the main coefficient: \(P_s\ge m^{-(2s-1)}\), \((s+1)!\le (C\sqrt N)^{s+1}\) and \(m^2 h H_M\asymp N^{7/8}\) suffice. The main terms are strictly positive in the all-cap case, so summation preserves the relative estimate. This proves the claimed all-order and pattern assertions.

To determine the growth in (3), write \(z_C=m^2 h H_M\asymp N^{7/8}\). The upper bound \(P_s\le1\), together with \(z_C/(R+1)\to\infty\), bounds the sum by \(C m R z_C^R/(R+1)!\). For the lower bound choose \(s=2\lfloor (1-1/\log N)R/2\rfloor\), not necessarily the maximally packed \(R\). Then \(1-2sL/m\ge1/\log N\), so \(\log P_s\ge -(2s-1)\log\log N=o(R\log N)\) in the sense that the possible loss is lower order. Also \(s/R\to1\). The two logarithmic bounds give (3). Estimating \(P_R\) by a fixed exponential lower bound would not be justified if the unused gap vanishes; the near-maximal choice avoids this issue.

## 4. Optional scale range and critical sharpening

For \(1\le M=o(N^{1/6})\) the same elementary calculation gives
\[
 \sum_{s\ {\rm feasible}}|W(\mathscr D_s)|
       \le C N^{1-\gamma} M^{4+\gamma}
       = C N^{1/5}M^{24/5}=o(N).
\tag{9}
\]
Indeed \(z_D=O(N M\Delta^{2+\gamma})=O(N^{-\gamma/2}M^{(4+\gamma)/2})=o(1)\), and \(M\Delta=o(1)\). The formula also retains the finer aggregate by signed schedules. For the cap asymptotics in this wider range one can improve X (10) by one elementary oscillatory estimate: write \(\delta_N=\Delta^{1+\gamma}\). Over a full \(z\)-turn the vertical displacement is \(O(\Delta/M)\); by (5) the variation of the geometric mean to horizontal-average ratio is \(O(\delta_N M^{-\gamma})\). Over \(O(M)\) turns and one remainder the total is \(O(\delta_N M^{1-\gamma})\). Each bare cap endpoint phase is \(M(\pm\kappa t+p_\pm(t))\) with \(|p_\pm|+|p_\pm'|=O(\delta_N)\) by the fundamental theorem of calculus and \(\rho-1=O(\delta_N)\); integration by parts once in \(t\) bounds its error against \(dt/|t|\) by \(O(\delta_N)\). The quantum and representative errors are smaller. Thus \(I_C=2h H_M+O(h\delta_N M^{1-\gamma})\), and the analogous negative leading term of \(I_E\) follows since \(M\delta_N\Delta\le C\delta_N M^{1-\gamma}\). Multiplication by \(S_+\) of the relative error \(O(\delta_N M^{2-\gamma})\) is still \(o(1)\): it is \(O(N^{-\gamma/2}M^{(5-\gamma)/2}/\sqrt{\log N})\). For \(M\to\infty\) the absolute-mass comparison of X §7 still holds, and \(\log\Lambda_{\rm all}=R(\log(N/M)-\log R+o(\log N))\). In particular for \(M=N^{\alpha+o(1)}\) within this range the positive coefficient has exponent \(1/2-\alpha+o(1)\) in units \(R\log N\).

At the named \(M=\lfloor N^{1/8}\rfloor\), the optional [critical](physical_native_intrinsic_cell_two_graphs.md) **classical** estimate \(\delta_N=C\Delta^2\log^2N\) for \(\rho-1\) improves (6) to \(|I_D|/h=O(M\Delta^3\log^2N)\). Repeating §2 works because the inverse shift contributes \(O(\delta_N\Delta)\) when using (5) on its thin strip with the following explicit estimate: \(U\lesssim\Delta,\ V\lesssim\Delta\delta_N\), so \(UV^\gamma+VU^\gamma\lesssim\Delta^{1+\gamma}\delta_N^\gamma\le C\Delta\delta_N\) since \(\gamma=4/5\). Equivalently use the critical mixed-area modulus directly. The true quantum error \(O(h\Delta^{4/5}+h^2\log N)\) is \(O(\Delta^3\log^2N)\) at this \(M\). Thus \(z_D=O(N^{-3/16}\log^2N)\) and the completed variation is \(O(N^{5/8}\log^4N)\). No critical Gaussian regularity is being asserted or required for this step.

## 5. Scope

The order ceiling in (1) is only a way to choose the common observation spacing so that every admissible size at that spacing is covered. The result does not treat arbitrary permutations, general metric walls or cuts closer than \(L\). The small added part at one selected row can carry the opposite signed subtotal of the entire inner family while having vanishing relative **absolute** mass. The full union of added patterns need not have vanishing relative mass. No inference from these signed family estimates to a full form factor or Sine₂ law is made.

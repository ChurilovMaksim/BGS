# The true unheated Floquet eigenspaces de-mark the eigenlabel law in total variation

Keep the original fixed-coupling, unheated deterministic \(U_N\), its eigenangles \(\theta_j\) (radians), and the one actual frozen Hermitian Planck field \(H_N\) with continuous limiting probability \(\mu\), as in ab222a07 and 28a12f7a. Write \(\tau=\mathrm{Tr}/N\), physical normalized HS norm \(\|\cdot\|_2\), and \({\cal E}_U X=\sum_\lambda P_\lambda X P_\lambda\) for the conditional expectation onto the entire physical Floquet commutant. The sum is over *distinct* eigenvalues with their full spectral projections. No choice of basis within a multiple eigenvalue is part of this definition.

**Static theorem, no clock, heat, or resampled mark.** For every fixed bounded real or complex \(f\) continuous \(\mu\)-almost everywhere, and also for every polynomial \(f\),
\[
 \big\|{\cal E}_U f(H_N)-\mu(f)I\big\|_2\longrightarrow0.                      \tag{1}
\]
For the unheated eigenbasis source law this has the following uniform strengthening. Put \(F_\mu(x)=\mu((-\infty,x])\). Then
\[
 \sup_{(\psi_j)\ {\rm eigenbasis\ of}\ U_N}\frac1N\sum_j
 \sup_{x\in\mathbb R}
 \left|\,\langle\psi_j,{\bf1}_{(-\infty,x]}(H_N)\psi_j\rangle-F_\mu(x)\right|^2
       \longrightarrow0.                                                     \tag{2}
\]
Convergence is in probability and on the \(41\)-power tower almost surely under **any** coupling of the fields. Thus a relative-density-one family of actual individual Floquet eigenstates has full one-date energy-distribution CDF tending uniformly to \(\mu\), in every eigenbasis including those selected after seeing the field. This is not a worst-individual-state claim.

For a fixed Borel continuity set \(B\) of positive \(\mu\)-mass, let
\[
 \pi_j(B)=\frac{\langle\psi_j,{\bf1}_B(H_N)\psi_j\rangle}
                    {\mathrm{Tr}\,{\bf1}_B(H_N)} .
\]
This is the actual law of the unheated eigenlabel after selecting outcomes in \(B\) of the physical \(H_N\)-measurement from a maximally mixed state, then measuring in the indicated Floquet basis. Equivalently it is the posterior law of an initially uniform Floquet label after that outcome. Define it arbitrarily on the asymptotically null event of zero denominator. **In total variation**
\[
       \sup_{\text{all eigenbases}}\ \frac12\sum_j |\pi_j(B)-1/N|\ \longrightarrow0. \tag{3}
\]
This remains simultaneous for *all real intervals* \(B\) of \(\mu\)-mass at least any fixed \(c>0\), even if chosen after inspection. The same holds for any fixed bound on the number of interval components and the same positive mass floor. The distinction between fixed continuity sets and arbitrary adaptive Borel sets is essential: the finite set of realized eigenvalues of \(H_N\) itself has \(\mu\)-mass zero. No claim concerns rare outcomes with vanishing mass. For **any** deterministic or post-sample assignment of an environment \(Y_{j,N}\) to each unheated label, total variation contracts under \(j\mapsto Y_{j,N}\), pathwise and uniformly in all events. In particular (3) transfers the **entire unmarked eigenlabel-Palm law**, e.g. the full periodic unfolded point configuration rooted at \(\theta_j\), or its spacing sequence or any microscopic event, between the actual postselection and uniform label sampling. It does not evaluate that Palm law, compare to sampling an angle uniformly in a gap, or remove possibly unbounded count weights without further integrability.

**Dynamic theorem: every original shrinking charge window.** Let \(m\) average on any prespecified deterministically translated integer interval of length \(T_N\to\infty\), \(V_m=U_N^m\). For any fixed noncommutative star polynomial \(P(H_N,V_m,V_m^*)\), define the finite Laurent polynomial \(c_P\) to be the conditional mean of \(P(h,v,v^*)\) onto the algebra of a Haar unitary v freely independent of \(h\sim\mu\) (explicit coefficient recipe below). Write
\[
                     Y_m=P(H_N,V_m,V_m^*)-c_P(V_m).
\]
For any deterministic angular widths \(\eta_N\to0\), however slowly or rapidly, the following holds on the unchanged generator \(Q=\mathrm{Ad}(U_N)\), **not only on the wrapped phases of \(\mathrm{Ad}(U_N^m)\)**:
\[
 {\rm av}_m\ \sup_{\alpha\in\mathbb R}
 \left\|{\bf1}_{\{|\arg(e^{-i\alpha}Q)|\le\eta_N\}}Y_m\right\|_2^2
       \longrightarrow0 .                                                    \tag{4}
\]
The HS spectral projector multiplies each *actual* eigenbasis entry \(j,k\) by \({\bf1}_{|\theta_j-\theta_k-\alpha|_{\mathbb T}\le\eta_N}\). Its rank can be arbitrarily large, its center can depend on \(m,H_N\), and no distribution of unheated eigenangles is assumed. The mean is over absolute positive energy; the same probability modes as (1) apply. Thus even at genuine Heisenberg observation clocks one may take \(\eta_N=C/N\), or indeed any \(o(1)\). A finite union of a fixed number of such bands is permitted by positivity. In particular the entire true commutant pinching of \(P(H_N,V_m,V_m^*)\) differs from its explicit \(c_P(V_m)\) by a vanishing normalized squared HS mean. This gives bounds for arbitrary bounded diagonal tests chosen *separately after* observing each clock, by HS Cauchy, without substituting adaptive propagators into a freeness theorem.

## 1. Independent large clock boxes produce commuting Haar coordinates free from the mark

Let \(\mathbf m=(m_1,\dots,m_s)\) range over a prespecified product of integer intervals with **all** side lengths tending to infinity at arbitrary relative rates and translations. The product average is deterministic; it is not resampling the system. For every fixed list of distinct slopes \(r_i\in\mathbb Z^s\), arbitrary deterministic offsets \(a_{i,N}\), the family
\(\mathrm{Ad}(U_N^{r_i\cdot\mathbf m+a_{i,N}})H_N\) converges in normalized trace moments to free copies of \(\mu\), in product-box mean absolute error. In addition
\[
            (H_N,U_N^{m_1},\dots,U_N^{m_s})
                \ \longrightarrow\ (h,v_1,\dots,v_s)                         \tag{5}
\]
in the same sense for every fixed mixed star word, where \(v_1,\ldots,v_s\) **commute**, have the joint classical Haar law of the s-torus, and their entire commutative algebra is freely independent of h. The group unitaries are NOT freely independent of each other.

Here are two checks of the passage to several variables. For every nonzero vector difference \(r\), choose one coordinate \(i\) with \(r_i\ne0\); freeze the others. The nonnegative one- and two-sided returns at \(r\cdot\mathbf m+a\) are then bounded in interval average by the corresponding arbitrary-start one-variable bound with dilation factor \(|r_i|\). Uniformity in the other clocks and arbitrary integer offset is automatic for the deterministic positive return by 28a12f7a (or directly its explicit native bound). The centered graph proof for distinct colors in ab222a07 uses as its sole clock inputs such single returns, the square root of the product of two returns, and the smooth filters dominated by them. On product boxes the same Cauchy bounds therefore apply, regardless of which coordinates supplied the return for each edge.

Alternatively, for any fixed finite list choose \(u\in\mathbb Z^s\) so that all distinct \(r_i\cdot u\) are distinct (a finite union of nontrivial rational hyperplanes cannot contain all integer vectors, e.g. use powers of a sufficiently large integer). In each box one may additionally shift \(\mathbf m\mapsto\mathbf m+ju\), \(1\le j\le L_N\), where \(L_N\to\infty\), \(L_N=o(\min_i T_{i,N})\). Normalized symmetric-difference size of the boxes is \(O_u(L_N/\min T_i)\). The absolute-value word test is bounded in expectation uniformly by its fixed single-field Schatten moments. At each original \(\mathbf m\) the auxiliary j-average of the shifted conjugates has the one-variable theorem with distinct slopes and fixed offsets. Its **annealed** mean absolute error tends uniformly to zero over deterministic offsets: otherwise take a contrary offset subsequence in the stated arbitrary-offset theorem and use uniform moment bounds for integrability. This proves the claimed product-box annealed convergence without postulating simultaneous unrestricted quenched control at infinitely many starts. The actual probability modes follow, as in ab222a07, by the uniform-in-dates fixed-word Gaussian variance (centered absolute mean \(O_P(N^{-1/2})\) in expectation for polynomial words, with the implied constant depending on P). Average this bound over the box before applying Markov; it is summable along the physical tower. For bounded \(\mu\)-a.e. continuous single-field functions use the same normalized-Schatten polynomial approximation as there, uniformly across all exact conjugations by unitary invariance. On a fixed polynomial horizon for all coordinates, the polynomial number of date tuples is absorbed by the available fixed but arbitrarily high chaos-moment bounds as in the one-variable proof. No uniformity over all unrestricted translated boxes after sampling is asserted.

For completeness the net-exponent step really extends to the entire group \(\mathbb Z^s\). Move all group letters to the right of a word: it becomes \(XU_N^{b\cdot\mathbf m}\) where X uses finitely many shifted H colors. At \(b=0\) its usual shifted-word limit is known. Otherwise choose arbitrarily many lattice points \(a_j\) so that all \(a_j,a_j+b\) are distinct and avoid X's finite support. For a fixed half-mass \(\mu\)-continuity interval let \(D_j=2{\bf1}_B(\mathrm{Ad}(U_N^{a_j\cdot\mathbf m})H_N)-I\), and use \(D_{j+b}\) to denote the same observable with lattice label \(a_j+b\). Each is an exact involution; its limit is centered. Precisely \(D_{j+b}U_N^{b\cdot\mathbf m}=U_N^{b\cdot\mathbf m}D_j\). Hence cyclicity and HS Cauchy give
\[
 |\tau(XU_N^{b\cdot\mathbf m})|^2
       \le \big\|J^{-1}\sum_{j=1}^J D_j X D_{j+b}\big\|_2^2.
\]
Distinct-j cross terms vanish in product-box mean by centered once-occurring disjoint remote colors, and diagonal terms cost the bounded fixed moments times \(1/J\). Take J→∞ after the fixed-degree limit. This proves vanishing trace for nonzero net exponent, even with no marks, giving the joint Haar torus marginal by its characters. A centered group Laurent letter is a sum of nonzero group modes. In an alternating reduced product with centered functions of h, zero net exponent gives adjacent distinct partial-sum colors of the free shifts (also on the cyclic seam, or recenter the two end letters); nonzero net exponent was just treated. This proves free independence of the abelian group algebra from h, as in the defining reduced-word test.

## 2. Conditional Laurent polynomial and spectral concentration in original frequencies

First write a one-clock formal word as \(\sum_a T_a v^a\), where \(T_a\) is a polynomial in the finite set \(h_j=v^jhv^{-j}\); sum like exponents. Put
\[
                         c_P(z)=\sum_a \varphi(T_a)z^a .
\]
This coefficient is independent of the expression: for every \(\ell\), \(\varphi(Pv^{-\ell})=\varphi(T_\ell)\) (absent coefficients are zero), by the net-exponent trace identity. Thus it is exactly the trace-preserving \(L^2\)-projection onto the Laurent closure of v. Under the two-clock law (5) with unitaries v,w the same expression applies: the group now is \(\mathbb Z^2\); the \(T_a\) use only the horizontal-axis shifted field. Write \(T_a^0=T_a-\varphi(T_a)I\). For every nonzero integer r,
\[
 \varphi\!\left[
   (P-c_P(v))^*w^r(P-c_P(v))w^{-r}\right]=0.                              \tag{6}
\]
Indeed unequal horizontal powers yield nonzero net group exponent, hence zero. For equal powers use cyclicity to cancel them; the resulting trace is \(\varphi((T_a^0)^*\,{\rm Ad}(w^r)T_a^0)\). The two colors' sets are in disjoint parallel lattice lines. Their generated subalgebras are free by the distinct-color theorem: reduce each centered polynomial in its own set to a sum of nonempty centered reduced words. Their joint trace is zero. This argument does not assume a Haar-random eigenbasis or use freeness between the two powers of the same original U.

Now choose a second independent calendar \(1\le n\le L_N\) with \(L_N\to\infty\) and \(L_N\eta_N\to0\); one can also require \(L_N\le\sqrt N\) so it stays in a polynomial horizon. For any fixed \(K\), any \(\alpha\), and all sufficiently large N, the scalar kernel
\[
       \left|K^{-1}\sum_{j=0}^{K-1}e^{i j n(\theta-\alpha)}\right|^2
\]
is \(\ge 1/2\) wherever \(|\theta-\alpha|_{\mathbb T}\le\eta_N\), **simultaneously for all** \(1\le n\le L_N\). Indeed \(|j n(\theta-\alpha)|_{\mathbb T}\le K L_N\eta_N=o(1)\). Apply the spectral theorem for the true Hilbert--Schmidt unitary Q to \(Y_m\), then drop the phase of each Fourier term:
\[
 \sup_\alpha\|{\bf1}_{|\theta-\alpha|\le\eta_N}(Q)Y_m\|_2^2
 \le {2\over K}\|Y_m\|_2^2+
       {4\over K^2}\sum_{r=1}^{K-1}(K-r)
                   \big|\tau(Y_m^* U_N^{rn}Y_m U_N^{-rn})\big|.             \tag{7}
\]
The left side does **not** depend on n. Average in the two clocks m,n, applying (5) and (6) to every term in the finite sum. Their mean absolute errors vanish. The first term has bounded limit by true fixed-moment bounds (or (5)). Taking \(K\to\infty\) proves (4). In particular \({\cal E}_UY_m\) is bounded by the zero-center window in (7). No division by the number of eigenpairs in a small arc or by a conjectured two-point level density is valid here. Formula (7) is why true Heisenberg widths are allowed without requiring \(m\eta_N\to0\).

## 3. Static all-threshold transfer to the unchanged label-Palm law

For \(P=f(H)\), \(Y_m\) and its true gap-space norms no longer depend on any clock. The polynomial assertion of (1) follows immediately. Bounded \(\mu\)-a.e. continuous f can be approximated in \(L^2(\mu)\) by polynomials (all exponential moments). For each approximant \(p\), \(\tau|f(H_N)-p(H_N)|^2\) tends to its \(\mu\) integral by one-site weak convergence, null discontinuity set and uniform polynomial moment tails. Pinching is a contraction in normalized HS, so (1) follows using a countable approximation. The same gives the static version of (4) for fixed such f. Convergence is for the single frozen field and actual original phase lines; the spectral projection \({\cal E}_U\) is invariant under every physical iterate.

In any eigenbasis (even field dependent) the squared mean diagonal difference for f is bounded by the squared normalized HS norm in (1), since every diagonal entry is retained inside its actual full block. For (2) fix a mesh of real cuts including the two infinite endpoints for which each intervening \(\mu\)-mass is \(\le1/K\): such a finite mesh exists by continuity of \(\mu\)'s CDF, regardless of gaps in its support. Apply (1) to the finitely many cut indicators. For **each state** monotonicity of its own CDF bounds its supremum error by \(1/K\) plus the maximum of the errors at these cuts. Sum the squares, dominate the latter finite maximum by the sum of squares. First N→∞, then \(K\to\infty\), proving (2) with the supremum of eigenbases outside, uniformly. Intervals with open or closed ends follow by left limits, and unions with a bounded number of components by addition.

Write \(w_j=\langle\psi_j,{\bf1}_B(H_N)\psi_j\rangle,\ p=\mu(B)\), \(\bar w=N^{-1}\sum w_j\). For each permitted B, elementary normalization gives
\[
 \tfrac12\sum_j\big|w_j/(N\bar w)-1/N\big|
           \le (N\bar w)^{-1}\sum_j|w_j-p|.
\]
The numerator divided by N is bounded by the square root of the mean-square CDF/indicator error, uniformly in the stated eigenbases and intervals. When \(p\ge c>0\), the same bound implies \(\bar w\ge c/2\) with the stated probability modes. This proves (3). For any post-sample labels or label events apply the pathwise total variation inequality without conditioning further on a rare field event. In particular this removes one physically measurable positive-mass Planck postselection from arbitrary bounded microscopic label-Palm readouts of the **original unheated** eigenphases. It does not prove a numerical formula for those unweighted readouts.

**Direct sources.** ab222a07 freely shifted conjugates for distinct one-parameter affine slopes, net-exponent involutions, fixed-word concentration and polynomial approximation; the single positive return theorem 28a12f7a for the abstract version, 0dbb27fc / 31159233 through those for the actual field. No new external scientific contract. The proof extends verbatim for any deterministic U satisfying that single positive return criterion, including the higher-dimensional criterion 96a67c94 if the fixed-dimensional product field is used. It neither supplies unmarked microscopic level repulsion nor arbitrary individual-state/individual-clock bounds.

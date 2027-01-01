# A fixed physical rank-one reflection has a universal Cauchy level mixture on every ergodic subunit-density input

**Theorem.** Let arbitrary deterministic or random finite unitary spectra, with one independent common uniform origin, converge weakly to a spatially stationary **ergodic** point law $P$ of density $0<d<1$. Apply to the actual input one independent Haar-direction multiplicative rank-one reflection at a fixed phase $\phi\in(0,2\pi)$, or deterministic phases $\phi_N\to\phi$ in this interval. Write $h=\cot(\phi/2)$ and let $\mathscr T_c$ be the canonical real-level marked interlacing kernel (iid mean-one Exp marks, cot field normalized by $1/\pi$). Then there is a unique joint input/output rooted weak limit, with unweighted output law
$$
Q=\int_{\mathbb R}\mathscr T_{h-g}P\,\mathrm{Cauchy}_{0,1-d}(dg).
\tag{1}
$$
In the joint construction the **same random level offset** $g$ is independent of the entire input point configuration and of its iid marks. It is not independently resampled at the different individual gaps. The scaled unnormalized Stieltjes convention has escaped width $\pi(1-d)$; (1) uses the dimensionless cot-level convention, with width $1-d$ and sign fixed below.

For $0<d<1$, this actual fixed-physical-phase output is spatially ergodic **if and only if** the original ergodic input was $\mathrm{Sine}_{2,d}$. In that case the output is the same sine law. In particular untagged fixed-phase weak stationarity on an ergodic positive subunit-density input is already sufficient for its sine law, without an additional hidden-tag stationarity premise.

At $d=0$ the original and outgoing point laws are both vacuum. At $d=1$ the Cauchy distribution degenerates, and while the usual canonical fixed-phase continuity still holds, outgoing ergodicity alone need not imply equilibrium. The theorem does not assert an independent Cauchy offset conditional on a general **nonergodic** initial point law, does not remove its possible correlations with its stationary components, and does not prove that the actual native BGS input or output is ergodic.

The complete ergodic escaped gauge was already established, even for the ordinary entire determinant lift, in `common_origin_secular_lift_and_cauchy_escape.md`, SHA256 `13a6e935f36312cc2c8cde34c130cb4d38ddd977993eb04394ea7ba629daa4ab`. We use that theorem, not claim its Cauchy law anew. The new consequence here is the fixed physical marked reflection's unique level-mixture limit at an ergodic subunit density, and its sharp output-ergodicity characterization. Other exact inputs are `rooted_rank_one_interlacing_continuity_and_escaped_hilbert_barrier.md`, SHA256 `0f62518ef678ee1a409099f3fd6e6d3061fe5970b62507444614fc5808676530`, §§2–4 (mark convergence and root continuity); `general_stationary_canonical_stieltjes_principal_value_from_ergodic_Hilbert_transform.md`, SHA256 `42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118` (stationary PV); and `general_stationary_beta_bead_uniqueness_consolidated_theorem.md`, SHA256 `a28293850721c3859579d3a1f3fdefbf41680f8129bd46bb717761126ea4930d` (canonical fixed-level uniqueness at any prescribed positive density).

## 1. Identify the unmarked lift's escaped constant in the spatial PV convention

Use the original rooted labels $x_j$ in shortest unfolded circle representatives, and retain their periodic copies where a cot partial fraction is used. Use the Herglotz convention
$$
H_N(z)=\frac{\pi}{N}\sum_j\cot\left(\frac{\pi(x_j-z)}N\right)
$$
with positive imaginary part in the upper half-plane. The physical marked reflection equation uses instead its opposite real cot field:
$$
\frac1N\sum_j (Nw_j)\cot\left(\frac{\pi(u-x_j)}N\right)
=-H_N^{\rm mark}(u)/\pi=\cot(\phi_N/2),
\tag{2}
$$
where $w_j=|v_j|^2$ are the genuine Haar input-direction weights in an eigenbasis.

The exact secular lift source yields a jointly tight, stationary analytic lift, with every subsequential joint law of the unweighted configuration and field equal to
$$
H(z)=h_0+\sum_{x\in X}\big((x-z)^{-1}-x^{-1}\big)
$$
on nonreal probes and locally uniformly off real poles, for $X\sim P$. The maintained stationary Cotlar principal value theorem ensures that the intrinsic canonical field
$$
H_X^0(z)=\operatorname{pv}\sum_{x\in X}(x-z)^{-1}
$$
exists (PV in physical symmetric space), is translation covariant, and shares the same compensated rational increments. Therefore $H(z)=H_X^0(z)+D$ for a finite real constant $D$ per realization. The joint stationarity of the lift and canonical covariance make $D$ invariant under translations.

For complete identification of this constant in the PV convention, instead of assuming equivalence of a median normalization, use broad vertical behavior: $H_X^0(iR)\to i\pi d$ as $R\to\infty$ almost surely or in probability. Its imaginary part follows from the stationary two-sided component density under the positive broad Cauchy kernel. Its real part is $\operatorname{pv}\sum x/(x^2+R^2)\to0$: split the convergent symmetric $\operatorname{pv}\sum_{x\ne0}1/x$ into a finite part and a uniformly small symmetric tail, then Abel-sum against the monotone factor $x^2/(R^2+x^2)$ tending to zero at each fixed $x$. This gives the real broad limit without a conjugate-field moment assumption.

For each fixed $z$ with positive imaginary part and $t>0$, the analytic mean-value identity at finite $N$ gives $\mathbb E e^{itH_N(z)}=e^{-\pi t}$ (evaluate the bounded analytic exponential of the normalized Herglotz field, whose center value is $i\pi$). It passes at $z=iR$ to any fixed-width joint limit by bounded continuity, and then $R\to\infty$ gives
$$
\mathbb E e^{itD}e^{-\pi dt}=e^{-\pi t},\qquad
\mathbb E e^{itD}=e^{-\pi(1-d)|t|}\ (t\in\mathbb R)
$$
using conjugation for negative $t$. This identifies $D\sim\mathrm{Cauchy}_{0,\pi(1-d)}$. Invariant $D$ is independent of the entire ergodic configuration $X$: conditioning on any Borel event of $D$ yields stationary configuration laws whose mixture is the extreme stationary probability $P$, so both conditional laws equal $P$. The joint law of $(X,D)$ is therefore the same for every subsequential lift, giving uniqueness. This recovers exactly the known Cauchy escape in the spatial PV normalization (not a new Cauchy marginal theorem).

## 2. Centered marks leave the escaped offset unchanged

For the independent Haar aperture let $Nw_j$ be the genuine normalized Exp input weights. Their fixed finite label laws converge uniformly to iid mean-one exponential marks, and their exact centered inequality is
$$
\mathbb E_{\rm Haar}\left|\sum_j c_j(Nw_j-1)\right|^2\le\sum_j|c_j|^2 .
\tag{3}
$$
Both are conditional on any unmarked spectral array and root, and independent of all unweighted field/lift variables. Joint local marked convergence therefore holds together with the unweighted lift and its offset: restrict to at most $L$ labels in a fixed observation window (tight by exact mean intensity one), use the uniform fixed-label law, and send $L\to\infty$. At coalescing labels the independent marks add, and the ordering within an eigenspace is immaterial by Haar invariance.

The difference $H_N^{\rm mark}-H_N$ is exactly the centered-mark cot sum. Fix $B$ and discard labels at shortest distance $|x_j|>R>2B+2$. On the real compact set $|u|\le B$ the corresponding centered coefficients $(\pi/N)\cot(\pi(x_j-u)/N)$ are bounded by $C/|x_j|$, and their $u$ derivatives by $C/|x_j|^2$, from the elementary shortest-distance sine estimate. At $u=0$, (3) and the exact finite mean-intensity-one root give centered far-field variance $O(1/R)$. At every $|u|\le B$ the derivative variance is $O(R^{-3})$, by the same coefficient-square integration; here the far cutoff is fixed relative to the original root and no moving-cut derivative is taken. Hence the expected supremum of the centered far field on this compact is at most $C R^{-1/2}+C B R^{-3/2}$ by integrating its derivative and Cauchy–Schwarz. This control is valid even when unweighted count masses have escaped and no second-count moments are known.

For the limiting configuration, $\sum_{|x|>1}|x|^{-2}<\infty$ almost surely by finite intensity. Conditional on $X$, the independent centered series $\sum (E_j-1)/(x_j-u_0)$ converges almost surely at any deterministic reference $u_0$ outside its poles (square-summable coefficients), and its derivative is locally absolutely summable off the poles by the same reciprocal-square bound and finite first absolute mark moment. Thus it defines the canonical centered marked correction on the line. The finite tail estimate above and local marked convergence pass jointly to this field, locally uniformly away from initial poles. In particular
$$
H_N^{\rm mark}(u)\ \Longrightarrow\
H_X^0(u)+\sum_j\frac{E_j-1}{x_j-u}+D
=H_X^{\rm mark,can}(u)+D .
\tag{4}
$$
The iid marks given $X,D$ are independent mean-one exponentials, by the conditional fixed-label convergence and absence of any mark participation in the unweighted offset. The resulting marked canonical field is exactly the spatial PV of the mark-weighted Stieltjes sum (the centered mark series plus the unweighted canonical PV). This proof identifies the same escaped $D$, without introducing a second hidden gauge from the marks.

## 3. Root continuity and the unique physical level-mixture limit

Set $F_X^{\rm mark}=-H_X^{\rm mark,can}/\pi$, the normalized canonical cot field. Equation (2) and (4) yield the actual limiting level equation
$$
F_X^{\rm mark}(u)=h+D/\pi=h-g,\qquad g=-D/\pi .
$$
The latter sign convention gives $g\sim\mathrm{Cauchy}_{0,1-d}$. There is an almost sure two-sided infinity of distinct initial atom locations because the component density is the positive $d$. In each open gap the canonical marked field decreases strictly from $+\infty$ to $-\infty$ (the derivative is the strictly negative sum of positive marks times reciprocal squares), and a cluster of multiplicity $m$ retains $m-1$ labels at its location. For every finite real level there is a unique interior root per gap.

The maintained rank-one root-continuity proof §4 uses only compensated uniform convergence on compact subsets separated from poles, positivity of grouped marks, and exact finite cyclic interlacing. These all hold here by (4) and the finite-level convergence. Thus on each bounded window with endpoints away from limiting atoms/roots, roots in noncollapsed gaps converge to the unique solutions, and shrinking adjacent finite gaps account for the surviving multiplicities. Tightness of the outgoing local counts follows also directly from interlacing; the count of every interval changes by at most two and hence the limiting component density on the joint law is still $d$. The same argument for all bounded windows gives the full joint weak limit. It is determined by the unique joint law of the input, $D$, and its independent fresh marks; hence there is no ambiguity between subsequences. This proves (1).

The map $c\mapsto\mathscr T_c P$ is weakly continuous for finite real $c$: on each fixed marked configuration the unique root per noncollapsed gap is continuous in level and the collapsed residual labels are fixed, so the rooted point measure changes vaguely continuously; bounded tests and dominated convergence pass to the law. Each such conditional output is spatially stationary, by translation covariance of the canonical field and of the marking. As $c\to+\infty$ every gap root tends to its left endpoint (and for $c\to-\infty$ to its right endpoint). Together with the $m-1$ retained labels, this restores the full initial multiplicities on any fixed compact neighborhood after including its two adjoining gaps. Therefore $\mathscr T_c P\Rightarrow P$ as $|c|\to\infty$. These limit and continuity assertions use no second moment or ergodic theorem on the marks beyond the already established canonical field.

## 4. Output ergodicity is exactly equilibrium at positive subunit density

When $0<d<1$ the Cauchy level mixture in (1) has a strictly positive density on all real canonical levels. If its output law $Q$ is ergodic under translations, extremality among stationary probability laws forces $\mathscr T_cP=Q$ for almost every such $c$: for each Borel set of levels its conditional average and complement are stationary, so both equal the extreme law whenever their mixture weights are positive. Apply this to a countable determining family of bounded local tests to obtain the pointwise almost-everywhere statement. Full support and weak level continuity extend it to **all** real levels. Sending $|c|\to\infty$ gives $P=Q$. Thus $P=\mathscr T_cP$ for every fixed canonical real level, in particular any one. By the independently established canonical fixed-level bead uniqueness at density $d$ (scale positions to unit density, hence scale the cot level inversely), this stationary law is $\mathrm{Sine}_{2,d}$. Conversely if the original law is this Sine process, every canonical level preserves it by the same established invariant-law theorem, so the physical level mixture is exactly this ergodic Sine law.

If $d=0$, stationary intensity zero means $P$ is vacuum. Interlacing means every finite output count is at most the initial count plus two. Any weak output subsequential law is stationary and has at most two points in every bounded interval almost surely, hence at most two total points on the line; a stationary law with a finite total number of points is vacuum. Thus the unique output is vacuum. At $d=1$ the Cauchy width is zero, so the full-support mixture argument is unavailable: a fixed canonical level of a non-equilibrium ergodic point process can produce another ergodic process, and no implication from ergodicity alone is asserted there.

**Boundary.** The nonergodic case cannot be obtained by merely integrating (1) over a base ergodic decomposition. The known global joint escape identity for varying densities constrains a joint distribution and does not generally make an escaped offset independent of the initial ergodic component, even if a marginal density is deterministic. The exact physical ergodicity premise for the literal BGS pin remains unproved. This result is an application of an already known Cauchy lift and new canonical uniqueness to a concrete fixed-physical-phase transform, not a second registration of the Cauchy lift or any original native universality claim.

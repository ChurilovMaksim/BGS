# Finite connected resonances and effective higher cumulants of the literal edge

**BGS-TRACE-408 (scoped).**

Fix the original nonlinear kicked torus at \(\tau=10^{-80}\). Let \(B_{2,N}\) be the actual centered normalized **sine** Hermitian observation sum over \(T=\lfloor c\log N\rfloor\) from [the joint operator law](physical_edge_joint_law.md). Write \(\kappa_p(t)\) for the \(p\)-th pressure cumulant rate of \(\sin\Phi_t/t\) for the physical invariant area (for \(p\ge2\) one may center). This is an observable fluctuation, not a Floquet eigenphase cumulant. At the literal coupling:
\[
\begin{array}{c|c|c}
 p&\kappa_p(0)/\pi^p&\text{rigorous interval for }\kappa_p(\tau)\\ \hline
 3&776607/400000000&(0.060199228784644,\ 0.060199228784645)\\
 4&-37214766588597297/64000000000000&
       (-56641.509163091037985,\ -56641.509163091037984)\\
 5&12364881733298477/1280000000000000&
       (2956.169695649441019,\ 2956.169695649441022)\\
 6&9762771456015031697794191/102400000000000000000&
       (91658427.511307125861027,\ 91658427.511315765861028).
\end{array}                                                               \tag{1}
\]
The third cumulant was first isolated [in the local-limit proof](physical_edge_local_limit_and_skew.md). A larger rigorously controlled tilt disk below gives absolute coupling errors \(<3.7\cdot10^{-35},1.45\cdot10^{-25},7.3\cdot10^{-16},4.4\cdot10^{-6}\), respectively. In particular with \(v=\kappa_2(\tau)\), the **excess** kurtosis (fourth central moment divided by variance squared, minus three) of the actual empirical operator spectrum is
\[
  \frac{\kappa_4(\tau)}{v^2T}+O_\tau(T^{-2}),\qquad
  -1.45680771562575<\kappa_4(\tau)/v^2<-1.45680771562574 .                 \tag{2}
\]
The limiting law remains Gaussian. These signed finite-time moment corrections do not assert an Edgeworth density, critical spectral windows, or a Heisenberg-time law. The constants for sufficiently large \(N\) may depend on fixed \(\tau\).

## 1. Pell separation for connected correlations of every fixed order

At zero coupling the normalized sine is time-cohomologous to the finite smooth force \(D=(g_q-g_p)/2\); hence all its pressure cumulants agree with those of \(D\). In bare Haar use \(C=S^{\mathsf T}\), \(\lambda=3+2\sqrt2\), and the native projections \(P_\pm(k,l)=\sqrt2 k\pm l\). Under \(C\), \(P_+\) and \(P_-\) are multiplied by \(\lambda,\lambda^{-1}\). For every nonzero integer frequency \(n\), \(|P_+(n)P_-(n)|=|2k^2-l^2|\ge1\). On the 30 nonzero derivative modes,
\[
                 2/5<|P_\pm(n)|<13.                                       \tag{3}
\]
Their complex coefficients in units \(\pi/4000\) are the Gaussian integers \(i(k-l)\,4000c_{kl}\), **ordinary midpoint** conventions as in [the sine variance calculation](physical_edge_sine_variance.md).

Fix \(p\ge2\) native factors at ordered integer clocks \(t_1\le\cdots\le t_p\). Cut after position \(a\), put \(b=p-a,\ G=t_{a+1}-t_a\), and take any subset of these factors. Suppose its total frequency is zero while its two subcluster frequencies are **not** separately zero. Move the left sum \(u\) to time \(t_a\), the right sum \(v\) to time \(t_{a+1}\), so \(u+C^Gv=0\). The left uses nonpositive iterates, the right nonnegative. By (3), \(|P_+(u)|<13a,\ |P_-(v)|<13b\); since \(v\ne0\), \(|P_+(v)|\ge1/|P_-(v)|\). Therefore
\[
                        \lambda^G<169ab.                                  \tag{4}
\]
When one side of the **cut** has a single factor, its projected magnitude is \(>2/5\) whenever it participates. Looking from the opposite end if needed gives the additional bound \(\lambda^G<13\max(a,b)/(2/5)\). If a gap exceeds the resulting cutoff, the zero-frequency condition for **every** subset factors into separate left/right zero conditions. Haar expectations of all subset products therefore factor across this cut. The joint cumulant vanishes: substitute these moments in the moment–cumulant partition identity, or replace the two groups by independent copies with exactly the same subset moments. This argument explains why merely detecting a zero total frequency would not be a valid fourth-or-higher cumulant computation.

Thus, for each fixed order, all connected correlations of the smooth native sine vanish outside a **finite explicitly enumerable** set of relative clocks. If \(K_p(\mathbf t)=\operatorname{cum}(D\circ S^{t_1},\ldots,D\circ S^{t_p})\), the exact finite-time cumulant is
\[
  \operatorname{cum}_p(S_TD)
  =\sum_{0=t_1\le\cdots\le t_p}
       (T-t_p)_+\,\frac{p!}{\prod_s (\#\{i:t_i=s\})!}\ K_p(\mathbf t).     \tag{5}
\]
The slope for all sufficiently large integer \(T\) is exactly \(\kappa_p(0)\), and lies in \(\pi^p\mathbb Q\) for **every** fixed \(p\). This exact affine property belongs to the bare smooth force. A bounded endpoint coboundary need not preserve its intercept or the exact finite threshold. Cumulants and moments of the *nonlinear* physical time process are not finitely supported by (4).

For \(p=3,4,5,6\) the certified successive gap limits are \((2,2),(2,3,2),(2,3,3,2),(2,4,4,4,2)\). The replay evaluates all 9, 36, 144, 1125 sorted rows, respectively, and finds 3, 11, 35, 131 nonzero connected rows. The last nonzero diameters are 2, 4, 6, 8. Each moment uses exact meet-in-the-middle Fourier convolution; proper cumulant partitions are subtracted before including ties/permutations in (5). As an independent test it instead forms the **whole finite horizon** force polynomial \(L=\sum_{j<T}D\circ S^j\): \(\int L^4=\|L^2\|_2^2,\ \int L^5=\langle L^2,L^3\rangle,\ \int L^6=\|L^3\|_2^2\). The univariate moment–cumulant recurrence matches (5) at all recorded horizons without using a clock-partition identity. For example, for \(T\ge4\), the exact fourth cumulant in units \((\pi/4000)^4\) is \(-148859066354389188\,T-1298774531069232\).

### Supplemental seventh-order certificate (independent exact replay)

The same fixed-order connected-gap proof applies at seven factors. In a cut with \(a\) left and \(7-a\) right positions, a nonzero cancellation in any subset must satisfy (4); when a full side has a unique factor and that factor participates, the singleton estimate applies. Since \(\lambda>5828/1000\), exact rational comparisons give the six conservative maximal gaps \((2,4,4,4,4,2)\). Outside this finite box every subset moment factors across a cut, so its joint cumulant vanishes. There are exactly \(3\cdot5^4\cdot3=5625\) relative sorted clock tuples within the box; each retained subset moment is an exact Fourier zero coefficient. At order seven the mean-zero Mobius sum has partition block-size types \(7,2+5,3+4,2+2+3\), with multiplicities \(1,21,35,105\). Summing those products for each tuple gives 454 nonzero connected rows and maximal nonzero diameter exactly 10; ties are accounted for by (5). The row journal is independently checked for complete tuple coverage and multiplicities.

Thus for every integer \(T\ge10\) the bare force has the exact affine cumulant
\[
\frac{\operatorname{cum}_7(S_T D)}{(\pi/4000)^7}
=245380249495277085109368882840T-1126689831516444722828819978880.
\]
This all-time statement follows from finite support and exhaustive coefficients, not from extrapolation of numerical slopes. A separate exact whole-horizon sparse Fourier calculation using \(\langle L^3,L^4\rangle\) and the ordinary moment--cumulant recurrence confirms the connected formula at \(T=1,5,10,11\). Independent whole-horizon checks through order six also now cover every integer \(1\le T\le16\).

For the physical comparison use the already established doubled pressure polydisk in Section 2, taking strict interior radii \(R'=19R/10\) and \(S'=19S_s/10\). Cauchy's coefficient estimate summed in the coupling variable gives
\[
|\kappa_p(\tau)-\kappa_p(0)|\le .06p!(S')^{-p}
\frac{\tau/R'}{1-\tau/R'} .
\]
At \(p=7\) the error is strictly less than \(178.054510275598\). Exact outward rational Machin enclosures for \(\pi\) therefore give
\[
\frac{\kappa_7(0)}{\pi^7}=
\frac{6134506237381927127734222071}{409600000000000000000000},
\quad
45234215.60<\kappa_7(\tau)<45234571.72.
\]
The original signs through order six are retained, and the seventh rate is positive for the same literal coupling. By the fixed-order pressure and quantum comparison argument below, the unscaled actual sine observable has seventh cumulant \(T\kappa_7(\tau)+O_{\tau,7}(1)\). The bare affine intercept is not asserted for the physical nonlinear process. This is not a Floquet eigenphase, joint quantum measurement, growing-order estimate or full BGS result.

## 2. A substantially larger physical pressure polydisk

Retain the fixed code, \(C^{1/4}\) structural conjugacy \(H_t=\mathrm{id}+u_t\) in eigen coordinates, and \(R=10^{-19}\) from [the effective sine disk](physical_edge_sine_variance.md). On \(|t|\le2R\), \(\|u_t\|_{C^{1/4}}\le10^{-4}\). We sharpen the source estimates, without extending the coupling disk. The three required directions (both native arms, and \(w_*=(1/2,-1/2)\)) satisfy \(\|w\|_\infty\le1/2\). The ordinary native symbol has \(\sum |c_n|<2,\ \|n\|_1\le10\).

Start the one-step complex kick within original imaginary width .0005. The known vector-field bound \(100\) keeps the orbit inside width .001 on this time disk. There, the Fourier factor has magnitude at most \(\exp(2\pi\cdot10\cdot.001)<e^{.07}\). Hence \(|w\cdot\nabla g|<2(44/7)\,5 e^{.07}<70\). The row derivative in original coordinates has induced norm \(<2(44/7)^2 5\cdot10 e^{.07}<4500\). The original-coordinate derivative of the kick vector field has norm \(<2(44/7)^2 10^2 e^{.07}<9000\) (discard the harmless factor \(1/(2\pi)<1\)). Its flow Jacobian costs at most \(e^{9000|t|}<2\). Averaging the derivative along the kick, and including the original-input eigenbasis change of norm \(<3\), proves an upper bound \(L=50000\) for the input Lipschitz constant of \(q_t(w,\cdot)\) in eigen coordinates throughout width .0003. Its sup bound \(M=100\) has slack. The original domain has all real parts, so real line segments between chosen lifts stay inside the strip.

It is important not to charge \(L\) on the entire Hölder distance of \(H_t x-H_t y\). Split at \(y+u_t(x)\), matching a pair of eigen-coordinate lifts whose separation realizes their quotient metric \(d\). In the increment with fixed imaginary displacement the pointwise bound is \(\min(2M,Ld)\le(2M)^{3/4}L^{1/4}d^{1/4}\). The other increment costs \(L[u_t]_{1/4}d^{1/4}\). All displacements have original imaginary width \(\le3\cdot10^{-4}\). Therefore
\[
 \|q_t(w,H_t \cdot)\|_{C^{1/4}}
 \le M+(2M)^{3/4}L^{1/4}+10^{-4}L<905.                                   \tag{6}
\]
With the strict guards \(M=100,\ (200)^3(50000)<800^4\), the right side is strictly below 905. Holomorphicity in this Hölder norm and the fixed coding were established in the sine-disk note. Using 1000 per arm in the two-sided geometric sum gives \(Y_t:=\Psi_t\circ H_t\) of norm \(<4000\) and sup \(<250\). For the uncentered normalized cosine and sine
\[
 a_{c,t}=(\cos(tY_t)-1)/t^2,\qquad a_{s,t}=\sin(tY_t)/t,
\]
the cosine has sup \(<32000\) and derivative with respect to \(Y_t\) of magnitude \(<251\) on its complex value disk; thus \(\|a_{c,t}\|_{C^{1/4}}<1.1\cdot10^6\). The raw sine has norm \(<4001\). For **linear sine tilts** the full time coboundary \(Y_t\sim q_t(w_*,H_t\cdot)\) permits replacing \(a_{s,t}\) by
\[
          q_t(w_*,H_t\cdot)+(a_{s,t}-Y_t),
       \qquad \|a_{s,t}-Y_t\|_{C^{1/4}}<10^{-26}.
\]
The latter inequality follows by the entire series with \(\|Y_t\|<4000\). The replacement source has norm \(<1000\). For real \(t\) the pressures agree exactly by cohomology; both continuations are holomorphic, so the identified derivatives agree. Replacing the sine **inside a nonlinear polynomial** by a cohomologous source is not valid and will not be used.

Use the joint tilt radii
\[
                       S_c=10^{-12},\qquad S_s=10^{-9}.                    \tag{7}
\]
For \(|t|\le2R,\ |z_c|\le2S_c,\ |z_s|\le2S_s\) the two-sided coding bound may take
\(K=10^{11}|t|+3.3\cdot10^6|z_c|+3000|z_s|\), since matched-point Hölder losses are \(20^{1/4}<3\). The one-sided norm \(100K<.00127\) gives actual transfer perturbation \(9(e^{.00127}-1)<1/80\). The same fixed resolvent and rank-one branch therefore give \(|\mathcal P(t,z_c,z_s)|<.06\) on this whole polydisk. The geometric tilt, rather than a spurious fixed-Haar assumption, supplies physical area on real parameters. In particular for every \(p\ge2\),
\[
 |\kappa_p(\tau)-\kappa_p(0)|
  \le .06\,p!\,10^{9p}\,\frac{10^{-61}}{1-10^{-61}}.                      \tag{8}
\]
This need not give a small *relative* error at arbitrarily high order. Applying joint Cauchy also sharpens the upper bounds for the literal-minus-bare cosine, mixed and sine covariance entries to \(1.3\cdot10^{-38},6.1\cdot10^{-42},1.3\cdot10^{-44}\), respectively. Those are coupling errors, not errors of a separately truncated bare integral. Equations (1) and (2) follow from (5), (8), and rational Machin enclosures for \(\pi\).

For every fixed \(p\), the \(p\)-th cumulant of the **actual Hermitian unscaled operator-sum spectrum** obeys \(T\kappa_p(\tau)+O_{\tau,p}(1)\). Here the pressure spectral gap gives this statement for a future representative. The error on returning to a two-sided source stays bounded: any fixed-order joint cumulant of Hölder factors decays exponentially in the largest ordered gap \(G\). Approximate each factor on a centered cylinder of radius \(\lfloor G/4\rfloor\). For each subset crossing the gap, the separated groups' moments factor up to exponentially small error by the length-independent cylinder gap estimate of the [local-limit note, §5](physical_edge_local_limit_and_skew.md). In the finite moment–cumulant formula replace all subset moments by products across the cut; the independent-copy cumulant is zero and the total error is \(O_p(e^{-c_pG})\), with bounded factors. Thus all terms having one or more coboundary endpoints are bounded after summing over internal clocks: pin an endpoint, order the finitely many time arguments, and sum a polynomial in the maximum gap against this exponential. The unscaled \(W_2\) coupling of the quantum sum to the genuine classical sum changes fixed raw moments of order \(j\le p\) by \(O_{\tau,p}(T^{j-1}N^{-\eta})\); by the polynomial moment–cumulant identity the same order suffices at cumulant order \(p\). This proves the claimed finite-\(T\) asymptotics. It does not import the bare force's exact finite intercept.

## 3. Fixed polynomial-source bridge; exact meaning of computability

Let \(P_1,\ldots,P_m\) be any fixed real polynomials and \(b_{j,t}=P_j(a_{c,t},a_{s,t})\) on the pulled-back torus. One may center each finished source without changing cumulants of order at least two. A bound for its analytic \(C^{1/4}\) norm is
\[
 C_j=\sum_{k,l}|[X^kY^l]P_j|\,(1.1\cdot10^6)^k\,4001^l .
\]
If one wants polynomials of the *already centered* components, their means are holomorphic functions \(m_c(t),m_s(t)\), obtained as the first derivatives of the same (uncentered) physical pressure. On \(|t|\le2R\) their moduli are at most \(.06/S_c,.06/S_s\) by Cauchy. Add these respective quantities to the two scalar inputs in the majorant. This handles the effect of centering **inside** a polynomial. Understood in this way, the same statement applies to any prescribed fixed collection of normalized edge polynomial sources.

Choose \(s_j=10^{-6}/(m\max(1,C_j))\). The fixed-code perturbation on doubled disks now has \(K\le10^{11}|t|+3\sum C_j|z_j|\), hence \(100K<.00061\). For a multi-index \(\ell\) of order \(r=|\ell|\ge2\), its genuine physical joint time-cumulant rate satisfies
\[
 \left|\partial_z^\ell\mathcal P(\tau,0)-
             \partial_z^\ell\mathcal P(0,0)\right|
 \le .06\prod_j\!\left(\ell_j!\,s_j^{-\ell_j}\right)
              \frac{10^{-61}}{1-10^{-61}} .                               \tag{9}
\]
For distinct once-occurring sources the numerator has no extra \(r!\). This bound is absolute, can be very large for complicated inputs, and is only an algorithmic quantitative comparison for prescribed polynomials and orders. A classical joint cumulant formula is not a simultaneous quantum measurement of arbitrary noncommuting polynomials.

To explain its *bare* input without assuming any high-order closure, at \(t=0\) each such source is a polynomial in the two-arm geometric Fourier filter \(Y_0\), evaluated at \(\rho=\lambda^{-1}\). Its coefficients before this substitution are in the given coefficient field enlarged by \(\pi,i,\sqrt2\); desired Haar centering constants likewise admit a rational-filter evaluation. The following finite construction suffices to obtain the exact zero-frequency cumulant rate, although its size grows very rapidly. It works more generally with the common real-discount piecewise-geometric fields of [the all-degree toral theorem](toral_all_degree_filter_rationality.md). Do not apply a pure-phase coboundary substitution inside these polynomials.

* Expand each selected polynomial monomial into its group of native Fourier factors; let there be \(r\) nonconstant monomials of total degree \(n\). The [Leonov–Shiryaev formula](https://doi.org/10.1137/1104031) for the cumulant of products is the sum over partitions of those \(n\) factors whose join with the \(r\) monomial groups has a single block; each summand is the product of its within-block character cumulants. This formula follows by ordinary moment–cumulant expansion and grouping lower partitions by their connected components. Singletons vanish for these nonzero native labels.
* Each nonzero block cumulant has finitely many relative clock patterns. For this Pell cat use (4) with the appropriate finite seed bounds. For any ergodic integral toral automorphism in the general theorem use its bounded diameter for minimal zero relations: if a gap is larger, every subset zero relation splits into minimal zero blocks living separately on its two sides, and the same independent-copy argument applies. The integer block-cumulant weights follow by finite partition arithmetic of zero-frequency tests.
* Fix one such pattern. Write \(s_B\) for the common clock of an inner block, \(k_j\) for the clock of a polynomial source group (\(k_1=0\)), and \(\delta_e\) for its finite native offsets. The remaining series is a sum over integer vertex heights on the **connected bipartite graph** of groups and blocks, with edge factors \(\rho^{|s_B-k_j+\delta_e|}\) and the finite arm half-line conditions. The number of vertices is \(r+b\) with \(b\le\lfloor n/2\rfloor\). Sort all vertex heights, breaking ties by vertex label. For adjacent gaps at most \(M=\max|\delta_e|\), enumerate their exact integer values. All larger adjacent gaps are independent integers \(\ge M+1\). On each such finitely specified ordering and small-gap pattern every edge sign and arm condition is fixed: if it crosses a large gap its endpoints differ by more than any offset, otherwise their difference is known. Each large gap has positive exponent coefficient equal to the number \(w\) of edges crossing its cut, \(1\le w\le n\), by connectivity. Summing that gap gives one factor \(1/(1-\rho^w)\). Pinned \(k_1=0\) fixes the common translation. Equal heights have the one chosen tie order, so there is no overcount.
* This proves absolute convergence for \(0<\rho<1\) even if the native arm coefficients have signs, since each component is dominated by the same positive geometric weights. It also proves rationality by finite summation, with a possible common denominator \((1-\rho^{\mathrm{lcm}(1,\ldots,n)})^{\,r+\lfloor n/2\rfloor-1}\) for uncentered monomials with fixed coefficients. The numerator has no negative powers: each chamber's sum begins at a configuration of nonnegative total edge length. If the polynomial coefficients themselves involve \(\rho\)-dependent internal centering, separately multiply by those rational Haar means; rationality persists without claiming this denominator for arbitrary such coefficients. In particular (9) compares the actual physical cumulant to a computable algebraic-filter expression at the specified \(\rho=\lambda^{-1}\), not to a presumed independent-noise law.

The companion replay uses the ordinary integer force polynomial and exact rational guards. No finite computation substitutes for the analytic pressure/semiclassical proofs. At large \(p\), this result certifies neither a sign for every nonlinear cumulant nor convergence of a formal Edgeworth series.

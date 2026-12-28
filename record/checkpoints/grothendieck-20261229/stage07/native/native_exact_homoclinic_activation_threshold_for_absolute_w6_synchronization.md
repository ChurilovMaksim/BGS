# The exact homoclinic activation energy for absolute W6 synchronization

Use the original deterministic kicked torus map \(F=\mathfrak h L\mathfrak h^{-1}\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), the actual full signed coefficients \(\beta_{N,m}(\mathfrak h X)\) at \(X\in G_m=\operatorname{Fix}L^m\), and all sufficiently large odd \(N\) with \(N<m<2N\). We write \(\beta(X)\) for this literal weight, including proper repeats. No coupling, characteristic, trajectory or phase average is introduced. Fix **any** nonnegative Hölder pair potential \(V\) on the physical four-torus with \(V(x,y)=0\) exactly on the diagonal. Symmetry will be specified only where needed. A concrete analytic choice is
\[
 V(x,y)=-\log\!\left[\tfrac34+\tfrac18\cos(2\pi(q_x-q_y))
                              +\tfrac18\cos(2\pi(p_x-p_y))\right].
\]
The real bracket is between \(1/2\) and 1, is 1 exactly on the physical diagonal, and has full coordinate projections. This is a measurement weight on the original series, not a new random physical evolution.

In bare coordinates set \(\Theta(X,v)=V(\mathfrak h X,\mathfrak h(X+v))\). For a real cooling strength \(K\ge0\), put
\[
 E_m(X,v)=\sum_{t=0}^{m-1}\Theta(L^tX,L^tv),\quad
 W_0(X,Y)=e^{-K E_m(X,Y-X)},\quad
 D_m=\sum_X|\beta(X)|^2,\quad
 Z_m(K)=\sum_{X,Y}|\beta(X)\beta(Y)|W_0(X,Y).
\]
Here \(D_m\) denotes the diagonal **mass**, not the cardinality \(|G_m|\). Let \(\mathcal H(L)=\{v\in\mathbb T^2:L^tv\to0\ (t\to\pm\infty)\}\). The exact activation energy is the classical, physical-potential-dependent variational constant
\[
 \Delta=\inf_{\substack{X\in\mathbb T^2\\v\in\mathcal H(L)\setminus\{0\}}}
              \sum_{t\in\mathbb Z}\Theta(L^tX,L^tv).                  \tag{1}
\]
It is strictly positive and finite. The infimum need not be asserted attained. It varies with the actual nonlinear conjugacy and potential, not just with the unstable eigenvalue.

**Theorem.** For every \(0<\epsilon<\Delta\), there exist \(a,b,c,C,K_0>0\), depending on the fixed potential, map and \(\epsilon\), such that for every large level and \(K\ge K_0\),
\[
 \begin{split}
 Z_m(K)-D_m&\ge D_m\{(1+a e^{-K(\Delta+\epsilon)})^{b m}-1\},\\
 Z_m(K)-D_m&\le C D_m\{(1+C e^{-K(\Delta-\epsilon)})^m-1
                                                   + e^{-c K m}\}.     \tag{2}
 \end{split}
\]
Thus for every fixed \(\delta>0\), above \(K=(\Delta^{-1}+\delta)\log m\) the entire unsigned noncoincident mass tends to zero; below \(K=(\Delta^{-1}-\delta)\log m\) it grows at least as \(\exp(c_\delta m^{\eta_\delta})-1\) for some \(\eta_\delta>0\) whenever this lower-strength range is nonempty. The latter follows also for bounded or vanishing \(K\) by monotonicity. For \(K/\log m\to\infty\) the upper error is smaller than every inverse polynomial. This is the **sharp leading coefficient** for positive total-variation isolation of a given true coincident-root alignment; no behavior within an \(o(\log m)\) layer about the threshold is claimed. In particular at every fixed finite \(K\) the absolute paired mass is exponentially large in \(m\).

There is an exact low-temperature exponential asymptotic for the excess positive free-energy rate. For clarity it needs no transfer of a pressure theorem for the signed observable. Let \(P^+(K)\), \(P^-(K)\) be respectively the joint limsup and liminf of \(m^{-1}\log Z_m(K)\) along the indicated dimension/clock regime at **fixed** \(K\). Both are positive for every finite \(K\), and
\[
        \lim_{K\to\infty}-K^{-1}\log P^\pm(K)=\Delta .                 \tag{3}
\]
One can therefore interpret (1) without first asserting an equality of the limsup and liminf or a prefactor at the critical scaling.

**Relation to existing results.** TRACE652, \(\textit{physical_native_raw_synchronized_diagonal}\) (D2), already proves a *signed* \(1+o(1)\) coincident-root law with fixed regular analytic damping and a sum of offset weights \(m+o(m)\). TRACE655 even treats a polynomial floor with full absolute growth. Those assertions do not bound rootwise absolute errors and their offset sum is not a once-counted union. Here the sign is irrelevant, arbitrary individual-root tests are permitted in the norm estimate, the entire activation exponent and sharp growing-strength threshold are identified, and the once-counted geometric union is controlled in §4. The Green pulse construction and separate Hölder modulus costs for sparse native carries already occur in TRACE1863 and its cited sparse-carry predecessors: they are ingredients, not the new conclusion. No fixed-strength signed law, Bell-guiding gap, or evaluation of the surviving unmarked interference is being claimed as a new consequence of (2).

## 1. Actual modulus, compactness away from the diagonal and exact carry coordinates

At \(N<m<2N\) the pointwise absolute input on **all** bare labels is
\[
 |\beta(X)|=\exp[-S_m\phi(X)/2]\,(1+O(1/N))
\]
for a fixed Hölder unstable log-multiplier \(\phi\) pulled back to the bare torus, uniformly including imprimitive labels: TRACE1227, \(\textit{physical_primitive_diagonal_phase_modulus_joint_20261208}\) §1 (3)–(4) and its definition of \(r_m\). TRACE1249 gives \(D_m=1+O(e^{-cm})\) on the macroscopic band (or \(D_m\to1\) suffices here). The probability \(\mu_m(X)=|\beta(X)|^2/D_m\) is exactly invariant under \(L\) by cyclic invariance. It assigns a fixed positive lower mass, uniformly eventually, to each *fixed* nonempty open set: use a smooth nonnegative plateau in its physical image, the stability-weighted periodic equidistribution theorem and the preceding pointwise modulus comparison. The determinant and inverse unstable multiplier have ratio \(1+O(5^{-m})\) on closed orbits. This is a single fixed-test fact, not a presumed exponentially accurate transfer for growing localized tests. The structural conjugacy and inverse are Hölder on the compact torus. Thus, for some \(0<\alpha\le1\) after weakening exponents,
\[
 |\Theta(X,u)-\Theta(X,v)|\le C d(u,v)^\alpha,\qquad
 \Theta(X,u)\le C d(u,0)^\alpha ,
\]
uniformly in \(X\); the dependence on \(X\) is jointly continuous. Every fixed positive lower bound on \(d(u,0)\) forces a strictly positive lower bound on \(\Theta\), uniformly in \(X\), by compactness, injectivity of \(\mathfrak h\), and the exact zero set of \(V\). Use \(d\) from centered sup distance and the same or a smaller \(\alpha\) for \(\phi\).

For a periodic displacement \(v\in G_m\) choose the deterministic centered lifts \(z_t\in[-1/2,1/2)^2\) of \(L^t v\). The carries \(c_t=z_{t+1}-L z_t\) belong to a fixed finite integer alphabet \(\mathcal A\), independent of \(m,N\); write \(M=\max(1,|\mathcal A|-1)\). The cyclic carry sequence determines \(v\) uniquely: the real inhomogeneous recurrence has a unique \(m\)-periodic solution since \(I-L^m\) is invertible. Zero carries give \(v=0\). There is \(r_0>0\) such that \(c_t\ne0\) implies \(d(L^tv,0)\ge r_0\): if \(\|z_t\|_\infty<1/(4\|L\|_\infty)\), then \(Lz_t\) already lies strictly in the centered cell. Hence each nonzero carry forces cost at least \(v_0>0\) at its own date for **all** bases. The same applies to a nonzero homoclinic sequence; if it had no carries its bounded real lift on the full line would be zero by hyperbolicity. Thus \(\Delta\ge v_0\).

For explicit finite-energy pulses let \(P_s,P_u\) be the spectral projections of \(L\) on its contracting and expanding eigenspaces. The real two-sided Green response to one carry \(a\in\mathbb Z^2\) at date \(r\) is
\[
 \mathcal G(t-r)a=
 \begin{cases}
 L^{\,t-r-1}P_s a,&t\ge r+1,\\
 -L^{\,t-r-1}P_u a,&t\le r .
 \end{cases}                                                         \tag{4}
\]
It solves \(z_{t+1}-Lz_t=\mathbf1_{t=r}a\) and has norm \(\le C\lambda^{-|t-r|}\|a\|\). For \(a=(1,0)\), \(P_s a\notin\mathbb Z^2\): it is nonzero on an irrational line, since \(a\) belongs to neither eigenspace. Projection modulo the lattice gives a nonzero homoclinic, and its energy is finite by the Hölder bound. This proves \(\Delta<\infty\). A general homoclinic displacement has only finitely many carries because its centered lifts tend to zero in both tails, and its lifts there are exponentially decreasing by (4). A bounded periodic or bi-infinite real carry solution is exactly \(\sum_r\mathcal G(t-r)c_r\), with periodic extension of the carries if appropriate; the sum converges absolutely for bounded carries, solves the equation, and a bounded homogeneous solution on the whole line is zero.

## 2. Upper bound: isolate each carry cluster without paying its diameter

Fix a large integer gap length \(R\). For a word with \(j>0\) nonzero carries, if no cyclic jump *between successive nonzero dates* exceeds \(R\) then \(j\ge m/R\). There are at most \((M+1)^m\) such words and their energy is at least \(v_0m/R\). At \(K\) large (depending on \(R\)) their total \(\sum_v\sup_X W_0(X,X+v)\) is at most \(e^{-c_R K m}\). Otherwise cut across all distances \(>R\), obtaining \(s\ge1\) clusters, each a consecutive list of nonzero dates with internal distances \(\le R\). Work on the periodic lift of this list to the full integer line and assign each cluster its consecutive cell \(I\) between the midpoints of the adjacent long gaps (ties assigned consistently). Every time is assigned once per period.

Make the isolated real displacement \(z_t^C\) of cluster \(C\) by (4) using its carries alone on the line, with no periodic copies. It is homoclinic after reduction modulo \(\mathbb Z^2\). The following two error bounds hold with a constant independent of all cluster lengths and carry counts:
\[
 \sum_{t\in I}\|z_t-z_t^C\|^\alpha+
             \sum_{t\notin I}\|z_t^C\|^\alpha
                        \le C_\alpha\lambda^{-\alpha(R/2-2)} .         \tag{5}
\]
Indeed \(z_t-z_t^C\) is the linear superposition of the bounded carries outside the two long gaps bordering the cluster (including its exterior periodic copies). Measure from either endpoint of \(I\): the first exterior input is at distance at least \(R/2-2\), growing by one per site into \(I\); bounded carries and the geometric kernel sum bound that side's field by \(C\lambda^{-(R/2-2)-\mathrm{dist}(t,\partial_{\rm side}I)}\). Sum its \(\alpha\)-power over \(I\). On the outside of \(I\) apply the same one-sided bound to the cluster's interior inputs. This proves (5) with no factor equal to cell length, cluster diameter, or number of remote clusters. The bound also holds when one cluster has only its own periodic copies on both sides. At a nonzero carry of \(C\) the true torus displacement is at distance \(\ge r_0\). For sufficiently large \(R\) the isolated displacement at that date therefore stays away from zero by (5); it is not an integer-valued zero-homoclinic artifact. The energy of this whole isolated pulse against the full true orbit of this very base \(X\) is thus at least \(\Delta\), using (1) and shifting the time origin if the cell crosses zero. Equation (5), the Hölder bound inside \(I\), and the cost of the missing isolated tails outside \(I\) give
\[
                  E_m(X,v)\ge (\Delta-\epsilon_R)s,\qquad
                  \epsilon_R\le C_\alpha\lambda^{-\alpha(R/2-2)} .
\]
This holds simultaneously with \(E_m(X,v)\ge v_0 j\). Choose \(R\) large and then \(0<\delta_0<1\) small so that taking a convex combination gives
\[
                  E_m(X,v)\ge(\Delta-\epsilon)s+\delta_0v_0 j .        \tag{6}
\]
The gap separating two clusters is not assumed to be the distance to the true diagonal throughout their full internal spans.

With \(s\) clusters and \(j\) nonzero dates the number of cyclic rooted carry words is at most \({m\choose s}(2 R M)^j\). Choose the set of starts (immediately after a gap \(>R\)), order it cyclically starting at its smallest date, give the \(s\) ordered clusters positive sizes summing to \(j\) (at most \(2^j\) choices), and select their internal spacings and nonzero letters. This overcounts but misses none. For \(K\ge K_0\), take \(2RM e^{-K\delta_0v_0}\le1/2\) in (6). The sum over \(j\ge s\) is bounded by a fixed constant for each \(s\); the binomial sum over \(s\ge1\), plus the preceding no-long-gap estimate, gives the desired upper bound on \(\sum_{v\ne0}\sup_X W_0(X,X+v)\). For each \(v\), \(\sum_X|\beta(X)\beta(X+v)|\le D_m\) by Cauchy and translation of the finite bare group. This proves the upper part of (2), without replacing that factor by the exponential product of two full unsigned one-shore masses.

## 3. Lower bound: plant almost-optimal physical homoclinics only at eligible base visits

Choose a nonzero homoclinic \(v_*\) and a base \(X_*\) of energy \(<\Delta+\epsilon/4\). Take its centered real lift orbit \(a_t\) and shift the time origin so \(d(a_0,0)=d_*>0\) on the torus. It has \(\|a_t\|\le C_*\lambda^{-|t|}\) by finite support of its carries and (4); \(C_*\) may depend on the chosen competitor. The energy function
\[
                 X\longmapsto\sum_{t\in\mathbb Z}\Theta(L^t X,a_t)
\]
is continuous: every finite part is continuous and its tails are uniformly summable by Hölder vanishing on the diagonal. Consequently a fixed nonempty open neighbourhood \(U\) of \(X_*\) has isolated-pulse energy \(<\Delta+\epsilon/2\) everywhere in \(U\).

Fix a large separation \(J\), depending only on the chosen pulse and \(\epsilon\). Use the cyclic grid \(0,J,\ldots,(\lfloor m/J\rfloor-1)J\), with also the final wrap separation \(\ge J\). For any subset \(S\) of that grid, define a true periodic displacement by reducing
\[
            z_t^S=\sum_{r\in S}\sum_{q\in\mathbb Z}a_{t-r+qm}
                    \quad \text{mod }\mathbb Z^2 .                    \tag{7}
\]
The series is absolutely convergent; its carries before reduction are sums of true integer carries, so its torus projection evolves by \(L\) with exact period dividing \(m\). It specifies one \(v_S\in G_m\). Different subsets give different elements: at a date \(r\) of their symmetric difference the torus difference is \(\pm a_0\) plus the real tails from all other separated pulses and periodic copies, of norm \(O_*(\lambda^{-J/2})<d_*/2\) for large \(J\). This decodes the chosen sites without assuming their summed real lifts are themselves centered. The case \(S=\varnothing\) gives the coincident displacement.

For each physical bare root \(X\), declare a grid site \(r\) eligible if \(L^rX\in U\). Select *only* its eligible sites, with \(n_X\) their total number. For every subset \(S\) of these sites, assign each selected pulse its Voronoi interval on the cyclic lift as above. On this interval its total field differs from its isolated \(a_{t-r}\) by an \(\ell^\alpha\) error \(O_*(\lambda^{-\alpha J/2})\), summing other separated pulse tails on both edges as in (5). The actual energy from this interval is therefore at most the full isolated energy at \(L^r X\), plus \(\epsilon/2\) for large \(J\). Hence \(E_m(X,v_S)\le(\Delta+\epsilon)|S|\). Also \(\sum_{t=0}^{m-1}d(L^t v_S,0)^\alpha\le C_*|S|\) by (7), subadditivity of the \(\alpha\)-power and summation of a single pulse. The Hölder ground modulus then yields
\[
              |\beta(X+v_S)|/|\beta(X)|\ge c_*^{|S|}                 \tag{8}
\]
for some \(0<c_*<1\), uniformly for all large \(N\). Indeed the additive potential sums differ by at most \(C|S|\); for \(|S|\ge1\) the uniform multiplicative relative error is absorbed in this power, and for \(|S|=0\) the ratio is exactly one. This remains a true modulus estimate even when some of these roots are imprimitive.

Sum (8) times the true positive mask over the distinct nonempty subsets for this *one* root \(X\), then over \(X\), obtaining
\[
  (Z_m(K)-D_m)/D_m\ge
    \mathbb E_{\mu_m}\big[(1+c_* e^{-K(\Delta+\epsilon)})^{n_X}-1\big].
\]
Here the pulse library is allowed to be selected after \(X\) because this is a lower bound for an unsigned sum of genuine tuples already present. No such step would be legitimate on signed amplitudes. By exact cyclic invariance,
\(\mathbb E_{\mu_m} n_X=\lfloor m/J\rfloor\mu_m(U)\ge b m\) for a fixed \(b>0\), by §1. Convexity in \(n_X\) proves the lower part of (2). In particular no positive probability was assumed for simultaneously forcing many specified base visits on a periodic bridge.

For \(K\ge(\Delta^{-1}+\delta)\log m\), choose the fixed \(\epsilon\) so \((\Delta-\epsilon)(\Delta^{-1}+\delta)>1\); the upper expression in (2) tends to zero. On the other side choose \((\Delta+\epsilon)(\Delta^{-1}-\delta)<1\) and use the lower bound. To obtain (3), first fix \(K\ge K_0(\epsilon)\) and take the normalized logarithmic limsup/liminf in \(m,N\); \(D_m\to1\) and the dense-word exponential term is harmless. The resulting rates are sandwiched between \(b\log(1+a e^{-K(\Delta+\epsilon)})\) and \(\log(1+C e^{-K(\Delta-\epsilon)})\). Let \(K\to\infty\), then \(\epsilon\downarrow0\). Monotonicity transfers strict positivity to smaller fixed \(K\). This proves (3) without exchanging the thermodynamic and cooling limits.

## 4. All relative dates once, arbitrary rootwise tests, and the canonical ramp

Let \(W_s(X,Y)\) be \(W_0\) with \(Y\) replaced by \(L^sY\). Choose *any* nonempty set \(I\subset\{0,\ldots,m-1\}\) and put
\[
   \mathcal U_I(X,Y)=1-\prod_{s\in I}(1-W_s(X,Y)),\qquad
   \mathcal D_I=\{(X,Y):X=L^sY \text{ for some }s\in I\}.
\]
This is a once-counted positive union resolution, NOT the sum of its offset masks. On \(\mathcal D_I\) it is exactly 1; outside it is nonnegative and at most \(\sum_{s\in I}W_s\). Rerooting the second root does not change \(|\beta(Y)|\), so
\[
  \sum_{X,Y}|\beta(X)\beta(Y)|
           |\mathcal U_I-\mathbf 1_{\mathcal D_I}|
                        \le |I|\,[Z_m(K)-D_m].                       \tag{9}
\]
In particular every bounded individual-root test, even non-Wiener and not reroot-invariant, may multiply this error. For all \(m\) offsets the predicate is exactly the same true geometric orbit, with no artificial multiplicity when it has a proper period. Thus above the sharp coefficient the smoothed union differs in the physical weighted total-variation norm by \(o(m)\), and for \(K/\log m\to\infty\) by every inverse polynomial. Below the coefficient its absolute distinct-orbit mass is at least the stretched-exponential lower from one offset minus the \(O(m)\) entire same-geometric mass, so the once-counted geometric total variation is not \(o(m)\) either. This uses \(\mathcal U_I\ge W_s\) and double counts no root pair in the lower bound. In particular the transition coefficient for the all-offset Boolean resolution relative to the \(m\)-scale is again exactly \(\Delta^{-1}\).

For symmetric \(V\), the all-offset weight is symmetric and separately invariant under rerooting. The actual unmarked same-geometric score is \(m+o(m)\) by the true full squared modulus and imprimitive estimate. Its value \(+4\) after the canonical normalized clock sum is therefore also given by this *single*, explicit positive full-projection joint resolution above the threshold, uniformly testing individual roots in the error. The complementary factor \(\prod_s(1-W_s)\) annihilates the exact same-orbit pairs and equals the original distinct sector to \(o(m)\) in weighted total variation. On the \(41^n\) tower, removal of the genuine nonzero arithmetic radical from this comparison is legitimate by its independent absolute bound TRACE1958 (5). Thus the signed target \(-4/3\) may equivalently be tested with this concrete complementary factor and the original normalization. Its value remains undetermined. At a fixed \(K\) the known positive/negative interference can be essential even when a signed coincident-root law holds; (2) gives no positive argument for suppressing that signed bulk without the growing cooling strength.

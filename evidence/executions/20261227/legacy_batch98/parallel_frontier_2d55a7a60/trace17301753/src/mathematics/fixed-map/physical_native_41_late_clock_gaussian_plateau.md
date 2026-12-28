# Late-clock Gaussian traces on the literal 41-power tower

**Claim ID:** `BGS-TRACE-826`. 17 December 2026. Project proof. Independent internal checks are recorded in the accompanying receipt. No external refereeing or literature priority claim.

**Abstract.** Keep the original zero-boundary Floquet matrix \(U_N=e^{iN10^{-80}A_N}M_N\) and take \(N=41^n\). At each fixed \(N\), first take the integer Cesàro average in a clock start \(M\). Then, as \(n\to\infty\), \(N^{-1/2}\operatorname{Tr}U_N^M\) converges in law and mixed moments to a standard circular complex Gaussian. Fixed distinct translated offsets have independent Gaussian limits. The translated canonical post-Heisenberg square-tent energy has exact first moment \(W_N/N\to8/3\), and its variance tends to zero. The proof uses a 41-adic separation theorem for the true kick generator, a 5-adic discriminant calculation, and monodromy of the secular polynomial on its algebraic phase torus. This is not a local spacing theorem, a claim for a prescribed start \(M=0\), or an estimate of the onset of the late averages. Neither the matrix, the coupling, nor the boundary condition is averaged or changed.

## 1. Model and precise statements

Write \(e_N(s)=e^{2\pi i s/N}\), \(h=2^{-1}\pmod N\), and retain the [raw Weyl dictionary](fixed_model_symmetry_theorem.md):
\[
(T_N(a,b)\psi)(x)=e_N\big(b(x+ha)\big)\psi(x+a),\qquad
(M_N)_{xy}=N^{-1/2}e_N\!\left(-8^{-1}(3x^2-2xy+3y^2)\right).
\]
In the second formula the inverse is modular. The raw quantization sends \(e^{2\pi i(kq+\ell p)}\) to \(T_N(\ell,k)\); the centered kick symbol is
\[
\begin{split}
r(q)&=(1-\cos 14\pi q)(1+\cos2\pi q),\\
a(q,p)&=\cos14\pi q+\frac{r(q)}{10}+\frac{r(q)\sin2\pi q}{100}
+\frac{r(q)\cos(2\pi p-\alpha)}{100}-\frac1{10},\\
e^{i\alpha}&=(-3+4i)/5 .
\end{split}
\]
Thus \(A_N\) is the original Hermitian quantization of \(a\), and \(U_N=e^{iN\tau A_N}M_N\) for the literal \(\tau=10^{-80}\). All powers below are powers of this same \(U_N\). Set
\[
z_N(j)=N^{-1}\operatorname{Tr}U_N^j,\qquad
\mathbb E_N f(M)=\lim_{B\to\infty}\frac1B\sum_{M=0}^{B-1}f(M),
\qquad
X_N(M;k)=N^{-1/2}\operatorname{Tr}U_N^{M+k}.
\]
The expectation exists for polynomial observables in finitely many powers and for continuous tests of their trace vector: this is Cesàro Haar on the closed cyclic subgroup of its finite eigenvalue phase torus.

**Theorem 1 (arithmetic exception at fixed support).** For every fixed \(r\ge2\) there is a constant \(C_r\) such that, for all sufficiently large \(n\), the eigenvalues \(\lambda_1,\ldots,\lambda_N\) of the actual \(U_N\) can be labeled with an exceptional set \(E_{r,N}\) of size at most \(C_r\). Any relation
\[
\prod_j\lambda_j^{u_j}\in\overline{\mathbb Q}^{\,\times},\qquad
u\in\mathbb Z^N,\qquad |\operatorname{supp}u|\le r
\]
is supported on \(E_{r,N}\). The set is common to all such relations, not chosen separately for each. If
\[
41^{s_r-1}> r^{r/2}(128\cdot2^{r-1})^r,\qquad
C_r=2(41^{s_r-1}-1),
\]
this value of \(C_r\) works once \(41^{n-s_r+1}-2>r\). No fixed bound uniform in \(r\) is asserted.

**Theorem 2 (late mixed trace moments).** Let \(h,k\) be fixed, and let \(a_i,b_j\) be signed integer offsets, allowed to depend on \(N\). Then, with the time average taken first,
\[
\mathbb E_N \prod_{i=1}^{h}X_N(M;a_i)\prod_{j=1}^{k}\overline{X_N(M;b_j)}
=
\mathbf1_{\{h=k\}}\sum_{\sigma\in S_h}\ \prod_{i=1}^{h}z_N(a_i-b_{\sigma(i)})
+O_{h+k}(N^{-1/2}).
\]
Consequently any fixed collection of offsets with convergent covariance entries \(z_N(a_i-a_j)\) has the centered circular complex Gaussian limit with those entries as its covariance. In particular at fixed distinct offsets the limiting components are independent \(\mathcal{CN}(0,1)\); the variance convention is \(\mathbb E|Z|^2=1\). A single late intensity \(N^{-1}|\operatorname{Tr}U_N^M|^2\) tends to the unit-mean exponential law.

**Theorem 3 (translated canonical square-tent).** Let
\[
w(t)=16(1-4|t-3/2|)_+^2,\quad W_N=\sum_{m\in\mathbb Z} w(m/N),\quad
V_N^{\rm slide}(M)=\sum_{m\in\mathbb Z}w(m/N)|z_N(M+m)|^2.
\]
At every \(N=41^n\),
\[
\mathbb E_N V_N^{\rm slide}=\frac{W_N}{N}
=\frac83-\frac{32}{3N^2}+\frac8{N^3}.
\]
As \(n\to\infty\),
\[
\operatorname{Var}_{\mathbb E_N} V_N^{\rm slide}
=O\!\left((\log N)^{-1}+C_4^4 N^{-2}\right).
\]
For every \(\epsilon>0\), the upper natural density in integer \(M\ge0\) of deviations exceeding \(\epsilon\) from \(8/3\) tends to zero as \(N=41^n\to\infty\). The translate at \(M=0\) is the original canonical observable; the theorem does not evaluate that translate.

## 2. Context and order of limits

* [TRACE-378](frozen_projective_kronecker.md) proves full projective time-orbit equidistribution in 43 certified dimensions \(N\le101\), including \(N=41\). The present theorem covers the whole prime-power tower in the dimension limit but gives only a fixed-support arithmetic exception theorem, not full projective Haar at each level.
* [TRACE-661](physical_native_raw_clock_short_block_rank.md) gives field rank in the actual first Heisenberg band; that is an algebraic-rank statement, not an estimate of the unshifted band. [TRACE-113](fixed_kick_uniform_trace_bound.md) supplies the short-trace bound used below; [TRACE-651](physical_native_raw_leclerc_pressure_prefix.md) extends the useful logarithmic prefix. Neither such prefix theorem determines the order-one unshifted energy.
* [TRACE-375](marked_long_window_plateau.md) gives true late mean and lag covariance for the original coherent marks, with an explicit gap-dependent sufficient window; its central comparator already covers second-order moments. The present theorem comes from bounded-support arithmetic and gives **higher unmarked** moments and translated full-band concentration, not an improved time threshold.
* [TRACE-749](physical_native_marked_log_frame.md) bounds an explicitly marked coherent energy on arbitrary translated windows. [TRACE-427](physical_relative_echo_late_blocks.md) treats the relative echo of two couplings on every sufficiently long window. [TRACE-678](physical_native_sparse_split_orbit_echo.md) reads a native return through a sparse carrier average on a different prime-power tower, without evaluating that return. The observable here is the **unmarked trace of one fixed matrix**, and the quantifier is an infinite Cesàro limit, not every translated window.
* [TRACE-536](physical_native_bloch_algebraic_literal_haar.md) obtains Haar projective conjugacy-class statistics at the literal coupling by averaging genuine returns over compatible boundary twists. [TRACE-537](physical_native_bloch_literal_late_clock_sine2.md) makes a late Sine₂ statement for those compatible returns. No compatible twists, random spectral origin, or local spacings occur here. The two limit statements use different measures.

## 3. The actual kick has no rationally collinear triple

The p-adic kick analysis is given in detail because it supplies the needed projection geometry on the actual tower. All non-Archimedean inequalities in this section concern the kick, not Archimedean Floquet phase distances.


### 3.1. Local coordinates, exact Hilbert tiles, low branch data

Use \(L=200D_\omega^{-1}P^*A_NP D_\omega\) of the [exact Jacobi representation](frozen_kick_rank_boundary.md) and [FM-008](frozen_algebraic_spectral_simplicity.md), \(x_j=(N+1)/2+j\bmod N\), with nonzero real edge \(r((j+1)/N)\) for \(0\le j<N-1\). Let \(p=41\), \(\pi=\zeta_N-1\), \(v_\pi(\pi)=1\) and \(e=v_\pi(41)=40\cdot41^{n-1}\), choosing the 41-adic place with \(i\bmod41=9\). Put \(\eta=\sum_{j=1}^{40}(-1)^{j+1}\pi^j/j\), a unit multiple of \(\pi\), not the true p-adic logarithm of \(\zeta_N\). Normalize \(J=(L-180I)/(-49\eta^2)\); its eigenvalues are \(\theta_i\). All entries integral. In particular \(\zeta_N^{(N+1)/2}\) equals the unique near-one square root of \(\zeta_N\), so half-integer \(x=j+1/2\) is the correct base site coordinate. A block translated by s grid sites uses the exact factor \(y=\zeta_N^s=1+\eta u\) in each trigonometric argument. Composition of shifts is exactly multiplication of y: the new parameter at child offset \(a\) is \((\zeta_N^a(1+\eta u)-1)/\eta\). At the final lattice edge the bond is exactly zero; all intermediate joins are the actual Jacobi links.

The unshifted size-41 tile is an open tridiagonal matrix \(J_1(u)\). For \(u=0\) expand in the formal \(\eta\) coordinate mod \(\pi^{38}\) by
\[
  C_k(x)=\sum_{m\ {\rm even}}\frac{(kx)^m}{m!}\eta^m,\quad
  S_1(x)=\sum_{m\ {\rm odd}}\frac{x^m}{i\,m!}\eta^m,\quad
  r_x=(1-C_7(x))(1+C_1(x)).
\]
Its diagonal is \((200C_7(x)+20r_x+2r_xS_1(x)-200)/(-49\eta^2)\), and edge \(r_{j+1}/(-49\eta^2)\) with x in r equal to \(j+1\). Truncate the raw series at degree 39 (40! is a unit) so all normalized coefficients through degree 37 are exact in \(\mathbb F_{41}\). For first derivatives with respect to the actual u in \(y=1+\eta u\), differentiate each coefficient \(x^m\) by \(mx^{m-1}\): this follows from logarithmic derivative \(\partial_u y|_0=\eta\), and no higher formal logarithm is needed. The leading sign-gauged block is
\[
 -(j+1)^2(f(j+1)-f(j))-j^2(f(j-1)-f(j))-\tfrac12 f(j)
\]
on polynomials of degree at most 40 over \(\mathbb F_{41}\), giving \(\lambda_d=-d(d+1)-1/2\) for \(0\le d\le40\), double labels \(d,40-d\) for \(0\le d<20\), simple d=20.

The following exact tile data have the exact finite recurrence in Appendix A. For d<20 the two secular roots in the cluster split at order \(s_d\) (the quadratic factor discriminant has initial coefficient \(\Delta_d\eta^{2s_d}\)). Both branches have translation derivative at \(u=0\) of valuation \(m_d\). For d=20 take \(s=0\). Every listed leading coefficient is nonzero.
\[
\begin{array}{c|rrrrrrrrrrrrrrrrrrrrr}
d&0&1&2&3&4&5&6&7&8&9&10&11&12&13&14&15&16&17&18&19&20\\
s_d&7&7&6&6&6&5&5&5&4&4&4&3&3&3&2&2&2&1&1&1&0\\
\Delta_d&11&24&40&2&15&20&14&31&16&18&1&5&11&3&20&40&21&8&26&21&-\\
m_d&8&8&9&9&9&10&10&10&11&11&11&12&12&12&13&13&13&14&14&15&15
\end{array}
\]
The derivative coefficient \(\partial_u\theta\,\eta^{-m_d}\) in the two branches, packed as \(a+41b\) for \(a+b\sqrt{27\bmod41}\), is respectively
\[
(205,1476),(1599,82),(40,1),(19,22),(164,1517),
(12,29),(779,902),(8,33),(7,34),(21,20),(2,39),
(16,25),(1312,369),(1189,492),(29,12),(39,2),(29,12),
(3,38),(656,1025),(23,23).
\]
For d=20 it is 33. Note this ordering chooses the least packed square root of \(\Delta_d\) as the plus branch; interchanging signs does not matter. All 41 base branches lift to the at-most quadratic unramified extension of \(\mathbb Q_{41}(\zeta_N,i)\) by Hensel at the scaled simple roots. These local fields are used only for the proof, not for modifying the real kick.

**A curvature fact needing no large replay.** For the base branch \(\beta(u)\) in cluster d, \(v_\pi(\beta'(0))=m_d\), and the quadratic coefficient \(\beta_2\) at 0 has \(v_\pi(\beta_2)=-s_d\). At \(\eta=0\), the sign-gauged cyclic form of the translated leading block on polynomials is conjugate by \(f(j)\mapsto f(j+u)\) to the u=0 block; its finite-difference expression preserves degree, so no reduction artifact. The open form removes the wrap edge \(-u^2\) in that gauge. In \(\det(\lambda I-J_{\rm open})\), the \(u^2\) coefficient at \(\eta=0\) is \(-2\) times the unit extremal adjugate entry \(\prod_{j=1}^{40}(-j^2)=1\bmod41\), hence -2. (An independent continuant at each of the 21 residue roots gives 39.) A change between \(y=1+\eta u\) and \(y=\exp(\eta u)\) has no effect on this residue. Implicit differentiation divides this unit by a secular derivative of valuation \(s_d\); the terms involving the already listed \(\beta'(0)\) have positive valuation and cannot cancel.

The following stronger analytic statements hold on the whole disk \(v_\pi(u)\ge40\). Each first divided difference of \(\beta\) has valuation \(m_d\) and its leading residue equals that of \(\beta'(0)\); each second divided difference has valuation \(-s_d\) and its leading residue equals that of \(\beta_2\). This includes repeated arguments interpreted by derivatives. To see the coefficient bounds, write \(u=\pi^{2s_d}U,\ \theta=\beta(0)+\pi^{s_d}V\). The secular polynomial divided by \(\pi^{2s_d}\) is integral formally in U,V and has unit derivative in V at the origin. This follows from unit-normalized entries and \(v_\pi(\chi'(\beta(0)))=s_d\), the latter because its sole close sibling is separated by \(s_d\). Thus \(\beta(u)=\beta(0)+\pi^{s_d}\sum_{a\ge1}c_a(u/\pi^{2s_d})^a\), integral \(c_a\). The terms \(a\ge2\) in the first divided difference have valuation at least \(40-3s_d\ge19>m_d\); those \(a\ge3\) in the second have valuation at least \(40-5s_d\ge5>-s_d\). These series are Tate analytic after rescaling to the radius \(v_\pi(u)\ge40\).

### 3.2. Analytic gluing across all tile sizes

For each \(k\ge1\) call the translated length \(q_k=41^k\) open path \(J_k(u)\). Base tile size is 41. At level k, label eigenvalues by a base branch \(\beta\) and tile index \(b=0,\ldots,41^{k-1}-1\), and use the domain \(v_\pi(u)\ge R_k\), \(R_1=40\), \(R_k=q_{k-1}-1\) for \(k\ge2\) (so \(R_2=40\)). The following inductive properties are asserted in the corresponding one-variable Tate algebra over the unramified quadratic extension:

* There is a simultaneous eigenbasis with entries of nonnegative valuation and inverse minimum entry valuation at least -7. The eigenvalues are simple analytic functions on the domain.
* Each first and second divided difference in u has the same leading residue and valuation as the corresponding base branch, \(m_\beta\) and \(-s_\beta\).
* Distinct local branch labels still differ through their initial jets by exactly their base difference valuation (0 across d classes, \(s_d\) within siblings). For labels with the same base branch and different b,c, the exact difference valuation, uniformly in the disk, is
\[
 v_\pi(\theta_{k,\beta,b}(u)-\theta_{k,\beta,c}(u))
 =41^{1+v_{41}(b-c)}+m_\beta-1 .
\]
This is stronger than pointwise: the normalized difference has constant unit leading residue after substituting the disk coordinate, hence the analytic inverse with that norm exists.

The base analytic basis follows by the forward Jacobi recurrence normalized to first entry 1. Internal edges of every base tile are units in J. All eigenvectors are integral, the final entry is a unit by also propagating backward from a normalized final entry, and \(\chi'(\beta)=B r^{\mathsf T}r/r_{\rm last}\), \(B=\) product of internal edges, by the \((0,40)\) adjugate entry. Thus inverse basis rows are \(r^{\mathsf T}/(r^{\mathsf T}r)\) with valuation ≥-7. The analytic inverses have the same Gauss norm as the nonzero constant part since permitted variation first occurs far above these valuations.

Join 41 copies of level k, put \(Q=q_k\), and take the new disk \(v_\pi(u)\ge Q-1\). For the copies indexed a \(=0,\ldots,40\), the exact child parameter is \(u_a=(\zeta_N^{Qa}(1+\eta u)-1)/\eta\). All reside in the prior domain. For a different copy a' the parameter difference has valuation \(Q-1\) with constant unit leading residue (since \(v_\pi(\zeta_N^{Q(a-a')}-1)=Q\) whenever this join occurs). Thus corresponding eigenvalues in separate copies have gap valuation \(Q+m_\beta-1\), by their analytic first divided difference. Noncorresponding positions have the strictly lower inner gap, because variation of u at child sites has valuation ≥\(Q-1\) and their first difference has valuation \(m_\beta\). Accordingly the maximal gap valuation in the full disjoint collection is \(G\le Q+14\). A joiner is an original edge at a multiple of Q; \(r(\zeta_N^{Q a}(1+\eta u))\) has valuation at least \(2Q\), since \(z^7-1\) vanishes there to order at least Q and the other factors are units. In normalized J it has valuation ≥\(2Q-2\). Conjugating by the direct sum of the above bases yields a perturbation E of a fully diagonal matrix, whose entry minimum is \(E_0=2Q-9>G\) and whose diagonal entries are **zero** (it joins different blocks only). These are coefficientwise Tate bounds; they do not depend on dimension.

For each unjoined diagonal value \(d_i\), the correction \(\Delta_i\) solves the scalar Schur fixed point
\[
 \Delta_i=E_{i,\neg i}\big((d_i+\Delta_i)I-D_{\neg i}-E_{\neg i,\neg i}\big)^{-1}E_{\neg i,i}.
\]
The inverse in the Tate algebra has minimum entry valuation at least \(-G\), by a diagonal inverse and Neumann series on the ball \(v_\pi(\Delta_i)\ge2E_0-G\). The right side maps the ball to itself and is strictly contracting, with valuation gain \(2(E_0-G)>0\) for differences. Thus the unique analytic correction has valuation at least \(2E_0-G\ge3Q-32\). Corresponding right eigenvectors are the standard column plus corrections of valuation ≥\(E_0-G>0\). The matrix of these columns is analytic and its inverse is integral by Neumann series. Composing with the direct sum of child bases does not accumulate a conditioning loss: the uniform inverse bound remains -7. The distinct gap valuations cannot change because \(\Delta_i\) has valuation >G.

For an analytic correction whose Tate valuation is ≥\(3Q-32\) on \(v_\pi(u)\ge Q-1\), its first and second divided differences have valuations at least \(2Q-31\) and \(Q-30\), respectively. This follows coefficientwise after scaling u by \(\pi^{Q-1}\) and expanding monomial divided differences; no assumption on a smaller pointwise ball is used. Since \(Q\ge41\), these are strictly above \(m_\beta\) and \(-s_\beta\). The child map \(u\mapsto u_a\) is affine of derivative \(\zeta_N^{Qa}\equiv1\bmod\pi\), so inherited first and second leading residues are preserved. This closes all the induction hypotheses.

In particular for the whole actual N×N matrix,
\[
0\le v_\pi(\theta_i-\theta_j)\le41^{n-1}+14<40\cdot41^{n-1}=v_\pi(41)\qquad(i\ne j).
\]
For n=1 the sharper max is 7. A further exact by-product is the local splitting over the same unramified quadratic field at 41 throughout the tower; no global Galois group assertion follows.

### 3.3. No rational affine collinearity in actual kick spectrum

Over Q, if a ratio of two nonzero differences of the \(\theta_i\) is rational, their valuations must be identical: rational nonzero valuations are multiples of e, whereas all differences have valuation in \([0,e)\). The affine rescaling from \(\ell_i\) to \(\theta_i\) leaves ratios invariant.

If two points share a base branch and a third does not, the first two have a gap of valuation at least \(41+8-1=48\), but the cross gap valuation is at most 7. Such a triple is excluded. If all three base labels differ, a hypothetical ratio has rational unit residue \(c\in\mathbb F_{41}\setminus\{0,1\}\): c=1 would make the third difference have valuation ≥e. Its entire first five \(\eta\)-jet acts just by this scalar. The exact finite comparison in Appendix A excludes any such collinearity among all 41 base vectors. Translated shifts affect these jets only at valuation ≥48, and join corrections later still, so the same comparison applies at every level.

It remains to consider three roots of one base branch \(\beta\), with distinct tile indices \(b_i\). If the two/further gap valuations differ, we are done. Otherwise all pairwise \(v_{41}(b_i-b_j)=d\). Set \(Q=41^{d+1}\le N/41\). All three have the same lower tile index in their respective length-Q blocks, and block indices \(a_i\) distinct modulo 41. Let \(\mu(u)\) be that same level-\((d+1)\) branch, \(\Delta=\zeta_N^Q-1\), \(u_i=((1+\Delta)^{a_i}-1)/\eta\). The actual three eigenvalues differ from \(f_i=\mu(u_i)\) by terms of valuation ≥\(3Q-32\): this is the first join error above those children and all further ancestor errors have still higher valuation. Exact child translations compose multiplicatively so there is no missing macro-digit effect.

Use divided differences with respect to the integers \(a_i\) (their differences are units). The first divided differences of \(u_i\) have valuation \(Q-1\) from \((\Delta/\eta)a_i\); the second has valuation at least \(2Q-1\) by subtracting that linear term in the binomial expansion. Hence the first divided differences of \(f_i\) have valuation \(Q+m_\beta-1\). The second divided difference, by the elementary two-term composition identity, has an initial term from \(\mu[u_1,u_2,u_3]\) times two first divided differences of u, of exact valuation \(2Q-2-s_\beta\). The other term has valuation at least \(m_\beta+2Q-1\) and cannot cancel it. The join errors do not change either conclusion, since \(3Q-32>2Q-2-s_\beta\) for \(Q\ge41\). Therefore the quotient of the two consecutive first divided differences of the true three \(\theta_i\) with respect to \(a_i\), minus one, has strictly positive valuation
\[
Q-1-s_\beta-m_\beta<e.
\]
It is nonzero and cannot be rational, contradicting collinearity. This completes the actual all-level noncollinearity proof, with finite checks certified by the replay in Appendix A.


## 4. Exact minor valuation and the residue of a two-branch discriminant

Put \(h_0=(N+1)/2\), \(x_j=h_0+j\bmod N\), \(\omega=(1+2i)/(1-2i)\), and let \(L=200D_\omega^{-1}P^*A_NP D_\omega\) in the real symmetric Jacobi coordinates of FM-007/008. Its off-diagonal entries are \(r_j=r((j+1)/N)\), \(0\le j<N-1\), where \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\). Its distinct real eigenvalues are \(\ell_i=200a_i\). Take a valuation above \(1+2i\), with \(v(5)=v(\omega)=1\). Every \(r_j\) is a unit because it equals \(-(z^7-1)^2(z+1)^2/(4z^8)\) with \(z\ne1\) of odd 41-power order; reduction of each such root preserves its exact order. L has integral entries and all \(\ell_i\) are integral.

Let \(m_I\) be the principal minor of \(M_N\) in an A-eigenbasis and write \(w_{ij}=v(\ell_i-\ell_j)\ge0\). For all I, \(k=|I|\),
\[
v(m_I)=-k(N-k)-\sum_{i\in I,j\notin I}w_{ij}.
\]
More precisely, if \(\chi(X)=\det(X-L)\), \(\Delta_I=\prod_{i<j\in I}(\ell_j-\ell_i)\) and \(B=\prod_{j=0}^{N-2}r_j\), put \(B^+_j=\prod_{a<j}r_a,\ B^-_j=\prod_{a=N-1-j}^{N-2}r_a\) (empty products are one), and
\[
D_k=(-1)^{k(k-1)/2}B^k\,F_k\big/\prod_{j<k}(B^+_j B^-_j),\quad
F_k=\det M_{\{N-k,\ldots,N-1\},\{0,\ldots,k-1\}}
\]
with M in the position path coordinates but **before** the \(\omega\) gauge. Then
\[
m_I=\omega^{-k(N-k)}D_k\frac{\Delta_I^2}{\prod_{i\in I}\chi'(\ell_i)}(1+\varepsilon_I),\qquad v(\varepsilon_I)>0 .
\]
Proof: use right/left continuant-polynomial eigenvectors with first/right and last/left entries one. Their pairing at \(\ell\) equals \(\chi'(\ell)/B\) by the \((0,N-1)\) adjugate entry. After dividing each row-subset alternant by \(\Delta_I\), it is integral, with exact unit at the initial right and terminal left consecutive subsets by the monic continuant recurrence. The \(\omega\) gauge of the middle matrix contributes \(\omega^{\sum\mathrm{cols}-\sum\mathrm{rows}}\); its unique minimum for rank k is terminal rows and initial columns. The extremal Fourier determinant is a unit by its consecutive Vandermonde formula; all others are integral. Its contraction gives the displayed formula, as all other terms have a positive additional valuation. Left terminal reverse order gives the sign in \(D_k\). The same proof with different row and column eigenvalue index sets gives nonzero minors (as in FM-008). No uniform Archimedean lower follows.

Consider a weight wall where exactly two kick exponents i,j tie at their particular value, with H the set of h indices strictly higher and \(q=h+1\). Different tied groups at different values are allowed. The local two-branch secular matrix at this weight is the Schur complement C of \(M_{H,H}\) on i,j; every numerator used below is nonzero. Its normalized discriminant is
\[
(T+1)^2-4\rho T,\qquad
\rho=\frac{m_{H+i+j}m_H}{m_{H+i}m_{H+j}},\quad
T=y\,c_{ii}/c_{jj},
\]
where \(y\) is the relative monomial weight \(X^{\nu_i-\nu_j}\). It has two simple nonzero roots: the discriminant of the quadratic in T is \(16\rho(\rho-1)\), and \(v(\rho)=2+2w_{ij}>0\). If \(\zeta=e_N(4^{-1})\), the exact reduction in the residue field is
\[
\overline{\rho/(\omega^2(\ell_i-\ell_j)^2)}
=R(\bar\zeta^q),\qquad
R(t)=-16 \frac{t^{56}(t-1)}{(t^{28}-1)^4(t^4+1)^4}\in\mathbb F_5(t). \tag{4}
\]
In fact the \(\chi'\) factors cancel and the Vandermonde quotient gives just \((\ell_i-\ell_j)^2\). The remaining constant is \(D_{q+1}D_{q-1}/D_q^2\). Write \(M_{ab}=N^{-1/2}u_aw_b\zeta^{ab}\) in path coordinates. The chirp ratio in \(F_{q+1}F_{q-1}/F_q^2\) is \(\zeta^{-6q}\); the Vandermonde monomial exponent \( -k(k-1)(k+1)/3\bmod N\) has second difference \(-2q\), and the residual product contributes \(\zeta^q-1\). The edge ratio is \(r_{q-1}r_{N-q-1}=r(q/N)^2\), and the reverse determinant sign is -1. Thus the scalar is \(-\zeta^{-8q}(\zeta^q-1)/r(q/N)^2\), which gives R. All denominators are units for \(1\le q<N\): neither 28 nor 4 imposes a nontrivial 41-power root, and \(t^4=-1\) is impossible at odd order.


## 5. Residue rigidity and the sparse Floquet relation

### 5.1. A fixed-size residue exclusion

Let \(R(t)\) be the rational function over \(\mathbb F_5\) in (4). For \(a\le r\) distinct nontrivial 41-power roots \(t_i\) in \(\overline{\mathbb F}_5\), any signed relation
\[
\sum_{i=1}^{a}\pm\sqrt{R(t_i)}=0
\]
is impossible if at least one input has order \(\ge41^{s_r}\). The same holds for \(\sqrt{-R}\).

Here is a proof with the degree threshold explicit. The product over all \(2^a\) sign choices of the linear forms in formal root variables \(Y_i\) is nonzero and invariant under each sign flip. It is therefore \(G(Y_1^2,\ldots,Y_a^2)\) with total degree \(2^{a-1}\). The \(R(X_i)\) in independent variables are algebraically independent: the full rational function field in the \(X_i\) is algebraic over the field of these nonconstant separate rational functions. Clearing denominators from \(G(R(X_1),\ldots,R(X_a))\) accordingly gives a nonzero polynomial \(F\) of degree at most \(D=128\cdot2^{a-1}\) in each variable.

Take \(t_i=x^{k_i}\) for a primitive \(41^s\)-th root \(x\) of maximal order in the inputs. Modulo 41 the order of 5 is 20 and \(5^{20}\equiv1+7\cdot41\bmod41^2\), so lifting gives
\[
[\mathbb F_5(x):\mathbb F_5(\mu_{41})]=H=41^{s-1}.
\]
Thus \(1,x,\ldots,x^{H-1}\) form a basis over \(\mathbb F_5(\mu_{41})\). If \(F(t_i)=0\), its monomials grouped by exponent of \(x\bmod H\) each sum to zero. Let \(S\) be the integer matrix of exponent differences within those groups. It has entries bounded by \(D\) and \(Sk=0\bmod H\). For any primitive-coordinate index \(i\) with \(41\nmid k_i\), the coordinate covector \(e_i\) cannot be in the rational row span of \(S\): Cramer's rule would give \(H\mid d k_i\) for a nonzero minor \(d\) of absolute size at most \(a^{a/2}D^a<H\). Therefore an integral vector \(u\in\ker S\) has \(u_i\ne0\). Substituting \(X_j=t_j Z^{u_j}\) gives the zero Laurent polynomial, because within each group every monomial acquires the same \(Z\)-power. Denominators in each substituted rational function are nonzero.

The resulting radical relation is impossible over an algebraic extension of \(\overline{\mathbb F}_5(Z)\). The square class of \(R(Y)\) is \(Y-1\); constants have trivial square class, and a nonconstant monomial has finite nonzero roots of odd multiplicity in \(Y-1\). Distinct square classes belong to independent characters of the multiquadratic extension, so treat each separately. For nonconstant monomials in the same class, remove 5th-power degrees. Equality of their sets of finite nonzero odd-multiplicity zeros forces the resulting monomials to be the same \(Y\) or its inverse: the root sets determine their absolute prime-to-5 degree and leading multiplicative constant, up to inversion. Hence all inputs in the class are \(Y^{\pm 5^v}\). At a root \(Y=1\), the largest \(v\) has the highest pole order \(3\cdot5^v/2\) in the radical. At that order there is at most one term for each sign, and if both occur their leading ratio is \(\pm\sqrt{-1}\ne\pm1\), since \(R(Y^{-1})/R(Y)=-Y^{15}\). They cannot cancel. At least one monomial is nonconstant by construction, completing the proof.

### 5.2. Algebraic phase torus and simple walls

Choose a rational basis \((b_j)\) of the real algebraic span of the kick eigenvalues \(\ell_i\), with denominators cleared so that \(\ell_i=\nu_i\cdot b\) with integral \(\nu_i\). In the \(A_N\) eigenbasis write the secular family
\[
U(X)=\mathop{\rm diag}(X^{\nu_i})\widetilde M,\qquad
X_j^\ast=e^{iN\tau b_j/200}.
\]
The \(\widetilde M\) entries are algebraic. Lindemann–Weierstrass implies that the \(X_j^\ast\) are algebraically independent over \(\overline{\mathbb Q}\): collecting distinct monomials in any polynomial gives distinct algebraic exponents by rational independence of the \(b_j\). Hence evaluation induces a field isomorphism which extends to algebraic closures. A multiplicative relation with algebraic constant at the pin is exactly a relation among the algebraic secular branches, transported by analytic continuation. At a generic real toric weight, the dominant principal minor at each size is the corresponding unique top set. The nonzero minors in §4 give separated root scales of orders \(t^{w\cdot\nu_i}\). This also proves simplicity of the physical \(U_N\): the discriminant is nonzero at generic scaling and therefore at the independent \(X^\ast\).

By §3 every generic codimension-one wall of the weight arrangement has tied groups of size at most two, although simultaneously tied pairs at different heights are allowed. At a wall choose an integral wall weight for \(X=t^w y^v\), with \(v\) along a transverse integer coordinate, and take \(t\to\infty\). For one tied pair and its higher set \(H\), the limiting pair secular matrix at its scale is the row-scaled Schur complement of \(\widetilde M_{H,H}\) on the pair, as used in §4: for spectral values at the pair scale the higher block normalizes to \(\widetilde M_{H,H}\), and the lower rows tend to zero. The normalized discriminant is \((T+1)^2-4\rho T\) with \(T=(c_{ii}/c_{jj})y^{k_e}\) in a common phase-ratio coordinate. If all integer relative exponents have a common gcd, use the associated finite étale power map in \(y\); local loops at nonzero branch points are unaffected. Choose the orientation and gcd so the corresponding actual kick differences are \(k_e D_0\) with positive integers \(k_e\) of gcd one. Thus \(v_5(D_0)\ge0\), since some \(k_e\) is a unit.

For clarity, the following observation fixes the labels at the wall and on either neighboring generic chamber. Between distinct wall-scale groups choose any radius \(|z|=t^a\) in the gap. In the exact secular expansion, the term of the principal subset above the gap uniquely dominates all other terms by a power of \(t\), uniformly for \(y\) on compact connecting paths. This remains true up to \(y=t^{\pm\epsilon}\) for sufficiently small \(\epsilon>0\). By Rouché the scale groups may not exchange branches. Within a pair, the rescaled polynomial converges locally to the Schur-complement polynomial, and its simple limiting discriminant zero gives one nearby simple branch point at large finite \(t\). Hence a loop around a nonzero limiting location has monodromy equal to the product of precisely its incident pair transpositions. This remains valid if different pair branch points at that location separate at finite \(t\). Changes of base paths do not alter which pair transposition occurs.

### 5.3. Close doublets and bridge isolation

View the limiting branch points in the 5-adic closure. The pair solutions are
\[
y^{k_e}=(c_{jj}/c_{ii})\,T_\pm,\qquad
T_\pm=-1+2\rho\pm2\sqrt{\rho(\rho-1)} .
\]
The two \(k_e\)-th-root clouds match into close doublets. Indeed
\[
v_5(T_+/T_--1)=1+v_5(k_e)+v_5(D_0).
\]
The unique close ratio is obtained by dividing the 5-adic logarithm by \(k_e\) and exponentiating; the resulting deviation has valuation \(1+v_5(D_0)>1/4\). Other choices multiply it by a nontrivial \(k_e\)-th root of unity, whose distance from 1 has valuation at most \(1/4\). For a close edge, the residue of its signed relative deviation after dividing by \(-4\omega D_0\) is \(\pm\sqrt{-R(\bar\zeta^{q_e})}\), by the discriminant residue in §4.

Make a graph with the limiting locations as vertices and the close doublets as edges. All vertex ratios inside a component lie at relative valuation at least \(1+v_5(D_0)\), so a component contains at most one edge from each pair: two lower endpoints in a common root cloud would otherwise violate the \(1/4\) bound. A cycle of at most \(r\) edges would give a signed sum of the corresponding radical residues equal to zero, by multiplying its oriented ratios and taking first residue. Its rank cuts \(q_e\) are distinct. By §5.1 no such cycle includes a cut whose \(\bar\zeta^{q_e}\) has order \(\ge41^{s_r}\).

Let \(u_j\) be the coefficients of a relation supported on at most \(r\) branches. At a given wall retain only edges of pairs with unequal coefficients. There are at most \(r\) such edges in each component, since wall pairs are disjoint. A retained high-order edge cannot lie on a cycle and is therefore a bridge in that retained component. Multiply the local monodromy loops over vertices on one side of that bridge cut. Pair swaps commute on this wall; internal edges swap twice, and omitted equal-coefficient edges act trivially on the relation. Thus the product isolates the swap of the bridge among the nonzero moves. Comparing with the original relation forces a nonzero power of that one branch ratio to equal 1, impossible by their distinct orders in the adjacent generic chamber. Hence the coefficients at each high-order pair were equal.

### 5.4. Reversal of rank order

Fix an initial generic weight chamber and identify its ranked branches with the pin once and for all by analytic continuation. Traverse a generic piecewise linear weight path from the initial direction to its negative, crossing at most one wall direction at a time. Any simultaneous pairs within that wall remain disjoint. The exceptional rank cuts \(q\) that have not been constrained above are precisely the multiples of \(b=41^{n-s_r+1}\) in \(1,\ldots,N-1\); mark positions \(q,q+1\) for each. All other rank positions retain their coefficients during the path: they can only swap as part of a pair with equal coefficients. At each rank cut the initial top set differs from its final reversed top set, so that adjacent pair exchanges at some crossing. It follows that every two adjacent unmarked positions have equal original coefficients. The intervals of unmarked positions have length at least \(b-2>r\), so the coefficient vector vanishes there. The marked set, in the chosen initial rank order, has cardinality at most \(C_r\), independently of the relation. This proves Theorem 1.

## 6. Consequences for native late clocks

### 6.1. Mixed moments

At each fixed \(N\), expand the mixed product in Theorem 2 into assignments of eigenvalue indices. The \(M\)-average is exactly the indicator that the product of eigenvalues with signed multiplicities equals 1. Outside \(E_{h+k,N}\) every index must occur equally often with both signs. The terms involving any exceptional index have at most \(\lfloor(h+k-1)/2\rfloor\) freely chosen indices outside that set; the size of the set is fixed at this moment order. After normalization they are \(O_{h+k}(N^{-1/2})\), uniformly in the offsets. Away from this set the leading terms have distinct paired indices: collisions of pair labels lose at least one free \(N\)-choice. There is no leading term when \(h\ne k\). For \(h=k\), allowing all choices of paired labels back in gives the Wick sum
\[
\sum_{\sigma}\prod_i \frac1N\sum_j \lambda_j^{a_i-b_{\sigma(i)}},
\]
with only a lower-order estimation cost. This proves the claimed formula. The covariance matrices are phase Gram matrices; their limiting entries give positive semidefinite covariance and zero pseudocovariance. Moment bounds give tightness and convergence to the Gaussian with those moments by Gaussian moment determinacy. For distinct fixed offsets, the nonzero covariance lags vanish by TRACE-113, giving independent components.

### 6.2. Shifted square-tent energy

Write \(F_N(t)=\sum_m w(m/N)e^{2\pi i mt}\), with \(\theta_j\) the true eigenangles in turns. Simplicity gives the exact fixed-\(N\) mean \(F_N(0)/N\). For \(N=4k+1\), the support points occur in two copies of \(j+1/2\), \(0\le j<k\), from the center \(3N/2\). Thus
\[
 W_N=\frac{32}{N^2}\sum_{h=1}^k(4h-1)^2,
 \qquad W_N/N=8/3-32/(3N^2)+8/N^3 .
\]
This retains the actual half-clock center for the odd dimensions.

For the centered energy, group the off-diagonal terms by their **exact** directed ratio \(g=\lambda_a/\lambda_b\ne1\). If \(d_g\) is its multiplicity then the Cesàro variance is exactly
\[
 \operatorname{Var}_{\mathbb E_N} V_N^{\rm slide}=N^{-4}\sum_{g\ne1}d_g^2|F_N(\arg(g)/(2\pi))|^2 .
\]
Any repeated ratio has both directed pairs entirely in \(E_{4,N}\): if an outside endpoint cancels in the exponent relation, the matching endpoint of the second pair is the same; simplicity then forces the other endpoints identical. Thus repeated ratios contribute at most \(O(C_4^4/N^2)\).

For simple ratios use \(|F_N(t)|\ll N(1+N\|t\|)^{-2}\). In fact the trivial sample bound and summation by parts twice give this, since the total absolute second difference of the samples is \(\ll N^{-1}\operatorname{Var}(w')\). The actual empirical spectral probability \(\mu_N\) has mass \(O(1/\log N)\) on every arc of length \(1/N\). To see it, take the normalized Fejér kernel of order \(J=\lfloor c\log N\rfloor\) and small \(c>0\). By the actual short-trace bound of TRACE-113 its expectation against any translate of \(\mu_N\) is \(1+2O(\sum_{1\le j<J}|z_N(j)|)=1+o(1)\). On the arc it is \(\gg J\). For each source angle, divide the other angles into shells of distance \(j/N\) and apply this arc bound and the fourth-power tail envelope. Their contribution to the variance is \(O((\log N)^{-1})\). Chebyshev gives the asserted small upper natural density of bad starts. The estimate groups equal frequencies, not approximately equal ones, and gives no bound for a truncated Cesàro length comparable to \(N\).

## Appendix A. Reproduction and audit

### A.1. Exact finite replay recipe

The numerator orders queried are at most 16 and each split order is at most 7, so this executable precision leaves adequate margin for every branch substitution. All below use arithmetic in F41 or F41[α]/(α²−27), series truncated at degree 27 in the accompanying executable. The raw coefficients in §1 use factorials through 39. Output is deterministic.

1. For a d<20, compute the unique quadratic Weierstrass factor in \(Z=\lambda-\lambda_d\), \(Z^2-S(\eta)Z+T(\eta)\), by setting the continuant remainder modulo this polynomial to zero. At \(\eta=0\), \(S=T=0\). With \(G_0(Z)=\prod_{\lambda_j\ne\lambda_d}(Z+\lambda_d-\lambda_j)\) including multiplicities, the linear change in the constant/linear remainders for a new coefficient \(T_k,S_k\) is \((-g_0 T_k,g_0 S_k-g_1 T_k)\), \(g_i=[Z^i]G_0\). At each k=1,…,27 compute remainders \(R_0,R_1\) with the kth coefficients zero, then set \(T_k=R_0/g_0,\ S_k=(g_1T_k-R_1)/g_0\). For the actual continuant use \(P_{j+1}=(\lambda_d+Z-J_{jj})P_j-J_{j-1,j}^2P_{j-1}\), \(P_0=1,P_{-1}=0\), all in the two-term quotient; multiplication uses \(Z^2=SZ-T\).
2. Let \(\Delta=S^2-4T\). The table gives its first degree and leading coefficient. Hensel-expand the square root after extracting \(\eta^{2s}\): for a nonzero coefficient \(a_0\) with \(a_0^2=[\eta^{2s}]\Delta\), set \(a_k=([\eta^{2s+k}]\Delta-\sum_{j=1}^{k-1}a_ja_{k-j})/(2a_0)\). Substitute \(\beta_\pm=\lambda_d+(S\pm\eta^s a(\eta))/2\) in the exact continuant. Independently differentiate the recurrence in \(\lambda,u\), using \(\partial_u x^m=m x^{m-1}\) and product differentiation of squared edges. Compute \(-\chi_u(\beta)/\chi_\lambda(\beta)\). Its valuations and coefficient residues give m and the packed derivative table above. The first nonzero numerators occur at degree 15 except d19/20 at 16/15 respectively; denominator derivative starts at s. For d20 simply Hensel-lift the simple root. In all 41 branch replays the characteristic continuant was zero through the checked available order.
3. For the distinct-base-branch triple check, retain coefficients of degree 0,…,4 at each root. The packed vectors in branch order (two rows per d<20, then d20) are:
\[
\begin{array}{rr}
(20,0,17,0,6)&(20,0,17,0,6)\\
(18,0,28,0,31)&(18,0,28,0,31)\\
(14,0,12,0,5)&(14,0,12,0,5)\\
(8,0,19,0,23)&(8,0,19,0,23)\\
(0,0,4,0,37)&(0,0,4,0,37)\\
(31,0,10,0,11)&(31,0,10,0,11)\\
(19,0,35,0,28)&(19,0,35,0,28)\\
(5,0,30,0,26)&(5,0,30,0,26)\\
(30,0,24,0,36)&(30,0,24,0,32)\\
(12,0,11,0,18)&(12,0,11,0,8)\\
(33,0,17,0,39)&(33,0,17,0,38)\\
(11,0,35,27,6)&(11,0,35,14,6)\\
(28,0,31,984,35)&(28,0,31,697,35)\\
(2,0,11,287,4)&(2,0,11,1394,4)\\
(15,0,33,0,39)&(15,0,18,0,40)\\
(26,0,8,0,11)&(26,0,40,0,33)\\
(35,0,14,0,20)&(35,0,2,0,2)\\
(1,24,10,39,10)&(1,17,10,2,10)\\
(6,41,35,1189,4)&(6,1640,35,492,4)\\
(9,6,27,36,12)&(9,35,27,5,12)\\
(10,0,34,0,28)&
\end{array}
\]
Test \(A_i-A_j=c(A_k-A_j)\) for \(i<j<k\) and \(c=2,\ldots,40\) as an F41 scalar in each coordinate of the F41² vector. Numbers of candidate triples when using the first 1,2,3,4,5 coordinates are respectively 9880, 5984, 232, 128, **0**. At first 5 the test checks all 10660 triples. The signs in the table are immaterial but use the smaller packed square-root representative in step 2 for reproducibility. No float eigenvalue inference is used.




### A.2. Replay scope

Proposed companion path: [\(\texttt{replay_native_41_late_clock_gaussian_plateau.py}\)](../../computations/verification/replay_native_41_late_clock_gaussian_plateau.py). It is standard-library Python with no external data, no eigenvalue solver, and no asserts that disappear under optimization. Run
\[
\texttt{python3 -B replay_native_41_late_clock_gaussian_plateau.py}
\]
and repeat with \(\texttt{-OO}\), comparing stdout byte for byte. It checks all 41 branch residues and derivatives, all 21 curvature residues, all 10,660 triples, the 41st-root residue comparison over \(\mathbb F_5\), and bound/arithmetic guards. In the 5-adic finite checks, the two degree-20 factors of \(\Phi_{41}\) over \(\mathbb F_5\) have values 2 and 3 at 1; the 40 order-41 arguments have distinct, nonsquare \(R\)-values and no signed relation on two to four distinct roots. None of these bounded residue tests replaces the arbitrary-order argument in §5.1. The proof of the all-level Tate estimates, sparse monodromy and the late law is analytic. No native large-dimension trace, simulated local spacing, or computation at a physical long clock is part of the replay.

For the 41-adic table, independent verification used a full characteristic polynomial in the spectral variable, then Hensel remainders by Horner, instead of running the continuant directly in the quadratic quotient. The endgame check independently red-teamed scale-group label confinement, the graph bridge argument, and the order of the temporal and dimension limits. These are internal checks, not external refereeing.

---


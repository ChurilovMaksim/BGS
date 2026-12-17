# Finite literal \(41^{33}\) trace: chronological approximation, pairable component, and signed pruning

## Statement

**BGS-TRACE-809.**

Take the zero-character native quantum map \(U=e^{isA}M\), \(p=41\), \(N=p^{33}\), \(s=N10^{-80}\), and bare Cartan order \(T=5p^{32}\). Define \(L=5p^{21}\), \(P=T/L=p^{11}\), \(A_j=M^j A M^{-j}\), and \(B_t=\operatorname{Ad}_{M}^{Lt}\sum_{a=0}^{L-1}A_a\). At \(m=kT\), \(M^m=\upsilon_k I\), \(|\upsilon_k|=1\). Write
\[
E_k=\operatorname{tr}_N\!\left[\prod_{t=0}^{kP-1}e^{isB_t}\right],
\qquad \operatorname{tr}_N=\operatorname{Tr}/N.
\]
The product is ascending. Define \(R_k\) to be the sum of all closed raw Weyl trajectories in the Dyson expansion of **this effective product** that admit no perfect matching of opposite full transported labels. Every such trajectory is counted once. Then for k=11,12,13,14,
\[
\left|\overline{\upsilon_k}\operatorname{tr}_N U^{kT}
-\frac{e^{-k\kappa/2}}{k}L^{(1)}_{k-1}(k\kappa)-R_k\right|<\frac{33}{10^5},
\qquad
\kappa=s^2T\left[\frac{66033}{160000}-\frac7{10^6}\left(1-\frac1L\right)\right].
\]
The four displayed centers are in (.11795831305,.11795831306), (.03844896248,.03844896249), (−.02657831843,−.02657831842), (−.07597852542,−.07597852541). Section 1 proves a chronological trace approximation of \(23/10^5\), with no full operator comparison after the Abel step. Section 2 identifies the once-counted pairable part within \(1/10^4\). Section 3 gives exact finite-degree signed pruning of the actual masked remainder in the effective model. It does **not** bound \(R_k\). No per-word equality with the original \(U^{kT}\), infinite-dimensional limit, or form-factor conclusion is claimed.

Inputs: TRACE-786 and TRACE-806 for literal native Weyl/Egorov normalization, the split Cartan periods \(T_j=5p^{j-1}\), and the native two-slot collision count; the native coefficient support below reproduces all matching and variance data. TRACE-808 is a separate finite quartic coefficient comparison and is neither assumed nor superseded here. This text is a proposed proof source, not a registry modification.

## 1. Pure-linear chronological block approximation
### Dyadic unitary BCH independent of total operator size

For skew \(X,Y\) and \(C=[X,Y]\), \(H=X+Y\), the left derivative generator of \(e^{tX}e^{tY}\) is \(H+tC\) with normalized trace-norm error at most \(t^2\|[X,C]\|_1/2\), by unitary adjoint integration twice. The generator of \(e^{tH+t^2C/2}\) is the integral over \(u\in[0,1]\) of the adjoint of \(H+tC\) by \(e^{u(tH+t^2C/2)}\). Its difference from \(H+tC\) costs at most \(t^2\|[H,C]\|_1/4\), since the underlying commutator is exactly \(t^2[H,C]/2\). Unitary variation of constants yields
\[
 \|e^X e^Y-e^{H+C/2}\|_1\le
 \tfrac16\|[X,C]\|_1+\tfrac1{12}\|[H,C]\|_1.
\]
There is no exponential of either input norm.

Put \(e=22\), \(m=kT\), \(X_j=isA_j\), \(D_1=\sum_{j<L}X_j\), and \(D_2=\tfrac12\sum_{0\le i<j<L}[X_i,X_j]\). Build a balanced binary partition of each fast block. On a node of size \(\ell\), each child's effective generator is its first sum plus its quadratic commutator sum. Put \(v=as\sqrt\ell\), \(b=as\ell\), \(Q=30v^2\), \(a=1.151\). The first sum has HS ≤v, op ≤b, and Schatten fourth norm squared ≤Q (normality and the HS bound on its square). Any product of two first sums from the two children, and each second sum, has HS ≤Q by the TRACE-806 pair collision estimate, with containing modulus \(p^d\), d minimal with \(T_d\ge\ell\). Indeed \(d\le22,\ \ell/p^d\le5/41,\ p^d<337\ell\), hence \(21+270d\ell/p^d+6\sqrt{p^d}/\ell<900\). Arbitrary phase factors and subset weights of modulus at most one are valid in that collision count.

For any triple in the nested commutators, the all-first-sum term has nuclear bound \(vQ\) by one pair HS and one first-sum HS. Two first sums and one second sum cost \(Q^2\) by Schatten \(4,4,2\). One first sum and two second sums cost \(bQ^2\) by op×HS×HS. Three second sums cost \(\sqrt N Q^3\) (ordinary HS bounds one op norm). Replacing the complete cross commutator by only the cross of the two first sums then costs at most \(2vQ+Q^2\). Thus a node's nuclear error is bounded by
\[
 \tfrac{21}{10}(vQ+3Q^2+3bQ^2+\sqrt N Q^3)+2vQ+Q^2,
\]
where \(21/10>4/3\) is slack for the two nested commutators. Balanced children have size at most \(2/3\) of their parent, so the sums of node powers \(3/2,2,3\) are respectively ≤\(6,3,2\) times the corresponding largest block power. Apply these factors termwise in the preceding formula and then multiply by \(m/L\). This gives an absolute normalized trace-norm comparison between actual evolution and the full quadratic block exponentials. For the later Abel steps use the stronger full-block \(Q=5v^2\) by selecting modulus \(p^{27}\), which gives collision constant <25 at \(L=T_{22}\).

### Removing the quadratic terms in the trace

Delete only quadratic-generator labels in \(p^e\), not all \(p^{17}\) for this block. In a block of length \(T_e\), exact antipodal native rails would need \(i=j\bmod T_e\) and are absent from the commutator. The four nonidentical inverse native rail choices have coefficients \(|c|=1/400\) and at most one j per i in this quotient. The deletion cost by ordinary unitary telescope remains \(ms^2/40000\). For e>17 the algebra onto which these removed Weyls project is abelian, but it does not represent the entire diagonal of a congruence-fiber commutant. No such claim is needed.

For the other terms let \(\rho\) be the valuation of \(\lambda^d-\lambda^{d'}\) for a collision of two lags; \(\rho\le e-1\). For fixed raw unit marks v,w, a label is \(S^i(v+S^dw)\) with lag d. In split coordinates the norm of the second factor is the sum of a constant and \(\alpha\lambda^d+\beta\lambda^{-d}\) for units \(\alpha,\beta\). Equality at two lags is therefore \((\lambda^d-\lambda^{d'})(\alpha-\beta/\lambda^{d+d'})=0\bmod p^{33}\). With output valuation h an i′ in a window of BL elementary times has at most \(1+BLp^h/T\) possibilities, since the nonzero output orbit has period \(T/p^h\). All collisions with \(\rho\le33-e\) together allow at most one nonidentity companion and the identical lag, since the reflected condition determines the companion modulo \(T_e\). For \(\rho>33-e\), a putative companion must satisfy \(d'\equiv d\bmod T_\rho\) and \(d'\equiv d_0-d\bmod T_{33-\rho}\). If the split ratio isn't in the Cartan subgroup at the second modulus there are none. Otherwise let \(u=\min(\rho,33-\rho),v=\max(\rho,33-\rho)\). Necessarily \(2d=d_0\bmod T_u\), so ≤\(p^{e-u}\) admissible d and ≤\(p^{e-v}\) companions each. For the stabilizer weight \(p^h\) where h is the output valuation, a lower threshold \(h\ge j\) imposes one further lag congruence mod \(T_j\) (unit X coordinate on each native track), so the count with both congruences is ≤\(L/T_{\max(u,j)}\). Summing \(1+\sum_{j\le h}p^j\) with h≤e−1 gives weighted bound per such \(\rho\) at most \(p^{e-v}(pL/5)[p/(p-1)+e-1-u]\).

Accordingly a B-block prefix sum of the retained second corrections has HS bounded by
\[
  a^2s^2L\sqrt{B(c_0+c_1 B/P)}
\]
with \(c_0=2+\sum_{\rho=34-e}^{e-1}p^{2e-33}/L\) and
\[
 c_1=2(1+(e-1)p/5)+\sum_{\rho=34-e}^{e-1} p^{e-v}(p/5)[p/(p-1)+e-1-u].
\]
The latter weight is multiplied by \(B/P\); the rare congruence on the *first* lag is essential to avoid a spurious huge factor in \(c_0\). These collision bounds allow every Weyl phase coefficient.

To justify the signed removal, compare \(e^{X+Y}\) with \(e^X\) at each block, with X the transported first sum and Y the transported retained second sum. Exact unitary Duhamel followed by normalized trace Cauchy–Schwarz shows that inserting the bare Y instead of the Duhamel integral costs at most \((\|X+Y\|_2+\|X\|_2)\|Y\|_2/2\) per marked trace term. In a window of H blocks, use Abel on the resulting sum of prefix–Y–suffix terms: the end partial sum is tested against unitary prefix/suffix, and each inner term after partial summation costs the HS norm of the partial Y sum times the HS increments of prefix and suffix separately. Both increments are at most \(b_2=as\sqrt L+5a^2s^2L\), since orthogonal projection onto the retained Weyl support does not increase HS norm. The inner sum of square roots is bounded by \((2/3)H^{3/2}\). The trace error for removing all retained second terms is at most
\[
 a^2s^2(m+HL)\sqrt{c_0+c_1 H/P}\,[H^{-1/2}+(4/3)b_2\sqrt H]
     +5a^2ms^2b_2 .
\]
With e=22, use H=286000000. The sum of this, the nuclear merge error and the removed diagonal-label error is strictly less than 23/100000 by the bundled rational replay.


All generators used in the operator telescopes are skew-adjoint. Reinsert the common scalar \(M^{kT}\) after the trace-paired step. This proves \(|\overline{\upsilon_k}\operatorname{tr}_N U^{kT}-E_k|<23/10^5\). No replacement by a static resonant exponential is made.

## 2. Once-counted pairable trace

### Native matching facts

The raw 32-point support and coefficient generation are given explicitly in the companion replay in the TRACE-786/806 normalization. All marks have unit split coordinates \(X=l+\sqrt2 b,Y=l-\sqrt2 b\), \(\sqrt2\equiv17\pmod{41}\). The diagonal Cartan ratio \(\lambda=3+2\sqrt2\) has order \(T_j=5p^{j-1}\) modulo \(p^j\) for 1≤j≤33. For fixed mark \(v\), only its exact antipode or four directed nonidentical inverse native choices can meet \(-S^a v\); this follows by equal norm and the mod 41 orbit test since all principal lifts occur. The latter choices come from the two same-orbit collisions \(\{(-1,-1),(1,-1)\},\{(-1,1),(1,1)\}\) followed by negation. Their elementary relative lags are ±1 since \(-(1+\sqrt2)/(1-\sqrt2)=\lambda\); reversing Egorov convention interchanges both signs. The coefficient sum by lag 0 is \(\sigma=\sum|c_v|^2=66033/160000\). For each lag ±1 the two products are conjugate, with numerators −28±96i over \(4000^2\), so their sum is \(-7/(2\cdot10^6)\); their summed absolute weights over both lags are \(1/40000\). Every mark satisfies \(|c_v|<1/2\), and every full Weyl label is visited at most twice per T.

### Symmetric chronology and removal of multiplicities

Write \(isB_t=i\sum_v \alpha_{t,v}W_v\), expanding raw visits if a coefficient sums two terms. Let \(W_v^{\rm abs}=\sum_t\sum_{\mathrm{raw}\to v}|\alpha_{\rm raw}|\), so \(W_{-v}^{\rm abs}=W_v^{\rm abs}\), \(\max_v W_v^{\rm abs}<ks\), and
\[
\mathcal A=\tfrac12\sum_v(W_v^{\rm abs})^2=s^2Tk^2(\sigma+1/40000)/2<2.284,\quad e^\mathcal A<10.
\]
Represent marked perfect matchings using q labeled pairs with oriented endpoints and divide by \(2^q q!\). Endpoint lists are sorted by (slow time, independent continuous uniform tiebreaker). This is an exact symmetrization: each ordered raw tuple with a given perfect matching and fixed slow times has \(2^q q!\) endpoint designations before sorting, and each ordering within equal-time blocks is equiprobable. The unreduced ordered coefficient is \(1/\prod_t n_t!\), as in the actual separate exponentials. Repeated indistinguishable labels are first regarded as tagged and then tags forgotten. Absolute degree 2q marked mass is bounded by \(\mathcal A^q/q!\), so all rearrangements below converge.

If a tuple admits two distinct opposite-label matchings, their overlay has an alternating cycle of length ≥4, so two pairs in one matching have identical Weyl labels up to sign. Absolute excess over once-counting is bounded by the mass of marked tuples having such a repeated pair label. In the unrestricted pair product, one pair's oriented starting label has weight \((W_v^{\rm abs})^2/(2\mathcal A)\). Union-bound over \(\binom q2\) choices and sum to get \((ks)^2\mathcal A e^\mathcal A/2<10^{-49}\). This applies to all marked matchings together and resolves overlap between NC and crossed marks.

The Weyl phase of a paired tuple is exactly \(e_N(\sum_{i<j}\epsilon_{ij}\omega(v_i,v_j))\), where v_i is the oriented pair-start label with sign determined by its actual first endpoint, \(\epsilon=0\) for separated or nested pairs and ±1 for interleaved pairs. This follows by adding the four half-symplectic contributions of the endpoints; no self-phase survives. Thus an NC matching has phase 1; summing contraction products gives the true covariance.

### Entire noncrossing sector

On one P-period the real symmetric covariance \(\Gamma_{tu}=s^2\operatorname{tr}_N(B_tB_u)\) is circulant. Its diagonal is \(v=\kappa/P\), and its only nonzero off-diagonals are at ±1, each \(\delta=-7s^2/(2\cdot10^6)\): exactly L−1 elementary visits remain in the anchor block at lag ±1, and one crosses the endpoint. Across k cycles reuse the same variables. Let \(S(f)\) be the free Gaussian field on real Euclidean space indexed by the P residues, realized by a creation operator plus its adjoint on full Fock space. Its vacuum moments are the noncrossing pairings of \(\langle f,g\rangle\) (expand by creation/annihilation), and its norm is at most \(2\|f\|\). Use \(f_t=\sqrt\Gamma\,e_t\). The entire NC marked part is exactly the vacuum trace of the product of \(\exp(iS(f_t))\), each residue repeated k times. By the spectral square-root formula,
\[
\|\sqrt\Gamma-\sqrt v I\|\le 2|\delta|/\sqrt v.
\]
Unitary Duhamel and telescope replace the exact NC oscillator covariance by independent semicircular fields of variance v at trace cost at most \(4kP|\delta|/\sqrt v<1.5\cdot10^{-30}\).

Self-contained finite-P Euler proof: For unitary X free from a variance-1 semicircular S, put \(m_j=\tau(X^j)\) and \(Y=Xe^{i\sqrt v S}\). Taylor expansion using S→−S and \(\tau(C S D S E)=\tau(CE)\tau(D)\) for \(C,D,E\) in the X algebra gives
\[
\tau(Y^j)=m_j+v F_j(m)+R_j,\qquad
F_j(m)=-\frac j2(m_j+\sum_{\ell=1}^{j-1}m_\ell m_{j-\ell}),\quad |R_j|\le(2j)^4v^2/24.
\]
The last bound is ordinary real Taylor through degree 3 in \(\sqrt v\): all exponentials stay unitary, and fourth derivative norm ≤(2j)^4. By Euler convergence for bounded discrete paths (or compactness and integral equation), the ODE \(m'=F(m),\,m_j(0)=1\) stays in the max unit polydisc; the discrete steps themselves do so by unitarity, also for arbitrarily fine meshes. On that convex domain F is Lipschitz ≤189 for j≤14 and bounded by 98. Thus the local defect between the exact independent-unitary moment step and the flow is ≤35000 v², and finite-P sum ≤\(35000\kappa^2e^{189\kappa}/P<3\cdot10^{-15}\). Write \(u_j=e^{jt/2}m_j\); the generating series \(F(z)=\sum_{j\ge1}u_j z^j\) solves \(\partial_tF=-zF\partial_zF\), i.e. \(F=z(1+F)e^{-tF}\). Lagrange gives \([z^j]F=[u^{j-1}](1+u)^j e^{-jtu}/j=L^{(1)}_{j-1}(jt)/j\).

### Entire crossed sector: signed estimate at every degree

At native lag ±1, the two endpoints' own relative order can change at every slow-block edge, so a naive O(q)-interval claim on untouched dates is not valid. Compare to a dummy chronology solely for this estimate: snap the partner at lag ±1 to the anchor's slow residue, keeping each endpoint's chosen full-period turn and the exact matched Weyl labels. Only one elementary visit per L in each of the four alias rails changes, including cyclic wrap. The weighted change of the marked crossed sum is at most \(2\mathcal A_{\rm edge}e^\mathcal A<10^{-36}\), where \(\mathcal A_{\rm edge}=s²Tk²/(80000L)\): use one marked affected pair, triangle over both schedules, same symmetric envelope. Thus both endpoints of any moving pair are now monotone with a *fixed own relative order* when its anchor bare date \(a\in[0,T)\) varies, for fixed chosen turns and tiebreakers.

In the dummy chronology select the least labeled pair participating in any crossing. Freeze all labeled pairs but that pair i, including their raw data and all tie uniforms. At most \(4(q-1)\) comparisons with fixed endpoints change while a increases, each at most once (lexicographic order includes fixed tiebreakers). There are thus ≤\(4(q-1)+1\) intervals of integer a on which its eligibility and the whole chord order are fixed. The rest of the Weyl phase there is independent of a, and the moving part is \(\omega(S^a v,V)\) with V the signed sum of crossing-neighbour labels. Separate good intervals for which \(V\not\equiv0\bmod p^6\).

For any additive frequency h mod T, the complete twisted sum of \(e_N(\omega(S^a v,V))e_T(ha)\) has normalized modulus at most \((2/5)p^{-5}\) for such fixed V. In split coordinates its Weyl argument is \(A\lambda^a+B\lambda^{-a}\), with \(\min(v_p(A),v_p(B))=j\le5\): raw v and the split-coordinate change/determinant are units. Write \(a=a_0+T_{17}b\); \(\lambda^{T_{17}}=1+p^{17}u\), u a unit, so complete b-sum vanishes unless \(u(Ax-B/x)+h=0\bmod p^{16}\) with \(x=\lambda^{a_0}\). If h not divisible by \(p^j\) there are no roots. Otherwise divide, and if needed invert x to get unit leading quadratic modulo \(p^{16-j}\). There are at most \(2p^{\lfloor(16-j)/2\rfloor}\) roots by completing the square and counting valuations, each accessible x occurring with equal multiplicity. Divide by the orbit order \(5p^{15-j}\), giving \((2/5)p^{-5}\) or better. The normalized Fourier \(\ell^1\) norm of any interval's indicator on \(\mathbb Z/T\) is ≤\(2+\log T<123\) by the geometric series and harmonic bound. Thus an interval's unweighted total divided by T is bounded by \(G=123(2/5)p^{-5}\). Summing at most q choices of selected i and their intervals costs \(Gq(4(q-1)+1)\).

In the bad case \(V_i\equiv0\bmod p^6\), pick one crossing neighbour j and sum over ordered distinct i,j, freely overcounting. Freeze all pairs except j, *including i's own anchor date*. Whether every other frozen chord crosses i, and with what sign, depends only on those chords' own endpoints, so those contributions to \(V_i\) are independent of j. Since j crosses, the only j-dependent term is ±\(S^b w_j\). Hence for either sign its cancellation modulo p^6 restricts anchor b to at most one class modulo \(T_6\), by the primitive mark's split unit coordinate and exact track period. This needs no bound on admissible intervals: forget chronology and take both classes. Bad fraction ≤\(2q(q-1)/T_6\). The symmetric degree envelope yields the exact absolute bound
\[
[G(4\mathcal A^2+\mathcal A)+(2/T_6)\mathcal A^2]e^\mathcal A+
2\mathcal A_{\rm edge}e^\mathcal A.
\]
For k≤14 this is at most .00009849255831 plus \(10^{-36}\). Together with once-counting, Euler and covariance errors it gives the claimed strict \(10^{-4}\). Crossed phases are therefore negligible for this selected entire pairable sector at the literal n33 coarse model; the complete nonpairable signed closure remains open.


## 3. Exact signed pruning of the effective nonpairable residual

Since \(S^{T_{22}}=I+p^{22}\mathsf B\bmod p^{33}\), \(\mathsf B\) is invertible modulo p by the split Cartan lift and all slow transport is exactly linear. For this section put \(e=22\); the \(\mathsf B\) here is a transport matrix, unrelated to the generators \(B_t\).

Fix an ordered list of native block Weyl labels \(v_1,\ldots,v_d\) in the finite support of \(D_1\); coefficient products and \((is)^d\) can be carried unchanged. Expand the exponentials at each slow date, retaining their exact factorials. \(S^{Lt}=I+p^e tB\bmod p^{33}\), so closure is
\[
  \sum_i v_i+p^e \mathsf B\sum_i t_i v_i=0\bmod p^{33}.
\]
It is impossible unless the base sum is divisible by \(p^e\). If it is, put \(q=(\sum_i v_i)/p^e\bmod P\); insert \(P^{-2}\sum_{\xi\in(\mathbb Z/P)^2} e_P(\xi\cdot(q+\mathsf B\sum t_i v_i))\). Symplecticity gives \(\mathsf B^\mathsf{T}J+J\mathsf B=0\bmod P\), since \(2e\ge34\). Each pair Weyl phase is the base symplectic product plus \(p^e(t_j-t_i)\omega(v_i,\mathsf Bv_j)\), the quadratic term vanishing mod \(p^{33}\). Thus aside from its exact constant base phase, each dual term is \(e_P(\sum a_i t_i)\), with \(a_i=\ell_i+\xi\cdot \mathsf Bv_i\), and \(\ell_i\) read by collecting the explicitly displayed pair phases with the native half-factor (sign according to the fixed raw Weyl convention). This includes all shifts and twists; it does not replace the exact time order by an unordered convolution.

Fix any composition \(d=n_1+\cdots+n_r\), imposing r distinct slow dates, with the given multiplicities in chronological order. Expand all possible compositions, with exact weight \(1/\prod n_j!\). Merge the frequencies inside each group to roots \(Z_j\) on the \(P\)-cycle. The exact ordered phase sum on that composition is
\[
 \sum_{0\le t_1<\cdots<t_r<kP}\prod_{j=1}^r Z_j^{t_j}
   =\left(\prod_{j=1}^r Z_j^{j-1}\right)
              h_{kP-r}(W_0,\ldots,W_r),\qquad
 W_i=\prod_{j>i}Z_j,\quad W_r=1 .
\]
When \(r>kP\) the sum is zero. Otherwise set gaps \(g_0=t_1,\ g_i=t_{i+1}-t_i-1,\ g_r=kP-1-t_r\); the unrestricted nonnegative gaps add to \(kP-r\), giving exactly the complete homogeneous polynomial. This polynomial is the order-r divided difference of \(z^{kP}\) at these nodes, including confluent differences at coincidences. For distinct nodes it vanishes **exactly**, because all \(W_i^{kP}=1\) and a positive-order divided difference of a constant is zero.

In the dual \(\xi\) variable the condition for any two suffix nodes to collide is
\[
  \xi\cdot\mathsf B\sum_{i\in I}v_i=-\ell_I\bmod P
\]
for a nonempty contiguous interval I of the ordered list, whose endpoints are among the merged-group boundaries. \(B\) mod p is invertible by the exact first Cartan lift and e-level order. If the interval vector is primitive this condition lies on one affine line of exactly P dual points. If that vector has valuation \(h<33-e\), a nonempty solution set has size \(p^hP\). If it is zero modulo P the constraint is either impossible or identically true; a balanced subset must not be assigned a gain from this argument. These particular one-dual cardinalities are for the unmasked closure term, not for the inclusion–exclusion terms below. These are exact sparse **signed** support conditions, not squared root counts.

**Repeated nodes and rare-clock filtering.** Suppose the distinct roots are \(\alpha\) with multiplicities \(m_\alpha\). Replace \(z^{kP}\) by \(z^{kP}-1\) in the divided difference and take residues at the repeated nodes. The resulting exact value is
\[
 \sum_\alpha\ \sum_{j=1}^{m_\alpha-1}
 \binom{kP}{j}\alpha^{-j}
  [u^{\,m_\alpha-1-j}]\prod_{\beta\ne\alpha}
                   (\alpha-\beta+u)^{-m_\beta}.
\]
Derivation: expand the holomorphic factor through the needed orders in \(u=z-\alpha\) after extracting \(u^{-m_\alpha}\); the j=0 numerator vanishes since \(\alpha^{kP}=1\). Thus the value is a polynomial in k with zero constant and degree at most \(\max_\alpha m_\alpha-1\). The formula also agrees with the impossible r>kP case because the divided difference of the polynomial of degree <r is zero. A single double node \(\alpha\) and all other nodes simple contributes exactly \(kP\,\alpha^{-1}/\prod_{\beta\ne\alpha}(\alpha-\beta)\). With precisely two distinct nodes and both double it is \(kP(\alpha^{-1}+\beta^{-1})/(\alpha-\beta)^2\); with two nodes of arbitrary multiplicity the stated local power series gives its exact rational coefficient using binomial expansions. Multiple separate double nodes still yield only linear dependence on k, not quadratic. Consequently the rare-clock weighted combination \(13\) times the k12 coefficient minus \(12\) times the k13 coefficient kills every contribution whose maximum multiplicity is ≤2, after the common bare phase has been removed separately at each clock. A surviving triple node enforces two interval constraints; if their projected vectors are independent mod p there is at most one dual \(\xi\). If dependent or balanced, this pruning may have no further gain.


### Transfer to the nonpairable mask

One cannot delete date-dependent pairable trajectories from the signed simplex and keep the original cancellation term by term. For fixed ordered labels and an equal-date composition, let \(\mathfrak M\) be the finite set of perfect matchings of its degree (empty at odd degree). For a matching \(\pi\), \(C_\pi\) denotes the event of exact cancellation along all its edges. For positive degree the nonpairable mask is exactly
\[
\prod_{\pi\in\mathfrak M}(1-\mathbf1_{C_\pi})
=\sum_{\mathcal F\subset\mathfrak M}(-1)^{|\mathcal F|}
  \prod_{\pi\in\mathcal F}\mathbf1_{C_\pi}.
\]
The empty word was assigned to the pairable component. A pair edge \((i,j)\) is impossible unless \(v_i+v_j=0\bmod p^{22}\). Otherwise its cancellation is an affine congruence in \(t_i,t_j\bmod P\). More precisely, it is either impossible or is one affine difference \(t_j-t_i=\delta_{ij}\bmod P\): factor out \(S^{Lt_i}\) and use first split coordinate of \(S^{L(t_j-t_i)}v_j\), which is a unit coordinate times a linear slope that is unit modulo p. Then the other split coordinate determines whether the candidate is valid. For the edge graph of any \(\mathcal F\), odd cycles are impossible because they would force a full primitive label equal to its negative. In remaining components discard inconsistent edge offsets, then impose only a spanning tree per connected component. Indeed oriented offsets telescope along tree paths; any edge outside the tree either equals that sum or makes the event impossible. Each retained tree edge is imposed by one \(P^{-1}\)-normalized Fourier sum. Those extra Fourier variables add only linear clock frequencies and constant phases. Thus every summand for the **masked** finite-degree residue is again exactly the same suffix-root simplex and admits the all-distinct vanishing and the double-node clock filter. Congruence consistency, inclusion–exclusion coefficients, and Fourier phases do not depend on k. This makes the pruning exact on \(R_k\), degree by degree. The extra Fourier variables and many matchings prevent carrying the single-dual cardinality over as a uniform count, and neither the filter nor the signed support describes a bound on the overall remainder.

## Reproducibility

Use `computations/verification/replay_native_41_n33_T22_pairable_reduction.py` (Python 3 standard library). It uses directed rational square roots and rational exp enclosures for the finite guards; independently enumerates the 32 native marks and four directed inverse aliases; validates the Laguerre intervals; and calibrates the divided-difference/chronology algebra in a small finite field, not by simulating any dimension \(41^{33}\). Normal Python and Python -OO outputs are identical. The analytical lemmas supply the bounds, not a numerical approximation to the actual trace.

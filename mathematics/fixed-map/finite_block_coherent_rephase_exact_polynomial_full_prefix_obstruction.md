# Finite-block dimension-compatible primitive rephasing with exact unitary polynomials, all individual pressure prefixes, and zero canonical energy

**Stable claim:** BGS-TRACE-1233

**Independently audited nonnative finite-block obstruction.** Fix any integer \(J\ge1\). For each sufficiently large base \(N=41^n\) take the finite tower block \(N_j=41^j N,\ 0\le j\le J\). At these levels retain the actual W6 geometric primitive orbits, actual monodromies \(T_{\gamma,N_j}\) including transverse parts, and stability/modulus data. There exist **one common set of primitive rephasing numbers** \(\eta_\gamma\in S^1\), used at level j as \(\eta_\gamma^{41^j}\), with the following properties simultaneously for all \(0\le j\le J\):
1. The reassigned primitive Euler product \(\prod_\gamma\det(I-z^{d_\gamma}\eta_\gamma^{41^j}T_{\gamma,N_j})\) as analytic germ equals an exact finite \(N_j\)-dimensional unitary characteristic polynomial, with native determinant and **full individual native pressure prefix** \(p_{j,d}=\operatorname{Tr}U_{N_j}^d\) for every \(d<q_j=\lfloor(\log N_j)/P\rfloor\).
2. All positive/negative identical-primitive matched ratio coefficients, same-geometric squared traces, and phase-insensitive W6 estimates at every level are preserved exactly. The independent actual projected matched reference results therefore still hold at all levels.
3. The phase reassignment respects the exact common principal-action compatibility: replacing the bare corrected action of primitive \(\gamma\) by that action plus \(\arg\eta_\gamma/(2\pi N)\) at all selected dimensions realizes precisely these multipliers. Every integer charge-zero same-root relation, including the actual three-level cancellation, is unchanged. This is *not* independent rephasing at each dimension.
4. Nevertheless the complete canonical high-band statistic of the comparison spectra tends to zero at every level in the block.

This is an existence result for a **finite coherent tower block** and not actual dynamics. It does **not** claim an infinite common reassignment across all n, or even consistency between blocks with different base N; does **not** preserve the exact auxiliary-dimension character identities or numerical nonzero-charge caps such as W17 without an additional proof. It only retains the algebraic common-action phase law, zero-charge compatibility, exact finite-unitarity constraints and matched weights, with all pressure-prefix clocks at each selected dimension. It does not infer any native canonical sign. No priority claim.

Inputs: independently audited native single-dimension rephasing obstruction and its actual pressure/amplitude disk estimates, cross-tower action normalization, W6 Fredholm primitive germ, TRACE632 pressure-prefix admissibility and dense-segment zero-canonical comparator. The proof uses a finite-dimensional multi-frequency polygon argument, proved below rather than relying on an unproved joint phase fitting assertion.

## 1. Uniform actual primitive side lengths across the finite dimensions

Let \(\lambda=3+2\sqrt2,\ P=P_F(-\phi/2)>0\), and use the same geometric primitive orbit \(\gamma\) at its period \(d\) and all levels. Write
\[
 a_{\gamma,j}=d\,\operatorname{Tr}T_{\gamma,N_j},\qquad
 S_{d,j}=\sum_{\gamma:d}|a_{\gamma,j}|,\qquad
 M_{d,j}=\max_{\gamma:d}|a_{\gamma,j}|.
\]
The audited real-h W6 ground/transverse split implies, for all sufficiently large d and dimensions,
\[
 C^{-1}d\,\Lambda_\gamma^{-1/2} e^{-Cd/N_j^2}
 \le |a_{\gamma,j}|
 \le C d\,\Lambda_\gamma^{-1/2} e^{Cd/N_j^2}.       \tag{1}
\]
In particular all these side lengths are nonzero for \(d\ge q_0\) when N large. The upper and lower constants absorb the transverse relative \(O(.175^d)\). Since the fixed map derivative is uniformly bounded and \(\Lambda_\gamma\ge5^d\), for \(d\ge q_0\) all log absolute side lengths lie in a common interval of length \(O(d)\), and
\[
 C^{-1}e^{-Cd/N^2}\le |a_{\gamma,j}|/|a_{\gamma,k}|
                           \le C e^{Cd/N^2}.       \tag{2}
\]
The same classical primitive count and stability sums as in the single-level obstruction yield, uniformly in this finite block and every \(d\ge q_0\),
\[
 S_{d,j}\ge c e^{(P-C/N^2)d},\qquad
 M_{d,j}\le C d e^{-c_0 d+Cd/N^2},\quad c_0>0.
 \tag{3}
\]
Indeed the rooted classical half-pressure partition is \(e^{Pd}(1+O(\theta^d))\); proper repeated primitive weights have sum \(O(1)\) by stability \(\sum_{\gamma:e} e\Lambda_\gamma^{-1}\le C\) and geometric factor \(5^{-(d-2e)/2}\) for \(e\le d/2\). Multiply the remaining primitive weights by the lower of (1). This is the earlier independent phase disk proof at each dimension. It includes arbitrarily large d, not only \(d=O(N)\).

If previous \(\eta_\gamma\) have already been assigned on periods \(e<d\), write the known repeated subtotal at level j
\[
 I_{d,j}=\sum_{\substack{e\mid d\\e<d}}\sum_{\gamma:e}
      e\,\eta_\gamma^{41^j d/e}\operatorname{Tr}T_{\gamma,N_j}^{d/e}.
\]
The exact power bound has constant independent of repetition exponent, hence the same stability/geometric estimate gives
\[
 |I_{d,j}|\le C e^{Cd/N^2}.                              \tag{4}
\]
All constants independent of prior phases. At the transition \(d=q_0+O_J(1)\), this is \(O(1)\). At arbitrarily large d its ratio to the pressure disk (3) is exponentially small. For fixed J choose \(K=K_J\) sufficiently large and \(Q=q_J+K\) such that
\[
 S_{d,j}\ge 8(J+1)\big(N_j+|I_{d,j}|\big)
 \quad(0\le j\le J,\ d\ge Q)
 \tag{5}
\]
for all large N (enlarge the numerical constant 8 if necessary). This follows at \(d=Q\) from \(e^{PQ}\ge N_J e^{P(K-1)}\); the exponential ratio with the repeat bound improves at larger d, since \(P-C/N^2>0\). All \(q_j-q_0=O_J(1)\), hence \(Q-q_j\) is bounded with J fixed.

## 2. Two finite-dimensional facts for a joint phase curve

### 2.1 Convex phase disk and rounding

For any complex coefficients \(a_0,\ldots,a_{r-1}\), define a curve of vectors in \(\mathbb C^r\cong\mathbb R^{2r}\) by
\[
 \mathcal C(a)=\{(a_j e^{i k_j t})_{j<r}:0\le t<2\pi\},
 \quad k_j=41^j.
\]
Its closed convex hull contains the coordinate polydisk of radii \(|a_j|/(2r)\): for target \(a_j z_j\), \(|z_j|\le1/(2r)\), take the nonnegative normalized angular density
\(1+2\operatorname{Re}\sum_j z_j e^{-i k_j t}\).
Orthogonality gives its \(k_j\) moments \(z_j\). The same fact holds for the **finite discrete set** \(t=2\pi \ell/41^r\), \(\ell=0,\ldots,41^r-1\): use the corresponding normalized mass density, since the characters \(k_j\) are distinct nonzero modulo \(41^r\), and none of \(k_j+k_l\) vanishes modulo this order. This is elementary discrete Fourier orthogonality. For a sum of such sets (one per primitive), its convex hull therefore contains the polydisk of radii \((\sum_\gamma |a_{\gamma,j}|)/(2r)\), by summing coordinate disks. More explicitly any target in it can be apportioned coordinatewise in proportion to the respective absolute side lengths.

The following deterministic rounding argument is valid for either the continuous or discrete curves. If a target belongs to the Minkowski sum of their convex hulls in real dimension \(D=2r\), express each chosen convex-hull vector as a convex combination of at most \(D+1\) curve points by the finite-dimensional affine-dependence proof of Carathéodory's theorem. Within these finitely many points, impose the linear equations that each primitive's weights sum to one and that the total vector equals the target. The resulting nonempty bounded polytope of nonnegative weights has an extreme point. At an extreme point at most \(n_{\rm prim}+D\) variables are positive, by linear dependence of more columns in the constraint matrix (otherwise perturb a null vector in both signs while preserving positivity). Since every primitive has at least one positive variable, at most D primitives are fractional. Replace each such convex combination by any one of its contributing curve points. The resulting actual phase choices miss the target by at most
\[
                 2D\,\max_\gamma|a_{\gamma,j}|
 \quad\text{in each coordinate }j.                     \tag{6}
\]
No dimension-dependent exponential loss; D depends only on the fixed number of levels. This is an explicit proof of the finite-dimensional convex rounding, not an assumption of independent coordinates on a single phase curve.

### 2.2 Continuous exact reserve blocks with uniform inverse

For the full continuous curve with \(r=J+1\), fix once a sufficiently large integer \(L>2\cdot41^J\). Let \(\theta_\ell^0=2\pi\ell/L,\ \ell=0,\ldots,L-1\). Suppose L primitives have coefficients \(a_{\ell,j}\) all complex relatively close to one common representative vector \(a^*_j\ne0\): \(|a_{\ell,j}/a^*_j-1|\le\varepsilon_J\). In normalized coordinates define
\[
 \Phi(\theta)_j=\sum_{\ell<L}(a_{\ell,j}/a^*_j)e^{ik_j\theta_\ell}.
\]
At identical coefficients and \(\theta=\theta^0\) this is zero by geometric orthogonality. Its real \(2r\times L\) Jacobian has rows given by real and imaginary parts of \(i k_j e^{ik_j\theta_\ell^0}\). The discrete orthogonality of all \(\pm k_j\) modulo L, valid because L exceeds twice the largest frequency, gives pairwise orthogonal rows with squared lengths \(L k_j^2/2\). Hence fix a real right inverse \(H\) of this reference Jacobian, depending only on J,L. Consider the real map \(g(u)=\Phi(\theta^0+H u)\) on \(u\in\mathbb R^{2r}\). With identical coefficients its derivative at zero is I. For perturbed coefficients as above, the finite bounded trig derivatives give
\[
 \|g(0)\|\le \sqrt r L\varepsilon_J,\qquad
 \|Dg(u)-I\|\le C_J(\varepsilon_J+\|u\|)
\]
on a fixed small ball (complex coordinates identified with real pairs). Choose first a sufficiently small fixed radius \(R>0\) so \(C_J R<1/4\), then \(\varepsilon_J>0\) so both the derivative bound is at most \(1/2\) and \(\|g(0)\|\le R/4\). For any target z with \(\|z\|\le R/4\), the fixed-inverse map \(u\mapsto u-g(u)+z\) is a contraction of the closed radius-R ball into itself: derivative norm≤1/2, center norm≤R/2. Thus the exact block sum covers in unnormalized coordinates the full polydisk
\[
                  |\text{target}_j|\le c_J |a^*_j|,
                    \qquad c_J=R/(4\sqrt r)>0.            \tag{7}
\]
All constants independent of d,N, coefficient amplitudes and global phases. This proof normalizes by each possibly vastly different nonzero \(a^*_j\) before taking the inverse; there is no hidden lower absolute side-length condition. The sum of G such disjoint blocks in the same bin covers polydisk radii \(G c_J|a^*_j|\), by distributing the desired normalized target equally among them.

## 3. Transition clocks preserve every individual native prefix

For every period \(d<q_0\) set \(\eta_\gamma=1\). Inductively for \(q_0\le d<Q\), let \(j_0\) be the smallest level such that \(d<q_{j_0}\), if there is one, or put \(j_0=J+1\). Since q_j nondecreasing, precisely the levels \(j\ge j_0\) (if any) still require this clock to be native. Restrict every phase choice at this period to a \(41^{j_0}\)-th root of unity. Then \(\eta_\gamma^{41^j}=1\) pointwise for all these requiring levels. At every earlier period \(e<d<q_j\) they were also fixed to the native phase in the same way, so all their full trace coefficients through \(q_j-1\), including all proper repeats, are exactly native. This follows at the primitive level without requiring cancellation.

For the other levels \(0\le j<j_0\), target zero at this transition clock after adding known repeats, i.e. new primitive contribution target \(-I_{d,j}\). If \(j_0=0\) there are no free levels and simply set all phases to one. Otherwise (2.1) on the finite set of roots gives joint convex polydisk with radii \(S_{d,j}/(2j_0)\). Since \(d\ge q_0\), \(S_{d,j}\gg N\) up to fixed positive constant and (4) is \(O_J(1)\) here, the target is within the disk. Use discrete rounding (6), without exact correction. The resulting complete trace at each free level is therefore at most
\[
 C_J M_{d,j}\le C_J d e^{-c_0 d+Cd/N^2}                 \tag{8}
\]
in modulus. It is enough for these *transition* values to be tiny, not identically zero, because the target spectra have not yet been chosen. This is the key way to preserve all individual native prefixes without assuming admissibility of an extended uncontrolled native prefix at the smallest dimension.

At the end of this finite stage, at level j the assigned exact trace sequence through \(Q-1\) has the actual native values for \(d<q_j\) and the actual new tiny values (8) for \(q_j\le d<Q\). There are only \(O_J(1)\) additional clocks beyond each native cutoff. All assigned phases at earlier periods are now fixed.

Construct separately at each level a simple, separated finite unitary comparison spectrum with exactly these assigned early traces, native determinant, and canonical high-band energy tending to zero. The independently audited TRACE632 density/correction and zero-canonical dense-segment comparator apply also to these augmented prefixes, for the following explicit reason. Let the desired normalized moments through \(Q-1\) be \(t'_d=p'_d/N_j\) with \(t'_0=1\) and Hermitian negative moments. For \(d<q_j\) they are the literal pressure-prefix moments with TRACE632 C4 bound. For \(q_j\le d<Q\) use (8)/\(N_j\). In the \(Q\times Q\) Toeplitz Gram the row sum of offdiagonal absolute values from the native portion is at most \(r_P/(1-r_P)+o(1)<.72,\ r_P=e^{-P}\): one side of each row has length at most \(Q/2\) and its contribution is negligible by C4, since \(Q-q_j=O_J(1)\); the other side is bounded by the full geometric pressure tail. The total sum from this portion is \(O_J(1)\) by the same exponentially decaying \(q_j-d\) estimate. The finitely many extra diagonals have absolute values \(O_J(e^{-c d}/N_j)\) after absorbing polynomial factors, so add o(1) even to total sum over \(Q^2\) entries. Thus row bound stays \(<.8\) after the fixed Haar-mixing/bump scaling of TRACE632. Its quadrature proof needs only uniformly bounded total offdiagonal sum (Christoffel kernel \(Q+O_J(1)\), weights \(1/Q+O_J(Q^{-2})\), separation \(\gtrsim_J Q^{-1}\)), not specifically the value3. Obtain the exact smooth positive density by that quadrature, fixed Haar mixture and short bump. Its density lies between two positive fixed J-dependent constants, derivative \(O_J(Q)\).

Now use the previously audited dense-segment construction with this Q: \(M=\lceil Q^8\rceil\) equal arcs, integer-rounded counts with exact sum \(N_j\), equally spaced points of step \(2\pi/(H_JN_j)\) within each arc's centered filled segment for a fixed \(H_J\) exceeding twice the uniform density upper bound and 2. Common rotation matches native determinant. Periodic real trig correction with sum of increments zero matches the desired trace moments exactly (error \(O_J(Q/M+M/N_j+Q/N_j)\), desired mean-value Jacobian uniformly positive by density lower bound, \(Q^{5/2}\) times error tends0). Each segment retains spacings \(2\pi/(H_JN_j)(1+o(1))\) with total phase-increment variation \(o(1)\) at every clock \(m/N_j\in[5/4,7/4]\); phase increments are uniformly away from \(0,2\pi\). Discrete summation by parts bounds each segment contribution \(O_J(1)\). Thus \(|p'_{j,m}|\le C_J M\) there, so canonical energy \(O_J(M^2/N_j)\to0\). The resulting spectra are simple and uniformly separated \(\gtrsim_J N_j^{-1}\); any optional tiny same-level perturbation preserving exact determinant and these first Q−1 moments may be included before declaring them target spectra. In every case the target is an actual finite unitary spectrum, hence \(|p'_{j,d}|\le N_j\) **for every** d. The spectra have exact full individual native prefixes by the earlier transition assignment, not just the common smallest prefix.

## 4. Uniform continuous phase recursion at every later period, including huge d

For every integer \(d\ge Q\), after earlier periods assigned, set the vector target \(t_j=p'_{j,d}-I_{d,j}\). Bounds (4),(5) show it lies well in the interior of the full joint convex polydisk. To make exact simultaneous choices, reserve blocks of primitives with similar coefficient vectors using (2.2) before rounding the rest.

Partition primitive coefficient vectors into bins by the log absolute value and the argument of each component \(a_{\gamma,j}\), with fixed widths sufficiently small in both coordinates that vectors in the same bin satisfy the relative tolerance \(\varepsilon_J\) from §2.2 with respect to any representative in that bin. Since each log amplitude lies in an interval of length \(O(d)\) by (1), the number of bins is at most \(C_J(1+d)^r\). Choose a bin of largest mass in coordinate0; its mass there is at least \(S_{d,0}/[C_J(1+d)^r]\). By (2), its mass in every coordinate is at least
\[
        c_J(1+d)^{-r}\exp[(P-C_J/N^2)d].
\]
Within the bin all coefficient magnitudes in each coordinate are within fixed factors of the representative \(|a^*_j|\). Write \(n_{\rm bin}\) for its cardinality. It follows from (3) that
\[
 \max_j \frac{M_{d,j}}{n_{\rm bin}|a^*_j|}
 \le C_J(1+d)^{r+1}
        \exp[-(P+c_0-C_J/N^2)d]\longrightarrow0
\]
uniformly \(d\ge Q\to\infty\) as N→∞. Also \(n_{\rm bin}\to\infty\) uniformly (the same exponential lower mass divided by any exponentially small maximum side value). These bounds require no assumption \(d\lesssim N^2\); the small exponents \(Cd/N^2\) are always retained.

Let \(D=2r\), and choose
\[
 G=\left\lceil C_J^* \max_j M_{d,j}/|a^*_j|\right\rceil+1
\]
with fixed \(C_J^*\) large enough that \(G c_J |a^*_j|\ge 2D\,M_{d,j}\) for every j. There are at least \(GL\) primitives in the bin for all sufficiently large N, uniformly d≥Q, by the just proved ratio and \(n_{\rm bin}\to\infty\). Reserve any \(GL\) of them and divide into G blocks of length L. Their total absolute mass in coordinate j is at most
\[
 C_J G |a^*_j|\le C_J\left(\max_k M_{d,k}\frac{|a^*_j|}{|a^*_k|}
                                  +|a^*_j|\right)
            \le C_J d\exp[-c_0d+C_Jd/N^2].
\]
The last inequality uses the cross-dimension ratio (2) on the one representative orbit and (3) for each maximum side; the representative term itself is at most \(M_{d,j}\). Therefore reserve mass is negligible compared with \(S_{d,j}\), uniformly d≥Q even d≫N². Remove it. By (5) the remaining bulk convex polydisk from §2.1 still contains the desired vector target with room to spare. Apply rounding (6) to the bulk. The residual vector is at most \(2D M_{d,j}\) in each coordinate. The actual reserve block disks (7), using the *same representative* and the fixed normalized inverse Jacobian constants, cover exactly this residual by the choice of G. Choose all reserve phases to correct it. We have achieved
\[
 \sum_{\gamma:d}a_{\gamma,j}\eta_\gamma^{41^j}
          =p'_{j,d}-I_{d,j}\qquad(0\le j\le J)
\]
exactly and simultaneously. All previous periods unaffected. This procedure works recursively for every positive integer d≥Q with constants uniform in d and the chosen finite block, not just a finite truncation of clocks. It uses only actual modulus/pressure weights for the disk size and phase coefficients as side vectors; no assumption about independence or normality of the native actions.

## 5. Exact finite polynomials, shared action shifts, and limitation

Induction in d, including the transition and exact comparator prefix match, gives for each level every desired unitary trace exactly. The W6 absolute trace-class/primitive power bounds are unchanged by \(\eta_\gamma^{41^j}\), so the reassigned Euler product is analytic in some disk about zero where its logarithm has the exact trace series (all repeats multiply by the corresponding phase power, naturally). For each j,
\[
 \log\prod_\gamma\det(I-z^{d_\gamma}\eta_\gamma^{41^j}T_{\gamma,N_j})
  =-\sum_{m\ge1}\frac{p'_{j,m}}m z^m
  =\log\det(I-zV_{N_j})
\]
as analytic germs normalized at zero, for the actual finite target spectrum \(V_{N_j}\) constructed in §3. Thus this is an exact polynomial germ at every specified level, not just a nearby characteristic polynomial or correct initial moments with uncontrolled higher coefficients. Its native determinant and full native pressure prefixes were verified at construction.

Every matched local marker coefficient product is invariant under multiplying a primitive monodromy by any unit phase, since the kth marker coefficient is homogeneous degree k and matched conjugate powers cancel. The same is true at every level of same-geometric trace squares and all phase-insensitive W6 modulus, stability and pressure estimates. Common geometric period data unchanged.

Choose an argument of each \(\eta_\gamma\), and add \((\arg\eta_\gamma)/(2\pi N)\) to the dimension-independent winding-corrected action of this primitive (modulo1). At all selected levels this multiplies its principal phase by \(\eta_\gamma^{41^j}\), exactly as required. The same shift repeated k times on primitive repeats agrees with the reassigned monodromy power. Thus the actual-form shared action across these dimensions and exact all-integer-charge **zero** relations are retained; in particular the three-level subprincipal-canceling pointwise relation is unchanged. The deterministic subprincipal/relative transverse quantities themselves have not changed. This does not preserve the native nonzero-charge marked character caps or the actual phase relations between different primitives; no auxiliary-integer-dimension comb identity is asserted for the reassigned data.

The constructed unitary comparison has canonical energy tending to zero at *every* level of the finite block, whereas all matched projected CUE contributions are exactly those from the actual primitive library. Thus finite-block cross-tower phase compatibility (not independent rephasing), exact finite characteristic polynomial and full individual native short traces, together with the full actual matched library, do not force even positive canonical high-band energy. This is a real algebraically dimension-compatible comparison but emphatically not a construction of native quantum maps or a proof using only current nonzero-charge bounds. Constants and inverse block size may depend badly on fixed J. There is no claimed solution of the countably infinite simultaneous tower fitting problem with a single base action reassignment independent of N. A slow diagonal choice of finite J(N) would follow from the fixed-J theorem if needed, with no global consistency between base blocks.

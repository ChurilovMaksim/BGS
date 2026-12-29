# Depth-resolved native Cayley cut inertia: polynomial all-fixed factorial and wider canonical bare-cluster windows

**Registry:** BGS-TRACE-1998. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Actual vanishing coupling, not fixed literal coupling.** Let p=41, N=p^n, M_N the native zero-character bare unitary and A_N the actual unchanged Hermitian kick generator. Set U_N(t)=exp(iNtA_N)M_N, u=N²|t|. For the one uniform common origin in unfolded turns, the deterministic actual spectral statistics have the following uniform transfer to the bare M_N:

* The positive canonical weighted squared trace scalar V_N and fixed compact local second factorial tests transfer on every window u≤b_N=o(N^{3/8}/log N).
* For k=3, fixed compact local kth factorial tests transfer on u≤b_N=o(N^{1/3}/(log N)^{3/2}). In particular every fixed η<1/3 works (as also already proved by the prior matched transport corridor).
* For each fixed k≥4, fixed compact local kth factorial tests transfer on u≤b_N=o(N^{1/6+1/(2k)}/log N). The test class is compact Lipschitz on R^k or hard finite rectangles with common-origin integration.

The first assertion improves the prior canonical exponent 1/3 to 3/8. The third gives a strictly larger kth polynomial window than the previous exponent 1/k. In particular **all fixed factorial orders** of the actual native spectrum retain the precise non-Sine₂ arithmetic cluster law simultaneously (one separate limit per fixed order/test) on any deterministic window satisfying limsup log(1+b_N)/log N≤1/6. This is genuinely polynomially super-Planck for the actual t-dependent generator; no growing-order assertion. The weaker point-process law by itself has the still larger corridor u=o(√N/log N) proved in the preceding summed Cayley theorem. No fixed nonzero τ inference.

## 1. Exact split depth decomposition and depth-resolved gap mass

Use the exact split bare arithmetic of TRACE1458 (also TRACE1107 §1 finite tower application). Up to metaplectic change of coordinates and a common phase, the bare M_N is cyclic dilation by a unit λ of exact order T=5p^{n−1}=5N/41. On positions x∈Z/N, the depth-r annulus is v_p(x)=r, 0≤r<n, with eight cycles each of length T_r=5p^{n−r−1}; depth n is the single position zero. Denote by E_r its position projector. Each E_r commutes M_N. Denote by P_l the spectral projectors of M_N for teeth l∈Z/T, eigenangles θ_l=θ_*+2π l/T, and P_{l,r}=P_l E_r. For each r and l, rank P_{l,r}≤8 (at r=n ≤1). This follows from a cyclic permutation on each of the eight cycles, and the common phase does not matter.

The actual generator is a finite Weyl sum with fixed bounded coefficients and nonzero labels in |a|≤1, |b|≤9 (TRACE1973 §1 and exact native trace source (2.4)). All have both split coordinates units. Indeed the native preserved form is Q(a,b)=a²−2b². On this support Q is nonzero modulo p: for a=0 this is immediate; for a=±1 the only roots of 2b²=1 modulo 41 have b=±12. A split diagonalization sends Q to a unit multiple of the product of the two new coordinates (the two reciprocal eigenvalues are distinct mod 41 and the form is nondegenerate mod 41). Thus Q unit implies both coordinates units. The metaplectic exact Weyl covariance keeps the support count and coefficient bounds, and each transformed Weyl operator has in split position basis a unit shift and a unit additive frequency. It follows that
\[
 L_0=E_0 A_NE_0,\qquad L_r=A_NE_r=E_0 A_NE_r\quad(1\le r\le n),
 \qquad A_N=L_0+\sum_{r=1}^n(L_r+L_r^*).                     \tag{1}
\]
For every nonzero depth the support positions are divisible by p, so translation by a unit lands in depth zero. Thus both-sided nonzero-depth blocks vanish; Hermiticity supplies the adjoint terms. The decomposition is orthogonal in every bare spectral block in Hilbert--Schmidt inner product, even after operators diagonal in the P_l on both sides, since the E_r commute P_l and designate disjoint row/column annuli.

Write m_{ll'}^{(r)}=||P_l L_r P_{l'}||_{HS}² with unnormalized Frobenius norm (including r=0). Let F_d^{(r)}=Σ_{l−l'=d} m_{ll'}^{(r)}. We claim uniformly
\[
                              F_d^{(r)}\le C p^{-r}.          \tag{2}
\]
For L=A_N E_r, its normalized autocorrelation at integer h, using Q_b=Ad M_N, is
\[
 C_r(h)=N^{-1}\operatorname{Tr}(L^*Q_b^h L)
       =N^{-1}\operatorname{Tr}(E_r A_N^*Q_b^h A_N).
\]
This last equality uses Q_b^h E_r=E_r and trace cyclicity. On expanding the finite Weyl support, a trace against the diagonal E_r is zero unless the split translation coordinates of the two Weyl factors exactly match mod N. In the split basis they are units c_v and λ^{±h}c_w; exact order T gives at most one possible residue h for each ordered pair. This needs only translation-coordinate equality, not both Weyl coordinates. Each contributing trace magnitude is at most rank E_r≤N p^{-r}, including the singleton r=n. Hence C_r is supported on O(1) residues mod T and sup|C_r|≤C p^{-r}. The exact spectral Fourier identity (4) of the summed Cayley cut theorem applies to any operator L, not necessarily Hermitian, because Tr L* Q_b^h L is the sum of absolute squared spectral-block masses with phase e^{2πih(l−l')/T}. Fourier inversion and N/T=41/5 give (2) for A_NE_r. For r=0, passing from A_NE_0 to E_0 A_NE_0 only deletes row annuli inside each P_l, hence decreases every nonnegative individual block mass and F_d. This proves (2) for the stated L_0 too.

## 2. Uniform native character-sum bound for individual depth blocks

We prove from elementary finite character sums the separate estimate
\[
 m_{ll'}^{(r)}\le C\min\{p^{-r},p^{-(n-r)/2}\}\quad(0\le r\le n). \tag{3}
\]
This is the all-n depth-resolved version of the finite TRACE1107 §1 argument. Since the fixed Weyl label count and coefficient mass are bounded, and each eigenspace in a depth has dimension at most eight, it suffices to bound squared matrix elements of a split Weyl W(a,b) with a,b units between a normalized individual cycle eigenstate of depth r and one of depth zero. For r=0 both states are in the unit annulus. Interchange by adjoint if needed so that the argument x in the former eigenstate has depth r and x+a in the latter is a unit. The Weyl phase is, up to a constant unit scalar, e_N(bx) (sign convention immaterial to the bound). A dilation eigenstate on one cycle of length T_r is a multiplicative character of the cyclic subgroup generated by λ at modulus p^{n−r}, on its multiplicative coset, times normalization T_r^{-1/2}. Its character extends to the full group of units at that modulus: for the cyclic unit group this is just extending a root-of-unity character from a subgroup. More generally the same extension follows from the elementary finite abelian character extension. The coset indicator itself is the average of eight characters of the quotient unit group of index eight, weighted by unit phases; thus the product of a cycle character and its coset indicator expands in multiplicative characters with total absolute coefficient mass one. The unit-annulus eigenstate admits the same representation. This reduces the matrix element, after dividing by √(T_r T_0), to character sums over x of depth r with x+a unit, with summands of modulus one. The number of x is at most p^{n−r}, which immediately gives entry magnitude ≤C p^{-r/2}, hence the first bound of (3).

For the improved bound fix r<n. Let ℓ=ceil((n+r)/2), K=n−ℓ=floor((n−r)/2), and write x=x_0+p^ℓ t, 0≤x_0<p^ℓ, 0≤t<p^K. For allowed x_0=p^r v, v is a unit and x_0+a a unit. The allowed valuation and unit conditions depend only on x_0 (for the trivial K=0 case use the previous estimate). The restriction of a multiplicative character modulo p^m to the group 1+p^b y with 2b≥m is exactly additive in y modulo p^{m−b}, because the squared product term vanishes. For the depth-r character b=ℓ−r,m=n−r, and for the unit character b=ℓ,m=n. Both satisfy that condition. Thus the inner t sum is exactly zero unless
\[
                   b+c/v+\tilde c/(p^r v+a)=0\pmod {p^K},    \tag{4}
\]
where \(c,\widetilde c\) are fixed character coefficients mod p^K and the first b is the given unit additive frequency (possibly with sign). This follows by the exact factorizations (v+p^{ℓ−r}t)/v=1+p^{ℓ−r}t/v and (x_0+a+p^ℓt)/(x_0+a)=1+p^ℓt/(x_0+a). When nonzero, its modulus is p^K.

Multiplication by the two unit denominators gives the quadratic polynomial
\[
 bp^r v^2+(ba+cp^r+\tilde c)v+ca\equiv0\pmod {p^K}.         \tag{5}
\]
If K≤r the trivial estimate suffices. If K>r, the coefficient content d of this quadratic has valuation at most r, since b is a unit. Divide by p^d to obtain a primitive quadratic modulo p^{K−d}. A primitive quadratic modulo an odd prime power p^m has at most 2 p^{floor(m/2)} roots: with unit leading term complete the square; for z²=D, if D=0 mod p^m then z is divisible by p^{ceil(m/2)}, while if ord_p D<m it must be even, 2s, and the unit square roots lift uniquely modulo p^{m−2s}, giving at most 2p^s roots. If the leading coefficient is not a unit but the linear coefficient is a unit, the root mod p is simple and lifts uniquely (the elementary one-digit linear lift); if both are nonunits primitiveness makes the constant coefficient a unit and there are no roots. After lifting to modulus p^K, the fraction of all possible v satisfying (5) is therefore at most 2 p^{-(K-d)/2}≤2 p^{-(K-r)/2}. We sample full residue classes modulo p^K because ℓ−r≥K. Ignoring the unit restrictions only enlarges this root count. Summing the surviving inner sums gives absolute total ≤C p^{n−r}p^{-(K−r)_+/2}. Combining the character-coefficient mass and normalization √(T_rT_0)=(5/p)p^{n−r/2}, the individual matrix element squared is at most
\[
 C p^{-r}p^{-(K-r)_+}=C p^{-\max(r,K)}
   \le C\min\{p^{-r},p^{-(n-r)/2}\},                         \tag{6}
\]
where the floor in K costs at most p^{1/2} in the constant. At r=n the fixed position matrix element has modulus at most T_0^{-1/2}, giving C/N squared, also within (3). Finally the number of row/column states in each depth block is at most 8×8; the bounded Weyl coefficient mass and triangle inequality preserve the same rate. This establishes (3) at every depth, not an unreviewed assumption of global entrywise spectral flatness. The largest of these bounds occurs near r≈n/3, and keeping depth separate is important.

## 3. Higher cut-error moments from simultaneous gap and entry mass

Use the same notation and cut families as the preceding summed Cayley theorem: spacing a=41/5, X=tan(δA_N/2), δ=Nt (signed), θ_j^±=θ_j±2π ε/N, 0<ε<min(1,a/8). For either sign, g(k)=|cot(π(k/T±ε/N))| and set L_ε=ε^{-1}+log(2N). The harmonic bounds are Σg≤CN L_ε and Σg²≤CN²(1+ε^{-2}). Define the cut defect
\[
 D_j^{\pm}=|n_-(D(θ_j^\pm)-X)-n_-(D(θ_j^\pm))|,
 \qquad D(θ)=\sum_l\tan((θ-θ_l)/2)P_l.
\]
The exact congruence eigenvalue-truncation bound (8) of that theorem gives D_j≤|| |D(θ_j)|^{-1/2}X|D(θ_j)|^{-1/2}||HS². For each r write the corresponding nonnegative A-depth weight
\[
 Q_{r,j}=\sum_{l,l'}m_{ll'}^{(r)}g(j-l)g(j-l').               \tag{7}
\]
By (2),(3), using (10) of the preceding theorem, the sup and sum over cuts satisfy
\[
 \max_j Q_{r,j}\le C M_r(\sum g)^2,\qquad
 \sum_j Q_{r,j}\le C p^{-r}(\sum g)^2,
 \quad M_r=\min(p^{-r},p^{-(n-r)/2}).                         \tag{8}
\]
Indeed the first inequality sums independent l,l' under their maximum block bound; the second groups the inner convolution by d and uses the uniformly bounded gap masses per d. With normalized counting ||z||_{k,N}=(N^{-1}Σ_j|z_j|^k)^{1/k}, k≥2, positivity gives
\[
 ||Q_r||_{k,N}\le C_k N^{-1/k} M_r^{1-1/k}p^{-r/k}(\sum g)^2.
                                                                    \tag{9}
\]
The depth orthogonality in (1), and g weights commuting E_r, imply the full A weight is Q_0+2Σ_{r≥1}Q_r, because the two reciprocal adjoint terms contribute equal squares. We apply the triangle inequality in normalized L^k to this nonnegative sum, not a bound by the largest depth or unsupported independence.

To sum the coefficient of (9), for r≤n/3 use M_r≤p^{-n/2+r/2}, giving
\[
 M_r^{1-1/k}p^{-r/k}
     \le N^{-(k-1)/(2k)}p^{r(k-3)/(2k)}.                   \tag{10}
\]
For r>n/3 use M_r≤p^{-r}, giving p^{-r}. At k=2 the first geometric sum is bounded by C N^{-1/4}; the second by C N^{-1/3}. At k=3 the first sum is ≤C(n+1)N^{-1/3}, the same second bound without n. At k>3 the first is geometrically dominated by its largest r≈n/3 and is ≤C_k N^{-1/3}; the exponent is −(k−1)/(2k)+(k−3)/(6k)=−1/3 exactly. Thus multiplying by N^{-1/k} and the (Σg)^2 prefactor gives the required distinct rates at each order.

The correction E=X−δ A_N/2 has ||E||HS²≤CN|δ|^6. If Q_{E,j} denotes its squared weighted Frobenius norm, then Σ_j Q_{E,j}≤CN³|δ|^6(1+ε^{-2})=C u^6 N^{-3}(1+ε^{-2}), exactly as in the preceding theorem. For k≥1 its normalized L^k is bounded by N^{-1/k}Σ Q_{E,j}. Combining with ||Y+Z||HS²≤2||Y||HS²+2||Z||HS² and δ²N²=u², we obtain for either sign of cuts
\[
 ||D^\pm||_{k,N}\le C_k\left[u^2 L_\epsilon^2\begin{cases}
 N^{-3/4}, &k=2,\\
 (n+1)N^{-2/3}, &k=3,\\
 N^{-1/3-1/k}, &k\ge4
 \end{cases}+u^6 N^{-3-1/k}(1+\epsilon^{-2})\right].          \tag{11}
\]
The displayed correction term is negligible on all announced windows. For every fixed ε, the asserted parameter rates follow from L_ε=O_ε(log N) and n+1=O(log N). In particular all these L^k cut-defect norms tend to zero uniformly on their respective windows. This is a genuine higher moment count-error bound, stronger than the summed L¹ bound in the larger weak corridor.

## 4. Counting intertooth gaps across bare Cayley poles exactly

The proof of the preceding theorem counted pole-free tooth neighborhoods using the strictly increasing Hermitian pencil D(θ)−X on pole-free arcs. To control **all arrival bad counts**, including the intertooth gaps that contain antipodal poles, we extend the exact identity. For any cut endpoints α<β without bare antipodal poles, on any arc of length less than 2π, the number of U_N eigenangles in (α,β] satisfies
\[
 C_U((α,β])=n_-(D(α)-X)-n_-(D(β)-X)
                   +\sum_{\alpha<\theta_l+\pi<\beta}r_l,    \tag{12}
\]
with pole angles taken in that lifted arc. In particular the difference between the U_N count and the bare count is just the difference of the two endpoint inertia defects; the deterministic pole sum cancels. We prove (12), including a possible actual eigenvalue exactly at a bare antipode.

Away from poles the established identity (7) of the preceding theorem applies, since \(D'\succeq I/2\). At a bare pole θ0=θ_l+π modulo 2π, let P=P_l (rank r_l) and Q=I−P. Near the pole the P block A_P=D_P−X_PP is invertible: D_P is a scalar tending to +∞ from the left and −∞ from the right. Hermitian Schur congruence gives
\[
 n_-(D(θ)-X)=n_-(A_P)+n_-(S_Q(θ)),
 \quad S_Q=D_Q-X_{QQ}-X_{QP}A_P^{-1}X_{PQ}.                  \tag{13}
\]
The complementary Hermitian pencil S_Q extends continuously through θ0 because A_P^{-1}→0; its value there is D_Q(θ0)−X_QQ. On either side of the pole its derivative is \(D_Q'+X_{QP}A_P^{-1}D_P' A_P^{-1}X_{PQ}\succeq I_Q/2\). Hence it is strictly increasing across the pole as well by continuity, and the change in its negative inertia from just before to just after the pole is a decrease by exactly dim ker S_Q(θ0) when the small neighborhood excludes other zeros. (Its ordered eigenvalues are strictly increasing by minmax.) The negative inertia of A_P jumps upward by r_l. Thus the total change of negative inertia from left to right is r_l−dim ker S_Q(θ0).

The latter nullity is precisely the actual eigenvalue multiplicity of U_N at e^{iθ0}. Indeed the Cayley numerator without the right inverse is
\[
 (I-iX)(zI-U_N)=(zI-M_N)-iX(zI+M_N).                         \tag{14}
\]
At z=e^{iθ0}, the P columns of zI+M_N are zero and of zI−M_N equal 2zP, which is an invertible P-to-P block. In the Q columns multiply by (z+M_N|_Q)^{-1}, invertible, so the Q-to-Q block becomes i(D_Q(θ0)−X_QQ). The full resulting matrix is block upper triangular with invertible P diagonal block. Its nullity equals that of the Q block, and all outside transformations are invertible. This proves the claimed actual multiplicity, even if it is nonzero at the pole. Counting each pole jump and all monotone nonpole crossings in (12), with right endpoint zeros counted and left excluded by strictly negative inertia, proves (12) in full. No pole approximations, generic spectra or spectral path orientation is assumed.

Choose the two families θ_j^± above with T odd. They alternate around the circle, each cut neither a bare zero nor a pole. Partition the circle into disjoint half-open tooth neighborhoods I_j=(θ_j^-,θ_j^+] and intertooth gaps G_j=(θ_j^+,θ_{j+1}^-], cyclic lifts. Bare counts are r_j and zero, respectively. If c_j=C_U(I_j), c'_j=C_U(G_j), then (12) and triangle yield
\[
 |c_j-r_j|\le D_j^-+D_j^+,\qquad c'_j\le D_j^++D_{j+1}^- .   \tag{15}
\]
Thus for each fixed k, their normalized L^k errors are at most a fixed multiple of ||D^-||_{k,N}+||D^+||_{k,N}, uniformly. This crucially controls exterior arrivals, not just deficiency of labels near teeth.

## 5. From higher count errors to local factorial and global Fourier stability

Match min(c_j,r_j) labels within each I_j to the bare tooth; these are good, with unfolded displacement≤ε. Every other source and target label is bad. The bad source occupancy at tooth j is (r_j−c_j)_+. The bad target counts inside I_j are (c_j−r_j)_+, inside gap G_j are c'_j. In fixed unit half-open bins on the unfolded circle, each bin intersects at most a bounded number of these disjoint neighborhoods/gaps (since tooth spacing is a>1 and gaps have length at least a−2), and each such region has length bounded by a. For any k≥1, the sum of kth powers of its counts across unit bins is bounded by the kth power of its total count (nonnegative counts), and the sum over several regions incident to one bin costs at most a bounded factor by Hölder. Therefore (15) implies for original and destination bad bin occupancy vectors B,B'
\[
 ||B||_{k,N}+||B'||_{k,N}\le C_k(||D^-||_{k,N}+||D^+||_{k,N}). \tag{16}
\]
This bound does not require any RMS bound on the arbitrary matching of bad labels or separate actual crowding hypothesis. Bare occupancies have every fixed p moment bounded by the depth formula (4),(5) of the all-fixed local factorial bare theorem. Good source occupancies are pointwise bounded by the bare ones, and good destination occupancy in a bin is bounded by a fixed-radius convolution of the bare occupancy, since ε<1. Hence both good vectors have bounded normalized L^k for each fixed k by Young's finite convolution inequality. This and (16) also imply a bounded full destination kth bin moment on the respective windows.

For a fixed compact test on R^k, use the common-origin integral and absolute value. Tuples containing at least one bad label involve labels from the same fixed enlargement of a bin containing the origin. Their total absolute contribution from either spectrum is bounded by
\(C_f N^{-1}\sum_j \widetilde B_j(\widetilde G_j+\widetilde B_j)^{k-1}\),
where tildes mean convolution by a fixed-radius finite positive counting kernel. This remains valid for distinct labels because allowing all tuples can only increase the positive majorant. Hölder, Young, and (16) make this tend to zero uniformly on the respective windows for fixed ε. For good-good tuples, pairwise labels stay within ε unfolded of their source positions, and the union of possible origins for each contributing tuple has bounded length. For compact Lipschitz tests their integrand difference is ≤C_f ε; after enlarging support by distance 1 the number of eligible good tuples per origin bin has bounded normalized kth moment of the source good bins. Thus their integrated normalized difference is ≤C_f ε. For a finite hard rectangle indicator, changes are confined to origin strips of length ≤2ε around each shifted coordinate's endpoints, at most 2k strips per tuple; eligible tuples in the enlarged support obey exactly the same fixed source-bin bound. Hence in both cases the limsup of the absolute local factorial test difference is ≤C_f ε, and ε↓0 proves convergence.

The global canonical pair sum requires a separate kernel estimate, not the preceding local convergence. As in TRACE1977/1984, for F_N(φ)=Σ_m w(m/N)e^{imφ} and fixed w of the canonical window, the absolute and derivative estimates from second discrete differences give |F_N|≤CN K, |F_N'|≤CN² K' for summable bin-distance envelopes K,K' uniformly, including along interpolation of good shifts≤ε. Normalize the ordered pair sum by N², with radians shifts≤2π ε/N. On good-good pairs the normalized difference is bounded by C ε N^{-1}〈G,K'*G〉≤C ε by the bounded source normalized L² and Young. Bad-bad parts at either endpoint have absolute value ≤C||B||_{2,N}², bad-good parts ≤C||B||_{2,N}||G||_{2,N} (and same for primed vectors), by the summable K and Cauchy. These vanish by (11),(16) for k=2; then ε↓0 gives uniform canonical transfer in the announced u=o(N^{3/8}/log N) window. The bare scalar limit is the exact series of TRACE1977 (strictly greater than 8/3). All local factorial test limits are those of the precise arithmetic cluster measure defined in the preceding bare all-fixed local factorial theorem, which computes them by exact bare coupling. In particular for u≤N^{1/6+o(1)}, the extra margin 1/(2k) in each fixed k≥4 and the strictly larger pair/third-order windows ensure every fixed order converges. No exchange of k→∞ and N→∞ and no inference at τ fixed.

**Dependencies and verification boundary.** TRACE1458 exact split arithmetic and bare depth cycles; TRACE1107 §1 finite character-sum method generalized with all n and precise root bound in §2 here; TRACE1973 and exact odd trace/algebraic rigidity proof (2.4), (10.1)–(10.2) for actual finite Weyl support/covariance; TRACE1977/1984 exact global canonical kernel bounds; native bare all-fixed local factorial cluster theorem; preceding native summed Cayley cut weak corridor (exact Cayley identity, inertia truncation, weights and correction). No external dependency beyond elementary finite characters, square/simple root one-digit lifts, Hermitian minmax and Schur congruence, and Hölder/Young. The analytic ingredients are the character estimates, depth-resolved gap bound, pole jumps including actual eigenvalues at antipodes, higher moment exponents, and full bad-bin transfer. Finite and Lean checks cover constituent kernel/algebra only; full analysis not formally proved in Lean. No claim on fixed literal coupling BGS.

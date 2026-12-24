# Uniform native split-basis entries and complete sparse state-path deletion

**Stable claim:** BGS-TRACE-1168.

**Scope.** Original literal \(K_N=e^{iN10^{-80}A_N}\), \(U_N=K_NM_N\), \(N=41^n\). Use the exact split modular eigenline polarization of the native bare cat described below, and the **center** (ordinary Weyl) eikonal of the actual kick. This proves a quantitative bound to unconditional deletion of the entire no-deviation position-cycle contribution from the complete canonical energy, including all its interference with the complementary paths. It still does not evaluate that complementary full statistic or prove the canonical limit.

## A. Exact split position basis

### A1. Exact split bare permutation and vanishing of the literal diagonal generator

Choose compatible \(s_n^2=2\bmod N\), \(s_n\equiv17\bmod41\), and set \(\lambda_n=3+2s_n\). Its order modulo \(41^l\) is exactly \(T_l=5\cdot41^{l-1}\) by the native Pell lifting (e.g. \(C^5-I=41\left(\begin{smallmatrix}82&58\\116&82\end{smallmatrix}\right)\) with quotient invertible modulo41). The eigenlines of C are
\[
 L_\pm=\{(q,p):p=\pm s_n q\bmod N\}.
\]
Their primitive eigenvectors \((1,s_n),(1,-s_n)\) have unit determinant \(-2s_n\); scale the second by the inverse determinant to get a symplectic label basis matrix G. Then \(G^{-1}CG=\operatorname{diag}(\lambda_n,\lambda_n^{-1})\). Choose a finite Weil unitary W implementing G and conjugate both K and M by W. In the resulting standard raw Weyl representation, \(M'=W^{-1}MW\) has the diagonal label covariance just specified. The coordinate permutation \(P_b f(x)=f(b^{-1}x)\), \(b=\lambda_n^{-1}\), has exactly that covariance (modulations scale by \(b^{-1}\), shifts by \(b\)). Weyl irreducibility therefore gives \(M'=\gamma_N P_b\) with \(|\gamma_N|=1\); any metaplectic convention phase is absorbed there. Either inverse multiplier induces the same coordinate cycles.

Choose \(L=L_+\), mapped by this basis change to the modulation axis. It is an isotropic cyclic group of order N, hence its symplectic annihilator is itself (the modular alternating form is perfect). A vector in L obeys \(p^2-2q^2=0\bmod N\). Its centered representative, if nonzero, has \(\max(|p|,|q|)\ge\sqrt{N/3}\): otherwise the integer \(p^2-2q^2\) has absolute value \(<N\), so equals zero, impossible for a nonzero rational pair. More generally the same lower separation holds between distinct centered representatives of L in the covering square, since their difference has class in L and if its norm were smaller than this bound it could not wrap. This is a quantitative lattice spacing property for the native split line.

The finite support \(|q|\le9,\ |p|\le1\) of the actual traceless \(A_N\) therefore intersects L only in zero for sufficiently large n. The scalar coefficient is zero by the exact native symbol. In the W-conjugated basis, a raw Weyl operator is diagonal only when its shift component is zero. Thus
\[
                     (W^{-1}A_NW)_{xx}=0
                     \qquad\text{for every coordinate }x
\]
for all sufficiently large n, exactly. In particular there is no nontrivial scalar orbit action from this Hamiltonian in the natural native split permutation cycles. The actual kick is the exponential of a non-diagonal Hamiltonian, not a diagonal scalar multiplier.


## B1. Actual one-kick WKB in the ordinary Weyl symbol

The one-kick specialization of the actual center-eikonal and transport construction in TRACE-659 (proved using the exact Weyl evolution and Duhamel, and explicitly applied to \(K_N\) in TRACE-1027 §1) gives an analytic real periodic \(S(z)\) and a smooth bounded periodic amplitude \(B_0(z)\), independent of N, such that
\[
    K_N=\operatorname{Op}_N(f_N)+E_N,\quad
    f_N(z)=e^{iNS(z)} B_0(z),\quad
    \|E_N\|_{2,N}=O_\tau(N^{-1}),
                                                               \tag{1}
\]
where \(\|X\|_{2,N}=(\operatorname{Tr}X^*X/N)^{1/2}\) is **normalized** HS. In particular the operator norm of the remainder is at most \(\sqrt N\|E_N\|_{2,N}=O_\tau(N^{-1/2})\), a uniform per-unit-vector matrix element bound, not \(O(N^{-1})\) per state. Do not use the mixed position/input-momentum symbol in place of this center symbol.

For the required analytic witness, the one-kick action solves the same eikonal \(\partial_t S=g(z+J\nabla S/(4\pi))\), initial S=0. The real analytic characteristic and inverse estimates in TRACE-659 §G3 for four successive intervals already give \(\|S_{\rm end}-\sum t_i\sigma_i g(\cdot+c_i)\|_\infty\le10^{11}\tau^2\) on a fixed complex strip with the stated small time. The one-interval specialization (start at zero, take \(\sigma=1,c=0\)) gives the same, or smaller, bound \(\|S-\tau g\|_\infty\le10^{11}\tau^2\): along the short characteristic, both z displacement and momentum p are \(O(10^4\tau)\) and replacing by terminal z, p=0 in the action costs the indicated bound; there is no four-step vanishing used here. In particular the nonzero ordinary Fourier coefficients of \(g\) at physical axis frequencies \((1,0),(0,1)\) persist as nonzero coefficients of S, since their moduli are positive fixed constants (ordinary/raw signs agree at the axes), much larger than \(10^{11}\tau\) at \(\tau=10^{-80}\). The center WKB expansion solves the same one-step transport as TRACE-659 and (1) is the normalized-HS version already stated in TRACE-1027. All fixed derivatives of B0 and S needed below are bounded uniformly in N.

It follows that for **every** real unit direction e, the real analytic function \(F_e(z)=\partial_e^3 S(z)\) is not identically zero on the torus: at least one of the two independent axis witnesses has nonzero scalar product with e, so its Fourier coefficient remains nonzero after the third directional derivative. This statement, rather than a fixed q-direction hypothesis, is needed for the varying oblique lattice.

## B2. Exact stabilizer-state formula including ordinary/raw midpoint signs

In the native split state basis from the split coordinate construction below, the coordinate vector \(\psi_x=W_G |x\rangle\) is a simultaneous eigenvector of the original raw Weyl line \(L=\{(q,p):p=s_nq\bmod N\}\), where \(s_n^2=2,\ s_n\equiv17\bmod41\). Orthogonal conjugation by the metaplectic W_G sends L to the modulation axis. For a raw \(D_v\), its expectation in \(\psi_x\) is therefore zero unless \(v\in L\); on L it is a unit-modulus group character \(\chi_x(v)\) (the cocycle on isotropic L is trivial, so these eigenvalues are multiplicative). A harmless covariance phase also restricts to a character and can be absorbed in \(\chi_x\).

In the modulation-first/shift-second raw label notation \(D_{q,p}\), the ordinary quantization of physical integer Fourier frequency \(k=(k_q,k_p)\) is \((-1)^{k_q k_p}D_{k\bmod N}\), by the FM-001 dictionary \(W_N(k_p,k_q)=(-1)^{k_p k_q}T_N(k_p,k_q)\). This factor applies to the **integer lift before reduction**, so it accounts for alias signs also at large Fourier labels. Define the lifted lattice
\[
 \Lambda_N=\{k\in\mathbb Z^2:k\bmod N\in L\}.
\]
It is a sublattice of index N, determinant N, containing \(N\mathbb Z^2\). The lifted character \(k\mapsto\chi_x(k\bmod N)\) on \(\Lambda_N\) has a real character representative \(y_x\in\mathbb R^2/\mathbb Z^2\): take arguments of its values on any integral lattice basis and solve the two real linear equations for \(k\cdot y_x\) modulo integers. Therefore, for any smooth periodic f with its absolutely summable Fourier expansion, the expectation is the exact signed Fourier sum
\[
 \langle\psi_x,\operatorname{Op}_N(f)\psi_x\rangle
   =\sum_{k\in\Lambda_N}\widehat f(k)(-1)^{k_qk_p} e^{2\pi i k\cdot y_x}.
                                                               \tag{2}
\]
No suppressing Fourier alias assumption is needed even for the N-dependent symbol \(f_N\).

Use the finite parity identity
\[
 (-1)^{k_q k_p}=\tfrac12\big(1+(-1)^{k_q}+(-1)^{k_p}
                                     -(-1)^{k_q+k_p}\big).
\]
The dual lattice \(\Lambda_N^*\) contains \(\mathbb Z^2\), and its quotient \(H_N=\Lambda_N^*/\mathbb Z^2\) has N elements. Its character average over the Fourier label k is one exactly when \(k\in\Lambda_N\), zero otherwise (duality of finite lattices). Thus (2) is exactly one-half the signed sum of four averages
\[
          \frac1N\sum_{y\in H_N} f(y+y_x+\epsilon/2),
     \quad \epsilon=(0,0),(1,0),(0,1),(1,1),                  \tag{3}
\]
with signs \(+,+,+,-\). These are translates of the same genuine finite grid on the **original physical torus**, not a sampled WKB symbol in a rapidly varying coordinate chart. It suffices to bound uniformly the affine averages (3) with \(f=f_N\).

## B3. Uniform shape and quantitative sublevel count of the oblique grids

Every nonzero vector \(u\in\Lambda_N\) has length at least \(c\sqrt N\), by the integer quadratic obstruction \(u_p^2-2u_q^2\equiv0\bmod N\) and irrationality of \(\sqrt2\). This is the same packing argument used in the split coordinate construction; it also applies to non-centered lattice vectors since any genuinely short integer vector would be a centered representative. Conversely \(\Lambda_N\) has a nonzero vector of length \(O(\sqrt N)\) by pigeonholing an integer square of side \(\lceil\sqrt N\rceil+1\) into its N cosets. A shortest vector u is lattice-primitive and extends to a lattice basis \((u,v)\). Subtract a multiple of u from v to make its longitudinal component at most \(|u|/2\); its perpendicular component is \(N/|u|\) by determinant N. Thus both basis lengths are \(O(\sqrt N)\), the determinant is N, and their inverse basis (dual vectors) \(b_1,b_2\) has lengths between fixed positive multiples of \(N^{-1/2}\). The dual basis determinant is \(1/N\); its inverse matrix norm is \(O(\sqrt N)\). These elementary lattice estimates replace any assumption of normality of the 41-adic square root digits.

For any translate \(a+H_N\), represent it by exactly the N points of \(a+\Lambda_N^*\) in the half-open physical square \([0,1)^2\), with a itself chosen in that square. Their attached fundamental parallelograms of the dual lattice, taken modulo \(\mathbb Z^2\), have area \(1/N\), diameter \(O(N^{-1/2})\), and partition the torus up to boundaries. With \(L_0=\sqrt N\), write each such point \(a+k b_1+l b_2\) for integer k,l. Because the inverse basis norm is \(O(L_0)\), there are \(O(L_0)\) possible row indices l, and the intersection of each row with the half-open square is a consecutive interval of at most \(O(L_0)\) integer indices k (convexity of the square). Every row segment has bounded physical length. No rectangular-grid or primitive-denominator assumption about these oblique directions is needed.

Put \(e=b_1/|b_1|\). We use the uniform estimate
\[
             \sup_{|e|=1}\operatorname{area}\{|F_e(z)|\le u\}
                              \le C_\tau u^\beta,\quad F_e=\partial_e^3 S,
                              \quad \beta>0                         \tag{4}
\]
for small u. To justify uniformity: for every pair (e,z), some finite directional derivative in the z variables of \(F_e\) is nonzero, since \(F_e\) is real analytic, not identically zero as in §1. A nonzero multi-index derivative can be replaced by a directional derivative of its order using polarization of the symmetric derivative tensor. By continuity and compactness of direction-circle times torus, finitely many product neighborhoods cover all (e,z), each with a fixed derivative order, a fixed physical directional slice, one sign and a uniform positive lower bound for that derivative. On smaller coordinate boxes the one-dimensional finite-order derivative sublevel estimate from divided differences and slicing gives a bound \(C u^{1/r}\) for order \(r\ge1\); a nonzero order-zero value has no sufficiently small sublevel. Taking the minimum exponent over this finite cover proves (4), with no directional constants tending to zero. This is the standard analytic sublevel argument already used in maximal-comb flatness, now explicitly uniform in the compact family of physical directions. Derivatives through order four of S supply a uniform Lipschitz bound on \(F_e\).

## B4. Uniform oscillatory average over every translated grid

Choose \(\delta=L_0^{-1/100}\). Subdivide each physical row segment into at most \(O(\delta^{-1})\) intervals of length at most a sufficiently small fixed multiple of \(\delta\). Mark an interval good if the absolute value of \(F_e\) at its midpoint is at least \(\delta\). By the uniform Lipschitz bound, throughout each good interval its derivative witness has constant sign and magnitude between \(\delta/2\) and a fixed constant; throughout each bad interval its magnitude is at most \(2\delta\). Each attached dual-lattice cell of a bad grid point lies within the torus sublevel enlarged by \(O(L_0^{-1})\) using the same Lipschitz bound and cell diameter. Since the cells have equal area \(1/N\) and disjoint interiors, (4) bounds the **total** fraction of bad grid points by \(C\delta^\beta\), uniformly in the grid translate. There is no assertion of a small sublevel fraction on every separate row. The total normalized contribution of bad points is \(O(\delta^\beta)\) since B0 is bounded.

On a good segment the scalar phase as a function of the row index is \(f(k)=N S(a+k b_1+l b_2)\). Its third derivative has constant sign and satisfies
\[
             c_\tau\delta/L_0\le |f'''(k)|\le C_\tau/L_0
\]
because \(N |b_1|^3\asymp L_0^{-1}\). The finite row bounds in §2 of *Native maximal-isotropic comb flatness and individual entropy* now apply verbatim with \(L_0\), any row interval length \(\le C L_0\), and these derivative constants. Explicitly finite Weyl differencing with step cutoff \(\lfloor L_0^{1/3}\rfloor\) followed by the second derivative estimate for the differenced phase (its second derivative lies between \(c_\tau h\delta/L_0\) and \(C_\tau h/L_0\) with one sign) gives partial sums bounded by \(C_\tau \delta^{-1/4}L_0^{5/6}\). Shorter intervals are covered by the same or trivial bound. Multiplication by B0 preserves the estimate by partial summation, since its total variation along each bounded physical row is bounded uniformly. Summing over \(O(L_0)\) rows and \(O(\delta^{-1})\) good intervals per row, dividing by \(N=L_0^2\), and adding the bad contribution gives
\[
       \sup_{a\in\mathbb T^2}\left|\frac1N\sum_{y\in H_N}f_N(a+y)\right|
               \ll_\tau \delta^\beta+L_0^{-1/6}\delta^{-5/4}
               \ll_\tau N^{-\gamma}                           \tag{5}
\]
for some \(\gamma>0\). This is uniform over all affine shifts, and uses the actual smooth center phase, not a Riemann-sum approximation of its rapidly oscillatory exponential.

Combine (3), (5), and the normalized-HS remainder of (1) converted to the \(O(N^{-1/2})\) operator error. In the exact native split basis \(K'=W_G^{-1}K_NW_G\) this proves the strengthened uniform **pointwise** diagonal estimate
\[
                \boxed{\sup_x |(K')_{xx}|\le C_\tau N^{-\gamma'}}
                     \qquad(\gamma'=\min(\gamma,1/2)>0).         \tag{6}
\]
Unlike the previous global line-Parseval mass bound, (6) controls even the fixed zero label and every short shell. It follows from a deterministic oscillatory stabilizer-grid estimate at the literal fixed coupling.

## B5. Delete the entire scalar bare-cycle contribution including all interference

Let \(Z_{m,N}\) be the **complete** no-deviation state path trace subtotal in the split permutation basis, exactly the sum (4) of the previous scalar-cycle note (every cycle with length dividing m, every root). Each of its m factors is a diagonal entry of \(K'\), up to a unit common bare permutation scalar. Thus (6), summed over at most N possible initial states, gives
\[
                    |Z_{m,N}|\le N(C_\tau N^{-\gamma'})^m
                    \qquad(m\ge1).
\]
For any fixed bounded nonnegative w supported in \(0<a\le m/N\le b<\infty\), this implies its stand-alone canonical energy
\[
                   N^{-2}\sum_{m\ge1}w(m/N)|Z_{m,N}|^2
                              \le C_w N e^{-c_\tau N\log N}.    \tag{7}
\]
This applies to **all** multiplicative shells, short and long, since the single diagonal estimate was uniform. No short-shell rank sacrifice remains.

Let \(p_{m,N}=\operatorname{Tr}U_N^m\) be the actual full trace, and write the complementary all-other-path trace \(r_{m,N}=p_{m,N}-Z_{m,N}\). Unitarity bounds the full weighted squared norm \(N^{-2}\sum w|p|^2\le C_w N\). Therefore
\[
 \begin{split}
 \left|\frac1{N^2}\sum_m w(m/N)(|p_{m,N}|^2-|r_{m,N}|^2)\right|
 &\le2\left(N^{-2}\sum_m w|p|^2\right)^{1/2}
          \left(N^{-2}\sum_m w|Z|^2\right)^{1/2}
       + N^{-2}\sum_m w|Z|^2\\
 &\le C_w N e^{-c'_\tau N\log N}.
 \end{split}
\]
Thus the entire scalar permutation cycle mechanism, **including every cross term with the complementary paths**, is unconditionally removable from the actual literal complete canonical energy, with superpolynomially small error. There is no assumption that the physical \(V_N\) is already bounded. This strengthens the earlier split-cycle mass result (which only deleted cross terms conditionally), and shows precisely why the separate commuting weighted-monomial model's mechanism cannot account for the original's canonical statistic.

**Boundary.** The complementary \(r_{m,N}\) still contains all paths with at least one non-bare state transition, including their mutual interference, and has not been estimated by this result. This is genuine full-statistic stability under removal of the complete scalar-cycle mechanism, not a numerical value or nonzero sign of the unmarked \(V_N\).

## B6. All matrix entries in the split permutation basis and full deletion of a positive fraction of sparse deviations

The affine-grid argument actually applies to \(\langle\psi_x,K_N\psi_y\rangle\) for **all** split basis vectors, not merely x=y. To check the necessary character and parity carefully, under W_G conjugation the raw Weyl labels acting on coordinate vectors with nonzero \((x,y)\) entry have exactly the fixed shift required to map \(|y\rangle\) to \(|x\rangle\). Their original labels form a single affine coset \(v_0+L\) of the same cyclic isotropic group (not a new family of lattices). Choose a representative \(v_0\in\mathbb Z^2\) in the coset. Then \(D_{v_0}\psi_y=\eta_{xy}\psi_x\), \(|\eta_{xy}|=1\), while \(D_\ell\psi_y=\chi_y(\ell)\psi_y\) for \(\ell\in L\), with \(\chi_y\) a character. Raw Weyl multiplication yields, for \(\ell\in L\),
\[
 \langle\psi_x,D_{v_0+\ell}\psi_y\rangle
   =\eta_{xy}\,\chi_y(\ell)\,e_N(-\omega(v_0,\ell)/2)
   =:\eta_{xy}\,\widetilde\chi(\ell)
\]
(up to the sign convention for \(\omega\), which does not matter). The new \(\widetilde\chi\) is a character on L because the pairing with fixed \(v_0\) is additive and the modular half is a fixed linear operation modulo the odd N. In all other label cosets the matrix element is zero. The character lifts to \(\Lambda_N\) and extends to \(e^{2\pi i\ell\cdot a}\) for some torus point a just as in §2. The full integer representatives of the coset are exactly \(v_0+\Lambda_N\). Including the ordinary-midpoint parity for the **integer** Fourier lift, the exact symbol matrix element is thus
\[
 \eta_{xy}e^{-2\pi i v_0\cdot a}
    \sum_{k\in v_0+\Lambda_N}\widehat f(k)(-1)^{k_q k_p}
                               e^{2\pi i k\cdot a}.
\]
The same four-term parity identity applies to every integer k, independent of coset. For each of the resulting four translated a's use the exact coset Fourier projection (orthogonality on \(H_N=\Lambda_N^*/\mathbb Z^2\)):
\[
 \sum_{k\in v_0+\Lambda_N}\widehat f(k)e^{2\pi i k\cdot b}
          =\frac1N\sum_{z\in H_N}e^{-2\pi i v_0\cdot z} f(b+z).
                                                               \tag{8}
\]
Indeed the sum over z on each Fourier term is one exactly if \(k-v_0\in\Lambda_N\). The extra factor from the coset in (8) is an integer-frequency torus character. It is a linear phase on every oblique row of the translated grid in §§3–4, so its third derivative with respect to the row index is **zero**, even if the detuning frequency grows with N. The same bad-point sublevel, uniform row Weyl differencing and amplitude partial summation estimates therefore hold without any change. For a row representative \(y=b+z\) the extra factor can be written as a constant phase times \(e^{-2\pi i v_0\cdot y}\); any periodic wrapping changes its argument by an integral multiple of \(2\pi\). Uniformity is over *all* x,y, no restriction on v0 or its size needed. The normalized-HS WKB error is bounded per arbitrary matrix element by the same \(O(N^{-1/2})\) operator bound from (1). We obtain
\[
                   \boxed{\sup_{x,y}|(K')_{xy}|\le C_\tau N^{-\gamma'}}
                                                                    \tag{9}
\]
with a positive exponent independent of N, using the exact same proof as (6). Since \(U'=\gamma_N K'P_b\), the full one-step native matrix in this split arithmetic basis satisfies the identical entrywise bound.

Consider any state trace path \(x_0,\ldots,x_m=x_0\) in the exact finite expansion of \(\operatorname{Tr}(U'^m)\). Call a date a deviation if \(x_{r+1}\ne b x_r\bmod N\), the exact bare permutation rule. Let \(Z^{(\epsilon)}_{m,N}\) denote the entire trace subtotal of paths with at most \(\lfloor\epsilon m\rfloor\) deviations, for a fixed \(0<\epsilon<\gamma'\). All remaining dates are determined by the starting coordinate and the specified deviation outputs; after choosing the starting coordinate (N choices) and k deviation dates, there are at most \(N^k\) choices for outputs at those dates. The cyclic closure restriction can only reduce this count. Consequently the number of such paths is at most
\[
                 N\sum_{k\le\epsilon m}\binom mk N^k
                         \le N\,2^m N^{\epsilon m}.
\]
Each individual contribution is a product of m actual one-step entries, of modulus at most \((C_\tau N^{-\gamma'})^m\) by (9). Hence the **sum of absolute magnitudes** over this whole state-path family, and in particular the modulus of the selected signed subtotal, is bounded by
\[
                 |Z^{(\epsilon)}_{m,N}|
                 \le N(2C_\tau)^m N^{-(\gamma'-\epsilon)m}
                 \le N e^{-c_{\tau,\epsilon}m\log N}           \tag{10}
\]
for all sufficiently large N and every m. This is a positive fraction of deviations, not a fixed count or a count divided by \(\log N\). It includes all scalar bare-permutation cycles as its zero-deviation subset, as well as every path selecting up to that fraction of arbitrary non-bare position transitions. This is a state-vector path expansion in the native split arithmetic basis, not the previous adjoint/Weyl basis sparse-echo expansion.

For every fixed bounded nonnegative \(w\) supported in \(0<a\le m/N\le b<\infty\), repeat the weighted trace-norm argument in §5 with \(Z^{(\epsilon)}_{m,N}\) in place of \(Z_{m,N}\). Its squared band norm is \(\le C_w N e^{-c N\log N}\), and the full actual weighted trace-square norm is trivially \(\le C_w N\) by unitarity. Thus
\[
 \frac1{N^2}\sum_m w(m/N)|\operatorname{Tr}U_N^m|^2
 =\frac1{N^2}\sum_m w(m/N)
         |\operatorname{Tr}U_N^m-Z^{(\epsilon)}_{m,N}|^2
                   +O_{\tau,w,\epsilon}(N e^{-c' N\log N}).    \tag{11}
\]
This is unconditional full signed-energy deletion (including every cross term) of an entire native cyclic state-path family with a small fixed positive fraction of arbitrary off-cycle transitions. No boundedness of the physical canonical statistic is assumed. The remaining paths have a strictly positive density of non-bare transitions in this arithmetic basis; their signed complete statistic is not evaluated by (10)–(11). In particular these results rule out the scalar-cycle mechanism and all these sparse perturbations of it as carriers of the original complete band energy, but give no sign or value for the residual and no resolution of \(8/3\).

# Exact central cyclic-Jacobi reflection Beta duality for neutral determinant ratios

**General exact transform and actual signed interface.** In the same genuine conditional cyclic Jacobi rank-one phase law as micro_universality/general_cyclic_jacobi_reflected_gap_determinantal_kernel_and_native_interface.md, the special odd-N central phase density cancels *all* Dirichlet moment denominators in a two-sided determinant transform. This gives an alternative to interval-cardinal Gram inversion, using only old diagonal rational ratios and their resolvent derivatives. In particular at one inverse-determinant power the common-origin output radial energy is an exact positive mixture of old homogeneous-character radial energies. This is a new exact identity, not an actual evaluated Sine law; the microscopic weights and remaining signed residual are analyzed explicitly in §5.

## 1. Exact phase-Dirichlet cancellation at every integer moment

Fix odd N=2h+1≥3, M=h+1=(N+1)/2. Let U have eigenvalues a_i∈U(1); no simplicity assumption is needed. Take a fresh uniform complex unit vector v with magnitude squares w_i=|v_i|² in any fixed eigenbasis, i.i.d. phase independent of the weights with cyclic Jacobi density proportional to sin(φ/2)^(N−1), 0<φ<2π. Put λ=1−exp(iφ), and V=(I−λ vv*)U, the actual unitary rank-one reflection. Write (x)_k=x(x+1)…(x+k−1).

For all nonnegative integers k,l,
 E λ^k barλ^l
 = [binom(2h+k+l,h+k)]/[binom(2h,h)]
 = (N)_(k+l)/[(M)_k(M)_l].                                   (1)
Proof: writing z=e^(iφ), the phase density is proportional to (1−z)^h(1−z^−1)^h≥0. The numerator integral is the constant coefficient of (1−z)^(h+k)(1−z^−1)^(h+l); by Vandermonde convolution it is the displayed positive integer. Dividing by the unweighted coefficient and expanding factorials proves (1).

The unitary Haar Dirichlet(1,...,1) law has exact moment E∏ w_i^(α_i+β_i)=∏(α_i+β_i)!/(N)_(k+l) for multiindices with totals k,l. Independence with phase cancels the shared rising factorial exactly. Hence
 E [∏(λ w_i)^α_i (barλ w_i)^β_i]
       = ∏ (α_i+β_i)! /[(M)_k(M)_l].                         (2)
This uses the actual SAME rank-one Haar direction and phase; no independent rotations of the two branches.

For any formal variables x_i,y_i, the binomial series and (2) give the identity of analytic germs at the origin
 E (1+λ Σ_i w_i x_i)^(-M) (1+barλ Σ_i w_i y_i)^(-M)
                     = ∏_i (1+x_i+y_i)^(-1).                (3)
Indeed the coefficient of x^α y^β on the left equals (−1)^(k+l)∏binom(α_i+β_i,α_i), exactly the product expansion on the right. Absolute convergence holds in a sufficiently small polydisk since |λ|≤2 and Σw=1.

## 2. Arbitrary fixed positive powers via Beta interpolation

For 0<p<M, 0<q<M let B,C be independent Beta(p,M−p), Beta(q,M−q), with values in (0,1). The ordinary beta moment E B^k=(p)_k/(M)_k proves
 (1+s)^(-p)=E_B (1+B s)^(-M)
as analytic germ, with branches normalized at s=0. Apply this twice to (3). For any x_i,y_i initially near zero,
 E (1+λ Σ w_i x_i)^(-p)(1+barλ Σ w_i y_i)^(-q)
                 = E_{B,C} ∏ (1+B x_i+C y_i)^(-1).          (4)
Endpoint p=M or q=M uses a deterministic corresponding Beta value 1; p=0 or q=0 uses 0.

For the determinant application define P_U(z)=det(I−zU), q_i(z)=z a_i/(1−z a_i), with independent analytic partner \bar q_i(ζ)=ζ \bar a_i/(1−ζ\bar a_i). Exact determinant lemma:
 P_V(z)/P_U(z)=1+λ sum w_i q_i(z).                          (5)
For each |z|<1 and 0≤B≤1, the scaled version 1+B λ Σw q_i(z) has no zero: it is the determinant ratio for the contraction (I−Bλ vv*)U, because the spike eigenvalue 1−B+B exp(iφ) has modulus ≤1. Both numerator and denominator determinants of I−z times a contraction are nonzero. Its analytic logarithm on the disk is uniquely chosen zero at z=0. Similarly for the conjugate branch on |ζ|<1. For the RHS denominators with x_i=q_i(z), y_i=\bar q_i(ζ), Re x_i>−1/2 and Re y_i>−1/2, so Re(1+B x_i+C y_i)>0 even at B=C=1. On compact subdisks both strict real bounds and all determinant nonzero bounds are uniform at fixed N. Thus (4) by analytic continuation holds on the full product of disks, for the actual resolvents, not merely a formal expansion in the micro radial regime. Equivalently one can continue the denominator family along paths from zero. For p,q not integers the analytic power on the LHS uses precisely the above branch, and when ζ=bar z and p=q their product is the ordinary positive modulus power.

The same applies to a small complex perturbation x_i+t d_i, y_i+s e_i of either fixed resolvent list, since on the compact parameter sets w,B,C,φ all denominators have a positive nonzero margin at fixed |z|,|ζ|<1. This is sufficient for the derivatives used below. No interchange of a microscopic asymptotic limit with these derivatives is asserted.

## 3. Exact positive radial transform of one inverse determinant

Take p=q=1, ζ=bar z, r=|z|<1, B,C independent Beta(1,M−1). Put
 D_i=1+B q_i(z)+C overline(q_i(z)).
Then
 |1−z a_i|² D_i
  =A−(1−B)z a_i−(1−C)bar z bar a_i,
 A=1+(1−B−C)r².
Define the larger positive root
 K=(A+sqrt(A²−4(1−B)(1−C)r²))/2,
 z_B=(1−B)z/K, z_C=(1−C)z/K.
The discriminant is nonnegative (strictly positive for r<1): with u=1−B,v=1−C in [0,1],
 A−2r sqrt(uv)=(1−r²)+r²(u+v)−2r sqrt(uv)
 ≥(1−r)(1+r−2r sqrt(uv))>0.
Moreover K>r max(u,v) except the irrelevant both-zero case where K=1−r²>0 anyway. For instance the quadratic at r max(u,v) equals r max(u,v)(1−r)[r(u+v)−(1+r)]≤0 and is strictly negative when r>0 and max>0. Hence both shifted radii are strictly less than 1. Expanding yields exact factorization
              D_i=K (1−z_B a_i)(1−bar z_C bar a_i)/|1−z a_i|².
Combine (4),(5), noting the entire original numerator cancels at p=q=1:
 E_ref |P_V(z)|^(-2)= E_{B,C} K^(-N)/[P_U(z_B) overline(P_U(z_C))].    (6)
The integrand may be complex when B≠C, but the expectation is the actual positive inverse determinant moment. More significantly, after averaging the same uniform angular origin θ with z=r e^(iθ), neutrality gives the exact positive transform
 E_{ref,θ}|P_V(r e^(iθ))|^(-2)
    = E_{B,C} K^(-N) Σ_{m≥0}(r_B r_C)^m |h_m(U)|²,             (7)
where r_B=|z_B|, r_C=|z_C| and h_m(U)=Tr Sym^m U. To justify Fourier integration, for each fixed B,C the radii are inside the disk and reciprocal characteristic series absolutely converge. At fixed r<1, the factor denominators and K are uniformly away from zero over B,C∈[0,1], and the shifted radii have maximum <1 by compactness, so Fubini holds. After integration all coefficients are nonnegative, also allowing monotone summation. More generally (4) with p=q=M and B=C=1 gives the exact high-power identity
 E_ref |P_V(z)|^(-2M)=(1−r²)^(-N)|P_U(z)|^(-2(M−1)).
Indeed D_i=(1−r²)/|1−z a_i|². This last finite identity is not a bounded microscopic ratio diagnostic.

## 4. Exact ordinary positive one-ratio formula, no inverse Vandermonde

Let z,u be two complex points inside the unit disk, put x_i=q_i(z), d_i=q_i(u)−q_i(z), and denote X=Σw_i x_i, d=Σw_i d_i. Then
 P_V(u)/P_V(z)=[P_U(u)/P_U(z)] [1+ λ d/(1+λ X)].
Thus
 E_ref |P_V(u)/P_V(z)|²
 = |P_U(u)/P_U(z)|² [1+2 Re L + Q],                          (8)
where L=E λ d/(1+λ X), Q=E |λ d/(1+λ X)|². These terms have exact finite Beta derivative formulas below.

For formal independent lists x,y let F(B,C)=∏(1+B x_i+C y_i)^(-1). The derivative at p=0 of Beta(p,M−p) averaging is
 lim_(p↓0) [E_B F(B,0)−1]/p
  =∫_0^1 (1−B)^(M−1) [F(B,0)−1]/B dB.
Indeed the Beta normalization inverse divided by p tends to1, the integrand after subtracting its value at zero is O(B), and the rest converges by dominated convergence at fixed N and disk variables. Near B=1 use p small with M−p>1/2. Derive the mixed p,q→0 coefficient by subtracting both single-variable terms and adding the value at (0,0): the bracket F(B,C)−F(B,0)−F(0,C)+1 is O(BC) by its mixed derivative. Expanding (4) then gives
 E log(1+λ X)
 =−∫_0^1 (1−B)^(M−1) [F(B,0)−1]/B dB,
 E log(1+λ X) log(1+barλ Y)
 =∫_0^1∫_0^1 (1−B)^(M−1)(1−C)^(M−1)
       [F(B,C)−F(B,0)−F(0,C)+1]/(BC) dB dC.
Here Y uses the independent partner list y; all logs are the disk analytic branches. Mixed coefficient sign is positive because each derivative of a negative power contributes minus.

Now differentiate with respect to x_i+t d_i, y_i+s overline(d_i), and at the end take y_i=overline(x_i). The finite compact analytic margin at fixed N justifies differentiating inside integrals and expectation. With D_i(B,C)=1+B x_i+C overline(x_i),
 L = ∫_0^1 (1−B)^(M−1) F(B,0) Σ_i d_i/D_i(B,0) dB,          (9)
 Q = ∫_0^1∫_0^1 (1−B)^(M−1)(1−C)^(M−1) F(B,C)
       [ (Σ_i d_i/D_i)(Σ_i overline(d_i)/D_i) +
                                    Σ_i |d_i|²/D_i² ] dB dC. (10)
The two negative derivatives in the cross term yield the positive sum-of-products and the positive same-index correction. The cross integrand need not be real or nonnegative individually when B≠C. The exact expectation Q is nonnegative as originally defined.

Factor F(B,C) as in §3 (including C=0), so the prefactor in (8) satisfies
 |P_U(u)/P_U(z)|² F(B,C)
             = K^(-N) |P_U(u)|²/[P_U(z_B) overline(P_U(z_C))].
Consequently the finite reflected positive ratio requires only old neutral ratios at two adjusted radii and explicit rational resolvent sums. Each sum uses a rational function of the single old eigenvalue a_i and is equivalently a linear combination of derivatives/partial fractions of old determinant-ratio generating functions (when radii coincide use the analytic limit). This is an exact interface to native signed neutral trace/diagonal-compression techniques, including numerator differences d_i. The physically independent phase converges to π, so the common-origin finite-rank phase coupling transfers weak limit conclusions for bounded local functionals; (7) itself is unbounded and does not have such a transfer without UI.

## 5. Microscopic weights: what is and is not removed

At r=e^(−s/N), s>0 fixed, scale B=b/N, C=c/N. For fixed b,c, Beta(1,M−1) scaled variables converge to independent exponential rate 1/2 (density from (1−b/N)^(M−2)(M−1)/N). Put D=sqrt((2s+b+c)²−4bc). Direct expansion gives
 K=1−(b+c+2s−D)/(2N)+O(N^-2),
 r_B=e^(−(D+b−c)/(2N)+O(N^-2)),  r_C=e^(−(D+c−b)/(2N)+O(N^-2)),
 K^(-N)→exp((b+c+2s−D)/2).
Thus the effective common-origin old radial factor in (7) is e^(−Dm/N) to leading order for m proportional to N, with D≥2s. It moves to a deeper microscopic radius but DOES NOT move to a mesoscopic or sub-Heisenberg cutoff for typical finite b,c. This is only pointwise kernel convergence; the reciprocal determinant moments may not be uniformly integrable over beta tails or spectra, so the equalities above are finite and are not an asymptotic interchange.

In fact reflection cannot force any universal radial character asymptotic: for an exact uniform clock P_U(z)=1−c z^N, Σ_m r^(2m)|h_m|²=(1−r^(2N))^(-1), whereas Haar CUE common-origin expectation is (1−r²)^(-1). The finite conditional DPP adverse in the companion already proves that the clock's reflected weak law is not Sine. Positivity (7) implies that any old nonnegative radial character excess survives with a positive beta kernel at the corresponding scales; cancellations/estimates of actual old neutral ratios remain necessary.

For the native BGS actual fixed spectrum, the new physical positive diagonal arithmetic-compression results can be used inside (8)–(10) only after expanding their ACTUAL marked old ratios and checking the full remaining signed singleton scores. They determine positive collapsed-pair arithmetic factors, not the unmatched signed terms generated here. The Beta transform removes inverse finite Vandermonde conditioning and high-dimensional Haar weights, but does not turn the unknown signed root chronology into independence. No actual reflected output Sine₂, pair UI, J₂ or full universality is deduced here. The principal open evaluation is (8)–(10) (or the equivalent interval-average DPP minors) for the literal U_N, with uniform common-origin microscopic control.

## 6. All fixed mixed ratio orders: generalized Dirichlet and set-partition correction

The cancellation is not restricted to one pair of resolvents. Let X_j=Σ_i w_i x_{ij}, j=1,…,k, and Y_l=Σ_i w_i y_{il}, l=1,…,s, for any fixed lists. For positive exponents p_j with Σ p_j<M, take B=(B_1,…,B_k,B_0) with Dirichlet parameters (p_1,…,p_k,M−Σp), B_0=1−Σ B_j, and analogously independent C with exponents q_l and remainder M−Σq. The multivariate rising-factorial moment identity proves
 ∏_j (1+λ X_j)^(-p_j)=E_B (1+λ Σ_j B_j X_j)^(-M)
as an analytic germ: multinomial expansion on the right cancels (M)_{total} via Dirichlet moments and leaves precisely the product binomial series. Thus (3) gives
 E_ref ∏_j(1+λ X_j)^(-p_j) ∏_l(1+barλ Y_l)^(-q_l)
           =E_{B,C} ∏_i (1+Σ_j B_j x_{ij}+Σ_l C_l y_{il})^(-1).    (11)
The full product of disks analytic continuation is as in §2: the convex combination on each side satisfies Re(Σ_j B_j x_{ij})>−(Σ B_j)/2 and similarly C. The combined denominator has strictly positive real part even when both sums equal one. On the lhs, for the combined resolvent the quantity 1+λ Σ_j B_j X_j is nonzero: for each i put Z_i=Σ_j B_j (1+z_j a_i)/(1−z_j a_i)+B_0, so Re Z_i>0 and Σ w_i Z_i=Z has Re Z>0. Since Σ_j B_j q_i(z_j)=(Z_i−1)/2, the expression equals [(1+e^(iφ))+(1−e^(iφ))Z]/2. If e^(iφ)≠1, its zero would require Z=−(1+e^(iφ))/(1−e^(iφ)), purely imaginary, impossible. If phase equals identity the expression is one. This proves the analytic log branch for the multivariate Dirichlet intermediate transform. Both individual and combined expressions thus have a uniform fixed compact nonzero margin.

For products of ordinary determinant ratios, expand each reflected-to-old ratio as a sum of 1 and λ d_j/(1+λ X_j), where d_j=Σ_i w_i d_{ij} is the difference of relevant numerator and denominator resolvents. The conjugate branches have partner differences e_l=Σ_i w_i e_{il}. For any chosen nonempty subsets of analytic and conjugate branches let k,s denote their respective sizes (possibly one size zero). Define the two simplices Δ_k={B_j≥0,Σ B_j≤1}, Δ_s analogously, and
 D_i=1+Σ_j B_j x_{ij}+Σ_l C_l y_{il},   F=∏_i D_i^(-1).
Index the total k+s terms by α and let d_{α i} equal d_{ij} or e_{il} as appropriate. Then the exact selected product expectation is
 E_ref ∏_(j=1)^k [λ d_j/(1+λ X_j)] ∏_(l=1)^s [barλ e_l/(1+barλ Y_l)]
 =∫_{Δ_k×Δ_s} (1−Σ B)^(M−1)(1−Σ C)^(M−1) F
       × Σ_(partitions π of {1,…,k+s}) ∏_(blocks R∈π)
            [(|R|−1)! Σ_i (∏_(α∈R)d_{α i})/D_i^|R|] dB dC.       (12)
For empty side interpret its integral as scalar one; the completely empty subset contributes one. Summing (12) over all subsets and restoring the old prefactor gives every fixed mixed product of ordinary ratios, including all fixed products of their squared moduli. No file of eigenangle gap cardinal functions is needed.

Here is a precise derivation of the mixed derivative at zero exponents, including the boundary singularities. For k+s>0 subtract from F its value with every subset of marked coordinates switched to zero using inclusion-exclusion, so the resulting finite difference vanishes whenever any B_j or C_l is zero. Its absolute value is bounded by a fixed constant times ∏ B_j ∏ C_l on the compact simplices, by repeated fundamental theorem of calculus and the fixed nonzero denominator margin. Divide the joint Dirichlet normalization by ∏ p_j ∏ q_l; it tends to1 as all exponents go to 0 independently, since each Γ(p)~1/p and the remainder Gamma ratios tend to one. Dominated convergence therefore yields the integral with weight (1−Σ B)^(M−1)(1−Σ C)^(M−1) divided by ∏ B_j ∏ C_l. On the LHS subtracting correspondingly absent exponential factors is the product ∏[(1+λX_j)^(-p_j)−1]∏[(1+barλ Y_l)^(-q_l)−1], whose normalized limit is (−1)^(k+s) times the product of analytic logs. Differentiate once each in the list x_{ij}+t_j d_{ij}, y_{il}+s_l e_{il}. All finite-difference terms omitting any coordinate disappear after this derivative. The products ∏B_j∏C_l cancel the Dirichlet boundary denominators. Finally differentiate F=exp(log F) by the ordinary set-partition form of the product/chain rule: the derivative indexed by R of log F is (−1)^|R| (|R|−1)! times the indicated sum with the B/C factors reinstated. These signs cancel the log product sign. This proves (12) and explains the same-index partition terms. All operations are finite at fixed N and disk variables; no uniform microscopic differentiation is presumed.

Finally F itself is an old product characteristic ratio at a finite list of adjusted roots. With x_{ij}=z_j a_i/(1−z_j a_i), y_{il}=ζ_l \bar a_i/(1−ζ_l \bar a_i), form the Laurent numerator
 R(a)= [∏_j(1−z_j a) ∏_l(1−ζ_l/a)] [1+Σ_j B_j z_j a/(1−z_j a)+Σ_l C_l ζ_l/a/(1−ζ_l/a)].
On the unit circle all denominator factors are nonzero and of winding number zero, while the combined bracket has positive real part. Thus R(a) has no unit-circle zeros and winding number zero. The polynomial a^s R(a) has exactly s roots inside the unit disk by the argument principle, counting zeros at zero. Its degree is at most k+s. Factor its nonzero interior roots as (1−ζtilde/a), exterior roots as (1−ztilde a) after dividing by a^s; fill missing degrees with zero radii. All adjusted radii have modulus strictly less than one. This yields
 R(a)=K ∏_(α=1)^k (1−ztilde_α a) ∏_(β=1)^s (1−ζtilde_β/a),
 K≠0, with zeros allowed among adjusted radii. Consequently the F in (12) is K^(−N) times the ratio of original to adjusted reciprocal characteristic factors. The extra set-partition sums are explicit finite sums of rational single-eigenvalue functions, allowing scalar trace expansions or derivatives of those adjusted factors. This is an exact all-fixed-order algebraic interface for native signed diagonal/compression work. The universal phase/moment cancellation does not delete the unmatched physical signed orbit sums; their Heisenberg-time estimates remain necessary. Nor does this formula automatically evaluate arbitrary deterministic spectra or confer UI.

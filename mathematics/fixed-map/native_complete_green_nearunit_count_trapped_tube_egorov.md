# Complete native Green compression: near-unit spectral count and Heisenberg trace bound from a two-sided physical trapped tube

**Registry:** BGS-TRACE-1274.

**Theorem.** Let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) be the actual fixed four-endpoint map, and \(P_G\) its actual hard total-residue Green aperture (any fixed small physical radius \(C_G\tau\), e.g. \(240\le C_G\le10^6\)). Let \(D_N=P_G Q_N P_G\) on its full retained Hilbert space. Put \(\lambda=3+2\sqrt2\), fix \(\delta_*=10^{-25}\), \(\Lambda=\lambda+\delta_*\), \(\beta_- =\log(\lambda-\delta_*)/\log\lambda\), \(\beta_+=\log\lambda/\log\Lambda\). For every fixed \(0<a<1,\ 0<\kappa<1\) and all sufficiently large N, the number of eigenvalues of **the whole** \(D_N\) in \(\{|z|\ge1-N^{-a}\}\), counted algebraically (with Jordan multiplicities), is at most
\[
                    C_{a,\kappa} N^{4-(1-\kappa)\beta_-\beta_+}.       \tag{1}
\]
Consequently throughout every fixed band \(m\asymp N\), the complete monitored signed trace satisfies
\[
                     |\operatorname{Tr}D_N^m|
                     \le C_{a,\kappa} N^{4-(1-\kappa)\beta_-\beta_+}
                               +N^4 e^{-c N^{1-a}} .         \tag{2}
\]
Here the exponents \(\beta_-,\beta_+\) are >\(1-10^{-24}\) at the literal fixed pin. Thus the global spectral and trace exponent is arbitrarily close to 3 subject only to the displayed tiny actual metric margins and arbitrary positive κ; in particular a rigorous bound by \(C N^{3.001}\) follows by choosing κ sufficiently small. This is a global Green spectral count, not a selected-history deletion or a bound requiring normality of D. It remains far above an order-one monitored moment or the unmonitored BGS normalization. No estimate is claimed here for the full uncompressed unitary trace.

## 1. Explicit two-sided long-time Egorov and Gaussian anti-Wick comparison

Use the standard reflected positive symplectic coordinates in the four torus factors as in the audited native_full_diagonal_monitored_pressure_contraction §1. The actual finite Q_N is exactly the perturbed integral metaplectic quantization in dimension d=4 with \(h=(2\pi N)^{-1}\), fixed Hamiltonian kick of the sum of four independent signed reflected Hamiltonian symbols and exact linear cat factor. In the physical endpoint convention its graph is G^×4, and the reflection in the conjugate endpoints affects no norms or distances. Use one fixed physical state orientation throughout. The literal derivative estimates of physical_homoclinic_weights.md §2 give C³ near-bare error at most \(10^{30}\tau=10^{-50}\) in the bare eigenframe for both G and G^-1 (the proof uses the exact analytic characteristic ODE and fixed coordinate factors). In the adapted physical norm, the bare derivative and its inverse have norm λ. Allowing the fixed frame equivalence constants, the uniform derivative norms in that same norm are ≤\(\Lambda=\lambda+10^{-25}\) in both signed directions; this is a deliberately broad bound. The fourfold product gives the same bound in its product max norm. On all fixed higher derivatives of G and its inverse we use their finite smooth bounds, not near-linear estimates at arbitrary order.

For each fixed k≥1, the repeated chain rule gives \(\|D^k G^{\pm j}\|\le C_k\Lambda^{kj}\) for j≥0: for k=1 use the derivative norm product. For k≥2 the term containing the order-k derivative of the inner iterate has coefficient norm ≤Λ, while all other terms contain products of lower derivatives of total order k and are bounded inductively by \(C'_k\Lambda^{kj}\). Iteration of the scalar recurrence gives the desired bound since Λ^k>Λ. Fixed finite-dimensional derivative norm equivalence does not produce any per-step factors, as all tensor multilinear norms in this recurrence are taken in the fixed adapted norm. The same estimate for a fixed smooth symbol composed with any signed j-step map follows by the chain rule.

Set
\[
       L_N=\left\lfloor\frac{(1-\kappa)\log N}{2\log\Lambda}\right\rfloor,
       \qquad \nu=(1-\kappa)/2<1/2 .
\]
For any fixed smooth real physical symbol b, the family \(b_j=b\circ G^{j,\times4}\), |j|≤L_N, satisfies the uniform derivative bounds \(\|\partial^k b_j\|_\infty\le C_k h^{-\nu k}\) in the standard positive reflected coordinates; these are the ordinary compact torus exotic symbol bounds \(S_\nu^0\). Intermediate compositions with the single fixed kick flow over its bounded time interval obey the same bounds by the ordinary chain rule and uniform fixed-time derivatives. Thus one can prove the needed long-time Egorov directly as follows (and consistently with Nonnenmacher, *Entropy of chaotic eigenstates*, arXiv:1004.4964v1, §5.2 Prop. 5.3). In that source §5.1 Prop. 5.2 and the surrounding symbol estimate, the exact finite torus quantization satisfies the plane operator norm upper comparison, hence any bounded \(S_\nu^0\) symbol family has uniformly bounded operator norm for ν<1/2. The latter is the usual exotic Calderón–Vaillancourt bound; it applies to periodic symbols on the actual torus comb without an alias loss. We use only this fixed symbol-class mapping assertion and the exact finite Weyl product, not the long-time theorem as an unexplained black box.

The kick generator symbol is a fixed finite Fourier sum, hence its Weyl commutator with the Weyl quantization of an arbitrary present b_j is exactly the sum of fixed Fourier harmonics times differences of b_j shifted by O(h) in the conjugate physical coordinates; this is the Weyl harmonic product law, equally valid after exact finite torus restriction. Divide by h and subtract the first-order Taylor term. The odd third-order Taylor remainder and its derivatives have bounds \(C_k h^{2-3\nu}h^{-\nu k}\), because the finite generator modes are fixed and each third derivative of b_j has size O(h^{-3ν}). Thus the operator commutator error is \(O(h^{2-3\nu})\) by the stated fixed \(S_\nu^0\) norm calculus applied to the normalized remainder. Fixed-time Duhamel through the true Hamiltonian kick gives this same one-step Egorov operator error. The fixed exact bare metaplectic map contributes zero error; for inverse steps apply the same estimate or the unitary conjugate of the forward estimate with the pulled-back symbol. Summing the |j| one-step errors by exact unitarity proves
\[
    \sup_{|j|\le L_N}\|Q_N^{-j}\operatorname{Op}_N(b)Q_N^j
                          -\operatorname{Op}_N(b_j)\|
                     \le C L_N h^{2-3\nu}=o(1/L_N).         \tag{3}
\]
All four copies are included in the fixed finite generator and symbol dimension. In particular this estimate is valid up to the stated half-Ehrenfest fraction, not merely a much smaller logarithmic constant based on many absolute Fourier derivatives.

We also need the coherent positive expectation of these evolving symbols. We verify a uniform anti-Wick versus Weyl estimate for bounded \(S_\nu^0\) families. Use the exact grid coherent frame of the periodized normalized scalar Gaussian \(g_N(x)=c_N\sum_m e^{-\pi(x+mN)^2/N}\) in each factor (reflected negative legs make no difference). For ordinary centered Weyl midpoint phase and |q|,|p|≤N/4,
\[
         \langle g_N,W_{q,p}g_N\rangle
              =e^{-\pi(q²+p²)/(2N)}+O(e^{-cN}).               \tag{4}
\]
Indeed expand the two periodized Gaussians and unfold one sum to a full integer X, with remaining displacement d=q+mN. Completing the square as in native_tensor_macro_trapped_coherent_strip_avoidance gives Gaussian factor \(e^{-\pi d²/(2N)}\), followed by Poisson summation of \(e^{-2\pi(X-d/2)^2/N} e(pX/N)\). Its zero dual image is \(\sqrt{N/2}e^{-\pi p²/(2N)}\) times exactly the exponential center phase canceled by the midpoint convention when m=0. All nonzero original or dual images are O(e^{-cN}) after normalization, uniformly for both centered magnitudes ≤N/4, by the explicit Gaussian sums. At (q,p)=0 the same expansion normalizes the leading scalar to 1+O(e^{-cN}), proving (4). For larger indices use simply the overlap norm ≤1. Different fixed harmonic sign/rotation conventions give the same real Gaussian on the small centered range.

By exact finite Weyl covariance and the frame sum, the anti-Wick quantization of a single physical Fourier character equals its exact Weyl harmonic multiplied by the corresponding centered window overlap (or its conjugate). This follows from conjugation covariance of the character under the full grid translation group, and the normalized trace against the Weyl harmonic; the finite Weyl basis has each such character with multiplicity one. Tensoring gives the same formula in eight torus phase dimensions. Absolute Fourier convergence permits applying this identity term by term even for N-dependent smooth symbols, including their possible aliases. For a bounded \(S_\nu^0\) symbol family a_h, the sum of absolute ordinary Fourier coefficients with |k|_∞>N/4 is \(O_A(h^A)\) for arbitrary fixed A: integrate by parts to order M, obtaining \(C_M h^{-\nu M}\sum_{|k|>N/4}|k|^{-M}\le C_M h^{(1-\nu)M-8}\), then choose M. The total absolute coefficient sum is at most polynomial in h^-1 by a fixed such estimate. Consequently (4) yields in operator norm
\[
          \operatorname{AW}_N(a_h)
             =\operatorname{Op}_N(e^{(h/4)\Delta} a_h)+O_A(h^A).
\]
Indeed the standard torus heat multiplier is \(e^{-4\pi²(h/4)|k|²}=e^{-\pi|k|²/(2N)}\); the small-index multiplier difference is exponentially small and the large-index coefficient sum negligible, even if actual finite Weyl indices alias. This proof uses only exact finite grid frame and ordinary Poisson summation. The heat semigroup has uniform C^k norm contraction and commutes with derivatives. Its difference from identity on a_h, using \(e^{(h/4)\Delta}a_h-a_h=\int_0^{h/4}e^{t\Delta}\Delta a_hdt\), has derivative bounds \(C_k h^{1-2\nu}h^{-\nu k}\). The same fixed exotic operator bound yields
\[
                    \|\operatorname{AW}_N(a_h)
                          -\operatorname{Op}_N(a_h)\|
                                         = O(h^{1-2\nu}).   \tag{5}
\]
This is uniform up to the actual half-Ehrenfest symbol scale; it avoids an inappropriate absolute Fourier-weight moment estimate that would lose dimension powers in ν. In particular the comparison (5) is valid simultaneously for all b_j above, with an error o(1/L_N).

## 2. Near-unit eigenvalues in a possibly highly nonnormal compression

Set \(\epsilon_N=N^{-a}\). On the full Green subspace let E be the orthogonal projection onto its (not necessarily reducing) generalized invariant spectral subspace for all eigenvalues of D_N of modulus ≥1−ε_N. Here E is defined by taking the span of generalized eigenspaces in finite dimension, then its orthogonal range projection; it is not assumed to be a normal spectral projector or to commute with D_N. Write M=rank E. Its invariant D_E=E D_N E|_E has an orthonormal Schur triangular form, with all its algebraic eigenvalues in this band. Thus
\[
     \|E Q_N E\|_{\rm HS}²=\|D_E\|_{\rm HS}²
                         \ge(1-\epsilon_N)^2 M .
\]
The displayed equality uses E≤P_G and the exact compression; unitarity of Q_N gives
\[
     \|(I-E)Q_N^{\pm1}E\|_{\rm HS}²
        =M-\|E Q_N^{\pm1}E\|_{\rm HS}²
        \le2\epsilon_N M .                                 \tag{6}
\]
The minus sign is legitimate even without backwards invariance: its compressed matrix is exactly the adjoint of E Q_N E, so the HS norms agree. All HS norms here are ordinary finite matrix norms, with no implicit normalization by dimension.

An exact induction (or insert E+(I−E) after one evolution) then gives
\(\|(I-E)Q_N^jE\|_{\rm HS}\le|j|\sqrt{2\epsilon_NM}\) for any signed j: the previous off-subspace term is multiplied by a contraction and the new term is at most the one-step bound (6) times \(\|E Q_N^{j-1}E\|\le1\); for negative j use Q_N^-1. Since E≤P_G, the same upper bound holds with I−P_G in place of I−E. Let b be a fixed smooth nonnegative total physical chord loss ≤1, zero on the actual Green aperture and equal to one outside a slightly wider but still sufficiently small fixed radius δ₀ (choose δ₀ e.g. a small multiple of 1/100 in adapted physical norm, with enough margin for no-wrap below). Its exact total-residue diagonal multiplier b_N satisfies \(0\le b_N\le I-P_G\). Therefore
\[
       \operatorname{Tr}(E Q_N^{-j}b_N Q_N^j E)
                                  \le 2j²\epsilon_N M .    \tag{7}
\]
This is the strong averaged free-loss statement over an orthonormal basis of the entire near-unit invariant subspace, including all Jordan chains. No diagonalization or eigenvector orthogonality of D_N is needed.

## 3. Positive Husimi mass in the two-sided classical tube

For the actual fourfold discrete coherent frame define the positive mass
\[
               h_E(Z)=N^{-4}\langle\Gamma_Z,E\Gamma_Z\rangle,
                    \quad 0\le h_E(Z)\le N^{-4},
                    \quad\sum_{Z\in G_N^8} h_E(Z)=M .
\]
Here G_N denotes the one-dimensional N-grid in each physical coordinate, and the normalized fourfold coherent frame resolution is \(N^{-4}\sum|\Gamma_Z\rangle\langle\Gamma_Z|=I\). For b_j as in §1 its Husimi sum is exactly \(\operatorname{Tr}(E\operatorname{AW}_N(b_j))\). Equations (3),(5),(7) bound it by
\[
       \sum_Z h_E(Z)b_j(Z)
       \le \left[2j²\epsilon_N+C L_N h^{2-3\nu}
                                     +C h^{1-2\nu}\right]M .
\]
Sum over all |j|≤L_N. As ε_N=N^-a and ν<1/2, the sum is o(M). If a sampled Z leaves the physical total radius δ₀ at any of these dates, its loss sum is at least one by the choice of b. Positivity therefore implies at least (1−o(1))M Husimi mass on the actual two-sided trapped tube
\[
     \mathcal T_N=\{Z:\operatorname{dist}_*(\Sigma G^{j,\times4}Z,0)
                                      \le\delta_0\text{ for every }|j|\le L_N\}.
                                                               \tag{8}
\]
Open/closed boundary choices are harmless by the smooth cutoff with margin; use a closed wider tube for this upper count. No assumptions on semiclassical eigenstate limits or Haar distribution of those states are made. This is an actual trace of the positive mixed-state density E.

## 4. Forward and inverse structural Hölder estimates and tube count

The exact structural conjugacy \(\chi\) between the bare S and physical G is uniformly near the identity with sup adapted displacement <26τ as in the existing trapped relation proof. The inverse has the same bound. We give both Hölder exponents explicitly, using only this and the literal derivative margins. As in §7 of native_nonstationary_free_collective_trapped_gate.md (where the deliberately weaker margin .01 was sufficient), for physical points at adapted torus distance d, both actual iterates up to T=\lfloor\log(d_0/d)/\log\Lambda\rfloor, d₀=1/100, stay within d₀. Their bare inverse-conjugacy images then stay within 2d₀ by near identity. Choosing the short bare difference lifts, the consecutive lifts obey the exact linear bare recursion because any integer discrepancy has norm <(λ+1)2d₀<1/\sqrt2. Resolve its expanding and contracting directions at ±T to conclude original bare distance ≤Cλ^{-T}≤C d^{\beta_+}. Thus χ^-1 is Hölder exponent \(\beta_+=\log\lambda/\log\Lambda\).

For χ itself, take bare points of distance d, and \(T=\lfloor\log(d_0/d)/\log\lambda\rfloor\). Their actual conjugacy images stay within 2d₀ for all |j|≤T by the same near-identity estimate. Short physical differences satisfy
\(v_{j+1}=S v_j+e_j\), \(\|e_j\|_*\le C\delta_{\rm map}\|v_j\|_*\), where \(\delta_{\rm map}=10^{-50}\) is the true C¹ perturbation in the adapted frame (fixed frame constants harmless). This exact recurrence has no integer discrepancy by the same no-wrap radius. Write stable and unstable projected recurrences and solve from the respective negative and positive endpoints. They give
\[
 \|v_j\|_*\le C[\lambda^{-(j+T)}\|v_{-T}\|_*+
            \lambda^{-(T-j)}\|v_T\|_*]
             + C\delta_{\rm map}\sum_{k=-T}^{T-1}\lambda^{-|j-k|}\|v_k\|_* .
\]
The Green kernel here follows directly from the one-dimensional geometric recurrence in each bare eigendirection; any shift by one in the exponent is absorbed by the fixed factor λ. Put \(\mu=\lambda-\delta_*\), \(W_j=\mu^{T-|j|}\). The ratio \(W_j/W_k\le\mu^{|j-k|}\), and the boundary terms have weighted norm O(d₀). Thus \(M_v=\max_j W_j\|v_j\|_*\) satisfies
\[
             M_v\le C d_0+C'\delta_{\rm map}(1-\mu/\lambda)^{-1} M_v .
\]
The coefficient is <1/2 by the explicit huge margin \(\delta_{\rm map}/\delta_*=10^{-25}\) (all bare projectors have bounded adapted norm, the geometric sum two sides and λ factors can be bounded by 100). Absorb and obtain \(\|v_0\|_*\le C d_0\mu^{-T}\le C d^{\beta_-}\), \(\beta_-=\log\mu/\log\lambda\). Enlarge constants for d outside the small neighborhood, giving global Hölder estimates in these fixed torus metrics. The exponents both exceed 1−10^-24 by elementary logarithm bounds. Equivalent fixed standard/reflected torus metrics preserve those exponents.

Take any Z∈\(\mathcal T_N\). In the bare conjugacy inverse coordinates y_i=χ^-1 z_i, the bare signed total \(\Sigma y\) stays within δ₀+104τ of zero at all signed dates |j|≤L_N, by near identity. Choose δ₀ so the exact same no-wrap condition holds for these totals. They then obey the exact real recursion S under the bare dynamics, and resolving stable/unstable with the ±L_N endpoints gives
\[
               \operatorname{dist}_*(y_1-y_2+y_3-y_4,0)
                                                  \le C\lambda^{-L_N}.
\]
For each choice of the first three **sampled physical** grid coordinates z1,z2,z3, the fourth bare preimage y4 therefore lies in the bare torus ball of radius Cλ^-L_N about a specific center y1−y2+y3. Under the forward Hölder estimate for χ, the actual fourth physical coordinate lies in a ball of radius at most \(C\lambda^{-\beta_- L_N}\). The number of physical 2D grid points in such a ball at arbitrary center is at most \(C(N\lambda^{-\beta_- L_N}+1)^2\), by covering it with a coordinate square. There are exactly N^6 possibilities for the other three physical torus points. Consequently
\[
         \#(\mathcal T_N\cap G_N^8)
               \le C N^6(N\lambda^{-\beta_- L_N}+1)^2 .
\]
Using the pointwise Husimi cap \(h_E(Z)\le N^{-4}\) in (8) now gives
\[
     (1-o(1))M\le C N^2(N\lambda^{-\beta_- L_N}+1)^2
           \le C' N^{4-(1-\kappa)\beta_-\beta_+} .
\]
Here the term N² is smaller than the first exponent (≥3); the definition of L_N and β_+ converts the leading factor exactly. This proves the full Green near-unit spectral count (1).

Finally the trace of a finite matrix power, normal or not, equals the sum of the corresponding eigenvalue powers with algebraic multiplicities. Those inside |z|≥1−ε contribute at most M in modulus because D_N contracts; all others, at most N^4 in count, contribute \(\le N^4 (1-\epsilon_N)^m\le N^4 e^{-c N^{1-a}}\) on any prescribed Heisenberg band. This proves (2). The proof's actual full-compression input is the global positive free-loss trace for its near-unit Schur subspace and the two-sided geometric tube, not a presumption that the spectrum is diagonalizable or that those states sample a Haar law. The distinct selected gate/pressure arguments may help refine this count further; (1) alone does not evaluate the full Green trace, much less the literal unmonitored canonical BGS statistic.

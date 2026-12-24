# Physical ordinary-coordinate and coherent-aperture uncertainty for the actual nonlinear quantum map

**Registry:** BGS-TRACE-1251.

## Part I: Ordinary-stroboscopic fractal uncertainty for the literal nonlinear quantum map

**Theorem.** Let U_N = exp(i τ N A_N) M_N be the exact physical zero-boundary propagator at τ=10^-80, N any sufficiently large odd integer, with the exact raw metaplectic and ordinary finite-Weyl symbol of FM-001. For fixed ν>0 and any two sets X_N,Y_N⊂Z/N whose normalized coordinates in R/Z are ν-porous in the ordinary real metric on scales 1/N to 1 (every real interval of these lengths contains a subinterval of length at least ν times its length disjoint from the set), there exist C,β>0 independent of N,X_N,Y_N such that
    ||1_Y U_N 1_X|| ≤ C N^-β.                                   (1)
This is at the **physical integer-time ordinary coordinate basis, with the actual entire nonlinear K_N retained**, not the previously proved transported-output p-adic crossed theorem. It handles Archimedean porosity; arbitrary p-adic porosity alone need not imply it. A typical explicit large mask is the set of normalized base-41 words with every digit in {1,...,40}, cardinality 40^n at N=41^n. The analogous exclusion can be made independently among the two physical position labels in Ad U_N. Arbitrary time-dependent such input/output masks at all physical steps, including fixed finite unions of rectangular events, then obey the existing signed marked-polynomial deletion theorem with ε=CN^-β. It remains a specified large-rank history sector, not a covering of the complement or a solution of BGS.

### 1. External analytic input and exact grid sampling lemma

Use S. Dyatlov, *An introduction to fractal uncertainty principle*, arXiv:1903.02599v2, §2.5 Theorem 2.19 and equations (2.13),(2.14),(2.17), printed pp.9–10 (https://arxiv.org/pdf/1903.02599v2#page=10). Its stated general-phase porous FUP is: for fixed smooth real phase Φ(x,y) with ∂_x∂_y Φ≠0 on an open neighborhood of a fixed compactly supported smooth amplitude b, the operator
    B_h f(x)=(2πh)^-1/2 ∫ e^{iΦ(x,y)/h} b(x,y) f(y) dy
satisfies ||1_Y B_h 1_X||≤C h^β for sets X,Y⊂R uniformly ν-porous on scales h to1 (β>0). The regular-set version is Bourgain–Dyatlov 2018 Prop.4.3; Dyatlov's §2.5 gives the reduction of the general-phase bound and explicitly states the porous version. We need only some fixed positive β with constants allowed to depend on our finitely many phases and amplitudes. If porosity is instead at scales C_0 h to1 with C_0 fixed, replace semiclassical parameter by C_0 h and phase by C_0 Φ; normalization changes only a constant.

Here is a direct grid-sampling bridge, with no operator approximation at mesh scale. Consider local grid points x_i=i/N and y_j=j/N in finite compact lift charts, h=1/N, and a matrix
    D_{ij}=h^{1/2} a_h(x_i,y_j)e^{iΦ(x_i,y_j)/h},
where a_h are supported in a fixed compact subchart and have uniformly bounded C^k seminorms for all fixed k. Enlarge this subchart slightly inside the nondegenerate phase region; take fixed smooth amplitude b identically one on that enlargement. Let σ be a nonnegative C∞ bump of L² norm one, supported |u|≤a with a<1/4 fixed sufficiently small. Map grid vectors isometrically to L² by disjoint bumps h^-1/2 σ((x−x_i)/h), and do the same on input. Compression of continuous B_h by these isometries has entry (2π)^-1/2 h^{1/2} e^{iΦ(x_i,y_j)/h} w_h(x_i,y_j) on the compact subchart, where
    w_h(x,y)=∫∫ σ(u)σ(v) exp(i[Φ(x+hu,y+hv)−Φ(x,y)]/h) du dv .
Choose a sufficiently small from the fixed sup of |DΦ| so the phase in the exponential lies in |θ|<π/3 there. Then Re w_h≥(∫σ)²/2. All fixed derivatives of w_h are uniformly bounded by the integral formula for the smooth difference quotient. Thus the smooth compactly supported quotient a_h/w_h (extended by zero in a slightly larger rectangle after its support) has an absolutely summable double Fourier series on a fixed larger period rectangle, with coefficient ℓ¹ norm bounded uniformly by finitely many C^k seminorms. Each Fourier factor multiplies input and output grid vectors by diagonal unitaries. The desired matrix D is consequently a uniformly ℓ¹-weighted sum of diagonal-unitary sandwiches of the compressed B_h. This identity is exact, including off the support of a_h where the quotient vanishes.

The bump isometries restricted to X_N,Y_N have supports in the order-h real neighborhoods of the lifted grid masks. If the original masks are ν-porous on scales h to1, their a h neighborhoods are ν/2-porous on scales C_0h to1 with C_0 fixed (retain the middle half of each original hole and choose C_0≥4a/ν). Finite local lift restrictions and translations preserve porosity as subsets of the periodic lift. Apply continuous general FUP and the ℓ¹ decomposition to obtain the same power bound for D restricted to the grids. No phase linearization error divided by h, no loss in grid dimension, and no dependence on the number of grid sites in a mask occurs.

### 2. Exact toral raw kernel as finitely many local initial WKB columns

For odd N write 8^{-1} modulo N as (1+k_N N)/8 with k_N∈{0,...,7}. For any integer lifts x,y of grid indices, the literal raw bare kernel is exactly
    (M_N)_{xy}=N^-1/2 e[-(3x²−2xy+3y²)/(8N)]
                        e[-k_N(3x²−2xy+3y²)/8],
where e(t)=exp(2πit). For each y residue b modulo8 and k_N the second factor is periodic in x modulo8, and has an exact finite Fourier series ∑_{ℓ=0}^7 c_{ℓ,b,k_N} e(ℓ x/8) with coefficients bounded by one. Use a fixed smooth finite partition of unity of the q=x/N and r=y/N coordinate circles into compact subintervals of open real lift charts, each of length less than1/2 and at distance >c_chart from their chart boundaries. Coefficients in y include the indicator of the chosen local integer lift y mod8, which is merely a right diagonal projection of norm one. On any pair chart, the resulting exact matrix terms are columns
    N^-1/2 α(q) β(r) exp(i Φ_ℓ(q,r)/h),
    Φ_ℓ(q,r)=2π[−(3q²−2qr+3r²)/8+ℓ q/8].
Here α,β are fixed smooth local cutoffs and h=1/N. The phases have exact mixed derivative ∂_q∂_r Φ_ℓ=π/2. Integer lifts differing by multiples of N give the same original raw kernel; the finite chart decomposition is purely a representation, not a changed Weyl boundary convention. There are only finitely many chart/residue/ℓ choices, uniformly in N.

### 3. Actual fixed nonlinear kick propagates each chart to a nondegenerate mixed phase

In the ordinary Weyl convention, the literal A_N is the finite Fourier quantization of the real trigonometric g in FM-001, with shifts a=0,±1 and coefficients writing g(q,p)=∑_{k,a}g_{k,a} e(kq+ap). Its exact action on a periodic sampled local WKB function is
    A_N(e^{iS(q,r)/h} a(q,r))
      =e^{iS/h} ∑_{k,a} g_{k,a} e(k(q+ha/2))
                    exp(i[S(q+ha,r)−S(q,r)]/h) a(q+ha,r).
Interpret local lifts in the chart, extending by zero where the compact amplitude vanishes; finite shifts are entirely within an enlarged chart for large N and the exact periodic matrix is used. This equation follows directly from W_N(a,k)f(x)=e_N(k(x+a/2))f(x+a), with the ordinary **real** midpoint (not modular division by two) as in FM-001.

For ∂_t u=(i/h)A_N u the eikonal equation is the real Hamilton–Jacobi equation ∂_t S = g(q,∂_qS/(2π)), starting from Φ_ℓ. Its graph p=∂_qS/(2π) flows under the Hamiltonian −g/(2π) in (q,p). The initial graph is p_0(q,r)=−3q/4+r/4+ℓ/8. FM-001 gives the fixed derivative bounds ||X_g||∞≤400, ||DX_g||∞≤3000. Thus for |t|≤τ=10^-80 the time-t lifted flow moves positions by ≤400τ/(2π) and its derivative differs from identity by ≤e^{3000τ/(2π)}−1. On this interval the position projection of the flowed graph, as a function of q_0 at fixed r, has derivative within 2(e^{3000τ/(2π)}−1) of 1. It is a global diffeomorphism on the real lift (bounded displacement, derivative positive), and its inverse is smooth in (t,q,r). So the Hamilton–Jacobi solution exists globally over that lift for this time. One can obtain its real phase by the standard action integral along the graph characteristic; differentiating verifies the eikonal equation and the initial condition. The support region of the amplitude stays in the enlarged chart chosen in §2 (choose charts with fixed margin, e.g. 0.01, overwhelmingly larger than this displacement).

At t=0, ∂_r p_0|_q=1/4. If the derivative of the lifted phase-space flow is written as [[A,B],[C,D]], then along the initial graph at fixed final q, ∂_r p_t=(1/4)det(Dφ_t)/(A−3B/4)=1/[4(A−3B/4)] by the chain rule and area preservation. This is uniformly positive and close to1/4 since the derivative matrix is close to I. Consequently for each propagated phase S_t,
    |∂_q∂_r S_t| ≥ π/4
on every relevant chart (indeed globally). The original nonlinear kick has not been replaced by a diagonal or scalar phase. Bounds on all fixed higher derivatives over compact parameters follow from the smooth finite-time characteristic flow; constants may depend on τ, not N.

For completeness one obtains the full finite-grid WKB approximation directly, without a continuum-limit replacement. Insert the ansatz N^-1/2 e^{iS_t/h} ∑_{j=0}^{J} h^j a_j(t,q,r) into ∂_t u=(i/h)A_N u. Expand the displayed exact shifted kernel by the ordinary Taylor formula through order J+1, with uniform remainder in all chart parameters; the leading h^-1 terms cancel by the eikonal equation. At each successive order, solve the first-order linear transport equation along the same position characteristic, with smooth bounded coefficients and source involving only previously determined amplitudes and their derivatives. The first amplitude has initial data α(q)β(r); higher amplitudes have zero initial data. The coefficient of ∂_q a at first subleading order is ∑ i a g_{k,a} e(kq+ap)=g_p/(2π), hence the transport equation has velocity −g_p/(2π), as required by the eikonal graph. All remaining coefficients are smooth; the source is supported where the lower amplitudes and derivatives are supported, so every amplitude remains compactly supported on the characteristic image of the original q cutoff and retains the r cutoff. By induction along this fixed real-time flow every fixed C^k seminorm is uniformly bounded on the common compact lift charts for all j≤J.

The per-entry residual after truncating at J is O(N^-1/2 h^J) (one may expand one extra order harmlessly). Its column ℓ² norm is O(h^J), uniformly in each input gridpoint and residue. Exact unitarity of exp(i t A_N/h) and Duhamel yield O(h^J) column errors at t=τ. Frobenius over the N columns gives operator error O(h^{J−1/2}), which can be made arbitrarily small in powers by choosing J. The chart/residue sum is finite, and the right projections by y mod8 simply pass through left kick propagation. Consequently the literal U_N itself is a finite sum of matrices of the grid type in §1, with the propagated nondegenerate smooth phases S_τ and amplitudes including finite asymptotics, plus a negligible operator remainder. Constants are uniform over N odd since k_N and the residue branches range over finitely many possibilities.

Applying §1 to each term proves (1). If desired an explicit finite interval partition ensures the b=1 subchart in §1 lies inside a slightly larger mixed-phase chart throughout the finite time; ∂_q∂_r S bound already holds globally on the lift.

### 4. Large actual masks and signed prescribed-history implications

For N=41^n, the example X with all base-41 digits in {1,...,40} is ν-porous in the real normalized coordinate at scales h to1 for some absolute ν>0. Indeed every base-41 grid cell of depth k<n has an excluded child of length 41^{-(k+1)}; an arbitrary interval of length r≫h contains a full grid cell of side comparable to r (take a grid size between r/82 and r/2 and then an excluded child). At very bottom r comparable to h, the h-spaced point set gives a proportional missing subinterval, with constants adjusted uniformly. The complementary periodic lift behaves identically across seams. Thus rank 40^n is admitted; trivial Hilbert–Schmidt cardinality estimates for identical input/output masks do not give decay.

In the ordinary ordered-pair basis Q=Ad U=U⊗bar U, the block requiring x∈X and x'∈Y in the first physical trajectory while the second trajectory y,y' is unrestricted is (1_Y U 1_X)⊗bar U, so its exact norm has the same power saving. Dually for the second trajectory, and if both independently satisfy their respective real porous masks one gets the product. Further restrictions by diagonal input/output projections inside such rectangles only reduce the norm. Insert any time-dependent such exact blocks E_j into the signed polynomial A_j+(t−1)E_j of ordinary one-step pair histories (A_j=Q always, no inserted intermediate measurement); Cauchy yields once-counted tail bound N² exp((R+1)∑ε_j)R^-h/(1−R^-1) for histories with ≥h marked edges. At m comparable to N, h sufficiently large relative to m N^-β+logN suffices for negligible normalized canonical subtotal. Fixed finite rectangular event unions use inclusion–exclusion exactly and fixed prescribed r gates multiply bounds. This gives a direct real-porous open compression of the **whole nonlinear physical propagator**, beyond the prior bare or kick-transported modular masks. For example ||1_X U 1_X||=O(N^-β) bounds the spectral radius of that open map itself. It is not asserted for arbitrary p-adically porous masks, coordinate-difference-only masks, adaptive arbitrary pair correlations, or the entire native diffuse history complement.


### 5. Exact limitation: digitwise unequal-pair masks at the bare step need not contract

Do not transfer the prior BGS-FUP-001 ordinary two-dimensional Fourier theorem to the physical adjoint merely by relabeling. Its Fourier kernel has two equal signs, whereas the bare physical pair step has opposite signs F_c⊗overline(F_c). At N=41^n let X⊂G_N² be the off-diagonal alphabet where x,y have unequal corresponding base-41 digits at every level. Let d=(N−1)/2, whose digits are all 20. For every x, adding d with carries increases each digit by 20 or21 modulo41, never by zero, so the entire modular line L_d={(x,x+d):x∈G_N} lies in X. Use f(x,y)=N^-1/2 1_{y=x+d} e_N(c d' x) with d'=d, multiplied by the inverse input chirp of the actual bare pair matrix. The pair Fourier sum is nonzero exactly when x'−y'+d'=0, since the x sum gives the additive-character orthogonality condition; its unit normalization remains and the output chirp does not change support. Thus its full unit output is supported on L_{d'}⊂X. Therefore ||P_X Ad M_N P_X||=1 for all n. This directly explains why off-diagonal digit masks alone, without complementary polarizations or controlling phase effects of K, cannot yield the proposed contraction. It does not give an obstruction to (1), whose restrictions genuinely act on both the input and output of one physical trajectory, nor does it settle any full native statistic.

## Part II: Native physical phase-space porous apertures at every clock: exact coherent-frame signed deletion

**Scope.** This extends the actual porous crossed-Fourier FUP from arbitrary kick-transported bases to genuine classical phase-space apertures of the literal one-step physical kick, sampled by an explicit positive coherent-state frame in the original coordinate/momentum space. No interaction-picture basis is used for the marked output readout. It controls the complete signed histories with repeated visits to these physically defined gates in an exact frame/position expansion of Tr(Ad U_N)^m. It does not establish that the whole remaining diffuse native complement is covered by these gates, nor the unmarked canonical BGS limit.

Take N=41^n, p=41, actual finite Weyl symbol g and K_N=exp(iN tau Op_N(g)) from physical_full_deck_weyl_matrix_20261208.md, U_N=K_N M_N, pair Hilbert space H_N⊗conjugate(H_N) of dimension D=N² identified with ordinary two-coordinate wavefunctions. Write J=K_N⊗bar K_N, A=M_N⊗bar M_N, Q=J A. The exact bare crossed Fourier kernel in (s,d)=((x_++x_-)/2,x_+−x_-) was proved in the unified porous FUP theorem.

### 1. Mesoscopic digit mask with a classical phase-space definition

Fix k=floor(n/16), R=p^k. Take the alphabet B={1,...,40} and let B_k be its k-digit base-p words, interpreted as integers in [0,R). Define the input diagonal position mask P_X on the pair difference d by requiring its LOW k digits to belong to B_k (all other digits unrestricted). Define the output numerical position-sum mask Y by requiring the HIGH k digits of x'_++x'_- mod N to belong to B_k. These are mirrored k-digit restrictions, not fully porous sets on all n digits.

The exact finite Fourier factorization with input d=a+p^k b, output 2s'=η+p^{n-k}c gives the restricted norm at most C p^{-βk}=C R^{-β}: first transform b→η without restriction, then restricted k-digit Fourier a→c, where both digit alphabets are 1-porous. The unit 2 and unit bare cross coefficient merely rescale the Fourier kernel, so the finite FUP constants are unchanged. The other pair Fourier leg is unrestricted. This is equivalently the incomplete mirrored-block result of the unified FUP note.

Choose a fixed smooth nonnegative bump χ∈C_c^∞((0,1)), 0≤χ≤1, with χ=1 on [1/3,2/3]. On the real physical coordinate circle define
    b_R(u)=sum_{a∈B_k} χ(Ru−a),   extended periodically.
The supports are disjoint. For each derivative order j, ||b_R||_{C^j}≤C_j R^j. Put
    b_0(q_+,p_+,q_-,p_-)=b_R(q_++q_- mod 1).
This uses the physical position sum, not a falsely smooth representative of modular half-center. Its exact Weyl quantization is diagonal multiplication supported in Y. Therefore
    ||Op_N(b_0) A P_X|| ≤ C R^{-β}.                  (1)
Both X and χ digits may use other prefix-dependent 1-porous sets if the same support and derivative conditions are maintained; the displayed fixed alphabet already suffices.

Define pair symbol G(z_+,z_-)=g(q_+,p_+)−g(q_-,-p_-), since complex conjugation maps W(l,k) to W(l,−k) and g is real. Then J=exp(iN tau Op_N(G)) exactly in the pair tensor quantization. Let κ_t be the flow of X_G/(2π), X_G=(G_p,−G_q) in each pair copy. With these precise Weyl conventions it is the conjugation flow for J_t Op(b) J_t*, i.e. the preimage of the physical positive-exponent quantum state's kick map. Put b_tau=b_0∘κ_tau. The hard physical phase-space set used below is
    H_R={z in real T^4 : b_tau(z)=1}.
Thus H_R is the actual smooth classical kick image (under the state map convention) of the explicitly prescribed real position-sum plateau. It depends on physical positions and momenta, not an arbitrary quantum transported basis.

### 2. Uniform fixed-time quantitative Egorov for these shrinking apertures

In the scalar exact convention
    W(l,k)f(q)=e(kq+lk/(2N)) f(q+l/N)
the product cocycle is W(v)W(w)=exp(πi ω(v,w)/N)W(v+w), ω(v,w)=v_1 w_2−v_2 w_1; for tensor Weyls use the sum of the two forms. This holds for all integer labels, including aliases, with the same convention as the native symbol. Consequently iN[Op_N(G),Op_N(b)] differs from Op_N(X_G b/(2π)) in ordinary operator norm by at most
    C N^{-2} sum_{ξ∈Z^4} |ξ|^3 |b_hat(ξ)|
    ≤ C N^{-2} ||b||_{H^6(T^4)}.
Indeed for each of the finitely many G Fourier labels the coefficient error is the cubic remainder of −2N sin(πω/N) versus −2πω; bound |sin t−t|≤C|t|³ globally. No frequency truncation or alias replacement is needed. The l¹ Fourier bound uses Cauchy–Schwarz and summability of |ξ|^6(1+|ξ|²)^−6 in dimension four. The classical sign follows directly from the bracket on e(kq+lp): X_G b/(2π) has Fourier coefficient −2πω times the corresponding product. With b_t=b_0∘κ_t, its C^6 norm is ≤C_tau R^6 for fixed |t|≤tau, by the ordinary chain rule and smooth compact flow. Differentiate Op_N(b_t) and integrate the residual by unitary Duhamel. This gives
    ||J Op_N(b_0) J* − Op_N(b_tau)|| ≤ C_tau N^{-2}R^6.  (2)
This proof uses the exact native finite Fourier Hamiltonian, rather than applying a fixed-symbol semiclassical statement without checking growing derivatives.

### 3. Explicit physical coherent POVM and anti-Wick comparison

Use ordinary counting-normalized scalar Hilbert norm. Define γ_N(x)=c_N exp(−π x_c²/N) on the position grid x∈G_n, with centered integer representative x_c and c_N>0 chosen for norm1. For physical phase-space grid z=(a/N,b/N), put γ_z=W(−a,b)γ_N. Then γ_z is localized near actual position a/N and momentum b/N. The exact Weyl covariance gives the tight identity
    N^{-1} sum_{a,b∈G_n}|γ_z><γ_z|=I
by commutation with every irreducible Weyl (or by the direct modulation sum), with the scalar fixed by trace. On the pair space use product window states Γ_z, z∈(G_n/N)^4, and resolution D^{-1}∑|Γ_z><Γ_z|=I.

For bounded sampled symbol b define the positive anti-Wick operator
    AW_N(b)=D^{-1}∑_z b(z)|Γ_z><Γ_z|.
In particular 0≤AW_N(b)≤I whenever 0≤b≤1. If b is a Fourier mode e(ξ·z), exact Weyl conjugation and trace orthogonality give
    AW_N(e(ξ·z))=m_{N,ξ} W_ξ,
where W_ξ is the corresponding tensor Weyl and m_{N,ξ}=<Γ_0,W_ξ*Γ_0>. This equality uses the actual integer label on both sides; if a label differs by an N alias, the common scalar changes in the Weyl and the window coefficient cancel, so no ambiguity. To verify the coefficient, the normalized trace pairing against W_η is D^{-2}∑_z e((ξ−η)·z)<Γ_0,W_η*Γ_0>, zero except equal residues. This follows because conjugation by the center Weyl multiplies W_η* by e(−η·z).

Uniformly all integer ξ,
    |1−m_{N,ξ}|≤C |ξ|/sqrt N.
For one scalar window, direct Gaussian sums give ∑ x_c²|γ(x)|²≤CN and ||T_1γ−γ||₂≤C N^−1/2: the adjacent interior difference is bounded by the first derivative of exp(−π x²/N) integrated over a unit segment, then summed and divided by its Gaussian norm; at the odd-N wrap, the two endpoint values agree. Telescope to bound any integer translation by C|l|/sqrt N, and use |e(k x/N)−1|≤2π|k x_c|/N to bound modulation by C|k|/sqrt N. The common Weyl phase e(lk/(2N)) costs at most C|lk|/N≤C(|k|+|l|)/sqrt N if |k|+|l|≤sqrt N, and otherwise use the trivial bound2 on the full expectation defect. Tensor products give the displayed four-dimensional estimate by telescoping. Therefore for every smooth b,
    ||AW_N(b)−Op_N(b)||≤C N^−1/2 sum_ξ |ξ| |b_hat(ξ)|
                        ≤C N^−1/2 ||b||_{H^4(T^4)}.     (3)
The second l¹ estimate uses summability of |ξ|²(1+|ξ|²)^−4 in dimension four. For b_tau specifically the right side is O_tau(N^−1/2 R^4).

Let B=AW_N(b_tau) and C=AW_N(1_{H_R}) with the latter sampled on actual frame centers. By (1)–(3) and Q=J A,
    ||B Q P_X|| ≤ C_tau(R^−β+N^−2 R^6+N^−1/2 R^4).
Since 0≤C≤B≤I, C²≤C≤B, so
    ||C QP_X||² ≤ ||P_X Q* B Q P_X|| ≤ ||B QP_X||.
As R=p^floor(n/16) comparable to N^{1/16}, decrease β≤1 and obtain
    ||C Q P_X|| ≤ C_tau N^−β/32.                      (4)
The hard mask in (4) is a literal subset of native physical coherent-state labels in the original phase-space coordinate system, with the input in original position-pair coordinates. No exact kick-transported measurement operator appears in that gate.

The hard aperture has large phase-space support: take a smaller bump supported in the interior of [1/3,2/3] and pull it back by κ_tau as above, making a nonnegative smooth lower test for 1_{H_R}. Its normalized Haar integral is c (40/41)^k because symplectic flow preserves volume, and its physical grid Riemann-sum error is O_tau(R/N) by its uniform Lipschitz constant. Since R/N=o((40/41)^k) for k≤n/16, at least c' N^4 (40/41)^k actual coherent labels lie in H_R. This is not a claim of a matching rank lower bound (coherent vectors overlap), but confirms this is not simply a few exceptional physical labels.

### 4. Exact hard signed history deletion at all m physical integer dates

At every actual output date insert the coherent frame identity and the original position-pair identity consecutively. Thus the ordinary cyclic expansion of Tr Q^m, with input position x_j and output coherent label z_{j+1} at every j, has factors
    D^{-1} <e_{x_{j+1}}, Γ_{z_{j+1}}>
                <Γ_{z_{j+1}}, Q e_{x_j}>.
All indices cycle, and the exact double resolution at each date gives the unmodified native trace square |Tr U_N^m|². These are complex signed history weights, not path probabilities. Restricting one edge's input x_j difference to X and output physical phase-space label z_{j+1} to H_R gives exactly the mixed block C QP_X in this expansion. The intervening overlaps from the overcomplete frame are retained exactly.

At every specified edge j (all m may be specified), mark the hard event by replacing Q with Q+(t−1)C_j QP_{X_j}; the construction above allows separate admissible physical apertures and masks at each date, with uniform estimates when bump derivatives and depth are uniform. The ordinary trace polynomial now has coefficients exactly the signed once-counted subtotals of histories with k marked physical gates. With ε_N=C_tau N^−β/32 from (4), its modulus on |t|=2 is at most D exp(3m ε_N). Cauchy bounds the sum over k≥h by
    2 N² exp(3m ε_N) 2^{-h}.
Take h log2≥6 m ε_N+8 log N, so the bound is ≤2 exp(−h log2/2). At m~N this is a reciprocal-polynomial fraction threshold h=O(N^{1−β/32}+log N)=o(m), with negligible full O(N)-clock normalized signed deletion cost. This is a true physically defined phase-space aperture theorem for the literal native one-step map, not just the arbitrarily transported-basis statement. It is not inferred that escaping unrestricted diffuse trajectories in other exact representations necessarily have that many such visits.

## Part III. Direct ordinary physical strobe gates by finite-range propagation


**Further native gate with no transported output frame.** There is a simple rigorous ordinary-strobe contraction for the actual mixed kick, if the input restriction uses a fixed low-digit block and the output restriction uses a suitably narrow *real* high-digit block. It needs only one mirrored digit block and the finite-range structure of the literal Hamiltonian; no all-scale porosity survives an arbitrary fixed-coupling kick. The resulting constant contraction can be extremely small because the actual fixed \(\tau=10^{-80}\), but it is independent of N, not a reciprocal power at fixed τ. It gives negligible signed sums of paths that visit these genuine ordinary-strobe gates with a small fixed positive frequency, rather than requiring interaction-picture readouts.

The literal Hamiltonian \(f-.1\) has momentum Fourier modes only \(l=0,\pm1\): this is immediate from \(f=c(q)+(1-c(q))(1+\cos2\pi q)(.1+.01\sin2\pi q+.01\cos(2\pi p-\alpha_0))\). In the finite physical position basis the corresponding Weyl operators shift position by at most one cyclic lattice unit. Thus \(A_N\) has exact cyclic bandwidth one. Also its uniform norm is \(\|A_N\|\le2\): the Fourier absolute coefficient norm of c is1, of \(1-c\) and \(1+\cos2\pi q\) each at most2, of the bracket at most .12, so the coefficient norm of \(f-.1\) is at most \(1+4(.12)+.1=1.58<2\), and each Weyl operator is unitary. Any corrected half-lattice signs preserve coefficient moduli.

Fix k=40 (or any fixed k with \(200e\tau\,41^k<1\)). Put \(B=N/41^k\) for n≥k, take \(R_N=\lfloor B/100\rfloor\), and let \(K_R\) be the degree \(R_N\) Taylor polynomial of \(K_N=e^{i\tau N A_N}\). Every matrix entry of \(K_R\) vanishes for cyclic coordinate distance greater than \(R_N\), by powers of the band-one generator. For \(x=2\tau N\), the exponential series tail satisfies
\[
 \|K_N-K_R\|\le \sum_{j\ge R_N+1} x^j/j!
                \le 2(e x/(R_N+1))^{R_N+1}
                \le 2(200e\tau\,41^k)^{R_N+1}
                \le C e^{-cN},                              \tag{15}
\]
where all constants are fixed and positive, using \(R_N+1>B/100\), the ratio bound for the geometric tail, and \(200 e10^{-80}41^{40}<1/2\). Denote the error by \(\eta_N\); \(\|K_R\|\le1+\eta_N\). This is an operator-norm finite propagation approximation at one actual full kick, not a semiclassical kernel or asymptotic symbol argument.

Fix a low-k residue aperture \(X=\{x:x\bmod41^k\in E\}\) for an arbitrary subset E of the \(41^k\) low-block digit values, \(a=|E|\). Fix an output high-k macro bin \(Y=\{y:\lfloor y/B\rfloor=j\}\), where j can be any high-block digit value and canonical integer representatives \(0\le y<N\) are used. The cyclic \(R_N\)-neighborhood of Y is contained in at most three such high-k bins, since its interval length is \(B+2R_N<2B\). Thus, writing \(Y^+\) for their union,
\[
       P_Y K_R = P_Y K_R P_{Y^+},\qquad
       \|P_Y U_N P_X\|\le
               (1+\eta_N)\|P_{Y^+}M_NP_X\|+\eta_N .
\]
For the last norm the exact k/m digit Fourier factorization described in §5 gives \(\|P_{Y^+}M_NP_X\|\le\sqrt{3a/41^k}\): the first n-k digit Fourier leg is unrestricted; on every resulting fixed output low prefix, the k-digit Fourier has input restricted to E and output high digit in at most three values, and its Hilbert–Schmidt norm is the displayed quantity. The diagonal unit chirps commute with these masks. This gives an ordinary scalar native strobe norm, without \(K_N\)-transported output.

For the pair operator use \(\widetilde{\mathcal K}=K_R\otimes\overline {K_R}\), whose difference from the actual \(J=\operatorname{Ad}K_N\) has norm at most \(3\eta_N\) eventually, and with \(\|\widetilde{\mathcal K}\|\le1+3\eta_N\). Each nonzero entry changes the two branch positions by integer differences of absolute value ≤\(R_N\) after cyclic lifts. Hence its modular center s changes by a residue satisfying \(2\Delta s\equiv\Delta x+\Delta y\) with \(|\Delta x+\Delta y|\le2R_N\). Thus \(\Delta s\) is in a cyclic interval of radius \(R_N\) about0 or about the real half-circle \(N/2\), including the latter for odd numerator (modular division by two must not be treated as small real division on all residues). The pre-kick center labels possibly leading to a fixed output macro bin Y are therefore contained in the union of two cyclic enlarged intervals of length \(B+2R_N<2B\). Each meets at most three high-k bins. Denote their union by \(Y^{++}\), using at most six high-k values; this is uniform in Y and N, including the seam.

For the exact *ordinary stroboscopic* pair operator \(Q=J\operatorname{Ad}M_N\), restrict its input displacement to the same low-k residue aperture X and output center to Y, with all other coordinate labels unrestricted. The exact finite-range support and the previous approximation give
\[
 \begin{split}
 \|P_Y^s Q P_X^d\|
 &\le3\eta_N+(1+3\eta_N)
                  \|P_{Y^{++}}^s\operatorname{Ad}M_N P_X^d\|\\
 &\le3\eta_N+(1+3\eta_N)\sqrt{6a/41^k}.                 \tag{16}
 \end{split}
\]
The last step uses the same k/(\(n-k\)) digit split on the d→s' crossed Fourier leg and leaves the s→d' leg unrestricted. No change of basis at actual physical strobes and no large frequency Taylor approximation of the nonlinear phase appears; all nonlinear matrix factors are retained, with only an exponentially small bandwidth-tail error in the norm proof.

For a=1 and k=40, the bound (16) is at most a fixed \(\kappa=2\sqrt6\,41^{-20}\) for N sufficiently large (this is less than \(10^{-30}\)). More generally any a with \(\sqrt{6a/41^k}<1\) gives a strict fixed norm contraction eventually. At arbitrary genuine physical strobe dates j, one may choose E_j,Y_j of this type separately. The restriction \(E'_j=P^s_{Y_j}Q P^d_{X_j}\) marks the exact usual coordinate-pair histories across Q itself. Replace any selected Q by \(Q+(t-1)E'_j\) and use precisely the original polynomial Cauchy argument, now in a fixed physical basis at every date. It deletes the once-counted signed tail of \(\ge h\) such events with
\[
        h\log2\ge6\kappa\,\ell+8\log N,\qquad
        \left|\sum_{k'\ge h}p_{k'}\right|\le2e^{-h\log2/2},
\]
uniformly over the ordinary physical choices and \(\ell\le m\) marked dates. For a=1,k=40 this is an extremely small but fixed positive frequency threshold plus \(O(\log N)\). Also superposing finitely many disjoint predetermined such ordinary aperture gates per date is possible by previous union/triangle bounds provided the resulting norm constant is sufficiently small.

This is a deliberately fixed-block, ordinary-coordinate result at the literal fixed coupling, not a claim of power decay for a generic untransported uniformly porous set. The physical kick has real propagation scale τN and in general erases the low p-adic residue-tree holes; its finite bandwidth propagation only protects fixed coarse *real high-digit bins* with gaps much wider than that scale. The new selected ordinary strobe event enforces an input low-digit difference condition and output high-digit center condition, not a pure displacement recurrence. No proof that the full diffuse complement forces such events, even with the very small threshold, is made.



### Arbitrary L-porous input at the same genuine ordinary strobe macro gate

The fixed-block ordinary gate above can replace the small low-block residue set E by the low-k projection of an **arbitrary fully L-porous input set X**, with a uniform strict norm contraction for \(L<k\) (again no N-power claim at fixed τ). This uses a direct finite Fourier orthogonality fact, without needing quantitative constants in the p-adic FUP.

For \(B=N/41^k\) and large N, the widened *high-block* bin index set in the pair proof is contained more precisely in
\[
                \mathcal B=\{j-1,j,j+1,j+d_0,j+d_0+1\},
                    \quad d_0=(41^k-1)/2,
\]
viewed modulo \(41^k\). Indeed the ordinary widened interval gives the first three bins. Its additional half-circle translate starts at the half-bin offset .5 relative to \(j+d_0\), and the padding is at most .01 of bin width (plus vanishing integer rounding), so precisely those latter two bins suffice. These five high-block labels are pairwise distinct modulo 41, since \(d_0\equiv20\bmod41\). The scalar case uses only the first three, likewise distinct. This refinement is unaffected by a cyclic seam.

Let A denote the nonempty low-k prefix set of the fully L-porous input X; it inherits the same L-porosity as in §5. Put \(s=L\lfloor (k-1)/L\rfloor\), so \(s<k\) and the occupied depth-s prefixes of A cover a fraction at most \((1-41^{-L})^{\lfloor(k-1)/L\rfloor}\) of \(G_k\): at every complete L-block of prefix branching each occupied parent loses at least one of its \(41^L\) children. If g is any vector on \(G_k\) supported in \(\mathcal B\), then on every ball \(a\equiv a_0\bmod41^s\) the squared norm of its inverse unit-scaled Fourier transform is exactly \(41^{-s}\|g\|_2^2\). Indeed expanding the square and summing over the remaining \(41^{k-s}\) digits annihilates every cross term, since distinct labels of \(\mathcal B\) are already distinct modulo41, hence distinct modulo \(41^{k-s}\); unit scaling does not alter this. Therefore by summing over the occupied depth-s prefix balls,
\[
       \|\mathbf1_{\mathcal B} F_{c,k}\mathbf1_A\|
       =\|\mathbf1_A F_{c,k}^*\mathbf1_{\mathcal B}\|
          \le\left(1-41^{-L}\right)^{\lfloor(k-1)/L\rfloor/2}
          =:\kappa_0<1 .
\]
The same proof applies to any subset of \(\mathcal B\). Insert this bound in place of the elementary Hilbert–Schmidt estimate in (16), using the same exact mirrored k/(n−k) factorization. The physical ordinary gate therefore has norm \(\le3\eta_N+(1+3\eta_N)\kappa_0\), eventually at most any fixed \(\kappa\in(\kappa_0,1)\). For the pair case the input difference mask may even depend on the input center \(s\) if every fibre is L-porous: perform the restricted d→output-center Fourier separately at each s, then the unrestricted other leg, exactly as in the [previous transported FUP theorem](native_padic_porous_cross_polarization_signed_deletion.md), §6. The actual exponential-tail kick enlargement is unchanged. This directly joins arbitrary p-adic input pore masks to a coarse real physical output at the ordinary strobe, with no inverse kick on that readout.

If this \(\kappa\) is not tiny, use the general marker radius in equation (5) of that theorem, not the particular R=2 linear threshold. Since \(\kappa<1\), choose fixed marker radius \(\mathcal R>1\) sufficiently large that \(\log(1+(\mathcal R+1)\kappa)<\log\mathcal R\), and then choose a fixed frequency \(\alpha_*<1\) strictly greater than the ratio of these logarithms. Any signed ordinary history subtotal with at least \(\alpha_*\ell+C\log N\) such marked events is then exponentially small in \(\ell\) (plus the polynomial prefactor absorbed in \(C\log N\)). Alternatively h fixed prescribed ordinary gate visits multiply \(\kappa^h\), giving negligible high-band normalized subtotal once h is a sufficiently large constant times \(\log N\). This extension remains a selected sector theorem, not a conclusion that any arbitrary diffuse complement is p-adically porous.

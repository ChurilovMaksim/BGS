# Explicit robust all-order stationary spatial interaction rank from intrinsic phase arithmetic

**Actual corollary of 8518b447.** On the unchanged N=41^n native map, take M=floor(c log log log log N) and I_N (upper half of odd prime clocks≤M), K=|I_N|→∞, with exact choices from 8518b447. Put P_{xi}=|psi_i(x)|², J=11^T/N, C=P−J. Fix any degree r≥1 and retained physical-position density δ∈(0,1]. For **every** subset S of at least δN positions, the principal compression of (CC^T)^{∘r} to S has at least binom(K+r−1,r) eigenvalues

    β ≥ N^(1−2r) (log N)^(-o(1)),                                  (1)

eventually uniformly over S. The o(1) may depend on fixed δ,r,c, not on the mask. Degree one is a quantitative growing robust-erasure theorem; for r>1 this is the exact independent-slot centered feature interaction, not the ordinary intensity matrix, not its entrywise power P^{∘r}, nor an extensive linear-rank result. The explicit clock family improves the dimension-first all-order robust rank in bff26b34. No microscopic spectral law is inferred.

The useful new transfer here is a uniform small-ball estimate for every polynomial combination, despite not knowing balanced radial moments, using **only the actual finite root group occupation invariance**. An auxiliary uniform continuous phase substitution would not by itself give the required quantitative transfer at the tiny polynomial cutoff.

## 1. Discrete one-variable interpolation

Let P(z)=Σ_(j=0)^r a_j z^j be a complex polynomial of degree at most r, with some coefficient |a_j0|≥a>0. Sample z uniformly from the Q-th roots of unity. Fix 0<γ≤1 and Q≥16(r+1)/γ. If at least γQ of these roots have |P(z)|≤b, choose r+1 among them whose pairwise normalized circular distances are ≥γ/(8(r+1)). An elementary greedy construction works: each chosen point excludes at most 2Q γ/(8(r+1))+2 other roots, and through r choices this removes <γQ roots under the given Q bound. Their chord distances are at least γ/(2(r+1)) since 2sin(πd)≥4d for 0≤d≤1/2.

Lagrange interpolation through these r+1 nodes represents each term as P(z_l) times a product of r factors (z−z_k) divided by a product of r such chords. The coefficient l¹ norm of the numerator is ≤2^r, and the denominator modulus ≥(γ/(2(r+1)))^r. Thus every coefficient of P has modulus at most (r+1)b(4(r+1)/γ)^r. In particular with

    kappa=[2(r+1)]^-1 (γ/(4(r+1)))^r,

the fraction with |P(z)|≤a kappa is strictly less than γ. No lower bound on other coefficients or generic position of any zero is assumed.

## 2. Iteration over actual finite root phase labels

Use the raw actual diagonal fields Y_m and small-ball ε from 8518b447 §5. It is proved there that

    Pr_x{some m in I_N has |Y_m(x)|≤ε} ≤1/M+o(1),
    ε^-1=(log N)^o(1).                                             (2)

Let D=binom(K+r−1,r), and for arbitrary coefficients sum_u |b_u|²=1 on the degree-r holomorphic monomials set

    B(y)=Σ_(|u|=r) b_u Π_m y_m^u_m.

For a fixed actual vector y outside the bad amplitude set in (2), after independent Q_m-th root rotations z_m the polynomial B((z_my_m)_m) in z has a coefficient at least ε^r/sqrt D. Choose a monomial u0 providing such a coefficient. Construct the nested coefficient polynomials P_j(z_(j+1),...,z_K) by taking coefficients of z_1^(u0_1),...,z_j^(u0_j) in that polynomial, with P_0 the original polynomial and P_K the selected constant coefficient. Fix γ=δ/(16K). For sufficiently large N, every Q_m≥16(r+1)/γ: the minimum prime in the upper-half selection is ≥2K−1 (there are at least K−1 smaller distinct positive odd primes), and Q_m grows at least geometrically. In particular Q_min/K→∞.

Set a_j=(ε^r/sqrt D) kappa^(K−j), with kappa as in §1 (depending on γ,r). Conditional on higher variables for which |P_j|≥a_j, the polynomial P_(j−1) in z_j has that coefficient and individual degree≤r. The one-variable lemma gives conditional probability <γ for |P_(j−1)|≤a_(j−1). Starting from the constant P_K and exposing coordinates from K downward, union bounding the K bad events yields

    Pr_H{|B((z_my_m)_m)|≤a_0} ≤ K γ = δ/16.

Put τ=a_0/4. Because K≤M, r,δ fixed and ε as in (2),

    τ^-1=4 sqrt D ε^-r kappa^-K=(log N)^o(1).

After including the bad amplitude fraction, the actual raw law averaged over the finite root group H satisfies probability of |B|≤2τ at most δ/16+1/M+o(1), uniformly over all normalized coefficients b. This estimate uses no moments of the unknown balanced radial flight correlations.

## 3. Quantitative transfer of the polynomial small ball to the original spatial fields

On the cube [-A,A]^(2K) bounding all original and rotated Y_m from 8518b447, A=exp(CM), the polynomial B has Lipschitz bound ≤C_r sqrt(D) r (sqrt2 A)^(r−1) sqrt(K) (differentiate each monomial and use Cauchy; this more generous bound is enough). Choose a cutoff f(y) equal to one for |B(y)|≤τ, zero for |B(y)|≥2τ, and linearly interpolating between, with Lipschitz ≤the preceding bound divided by τ. It is bounded by one, uniformly over b.

Tensor Bernstein polynomial approximation on this cube to uniform error δ/64 costs degree n per real variable chosen from the squared Lipschitz bound times A² (2K) (64/δ)², round up. The total degree L_N=(log N)^o(1), since τ^-1=(log N)^o(1), A=exp(CM), r fixed and D≤(K+r)^r. The complex monomial coefficient l¹ norm is ≤2^L_N exactly as in 8518b447 §6. The uniform moment cancellation (2) of that source transfers the expectation of the polynomial between the actual raw law and its finite-root-rotation average with difference ≤2^L_N exp(−sqrt(log N))=o(1). Including the approximation errors and §2 gives

    Pr_x{|B(Y(x))|≤τ} < δ/2

eventually, uniformly over every unit coefficient vector. Thus each S with |S|≥δN has at least δN/2 positions with |B(Y)|>τ, yielding

    (1/N) Σ_(x in S)|B(Y(x))|² ≥ (δ/2) τ².                         (3)

This strengthens the fixed-family analytic zero-set method by an explicit growing family and quantitative (log N)^(-o(1)) lower floor, with no restriction on how the retained mask was selected.

For the centered true returns Y_m^c=sqrt(N)[(U_N^m)_{xx}−Tr(U_N^m)/N], the difference from Y_m is ≤exp(−sqrt(log N)) by the degree-one unmatched moment estimate of 8518b447 (Q_m>1). The uniform Lipschitz bound of B changes its value by o(τ) for the actual grid, so (3) persists with τ replaced by τ/2.

## 4. Exact stationary interaction singular values

Let v_m=(z_i^m)_i in the actual spectral eigenphase basis, so C v_m=N^-1/2 Y_m^c. For each occupancy u of degree r choose once a canonical ordered list of its r clocks and tensor those v_m as v_u. Define the actual centered row-feature map

    F_r[x,(i_1,...,i_r)]=Π_(l=1)^r C[x,i_l].

Then F_r v_u=N^-r/2 Π_m (Y_m^c)^u_m and F_r F_r*=(CC^T)^{∘r} exactly (ordered spectral slots may coincide). The Gram of the input vectors has diagonal N^r. Each off-diagonal normalized by N^r has at least one factor Tr(U_N^d)/N for a nonzero |d|≤M and the other factors of modulus≤1. The actual short-plane-comb estimate gives |Tr(U_N^d)/N|≤C_0^M/sqrt N (see 1a386d0c §5). Since D≤(K+r)^r and M four-logarithmic, the input Gram is eventually ≤2 N^r I and injective. For any restriction to S, (3) gives its output Gram ≥(δ τ²/8) N^(1−r)I. Minmax then gives D singular values squared of the restricted feature ≥(δ τ²/16) N^(1−2r); since τ^-1=(log N)^o(1), this is exactly (1).

**Boundary.** The count is explicit in the prime clock list but grows extremely slowly (four-log clock cutoff). The proven unmasked logarithmic *linear* mode count 1a386d0c remains much stronger in ordinary rank. The present achievement is a quantitative robust every-mask interaction hierarchy under the actual intrinsic phase mechanism. It neither implies a positive fraction of N linear modes at scale 1/N nor evaluates the actual unheated eigenangle point process or its signed Heisenberg complement.

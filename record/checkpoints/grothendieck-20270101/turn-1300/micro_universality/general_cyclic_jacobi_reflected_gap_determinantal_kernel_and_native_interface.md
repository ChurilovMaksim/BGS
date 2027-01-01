# Exact gap-interpolation determinantal law of a cyclic Jacobi rank-one reflection, and a concrete native reflected-output interface

**General exact representation, not an actual evaluated Sine law.** For a deterministic finite spectrum of N distinct circle angles, conditional on that spectrum, perform a genuine Haar rank-one reflection with independent phase having cyclic Jacobi density proportional to sin(φ/2)^(N−1) exp(γ(φ−π)), 0<φ<2π. This is the exact Kieburg–Li–Zhang–Forrester rank-one Jacobi phase ensemble already used in `general_fixed_phase_jacobi_dual_stationarity.md`; we make its conditional GAP-INTERPOLATION DPP representation explicit, including the Jacobian and a direct finite inverse Vandermonde formula at γ=0. When γ=0 the phase concentrates at π as N→∞, so by the new one-step all-phase retrospective theorem (final SHA1aaa0da76…) evaluating this genuine reflected output as weak Sine₂ would suffice for the original deterministic input weak Sine₂. The native full task is reduced to evaluating a concrete interval-average interpolation law, not to assuming it universal. The literal phase φ=π itself is equivalent in common-origin weak law by the finite rank-one phase coupling. A rigid clock has perfectly conditioned interpolation Gram and a non-Sine reflected result, so conditioning or fixed-degree designs alone do not evaluate this representation.

## 1. Conditional interlacing Jacobian (all N≥2)

Use radians. Fix oriented lifts x_1<…<x_N<x_1+2π, x_(N+1)=x_1+2π. Let old roots a_i=e^(ix_i), new b_j=e^(iy_j), with y_j in I_j=(x_j,x_(j+1)). Distinct old spectrum here; repeated labels follow only by finite continuous limit for the spectral law, not by inserting zero Vandermondes into the displayed density. Let w_i>0, Σw=1 be the Haar Dirichlet(1,…,1) magnitudes squared; they are uniform simplex. For phase φ the exact secular determinant is

    P_y(z)/P_x(z) = 1−(e^(iφ)−1) Σ_i w_i a_i/(z−a_i).

Strictly positive weights and interior phase give one new label in each I_i. In these lifts determinant ratio at z=0 gives the exact phase lift

    φ=Σ_i(y_i−x_i) ∈(0,2π).

Taking residues and using a−b=2i exp(i(x+y)/2) sin((x−y)/2) gives the inverse coordinates

    w_i = − [∏_j sin((x_i−y_j)/2)] /
             [ s ∏_(k≠i) sin((x_i−x_k)/2) ],  s=sin(φ/2)>0.      (1)

Signs of the two products differ by exactly one negative factor count, so w_i>0. To check Σw=1 and that arbitrary y_j∈I_j give the claimed root set, compare the rational function P_y/P_x to the secular expression with these residues. Both have limit1 at ∞ and the same simple poles/residues, hence coincide. At z=0 use P_y(0)/P_x(0)=e^(iφ) to obtain Σw=1. Thus this is a smooth bijection between open product of gaps and open weight simplex × (0,2π), with the inverse from the strictly monotone gap root equations. Derive its explicit Jacobian next rather than relying on a sign-free generic interlacing formula.

Write r_i=s w_i=−cross sine product/old derivative sine product. Then ∂_(y_j) r_i=−(r_i/2) cot((x_i−y_j)/2). Use

    cot((x_i−y_j)/2)=i[1+2 b_j/(a_i−b_j)].

Let C_{ij}=1/(a_i−b_j), A=2 C diag(b_j). C is invertible Cauchy matrix since all roots within each list distinct and x and y disjoint; its determinant is the usual ratio Δ(a)Δ(b)/∏(a_i−b_j), up to a unit sign. The matrix determinant lemma gives det(A+11^T)=detA(1+1^T A^-1 1). If c=A^-1 1, the rational function f(z)=Σ_j 2 b_j c_j/(z−b_j) equals 1−P_x(z)/P_y(z), because it takes value1 at every a_i, tends zero at ∞ and has simple poles only at b_j (same common monic denominator). Evaluating at z=0 gives −2Σ c_j=1−e^(−iφ), hence

    1+1^T A^-1 1=(1+e^(−iφ))/2=e^(−iφ/2) cos(φ/2).

Denote Δ_s(x)=∏_(i<j)|sin((x_j−x_i)/2)|, Cross_s=∏_(i,j)|sin((x_i−y_j)/2)|. Factoring 2's in the Cauchy determinant yields

    |det cot((x_i−y_j)/2)| = |cos(φ/2)| Δ_s(x)Δ_s(y)/Cross_s.

Also ∏ r_i=Cross_s/Δ_s(x)^2. The absolute Jacobian from y to r is consequently

    |det ∂r/∂y|=2^−N |cos(φ/2)| Δ_s(y)/Δ_s(x).

The elementary simplex mass scaling r_i=s w_i, w_N=1−Σ_(i<N)w_i has derivative Jacobian s^(N−1)|ds/dφ|=s^(N−1)|cos(φ/2)|/2. Dividing off φ=π and then extending by continuity at π (the map y↦(w_1,…,w_(N−1),φ) itself is smooth there) gives the true absolute conditional Jacobian

    |det ∂(w_1,…,w_(N−1),φ)/∂y| = 2^(1−N) s^(1−N) Δ_s(y)/Δ_s(x).   (2)

In particular no singular cos factor is left at the central phase. This proves the claimed phase density cancellation explicitly. Multiply (2) by the simplex uniform density (N−1)! and the independently sampled phase density C_(N,γ) s^(N−1) exp(γ(φ−π)). Conditional on x, the outgoing joint density on its product of gaps is exactly proportional to

    Δ_s(y) ∏_j exp(γ y_j).                                    (3)

All x-dependent and φ-independent normalization factors go into the constant. This is the actual rank-one reflector ensemble with that chosen phase distribution, not an arbitrary independent sample of one y per gap. For γ_N/N→g its phase concentration is the strict-concavity Jacobi proof already maintained; γ=0 concentrates at π.

## 2. Exact biorthogonal determinantal kernel (literal odd-N convention)

Take N=2h+1, k=−h,…,h, and introduce φ_k(t)=exp(i k t), ψ_j(t)=1_(I_j)(t) exp(γ t), on the one real period [x_1,x_1+2π). With lifts fixed, determinant of centered Fourier modes on sorted y_j is a fixed unit scalar times 2^{N(N−1)/2} Δ_s(y), because all sine factors for positive pair differences in a single turn are positive. Thus (3) is the standard finite biorthogonal density. Define the actual matrix

    G_(k,j)=∫_(I_j) φ_k(t) ψ_j(t) dt.

Its determinant is the integral of the column determinant over the product of gaps with positive weight, hence nonzero (all integrands fixed unit phase times strictly positive). The symmetrized N-point joint density is

    (1/[N! det G]) det[φ_k(y_j)] det[ψ_i(y_j)] .               (4)

The interval determinant is ±∏ exp(γ y_j) on permutations of configurations with exactly one point per gap, zero elsewhere, with compensating Fourier determinant sign. Thus it has the exact conditional law of §1 and is nonnegative despite complex φ. The correlation kernel with respect to Lebesgue in radians is

    K_x(t,t')=Σ_(j,k) ψ_j(t) (G^−1)_(j,k) φ_k(t').             (5)

Proof of determinantal correlation identities: integrate (4) with t of its N variables marginalized and use finite determinant/Andreief identity; equivalently the generating expectation for any bounded function f is det(G_f)/det G with G_f=(∫φ_k ψ_j(1+f)), by multilinear expansion and integration in the labeled gaps. Expanding det(I+G^-1(G_f−G)) gives the finite Fredholm generating expansion with (5), using the usual finite-rank determinant identity. Thus every factorial correlation measure is det[K_x(t_i,t_j)] at the appropriate order. The kernel is an oblique projection of rank N, not presumed Hermitian or translation invariant. Indeed ∫K_x(t,s)K_x(s,t')ds=K_x(t,t') follows from the actual Gram inverse. At γ arbitrary, choose only one real lift period as specified; the conditional law as a circle process is independent of redundant labeling/lift by its derivation.

For any bounded real compact microscopic test f after unfolding angle scale N/(2π) and choosing one origin X, the exact conditional output Laplace functional is

    det G[f;X] / det G,
    G[f;X]_(k,j)=∫_(I_j) exp[i k t+γt−f(N t/(2π)−X)] dt,      (6)

with f periodized on the circle as necessary. This yields a concrete finite actual reflected-output problem: for the literal U_N's deterministic old nodes x_i (actual eigenangles), γ=0 (or moving γ), average these positive determinant ratios over one common uniform X. If the limiting expectations equal the Sine₂ Laplace functional for all compact tests, then the actual reflected output is Sine₂ and the new retrospective theorem gives the unmarked original law. For original pair UI the separate finite-rank count-transfer corollary applies if the outgoing UI also proved; (6) by itself evaluates neither.

## 3. Explicit true interval-average cardinal functions at the central phase

Set γ=0 (central limit φ=π). Then

    G_(0,j)=x_(j+1)−x_j,
    G_(k,j)=(exp(i k x_(j+1))−exp(i k x_j))/(i k), k≠0.

So all nonzero rows are exact cyclic finite differences of the original centered Vandermonde matrix. Write

    q_j(t)=Σ_{k=−h}^h (G^−1)_(j,k) exp(i k t),
    ∫_(I_i) q_j(t) dt=δ_ji.

Then K_x(t,t')=q_j(t') when t∈I_j. The q_j are uniquely determined trigonometric polynomials, with exact expression in ordinary interpolation at the old nodes. Define

    L_i(t)=∏_(ℓ≠i) sin((t−x_ℓ)/2)/sin((x_i−x_ℓ)/2),
    a_i^(j)=1_{i>j}−(x_i−x_1)/(2π),
    F_j(t)=Σ_i a_i^(j) L_i(t).

For odd N each L_i has integer Fourier support −h,…,h and L_i(x_k)=δik. The Vandermonde invertibility gives uniqueness of interpolation of any N prescribed node values. The values a_i^(j) satisfy a_(i+1)−a_i=δ_ij−|I_i|/(2π) on the cyclic list, with a_(N+1)=a_1=0 (for i=N this holds because total sum zero). Therefore

    q_j(t)=1/(2π)+F_j'(t).                                    (7)

Indeed its exact period integral on each I_i is as prescribed; uniqueness via G. This is a derivative of the ordinary cardinal interpolant of a step-minus-linear function on the actual node list, not an assumed Dirichlet kernel. It also exposes the role of the derivative of the original characteristic polynomial (denominator products at each node), i.e. the very deterministic spectral information potentially accessible through native return/Krylov theory. No condition number bound on this actual interpolation was proved here; the formula is the concrete remaining analytic target.

## 4. Sharp conditioning alone cannot imply the output sine law: explicit clock adverse

Take N odd equally spaced old angles x_j=(j−1)Δ, Δ=2π/N. Then

    G_(k,j)=Δ exp[i k(x_j+Δ/2)] sinc(kΔ/2),
    sinc(v)=sin(v)/v, sinc(0)=1.

The centered normalized Fourier matrix is unitary; every nonzero scalar sinc factor lies in [2/π,1]. Thus G singular values lie in [2Δ√N/π,Δ√N], condition number ≤π/2 uniformly. Its exact kernel (5) in unfolded length-N coordinates, writing old nodes at integers (j from0), is

    K_N^und(t,t') = (1/N)Σ_(k=−h)^h
            exp(2π i(k/N)(t'−j−1/2))/sinc(π k/N),
                 when t∈(j,j+1).

At fixed local t,t' in this conditional old phase system it converges by elementary Riemann sum to the corresponding integral on [-1/2,1/2]. Averaging the actual uniform origin randomizes the unit-gap phase. Nevertheless every reflected output has exactly one point in each old unit interval; every long interval of length L differs in count from L by at most2, uniformly (away deterministic endpoints). Its number variance remains uniformly bounded in L, so the limiting process cannot be Sine₂ (whose count variance grows logarithmically). This agrees with the retrospective theorem and is an actual finite adverse even to the strongest uniform condition bound just noted. Thus (6) requires evaluation of the ACTUAL native node geometry/correlation and not merely stable V or G inversion, an asymptotic mean spacing, fixed low traces, or a quasi-Toeplitz coordinate projector.

**Current actual frontier.** The exact native trace formula and known sub-Heisenberg record bounds have not yet provided the microscopic interval-average cardinal interpolant law (6),(7) for U_N. Those are explicit candidate analytic quantities instead of assuming native rank-one output stationarity. This note proves conditional DPP structure for a physically valid independent phase distribution and gives its precise evaluation target, not actual output Sine₂ or J₂. The primary cyclic Jacobi transform is Kieburg et al. arXiv:2012.11993; the Cauchy determinant and finite biorthogonal kernel mechanism are standard. No priority claim is made for those individual tools. The exact conditional gap Jacobian is derived here explicitly to avoid any misuse of uniform phase (which would NOT cancel the sin^(1−N) factor).

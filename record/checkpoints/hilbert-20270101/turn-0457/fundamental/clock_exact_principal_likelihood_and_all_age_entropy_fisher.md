# The exact principal-clock likelihood and its entire microscopic-to-mesoscopic Shannon/Fisher profile

Odd N, x_N the Nth roots of unity (determinant one), Q_N=CUE, and *true full* unitary heat B_t x_N at physical time t, E B_t=e^(−t/2)I. A bar denotes one independent uniform common rotation. Write O_N={−(N−1)/2,…,(N−1)/2}, p_k(y)=Tr y^k, q=e^(−t), φ(q)=Π_{l≥1}(1−q^l), and h_t(d)=Σ_{m∈Z}e^(−tm²/2)d^m for d on the circle. Fisher I_s uses spacing-one coordinates at s=Nt/(4π²); H_t uses physical time. This is the deterministic regular clock, **not** the kicked U_N. The principal-element theta product is classical; below it is derived in these precise coordinates, then used together with exact trace energies to compute ordinary Shannon entropy and Fisher, not lensing them through an upper Rényi bound.

## Exact finite-N law

For all N odd, t>0 and y∈U(N), the continuous class heat likelihood is exactly

    f_t(y)=h_t(det y) bar f_t(y),
    bar f_t(y)=φ(q)^(−1) exp[−Σ_{k≥1} |p_k(y)|²/{k(e^{kt}−1)}].                     (1)

In particular the circle-center term factors *already at each N*. For every fixed N,t the series is uniformly convergent, and the formula extends to repeated target eigenvalues by continuity. With respect to Q_N, determinant and projective class are independent (surjective compact homomorphism y↦(det y,[y]), finite central kernel); bar f_t depends only on projective class. Hence exactly H_t−bar H_t=∫h_t log h_t=:h_∘(t), and I_s−bar I_s=−8π² h'_∘(t)/N. The product in (1) is the same zero-source trace-oscillator likelihood as in the separate critical limiting experiment, but it is evaluated on actual finite-N correlated Haar traces; it does **not** make them independent Gaussian random variables.

**Normalized theta proof.** The Weyl class heat expansion runs over increasing N-tuples of integer Fourier levels with energy [Σ n²−Σ_{r∈O_N}r²]/(2N). At x_N the character is zero unless these levels represent all residues mod N, when its modulus is one and its sign is that of reordering their residues. Thus up to a y-independent scalar, f_t(y) is the quotient of A(y)=det_{r,j} F_r(y_j) by the centered ground alternant det e^{ir y_j} at eigenangles y_j, where

    F_r(z)=Σ_{d∈Z} exp[−t(r+Nd)²/(2N)] e^{i(r+Nd)z}.                               (2)

Indeed expand the determinant multilinearly by choosing one level from each residue; sorting yields the correct clock character sign. Hermitian conjugation of the clock Fourier denominator introduces no varying phase at odd N; the centered clock alternant is a nonzero constant. The Jacobi determinant argument is as follows. A is entire, periodic at 2π in each variable and each coordinate translate z→z+it multiplies its column by e^(Nt/2−iNz). Thus A vanishes on all y_j−y_i∈2πZ+itZ. Divide by V(y)=Π_{i<j}θ₁((y_j−y_i)/2,e^(−t/2)), using θ₁ with usual first period π and second period it/2. At every such collision each denominator factor has a simple zero. The quotient is entire also at intersections: locally divide successively by the distinct linear factors defining the hyperplanes; after each division the quotient still vanishes on an open dense part, hence on the entirety, of each remaining hyperplane; the nonvanishing units in θ₁ do not matter. For odd N, V and A are 2π-periodic in each variable, and their quotient B has multiplier e^{t/2−iΣ_j y_j} under any single-coordinate shift by it (the N−1 minus signs cancel). Fourier-expanding B in its real periods gives e^(−t k_i)b_k=e^(t/2)b_{k+1} for every i, with k+1 denoting adding (1,…,1). Holomorphy on fixed strips justifies the contour shift. Thus each nonzero coefficient has all k_i equal, and the surviving coefficients are b₀ e^(−tm²/2). We conclude A=const·h_t(det y) V(y). The Jacobi product for θ₁ divided by the sin in the centered ground alternant yields a constant times Π_{i<j,l≥1}|1−q^l e^{i(y_i−y_j)}|². Its logarithm equals −Σ_k q^k(|p_k|²−N)/[k(1−q^k)]. This proves the shape in (1), including exactly one scalar circle factor.

For the normalization, the clock's diagonal Parseval at time 2t separates *all* residue slots. With z recording determinant charge in units N, its generating function is

    G_N(z,q)=Π_{r∈O_N} Σ_{d∈Z} z^d q^{Nd²+2rd}
            = φ(q^{2N})^N /φ(q²) · Σ_{d∈Z}z^d q^{d²}.                             (3)

Each unrestricted noncolliding level set is uniquely one r+Nd per r. In Jacobi's triple product, the factors for that summand are φ(q^{2N})Π_{l≥0}(1+z q^{N+2r+2Nl})(1+z⁻¹ q^{N−2r+2Nl}). Both N±2r run once over 1,3,…,2N−1, so multiplying and applying the triple product again proves (3). In particular ||f_t||²₂=G_N(1,q) and ||bar f_t||²₂=[z⁰]G_N(z,q); the latter projection keeps exactly total extra Fourier charge NΣd=0. By reversibility f_t(x_N)=||f_{t/2}||²₂. Also |p_k(x_N)|² is zero unless N|k and then is N². At this source the exponential in (1) is φ(q^N)^N, whereas f_t(x_N)=h_t(1)φ(q^N)^N/φ(q) by (3). This fixes the displayed constant exactly. Averaging one scalar rotation removes h_t because the remaining term depends only on moduli and ζ↦ζ^N preserves Haar measure.

## Every Fourier trace energy at every finite physical age

Normalize Φ_r(z)=e^(tr²/(2N))F_r(z). The Lebesgue eigenangle density is the biorthogonal determinant product det[Φ_r(y_j)] det[e^(−ir y_j)] divided by its factorial normalization. The two sets are dual for uniform dθ/(2π). Thus the position kernel is K=Σ_r |Φ_r⟩⟨e_r|, generally not self-adjoint; the determinantal expectation/covariance identities follow by expanding the finite Andréief determinant det(I+[⟨e_r,(g−1)Φ_s⟩]) for a multiplicative test g. Let k=jN+h≥1 with j≥0, 0≤h<N. Then

    Var(p_k)=N−(N−h)e^(−tkj)−h e^(−tk(j+1)),
    E p_k=0 unless h=0, and E p_{jN}=e^(−tj²N/2)sinh(tjN/2)/sinh(tj/2).           (4)

Indeed the trace of the multiplication shift S_k against K is nonzero only for N|k, when summing its Fourier coefficient at r−k over r gives the mean displayed. Next Var(p_k)=N−Tr(K S_k K S_{−k}). Given r∈O_N there is just one s∈O_N with r+k=s+Nd. Its two alias coefficients at r+k in Φ_s and s−k in Φ_r yield the product exp{−t[(r+k)²−s²+(s−k)²−r²]/(2N)}=e^(−tkd). For N−h slots d=j and for h slots d=j+1. This gives (4), including the aliasing means that cannot be discarded near k=N. In particular E|p_k|²=k(1−e^(−kt)) exactly for every k<N at fixed N. The bar preserves these second moments, but kills every complex nonzero mean.

## Sharp Shannon and Fisher throughout 1≪Nt, t→0

The exact projective entropy is

    bar H_{N,t}=−log φ(e^(−t))−Σ_{k≥1} E_{x_N,t}|p_k|²/[k(e^{kt}−1)].             (5)

Each variance in (4) is at most N. Set A=Nt. When t≤1, A≥1, the variance tail for k≥N in (5) is bounded by C e^(−A)/t, by summing the geometric series and using N/k≤1, 1−e^(−kt)≥1−e^(−1). The nonzero means have modulus ≤e^(−Aj(j−1)/2)/(tj), hence their tail is ≤C e^(−A)/(A t). The omitted comparison terms Σ_{k≥N} e^(−kt) also cost O(e^(−A)/t). Therefore

    bar H_{N,t}=−log φ(e^(−t))−1/(e^t−1) + O(e^(−Nt)(1+(Nt)⁻¹)/t).               (6)

Together with t log φ(e^(−t))→−π²/6 by the ordinary positive-integral sum, this gives whenever 1≪Nt and t→0:

    H_{N,t} ∼ bar H_{N,t} ∼ (π²/6−1)/t,
    I_s/N ∼ bar I_s/N ∼ (π²/6−1)/(2π² s²).                                      (7)

The circle entropy difference is O(1+log(1/t)) by h_t≤1+C/√t. For the derivative, H_{N,t} and bar H_{N,t} are convex differentiable in t>0 by de Bruijn and Fisher monotonicity on the genuine full heat; scalar averaging commutes with the semigroup. Sandwich the derivative at t between difference quotients at (1±δ)t for fixed δ, apply the entropy equivalent also at these ages, then send δ↓0. Finally I_s=−8π² H'_{N,t}/N. This proves an ordinary Shannon and Fisher equivalent for *every* such age; convergence of finite-dimensional traces at fixed physical t alone would not justify (7). The Rényi counterpart from (3) is log||f_t||²₂ ∼ log||bar f_t||²₂ ∼ π²/(12t); it is strictly larger at leading order, and was not substituted for (5).

## Full fixed-microscopic-age thermodynamic profile

For any A>0 put d=floor(x), h=x−d and

    v_A(x)=1−(1−h)e^(−Axd)−h e^(−Ax(d+1)),
    c_j(A)=e^(−Aj²/2) · 2sinh(Aj/2)/(Aj),       j≥1.

At any sequence A_N=Nt_N→A∈(0,∞),

    H_{N,t_N}/N, bar H_{N,t_N}/N → e(A),
    I_{A_N/(4π²)}/N, bar I_{A_N/(4π²)}/N → −8π² e′(A),
    e(A)=π²/(6A) − ∫₀^∞ v_A(x)/[x(e^{Ax}−1)]dx
                     − Σ_{j≥1} c_j(A)²/[j(e^{Aj}−1)].                              (8)

Indeed Var(p_k)/N=v_{A_N}(k/N) exactly, including the integer interfaces, and E p_{jN}/N→c_j(A). For 0<x<1 the integrand in (8) simplifies identically to e^(−Ax), so the small-x endpoint is harmless. For x≥1 its magnitude and its first A-derivative are bounded uniformly on compact positive A intervals by a polynomial times an exponential in −x, using d≈x and v_A≤1. At integer x the area formula is continuous by matching the adjacent expressions. The means divided by N are bounded by e^(−A_N j(j−1)/2)/(A_N j), also giving locally uniform differentiation bounds in the limiting series. Thus the Riemann sum and the separate (squared!) sparse mean series converge, and e is continuously differentiable. The determinant entropy is O(log N) here. As above, convexity squeezes physical derivatives by applying local pointwise convergence to A↦H_{N,A/N}/N; its derivative is −I_{A/(4π²)}/(8π²N). This proves the second limit of (8) without assuming interchangeability of microscopic and fixed positive physical times. In the same regime (3) gives the specific log second-moment limit π²/(12A)+log φ(e^(−2A))>0; strict positivity follows from the strict lower Riemann sum for −log(1−e^(−x)).

**Prior work and scope.** The finite theta product mechanism at the U(N) regular clock is the type-A principal-element heat identity, related directly to the classical Macdonald/Kostant affine denominator formula: see [S. Zelditch, *Macdonald's identities and the large N limit of YM₂ on the cylinder*, equations (6)–(7) and the principal-element discussion](https://arxiv.org/abs/hep-th/0305218). The affine residue product in (3) is also the classical core-partition/Euler product, not a new special-function identity. The separate explicit-clock critical theorem establishes the fixed-positive-time limiting experiment by independent Frobenius selection and L² exhaustion. Here the exact trace potential, the finite alias contribution to all second moments and their explicit Shannon/Fisher profiles give the stated consequences in genuine Brownian normalizations. The statistic in (8) is an entropy of heat *from the deterministic clock*, not the heat trace, the unheated map or any of the signed canonical corrections. No claimed global Gaussian model for finite-N eigenvalues and no inference about the original fixed kick.

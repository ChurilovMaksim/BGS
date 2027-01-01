# Uniform absolute Beta localization for the actual central rank-one reflected positive ratio

**General estimate at the actual finite reflected observable; no native evaluation.** Work in the central odd-N Jacobi rank-one phase law of `native_covariance/general_central_Jacobi_reflection_beta_duality_for_neutral_ratios.md` (source 1dbd52d901b5b2f8adafe531351421a92b2b0aca196fc322b82bd07ea8c0c2a2 (the previously audited dde555bf core §§1–5 is unchanged; final source adds §6)). Its exact finite formulas (8)–(10) express the reflected modulus-squared determinant ratio via ordinary Beta integrals of original neutral determinant ratios with shifted radii and explicit resolvent derivatives. We show the ENTIRE absolute Beta integrals, including the two-sided signed cross term, are bounded uniformly in N and arbitrary old spectra after positive aligned-ratio normalization. Their large Beta-variable tails beyond B,C=O(T/N) vanish uniformly in the limit T→∞ after common-origin averaging whenever the old weak limit is nonempty almost surely (in particular component density one). No count-square UI, Vandermonde conditioning, or absolute sum over high Fourier coefficients is required. This is a stable microscopic signed interface, not a proof of its remaining actual BGS input.

## 1. Exact shifted-radii domain and Poisson comparison

Use turns, a common root θ, 0<a<b fixed, z=e^(−b/N+iθ), u=e^(−a/N+iθ), r=|z|. Write p_i old unit circle eigenvalues and q_i(w)=w p_i/(1−w p_i). Set

    Q_0=e^(−(b−a)) |P_U(u)/P_U(z)|²,
    d_i=q_i(u)−q_i(z),   P_i=(1−r²)/|1−z p_i|²>0,
    S=(B+C)/2, A=1−S,   D_i=1+B q_i(z)+C conjugate(q_i(z)).

Here Q_0 is the actual positive sine ratio with parameters a,b (elementary identity |1−r e^(it)|²=4r[sin²(t/2)+sinh²(b/(2N))]). Since a<b, Q_0≤1 for every old spectrum and common root. Exact partial fractions and comparability of the two radii give

    |d_i|=|u−z|/(|1−u p_i| |1−z p_i|) ≤ C_(a,b) P_i.          (1)

Indeed |1−u p_i|≥c_(a,b)|1−z p_i| from the same trigonometric identity and sinh comparability (N≥3), and |u−z|/(1−r²) is uniformly bounded. Also normalization yields a cluster-suppression bound, uniform N:

    Q_0 ≤ exp[−c_(a,b) N^−1 Σ_i P_i].                         (2)

For this note write one factor Q_{0,i}=1−D/[sin²(t_i/2)+sinh²(b/(2N))], D=sinh²(b/(2N))−sinh²(a/(2N))>0. Since P_i=sinh(b/N)/[2(sin²(t_i/2)+sinh²(b/(2N)))], the subtracted fraction is 2D/sinh(b/N) times P_i, with prefactor ≥c_(a,b)/N. Apply log(1−x)≤−x and sum.

The decisive exact denominator estimate is

    Re D_i=A+SP_i,       |D_i|≥A+SP_i.                       (3)

It uses Re q_i=(P_i−1)/2. At B,C∈[0,1] and S<1 this is positive; endpoints are null for the Lebesgue integrals. All beta powers below have M−1=(N−1)/2. By arithmetic–geometric mean,

    (1−B)^((N−1)/2)(1−C)^((N−1)/2)≤A^(N−1).                (4)

For C=0 this same formula covers the single integral. Thus the product of the beta weight and the modulus of F(B,C)=∏ D_i^−1 is bounded by

    A^−1 exp[−L(S)],   L(S)=Σ_i log(1+(S/A)P_i).              (5)

The precise shifted denominator radii from covariance Eq6 satisfy r_B,r_C≤r, not merely <1. Put v=1−B,w=1−C and K the larger root of x²−[1+(v+w−1)r²] x+vw r². The polynomial evaluated at m=max(v,w) equals m(m−1)(1−r²)≤0, hence K≥m (the both-zero case is immediate separately). Therefore r_B=r v/K, r_C=r w/K≤r. The old adjusted neutral ratio thus has BOTH denominator heights at least b/N in the unscaled angular variables and still the common real center, rather than a numerator/denominator crossing. This observation is useful on compact scaled beta domains when evaluating signed old ratio derivatives.

## 2. A one-dimensional exact monotone primitive controls both absolute integrals

Set F_i=(SP_i/A)/(1+SP_i/A) and H(S)=Σ F_i. For 0<S<1,

    0≤H(S)≤L(S),       L'(S)=H(S)/(S A).                      (6)

These are pointwise elementary (x/(1+x)≤log(1+x)); differentiating each logarithm yields P_i/[A(A+SP_i)], which is F_i/(SA). Also L(0)=0,L(1−)=+∞ for a nonempty finite spectrum with P_i>0.

Covariance formula (9) is the linear integral I_1=∫_0^1 (1−B)^(M−1) F(B,0) Σ_i d_i/D_i(B,0) dB. From (1),(3),

    Σ_i |d_i|/|D_i| ≤ C Σ_i P_i/(A+SP_i)=C H(S)/S.          (7)

Combining (5)–(7) the pointwise absolute weighted linear integrand, even multiplied by the positive Q_0≤1, is at most C L'(S)e^(−L(S)). For C=0, S=B/2, dB=2dS. Its integral is at most 2C∫_0^∞ e^(−l) dl=2C. Likewise its tail B≥2T/N is bounded by 2C exp[−L(T/N)] if T/N<1/2, and zero otherwise.

Covariance (10) is the quadratic signed integral I_2, with integrand weighted by F(B,C) and bracket

    (Σ_i d_i/D_i)(Σ_i conjugate(d_i)/D_i) + Σ_i |d_i|²/D_i².

Do NOT presume this bracket positive or D_i real. Its absolute value is at most 2C² H(S)²/S² by (7) and the elementary inequality Σ positive squares≤square of sum. Together with (5), the full absolute integrand is at most C A^−1 H² S^−2 exp[−L]. Under the linear change B=S+t,C=S−t the square [0,1]^2 has Jacobian 2 and |t|≤min(S,1−S), so the S-cross-section Lebesgue density is 4 min(S,1−S)≤4S. Integrating out t and then using (6), the whole absolute I_2 is at most

    C∫_0^1 H(S)²/(S A) e^(−L(S)) dS
      = C∫_0^1 H(S)L'(S)e^(−L(S)) dS
      ≤ C∫_0^∞ l e^(−l) dl = C.                             (8)

This works on any deterministic old spectrum, even repeated eigenvalues and arbitrarily severe clusters. No moment of a random unbounded resolvent is needed. The tail on S≥T/N is at most C∫_{L(T/N)}^∞ l e^(−l)dl=C[1+L(T/N)] exp[−L(T/N)] for T/N<1, and zero otherwise. The complement of B,C≤2T/N is contained in this same tail. In particular for the normalized expected reflected aligned positive ratio from covariance Eq8, all three pieces Q_0, 2Re Q_0 I_1, Q_0 I_2 have uniformly bounded absolute total integrals in their original finite representation before any weak limit.

## 3. Uniform (in N along subsequential weak laws) scaled localization with no count UI

If at least K old labels lie at unfolded distance ≤R from the common root (circle copies treated when N large), then each such P_i≥c_(b,R)N. For fixed T and N>2T,

    L(T/N)≥K log(1+c_(b,R) T).                               (9)

Consequently both absolute tails above are O_{a,b,R,K}((1+log(1+T))(1+c_(b,R)T)^−K). Since the function (1+l)e^-l decreases for l≥0, this conclusion uses only the LOWER bound (9), no upper cap on L. On the complement of the local K-count event, uniform bounds (8) and the single-integral bound still apply, so its contribution after root averaging is at most C times that event probability.

Consider any sequence of finite arrays with stationary weak common-origin law P such that P is nonempty almost surely. For K=1, choose R sufficiently large that P(C_[-R,R]=0) is arbitrarily small. The common-origin weak laws have intensity one exactly at finite N, hence any local subsequential limit has finite intensity at most one (Fatou). Stationarity gives no mass at a fixed real endpoint, so the count event is a continuity event. The finite event probabilities converge. Holding R fixed, send N→∞ and then T→∞ in (9); finally enlarge R. The large scaled-beta tails tend to zero in this order even if the original local counts lack square UI. For density-one weak laws we may use any fixed K (stationary density one implies infinite configurations almost surely), obtaining arbitrary local polynomial tail exponents at the cost of the same event error. The statement says nothing uniform about a sequence with a nonzero empty-component probability; on an actual empty component the interlacing bound and stationarity of a subsequential joint old/new law itself imply the corresponding new process empty (density zero), but one must justify that joint argument separately rather than dropping the beta tail.

On the retained compact B,C=O(T/N), the scaled shifted probes b_B,b_C have bounded fixed heights ≥b>0 and common real center. This leaves an explicit bounded region of old signed neutral ratio/derivative evaluation. The resolvent prefactors on compact domains are also controlled before taking any limit: put Z=N^−1Σ P_i. For large N compared to T, A≥1/2, and by (2),(7), Q_0 |Σ d_i/D_i|≤C N Z e^(−cZ), with the quadratic bracket similarly ≤C N² Z² e^(−cZ). The product of the beta weight and |F| is ≤A^-1≤2 by (5) (raw |F| need not be ≤2), so integration over O(1/N) and O(1/N²) beta boxes cancels these factors. This estimate is NOT a justification of holomorphic weak convergence at arbitrary probe centroid or a replacement for canonical Hilbert tails: the actual signed adjusted-radius old ratios need genuine control, and their complex phases still encode the old Hilbert field. In particular one cannot infer them merely from unmarked macro convergence or fixed short Fourier prefixes.

**Actual remaining task.** For the literal BGS array, evaluate on every fixed positive aligned probe the retained compact-beta actual old signed neutral ratios and resolvent derivatives in (8)–(10), or find a new physical cancellation of that complete integral. The localization proved here removes possible rare broad-beta amplification and inverse-Gram conditioning from that route; typical beta scales remain microscopic and do not reduce to the known logarithmic-time trace prefix. The actual density-one/none-empty premise or other handling of empty components remains separate. No reflected output Sine₂, native J₂, or full BGS result is asserted.

# Near-Planck power contact by an external-label lazy-walk Wiener algebra

Exact antecedents: cff81cda5426cee5333b7d7c284c363b7967d19578a9c2f3bc5fe3ba6bf313eb (full relative increment and exact permutation IBP), 5d9ba97ae628cb00a042c1f857938c526d32ba36ff79e0a96ddba33f76aab00c (actual variable marked word), a99fb4477f456f5c119fccd26d55ef2308546acfd43c4f81c2c787e40dbc01bc (polynomial ordinary Wiener weight), and 30e53ef3632b11c84ca7675f0e75544b02ecb6487e847aafecf18adab8327764 (independent review and many-touched history). This strengthens the contact family to L=N^(1−a'), using the special fixed external seam characters, not the heavier ordinary weight. It is compatible with the near-Planck Gaussian strength in root stationary continuum source 43e5ceca, subject to that source's separate centered analytic-data hypotheses. It neither evaluates the contact integral nor proves discrete stationary regrouping.

## 1. Mixed joint label algebra

Let t=x−y+v be the physical joining displacement of the actual shifted source pair in cff81cda. Use e(s)=exp(2pi i s). For amplitudes represented as
    R=Σ_(k∈Z²) e(k·t) R_k(X,Y,v)
define a mixed norm on this representation
    ||R||_(eta,rho)=Σ_k exp(eta |k|_1) ||R_k||_rho,
where the last norm is the ordinary independent-date joint weighted Wiener norm, including the periodic finite-dimensional parameter v. One may use the infimum over representations, but all constructions below use the displayed explicit representation and absolute convolution; no uniqueness is needed. This is a unital Banach algebra before evaluation (formal external labels), with bounded map to real marks. It is crucial that an external k stays in the two postmark characters e(k·x), e(−k·y), times the scalar e(k·v), instead of being assigned the ordinary rho weight.

Take any sufficiently small a>0 permitted by the polynomial marked-word extension and any fixed 0<a'<a. Put
    L=floor(N^(1−a')),   eta=L^(-1/2),   rho=N^-a.
We use finitely many decreasing fixed multiples of eta and rho as required. Thus eta≫epsilon=N^-1/2, rho≫eta, N^-1=o(eta). For a fixed old grid label, actual evaluation of a monomial e(k·t) costs only exp(Cepsilon |k|) by the marked word theorem (two fixed external scalar characters, one per independent source library; existing large pure guiding marks remain distinct). The scalar depending on v has modulus one on the old real grid. Consequently the signed sum of a mixed mark over the two independent actual shifted libraries is bounded by
    C N² polylog(N) ||R||_(eta,rho)
at proportional clocks, because the eta weight pays the external expense uniformly for large N. Ordinary v frequencies are evaluated on a real fixed parameter and cost no more than their weighted norm. The exact corrected coefficient, true relative branch and alias conventions of cff81cda are retained.

Write d_j=e(t_j)exp(r_j)−1, ||r_j||_(fixed ordinary strip)=O(N^-1). Then
    d_j-d_j^0=e(t_j)(exp(r_j)−1),  d_j^0=e(t_j)−1.
Hence the difference is O(1/N) in the mixed norm, and so is its analytic coefficient conjugate. For
    D=Σ d_j d_j^#,   D0=Σ |e(t_j)−1|² (algebraic conjugate),
    F=1−D/16,       F0=1−D0/16,
we obtain ||F−F0||_(eta,rho)=O(N^-1). Indeed d_j^0 and their conjugates are finite pure external polynomials of O(1) norm. This does not require the perturbation to be purely ordinary; it has a controlled mixed representation, sufficient below.

## 2. Weighted first difference of a lazy two-dimensional walk

The pure external F0 equals
    3/4+(cos(2pi t_1)+cos(2pi t_2))/8.
Its Fourier coefficients form a symmetric probability measure P on Z², mass 3/4 at zero and 1/16 at each of ±e_1,±e_2. For bounded symmetric steps the mgf argument gives for 0≤s≤L and eta≤C/√L
    ||F0^s||_(eta,rho)=Σ_k e^(eta|k|_1) P^s(k) ≤4 exp(C' s eta²)≤C''.
The required stronger difference estimate is
    ||(e(−t_j)−1)F0^s||_(eta,rho) ≤ C (s+1)^(-1/2).            (1)

Proof: decompose P=¼ K_j+¾ R_j, where K_j puts 1/2 at zero and 1/4 at each ±e_j, and R_j is another symmetric bounded-step probability measure. Conditional on M~Binomial(s,1/4), the convolution is K_j^M*R_j^(s−M). The one-dimensional K_j^M is the centered Binomial(2M,1/2) law p_M(k)=4^-M binom(2M,M+k). It is symmetric and unimodal with p_M(0)≤C(M+1)^-1/2 (e.g. the central binomial bound). Split the weighted forward difference at its mode. Direct summation by parts on the two monotone half-lines gives
    Σ_k e^(eta|k|) |p_M(k)−p_M(k−1)|
    ≤ C e^eta p_M(0)+C eta Σ_k e^(eta|k|)p_M(k).
For example on k≥1 the difference is p_M(k−1)−p_M(k), and the telescoping coefficient of p_M(k) becomes e^(eta(k+1))−e^(eta k)≤C eta e^(eta k); the negative half is identical after reflection. The mgf bound on the remaining weighted sum is ≤2 exp(C M eta²). Since eta≤C/√L and M≤L, the displayed result is O((M+1)^-1/2). The weighted convolution with R_j^(s−M) has bounded norm by the same two-dimensional mgf estimate. Finally E(M+1)^-1/2≤C(s+1)^-1/2: on M≥s/8 use the deterministic bound, and the complementary binomial lower tail is exp(−c s) by the elementary exponential Chernoff inequality. This proves (1), including s=0.

## 3. Perturbed powers and the square-root bound for the multiplier

Write E=F−F0, ||E||≤C/N in the mixed norm. By the commutative binomial formula and the previous bound, for j≤L≤N one has ||F^j||≤C exp(C L/N)≤C'. Moreover d_j^{0#}=e(−t_j)−1, so (1) gives
    ||d_j^{0#} F^s|| ≤ C Σ_(r≤s) binom(s,r) (C'/N)^r (s−r+1)^-1/2.
The elementary inequality (s−r+1)(r+1)≥s+1 implies the RHS is at most
    C (s+1)^-1/2 (1+Cs/N) exp(Cs/N).
Indeed replace √(r+1) by r+1 and differentiate the binomial polynomial. Also ||d_j^#−d_j^{0#}||≤C/N. Consequently the exact contact and division-free multiplier of cff81cda satisfy
    chi=F^L,                  ||chi||_(eta,rho)≤C,
    b_j=d_j^# (1/16) Σ_(s=0)^(L−1)F^s,
                               ||b_j||_(eta,rho)≤C(√L+L/N)≤C'√L.       (2)
This is the key gain over the crude O(L) norm. It follows from a signed first-difference cancellation in the external Fourier coefficients, not from small real values of b_j.

## 4. Difference on mixed representations

The true inverse grid transport T_j^-1 changes all the physical independent-date arrays and periodic v by relative maps with joint ordinary norm O(1/N), on the maintained fixed strip. In particular t∘T_j^-1=t+Delta_t modulo integer lifts with ||Delta_t||_rho≤C/N. Fix a finite number of descending eta and rho widths, each gap a fixed fraction depending only on J of its initial width. For each mixed term write the exact difference as
    (e(k·t) R_k)∘T_j^-1−e(k·t)R_k
     = e(k·t) [(exp(2pi i k·Delta_t)−1)(R_k∘T_j^-1)
                         +(R_k∘T_j^-1−R_k)].
In the reduced ordinary strip the branch-composition bound for R_k follows termwise by the same total label length estimate as in cff81cda. Its difference costs C/(N (rho-rho')); composition itself costs at most one if the unused ordinary weight margin exceeds the O(1/N) displacement bound. The first bracket costs (C|k|/N) exp(C|k|/N). The external weight margin eta−eta'≫1/N absorbs this exponential and the k numerator. Summing over k gives
    ||R∘T_j^-1−R||_(eta',rho')
       ≤ (C_J/N)(eta^-1+rho^-1)||R||_(eta,rho)
       ≤ C'_J √L/N ||R||_(eta,rho).                              (3)
Thus no ordinary analytic expansion of the large external character itself is needed.

For the exact relative IBP operator mathcalD of cff81cda, combine the algebra product, (2), and (3):
    ||mathcalD R||_(eta',rho') ≤ C_J (L/N)||R||_(eta,rho).
Since L/N≈N^-a', for any fixed J the iterated R_J=mathcalD^J 1 has norm O_J(N^-a'J). The same holds with an initial joint mixed marker of uniformly bounded norm, subject to the actual composition hypotheses. Apply the signed evaluation of §1 at the final fixed-fraction widths (still eta≫epsilon), sum the complete N² old label grid and use the exact twirl factor 1/N. The signed remainder is
    O_J(N^(3−a' J) polylog(N)).
Hence the collective soft-contact replacement retains arbitrary algebraically small signed error by taking a sufficiently large FIXED correction count. Its real contact width L^-1/2=N^(-(1−a')/2) approaches the Planck scale N^-1/2 as a' is chosen small; outside a larger ball of radius N^-1/2+beta with beta>a'/2 the real contact is exp(−cN^(2beta−a')). These are precisely the width and real damping exponents of the Gaussian continuum stationary expansion. The signed error of the relative IBP is already controlled; the real hard exterior removal and discrete stationary transformation are not.

The many-touched history argument remains applicable to a mixed initial marker when the changed history external labels and the two fixed seam external labels are kept in the genuine corresponding scalar operator factors; each changed history expense is separately paid. No unproved analytic coordinate composition across the polynomial ordinary strip, no hard characteristic guard removal, and no literal W6 all-clock cutoff upgrade is asserted. The missing native stationary cubic evaluation remains a distinct central problem.

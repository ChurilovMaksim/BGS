# Polynomial shrinking Wiener weight and polynomial stationary-contact power in the native marked-word estimate

Inputs: frozen actual variable marked recurrence 5d9ba97ae628cb00a042c1f857938c526d32ba36ff79e0a96ddba33f76aab00c, logarithmic weight extension 90fa4257591ced0b9d02ea4b52c597d8efd87b2da6f267ae933be91b2ab8c34c, exact collective ratio/IBP cff81cda5426cee5333b7d7c284c363b7967d19578a9c2f3bc5fe3ba6bf313eb, independent review and many-touched history tail 30e53ef3632b11c84ca7675f0e75544b02ecb6487e847aafecf18adab8327764. This is a genuine polynomial-frequency budget extension of the actual signed corrected trace bound. It also permits a polynomially narrow soft stationary-contact kernel, but not a signed hard cutoff or an evaluated stationary sum.

## 1. Explicit allowable exponents

Put h=N^-1, epsilon=N^-1/2. Let b≥1 be a fixed integer (enlarge the original finite Taylor power if necessary) for which the source's variable per-date small-label seminorm obeys
L_t² ≤ C B_t (1+|l_t|)^(2b),
B_t=O(1) on ordinary unselected dates and ≤polylog(N) at the stipulated polylog many selected real shrinking marks. Let delta_* >0 be any maintained upper threshold exponent for which the existing Taylor and uniform inner-block contraction proof holds when |l_t|≤N^delta. Decreasing delta_* is harmless; require also delta_*≤1/(4b+4). This incorporates any additional smallness needed by the fixed actual finite Taylor class, rather than assuming it automatically from b.

Choose
    0<a<min(delta_*/2, 1/(8b+8), 1/4),
    delta=2a,
    rho_N=N^-a.
More generally any a,delta satisfying 0<a<min(delta,1/2), delta<delta_*, a+delta(2b−1)<1 are admissible. Strict inequalities leave a polynomial margin, so fixed powers of log N in B_t never affect this conclusion.

Under precisely the original real marked word, fixed exceptional external labels and optional bounded-deck digit hypotheses, the entire signed corrected word/trace estimates of the logarithmic extension hold with rho_N=N^-a. In particular
    ||word||_* ≤ polylog(N) exp(Cm/N² + rho_N Σ |l_t|_1
                                   + C'epsilon Σ_exception |k_t|_1).
The ordinary trace costs one additional C N. The full independent-date Fourier weight is the exponent rho_N times total label length. The usual pervasive-deck version has Cm/N instead of Cm/N², and literal W6 conversion uses the maintained C_B bare-Wiener ratio only on the proportional corridor. The constants are independent of N, m and the labels.

## 2. Exact proof of polynomial absorption

Keep the actual real small-label block recurrence of 5d9ba97a:
    ||block||_* ≤ C_b exp(C m_block h² + C h Σ_(marked dates in block) L_t²).
This is an exact summed variable-return bound, with localized per-date charge, not the coarser hm max L_t² bound. With |l_t|≤N^delta, nonzero integer l_t, one has
    h B_t (1+|l_t|)^(2b)/|l_t|
      ≤ C N^(-1+delta(2b−1)) polylog(N) = o(rho_N).
Indeed a+delta(2b−1)<1. Thus, for any predetermined fixed portion eta>0 of the total label budget and sufficiently large N,
    C h L_t² ≤ C' h B_t + eta rho_N |l_t|.
At zero label the first term suffices. The B_t base charge over selected dates only is O(h polylog)=o(1); ordinary nonzero labels absorb O(h) per date since h=o(rho_N). Pervasive deck digits instead cost Cm/N as before. No constants depend on the shrinking weight, and the original contraction/prefactor is unchanged since delta<delta_*.

Every large ordinary label |l|>N^delta is peeled as one actual step, using the original real full-step norm C B'_t exp(Cepsilon |l|), B'_t≤polylog. The cost of this step plus one adjacent contiguous block prefactor fits eta rho_N |l|, uniformly:
    epsilon/rho_N=N^(-1/2+a)→0,
    log(C C_b B'_t)/(rho_N N^delta)=O(log log N/N^(delta-a))→0.
The number of block prefactors is bounded by the number of peeled steps plus the fixed exceptional count plus one. Thus there is no hidden cost depending on the maximal ordinary label or m. Extract fixed external exceptional characters with their actual expense exp(Cepsilon |k_t|), not exp(rho_N |k_t|). Ordinary labels attached to such a step fit the reserved label budget. A fixed number of derivative marks and genuine pure guiding unitary factors are handled exactly as in the log extension. Cyclic trace extraction pays just one N and the same expense for the extracted step.

Expanding the joint mark R in its independent-date Fourier series and applying this uniform bound termwise gives the signed root bound
    |Σ_actual corrected roots c_x (∏ native real marks) (external characters) R|
     ≤ C N polylog(N) exp(Cm/N²+C'epsilonΣ|k_t|) ||R||_(rho_N).
The vertical exponential error and genuine pure guiding translated-word versions are as in the cited proof (proportional clocks suffice below). Two independent actual root libraries cost N² with shared joint norm. This proof also permits the many-touched history subset argument of 30e53ef3, provided the exact relative displacements are O(N^-1) in this joint strip; each touched external character is explicitly peeled and assigned its own original tiny-strip expense. In particular no expansion of a native heat-majority mark into the much heavier rho_N ordinary weight is being asserted.

## 3. Stronger contact family from positivity of base Fourier coefficients

Use the full relative increments d_j of cff81cda, and D=Σ d_j d_j^#, D0=Σ |e(t_j)−1|², t=x−y+v (formal periodic independent-date variables, not a complex-conjugation substitution). Then ||D−D0||_rho=O(N^-1) already in a fixed strip from the true small-grid relative graph ratio. Let
    F=1−D/16,
    F0=1−D0/16
      = 3/4 + (cos(2pi t_1)+cos(2pi t_2))/8.
The key stronger fact is that all Fourier coefficients of F0 are nonnegative, the sum is one, and their nonconstant labels are paired opposites of bounded total independent-date length. In the exponential total-label Wiener norm this gives only ||F0||_rho=1+O(rho), NOT 1+O(rho²): unlike an oriented complex-shift evaluation, the norm weights BOTH signs by exp(rho |l|). Accordingly the elementary norm bound for each power would only allow L=O(1/rho).

A better bound for powers follows from the same positivity and symmetry, without replacing the Wiener norm by a sup norm. Regard the Fourier coefficients of F0 as a symmetric bounded-step probability distribution on the two-dimensional integer lattice. Its a-fold convolution is the distribution of S_a, a sum of independent centered bounded steps. In the duplicated independent-date labels, total label length is C |S_a|_1 (the coefficient in t duplicates across x,y,v with fixed signs). Then
    ||F0^a||_rho = E exp(C rho |S_a|_1)
                ≤ Σ_(four sign vectors s) E exp(C rho s·S_a)
                ≤ 4 exp(C' a rho²)
for 0<rho≤1. The last bound is the finite symmetric bounded-step mgf bound: E exp(u Z)=E cosh(u Z)≤exp(C u²) for fixed bounded |Z|. The factor 4 is harmless, and is needed for summing the orthants. No falsely quadratic bound for the one-step absolute-label norm has been used.

Choose rho=rho_N (or a suitable fixed multiple within the maintained polynomial weight), and L=floor(N^p) for
    0<p≤min(2a,1), and a+p<1.
All powers of F0 through L have norm O(1). Since E=F−F0 has ||E||_rho=O(1/N), the commutative binomial identity gives uniformly for j≤L
    ||F^j||_rho ≤ C exp(C L rho²) (1+C'/N)^j = O(1).
Thus the exact soft contact chi=F^L has uniformly bounded polynomial-strip norm; and
    b_j=d_j^# (1/16) Σ_(s=0)^(L−1) F^s
has norm O(L) by the full relative ratio estimate. This improves the generic finite-support Fourier norm bound O(L) for each unperturbed power itself and permits the stronger exponent p up to 2a.

## 4. Polynomial contact and signed error

Use finitely many descending strips between rho_N and a fixed fraction of it for J iterations; their gaps are c_J rho_N. Exact small inverse relative branch changes of size O(N^-1) preserve the periodic variables, with N^-1=o(rho_N). The joint algebra monomial difference estimate yields
    ||f∘T_j^-1−f||_(rho') ≤ C_J (N rho_N)^-1 ||f||_rho.
Here the Cauchy/label derivative cost is rho_N^-1, independent of the number of dates. All shifted relative mark norm estimates above remain valid in these smaller strips. Use the exact finite identity (not a formal derivative)
    Σ C R = Σ C chi R + Σ C mathcalD R,
    mathcalD R=Σ_j [(b_j R)∘T_j^-1−b_j R].
Since ||b_j||_rho=O(N^p), for fixed J the iterated mark R_J=mathcalD^J 1 obeys
    ||R_J||_(rho_J) ≤ C_J N^(-J(1−a−p)).
The shrinking-strip native root estimate in §2 pays each fixed old k's two independent actual shifted libraries; if starting at a smaller rho_J it is admissible by the identical absorption proof for fixed multiplicative constants. Summing N² old labels with 1/N twirl factor yields signed remainder
    O_J(N^(3−J(1−a−p)) polylog(N)).
For every fixed required negative power take J sufficiently large. The exact soft contact representation retaining all J correction marks is therefore valid at polynomial width.

On real states F∈[0,1] and D=D0+O(N^-1). Whenever torus distance d(t,0)≥N^-q with 0<q<p/2, D≥c N^-2q for large N (as 2q<p≤1). Hence
    chi≤exp(−cN^(p−2q))
outside that real ball. The soft contact has natural width L^-1/2=N^-p/2; this is a genuine polynomial localization of the complete signed sum, with an ordinary analytic norm bounded uniformly, unlike a pointwise stationary remainder multiplied by unsigned root mass.

The exterior real bound does NOT alone permit deleting a hard cutoff in the signed sum, nor does it provide the complex analytic expansion for stationary phase or finite-grid alias summation. A future hard guard must be expressed as a signed mark with appropriate actual norm/external-label recovery. Likewise the source's literal ratio is not dropped and actual shrinking histories require §2 or the exact subset-tail qualification. Native scalar cubic/J2 and Sine2 remain open.

# Actual uniform hard-aperture occupation Fourier clock localization at every proportional original period

**Native theorem.** Use the exact literal one-body U_N, actual aperture P spectral threshold of smooth anti-Wick E=AW(b), Q=I−P, rank r∼aN (a area of the single physical moving ball). Choose transition η=(logN)^−10 of 62959c7c. Let α=r/N (use exact rank fraction) and U_φ=(Q+e^{iφ}P)U. This unitary family is used only as a character parameter in exact occupation counting; the physical target remains φ=0. For every integer m in a fixed proportional window m∼N, write
    W_m(φ)=U_φ^m=Σ_{k=0}^m e^{ikφ} D_{m,k}.
There exists δ_N=O(sqrt(loglogN/(a logN))+N^{-c}/a+log^-4N/sqrt(a))→0, uniform in the chosen physical center, such that
    (1/N)Σ_k ||D_{m,k}||²_HS min{1, |k/(αm)−1|²} ≤ C δ_N².
For the actual first-return matrix V(z)=Σ_{n≥1}z^n R_n on PH, write V(z)^k=Σ_{m≥k} z^m C_{k,m}. Then exact compression gives
    (1/r)Σ_k ||C_{k,m}||²_HS min{1, |k/(αm)−1|²} ≤ C δ_N²/a = o(1).
This is an actual per-original-clock localization of the occupation matrix, complementary to 94aed8d9's per-induced-clock transport. It is not a bound for unweighted scalar trace squares.

## 1. Uniform relative QE for every unit occupation phase, not only tiny tilts

Let E=AW(b) as in 62959c7c with b real [0,1], and define smooth phase unitary tilde U_φ=exp(iφE)U for φ∈[−π,π]. P and E commute by spectral functional calculus. Scalar Lipschitz bound gives
    ||exp(iφP)−exp(iφE)||_{2,N}≤π ||P−E||_{2,N}.
The threshold estimate from 1b22 and thin transition gives ||P−E||_{2,N}≤C√(aη)+N^{-1/2+o(1)}. Since the two propagators are genuine unitaries, telescope their powers and adjoints at n≤T=floor(c logN); replacing all orbit-conjugated P by smooth E tilted with tilde U costs at most C T||P−E||_{2,N} in the averaged normalized HS norm.

For a real symbol f with fixed Fourier seminorms ≤exp(C_f T) polylog, the ordinary Weyl product estimate on the actual torus gives ||[E,Op(f)]||≤N^-1 exp(C'_f T) polylog. This uses the exact ordinary product phases and normalized AW symbol comparison, not any spectral derivatives of P. Duhamel in the bounded selfadjoint E then gives ||exp(−iφE) Op(f) exp(iφE)−Op(f)|| bounded by π times that commutator. Hence the smooth phase tilt does not change the leading classical map at these fixed Ehrenfest fractions. Combining fixed-time actual U Egorov, the bounded unitary tilt, and iterating for n≤T, choose c sufficiently small for all required finite seminorms to obtain uniformly in φ
    tilde U_φ^(−n) E tilde U_φ^n = Op(b∘F^n)+O(N^-c1)
in operator norm. The symbol sequence derivatives grow exp(C T) times fixed polylog. There is no change in underlying classical F and no hard mark Egorov assertion.

The classical centered average of b over T dates obeys squared L² norm ≤C a(1+loglogN)/T, by exactly the mixing and short-lag variance split of 62959c7c §1. The quantum trace/product approximation for the averaged symbol gives the same bound plus polynomial N^-c2. The exact rank correction ∫b versus α is O(aη+N^-1+o1), negligible relatively. Combining,
    sup_φ α^-1 ||T^-1 Σ_{j=1}^T U_φ^−j P U_φ^j−αI||_{2,N}
     ≤ C[T√(η/a)+√((1+loglogN)/(aT))+N^-c3/a].
The first term is log^-4N/√a, and all terms are δ_N as claimed. In particular δ_N²/a=o(1); this quantitative gain matters after compression. Unlike the tiny-tilt observation of 62959c7c, this result is uniform over the *entire* unit character circle, solely in normalized HS rather than operator norm.

## 2. Exact long-word extension, angular phase transport and occupation Fourier localization

For arbitrary m∼N, partition {1,...,m} into full blocks of length T and a last remainder. Each full block is a unitary conjugate of the same T average for the fixed U_φ. By triangle and unitary invariance its centered normalized HS error is ≤α δ_N. The remainder is ≤C T/m before relative division. Thus
    sup_φ || (α m)^−1 Σ_{j=1}^m U_φ^−j P U_φ^j−I||_{2,N}
        ≤ δ_N+C T/(αm) = O(δ_N).
This is exact blocking, no long semiclassical propagation or differentiation of an asymptotic phase.

Differentiation of actual product W_m gives −i W_m*∂_φW_m=Σ_{j=1}^m U_φ^−j P U_φ^j. For any s∈[−1,1], integrate derivative of e^(-i αm u) W_m(φ+u) over u from 0 to s/(αm). Uniform normalized HS estimate and unitarity imply
    sup_φ ||W_m(φ+s/(αm))−e^{is}W_m(φ)||_{2,N}≤C |s| δ_N.
The finite exact polynomial W_m(φ) has matrix Fourier coefficients D_{m,k}, k∈[0,m]. Parseval after angular integration gives
    (1/N)Σ_k ||D_{m,k}||²_HS |e^{is(k/(αm)−1)}−1|² ≤ C s² δ_N².
Now integrate s∈[0,1]. For real x, ∫_0^1|e^{isx}−1|²ds=2(1−sin x/x)≥c min{x²,1}, by continuous positive lower bound away from zero and Taylor at zero. This proves first estimate. Exact unitarity also gives Σ||D||²_HS=N; these are actual nonnegative occupation Fourier masses, not scalar traces. No randomness applied to U.

## 3. Exact occupation–return coefficient and determinant identities

For |z|<1 and |w|≤1, write U_w=(Q+wP)U in Q/P blocks [[A,B],[w C,w D]], with A=QUQ etc as in 1b22. Its Schur complement gives
    det(I−zU_w)=det(I−zA)det(I_P−w V(z)),
    P(I−zU_w)^−1 P=(I_P−w V(z))^−1.
Expanding both absolutely near z=0 yields, as identities of formal analytic coefficients,
    P D_{m,k} P=C_{k,m}, k≥1, m≥1,
since the sum of all chronological return words with exactly k completed P visits is precisely V(z)^k; k=0 compression is zero for m≥1. Here coefficient D_{m,k} of U_φ^m is exactly coefficient of w^k in U_w^m, not a model approximation. In particular at w=1, Σ_k C_{k,m}=P U^m P; at |w|=1 the sum is a compression of a genuine unitary so Σ_k||C_{k,m}||²_HS≤r by Parseval. The trace-log identity similarly gives
    [w^k]Tr U_w^m=(m/k) Tr C_{k,m}, k≥1;
    [w^0]Tr U_w^m=Tr A^m.
These identities do not require V(z) unitary inside the disk; exact finite colligation suffices. Compressing the first bound of this theorem loses at most N/r≈a^-1, proving the second.

## 4. What is NOT resolved by two complementary clock localizations

94aed8d9 controls m distribution for growing k weighted by matrix HS squared; here k distribution for each actual m∼N. Both rely on exact positive Fourier masses rather than uncontrolled sign approximations. They confine the actual induced occupation sums to the relative strip k≈αm in these matrix norms. Scalar trace [w^k]Tr U_w^m has exact multiplier m/k. Even inside this strip, |Tr C|²≤r||C||²_HS loses r. At each m, summing over k has an additional coherent cross term; Σ_k C=P U^m P has norm≤1 on PH but no scalar trace cancellation below r is implied. Thus there is no vanishing canonical J₂ error from the matrix strip alone. The simple-cluster comparator fb66af16 even has operator-norm relative QE for all occupation phases and fulfils this clock theorem while V_N diverges; this is a genuine information obstruction. The literal soft W6 occupation cannot be identified with the hard P polynomial merely from threshold defect: on proportional m, an unconditioned trace telescope for (Q+wP)U versus soft AW mark costs at most m |w−1| ||P−E||_1≈m |w−1| N aη, which is not small enough near the categorical microscopic phase scale. Exact hard occupation identity is on the physical finite U, not a claim about literal W6 weighted graph amplitudes. Signed closed-word interference in the active strip remains open.

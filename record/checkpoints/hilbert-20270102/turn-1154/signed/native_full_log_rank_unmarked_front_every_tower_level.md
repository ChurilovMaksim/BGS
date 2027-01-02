# The exact unmarked physical threshold front has logarithmically growing rank at every tower level

Use U(m,l;t) for the full once-counted existence of an all-offset true maximal nonzero flight of length ≥l between distinct primitive geometries at parameter t, with NO additional radical pruning. These are precisely the original scores, not prescribed two-flag products or masks selected by short-orbit phases. Let N=41^n, τ=10^−80, m any canonical band clock. There are absolute constants c,C>0, one fixed positive even integer Δ, and integers q_0=q_0(N,m mod 2), k=k_N≥c log N such that, for every sufficiently large tower level and **every** such m, the physical real matrix

    K_ij = Re U(m,(m+q_0+Δ(i−j))/2;τ),         0≤i,j<k,                          (1)

is invertible. Every queried normal coordinate satisfies |q_0+Δ(i−j)|≤C log N and has precisely the parity that makes the threshold integral. In addition at the central threshold Re U(m,(m+q_0)/2;τ)≠0 at all these clocks. This is a true fixed-phase, all-level, exact complexity bound on the FULL unmarked edge, attained within its original logarithmic transition layer. The order of the rank lower bound is the order of the number of sampled threshold values in that window. In particular no constant-coefficient recurrence of order <k, even with arbitrary real coefficients depending on N and m, can hold identically throughout this length-(2k−1) arithmetic progression of exact unmarked values. There is NO lower bound here on the least native singular value, and no assertion against a uniformly accurate approximate low-rank description or convergence of these scores to zero. This does not solve cold BGS. The unshifted exact threshold ceil(m/2) is known nonzero on the explicit infinite subsequence 0ebb4245, not here asserted nonzero on all levels.

## 1. Uniform bare front formula at moving thresholds

Use the original below- as well as above-half physical combinatorial bookkeeping 7ad4a4f520e016cb9f3a53bd8bff548417e68daf79f5bc6a57d10a42d879a09b, combined with the explicit bare substitutions in 0ebb424505c625b28aca0f62d34a1016346310d4d25d416e3ab996e765919b96 §§1–3. In particular for all signed integers q with |q|≤C_0 log(3N), q≡m mod 2 and any fixed C_0,

    Re U(m,(m+q)/2;0) = −(4m²/(π² N²)) Σ_{d≥1} K_{d,N} J_d(q) + O_{C_0,M}(N^−M),       (2)
    J_d(q)=Σ_{v∈Z}H(λ^{T_d−v})H(λ^{T_d−(d+q)+v}),
    H(z)=∫_{z/λ}^z (sin t)/t dt,     T_d=log_λ(A c_d N), c_d=(1−λ^−d)^−1.

The following points matter in extending the bare formula rather than postulating it. At thresholds slightly below half, one offset can contain two qualifying maximal flags, never three for l≥.49m. First retain its full **existence indicator** q_a, not multiplicity of flags at that offset. Its Fourier norm is polynomial by the ordinary one-flag mask bound and degree-two Boolean formula on that one offset, so the bare proper-root removal in 0ebb4245 still applies. The bare full one-offset sum is exactly zero by the already verified radical/blank argument. On configurations with ≤2 macroscopic flags the identity 1_union=Σ_a q_a−#pairs at DISTINCT offsets remains exact, including two flags at a single offset. At ≥3 flags or for pairs with a large shared arc the d224f2b7/2292b08a signed overbooking reduction holds in the bare model by the free/same-sign Gaussian caps and genuine higher-star cost verified in 0ebb4245 §1. It applies to polynomially bounded statistics on the whole half-sized list. The near-half two-window formulas for *prescribed* flag products did not require their individual lengths to be ≥half. Counting the integer k with k+r≥l and m−k+s−d≥l gives the coefficient (r+s−d−q+1)_+ and the convolution shown. All of these statements hold on the same distinct primitive geometries with the specified nonzero full-circle convention.

Enlarge the logarithmic box as in 0ebb4245 §2, here also beyond the constant C_0. For a finite cutoff R the cumulative endpoint function is F_d(max(v,−R))−F_d(R+1) if v≤R, zero otherwise. For v<−R its difference from the untruncated F_d(v) is negligible by |H(z)|≤C/z on that high-frequency side and by the low-frequency tail at R+1; the finite interacting range has only O(R+|q|) terms. The infinite omitted tails at v>R or d+q−v>R are summable by their low-frequency geometric bound, uniformly in q. For d>R use |d+q−2T_d|≥d−|q|−2 log_λ(CN) and the uniform geometric convolution and K_{d,N}≤C(1+d)^2. Taking R sufficiently large for C_0,M proves (2) to every prescribed inverse power. The real part is taken to make the determinant and its later specialization unambiguous.

## 2. Choose a nearby valuation spike on EVERY large level

Write T=log_λ(AN) with the fixed A>0 from the actual two bare annuli. Take D=5·41^j the largest number of this form not exceeding 2T. Then 2T/41<D≤2T, j≥1 eventually, and n≫j. In particular D≍log N and K_{D,N}=41^{2(j+1)}≍D². Fix B sufficiently large as in the positive-tail bound (6) of 0ebb4245. For each desired parity choose q_0 the nearest such integer to 2T−D+B (break a tie downward). Then

    q_0=2T−D+B+ε,       |ε|≤1,      D+q_0−2T_D=B+O(1).

Choosing fixed B first ensures J_D(q_0)≥b_B>0 uniformly. The uniform two-sided majorant for *every* slip gives, for every integer u,

    |J_d(q_0+u)| ≤ C_B exp(−c |d−D+u|).                                          (3)

This follows from (1+|L|)λ^−|L| at L=d+q_0+u−2T_d since |T_d−T| is uniformly bounded. All constants here are independent of j,N. Choose Δ even and large enough that 2C_BΣ_{v≥1}exp(−cΔ v)<b_B/8. In each row of (1) the contribution of the D-spike to all OFF-diagonals of the rescaled bare matrix has absolute sum ≤b_B K_{D,N}/8, irrespective of how many shifts are allowed. Its own diagonal is ≥b_B K_{D,N} in the normalization of the SUM in (2), preceding the overall minus sign.

The irregular smaller divisibility peaks must be summed, not bounded pointwise then multiplied by the number of columns. For integer 1≤L<41^j and e≠0 in |e|≤L, if 5 divides D+e then v_41((D+e)/5)=v_41(e), since e is not divisible by 41^j. Otherwise K_{D+e,N}=1. Consequently

    Σ_{1≤|e|≤L} K_{D+e,N} ≤ C Σ_{1≤r≤L}41^{2v_41(r)} ≤ C' L².                    (4)

For the second inequality dominate by Σ_{a≤log_41 L}41^{2a} floor(L/41^a)≤(41/40)L², absorbing both signs and the fixed factor 41². Outside this region the global bound K_{D+e,N}≤C(1+|e|)^2 for e≠0 from 0ebb4245 §3 is still available. Let k be positive and 2kΔ<41^j. For any one row, summing (3) over all its columns bounds the total non-D contribution (INCLUDING its diagonal) by

    C_B Σ_{e≠0,D+e>0} K_{D+e,N}
                       exp(−c' dist(e,[−kΔ,kΔ]))
          ≤ C'_B ((kΔ)^2+1).                                                      (5)

Indeed summing exp(−c|e+Δ(i−j)|) over the Δ-spaced points costs a fixed geometric constant times the displayed distance factor. On |e|≤2kΔ apply (4). Outside, dist≥|e|/2, so the absolutely summable quadratic bound suffices. Now choose k=floor(ε_B D/Δ), with fixed ε_B>0 small enough both for 2kΔ<41^j=D/5 and for (5) ≤ b_B K_{D,N}/8 at large N. We have k≥c log N and all queried |q|≤C_0 log(3N) for a fixed C_0. The polynomially negligible errors in (2) summed over each row still tend to zero. Each scaled bare real matrix has its absolute diagonal strictly larger than the total absolute off-diagonal entries, with a positive margin ≳_B D². In particular it is invertible: in any alleged null vector test the equation at a component of largest absolute value. The actual *bare* centered scalar has fixed negative sign with magnitude ≍(m/N)^2 D².

## 3. Exact specialization of determinant, not stability at a tiny nonlinear kick

At each fixed N,m every entry of (1), continued in the prescribed coupling variable on the fixed hard label set, is a finite sum of exp(i t α) with real algebraic frequencies and algebraic coefficients, including the real-part operation. This is TRACE1958 §1 as applied and checked in 0ebb4245 §4. The determinant, of whatever finite order k_N, belongs to the same ring by finite sums/products (there is no bound claimed on its height or number of terms). Its bare value is nonzero by strict diagonal dominance. Thus at the actual nonzero algebraic τ it cannot be exactly zero by Lindemann–Weierstrass. The same applies to the actual diagonal and to a nonempty nonnegative algebraic sum of the signed central thresholds over clocks by the strictly common bare sign. A purported recurrence of order <k on all the 2k−1 indexed values would give a nonzero common linear combination of the corresponding k columns, contradicting invertibility regardless of the coefficient field. This is not a transfer of an inequality, magnitude, numerical conditioning, or the bare determinant sign to τ.

The earlier moving-front theorem proves a common normal profile up to superpolynomial errors between different clocks. This exact-rank result deliberately uses one physical m per matrix, rather than assuming exact ranks survive such errors. It enforces many distinct linear degrees of freedom of the literal unmarked threshold responses while leaving open their coarse scale, universality and whether an approximate short recurrence can describe a desired precision.

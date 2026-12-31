# Exact finite harmonic mean generator on the complete unmeasured two-hole residual

Let N>=2, S={0,...,N−1}. The cot-level gauge-free rank-one central generator J, with Haar complex unit vector and angular measure dφ/(2 sin²(φ/2)), acts on a neutral irreducible character χ_A by −2π E|W| χ_A, where W is the first-coordinate integer weight under the dimension-normalized character distribution. This follows by central averaging and Fejér's identity; the odd principal-value part vanishes by neutrality. Here no ensemble is used for U itself. The angular normalization follows dz=−dφ/(2 sin²(φ/2)) for z=cot(φ/2).

**Exact theorem.** Every complete two-hole signed block E_{M,n} of the original full positive ratio (M>n>=1, M−n<N) satisfies

    J E_{M,n} = −4π Mn/[N(M+n)] E_{M,n}.                      (1)

The formula is exact even in the low-clock seam and at arbitrary large total clock, not a termwise asymptotic.

## 1. Elementary branching calculation

For any strictly increasing integer N-set A the normalized character on diag(z,1,...,1) equals

    f(z)=(N−1)!/(z−1)^(N−1) sum_{a∈A} z^a / prod_{b∈A,b≠a}(a−b).

Indeed expand the Weyl alternant in the first variable, conflate the other N−1 variables to 1, and divide by the dimension Δ(A)/Δ(S). The cofactor ratio is the signed reciprocal product displayed above; the ground-set sum equals (z−1)^(N−1)/(N−1)! by the binomial theorem, fixing sign and normalization. This argument includes negative exponents (Laurent polynomials), and is valid by continuity at confluent roots. The coefficients f(z)=sum_w P(W=w)z^w are nonnegative and total one because the character is the trace of the unitary representation restricted to this coordinate subgroup. Neutrality of A gives E W=0, since the total weight is zero and permutation symmetry makes every coordinate's mean equal.

Consequently g(z)=(f(z)−1)/(z−1)^2 is a Laurent polynomial and E|W|=2[z^−1]g(z). In fact expand (z−1)^−2 at zero: the coefficient of z^−1 contributed by z^w for w<0 is −w; nonnegative powers contribute zero. Since E W=0 this proves the formula without singular integrals.

Now let A=(S minus {i,i+d}) union {i+M,i−n}, with d=M−n in [1,N−1], i+M>=N, i−n<0. There is exactly one negative exponent v=i−n=−D, D>=1. Therefore the only term relevant to [z^−1]g is that exponent in the preceding alternant. The coefficient from z^−D (z−1)^−(N+1) is (−1)^(N+1) binom(N+D−1,D−1). The denominator at v has sign (−1)^(N−1), and its absolute value is

    (M+n) prod_{s=0}^{N−1}(D+s)/(nM),

because the deleted two factors D+i and D+i+d are n and M, and the added upper exponent differs from v by M+n. Thus cancellation of the rising factorial gives

    (N−1)! binom(N+D−1,D−1) nM /
          [(M+n) prod_{s=0}^{N−1}(D+s)] = nM/[N(M+n)].

Multiply by two and by −2π to obtain (1). The expression is independent of the two holes' translation i, so it survives the entire signed block without any absolute bound on the individual character amplitudes.

## 2. Exact joint spectral radial operator; anti-reciprocal grouping stays exact

Use the repository's complete positive-ratio expansion (native_full_positive_ratio_finite_hole_character_cancellation.md, equation 4). Let a,b be positive with a<b, x=exp(−2b/N), y=exp(−2a/N), and write

    W_N(a,b)=(Z−Z_CUE,N)/(N² k_N)
             = N^−2 sum_{M>n>=1,M−n<N} E_{M,n}(x^M y^n−y^M x^n).

Every sum and radial derivative is absolutely convergent at fixed N: there are finitely many i and d, and Weyl dimensions grow polynomially in M+n for fixed N. Thus (1) gives the EXACT operator identity

    J W_N(a,b) = −2π integral_0^∞ ∂a∂b W_N(a+t,b+t) dt,
    (∂a+∂b) J W_N = 2π ∂a∂b W_N.                         (2)

The mixed derivative factor is 4Mn/N², and integrating the translation gives N/[2(M+n)], hence there is no correction term. Equivalently, on each signed block the Dyson microscopic heat multiplier is exp(−c s Mn/N²) in the corresponding conventional clock s and J is proportional to the diagonal resolvent of its generator. These two generators commute. Crucially, every exact signed cancellation obtained by complementing M and n is preserved: their multipliers are identical before and after the complement. No uncontrolled compact termwise error occurs.

This also gives a finite exact cross-check on the line wave generator: since N² k_N tends to 4 a²b²/(b²−a²), the radial variables h=b−a, H=b+a have W_N proportional in the limit to [(H²−h²)^(−2) (Z−Z_CUE)] times hH. This explains why a diagonal radial integration followed by a first derivative produces the radial wave operator in the line formula, but (2) alone is a finite identity and does not assume any convergence of differentiated native sums.

## 3. Native W6 implications and precise open seam

For the minimal clock p=n, maximal complementary clock q=M, the exact generator weight is 4π pq/[N(p+q)], bounded by 4π p/N. Thus the low-clock seam is linearly suppressed even when q is of order N; contrast with a plain bounded nonzero weight at p/N=0. In particular this exact multiplier preserves every W6 reflection grouping at the two-hole block level, and the full signed residual (not only a pointwise truncated character) transforms exactly by (2). The native projected primitive match converges to the finite Haar positive-ratio reference by TRACE2464; that reference is identically killed by a central generator acting on the Haar law. One must not differentiate its pointwise convergence without locally uniform analytic bounds, or assert term-by-term matching of its individual E blocks based only on the ratio theorem. The remaining unmatched signed expression still has all its original character coefficients, now with the explicit harmonic mean weight.

The low-clock factor alone is not a native B bound: an arbitrary U can have |p_m/N| of order one for many m, so a linearly vanishing weight is inadequate without a sum estimate. Likewise reflection symmetry only preserves the exact old cancellations; it does not force any additional cancellation between distinct blocks. The actual literal weighted sum, or a native bound on its zero-band defect, remains open. Formula (2) is an exact smooth signed transfer suitable for applying radial positivity or uniform analytic estimates; it does not itself solve J2.

Classical context: Weyl alternants and one-coordinate branching are standard representation theory; the result here is the explicit finite harmonic mean specialisation and its use for all signed two-hole ratio coefficients. The proof does not rely on an external branching asymptotic or on a phase ensemble.

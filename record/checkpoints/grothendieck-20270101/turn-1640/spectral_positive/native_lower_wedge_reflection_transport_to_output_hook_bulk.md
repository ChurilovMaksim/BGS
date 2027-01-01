# Exact native lower-wedge reflection transport to the output hook bulk

**Result (finite Ward identity, no native estimate).** Refine the minimal anti-diagonal amplitude formula 2c23445d. On the true raw actual unitary hook Gram, the sum along the moving lower-wedge diagonal of the rationally renormalized quotient reflects and telescopes exactly to the upper anti-diagonal hook bulk at the *single physical output clock* plus a raw diagonal-line remainder. It uses only exact finite self-inversion and marker convolution, preserving all signs. It does not bound that remainder or infer an asymptotic trace law.

Let G_(p,L)=[x^p z^L] (Z_U(x,z,z)−1)/(1−z)^2 be the raw actual hook anti-diagonal sum (p≥1, extend by zero at p=0 or outside nonnegative support). Then Z_(p,L)=[x^p z^L]Z_U =G_(p,L)−2G_(p,L−1)+G_(p,L−2) for p>0, and G_(p,L)=0 for L>2N−2 because one-shore hook degrees≤N−1. Let B_(p,L) be the coefficients of this raw hook Gram divided by R(x,z,z). Exact R inverse of 2c23445d is

    R^-1_diag=1−(1−z)^2 Σ_(u≥1) u x^u z^(u−1).

Hence for p>0,

    B_(p,L)=G_(p,L)−Σ_(u=1)^(p−1) u Z_(p−u,L−u+1),           (1)

where p−u≥1 so no x^0 constant Z included. This follows by the second difference above, with true coefficient support. Fix actual output integer m>N and d=m+1−N≥2. The moving lower-wedge line in 2c23445d is L=N+p−m−1=p−d. Summing (1) on p<m gives

    Σ_(p=1)^(m−1) B_(p,p−d)
     = Σ_(q=1)^(m−1) G_(q,q−d)
           −Σ_(q=1)^(m−2) binom(m−q,2) Z_(q,q−d+1).          (2)

This is exact reindex of u=p−q and Σ_(u=1)^(m−1−q)u=binom(m−q,2), zero supports automatically. For each nonzero coefficient in the second sum with q≥1, original Z self-inverse diagonal reflection is Z_(q,L)=Z_(q+N−L,2N−L). Here L=q−d+1, so reflected clock q+N−L=N+d−1=m, reflected degree L'=N+m−q>N. Thus this second sum equals

    Σ_(L'=N+2)^(2N) binom(L'−N,2) Z_(m,L').

Terms q where original L<0 or L'>2N vanish on both sides; no raw already-reflected ratio double count, simply exact coefficient identity for each paired lower/upper coefficient. Substitute Z_(m,L')=G_(m,L')−2G_(m,L'−1)+G_(m,L'−2). Discrete summation by parts telescopes the quadratic binomial coefficient: coefficient of each G_(m,L) for N≤L≤2N−2 is binom(L−N,2)−2binom(L+1−N,2)+binom(L+2−N,2)=1, where binomial truncated zero for smaller L. Coefficients below N vanish, and G degrees above2N−2 absent. Therefore

    BOX: Σ_(p<m) B_(p,N+p−m−1)
           = Σ_(q<m) G_(q,N+q−m−1) − Σ_(L=N)^(2N−2) G_(m,L). (3)

This reflection transport identifies the exact moving lower-wedge amplitude of the rationally renormalized actual hook Gram with a single raw diagonal line and the upper physical output hook bulk. The classical matched raw comparison need not itself satisfy the unmodified finite self-inverse relation, so (3) is stated for ACTUAL Z_U, not blindly for Z_U−Z_match; matched factor's known exact projected response can be subtracted separately. At output m>N, |Tr U^m|²=Σ_L G_(m,L) by the one-shore marker quotient at 1, so the upper bulk in (3) is genuinely part of the actual physical trace signal, not a removable arbitrary residual. Combining (3) with the other seam/isolated terms of 2c23445d gives another finite native Ward identity, but the raw moving-line remainder and signed seam amplitudes are not bounded by this telescoping. In particular it does not imply the complete unmatched canonical smallness or the ideal Haar connected logarithm support. No native J₂/Sine₂ claim.

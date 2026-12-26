# Arbitrary-degree generator relation congruences and discrete branch phase symmetry

**Registry:** BGS-TRACE-1359.

### Base-label congruence for arbitrary occupation degree

For the literal generator at $N=41^n$, $n\ge1$, use the actual base and tile labels $\beta,b$ of the native Jacobi roots. Every integral affine relation $$\sum_{\beta,b}q_{\beta,b}a_{\beta,b}=0,\qquad
 \sum_{\beta,b}q_{\beta,b}=0$$ obeys the branchwise congruence $$\sum_b q_{\beta,b}\equiv0\pmod{41}
                  \quad\text{for every }\beta .$$ This theorem imposes no bound on occupation degree. In particular every equality between two equally sized occupation sums of degree at most 40 aligns their base-label histograms exactly. At degree comparable to $N$ the counts can differ by multiples of 41; individual-index noncollision is not established by this congruence.

#### Projection modulo the first digit drift.

At $n=1$ full affine independence is already certified by the finite Galois computation. For $n\ge2$, use the direct uniformizer $\pi=\zeta_N-1$, with valuation $v(41)=40N/41\ge1640$, and normalize the roots by $\theta^\pi=(200a-180)/(-49\pi^2)$. This is a common unit scaling of the existing normalization. Translate by $y=1+\pi u$ instead of $1+\eta u$, changing the derivative coordinate by a common unit; the actual gluing and curvature valuations are unchanged. The exact composed translation for base tile index $b$ is $$u_b=\big((1+\pi)^{41b}-1\big)/\pi
        = b\pi^{40}+O_v(81),
 \qquad v(u_b)\ge40 .$$ The binomial expansion here is valid in characteristic 41 to the required precision since $v(41)\ge1640$. Consequently the native joined root satisfies $$\theta^\pi_{\beta,b}=\beta^\pi(0)+\pi^{40}b(\beta^\pi)'(0)
                       +O_v(65).$$ Indeed the base quadratic remainder has valuation at least $80-s_\beta\ge73$, and the first join error is at least $3\cdot41-32=91$; subsequent joins are higher. This holds for every full integer $b$, not merely its lowest digit.

Use two $\mathbb F_{41}$ coordinates of each coefficient in $\mathbb F_{41^2}$ and form the vectors $$V_\beta=(1,[\beta^\pi(0)]_{0:64}), \qquad
 D_\beta=(0,[\pi^{40}(\beta^\pi)'(0)]_{0:64}).$$ The exact residue calculation gives rank $41$ for the value columns, rank $20$ for the drift columns, and rank $61$ for their combined matrix. Thus the value columns are linearly independent modulo the entire drift space. Here the finite calculation uses direct powers of the unique near-one square root of $1+\pi$, not a logarithm truncated at degree 40. Inverses are exact formal unit series. For the translation factor $y=1+\pi u$ the derivatives of $z^k,z^{-k}$ at zero are $k\pi z^k,-k\pi z^{-k}$. Scaled cluster Hensel roots are seeded at precision 18 and lifted by formal Newton iteration to residual precision 72. Their spectral derivative valuations $s_\beta\le7$ guarantee actual root accuracy at least $72-s_\beta\ge65$. The derivative quotient $-\chi_u/\chi_\lambda$ requires input degrees only through $s_\beta+24\le31<72-s_\beta$. The residue arithmetic and ranks have been checked by exact finite field replay.

Writing $C_\beta=\sum_b q_{\beta,b}$ and $M_\beta=\sum_b bq_{\beta,b}$, reduce the normalized exact affine equality through degree 64, appending its affine coordinate. The expansion yields $$\sum_\beta (C_\beta\bmod41)V_\beta+
 \sum_\beta (M_\beta\bmod41)D_\beta=0 .$$ By the quotient rank $61-20=41$, every $C_\beta$ is zero modulo 41, proving the assertion. For $n\ge2$, the same congruence holds even for an integral linear relation without the affine condition: all raw energies reduce to the common nonzero residue $180/200$, so their relation gives $\sum q\equiv0\pmod{41}$; the normalized sum then has valuation at least $v(41)-2>65$, allowing the same reduction and appended coordinate.

#### Exact discrete phase symmetry of scalar-time averages.

For each $n\ge2$, write $z_i(t)=e^{ita_i}$ and let $\omega_\beta$ range independently over the 41st roots of unity, assigned to every eigenenergy in base branch $\beta$. Then for every continuous function $F$ on the finite-dimensional torus, the scalar Cesàro mean exists and satisfies $$\lim_{T\to\infty}\frac1T\int_0^T F((z_i(t))_i)\,dt
 =\lim_{T\to\infty}\frac1T\int_0^T
     F((\omega_{\beta(i)}z_i(t))_i)\,dt .$$ To prove this, it suffices first to take a torus character $F(z)=\prod_i z_i^{q_i}$, $q_i\in\mathbb Z$. Its scalar mean is zero unless $\sum_i q_i a_i=0$, in which case every branch sum is divisible by 41 and the multiplier $\prod_\beta\omega_\beta^{\sum_{i:\beta(i)=\beta}q_i}$ is exactly one. Finite trigonometric polynomials follow by linearity and general continuous functions by uniform approximation. Thus independent 41st-root phases on the 41 base branches may be inserted into the scalar-time average at *arbitrary* occupation degree. This discrete symmetry does not turn the scalar mean into independent individual phases and does not change or average the prescribed literal coupling.

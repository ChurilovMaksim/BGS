# Native reciprocal Schur radial entropy and logarithmic terminal collar

For the literal physical U_N, zero characteristic, fixed tau=10^-80, N=41^n, set D(z)=det(I-zU_N)=sum c_j z^j, p_m=Tr U_N^m. Fix a compact interval I=[a_0,a_1] in (0,infinity), r=exp(-a/(2N)), x=r². All estimates below are uniform for a in I. The positive radial logarithmic energy is E_N(a)=sum_{m>=1} x^m |p_m|²/m, and the complete unmarked positive Abel energy is mu_N(a)=sum_{m>=1} x^m |p_m|²/N². No averaging of the physical pin is introduced.

There is a finite positive reciprocal measure dnu=|D(r e^{it})|^-2 dt/(2pi). Its monic OPUC have reversed polynomials Q_d with Q_0=1 and Q_N=D(rz). Write b_d=[z^d]Q_d and ell_d=-log(1-|b_d|²), d=1,...,N. Thus -b_d is the standard Verblunsky parameter of index d-1; all results use only its modulus. Then
\[
E_N(a)=\sum_{d=1}^N d\ell_d(a),\qquad
\log H_N(a)=\sum_{d=1}^N\ell_d(a),\qquad
H_N(a)=\int|D(r e^{it})|^{-2}\frac{dt}{2\pi}.
\tag{1}
\]
The universal last reflection satisfies ell_N=-log(1-e^-a). More significantly, there is c>0 independent of N and a such that K=floor(c log N) obeys
\[
\max_{N-K\le d<N}|b_d(a)|\le C N^{-3/4},\qquad
\sum_{d=N-K}^{N-1}d\ell_d(a)=O(N^{-1/2}\log N).
\tag{2}
\]
This is an actual native, uniform-in-radius pressure-prefix theorem, not an ensemble comparator. In particular every order-N excess above the exact clock logarithmic energy is supported on Schur elimination depths exceeding K. The proof does not estimate those deeper coefficients. The reciprocal measure depends on a; it is not the random cyclic-vector spectral measure on the original eigenangles.

## 1. Exact radial entropy and reflection recursion

The zeros of D(rz) lie strictly outside the unit disk, and its reciprocal has a convergent analytic power series there and on a neighborhood of the closed unit disk. Put Q^*(z)=z^d overline{Q(1/overline z)} for a polynomial of degree parameter d. The monic polynomial Phi_N=Q_N^* has squared nu norm exactly 1 and is orthogonal to z^j, j<N: their inner product is the circle mean of z^(N-j)/D(rz), zero by analyticity. Thus Q_N is exactly the reversed monic orthogonal polynomial of degree N. All lower monic orthogonal polynomials exist uniquely, by the strictly positive continuous weight.

The standard backward finite recurrence follows directly from orthogonal projection:
\[
 Q_{d-1}=(Q_d-b_d Q_d^*)/(1-|b_d|^2),\qquad
 \sigma_d=\sigma_{d-1}(1-|b_d|^2),\quad
 \sigma_j=\|\Phi_j\|_{L^2(\nu)}^2.
\tag{3}
\]
Indeed Phi_d is z Phi_{d-1} plus a scalar multiple of Phi_{d-1}^*: both are orthogonal to z,...,z^(d-1), and the difference is a polynomial of degree at most d-1 in that one-dimensional orthogonality space. The constant term of Phi_d is overline{b_d}, while Phi_{d-1}^*(0)=1, so that scalar is overline{b_d}. Reversal yields Q_d=Q_{d-1}+b_d z Phi_{d-1}. Subtraction in (3) follows by conjugate reversal. The decomposition z Phi_{d-1}=Phi_d-overline{b_d}Phi_{d-1}^* is orthogonal since Phi_d is orthogonal to all degrees less than d, proving the norm relation and |b_d|<1. Hence sigma_N=1 implies sigma_j=prod_{d=j+1}^N (1-|b_d|²)^-1. Gram-Schmidt gives det T_N(nu)=prod_{j=0}^{N-1} sigma_j. The exact reciprocal Toeplitz determinant identity (same Heine/Schur Cauchy identity as the independent global secular Gram theorem) is
\[
\det T_N(\nu)=\prod_{i,j=1}^N(1-x\lambda_i\overline{\lambda_j})^{-1}=\exp E_N(a),
\]
where lambda_i are the eigenvalues with multiplicity. For completeness, the Heine integral is the Haar U(N) integral of the product of reciprocal determinants with arguments r lambda_i and their conjugates. Expand each by the Schur Cauchy identity, integrate by Schur orthogonality, and sum by Cauchy again. Absolute convergence on the circle follows for r<1. This gives (1), since sigma_0=H_N. No normalization of nu is required.

The constant term of each Q_d is 1. Unitarity gives c_{N-j}=c_N overline{c_j}, |c_N|=1, and b_N=c_N r^N. In particular the first elimination has explicit coefficients
\[
 [z^j]Q_{N-1}=c_j r^j\frac{1-r^{2(N-j)}}{1-r^{2N}},
 \qquad 0\le j<N.\tag{4}
\]
For j=N-1-s its magnitude is bounded by C(s+1)|c_{s+1}|/N, uniformly on I. For low j it is at most C|c_j|.

## 2. Uniform native bound after logarithmically many backward steps

The actual W6 pressure-prefix bound TRACE-632, physical_native_raw_clock_pressure_prefix.md, equation (C4), gives |p_m|<=C exp(Pm) for 1<=m<q=floor(log N/P), P>0. Choose fixed R=e^(-P-1) and rho=R/2. For every j<q, the Newton generating identity gives
\[
 c_j=[z^j]\exp\left(-\sum_{m=1}^{q-1}p_mz^m/m\right).
\]
The truncated exponential has modulus at most exp(C sum_{m>=1} e^-m/m)=C_0 on |z|=R. Thus |c_j|<=C_0 R^-j for j<q, and sum (j+1)|c_j|rho^j over any range j<q is bounded by a constant independent of N. This is the only native asymptotic input.

Let K=floor(c log N)<q-2, with c to be decreased. For d=N-i, 1<=i<=K, define
\[
 L_i=\sum_{j=0}^{K-i}|[z^j]Q_d|\rho^j,\qquad
 H_i^\sharp=\sum_{j=0}^{K-i}|[z^{d-j}]Q_d|\rho^j .
\]
These are two coefficient edges of the true secular eliminant, not the Hardy norm H_N. Equation (4) and the pressure coefficient bound imply L_1<=M, H_1^sharp<=M/N, with M>=1 independent of N,a. Since |b_d|<=H_i^sharp, (3) gives for i<K,
\[
 L_{i+1}\le\frac{L_i+(H_i^\sharp)^2}{1-(H_i^\sharp)^2},\qquad
 H_{i+1}^\sharp\le
 \frac{H_i^\sharp(1+L_i)}{\rho(1-(H_i^\sharp)^2)}
 \tag{5}
\]
whenever H_i^sharp<1. For the second inequality the shifted high edge uses coefficient degree d-1-j, whose rank from the old top is j+1; the reflected low edge uses j+1 as well, hence precisely rho^-1. For the first inequality low rank j is paired with top rank j and no shift. All required ranks are at most K-i.

Choose A=2(1+2M)/rho and c>0 sufficiently small that c log A<=1/4 and c<1/(2P). Inductively L_i<=2M, H_i^sharp<=M A^(i-1)/N<=M N^-3/4: under this high bound the first inequality in (5) gives L_{i+1}+1<=(L_i+1)/(1-M² N^-3/2), so for K=O(log N) its total inflation factor is 1+O(N^-3/2 log N). This closes the low bootstrap for all large N. The denominator in the second inequality is at least 1/2, closing the high bootstrap. This includes the edge with K-i=0 at i=K, so |b_d| obeys (2). For large N, -log(1-|b_d|²)<=2|b_d|², giving the energy bound in (2).

## 3. Fixed backward depths recover the literal low traces

For every fixed integer i>=1, a stronger complex statement holds uniformly on I:
\[
 N b_{N-i}=-\eta_N(a)\overline{p_i}+O_i(N^{-1}),\qquad
 \eta_N(a)=c_N\frac{a e^{-a/2}}{1-e^{-a}}.
\tag{8}
\]
All low secular coefficients at fixed rank are uniformly bounded by the pressure estimate. At the first step, (4) gives
\[
 N[z^{N-1-j}]Q_{N-1}=\eta_N(a)(j+1)\overline{c_{j+1}}+O_j(N^{-1}),
 \quad [z^j]Q_{N-1}=c_j+O_j(N^{-1})
\]
for fixed j. At each subsequent fixed-depth elimination, the low coefficients remain c_j+O(N^-1) by (3), and the top coefficients remain O(N^-1). In the leading high coefficient, divide by the nonzero \eta_N(a), bounded away from zero on I, and multiply by N. Formula (3) then changes the high-rank generating series F into (F-F(0)C)/z, up to O(N^-1) in each fixed rank, where C(z)=sum_{j>=0} overline{c_j}z^j. The initial series is C'(z). Consequently extraction of successive constants is ordinary power series division of C' by C, whose coefficient at degree i-1 by the Newton identity is -overline{p_i}. This proves (8) with only finitely many bounded coefficients at each fixed i. In particular a finite nonzero protected trace does imprint the terminal radial Schur reflection, but contributes only on the unnormalized scale O(N^-1) to (1). It does not produce order-N excess there.

## 4. Exact consequence for the global secular Gram radial variation

Use the global actual secular Gram determinant identity
\[
 f_N(a)=N^{-1}\log\det{\cal G}_N(e^{-a/N})
 =\log(1-e^{-a/N})+\frac2N\sum_{j=1}^N\log|c_j|+\frac{E_N(a)}N
\]
when no c_j vanishes. The radial differences below have the same direct meaning even if some c_j vanish: subtract the shared secular-product term, or use (1) directly. Write
\[
 B_N^{\rm deep}(a)=\frac1N\sum_{d=1}^{N-K-1} d\ell_d(a)\ge0.
\]
Then uniformly on I,
\[
 \frac{E_N(a)}N=-\log(1-e^{-a})+B_N^{\rm deep}(a)+O(N^{-3/2}\log N).
 \tag{6}
\]
Since E_N'(a)/N=-mu_N(a) exactly, for a<b in I,
\[
 \int_a^b\mu_N(t)dt=
 \log\frac{1-e^{-b}}{1-e^{-a}}+B_N^{\rm deep}(a)-B_N^{\rm deep}(b)
 +O(N^{-3/2}\log N).\tag{7}
\]
This is an exact finite elimination mechanism for the normalized radial variation, with a negligible entire terminal pressure collar. No termwise derivative of the error is needed. The clock baseline corresponds to all b_d=0 for d<N.

Equation (1) also gives E_N/N<=log H_N; thus a genuine uniform reciprocal Hardy bound H_N(a)<=C_a at the actual Planck radius would suffice for positive Abel tightness at slightly larger a, via monotonicity of mu_N and integration over a fixed interval. But the known positive reciprocal contour weighted tails in TRACE-2243 are controlled by the inverse derivative mass Z=sum |P'(lambda_j)|^-2 rather than an absolute bound on H_N. They yield H_N(a) <= C_a N Z by geometric summation of its dyadic frequency estimates (including the low block beginning at N/2); no O(1) bound on N Z is known. The unitarity-consistent W6 pressure-prefix bound supplies (2), not the deep Schur budget. Equations (6)-(7) precisely isolate the remaining radial target without imposing a false all-Gram near-isometry condition. It remains open whether B_N^deep(a)=O(1) for the actual pin, or whether its radial variation approaches the CUE value.

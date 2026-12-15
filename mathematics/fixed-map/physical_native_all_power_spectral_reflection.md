# Exact spectral reflection exclusion for all nonzero powers

**BGS-TRACE-779.** Let N≥3 be odd with N≠7. For every nonzero real algebraic t and integer m≠0, the eigenvalue multiset of the actual unchanged U_N(t)^m, where U_N(t)=exp(it A_N) M_N, is not invariant under λ↦η overline(λ) for any η on the unit circle. This is equivalent to excluding a unitary conjugating U_N(t)^m to a scalar multiple of its adjoint, and an antiunitary conjugating it to a scalar multiple of itself. An ordinary antiunitary reversor taking a unitary to its adjoint is not excluded: such a reversor exists in its own eigenbasis. The result gives no quantitative asymmetry, infinite-subsequence gap in the form factor, or random-matrix symmetry class. The fixed physical t=N·10^(-80) meets the algebraic hypothesis.

Previously the first Pell return and its powers have this exclusion by a [different exact obstruction](physical_first_pell_exact_spectral_reflection_obstruction.md). The argument here works with every clock on every odd N, not only return clocks. At N=7 all clocks actually have a reflection, as recorded below.

## 1. Analytic identity forced by a projective reflection

Center A_N by its scalar mean, writing H=A_N−(Tr A_N/N)I. At each real time this is only an overall spectral rotation, so it leaves the property at issue invariant. The mean is zero for N>9 by finite Fourier support. The eigenvalues and entries of H and M_N are algebraic. Assume a reflection of the mth power at t=t_0, m>0. The determinant equality in the centered convention gives η^N=(det M_N)^(2m), so η is algebraic. Put E_k(z)=Tr(∧^k[(exp(izH)M_N)^m]) for 1≤k≤N. Each is an entire finite exponential polynomial with algebraic coefficients and real algebraic frequencies, even if H has repeated eigenvalues. Reflection gives E_k(t_0)=η^k overline(E_k(t_0)). Group equal frequencies of E_k(z)−η^k overline(E_k(overline(z))): their exponents at t_0, namely i t_0 times the grouped frequencies, are distinct algebraic numbers. [Lindemann–Weierstrass, Popescu Theorem 3.2](https://arxiv.org/pdf/2306.14352v2) implies all coefficients vanish. In particular with p_m=E_1,
$$
  p_m(-is)=\eta\,\overline{p_m(is)}\qquad(s\in\mathbb R).
$$

For the following sufficient criterion let a_min and a_max be the extreme real eigenvalues of H (equal to A_N's when N>9). Suppose a_min is simple with normalized eigenvector v_min and d=⟨v_min,M_N v_min⟩≠0. In that eigenbasis expanding the cyclic trace gives, as s→+∞,
$$
  p_m(is)=d^m e^{-sm a_{min}}(1+o(1)),qquad
  |p_m(-is)|\le N e^{sm a_{max}}.
$$
Only the all-minimum cyclic tuple contributes the leading exponent; all others are separated at this fixed N and fixed m. Since |η|=1, a_max<−a_min contradicts the identity. No exponent bound uniform in m or N is required for this exclusion at every finite pair N,m. Negative powers follow by taking inverses.

## 2. The actual extreme is separated and simple on the seven-divisible tail

Write the diagonal and upper bond as prescribed:
$$
v(q)=\cos(14\pi q)-1/10+r(q)(1/10+\sin(2\pi q)/100),\quad
r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)),\quad
b_x=e^{-i\alpha}r((x+h)/N)/200,
$$
with h=2^(-1) mod N and the midpoint taken modulo N. We have v≤.9 and |b_x|≤.02, so Gershgorin gives a_max≤.94.

Now suppose 7|N, N≥49, and put L=N/7. Since L is odd, at any site \(t_q=\cos(14\pi q)\ge t_*=-\cos(\pi/L)\), with equality at \(q_*=.5+1/(2N)\). At that site
$$
 v(q_*)\le t_*-.1+.22(1-\cos(\pi/N))<-.94.
$$
Indeed \(L\ge7\), \(N\ge49\) and \(1-\cos x\le x^2/2\), with \(\pi<22/7\), give the strict rational bound. Thus \(a_{\min}<-.94\) and \(a_{\max}\le .94\).

The seven bonds vanish at (x+h) mod N in (N/7) Z/NZ. Their **physical** midpoints (x+.5)/N are therefore .5+j/7 modulo one. Five of the seven open chains lie outside circular distance 1/7 from .5. For their coordinates \(c=\cos(2\pi q)>-2/3\), using \(\cos(2\pi/7)\le1-18/49+54/2401<2/3\). Consequently
$$
 v(q)\ge t_q-.1+.03(1-t_q)\ge t_*-.1+.03(1-t_*).
$$
There, Gershgorin gives a lower bound \(t_*-.1+.03(1-t_*)-.04>v(q_*)\): \(1-t_*\ge 1.5\) for \(L\ge3\), while \(.22(1-\cos(\pi/N))<.005\) for \(N\ge21\). Thus the minimum is not in those five chains. The two chains incident on .5 are exchanged by x↦−x mod N; their hopping moduli agree because raw r at the modular midpoint is even under this reflection. Independent diagonal phase gauges make all internal bonds negative real. For .5<q<.5+1/7 the actual v(q)−v(1−q)=.02 r(q) sin(2πq)≤0, strictly negative at the site nearest .5 (since N>7). The reflected diagonal of the left chain is therefore pointwise at least that of the right and strictly larger at one site. The lowest eigenvector of an irreducible real path with negative bonds is strictly positive by Perron–Frobenius (shift its negative by a scalar); use the left ground state in the right Rayleigh quotient to obtain a strict comparison. The right chain has a simple lowest eigenvalue and it gives the unique global a_min.

## 3. Its diagonal cat matrix element cannot vanish even on the seven tower

Apply the rank-one portion of the FM-008 local p-adic argument *inside the unique minimizing chain*, without making any assertions about the other six chains' eigenvalues or their metaplectic block coupling. Fix a valuation over the Gaussian prime 1+2i with v_5(5)=1. With B=1000 A_N, each internal upper entry is b'_j=(-3-4i)r_j, lower entry c'_j=(-3+4i)r_j, so their valuations are v_5(r_j) and 2+v_5(r_j). The nonzero Laurent value r_j=−(z^7−1)^2(z+1)^2/(4z^8) has 0≤v_5(r_j)≤1/2: z^7≠1 internally; if z^7 has a nontrivial prime-to-five part then 1−z^7 is a unit, otherwise its valuation is at most 1/4; z+1 is always a unit at 5 for odd-order z. The diagonal B entries have valuation ≥1.

Take σ of valuation −3/4 and D real-index diagonal normalized by D_0=1 and D_(j+1)=D_j/(σ b'_j). Entries of D have strictly increasing valuations, by increments in [1/4,3/4]. The integral matrix B'=σ D^-1 B D reduces to the single upper nilpotent shift. Its eigenvalue for v_min is integral and reduces to 0; scale a right and left eigenvector in that algebraic extension to primitive integral vectors. On reduction they are nonzero multiples of e_0 and e_last^T, respectively, since these are the one-dimensional kernels of the reduced shift and its transpose.

In the restricted cat matrix M_block, every raw entry is a root of unity times N^(-1/2), so all valuations are equal. Consequently D^-1 M_block D has the unique least-valuation entry at (last,0); after rescaling by that entry it reduces to E_(last,0). Contraction with the two primitive eigenvectors is a unit after this rescaling. Undoing the phase gauges (which were used only for the Rayleigh comparison) is unnecessary: B' was formed directly in the original coordinate basis. Undoing D gives a nonzero contraction of the true left/right eigenvectors with M_block. For the actual Hermitian A_N their left and right eigenlines correspond by Hermitian adjunction, so this is d≠0 up to nonzero normalization. The eigenvector is supported in the minimizing chain, and using M_block in this matrix element is exact. This proof survives 5-adic ramification and applies without a cross-chain simple-spectrum theorem.

## 4. Every remaining odd dimension (except 7): nonzero centered cubic with complete extreme flags

For 7∤N, [FM-008](frozen_algebraic_spectral_simplicity.md) proves that A_N is simple and all principal minors of M_N in its eigenbasis are nonzero. For N=21 and N=35, use the [maintained exact finite spectral-pivot certificates](finite_seven_spectral_pivots.md): simple A_N and all decreasing-order leading minors are nonzero. The increasing-order leading minors are also nonzero: Jacobi's complementary-minor identity for a unitary identifies a principal minor with det(M_N) times the conjugate of its complementary principal minor. Thus both orders meet the large-imaginary-time argument of FM-008 §4.

Order the centered eigenvalues \(a_1>\cdots>a_N\). At \(s\to+\infty\), the respective ordered eigenvalues of \(e^{sH}M_N\) and \(e^{-sH}M_N\) have moduli \(e^{s a_j+O(1)}\) and \(e^{-s a_{N+1-j}+O(1)}\); the known Rouché argument gives separated exact nonzero leading factors. For each k the term of largest modulus in the kth exterior trace of the mth power is the unique product of the top k powered eigenvalues. The full identities \(E_k(-is)=\eta^k\overline{E_k(is)}\) from §1 give
$$
 \sum_{j=1}^k a_j=-\sum_{j=1}^k a_{N+1-j}quad(1\le k\le N).
$$
Consequently the centered generator spectrum must be centrally symmetric, hence \(\operatorname{Tr}H^3=0\).

For N>27, the cubic diagonal contribution is exactly the Laurent constant (-273/20000): the Fourier degree of \(v^3\) is at most 27, so the cyclic quadrature is exact. Trace expansion on the cyclic Jacobi graph gives
$$
 \tfrac1N\operatorname{Tr}H^3=\tfrac1N\sum_x v_x^3+
   \tfrac3N\sum_x |b_x|^2(v_x+v_{x+1}).
$$
The second term has magnitude ≤(3·2·1.1·.02^2=33/12500), too small to cancel the negative constant. One exact Laurent computation: write \(v=v_e+i s_e\), using formal Laurent variable z, \(v_e=\cos(7q)-1/10+r/10\) with cosine denoting the Laurent factor \((z^7+z^{-7})/2\), and \(s_e=r(z^{-1}-z)/200\). The inversion-odd terms have zero Laurent constant; \([z^0]v_e^3=-27/2000\) and \([z^0](v_e^3-3v_e s_e^2)=-273/20000\).

For the 12 remaining odd N in 3≤N≤27 except 7, compute the same formula with \(v_x\) centered by its exact mean. At N=3 the only additional closed walks go around the whole circle and have zero weight because one bond vanishes. The rational-cyclotomic expression has nonzero reduction for the 12 prime-field witnesses in the companion exact replay; a primitive Nth root and a square root of −1 specify a well-defined reduction of the coefficients, with 2, 5 and N units. This certifies \(\operatorname{Tr}H^3\ne0\) for all twelve. The cases covered by this argument, together with the tail in §§2–3, exhaust all odd N≥3 other than 7.

At N=7, A_7=.9 I and the bare cat has cube-root multiplicities (3,2,2) up to common scalar rotation, as in the maintained exact exceptional-seven proof. Hence all its powers retain a spectral reflection (scalar if the power is a multiple of three).

[Exact finite verification and scope](../../evidence/research/20261215_all_power_spectral_reflection/README.md).

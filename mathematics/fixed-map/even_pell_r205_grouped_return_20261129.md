# A second finite even-dimensional gap at the literal coupling

2026-11-29. Use the canonical even model \(U_N=e^{itA_N}M_N\), \(t=N\tau\), at the fixed literal coupling \(\tau=10^{-80}\). For \(N=2u_{205}\), the exact bare projective period is \(T=410\), and the random-origin unit unfolded window is empty with probability above \(0.42\). Finite Haar CUE at the same size gives void probability below \(0.182\), as shown below. The dimension is about 5.8 times the earlier even certificate at \(2u_{203}\). This is a finite statement. [Earlier certificate](even_pell_return_void_certificate_20261129.md) [Finite CUE Fredholm determinant](https://arxiv.org/pdf/1604.08399)

## Return bound

Write \(A_j=M_N^j A_N M_N^{-j}\), \(B=\sum_{j<T} A_j\), \(M_N^T=\rho I\), and \(V=\rho^{-1}U_N^T=\prod_{j<T} e^{itA_j}\) in time order. Norms are normalized Hilbert–Schmidt. The balanced contiguous binary tree for this interval gives
\[
 \|V-e^{itB}\|_2 \le \frac{t^2}{2}\sum_{\rm nodes}\|[\sum_{\rm left}A_j,\sum_{\rm right}A_j]\|_2
\]
by two-factor unitary Duhamel and telescoping. Each discrete time pair crosses exactly one node.

Within a node group contributions by \(d=j-i\), using the signed Weyl commutator. Because \(S^r-I=2u_r P^r=N P^r\) at this size, the magnitude of \(2\sin(\pi\det(w,S^d z)/N)\) is unchanged upon replacing \(d\) by its centered representative modulo \(r=205\). The centered absolute distance \(h\) lies in \([0,102]\). Retain \(93\le h\le102\). For the discarded pairs the norm sum is bounded by \(\binom{410}2\,2000(583/100)^{92}/N<2\), using the literal Fourier mass \(<1.151\), label norms \(<10\), \(\|S^h\|\le\sqrt2\lambda^{|h|}\), and \(2\pi\,100\sqrt2(1.151)^2<2000\), where \(\lambda=3+2\sqrt2<583/100\).

For retained pairs compute the actual signed output label with the midpoint sign from integer reduction modulo \(N\). The associated Gaussian-integer-scaled coefficients are summed by their output residue in each node before taking its norm. In the replay, \(Q=10^{10}\), the integer multiplier divided by \(Q\) approximates \(2\sin(\pi D/N)\) with error \(<4/Q\). Reduce \(D\) modulo \(2N\) then reflect into \([-N/2,N/2]\), which preserves sine. On the positive half, first round the argument down to the \(1/Q\) grid using a certified approximation of \(\pi\) within \(10^{-15}\). The degree-19 Taylor remainder is less than \(1.6^{21}/21! < 4\cdot10^{-16}\). The term recurrence at scale \(10^{26}\) loses less than \(10^{-24}\) by a geometric bound (term-error ratio below one half). Final truncation is at most \(1/Q\). Triangle inequality bounds aggregate rounding error by \(4\binom{410}2(1.151)^2/Q<0.001\).

The seven active nodes have sum of their upward integer norms \(7381532661865648539\), in units \(1/(Q\cdot4000^2)\). Hence their truncated norm sum is below \(46.135\), and the full sum above is less than 49. The exact signed coefficient sum for \(B\) has norm squared \(5413230000/4000^2<18.4^2\). The dimension and bounds in the replay give \(t<0.02945\) and
\[
 \delta=\|V-I\|_2 \le |t|\|B\|_2+\tfrac12 t^2\cdot49<0.564,\qquad
 \Re\operatorname{tr}_N V=1-\tfrac12\delta^2.
\]
For the unfolded unit-window count \(C_1(x)\), the \(T\)-th spatial Fourier coefficient has modulus \(|\operatorname{tr}_N V|\operatorname{sinc}(\pi T/N)\). The sinc exceeds \(0.999\). Since \(C_1\) is integer-valued with mean one, this coefficient is bounded by \(\mathbb E|C_1-1|=2\mathbb P(C_1=0)\). The stated \(0.42\) follows. The CUE Fredholm determinant is at most \(e^{-1}\) because the restricted eigenvalues lie in \([0,1]\) and sum to one. [Literal model](fixed_map_path_model.md)

## Uniform finite CUE benchmark for one mean spacing

Let \(K\) be the restriction of the Haar CUE projection kernel to the
unfolded interval \([0,1]\), after removing the harmless center phase.
For \(N\ge2\), its kernel at displacement \(z\in[-1,1]\) is
\[
 \frac{\sin(\pi z)}{N\sin(\pi z/N)}\ge
 \frac{\sin(\pi z)}{\pi z},
\]
with the values at zero read by continuity. This compares kernels only
in the constant-vector test, not in the positive-semidefinite order.
Since that vector has norm one, the top eigenvalue satisfies
\[
 \mu_{\max}\ge2\int_0^1(1-z)\frac{\sin(\pi z)}{\pi z}\,dz
 \ge 1-\frac{\pi^2}{36}+\frac{\pi^4}{1800}-\frac{\pi^6}{141120}.
\]
The last bound is the degree-six alternating lower polynomial for
\(\sin t/t\) at \(0\le t\le\pi\); the terms from its remainder
decrease by the explicit factorial ratios. Integrating each monomial
uses \(2\int_0^1(1-z)z^{2j}dz=2/((2j+1)(2j+2))\).

Put \(x=1-\mu_{\max}\). The remaining restricted eigenvalues are
nonnegative and sum to \(x\). The Fredholm determinant is at most
\(x e^{-x}\le x/(1+x+x^2/2)\), an increasing rational function on
\([0,1]\). The bounds \(157/50<\pi<22/7\) give
\[
 0\le x\le q=\frac{(22/7)^2}{36}
             -\frac{(157/50)^4}{1800}
             +\frac{(22/7)^6}{141120}<1,\qquad
 \frac{q}{1+q+q^2/2}<0.182.
\]
For \(N=1\) the unit window is the entire circle and the void
probability is zero. Thus the \(0.182\) comparison also applies to
the earlier finite certificate. It does not make either certificate
an asymptotic obstruction at fixed coupling.

## Exact replay and verification boundary

Run `node --max-old-space-size=3072 computations/verification/even_pell_r205_grouped_replay.cjs` from the repository root. The script checks exact integer accumulation and arithmetic constants, including the Taylor input bound. The proof supplies the operator comparison and probability inequality. The [Lean scalar checks](../../formalization/Bgs/EvenPellGroupedCertificateArithmetic.lean) certify only the outer rational comparisons. The [signed first-order projection](even_pell_signed_first_order_projection_20261129.md) independently evaluates the first-order norm on the Pell tower. Neither result controls a fixed-coupling limit.


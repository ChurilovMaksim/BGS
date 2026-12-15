# Endpoint oscillation and full exterior of the hard three-port class

**BGS-TRACE-775.** Keep exactly the [actual unweighted hard last-date section](physical_native_full_hard_quantum_close_three_port_section.md), literal fixed map at \(\tau=10^{-80}\), odd dimensions, zero character, two free macroscopic gaps, and canonical squared-tent band. Use the same class and coefficients, including the legal either-orientation interpretation with its absolute thin collar. Write \(C_*=46117/4200000\), \(L(a)=\lambda_a^{-1}\in[1/6,1/5]\), \(K=2\pi N\delta^2\), and
\[
 g(T)=\sin T-\int_{\mathbb T^2}\lambda_a\sin(T/\lambda_a)\,da .
\]
This addendum refines the hard integral and uses the known total to determine the **full distinct-primitive exterior** at logarithmically growing and two fixed radii. It is not a sharp unstable-plaque argument, a positive lower density statement at the logarithmic scale, or a claim about the order-one form factor.

## 1. Endpoint term and optimized scale

Let \(I(L,K)\) be the exact flat hard simplex/hexagon integral in the [hard-section proof, §3](physical_native_full_hard_quantum_close_three_port_section.md#3-exact-whole-hexagon-fourier-integral). Its exact inner marginal is
\[
 \frac4{K^2u}\big[\cos(Ku)A(Ku)+\sin(Ku)B(Ku)\big],\qquad
 A(x)=\int_0^x\frac{\cos r-1}{r}\,dr,\ \ B(x)=\int_0^x\frac{\sin r}{r}\,dr.
\]
For \(x\ge1\), integration by parts of the sine and cosine tails gives \(A(x)=-\log x+c_A+O(x^{-1})\) and \(B(x)=c_B+O(x^{-1})\). Uniformly for \(u\in[1/6,1]\), the error tails contribute \(O(K^{-3})\) absolutely to \(I\); the fixed smooth amplitudes \((c_A-\log u)/u\) and \(c_B/u\) do so by one integration by parts. The term \(-\log K\) multiplies the remaining integral \(\int_L^1\cos(Ku)\,du/u\); integrating its smooth remainder once more gives
\[
 I(L,K)=-\frac{4\log K}{K^3}
             [\sin K-L^{-1}\sin(KL)]+O(K^{-3}).                        \tag{1}
\]
Uniformity is in \(L\in[1/6,1/5]\), with no differentiation in \(a\).

The exact timing coefficient including transpose is \(C_*\); there are three phase anchors. The [hard physical transfer](physical_native_full_hard_quantum_close_three_port_section.md#4-original-physical-band-and-optimized-scale) gives
\[
 W_N(\mathcal H_\delta)=3C_*N^3\delta^4\int I(L(a),K)\,da
       +O\!\left(N^4\delta^{13/2}+N^3\delta^{9/2}+N^2\delta^4\right)+o(1).
                                                                         \tag{2}
\]
The three errors bound flat phase substitution, density and orientation collar, and timing/source-weight effects. They are valid for the original coherent/comb amplitudes and the explicit corrected amplitudes. In particular at the exact optimized scale \(\delta=N^{-8/17}\), \(K=2\pi N^{1/17}\),
\[
 W_N(\mathcal H_\delta)
   =-\frac{12C_*}{17(2\pi)^3}\,N^{16/17}\log N\,g(K)+O(N^{16/17}).       \tag{3}
\]

On any interval of length \(M\), the mean of \(g\) is \(O(M^{-1})\) uniformly in the initial point, by bounded antiderivatives. Its mean product with \(\sin T\) is \(1/2+O(M^{-1})\): the \(\sin^2 T\) mean contributes \(1/2\) and each mixed frequency \(1/\lambda_a\) is separated uniformly from \(\pm1\). Hence the mean absolute value is at least \(1/2-O(M^{-1})\), and both positive and negative means are at least \(1/4-O(M^{-1})\). In each sufficiently long interval both signs attain magnitude at least \(1/8\). The derivative bound \(|g'|\le2\) and the vanishing odd-\(N\) mesh of \(K\) transfer these to two infinite odd-dimensional subsequences. In (3) the sign of the physical contribution is opposite to that of \(g\); its magnitude is \(\gtrsim N^{16/17}\log N\) on each subsequence. There is no full-exterior inference from this optimized power-scale formula alone.

## 2. Logarithmic growth and the actual full exterior

Take \(R=(\log N)^{1/4}\), \(\delta=R/\sqrt N\), \(K=2\pi R^2\). The hard counting and transfer for (2) still apply: the support is polynomially resolvable, \(N^4\delta^{13/2}=N^{3/4}R^{13/2}=o(N/R^2)\), and the other errors are smaller. Thus
\[
 W_N(\mathcal H_\delta)
   =-\frac{12C_*}{(2\pi)^3}\frac{N}{R^2}\log K\,g(K)+O(N/R^2).          \tag{4}
\]
By the [unmarked ledger](physical_native_negative_ap_relinked_primitive_family.md#5-accounting-consequence-using-the-prior-unmarked-diagonal), the full different-primitive sum is \(V_N-4+o(1)\). The [unconditional band bound](../trace-bridge/microscopic_unitary_stability_20261027.md) gives \(V_N=O(N/\log N)=o(N/R^2)\) at this \(R\). Subtracting the once-counted hard class from the full different-primitive sum shows that its **entire** exterior (all remaining actual different primitive pairs) satisfies
\[
 W_N(\mathcal H_\delta^{\,c})
   =+\frac{12C_*}{(2\pi)^3}\frac{N}{R^2}\log K\,g(K)+O(N/R^2).          \tag{5}
\]
The complement in (5) is not a prescribed box. Equations (4)–(5) give opposite signs at magnitude \(\gtrsim N\log\log N/\sqrt{\log N}\) on two infinite odd-dimensional subsequences by the same frequency argument and vanishing mesh. They give no positive lower density for those subsequences or \(O(1)\) bound for the full band.

## 3. Explicit fixed radii with opposite extensive signs

Fix \(K>0\), take \(R=\sqrt{K/(2\pi)}\) and \(\delta=R/\sqrt N\). By (2),
\[
 N^{-1}W_N(\mathcal H_\delta)\longrightarrow
       3C_*R^4\int I(L(a),K)\,da .
\]
Since \(V_N=o(N)\), the limit for the full actual distinct-primitive exterior is its negative.

* **\(K=1\):** In the hard simplex \(0<v<u\le1\) and hexagon, the phase argument \((u-v)s+vt\) has absolute value at most \(u\le1\). Its cosine exceeds \(1/2\), so \(I(L,1)>\tfrac34(1-L^2)>0\) uniformly.
* **\(K=25\):** The exact cosine series integrated over the simplex yields
\[
 I(L,K)=4\sum_{n\ge1}
       \frac{(-1)^{n+1}H_{2n}K^{2n-2}(1-L^{2n})}{(2n)(2n)!},
       \qquad H_j=\sum_{i=1}^{j}\frac1i .
\]
Termwise integration follows from absolute convergence after canceling the numerator at the edges; the identity \(\int_0^1[(1-y)^{2n}-1]\,dy/y=-H_{2n}\) gives the harmonic factor. The first 50 terms at \(L_i=(100+i)/600\), \(0\le i\le20\), have exact rational maximum \(<-284465/10^8\), at the final grid point. Using \(H_{2n}\le2n\), the remaining absolute tail is at most
\[
 \frac{4\cdot25^{100}}{102!}\cdot\frac1{1-625/(103\cdot104)}
       <3\cdot10^{-22}.
\]
The bound \(|\partial_L I|\le 3L\le3/5\) follows directly from \(|F_K|\le\operatorname{area}(H)=3\) and the inner interval of length \(L\). The nearest grid point is at most \(1/1200\) away. Therefore \(I(L,25)<-23/10000\) throughout \([1/6,1/5]\), uniformly in the actual \(\lambda_a\) distribution.

The radii \(R/\sqrt N\) of these two hard families have positive and strictly negative extensive limits, respectively, and their full exteriors have exactly opposite extensive limits. The rational certificate is for the limiting hard integral. The physical convergence comes from (2), and no conclusion at finite \(N\) or at order one is inferred from this certificate alone.

[Finite verification receipts](../../evidence/research/20261215_hard_three_port_oscillatory_exterior/README.md) distinguish the analytic statement from exact finite and numerical checks.

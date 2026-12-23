# Exact native gauge Ward identity and high-order Hamiltonian response at Pell clocks

**Claim:** `BGS-TRACE-1084`.


Use only the original \(N=41^n\), \(\tau=10^{-80}\), \(U=KM=e^{iN\tau A}M\), and real centered analytic native \(A=\operatorname{Op}_N(g)\). Traces and Schatten norms are normalized. Let \(q_m=\operatorname{tr}_N U^m\), \(c_0=\operatorname{tr}_N A^2\), \(C_m=\operatorname{tr}_N(AU^m A U^{-m})\). An actual physical perturbation is \(U_s=e^{is A/N}U=e^{iN(\tau+s/N^2)A}M\). Results hold in the fixed-pin limit and do not assert \(|q_{jT}|,P_{jT}\to0\).

## 1. Exact gauge Ward identity for raw pulse Hessians

For two self-adjoint pulse generators let
\[
  \mathcal H_m(D,E)
   =\left.\partial_s\partial_t\operatorname{tr}_N
                   \left[(e^{i(sD+tE)}U)^m\right]\right|_{s=t=0}.
\]
This is the raw pulse, **without** dividing \(D,E\) by \(N\). For any self-adjoint \(B\), put \(B_1=UBU^*\), \(D_B=B-B_1\). Then at every signed integer \(m\),
\[
 \boxed{\quad\mathcal H_m(D_B,E)
       =\frac m2\operatorname{tr}_N([B+B_1,E]U^m).\quad}       \tag{1}
\]
Indeed \(e^{isB}e^{itE}Ue^{-isB}=e^{isB}e^{itE}e^{-isB_1}U\) is conjugate to \(e^{itE}U\). To mixed order, the exponent of the three leftmost factors is \(i(sD_B+tE)-\tfrac12 st[B+B_1,E]\), besides pure quadratic terms. Differentiate the conjugacy-invariant trace and use
\(\left.\partial_\lambda\operatorname{tr}_N[((I+\lambda X)U)^m]\right|_0=m\operatorname{tr}_N(XU^m)\), valid also at negative \(m\) by the inverse derivative. The first gauge derivative is exactly zero by the same conjugacy. The diagonal case reads \(\mathcal H_m(D_B,D_B)=-m\operatorname{tr}_N([B,B_1]U^m)\), fixing the sign.

For fixed smooth native \(B,E\), the actual quantization has no first-order subprincipal Egorov error in this conjugation: the finite-symbol Weyl commutator uses the odd sine expansion, with next term \(O(N^{-3})\) before the kick generator multiplies by \(N\), then the metaplectic covariance is exact. Fixed-time Duhamel gives \(B_1=\operatorname{Op}_N(b\circ F^{\pm1})+O(N^{-2})\) in operator norm for fixed smooth symbol \(b\). Thus \([B+B_1,E]\) has an \(i/N\) Poisson-bracket principal term and \(O(N^{-2})\) operator error; the bracket has zero area mean. The native centered logarithmic commutant estimate for a fixed smooth symbol gives
\[
             \mathcal H_m(D_B,E)=O_{\tau,B,E,C}((\log N)^{-1/2})
                    \quad(|m|\le C N).                       \tag{2}
\]
It is important that this is a bound on the **raw** Hessian. In particular transporting a fixed smooth pulse by any fixed number of native steps leaves its mixed susceptibility with any other fixed smooth pulse unchanged up to \(o(1)\): the difference is a finite sum of exact coboundaries. Estimate (2) is not asserted from fixed Egorov with a merely \(O(N^{-1})\) unnamed error.

## 2. One-defect orbit Gram controls an actual signed Ward response

Use the independently established literal translated-kick orbit frame. For translation \(\delta\) let \(K_j=K_{S^j\delta}\) (the inverse-orbit convention gives the same frame). Suppose for arbitrary fixed tests \(X\) the established estimate is
\[
 \frac1{T_s}\sum_{j<T_s}|\operatorname{tr}_N(K_jX)|^2
       \le \epsilon_\delta\|X\|_{2,N}^2.
\]
It holds also with \(K_j^*\) by adjointing \(X\) and complex conjugation. Here
\(\epsilon_\delta\ll_\tau T_s^{-1}+N^{-1/21}\) uniformly, and in the both-unit primitive \(P=N\) case \(\epsilon_\delta\ll_\tau N^{-3/8}\) by the independently audited Weyl orbit/Parseval improvement. At native Pell clocks \(m=kT>0\), the mean over \(0\le j<m\) equals the orbit mean by repetitions. Write \(B_j=\Re K_j\), \(B'_j=\Im K_j\). Then for any \(m\ne0\) (using the orbit mean on the left),
\[
 \frac{1}{m^2}\operatorname{Av}_j\left(
    |\mathcal H_m(D_{B_j},A)|^2+
    |\mathcal H_m(D_{B'_j},A)|^2\right)
 \le \frac{\epsilon_\delta}{4}
         \|(I+\operatorname{Ad} U^{-1})[A,U^m]\|_{2,N}^2
 \le 2\epsilon_\delta(c_0-C_m).                               \tag{3}
\]
For the proof cycle (1) to obtain the **same test** \(X=(I+\operatorname{Ad}U^{-1})[A,U^m]\) at every \(j\). The sum of squares for the real and imaginary parts equals half the sum of squares for \(K_j,K_j^*\), so the frame applies. Finally \(\|[A,U^m]\|_2^2=2(c_0-C_m)\). Formula (3) is a signed mixed physical gauge susceptibility constraint at the genuine Pell clock. It does not claim that the original physical-pulse Hessian equals a gauge Hessian. The orbit frame has only upper strength; (3) cannot be reversed to bound the actual two-hop signal.

## 3. All fixed orders of actual Hamiltonian pulse response

Fix any integer \(r\ge1\), \(C<\infty\), \(0<\nu<1\). Then
\[
   \boxed{\quad
     \|\partial_s^r U_s^m\|_{2,N}
       \ll_{r,C,\nu,\tau}(\log N)^{-r/2}
      \quad(|m|\le C N,\ |s|\le N^\nu,\ s\in\mathbb R).
         \quad}                                               \tag{4}
\]
Consequently the same scalar order holds for the \(r\)-th derivatives of the normalized trace, its modulus square, and \(\operatorname{tr}_N(AU_s^m A U_s^{-m})\).

**Classical fixed moments.** For \(H=\lfloor c_{r,\tau}\log N\rfloor\) we need
\(\|\sum_{j<H}A_j\|_{2r,N}\ll_{r,\tau}\sqrt H\), \(A_j=\operatorname{Ad}(U)^j A\). Let \(g_j=g\circ F^{\pm j}\). For each order \(d\le2r\) a joint cumulant of \(g_{j_1},\ldots,g_{j_d}\) is \(O_{d,\tau}(e^{-c_{d,\tau}D})\) where \(D\) is the largest consecutive gap in the ordered times. Precisely, split the ordered times at that gap. In the partition formula for a cumulant, replace all moments by those of two independent groups with the same within-group laws. Only moments crossing the gap change, by \(O(e^{-cD})\), from the native exponential relative Gibbs mixing of past and future cylinders. Approximating each fixed Hölder test by cylinders of radius a fixed fraction of \(D\) costs \(O_d(e^{-cD})\) and keeps the two groups separated; constants are independent of their total word lengths. Moments of each group are bounded uniformly. The mixed cumulant of the independent groups vanishes. This proves the claimed bound, with bounded gaps including repeats covered trivially. Summing with \(j_i<H\), fix the least time and sum over the \(d-1\) nonnegative gaps; their weight \(e^{-c\max \mathrm{gap}}\) is summable. Thus the \(d\)-th cumulant of the sum is \(O_d(H)\); the first one is exactly zero by centering. The moment-cumulant formula for its \(2r\)-th moment has no singleton blocks and therefore \(O_r(H^r)\).

**Quantum transfer.** The log-time Egorov corridor and fixed-\(2r\)-factor product/trace estimates, with \(c_{r,\tau}\) small, approximate all \(\operatorname{tr}_N(A_{j_1}\cdots A_{j_{2r}})\) by their classical products with uniform power-small error. There are \(H^{2r}\) terms, so the positive \(2r\)-th Schatten moment of the self-adjoint sum is \(O_r(H^r)\). The same holds for any initial block length \(L\le H\), with bound \(O(\sqrt H)\). Uniform real \(|s|\le N^\nu\) follows since \(\|U_s-U\|\le (|s|/N)\|A\|\), and thus replacing \(A_j\) by \(\operatorname{Ad}(U_s)^j A\) changes their sum by at most \(O(H^2N^{\nu-1})=o(1)\) in operator norm.

**Block Leibniz.** For \(L\le H\), \(\partial_s U_s^L=(i/N)(\sum_{j<L}\operatorname{Ad}(U_s)^j A)U_s^L\), hence its \(2r\)-Schatten norm is \(O_r(\sqrt H/N)\); the inverse blocks have the same norm bound by the inverse derivative. Every fixed higher derivative of either signed block has operator norm \(O_{r}((H/N)^d)\) at derivative order \(d\), by multinomial differentiation of the \(L\) factors (inverse factors are \(U^{-1}e^{-isA/N}\), with the same bound). Partition \(|m|\) into \(O_C(N/H)\) blocks plus one terminal block. A Leibniz term with \(k\) distinct differentiated blocks, \(b\) of them differentiated once, has normalized HS norm \(O_r((H/N)^r H^{-b/2})\) by Schatten Hölder, with undifferentiated unitary factors harmless. Use exponent \(2r\) and normalized Schatten monotonicity to cover fewer than \(r\) factors. There are \(O_r((N/H)^k)\) terms of that type. If \(k=r\), all are differentiated once and the result is \(O_r(H^{-r/2})\). If \(k<r\), there is an extra \((H/N)^{r-k}\), which is negligible even without the \(H^{-b/2}\) gain. This proves (4), including negative \(m\) by inverse blocks. The scalar derivative statements follow by Cauchy and Leibniz with the same normalized Schatten bounds. This result is an upper on local coupling response, not an absolute bound on the values at \(s=0\).

## 4. Differentiated literal Pell defect traces

Let \(m=kT\), \(k\) fixed, \(K_s=e^{is A/N}K\), \(K_{z;s}=D_z^*K_sD_z\), and use the exact one-defect identity
\[
       r_{m,j}(\delta;s)=\operatorname{tr}_N(K_{S^{-j}\delta;s}K_s^* U_s^m).
\]
There are no independently translated extra factors in this identity. At the literal pin \(s=0\), for each fixed \(r\ge1\),
\[
 \left(\frac1m\sum_{j<m}
      |\partial_s^r r_{m,j}(\delta;s)|_{s=0}^{\,2}\right)^{1/2}
       \ll_{r,k,\tau}
        \sqrt{\epsilon_\delta}(\log N)^{-r/2}
                  +N^{-1}(\log N)^{-(r-1)/2}.                \tag{5}
\]
Here the notation means the square modulus of the derivative evaluated at zero. In the term differentiating only \(U_s^m\), cyclicity leaves the independently fixed test \(K^*\partial_s^rU_s^m|_0\) at every date. Its Schatten norm is bounded by (4), and the literal defect frame gives the first term. Any term differentiating an endpoint \(a\ge1\) times instead carries operator bound \(O_r(N^{-a})\) across those derivatives, independent of \(j\), with the remaining derivative given by (4) (order zero is unitary). Sum the finitely many Leibniz terms in the orbit root-mean-square norm. This yields (5). The actual \(q_m(s)=r_{m,j}(0;s)\) is the excluded zero translation and is not inferred by deleting the frame factor. In particular neither (3) nor (5) solves the sparse two-hop or canonical unmarked limit.

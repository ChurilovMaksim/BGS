# The phase commutator form of the physical edge

**BGS-TRACE-407 (scoped).**

This companion makes the [boundary logarithm](physical_edge_phase_boundary.md) into a quadratic form on functions of the **actual Floquet phase**. Use the same literal fixed coupling, centered edge \(H_N\), actual \(U_N\), positive Green–Kubo variance \(v\), and \(B_T=\sum_{0\le j<T}U^{-j}H_NU^j\). Write \(c_j=\int h(h\circ F^j)\,dx\), \(S(u)=\sum_{j\in\mathbb Z}c_j e^{2\pi iju}\), \(V_j=\int b_j^2dx\), \(V_0=0\). The coefficients of continuous functions of phase always refer to **turns**. All odd \(N\to\infty\); \(1\le T\le c_T\log N\), with a separately small available phase bandwidth \(L\asymp\log N\).

1. **Relative quadratic-form comparison, growing degree.** Simultaneously for all complex trigonometric polynomials \(f(\theta)=\sum_{|n|\le L}a_n e^{2\pi i n\theta}\), including arbitrary \(N\)-dependent coefficients, put \(\mathcal E_N(f)=N^{-1}\|[f(U_N),B_T]\|_{\rm HS}^2\). There is \(\epsilon>0\) such that
\[
 \left|\mathcal E_N(f)-\sum_{n\ne0}|a_n|^2\,d_{T,|n|}\right|
 \le C_\tau N^{-\epsilon}\sum_{n\ne0}|a_n|^2 d_{T,|n|}.                    \tag{1}
\]
The exact **classical** multiplier is symmetric in its two positive integer arguments:
\[
 d_{T,n}=\int_0^1 4\sin^2(\pi n u)K_T(u)S(u)\,du
       =2V_k-2\int b_k\,(b_k\circ F^\ell)\,dx,\quad
      k=\min(T,n),\quad\ell=\max(T,n).                                       \tag{2}
\]
Here \(K_T=(\sin\pi T u/\sin\pi u)^2\). Uniformly in positive \(T,n\),
\[
 d_{T,n}\asymp_\tau \min(T,n),\quad
 d_{T,n}=2v\min(T,n)+O_\tau(1),\quad
 d_{T,n}=2V_k+O_\tau(e^{-c_\tau(\ell-k)}).                                   \tag{3}
\]
Thus logarithmic-band phase functions have a uniformly nondegenerate fractional Fourier energy, linear in the phase Fourier order up to the observation horizon and then saturated. This is a relative comparison of quadratic forms, not a bound only for each mode independently.

2. **Limit form.** For any fixed complex Hölder function \(f\) with exponent \(\alpha>1/2\), and any allowed \(T\to\infty\),
\[
 \lim \mathcal E_N(f)
 =\tfrac12\iint \frac{|f(x)-f(y)|^2}{\sin^2\pi(x-y)}
                       S(x-y)\,dx\,dy
 =2\sum_{n\in\mathbb Z}|\widehat f(n)|^2 V_{|n|}.                              \tag{4}
\]
Since \(V_n=nv+O_\tau(1)\) with \(v>0\), the displayed finite continuum form on its natural \(L^2\) domain is equivalent modulo constants to the homogeneous \(H^{1/2}(\mathbb T)\) form. This describes the limiting form, not point evaluation of arbitrary \(L^2\) representatives at the physical eigenphases. For fixed globally Hölder \(f\) of exponent \(0<\alpha\le1/2\), the same estimates give \(\mathcal E_N(f)=O_{f,\tau}(1+\log T)\) at equality and \(O_{f,\tau}(T^{1-2\alpha})\) below; no matching lower bound follows merely from a Hölder exponent.

3. **Fixed jumps.** More generally, suppose \(f\) on the circle has a fixed finite set of jump points and extends from each complementary closed one-sided interval as a Hölder function of exponent \(\alpha>1/2\), using its right limit at the discontinuity itself. Then
\[
 \mathcal E_N(f)
     =\frac{v}{\pi^2}\sum_p |f(p+)-f(p-)|^2\,\log T+O_{f,\tau}(1).             \tag{5}
\]
The interval projector case has two unit jumps and gives twice the physical leakage, as it must. These formulas are consequences of a two-angle short-time transfer and the classical Fourier-projection kernel, not microscopic phase statistics or a new general principle about classical Toeplitz operators.

### Proof

Let \(\nu_N(\theta,\phi)=\operatorname{tr}_N(P_\theta H_N P_\phi H_N)\). The positive measure and its power-accurate coefficient comparison with \(S(\theta-\phi)\,d\theta d\phi\) were proved in [the two-angle calculation, (4)](physical_edge_phase_boundary.md). One may decrease \(c_L,c_T\) a fixed amount throughout to allow test degree \(2L+T\) in each variable and its total lag. Exactly
\[
 \mathcal E_N(f)=\int |f(\theta)-f(\phi)|^2 K_T(\theta-\phi)\,d\nu_N.           \tag{6}
\]
For a trigonometric polynomial subtract its constant first (no cost on either side). The test in (6) has Fourier coefficient \(\ell^1\) norm at most \(4T^2(\sum_{n\ne0}|a_n|)^2\), and all frequencies are in the comparison box. In the reference integral, integration in common rotation removes all cross terms: it equals exactly \(\sum |a_n|^2d_{T,|n|}\). The reference errors are \(O(N^{-\epsilon_0}T^2(\sum_{n\ne0}|a_n|)^2)\).

The expression for \(d_{T,n}\) before \(S\,du\) is symmetric in \(T,n\), by the sine quotient. For \(k,\ell\) as in (2), the Fourier identity \(V_k=\sum_{|j|<k}(k-|j|)c_j\) gives (2) by multiplying \(2(1-\cos 2\pi\ell u)\) by \(K_k S\). Exponential decay of \(c_j\) gives \(V_k=vk+O(1)\). In the cross-covariance the displacement \(m=\ell+j\) is at least \(\ell-k+1\), and the weight \(k-|j|\) is at most \(m-(\ell-k)\), hence the cross-covariance is \(O(e^{-c(\ell-k)})\), uniformly even for adjacent blocks. For large \(k\) this gives a linear lower bound. For the finitely many remaining positive \(k\), \(V_k=\int K_k S>0\) as \(S(0)>0\); the separated-block comparison handles large \(\ell\). Each remaining finite pair has positive integral in (2), since the zeros of its two sine factors are discrete on any interval of positive \(S\). This proves (3). Finally \((\sum_{n\ne0}|a_n|)^2\le2L\sum_{n\ne0}|a_n|^2\), absorbed relative to the reference form by (3), proving (1).

For fixed polynomials (4) follows from (2) as \(T\to\infty\), or by Riemann–Lebesgue in the reference Dirichlet integral. For the necessary approximation note the uniform diagonal-strip bound
\[
 \nu_N\{\|\theta-\phi\|\le t\}\le C_\tau(t+1/L),\quad 0\le t\le1/2.            \tag{7}
\]
Indeed the one-variable pushforward by \(\theta-\phi\) is positive and its low coefficients are \(c_j+O(N^{-\epsilon_0})\); a positive Selberg majorant of the interval compared to the bounded density \(S\) gives (7). The reference has the same bound without \(1/L\). On \(\|\theta-\phi\|\le1/T\), use \(K_T\le T^2\), (7) and \(1/L=O(1/T)\). On dyadic shells \(r<\|\theta-\phi\|\le2r,\ r\ge1/T\), use \(K_T\ll r^{-2}\) and (7). For \(\alpha>1/2\) the contribution from \(\|\theta-\phi\|\le t\) is \(O_{f,\tau}(t^{2\alpha-1})\) for \(1/T\le t\le1/2\), while summing to \(t=1/2\) gives the upper bounds quoted for \(\alpha\le1/2\). Approximate \(f\) uniformly by its trigonometric Fejér means, whose Hölder seminorms are no larger than the original. For fixed \(t>0\) the outer kernel is bounded by \(C/t^2\); the total masses are bounded. Hence the substitution costs arbitrarily little there, uniformly in \(N\), then let \(t\downarrow0\). This gives the continuum integral. Parseval for \(f(x)-f(x-u)\) and Tonelli (as \(S\ge0\)) give the second equality in (4).

For (5), distinct jump points have a positive fixed minimum separation; take a fixed small one-sided neighborhood on both sides of each. Away from the diagonal the whole kernel is bounded. Near the diagonal, pairs on the same piece cost \(O(1)\) by (7) and \(\alpha>1/2\). For opposite sides of a single boundary \(p\) of angular separation at most \(r\), both coordinates lie in adjacent arcs of lengths \(r\). By [the same positive two-angle bound](physical_edge_phase_boundary.md), their mass is \(O_\tau((r+1/L)^2)\): the two nonnegative Selberg majorants have these means and the reference density is bounded. On such pairs replacing \(|f(\theta)-f(\phi)|^2\) by \(|\Delta f(p)|^2\) costs \(O_f(r^\alpha)\) pointwise. With \(K_T\) this gives a summable \(O(r^\alpha)\) on dyadic shells \(r\ge1/T\) and \(O(T^{-\alpha})\) in the closest strip. Thus replace all close crossing pairs by the constant jump size, a bounded error; singleton endpoints using the stipulated one-sided convention require no extra uncontrolled mass. The two fixed adjacent one-sided neighborhoods now form a rectangle in each orientation, so the sharp-window comparison (6) of the boundary note incurs \(O_\tau(1)\). For small positive displacement the Haar width crossing a given boundary is exactly its displacement in the applicable orientation, and likewise at negative displacement. The same sine integral as in the log proof gives \(v\log T/\pi^2+O_\tau(1)\) per jump, counted in both orientations together. This proves (5).

**Optional scalar refinement of the arc logarithm.** For the \(r=\min(w,1-w)\) of the boundary note let \(G(y)=y(1-g(y))\) with \(g\) from its (3). Uniformly for \(0\le r\le1/2\) and the permitted \(T\),
\[
 \operatorname{tr}_N(P_A B_T(1-P_A)B_T)
     = v G(Tr)+C_h(r)+O_\tau(T^{-1}+T/L+N^{-\epsilon}),
\]
\[
 C_h(r)=\int_0^{1/2}\min(u,r)
      \left(\frac{S(u)}{\sin^2\pi u}-\frac{v}{\pi^2u^2}\right)du
       -\frac{2vr}{\pi^2}.
\]
Indeed the bracket extends smoothly to zero by even analyticity. Subtract the whole-line integral \(vG(Tr)=2v\int_0^\infty \min(u,r)\sin^2(\pi Tu)/(\pi u)^2\,du\). The difference consists of the smooth bracket on \([0,1/2]\) and the negative \(r/u^2\) tail on \([1/2,\infty)\), multiplied by \(2\sin^2(\pi Tu)\). Both amplitudes have uniformly bounded total variation; their oscillatory integral is \(O_\tau(1/T)\). The constants displayed are the remaining averages. Thus if \(T=o(L), r\to0,Tr\to\infty\), the centered finite part tends to a universal value:
\[
 \operatorname{tr}_N(P_A B_T(1-P_A)B_T)-\frac v{\pi^2}\log(Tr)
       \longrightarrow \frac v{\pi^2}(1+\gamma_{\rm E}+\log(2\pi)).
\]
Here \(C_h(r)=O_\tau(r)\); splitting the integral for \(G\) at \(y\) gives \(G(y)=(\log(2\pi y)+\gamma_{\rm E}+1+o(1))/\pi^2\) by the cosine integral and a single integration by parts on the tail. This finite-part limit is not asserted for \(T\asymp L\).

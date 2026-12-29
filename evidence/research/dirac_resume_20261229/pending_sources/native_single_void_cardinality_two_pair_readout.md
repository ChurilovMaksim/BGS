# A single full void Euler coefficient at cardinality two recovers the actual complete pair discrepancy

Companion to `native_quadratic_cardinality_signed_pair_curvature.md` SHA256 59af2c5ff4369822b7f9037c561f639426902aff1d7cff33929335f28c213e1d. Keep the same unchanged literal native odd tower N=41^n, actual all-lap W6 orbit trace, one common uniform origin, unweighted interval count C_L, smoothed count C_{L,a}, and full cardinality coefficients B_j(theta,L,x). Here, unlike that derivative readout, integrate the count mark over the **entire actual void channel** as in the earlier full counting tomography. Set a=exp(-N^4), and for N^-6<=L<=N/2 write
\[
 Q=\sum_\gamma Q_\gamma,\qquad
 D_{2,0}(L)=\frac12\int_{-1}^1 e^{i\pi\theta L}
       \int B_2(\theta,L,x)\frac{dx}{N}\,d\theta,
 \qquad
 A(Q,L)=\frac12\int_{-1}^1 e^{-Q\theta^2/2}\theta^2\cos(\pi L\theta)\,d\theta.
\]
The neutral Q uses the exact full primitive monodromy laps. It is not a guessed Gaussian variance. The real coefficient D_{2,0} is the unrestricted signed sum over exactly two distinct primitives carrying nonzero net angular charge with **void count readout**, including all neutral factors, repeated charges and chronological harmonics. Then Q=N^4+O(log N) and A(Q,L) is positive, comparable to N^-6 uniformly on this length range, and
\[
 \boxed{\quad
  D_{2,0}(L)=\frac{A(Q,L)}2[Q-\pi^2\operatorname{Var}_X C_L]+O(A(Q,L)\log\log(3N)/N).
 \quad}                                                       \tag{1}
\]
Consequently the single full low-cardinality void coefficient determines actual count variance to additive o(1) uniformly in this interval. Define the readout \(\mathcal V_N(L)=\pi^{-2}(Q-2D_{2,0}/A)\) there, and zero on 0<=L<N^-6. Then
\[
 \sup_{0\le L\le N/2}|\mathcal V_N(L)-\operatorname{Var} C_L|=o(1).
\]
The actual absolute pair curvature on compact positive length intervals is recovered exactly to o(1) in smooth tests by \(\tfrac12\int f''(L)[\mathcal V_N(L)+L^2-L]dL\). For the actual canonical weight w and kernel K_N of the preceding quadratic source,
\[
 V_N=4-\frac2{\pi^2}\int_{N^{-6}}^{N/2}
                    K_N''(L)\frac{D_{2,0}(L)}{A(Q,L)}dL+o(1).   \tag{2}
\]
This uses a large radial logarithm but **no large charged-cardinality shell**: only the single integer j=2. The neutral contribution evaluates to 4 as before. The remaining real signed integral must tend to -4/3 for BGS; this proof does not obtain that evaluation, nor compute an absolute void probability.

## Uniform long-length orbit estimates

Use the maintained W6 all-clock ground-weight bounds and signed unconjugated-square cancellation of the earlier parity theorem. Since |A_m(L,a)|<=C e^{-am/N}/m for all interval lengths, M_gamma=sup|v_gamma|<=C |alpha_gamma|e^{-ad/N}. We have \(\sum M_\gamma^3\le C\) uniformly (d sum |alpha_gamma|²<=C and |alpha_gamma|<=q^d), and Q=2S_0+O(1) where S_0=pi² sum_m m|A_m|²: the pressure error and all repeat squares cost absolutely convergent exponential tails with the 1/d weight. The exact two-endpoint logarithm calculation in the parity theorem is uniform on N^-6<=L<=N/2: diagonal endpoint log is log N+N^4+O(1), the offdiagonal endpoint log is log N−log L+O(1) because the circular chord at length L is comparable to L/N and a<<L. Therefore 2S_0=N^4+O(log N), proving the claim about Q.

Let \(\Phi=\pi(C_{L,a}-L)=\sum v_\gamma\), \(\Delta(x)=\sum_\gamma v_\gamma(x)^2-Q\). The earlier exact Fourier origin orthogonality gives E Delta=0. Uniformly all these lengths, |Phi|<=pi N and
\[
 |\Delta|\le C\log\log(3N).                                  \tag{3}
\]
Indeed the nonneutral first-lap square at each period is bounded by C d|A_d|² min(1,N e^-cd) using the actual signed doubled same-charge input, and d|A_d|²<=C/d; summing to O(log N) costs O(loglog N), and the rest is bounded by its exponential tail. All mixed first/repeat or higher repeat pieces cost O(1), via one extra factor q^d on their absolute sums. This uses the genuine signed unconjugated-square estimate and does not assume independent physical phases.

## Extract the full void coefficient with a shrinking effective mark range

Fix a small theta_*>0 independent of N, so every neutral factor b_gamma(theta) is bounded away from zero for real |theta|<=theta_* (use uniformly bounded M_gamma and its centered first derivative). Let
\[
 f_\gamma(\theta,x)=(e^{i\theta v_\gamma(x)}-b_\gamma(\theta))/b_\gamma(\theta).
\]
Then exactly B_0=prod b_gamma and B_2=(B_0/2)[(sum f_gamma)^2-sum f_gamma²], with sums in physical primitive ordering. The cumulant expansions (with absolutely convergent cubic errors) give uniformly
\[
\begin{split}
 B_0&=e^{-Q\theta²/2}(1+O(|\theta|³)),\\
 \sum f_\gamma&=i\theta\Phi-\theta²\Delta/2+O(|\theta|³),\\
 \sum f_\gamma²&=-\theta²(Q+\Delta)+O(|\theta|³).
\end{split}
\]
For the ratio expansion, dividing by b_gamma=1+O(theta² M_gamma²) costs only O(|theta|³M_gamma³) in its first-order term. For the squared sum use the same summable cubic bound. The first-order aggregate sum is the actual signed trace sum.

Consequently, after averaging in x so that Delta's quadratic term vanishes exactly,
\[
 E_x B_2=e^{-Q\theta²/2}\frac{\theta²}2(Q-E\Phi²)+\mathcal R,
\]
where for |theta|<=theta_* the absolute error is bounded by
\[
 C e^{-Q\theta²/2}\bigl(
       |\theta|³(N\log\log(3N)+1)
       +|\theta|^4(\log\log(3N)^2+N+1)
       +|\theta|^5(Q+N²+\log\log(3N)+1)\bigr).
\]
Indeed the cross term of i theta Phi with -theta² Delta/2 costs |theta|³ N loglog, the square of the remaining terms and their cross with O(theta³) cost the fourth-power and higher displayed terms; the relative cubic remainder in B0 times the leading theta²(Q+Delta+Phi²) gives the fifth-power term. Terms of higher powers are absorbed on the fixed small interval. Multiplying by the outer void phase of modulus one preserves these bounds. Gaussian integration and division by Q^-3/2 bounds the normalized error by
\[
 C\left(\frac{N\log\log(3N)+1}{\sqrt Q}
   +\frac{\log\log(3N)^2+N+1}{Q}
   +\frac{Q+N²+\log\log(3N)+1}{Q^{3/2}}\right)
       =O(\log\log(3N)/N).
\]

For completeness the entire omitted real-mark region theta_*<=|theta|<=1 is exponentially negligible, not an assertion of a local theta truncation of the void channel. On a fixed z disk |z|<=1/2 separate finitely many short periods so all remaining M_gamma are uniformly small; the finitely many short factors have bounded magnitude (b_gamma and e^{i theta v} bounded by one on the real axis). For the tail use the same factor logarithm expansion as the native all-lap theorem, with exact quadratic aggregate expressed through Q_tail and Delta_tail: its real part is at most
   -c theta² Q_tail + C|theta||Phi_tail| + C theta²|Delta_tail| + C.
Here cubic sum is O(1), and deleting finitely many short factors changes Phi,Q,Delta by O(1). With Q~N^4, |Phi|<=pi N, (3), this is <=-c'Q uniformly on theta_*<=|theta|<=1 for large N. Cauchy in z bounds the full B_2 coefficient there by C exp(-c'Q), so the omitted integral is negligible even after division by Q^-3/2.

The full-line Gaussian transform computes the multiplier A with exponentially small tail:
\[
 A(Q,L)=\tfrac12\sqrt{2\pi/Q}(Q^{-1}-\pi²L²Q^{-2})
                  e^{-\pi²L²/(2Q)}+O(e^{-cQ}).
\]
Since L<=N/2 and Q~N^4 we get A>0 and A comparable to Q^-3/2. Integrating the leading term over the full real mark interval thus gives D_2,0/A=(Q-E Phi²)/2+O(loglog N/N). Positive two-radius smoothing gives Var C_{L,a}=Var C_L+O(Na) uniformly by the same uniform count bound N and shift L1 estimate. This proves (1). For 0<=L<N^-6, Var C_L<=E C_L²<=N L<=N^-5, establishing the uniform readout too.

Finally apply the exact length variance orthogonality of the preceding quadratic source. The error stays o(1) since ||K_N''||_{L1(0,N/2)}<=C. The missing short segment [0,N^-6] has actual variance <=N^-5. Its neutral integral is also negligible: the endpoint estimate valid at all lengths gives Q(L)<=C(1+log(N/a))=O(N^4), and K_N'' is uniformly bounded there, so its integrated contribution is O(N^-2). Thus the neutral evaluation 4 from the preceding source remains valid on [N^-6,N/2] and proves (2). The cutoff N^-6 is chosen specifically to make this uniform short-segment error small; a merely N^-2 cutoff would not justify dropping that neutral contribution. This implements the full signed discrepancy with no pair moment assumption, but does not calculate its required limit.

# Nonflat operators escape arbitrary moving Weyl centers without measurement; all Floquet-pair ambiguities

Keep the original fixed \(Q=\mathrm{Ad}U_N\), window \(L=\lceil C\log N\rceil\), and shortest modular label radius from 1199cc10. For an ordinary matrix write \(\|X\|_2^2=\mathrm{Tr}(X^*X)\), where the trace is not normalized, and \(\|X\|\) for the operator norm. For \(X\ne0\) put
\[
 \eta(X)= \frac{\mathrm{Tr}[(X^*X)^2]-(\mathrm{Tr}X^*X)^2/N}
                  {\|X\|^2\,\|X\|_2^2}\in[0,1].
\]
The ratio does not change under scaling. For all \(2\le R\le a' N\) for a sufficiently small fixed \(a'>0\), let \(\omega=\log(N/R)/\log N\). For any integer \(t\), any sequence \(c_j\in(\mathbb Z/N)^2\) of centers, even chosen **after** observing the original moving state, and any \(X\), one has
\[
 {1\over L}\sum_{j=t+1}^{t+L}
  \|(I-H_{c_j,R})Q^jX\|_2^2
  \ \ge\ c\,\omega\,\eta(X)\|X\|_2^2 .                             \tag{1}
\]
Here \(H_{c,R}\) keeps Weyl labels within distance \(R\) of \(c\); equivalently one can minimize the left side over all centers separately on every date. There are no admissible-trajectory, slow motion, commutation, or tracelessness requirements on \(X,c_j\). With the natural distance formulation, real torus centers follow by rounding to the nearest label and enlarging \(R\) by a bounded amount. Smaller masks inside the balls have at least the same escape. If \(X\) is any partial isometry of rank \(r\), then \(\eta(X)=1-r/N\). In particular full strength applies from rank one through every fixed positive codimension fraction; no uniform improvement for flat full-rank unitaries is inferred.

If \(X\) belongs to an actual phase band of \(Q\) of radius \(\Delta\), for **every** center \(c_0\),
\[
 \|(I-H_{c_0,R})X\|_2/\|X\|_2
 \ \ge\ \big(\sqrt{c\omega\eta(X)}-L\Delta\big)_+ .                 \tag{2}
\]
For every pair of actual normalized Floquet eigenvectors \(\phi,\psi\), including arbitrary choices in their eigenspaces, the cross-ambiguity law
\[
 \nu_{\phi,\psi}(d)=N^{-1}|\langle\phi,W_d\psi\rangle|^2
\]
is a probability on genuine modular labels and for **every** center \(c_0\)
\[
 \nu_{\phi,\psi}\big\{d:\operatorname{dist}(d,c_0)>R\big\}
   \ \ge\ c\,\omega(1-1/N).                                       \tag{3}
\]
This need not be a traceless eigenoperator (an individual eigenprojector is allowed). At \(R=N^\beta,\ \beta<1\), no translated ball contains all but a vanishing fraction of any such cross-ambiguity. This is a true physical matrix-coefficient conclusion; it does not assert pairwise eigenangle statistics.

## The exact filter with a plateau and bounded matrix operator norm

For \(r=\lceil R\rceil\) with \(2r<N/2\), let \(f_r(k)=(1-|k|_N/r)_+\) on the finite cyclic group and \(v_r(k)=2f_{2r}(k)-f_r(k)\). Then \(0\le v_r\le1\), it equals one for \(|k|_N\le r\), and it vanishes for \(|k|_N\ge2r\). The finite inverse transform of \(f_r\) is nonnegative with sum one: before normalization it is \(r^{-1}|\sum_{j=0}^{r-1}e^{2\pi i jx/N}|^2\), with the standard \(1/N\) in the inverse transform. Thus the Weyl coefficient multiplier by \(f_r\) in either coordinate is a convex combination of unitary Weyl conjugations (the symplectic characters realize that coordinate character). It has matrix operator-to-operator norm at most one. The multiplier by \(v_r\) consequently costs at most three in this norm and their two-coordinate product \(V_r\) costs at most nine. In HS norm it is a contraction. This smooth plateau avoids the potentially large operator norm of sharp truncation in the matrix operator norm. All assertions use exact finite cyclic kernels.

Put \(X_j=Q^j X\), \(Z_j=W_{-c_j}X_j\); left multiplication centers the Weyl labels up to phases and, crucially, \(Z_j^*Z_j=X_j^*X_j=Q^j(X^*X)\), independent of the chosen centers. Let \(Y_j=V_r Z_j\). Then
\[
 \|Y_j\|\le9\|X\|,\qquad
 \|Z_j-Y_j\|_2\le\|(I-H_{c_j,R})X_j\|_2.
\]
Every Weyl label of \(Y_j^*Y_j\) is a difference of two labels in the support box \([-2r,2r]^2\) modulo \(N\), so its shortest Euclidean norm is at most \(4\sqrt2 r\le9R\) for \(R\ge2\). The two mixed Hilbert–Schmidt product inequalities now give
\[
 \begin{split}
 \|(I-H_{9R})Q^j(X^*X)\|_2
 &\le \|Z_j^*Z_j-Y_j^*Y_j\|_2\\
 &\le(\|Z_j\|+\|Y_j\|)\|Z_j-Y_j\|_2
 \le10\|X\|\,\|(I-H_{c_j,R})X_j\|_2.                              \tag{4}
 \end{split}
\]
This does not require either summand of that product difference to commute, and would not follow just by translating the operator evolving under the original \(Q\).

Apply 1199cc10 (1) at \(9R\) to \(X^*X-(\mathrm{Tr}X^*X)I/N\), whose squared HS norm is exactly the numerator of \(\eta\). The scalar vanishes on the left of (4). Choose \(a'\) so \(9a'\) is within that theorem's permitted radius and \(\log(N/9R)\ge\tfrac12\log(N/R)\). Squaring and averaging (4) proves (1). The upper bound \(\eta\le1\) follows by each singular-value square being at most \(\|X\|^2\); Cauchy gives nonnegativity. For a rank-\(r\) nonzero partial isometry the singular values are \(r\) ones and the remainder zero, giving the displayed exact value.

For (2) take all centers equal and use the exact spectral estimate \(\|Q^jX-e^{ij\theta}X\|_2\le j\Delta\|X\|_2\) on the first \(L\) dates, followed by the direct-sum triangle as in 1199cc10. Finally \(X=|\phi\rangle\langle\psi|\) is an exact eigenoperator of \(Q\), whether or not its angle equals zero. Its normalized HS Weyl coefficient squares are precisely the stated \(\nu_{\phi,\psi}\), up to a harmless reflection of all labels according to Weyl convention; all centers are allowed. Orthogonality of \(W_d/\sqrt N\) proves normalization, and \(\eta=1-1/N\) proves (3). This result uses neither randomization nor an assumed design. It complements the arbitrary moving monitored-mask bound TRACE1703 but no statement of that theorem is needed here; the direct dynamical input is 1199cc10.

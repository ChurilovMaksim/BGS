# A sub-Heisenberg block alternative for the full pinned signed factorial problem

**BGS-TRACE-2030.** From the same short cross-channel record as [TRACE-2026](native_subheisenberg_block_inertia_local_law.md), one can compute a flag with two certified outcomes. Passing recovers **all** eigenangles, counted with multiplicity, to arbitrary fixed inverse-polynomial unfolded precision, not just at typical origins. Failure certifies a polynomial excess in one predetermined, admissible fixed-order factorial test of the **original unmarked spectrum**, not of the prepared states. At order two it also certifies polynomial Planck positive-mass growth. The flag is not evaluated here for the native map. An infinite failing subsequence refutes the strong signed factorial target along this tower (and therefore an all-odd-dimension version), but does not by itself refute weak Sine-two (rare dense clusters can matter to moments).

## The flag and its exponent budget

Fix \(0<\alpha,\beta<1\) with \(g=\alpha+\beta-1>0\). Choose any fixed integer \(p\ge2\) satisfying \(\rho=p g-\beta>0\), and put \(e=\rho/(4p)\). At \(N=41^n\) take the literal subpower closed pulse \(Y\), any predetermined \(N\)-dimensional passive unitary and deterministic input isometry of rank \(r=\lfloor N^\alpha\rfloor\), as in TRACE-2026. All cross-return matrices \(G_m=V^*U^m V\), \(V=YE\), are used only through \(M=\lfloor N^\beta\rfloor\). Choose accuracy exponent \(T>1\) fixed, and allow \(\|\widetilde G_m-G_m\|_{\rm op}\le rN^{-(4T+5)}\); as before negative blocks use adjoints and the zeroth is Hermitized. This is a polynomial precision sufficient for the deterministic spectral-count guarantees, not an optimal noise tolerance. There are \(r^2\) channel pairs: the statement shortens time, **not necessarily total data or computational cost**.

Let \(D=N^{1-\beta+e}\), \(Q=\lfloor N^{\alpha-e}\rfloor\), \(l_0=\max(1,\lfloor N/(8D)\rfloor)\), and let
\[
  L_D(z)=\left|l_0^{-1}\sum_{a=0}^{l_0-1}\exp(2\pi i a z/N)\right|^2
       =\sum_m b_m e^{2\pi i m z/N}.
\]
It has nonnegative coefficients of sum one, degree at most \(M\), value at least \(1/2\) when the circular unfolded distance \(|z|_N\le D\), and value at most \(C(1+|z|_N/D)^{-2}\) everywhere (bound by one near zero and use the sine quotient outside). The one-half lower bound follows because all summands have real part at least \(\cos(\pi/4)\) there. Compute from the return blocks only
\[
   \widetilde Z=\max_{y\;{\rm mod}\ N}
         (N/r)\sum_m b_m e^{-2\pi i m y/N}\operatorname{Tr}\widetilde G_m.
\]
The maximand is a real trigonometric polynomial. All threshold tests here are exact inequalities on the supplied record; no bit-complexity or finite-precision decision theorem at equality is claimed. Declare **failure** when \(\widetilde Z>Q/8\), and **pass** otherwise. The same test applies to the actual deterministic fixed-pin, fixed-coupling propagator.

Write \(W=(N/r)^{1/2}V\) in a deterministic eigenbasis of the passive unitary, with eigenangle coordinates \(x_i\) on the length-\(N\) circle. With probability \(1-O_A(N^{-A})\) for each fixed \(A\), simultaneously:
(a) each row has leverage \(1/2\le w_i=\|W_i\|^2\le 3/2\);
(b) on every set \(I_y=\{i:|x_i-y|_N\le D\}\) of size at most \(Q\), \(\|W_{I_y}W_{I_y}^*-I\|\le1/2\).
Indeed rerun the net and **fixed trace-moment** argument of TRACE-2026 §2 with \(t=N^{-e/4}\): \(rt^2/Q\asymp N^{e/2}\to\infty\). Include all \(N\) singleton index sets in its final \(O(N)\) union even in a very heavy interval. All parameters are fixed; no high-degree-uniform design statement is used. Work on this event. It holds eventually almost surely for any coupling of the pulse draws along the tower. It need not hold simultaneously for spectra chosen after the pulse.

## Failure is a genuine fixed-order signed obstruction

The corresponding exact maximand at \(y\) is \(Z(y)=\sum_i w_i L_D(x_i-y)\); the error before or after taking its maximum is at most \(N\max_m\|\widetilde G_m-G_m\|=o(1)\). Hence on a pass, every \(|I_y|\le4(\widetilde Z+o(1))\le Q\) for large \(N\), by the kernel and leverage lower bounds. Conversely on failure choose a maximizer, so \(Z(y)>Q/9\) eventually. Partition the circle into \(N\) arcs of length one, consecutive from that \(y\), with counts \(c_j\). By the kernel and leverage upper bounds and Hölder,
\[
   Q/9 < Z(y) \le C_p D^{\,1-1/p}\left(\sum_j c_j^p\right)^{1/p}.
\]
In fact the weights of these cells are bounded by \(C(1+\min(j,N-1-j)/D)^{-2}\) for \(0\le j<N\); the sum of their \(p/(p-1)\) powers is \(O_p(D)\). The partition may depend on \(Y\) and on the data, but the following lower bound for the true factorial statistic holds for **every** such partition. Put \(\kappa=\rho-(2p-1)e>0\); the displayed bound forces
\[
             N^{-1}\sum_j c_j^p \ge c_p\,Q^p/(N D^{p-1})
                               \ge c'_p N^\kappa.                       \tag{1}
\]
Choose once and for all a real nonnegative Schwartz test \(b\) on \(\mathbb R\) with \(\widehat b\in C_c^\infty\), \(\sup b<1\), and \(b\ge c_b>0\) on \([-1,1]\). For existence take the squared modulus of the inverse Fourier transform of a nonzero nonnegative even smooth compact bump, dilate the physical variable so its positive neighborhood of zero covers \([-1,1]\), and multiply by a small positive scalar. This \(b\) is independent even of the exponents and passive spectrum. In the native common-origin statistic
\[
  M_{p,N}(b)=\frac{1}{p!} E_X\sum_{i_1,\ldots,i_p\ {\rm distinct}}
         \ \prod_{a=1}^p\left(\sum_{k\in\mathbb Z} b(x_{i_a}-X+kN)\right),
\]
each origin \(X\) in a cell makes every ordered distinct tuple of its \(c_j\) labels contribute at least \(c_b^p\). This is exactly the finite factorial Fourier normalization in the [signed criterion](../../record/remaining_breakthrough_task_20261021.md), §3, by periodization and integration over \(X\). If the Fourier convention gives minus instead of plus in the weights, the chosen even real test is unchanged. For \(c_j\ge2p\), \((c_j)_p\ge2^{-p}c_j^p\); the remaining cells have \(\sum c_j^p\le (2p)^{p-1}N\). Thus (1) gives
\[
           M_{p,N}(b)-e_p(T_{N,b}) \ge c_{p,b} N^\kappa-O_{p,b}(1).       \tag{2}
\]
The exact finite Haar reference is uniformly bounded by \((\int b)^p/p!\), as in that criterion. This is a certificate from the short block data, **not** a claim that failure occurs infinitely often. For \(p=2\), available when \(2\alpha+\beta>2\), \(\sum_j c_j^2/N\) is bounded above by \(N^{-1}\#\{(i,j):|x_i-x_j|_N\le1\}\), including diagonal labels. Thus failure also certifies polynomial growth of the full normalized positive Planck mass (TRACE-1914 (5)), \(S_N(s)=N^{-2}\sum_{m\in\mathbb Z}e^{-s|m|/N}|\operatorname{Tr}U^m|^2\): the Poisson kernel at \(e^{-s/N}\), \(s>0\) fixed, is bounded below by \(c_sN\) on such pairs. In particular \(S_N(s)\ge c_s\sum_j c_j^2/N\).

## Passing gives a uniformly matched \(N\)-point spectrum

Set \(\ell=N^{-T}\), \(d=\ell/2\), \(\eta=N^{-2T}\), and use the signed filter and Fourier assembly of TRACE-2026 §3 with \(l=1+\lfloor(M-1)/s_0\rfloor\), where the **fixed integer** \(s_0\ge2\) is large enough that
\[
       1-\alpha+2(1-\beta)-(2s_0-2)e<-(4T+1).
\]
Here \(s_0\) denotes the power of the squared geometric-sum kernel, not an Abel parameter. Count eigenvalues of the measured Hermitian \(H_{y,d}\) above \(N^{-4T}\), and denote this integer by \(h(y)\). For all \(y\) on the pass branch, without any further exclusion of origins,
\[
        n_y(d-\eta)\le h(y)\le n_y(d),\qquad
          n_y(t)=\#\{i:|x_i-y|_N<t\}.                                  \tag{3}
\]
Indeed all \(|I_y|\le Q\), so the local row Gram lower bound applies at every center. As in that proof the normalized far contribution is
\(O(N^{1-\alpha+2(1-\beta)-(2s_0-2)e})=O(N^{-4T-1})\), and measured-matrix error is at most \(2N^3 r^{-1}\max_m\|\widetilde G_m-G_m\|\le2N^{-4T-2}\). On the right-inverse subspace supported on deep-interior labels the local Rayleigh quotient is at least \(c d\eta\asymp N^{-3T}\), strictly larger than these errors plus threshold. On the orthogonal kernel of the positive rows the exact full compression is nonpositive. This proves both inequalities, also when the passive spectrum has repetitions. Only the finite kernel power and detection precision, not maximal clock, change with \(T\).

Write \(\mu(dy)=h(y)dy/\ell\) and \(\bar\xi(dy)=n_y(d)dy/\ell\) periodically. The latter is the true unweighted spectrum convolved with a uniform length-\(\ell\) box. By (3) and integrating the endpoint bands label by label,
\[
          0\le\bar\xi-\mu,\qquad
          (\bar\xi-\mu)([0,N))\le 2N\eta/\ell=2N^{1-T}<1/2               \tag{4}
\]
eventually. Choose a cut \(c\) from the data alone with \(\mu([c-2\ell,c+2\ell])<1/2\). Such a cut exists since the spatial average of this continuous sliding-window mass is at most \(4\ell\). For definiteness take the first point in a fixed dense rational list satisfying the strict test. No true label can be within circular distance \(\ell\) of this cut: by the lower bound in (3) one such label alone would contribute at least \(1-2\eta/\ell>1/2\) to the indicated mass. In particular no box around a true label crosses the cut.

Unwrap at this cut, order the \(N\) true locations \(x_{(1)}\le\cdots\le x_{(N)}\), and define \(\hat x_j\) to be the \((j-1/2)\)-quantile **of unnormalized \(\mu\)**, i.e. the first coordinate at which its cumulative mass reaches \(j-1/2\). All \(N\) quantiles exist by (4). At \(x_{(j)}-\ell/2\) the cumulative smoothed true mass is at most \(j-1\); at \(x_{(j)}+\ell/2\) it is at least \(j\). Using (4) and continuity of both cumulative functions therefore yields
\[
                     |\hat x_j-x_{(j)}|\le\ell/2\qquad(1\le j\le N).      \tag{5}
\]
No choice of eigenvectors, separation, or numerical inversion across nearly repeated eigenvalues is used in this last step. The quantiles and cut use the reconstructed density, not inaccessible eigenlocations.

## What is and is not determined

On the pass branch use the \(N\) reconstructed unitary phases \(\exp(2\pi i\hat x_j/N)\). Equation (5) gives trace error at clock \(m\) at most \(\pi|m|\ell\), even though such long clocks need not have been measured. Hence the error in the canonical \(N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}U^m|^2\) is \(O(N^{1-T})\) by \(|\operatorname{Tr}|\le N\) and \(\sum |w(m/N)|\,m=O(N^2)\); the same estimate holds for the full positive Abel statistic at \(e^{-s/N}\), \(s>0\) fixed, by \(\sum m e^{-sm/N}=O_s(N^2)\). These are absolute errors; no prior bound for the statistics on this branch is imposed.

For a prescribed fixed order \(k\) and bounded Fourier cutoff \(HN\), each ordered distinct-label exponential in \(D_U(\mathbf m)\) changes by at most \(C_{k,H}\ell\). There are at most \(N^k\) such tuples and \(O_{k,H}(N^{k-1})\) zero-sum clock vectors. The normalized signed factorial statistic thus has absolute error \(O_{k,H,b}(N^{k-1-T})\), subtracting the identical finite Haar comparison on both sides. Take \(T\) appropriately large for each requested order or accuracy. The flag itself is independent of \(T\) for exact input; when approximate data are used for distinct accuracy budgets these are separately evaluated certificates.

Consequently, on the probability-one eventual good event, using the exact record, the restriction of the original all-order signed criterion **to the tower \(N=41^n\)** holds **if and only if** (i) eventually the flag always passes and (ii) for every fixed \(k,b\) the corresponding reconstructed signed difference, using a fixed \(T>\max(1,k-1)\), tends to zero. This two-way statement combines the verified failure certificate (2) with the uniform pass matching (5); it does not assert either outcome for the literal fixed-\(\tau\) map. No converse to convergence on all odd dimensions is obtained from a single tower. At \(p=2\) the same tower equivalence holds for the conjunction of bounded positive Abel mass and \(V_N\to8/3\), replacing (ii) by that conjunction for the reconstructed spectrum. For larger \(p\) an infinite failure subsequence is not asserted to violate the canonical signed scalar alone or weak point-process convergence. Weak observables without any flag assumption are handled separately by TRACE-2026. The deterministic adversary for a prechosen block at \(M=N/r-1\) there is not a matching probabilistic lower bound under the native pulse.

## Subquadratic data choices and a tower-only subpower schedule

For each fixed \(0<\beta<1\), choose \(\alpha=1-3\beta/5\) and \(p=3\). Then \(g=2\beta/5\), \(\rho=\beta/5\), \(e=\beta/60\), \(\kappa=7\beta/60\); \(r\asymp N/M^{3/5}\). The \(O(r^2(M+1))=O(N^2/M^{1/5})\) complex scalar entries are genuinely subquadratic. A failure certifies an excess of order \(M^{7/60}\) in the *same one fixed third-order test*. No bound on runtime or bit complexity is inferred from this number of scalar data. Alternatively, for any fixed \(0<\varepsilon<1\), take \(\beta=1-\varepsilon/4,\ \alpha=\varepsilon/2\), and any integer \(p>4\beta/\varepsilon\), \(p\ge2\). This gives strictly sub-Heisenberg time with only \(O(N^{1+3\varepsilon/4})\) scalar entries, at the price of an obstruction order depending on \(\varepsilon\); the precision exponent depends on the accuracy desired.

There also exist dimension schedules on the tower with \(M=N^{o(1)}\to\infty,\ r\asymp N/M^{3/5}=o(N)\) and \(o(N^2)\) scalar data preserving the exact-record criterion with the **fixed** order \(p=3\). Apply the preceding first choice on successive stages \(\beta_j=1/j,\ j\ge2\). Choose increasing stage starts on the tower large enough that at every later dimension with the fixed stage-\(j\) parameters: (a) the uniform pulse failure probability is at most \(N^{-2}\); (b) every flagged third-order discrepancy is greater than \(j\); (c) the pass localization and quantile conclusions hold for every integer \(T\in\{2,\ldots,j+2\}\); and (d) \(N^{1/j}\ge j^2\). Each finite set of requirements follows from the fixed-parameter bounds uniformly over passive systems, so these deterministic starts exist. For any requested fixed \(k\) and accuracy take one of those fixed integers \(T>k\) sufficiently large and discard finitely many stages. This does not claim that a prescribed logarithmic cutoff works for one pulse, nor a uniform estimate at growing order. A passing tower still says nothing about another odd subsequence.

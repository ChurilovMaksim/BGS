# The true synchronous Gram contact: angular equidistribution and radial delocalization of the full damped-pair resonance spectrum

Use the zero-characteristic odd physical levels of the fixed-strength map and its ordinary torus Gaussian Weyl frame \(g_x=W_xg,\ E_x=|g_x\rangle\langle g_x|/N\). Put \(R=\sqrt N,\ X=(\mathbb Z/N)^2,\ Q=U_N\otimes\bar U_N\), and define the genuine synchronous, soft Planck-contact multiplier on the pair space by
\[
 b(x,y)=|\langle g_x,g_y\rangle|^2,\quad
 B=\sum_{x,y\in X} b(x,y)\,E_x\otimes\bar E_y,\quad D_0=I-B,\quad T=D_0Q .
\]
This is at **unit** contact strength, not a perturbative Taylor coefficient. In particular \(\operatorname{Tr}T^m\) is the complete, signed two-shore Gabor expansion with \(\prod_{j=1}^m[1-b(x_j,y_j)]\) at the synchronous dates, by frame resolution and cyclicity. It is not a hard indicator of equal cells or a division by the scalar capacity of the label Gram. The theorem below concerns the *actual* \(N^2\) complex eigenvalues of this generally nonnormal \(T\), not only the singular values or an operator with randomly redrawn clocks.

**Theorem.** For all sufficiently large \(N,\ T\) is invertible. Write its eigenvalues with algebraic multiplicity as \(z_j=\exp(-s_j+i\theta_j),\ s_j\ge0\), \(\theta_j\) an angle in radians. With the ordinary numerical constant \(c_*=2\sum_{p\ge1}2^{-p}/p^2=2\operatorname{Li}_2(1/2)\),
\[
 {1\over N}\sum_{j=1}^{N^2}s_j\,\delta_{\theta_j}
       \ \rightharpoonup\ c_*\,{d\theta\over2\pi},
 \qquad {1\over N}\sum_{j=1}^{N^2}s_j^2\longrightarrow0.             \tag{1}
\]
Both conclusions hold after deleting the distinguished scalar/Bell eigenline. In particular **any \(O(N)\) resonances carry only \(o(N)\) of the physical logarithmic damping**, even if selected after seeing the entire damped spectrum (Cauchy–Schwarz). In every fixed nonempty angular arc a total asymptotic \(c_*N|I|/(2\pi)\) of damping is spread over more than order \(N\) resonances, and fixed-depth resonances carry \(o(N)\) of it. This is stronger than unweighted eigenangle convergence, which would not detect a set of order \(N\) among \(N^2\) eigenvalues. It does **not** identify the limiting individual scaled depths \(Ns_j\).

The exact determinant also enforces a positive lower bound at all Heisenberg clocks \(m/N\to t\ge0\):
\[
 \liminf {1\over N^2}\|T^m\|_{\rm HS}^2\ \ge\
 \liminf {1\over N^2}\sum_j |z_j|^{2m}\ \ge\ e^{-2t c_*}.             \tag{2}
\]
There is also a distinct, **label-scalar centered** experiment. Subtract the entire label covariance floor \(1/N\) from \(b(x,y)\) at each synchronous date, i.e. \(T_c=(I-B+I/N)Q\). For its actual eigenvalues \(e^{-s_j^c+i\theta_j^c}\), the signed log depths satisfy
\[
 {1\over N}\sum_j s_j^c\,\delta_{\theta_j^c}\ \rightharpoonup\
       (c_*-1){d\theta\over2\pi},\qquad
 {1\over N}\sum_j(s_j^c)^2\to0,\qquad
 \liminf_{m/N\to t}N^{-2}\|T_c^m\|_{\rm HS}^2\ge e^{-2t(c_*-1)} .       \tag{3a}
\]
The remaining mass is strictly positive, \(c_*-1=0.16448\ldots\), even after complete subtraction of this scalar. Some individual centered depths may be slightly *negative*, bounded below by \(-\log(1+1/N)\); the centered signed contact is not declared to be a contraction. Any \(O(N)\) resonances carry only \(o(N)\) even in absolute log mass. Proof is in §5; this is not obtained by just dropping one spectral atom.

These results remain true on the orthogonal complement of the Bell line. It is an actual all-shore *damped evolution* budget, not a lower bound on \(|\operatorname{Tr}T^m|\): radial weights do not prevent angular cancellation. In particular (1) is a fixed angular-scale weak limit, not a microscopic signed pair cancellation or Sine2 law. None of the following steps assumes a spectral gap of \(Q\); its exact fixed line and possible additional commutants are allowed.

## 1. Exact contact diagonalization and determinant

Identify the physical pair with HS matrices, so \(Q\) is conjugation by \(U_N\), and use the unit HS Weyl basis \(W_d/\sqrt N,\ d\in X\). The simultaneous source translations \(W_v\otimes\bar W_v\) act in this basis by all distinct characters. They leave \(B\) invariant because the label relation is a function of \(x-y\). Its exact eigenvalue at \(d\) follows directly from \(|\langle g_x,W_dg_y\rangle|^2/N^3\), the expectation of \(E_x\otimes\bar E_y\) in the unit Weyl vector:
\[
 b_N(d)=N^{-1}\sum_{a\in X} q_N(a) q_N(d-a),\qquad q_N(a)=|\langle g,W_a g\rangle|^2.                       \tag{3}
\]
Modulus removes the ordinary half phases; \(q_N(-a)=q_N(a)\). The scalar vector \(W_0/\sqrt N\) is an eigenvector of both \(D_0\) and \(Q\), with \(T\)-eigenvalue \(1-b_N(0)\). Its orthogonal complement is reducing for both factors. Do not confuse this one spectral line with the label-space scalar kernel \(J/N\), which is a different object.

Write \(\tilde d\) for the centered representative. For the actual normalized zero-fibre periodized Gaussian \(g(j)\propto\sum_{v\in\mathbb Z}\exp[-\pi(j+Nv)^2/N]\), uniformly in \(d\),
\[
 q_N(d)=e^{-\pi|\tilde d|^2/N}+O(e^{-cN}),\qquad
 b_N(d)=b_0(\tilde d/R)+O(e^{-c'N}),\quad b_0(\zeta)=\tfrac12e^{-\pi|\zeta|^2/2}.                        \tag{4}
\]
Here and below ordinary Gaussian weights use the real exponential. To verify the first estimate directly, unfold the position sum by one lift; the two Gaussian centers are separated by \(l+Nv\) for \(d=(u,l)\). Complete the real square and apply one-dimensional Poisson summation in the unfolded integer variable. Each term in the result has absolute value proportional to
\(\exp[-\pi((l+Nv)^2+(u+Nw)^2)/(2N)]\); its proportionality factor is \(\sqrt{N/2}\) divided by the original squared norm. The \(v=w=0\) term has phase one after multiplication by the ordinary Weyl half phase, and at \(d=0\) the formula normalizes the factor to \(1+O(e^{-cN})\). Every other term in the centered cell has at least one absolute coordinate \(\ge N/2\), with uniformly exponentially summable tails. Squaring proves the first assertion. Periodize this ordinary two-dimensional Gaussian (an exponentially small change), convolve as in (3), and unfold one lift. Completing squares gives \(\exp[-\pi|\tilde d+Np|^2/(2N)]\) times the shifted Gaussian sum \(N^{-1}\sum_a\exp[-2\pi|a-(\tilde d+Np)/2|^2/N]=1/2+O(e^{-cN})\); nonzero \(p\) contribute exponentially. This proves (4).

Thus \(D_0\ge I/3\) for large \(N\), \(\operatorname{Tr}B=O(N)\), and eigenvalue depths lie in \([0,\log3]\), by the norm and inverse norm bounds. The determinant gives
\[
 \sum_j s_j=\sum_d-\log(1-b_N(d)),\qquad
 {1\over N}\sum_j s_j\longrightarrow \int_{\mathbb R^2}\ell(\zeta)\,d\zeta=c_*,
 \quad \ell=-\log(1-b_0).
\]
The exponentially accurate multiplier, Gaussian tails and mesh \(R^{-1}\) give the integral. The series for \(\ell\) and \(\int e^{-\pi p|\zeta|^2/2}\,d\zeta=2/p\) give its value. Jensen applied to the \(N^2\) positive numbers \(e^{-2m s_j}\) gives (2); the Schur triangular form gives the HS comparison even with nondiagonal Jordan blocks. Removing the one reducing vector of bounded depth does not affect (1) or (2).

## 2. A finite-word large-\(N\) calculus in the actual doubled quantum space

We give details to control both noncommuting products and normalization \(N=R^2\), **not** the full ambient dimension \(N^2\). For any Schwartz function \(v\) on \(\mathbb R^2\) let \(V_N(v)\) be diagonal in the physical HS Weyl basis with multiplier \(v(\tilde d/R)\). A bounded product of finitely many operators can cyclically be written as
\[
 {\cal A}_N=V_N(v_1)Q^{a_1}V_N(v_2)Q^{a_2}\cdots V_N(v_k)Q^{a_k},\quad k\ge1,\ a_i\in\mathbb Z\ \hbox{fixed}.                                       \tag{5}
\]
We need:
* If total time \(a=\sum a_i\ne0\), then \(N^{-1}\operatorname{Tr}{\cal A}_N\to0\).
* At zero total time, move the powers of \(Q\) to the far right. In that order the factors are \(Q^{p_i}V_N(v_i)Q^{-p_i}\), \(p_i=a_1+\cdots+a_{i-1}\). If \(C f(x)=f(g(x))\) is the fixed classical pullback corresponding to \(Q\) in ordinary Weyl coordinates, then
\[
 N^{-1}\operatorname{Tr}{\cal A}_N\ \longrightarrow\
 \int_{\mathbb T^2}\int_{\mathbb R^2}\prod_i v_i\big((Dg^{p_i}(x))^{-T}\zeta\big)\,d\zeta\,dx .             \tag{6}
\]
The precise \(g=F\) or \(F^{-1}\) is fixed by the Heisenberg convention; volume preservation, uniform hyperbolicity and finite nonzero-time fixed sets hold for either in the ordinary axes. The order and signed times in (5) are not interchanged in the finite formula.

**Quantum to classical transfer.** Embed the Weyl basis isometrically as the torus Fourier modes \(e_d\) in the centered cell \(\Lambda_N\). Here \(\mathrm{Op}_N e_d=W_d\) in the normalized physical tracial HS convention, equivalently \(W_d/\sqrt N\) in the unnormalized norm. Extend \(Q\) as \(\widetilde Q\) by the identity on the orthogonal complement. The ordinary growing-frequency HS Egorov estimate proved in TRACE2484 §1 (f1cff891090c7c940b6b898d8784211a9755c5afaf48642e29647883a2c07667), also detailed in TRACE2498 §1 (ed030a9a...), gives for each fixed \(A,j\)
\[
 \sup_{|d|\le A\sqrt N}\|(\widetilde Q^j-C^j)e_d\|_{L^2}=O_{A,j}(N^{-1/2}) .                              \tag{7}
\]
For clarity, that estimate compares the original evolved Weyl with the quantization of \(e_d\circ g^j\): the cubic sine cost \(O_j(N^{-2}(1+|d|)^3)\) is \(O_{A,j}(N^{-1/2})\) here. The difference between the embedded quantization and the full continuous symbol is negligible: truncate to \(|k|<N/3\), where there is exactly no aliasing, and use \(\|e_d\circ g^j\|_{H^s}\le C_{j,s}(1+|d|)^s\). The aliased high-frequency HS norm and classical tail are \(O_{A,j,s}(N^{-s/2})\) by Cauchy–Schwarz in each residue with its Sobolev weights (\(s>2\)); signs of the ordinary aliases have modulus one. Negative fixed \(j\) uses the inverse fixed map. No operator-norm Egorov on *all* \(N^2\) modes is invoked.

In (5) replace \(V_N(v)\) by the full torus multiplier \(v(D/R)e_d=v(d/R)e_d\). The omitted tail at the cell boundary has trace norm \(o(R^2)\); (4) also allows replacement of \(B\) by \(V_N(b_0)\), and \(D_0^{-1}-I\) by \(V_N(b_0/(1-b_0))\), in the same trace norm. For finite products with at least one such multiplier the resulting trace errors are \(o(R^2)\), since the remaining operator norms are bounded. For compact support \(|d|\le A R\), (7) gives \(\|(\widetilde Q^j-C^j)v(D/R)\|_{\rm HS}=o(R)\) by summing the **squared errors** over the \(O_A(R^2)\) basis vectors. Its input rank is \(O_A(R^2)\); hence the trace norm is \(o(R^2)\). For general Schwartz \(v\), first truncate at a fixed large \(A\): the tail trace norm divided by \(R^2\) is uniformly small as \(A\to\infty\), by rapidly decreasing mesh sums. By cyclically rotating and replacing one power next to its multiplier at a time, all \(\widetilde Q^{a_i}\) in (5) can therefore be replaced by \(C^{a_i}\) at trace cost \(o(R^2)\), including when just one multiplier is present.

**Elementary classical kernel limit.** The torus kernel for \(v(D/R)\) is \(K_R(x-y)=R^2\sum_{z\in\mathbb Z^2}\check v(R(x-y+z))\), with inverse Fourier convention \(\check v(w)=\int e^{2\pi i w\cdot\zeta}v(\zeta)d\zeta\). The kernel of \(C^p v(D/R) C^{-p}\) is \(K_R(g^p(x)-g^p(y))\), since \(g\) preserves the normalized area. For fixed \(p\) this is bounded by \(C_LR^2(1+R\,{\rm dist}(x,y))^{-L}\) for every \(L\) since \(g^{\pm p}\) are smooth bi-Lipschitz. Products of any fixed number obey the same bound after decreasing \(L\), by integrating the other rapidly decaying factors along the torus chain (split at intermediate distance \(>\frac12{\rm dist}(x,y)\), preserve enough integrable decay in both factors). For \(a\ne0\) the terminal \(C^a\) evaluates the product kernel at \((x,g^{-a}x)\). Normalize by \(R^2\); the bound tends to zero for each \(x\) not fixed by \(g^a\) and is uniformly bounded. Every nonzero-time fixed set of the actual Anosov diffeomorphism is finite: the fixed points are uniformly isolated by \(Dg^a-I\) invertible at each and compactness rules out accumulation. Dominated convergence gives the first assertion, with no claimed rate or higher-time stationary-phase uniformity.

At \(a=0\), trace the product on the diagonal. Put the first point \(x\) and rescale the other offsets by \(R\). On any fixed bounded set of offsets the arguments of the inverse Fourier kernels converge to \(Dg^{p_i}(x)(z_i-z_{i+1})\), \(z_1=z_{k+1}=0\), by Taylor expansion and periodic local lifts; nonzero lattice terms vanish. The rescaled tails are uniformly integrable: successive edges have \(L^1\) mass \(O(1)\), and after placing the factor \(R^{-2}\) on one bounded kernel, any excursion beyond radius \(H/R\) requires at least one of the \(k\) edges to be larger than \(H/(kR)\), costing \(O_A((1+H)^{-A})\) by the preceding decay. For \(k=1\) the diagonal limit is direct. Thus the limit is the Euclidean convolution at zero of the \(k\) transformed inverse Fourier kernels. All derivative determinants are one, so Fourier inversion gives exactly (6). In particular all these principal symbols commute only *after* taking the limit.

## 3. Fixed-time log singular moments and the actual resonances

At any fixed integer \(m\ge1\) put \(Y_m=(T^m)^*T^m\). Its spectrum is in \([3^{-2m},1]\). For each polynomial \(P\) with \(P(1)=0\), expanding \(P(Y_m)\) gives a finite linear combination of words (5) of net time zero. All contributions without multipliers cancel because they are \(P(1)I\). By (6), the limit of \(N^{-1}\operatorname{Tr}P(Y_m)\) is the phase-plane integral of \(P(y_m)\), where the positive scalar principal symbol is
\[
 y_m(x,\zeta)=\prod_{j=1}^m \left[\,1-b_0\big((Dg^{-j}(x))^{-T}\zeta\big)\,\right]^2 .                   \tag{8}
\]
Indeed \(T^m=Q^m (Q^{-m}D_0Q^m)\cdots(Q^{-1}D_0Q)\), whose absolute square uses each of these factors twice; no commutation was assumed before passing to the local kernel limit. The limit extends to \(F(y)=\tfrac14(\log y)^2\): uniformly approximate \(F(y)/(1-y)\), with value zero at \(1\), by polynomials on \([3^{-2m},1]\), then multiply by \(1-y\). The trace error per \(N\) is bounded by \(\epsilon N^{-1}\operatorname{Tr}(I-Y_m)\le2m\epsilon N^{-1}\operatorname{Tr}B=O(m\epsilon)\), by the positive telescoping sum for \(I-(T^m)^*T^m\), contraction of \(T\), and \(I-D_0^2\le2B\). Integral error is bounded analogously by \(2m\epsilon\int b_0\) using unit cotangent Jacobians. This weighted approximation is needed since dividing by \(N\), not \(N^2\), would magnify an unrestricted uniform error.

It follows that, with \(\ell=-\log(1-b_0)\),
\[
 \lim_{N\to\infty} {1\over N}\operatorname{Tr}(\log|T^m|)^2
    =\int \left[\sum_{j=1}^m
       \ell\big((Dg^{-j}(x))^{-T}\zeta\big)\right]^2 dx\,d\zeta
    \ \le C m ,                                                       \tag{9}
\]
where the last \(C\) is independent of \(m\). To check this uniformity, the maps \((x,\zeta)\mapsto(g^j(x),(Dg^j(x))^{-T}\zeta)\) are volume-preserving and compose exactly. For a pair of summands only the difference time \(p\) remains. Since \(0\le\ell(z)\le2 b_0(z)\), the two-Gaussian integral is bounded by \(C/\sqrt{\det(I+A^T A)}\), where \(A=(Dg^p)^{-T}\). Area preservation and the true uniform unstable expansion give its largest singular value \(\ge c e^{c'|p|}\), uniformly in base point (for negative time use inversion). Thus the overlap is \(O(e^{-c'|p|})\), and the \(m^2\) terms have total \(O(m)\). No estimate uniform in time is required for the preceding **quantum-to-classical limit**: first let \(N\to\infty\) at each fixed \(m\), then \(m\to\infty\) in the resulting upper bound.

Finally, the ordered logs of the modulus of eigenvalues of \(T^m\) are majorized by the ordered logs of its singular values. Indeed each product of the top \(k\) eigenvalue moduli is bounded by the norm of the \(k\)-th exterior power, the product of the top \(k\) singular values; determinants give equality at total dimension. Negating and reversing both lists preserves majorization, and hence convexity of the square gives \(m^2\sum_j s_j^2\le\operatorname{Tr}(\log|T^m|)^2\). Explicitly for nonnegative lists the sum of \((x-u)_+\) is the maximum of partial sums minus \(ku\), and integration in \(u\) gives the square inequality. From (9), \(\limsup_N N^{-1}\sum_j s_j^2\le C/m\) for every fixed \(m\). This proves the radial statement for the eigenvalues with algebraic multiplicities, even if the damped evolution is highly nonnormal.

## 4. Angular law of the *damping mass*

For every fixed integer \(k\ge1\), \(T^{-*}:=(T^*)^{-1}=D_0^{-1}Q\). Hence
\[
 \operatorname{Tr}[(T^{-*})^k-T^k]=
       \sum_j e^{ik\theta_j}\big(e^{ks_j}-e^{-ks_j}\big).                \tag{10}
\]
Expand the left side in \(D_0=I-B,\ D_0^{-1}=I+(D_0^{-1}-I)\). The identical empty word \(Q^k\) cancels without approximation. Each remaining term has at least one rapidly decaying multiplier, by (4) and the uniform lower bound on \(D_0\), and fixed nonzero net time \(k\). The nonzero-time part of §2 gives \(N^{-1}\operatorname{Tr}[(T^{-*})^k-T^k]\to0\). Since \(s_j\le\log3\), \(e^{ks_j}-e^{-ks_j}=2ks_j+O_k(s_j^2)\); the radial result already proved eliminates the total error after normalization by \(N\). Thus every nonzero Fourier coefficient of the damping measure in (1) tends to zero (negative \(k\) by conjugation); its total mass tends to \(c_*\), proving its weak angular limit. Using \(T^{-1}\) would reverse the angle term by term; (10) directly aligns it. In this even, real Gram contact the spectrum is in fact conjugation symmetric, since taking adjoints of HS vectors intertwines both factors, so equality of some *summed* traces is not a test of the correct eigenvalue-by-eigenvalue alignment.

## 5. Removing the label-space scalar floor, not just the Bell eigenline

The Gram matrix \(b(x,y)\) on the \(N^2\) labels is PSD (it is the HS Gram of the unit packet projectors), and every row sums to \(N\) by the tight frame. Its maximal removable PSD constant kernel is therefore exactly \(J/N\): on the constant label vector its eigenvalue is \(N\), and on the orthogonal complement the constant kernel vanishes. At the physical pair level \(\sum_{x,y}E_x\otimes\bar E_y=I\); the centered contact is *exactly* \(B-I/N\). Put \(a_N=1+1/N\), \(\widetilde T=(I-B/a_N)Q\), so that \(T_c=a_N\widetilde T\). §§1–4 apply to \(\widetilde T\) with the same limiting multiplier \(b_0\): the \(O(1/N)\) relative change in the multipliers has trace norm \(O(N^{-1}\operatorname{Tr}B)=O(1)=o(N)\); the logs and reciprocals have the same control by the uniform lower bound. Equivalently replace \(b_N\) throughout by \(b_N/a_N\).

The unweighted angles of \(\widetilde T\) are equidistributed on the circle. For each fixed \(k\ge1\),
\(|\operatorname{Tr}(\widetilde T^k-Q^k)|\le k\operatorname{Tr}B/a_N=O_k(N)\) by contraction telescoping and trace norm, and \(\operatorname{Tr}Q^k=|\operatorname{Tr}U_N^k|^2=O_k(1)\) by the genuine unnormalized short trace estimate TRACE2218. Replacing the radial factor \(e^{-k\tilde s_j}\) by one in this trace costs at most \(k\sum\tilde s_j=O_k(N)\), hence the nonzero unweighted Fourier coefficients normalized by \(N^2\) vanish. Now \(s_j^c=\tilde s_j-\log a_N\) with the same angles, and \(N\log a_N\to1\). Subtracting these unweighted angular measures from the tilted positive damping limit, with their indicated normalization, gives exactly the signed limit (3a). The square sum divided by \(N\) still tends to zero since \(N(\log a_N)^2\to0\). Jensen/Schur again gives the survival bound including the slightly expansive centered evolution. Finally \(c_*>1\) already from the first two positive series terms. Deleting the single distinguished Bell summand changes the normalized masses by \(O(1/N)\).

**Sources, restrictions.** TRACE556 / FM013 for the genuine zero-fibre Gaussian frame; TRACE2218 and TRACE2484 §1 (physical ordinary Weyl calculus and the cubic HS fixed-time symbol estimate at frequencies \(O(\sqrt N)\)); the original fixed-map smooth Anosov/area contract already used there. TRACE2498's two-ended tangent overlap is related and explains the corridor, but does not by itself establish the above open-product/spectral conclusions. All finite-word calculus, weighted log functional calculus, nonnormal majorization and reciprocal-angle argument are given here. Scope is the specified translation-invariant Gaussian Gram contact at fixed strength on the unaveraged original \(Q\). Nothing herein controls eigenangle spacings or \(\operatorname{Tr}T^{\lfloor tN\rfloor}\) by cancellation.

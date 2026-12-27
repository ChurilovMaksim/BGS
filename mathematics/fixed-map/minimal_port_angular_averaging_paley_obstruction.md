# Minimal-port angular averaging and a coherent all-pair obstruction

**Registry:** BGS-TRACE-1549.

The general determinant-averaging principle is not new: the full independent Haar formula below is the unitary Cayley form of Graf--Vaghi (2006), Lemma 1, Eq. (4), arXiv:math-ph/0604033, and their higher-dimensional bound. TRACE-1349 already gives factorial bounds for an auxiliary independently refreshed phase ensemble on the actual kick basis. The additional statements here use one fewer randomized port by integrating the true spectral angle, isolate the correlated two-phase threshold, and give an explicit nonnative coherent obstruction simultaneously at every port pair. The literal zero-twist pair count remains open.

## Minimal number of randomized ports

Let \(U\) be any finite unitary, \(J\) a set of \(k\ge1\) coordinates, and \(D\) a diagonal phase multiplier on \(J\), identity elsewhere; all outside phases may be absorbed into the fixed background. Write \(H_V(z)=(I-zV)^{-1}+(I-zV)^{-*}-I\). Independently refresh any \(k-1\) phases in \(J\) with normalized Haar law, fixing the last phase. For each \(0\le r<1\),
\[
 \mathbb E_{k-1}\int_0^{2\pi}\det[H_{DU}(re^{i\theta})]_{JJ}\,\frac{d\theta}{2\pi}\le1. \tag{1}
\]
All determinants here are of compressions. If \(I_\theta\) is the arc of half-width \(0<x\le\pi/2\) centered at \(-\theta\), the same average of \(\det[\mathbf1_{I_\theta}(DU)]_{JJ}\) is at most \((\sin x)^k\). In particular it is \(O(N^{-k})\) at Planck angular scale \(x=c/N\). The universal number of refreshed ports is sharp for \(k\ge2\).

For the proof put \(E=J^c\) and \(T(z)=zU_{JJ}+z^2U_{JE}(I-zU_{EE})^{-1}U_{EJ}\). This is analytic, \(T(0)=0\), and \(\|T(z)\|\le |z|\) by unitarity: for \(y=z(I-zU_{EE})^{-1}U_{EJ}x\), \(U(x,y)=(T(z)x/z,y/z)\), with the case zero immediate. Schur elimination gives the compressed resolvent \((I-D_JT)^{-1}\), hence
\[
 F_T(D_J):=\det[H_{DU}(z)]_{JJ}=\frac{\det(I-TT^*)}{|\det(I-D_JT)|^2}. \tag{2}
\]
Write \(T=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)\), \(D_J=\operatorname{diag}(u,V)\), and \(f=a+b(I-Vd)^{-1}Vc\). Then \(\det(I-D_JT)=\det(I-Vd)(1-uf)\). Let \(x=(1,b(I-Vd)^{-1}V)\), \(M=I-TT^*>0\). Since \(xT=(f,x_EV^*)\),
\[
 1-|f|^2=xMx^*\ge\det M/\det M_{EE},\qquad M_{EE}=I-dd^*-cc^*\preceq I-dd^*.
\]
The lower bound is the positive Schur complement, obtained by minimizing over rows with first coordinate one. Integrating \(u\) using \(\int|1-uf|^{-2}du=(1-|f|^2)^{-1}\) and determinant monotonicity gives \(\int F_T(\operatorname{diag}(u,V))du\le F_d(V)\). After \(k-1\) such pivots the remaining scalar entry \(s(z)\) of \(T(z)\) is analytic and contractive, vanishing at zero. Its remaining factor with fixed phase \(v\) is \(\operatorname{Re}(1+vs(z))/(1-vs(z))\), harmonic with value one at zero. Its angular mean is exactly one, proving (1). For the projector claim choose \(r=\cos x/(1+\sin x)\); the scalar Poisson kernel is at least \(1/\sin x\) throughout the arc. Compare positive operators and their compressed determinants. For sharpness take a diagonal background with two coincident unsampled eigenvalues: \(k-2\) refreshed phases leave the angular factor \(\int P_r^2=(1+r^2)/(1-r^2)\), unbounded. Simple diagonal examples with two unsampled eigenangles separated by \(o(1-r)\) have the same divergence by continuity and the exact Poisson convolution. For projector arcs, coincidence costs only one factor of arc length for the unsampled pair, giving order \(x^{k-1}\) instead of \(x^k\); separations \(o(x)\) also suffice. The angular average is not an independent physical kick phase; (1) does not concern the unrefreshed full pin for \(k\ge2\).

## Exact two-port profiles

For strict \(2\times2\) contraction \(T=(\begin{smallmatrix}a&b\\c&d\end{smallmatrix})\), put \(p=ad-bc,\ \Delta=\det(I-TT^*)\), \(A=1+|d|^2-|a|^2-|p|^2\), \(B=d-\bar a p\). In (2), integrate the first phase \(u\) holding \(v\) fixed, obtaining \(\Delta/(A-2\operatorname{Re} Bv)\), where the denominator is strictly positive. Direct expansion gives \(A^2-4|B|^2=(\Delta+|b|^2+|c|^2)^2-4|bc|^2\). Integration thus gives the exact independent Haar mean
\[
 L(T)=\frac{\Delta}{\sqrt{[\Delta+(|b|-|c|)^2][\Delta+(|b|+|c|)^2]}}. \tag{3}
\]
In fact the pinned integrand is \(L(T)P_h(v)P_{(a-pv)/(1-dv)}(u)\), with \(h=2B/(A+\sqrt{A^2-4|B|^2})\), \(P_w(t)=(1-|w|^2)/|1-tw|^2\). To identify the prior result, set \(C=i(I+T)(I-T)^{-1}\), \(u_j=(x_j-i)/(x_j+i)\). Then \(\det(I-DT)=\det(X+iI)^{-1}\det(X+C)\det(I-T)\), \(\det\operatorname{Im}C=\Delta/|\det(I-T)|^2\). The Haar Jacobians cancel, yielding exactly the Graf--Vaghi integral (up to \(x\mapsto-x\)).

For a correlated common phase \(u=e^{it},v=e^{i\varphi}e^{it}\), set \(S=\operatorname{diag}(1,e^{i\varphi})T\), eigenvalues \(\lambda_1,\lambda_2\), losses \(d_j=1-|\lambda_j|^2\). Poisson convolution gives instead
\[
 \int_\mathbb T F_T(e^{it},e^{i\varphi}e^{it})\,dt
 =\frac{\Delta}{d_1d_2}\frac{1-|\det T|^2}{|\lambda_1-\lambda_2|^2+d_1d_2}. \tag{4}
\]
The measure in (4) is normalized. Schur triangular form with off-diagonal \(\nu\) gives \(\Delta=d_1d_2-|\nu|^2\), and \(|1-\lambda_1\bar\lambda_2|^2=|\lambda_1-\lambda_2|^2+d_1d_2\). This proves (4), including repeated eigenvalues. A sufficient uniform condition is \(|\lambda_1-\lambda_2|^2\gtrsim 1-|\det T|^2\), sharp in order for comparable near-unit normal spectra. In the example \(T=r(\begin{smallmatrix}\cos\epsilon&i\sin\epsilon\\i\sin\epsilon&\cos\epsilon\end{smallmatrix})\), \(\varphi=0\), the average (4) is exactly \((1+r^2)L(T)^2/(1-r^2)\). At \(r=e^{-1/N},\epsilon=\log N/N\), this is of order \(N/\log^2N\) while \(L(T)\asymp1/\log N\). This comparison holds at fixed \(T\), not by replacing a varying \(T(re^{i\theta})\) with a constant.

## A coherent obstruction at every pair, with the true spectral angle

There is a family of simple-spectrum nonnative unitary matrices on the very tower \(q=41^n\) with one-step classical transition gap at least \(1-3/q\), all entries of the classical transition of size at most \(C/q\), and for **each** distinct coordinate pair \(J\),
\[
 \int L(T_J(re^{i\theta}))\,\frac{d\theta}{2\pi}\asymp_a \frac{\log q}{\sqrt q},\qquad
 \int\det[H_U(re^{i\theta})]_{JJ}\,\frac{d\theta}{2\pi}\sim \frac q{2a},\qquad r=e^{-a/q},\ a>0. \tag{5}
\]
Thus excellent conditional two-port Haar means, even vanishing for all pairs simultaneously, together with simplicity and one-step mixing, cannot imply the pinned positive trace bound \(O(q^2)\). The full pinned adjoint Poisson trace at radius \(r^2\) (also at radius \(r\) by changing \(a\)) is \(\Theta_a(q^3)\) instead.

To prove this, use the standard quadratic-character (Paley) matrix \(K_{xy}=\chi(x-y)\) of \(\mathbb F_q\), \(\chi(0)=0\), with all-ones matrix \(J_0\). Since \(q\equiv1\pmod4\), \(K^*=K\), \(KJ_0=0\), and \(K^2=qI-J_0\). The off-diagonal character sum follows from the count of \(s^2=t(t-1)\), which has \(q-1\) solutions by \((2t-1-2s)(2t-1+2s)=1\). Hence \(W=K/\sqrt q+J_0/q\) is a real symmetric unitary involution. Its eigenvalue multiplicities are \((q\pm1)/2\) by its trace one. The stochastic matrix \(P_{xy}=|W_{xy}|^2\) on the centered space is \(-I/q+2K/q^{3/2}\), with eigenvalues \(1/q,-3/q\).

For every pair write \(H=W_{JJ}\). Its eigenvalues \(\mu_\pm=q^{-1}\pm|q^{-1}+\chi(i-j)/\sqrt q|=O(q^{-1/2})\) give the exact port return \(T_J(z)=I-(1-z^2)(I+zH)^{-1}\), with eigenvalues \(t_\mu=z(z+\mu)/(1+\mu z)\) and
\[
 1-|t_\mu|^2=(1-r^2)\left[1+\frac{r^2(1-\mu^2)}{|1+\mu z|^2}\right]\asymp_a q^{-1}.
\]
Thus \(\Delta\asymp_a q^{-2}\) and \(|b|=|c|=|z(1-z^2)W_{ij}|/|(1+\mu_+z)(1+\mu_-z)|\asymp_a |1-z^2|/\sqrt q\). Formula (3) and integration of \((1+q\sin^2\theta)^{-1/2}\) give the first part of (5). For the pin, \(H_W(z)_{JJ}\) has eigenvalues \((1+\mu)P_r(e^{i\theta})/2+(1-\mu)P_r(-e^{i\theta})/2\). Integrating the determinant and using Poisson convolution gives exactly
\[
 \frac{1+\det H}{2}\frac{1+r^2}{1-r^2}+\frac{1-\det H}{2}\frac{1-r^2}{1+r^2}\sim q/(2a).
\]
The total pin at adjoint radius \(r^2\) is \(\Theta_a(q^3)\) since it has two clusters of multiplicity comparable to \(q\), or by summing the principal minors in the identity \(\int(\operatorname{Tr}H_W)^2=\operatorname{Tr}K_{\operatorname{Ad}W}(r^2)\) and adding \(\int\operatorname{Tr}H_W^2=q(1+r^2)/(1-r^2)=O(q^2)\).

To remove degeneracy choose a diagonal unitary \(D_0\) with \(\|D_0-I\|\le q^{-5}\) and \(D_0 W\) simple. Such points exist in every phase box: TRACE-1349's fully independent second-factorial bound, applied to this fixed middle matrix and a partition into \(M\) arcs, bounds the probability of repeated eigenvalues by \(q^2/(2M)\) for all \(M\). The transition matrix remains exactly the same. On radius \(r\) the full resolvent changes in norm by \(O_a(q^{-3})\); compressed resolvents have real part at least \(I/2\), hence inverse norm at most two, and each \(T_J\) changes by \(O_a(q^{-3})\), uniform in pair and angle. The losses remain \(\asymp_a q^{-1}\), therefore \(\Delta\asymp_a q^{-2}\). Each off-diagonal magnitude differs by \(O_a(q^{-3})\), so \(|b|+|c|\asymp_a |1-z^2|/\sqrt q\) (the original minimum is order \(q^{-3/2}\)); \(||b|-|c||=O_a(q^{-3})\). This proves the first asymptotic in (5) for the perturbed family via (3). The positive compressed kernels have norm \(O_a(q)\), hence their determinants change by \(O_a(q^{-2})\) uniformly, retaining the second asymptotic. The clusters of original eigenangles stay within \(O(q^{-5})\) by unitary spectral perturbation (or use the integrated principal minors), so the full adjoint Poisson lower bound persists.

These are not literal quantized cat maps and do not reproduce the higher-time native estimates. The example says exactly which information is insufficient: conditional phase averaging, simplicity and one-step mixing. It does not refute BGS or give a counterexample to a proof using additional physical chronology. The required deterministic simultaneous pin control remains open.

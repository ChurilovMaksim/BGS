# Quantitative full damped resonance depth and angular discrepancy through logarithmic clocks

**Result.** In the physical single-level pair space \(Q=\mathrm{Ad}\,U_N\), diagonalize marks in the ordinary unit HS Weyl basis \(W_d/\sqrt N\) on the centered label cell. Include the exact synchronous Planck Gram contact of b74c239b, with \(R=\sqrt N\), or more generally \(B=V_N(b)\) with coefficients \(b(\tilde d/R)\) for any fixed nonnegative Schwartz \(b\) on \(\mathbb R^2\), \(\sup b<1\). Take
\[
 R\to\infty,\quad R=o(N^{2/3}),\quad
 \epsilon=R^{-1}+R^3/N^2,\quad L=1+\log(1/\epsilon),\quad H_*=1+\log L.
\]
Only sufficiently large dimensions with \(L>1\) are used. For the actual Gaussian contact \(b(\zeta)=\frac12\exp(-\pi|\zeta|^2/2)\) with uniformly exponentially small coefficient errors, as proved in b74c239b. More general scales here are a quantitative companion for explicit Weyl multipliers; they do not represent the same original Gram contact at a different scale.

Write the eigenvalues, with algebraic multiplicity, of \(T=(I-B)Q\) as \(\exp(-s_j+i\theta_j)\). Put \(\ell=-\log(1-b),\ c_b=\int\ell\). Then for all arcs \(I\) in radians,
\[
 \sum_j s_j^2\le C_b{R^2\over L},\qquad
 \sup_I\left|{1\over R^2}\sum_{\theta_j\in I}s_j-c_b {|I|\over2\pi}\right|
      \le {C_b\over H_*}.                                            \tag{1}
\]
After the physical scalar centering \(T_c=(I-B+\alpha_N I)Q,\ \alpha_N=\operatorname{Tr}B/N^2\), the same estimates hold for the actual **signed** centered depths and the mass \(c_b-\int b\). For the literal soft Gram mark, \(\alpha_N=1/N\) exactly, \(c_b=2\operatorname{Li}_2(1/2)\), \(L\asymp\log N\): every set of depth \(>\delta>0\) carries at most \(C N/(\delta\log N)\) total positive log damping. The angular discrepancy is \(O(1/\log\log N)\), not \(O(1/\log N)\). In particular arcs wider than this floor have the corresponding relative damping budgets. Neither fixed original particle spacings nor full canonical signed Heisenberg traces are inferred. All constants depend on the fixed map and profile only.

## 1. Quantitative near-commutativity in true HS norm

Let \(V_R(v)e_d=v(d/R)e_d\) in the infinite torus Fourier basis. Embed the physical ordinary HS Weyl basis into the centered torus Fourier cell as in b74c239b and extend its unitary by the identity outside; call it \(\widetilde Q\). Denote by \(Cf(x)=f(g(x))\) the corresponding true smooth area Anosov pullback. With \(\|\cdot\|_2\) denoting the *unnormalized* HS norm of operators on this embedded space, for every fixed Schwartz profile \(v\) and integer \(p\),
\[
 \|(\widetilde Q^p-C^p)V_R(v)\|_2\le C e^{C|p|}R\epsilon.             \tag{2}
\]
Precisely, on each centered mode \(d\) the native cubic-sine proof in TRACE2484 §1, repeated in detail in ed030a9a §1, bounds the physical comparison by
\(C e^{C|p|} N^{-2}(1+|d|)^3(1+((1+|d|)/N)^s)\), with a fixed integer \(s>3\). The classical Fourier tail and embedding alias error add \(C e^{C|p|}((1+|d|)/N)^s\), by the same weighted Cauchy argument for the true Sobolev norm of \(e_d\circ g^p\). For modes outside the cell the trivial error 2 is bounded by the latter power up to a constant. Sum squares against \(|v(d/R)|^2\): every fixed \(a\)-power of \(1+|d|\) has weighted squared sum \(O(R^{2+2a})\). Since \(R\le N\) eventually this gives the stronger relative factor \(O(R^3/N^2+(R/N)^s)\), hence (2). The native Egorov used here follows directly from unnormalized-before-aliasing ordinary Weyl sine commutator and a telescoping Duhamel; its constants for each fixed Sobolev order grow at most exponentially in \(|p|\), including inverse time. This is a weighted **sum of squared vector errors**, not operator-norm approximation of the whole undamped propagator. Truncating \(V_R(v)\) at the outer finite cell boundary costs \(O_A(R(R/N)^A)\) in HS norm and \(O_A(R^2(R/N)^A)\) in trace norm. Exponential coefficient errors in the native Gram contact are negligible even in these trace norms.

Let \(A=-\log(I-B)\), \(A_p=Q^{-p}A Q^p\), \(0\le A_p\le a I\) for a fixed \(a\). Then (2), its adjoint, and these cutoff bounds compare \(A_p\), extended by zero, to \(C^{-p}V_R(\ell)C^p\) up to \(C e^{C|p|}R\epsilon\) in HS norm. We show
\[
 \|[A,A_p]\|_2\le C e^{C|p|}R\epsilon,\qquad
 {1\over R^2}\operatorname{Tr}(AA_p)
     \le C e^{-c|p|}+C e^{C|p|}\epsilon .                            \tag{3}
\]
Here is a kernel proof with constants. For \(h=g^{-p}\), its fixed-order \(C^s\) and inverse norms are \(O(e^{C_s|p|})\), by composition of the smooth fixed map. The kernel of \(C^{-p}V_R(\ell)C^p\) is the periodic inverse-Fourier kernel \(R^2\sum_z\check\ell(R(h(x)-h(y)+z))\), since \(h\) preserves area. At cost \(C e^{C|p|}\) in HS norm, it can be replaced by the left-frozen kernel
\[
 K_p(x,y)=R^2\sum_{n\in\mathbb Z^2}\check\ell(R\,Dh(x)(x-y+n)).
\]
To see the cost, fix also an arbitrary large decay order \(a_0\). For \(\operatorname{dist}(x,y)=d\le c e^{-C_1|p|}\), Taylor on centered lifts changes the argument by \(O(R e^{C|p|}d^2)\). Choose \(C_1\) large so the interpolation segment between the two central arguments stays of norm at least \(c R e^{-C|p|}d\) (use the inverse derivative bound, and ensure the \(h\)-lift difference is less than one half). The mean-value bound with rapid decay then costs at most \(C e^{C'|p|}R(1+Rd)^{-a_0}\) on the full kernel. All noncentral lattice terms obey the same bound using sufficiently many decaying powers, the inverse derivative and the small centered lifts. Away from this local region, both kernels have bounds \(C e^{C|p|}R^2(1+Rd)^{-a_0-1}\), since both torus maps are bi-Lipschitz and the frozen linear map is boundedly invertible; here the extra factor \((1+Rd)^{-1}\le e^{C_1|p|}/R\) pays the needed power. Integrating the square of the pointwise error over \(x,y\) yields the asserted HS error. All constants are exponential in \(|p|\) for the *fixed* number of needed derivatives/weights, not exponential in an increasing symbol order.

Writing \(\kappa_p(x,z)=\check\ell(Dh(x)z)\), both it and its \(x\)-derivative are bounded by \(Ce^{C|p|}(1+|z|)^{-a_0}\). In \(V_R(\ell)K_p\) one may replace the \(x\)-parameter of the second factor at the intermediate point \(w\) by its value at output \(x\). The error retains the localized bound \(Ce^{C|p|}R(1+R\,{\rm dist}(x,y))^{-a_0+3}\): integrate the two rapid kernels, using the derivative estimate and the extra factor \({\rm dist}(w,x)\) to gain \(1/R\). More explicitly, \({\rm dist}(w,x)(1+R{\rm dist}(w,x))^{-a_0}\le R^{-1}(1+R{\rm dist}(w,x))^{-a_0+1}\) and convolution of two such periodized tails loses only fixed powers. With parameter frozen the two ordinary periodic convolutions commute, and the result is exactly \(K_p V_R(\ell)\). Thus the classical commutator costs \(Ce^{C|p|}\) in HS. The transferred quantum error in (2) is multiplied only by bounded operator norms on the other factor, proving the first part of (3).

For the second, the centered trace pairing after replacing \(A_p\) by \(K_p\) and \(A\) by \(V_R(\ell)\) costs \(C e^{C|p|}R^2\epsilon\) since the latter's HS norm is \(O(R)\). Exactly \(\operatorname{Tr}(V_R(\ell)K_p)=\sum_d \ell(d/R)\int\ell((Dh(x))^{-T}d/R)\,dx\), by testing the left-frozen Fourier multiplier on single modes. Divide by \(R^2\) and substitute the integral with error \(C e^{C|p|}/R\) from the mesh cells and the first derivatives with decaying weights. The limiting pair integral is \(O(e^{-c|p|})\) for *all* Schwartz \(\ell\): in singular coordinates of \(Dh^{-T}\), one factor is bounded by \(C(1+|\zeta_2|)^{-3}\) and the other by \(C(1+\lambda|\zeta_1|)^{-3}\), where \(\lambda\ge c_0e^{c|p|}\) is its largest singular value by volume preservation and hyperbolicity. Integration gives \(O(1/\lambda)\), proving (3).

## 2. A logarithmic raw spectral-squares bound at the natural damping scale

For positive self-adjoint bounded \(A',B'\),
\[
 \|e^{-A'}e^{-B'}-e^{-(A'+B')}\|_2\le\tfrac12\|[A',B']\|_2.
\]
Indeed \(X(t)=e^{-tA'}e^{-tB'}\) satisfies \(X'+(A'+B')X=[B',e^{-tA'}]e^{-tB'}\), whose HS norm is at most \(t\|[A',B']\|_2\) by a second Duhamel and contraction of all semigroups. Integrate \(0\le t\le1\). Applying this with the sum of earlier \(A_i\)'s gives
\[
 \|e^{-A_m}\cdots e^{-A_1}-e^{-F_m}\|_2\le
 \tfrac12\sum_{i<j}\|[A_i,A_j]\|_2 \le C e^{Cm}R\epsilon,\quad F_m=\sum_{j=1}^m A_j .
\]
The commutator depends only on the date difference by physical unitary invariance. Since \(T^m=Q^m e^{-A_m}\cdots e^{-A_1}\), the two positive squares \(|T^m|^2,e^{-2F_m}\) differ by at most \(2C e^{Cm}R\epsilon\) in HS. Both are \(\ge e^{-2am}I\). The resolvent integral for log yields the HS-Lipschitz bound \(e^{2am}\) on this interval: divide the resolvent identity difference by the two shifted denominators and integrate their common scalar upper bound \((t+e^{-2am})^{-2}\) in \(t\ge0\). Consequently \(\|\log|T^m|+F_m\|_2\le C e^{C'm}R\epsilon\).
By (3),
\[
 \|F_m\|_2^2\le C R^2(m+e^{Cm}\epsilon).
\]
Choose \(m=\lfloor cL\rfloor\) with \(c>0\) sufficiently small for all these fixed constants. Then \(\|\log|T^m|\|_2^2\le C R^2m\); exterior power majorization as in b74c239b gives \(m^2\sum s_j^2\le\|\log|T^m|\|_2^2\). This proves the radial rate, without treating any high power as a product of commuting exact observables.

## 3. Quantitative nonzero-time traces and angular resolution

For the fixed real Anosov torus map \(g\) there is a uniform near-return estimate
\[
 {\rm vol}\{x:{\rm dist}(g^k x,x)<\delta\}\le C e^{Ck}\delta^2,\qquad k\ge1,\quad 0<\delta<\delta_0.                                    \tag{4}
\]
Here is a direct proof. Near a return compare the uniformly transverse unit stable/unstable bases at \(x\) and \(g^kx\), choosing local signs close when the two points are close; their change-of-basis matrix \(E\) is within \(1/10\) of identity by uniform continuity of the invariant line fields. In these bases \(Dg^k\) is diagonal \((a_s,a_u)\), \(|a_s|\le C\lambda^{-k}, |a_u|\ge c\lambda^k\). For large \(k\) the difference \({\rm diag}(a_s,a_u)-E\) has determinant of modulus at least \(c|a_u|\), and norm \(O(|a_u|)\), hence its inverse is uniformly bounded. This proves a uniform lower singular bound on \(Dg^k-I\) at near returns; for the finitely many smaller \(k\) use compactness, the finite fixed sets and nondegeneracy at exact returns. For the map \(x\mapsto g^k x-x\) on the flat torus, its first and second derivative norms are \(O(e^{Ck})\). Partition into squares of side \(c e^{-C'k}\): on every square meeting the near-return set the derivative stays within half that lower singular bound of its value at one such point. On a consistent lift the map is uniformly inverse-Lipschitz on the square, by integration of its derivative relative to that one invertible matrix. Its image has diameter less than a fixed quarter period by the same choice of side, so it meets only \(O(1)\) lifts of a small origin disk. The preimage area per square is \(O(\delta^2)\); counting at most \(Ce^{C''k}\) squares proves (4).

Take \(k\ge1\) and consider the difference \(\operatorname{Tr}[(T^{-*})^k-T^k]\). Expand \((I-B)Q\) and \((I+(I-B)^{-1}B)Q\); the empty words cancel, and there are at most \(2^{k+1}\) other terms. Each has between 1 and \(k\) multipliers of either \(b\) or \(b/(1-b)\) and powers with total time \(k\). Replacing a physical power by its classical pullback at a neighboring multiplier costs at most \(Ce^{Ck}R^2\epsilon\) in trace norm: factor its Schwartz multiplier \(v=(v/h)h\) for \(h(\zeta)=(1+|\zeta|^2)^{-3}\), apply (2) to \(v/h\), and use \(\|V_R(h)\|_2=O(R)\); extend/cut the finite cell as in §1. The other factors have uniformly bounded norm per factor, giving at most an exponential in \(k\) overall. Constants for the exponentially accurate true Gram mark can also be absorbed for the clocks below.

After moving all classical pulls to the right, each localized multiplier at date \(0\le j<k\) has kernel bounded by \(Ce^{Ck} R^2(1+R\,{\rm dist}(x,y))^{-5}\), by the exact periodic kernel and bi-Lipschitz bounds. Convolution of two such normalized algebraic tails obeys the same bound up to a fixed factor: split at the edge exceeding half the direct distance, keep the full power on it, and integrate the other edge. Hence the entire product kernel has magnitude at most \(e^{C k^2} R^2(1+R\,{\rm dist}(x,y))^{-5}\). In its trace the endpoints are \(x,g^{-k}x\). Apply (4) (also valid for the inverse, or simply change variables) at \(\delta=R^{-1/2}\); on the complement use the tail power. Absorbing the number of words proves
\[
 R^{-2}|\operatorname{Tr}[(T^{-*})^k-T^k]|\le C e^{C k^2}\epsilon.    \tag{5}
\]
This deliberately allows quadratic exponential-in-\(k\) constants; no hidden fixed-\(k\) compactness step is used quantitatively.

The exact reciprocal-adjoint identity (10) of b74c239b and \(0\le s_j\le a\) give, with \(\mu=R^{-2}\sum s_j\delta_{\theta_j}\),
\[
 |\widehat\mu(k)|\le C e^{C k^2}\epsilon+C e^{C k}/L,\qquad k\ge1,   \tag{6}
\]
since \(|e^{ks}-e^{-ks}-2ks|\le C k^2 e^{Ck}s^2\) and §2 controls the normalized square sum. For \(1\le k\le H=\lfloor c\log L\rfloor\) all these quantities are \(O(L^{-1/2})\) if \(c\) is small. The determinant plus the Schwartz mesh sum gives \(\mu(\mathbb T)=c_b+O(\epsilon)\).

For completeness, positivity and (6) first bound the convolution of \(\mu\) with the Fejér kernel of order \(H\) uniformly; its central lower bound gives \(\mu(I)\le C(|I|+H^{-1})\) by covering. Let \(J_H\) be the integral-normalized square of the Fejér kernel of order \(\lfloor H/2\rfloor\); it is a positive trigonometric polynomial of degree at most \(H\), and \(\int |t|J_H(t)\,dt=O(1/H)\) by its pointwise bound \(C H/(1+(H|t|)^4)\) on centered circle angles. The symmetric difference between \(I\) and its translate by \(t\) is contained in two endpoint arcs of length \(O(|t|)\). The preceding local mass bound therefore gives \(|\mu(I)-(\mu*J_H)(I)|=O(H^{-1})\) uniformly, including endpoints with atoms. For the smooth convolution integrate its nonzero Fourier sum on \(I\): the error from the uniform measure is \(O(\sum_{k\le H}|\widehat\mu(k)|/k)=O(L^{-1/2}\log(2H))\). This yields (1); no quantitative angular claim beyond \(H_*\) follows from this argument.

For centering, write \(T_c=(1+\alpha_N)\widetilde T,\ \widetilde T=(I-B/(1+\alpha_N))Q\), with \(\alpha_N=O((R/N)^2)=O(\epsilon)\). The functions \(b/(1+\alpha_N)\), their \(1-\)log and inverse-minus-one stay uniformly bounded in all the fixed Schwartz seminorms above; their integrals differ by \(O(\alpha_N)\) from the unscaled ones. The normalized depth-square cost of the additive radial shift \(\log(1+\alpha_N)\) is \(O((N^2/R^2)\alpha_N^2)=O(\epsilon)\). To subtract the angular shift, let \(\nu=N^{-2}\sum\delta_{\tilde\theta_j}\) be the *ordinary* angle law of \(\widetilde T\). Up to the preceding \(H\), \( |\widehat\nu(k)|\le C k(R/N)^2+Ce^{Ck}/N^2\): telescope \(\widetilde T^k-Q^k\) in trace norm with \(\operatorname{Tr}B=O(R^2)\), remove each radial factor at cost \(k\sum\tilde s_j=O(kR^2)\), and use the genuine short native trace bound of TRACE2218. It applies since \(H=O(\log\log R)\ll\log N\). The same Fejér/Jackson argument gives \(\sup_I|\nu(I)-|I|/(2\pi)|=O(H^{-1})\). Finally \((N^2/R^2)\log(1+\alpha_N)=\int b+O(\epsilon)\) by the mesh sum, and \(\mu_c=\widetilde\mu-(N^2/R^2)\log(1+\alpha_N)\nu\). This proves the centered result, preserving the possibility of negative depths. The Bell line reduces throughout (diagonality and unital conjugation); deleting this one line leaves the rates unchanged. For exact Gram, \(\sum_d q_N(d)=N\) by the tight frame, so (3) of b74c239b gives \(\sum b_N=N\) and \(\alpha_N=1/N\).

**Dependencies and limitations.** Direct native cubic HS estimate of TRACE2484 §1 / TRACE2218 and intrinsic hyperbolicity, together with the original exact physical Gram normalization and reciprocal-adjoint setup b74c239b. No Jensen extrapolation to a signed trace and no long-time undamped Egorov beyond its logarithmic corridor. For \(R\) comparable with or larger than \(N^{2/3}\) the above error budget does not vanish; this result does not assert a reciprocal multiword method there. The second exponent in (1) is genuinely doubly logarithmic at \(R=\sqrt N\).

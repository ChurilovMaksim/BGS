# All-prefix Schur-Cauchy comparison and strict classical matched symbol gap

**Stable claim:** BGS-TRACE-1228

**Independently audited scoped theorem.** Use the actual classical Gaussian monodromies of the literal fixed analytic map, exact matched pressure factorization at \(h=0\), and independently audited flat-trace rigidity
\[
 A_m:=\sum_{F^m y=y}|\det(I-DF_y^m)|^{-1},\qquad
 \sum_{m\ge1}m|A_m-1|<3\cdot10^{-45}.
 \tag{1}
\]
The latter was proved in §§5–6 of the matched Toeplitz prefix Gram note by nuclear perturbation of the weighted anisotropic Fourier transfer at \(\tau=10^{-80}\). This is a classical exact positive periodic sum, not a claim about complex native quantum traces. Its use here gives a new all-degree Loewner bound on the full classical matched prefix Gram, a strict global gap of its limiting symbol away from zero frequency, and in particular fixes a strictly positive sign of the boundary correction of the newly audited raw direct box. This does not evaluate the actual unmarked cross-interference.

## 1. Exact coefficientwise Schur-Cauchy dominance

For primitive orbit \(\gamma\) of period d, let \(X_\gamma\) be the phase-free classical Gaussian monodromy, with Fredholm traces \(\beta_{\gamma,k}=\operatorname{Tr}X_\gamma^k\). Its primitive positive source ratio is
\[
 \frac{\det(I-zT^d X_\gamma)}{\det(I-z X_\gamma)}
 =\exp\left(\sum_{k\ge1}\frac{z^k}{k}p_{\gamma,k}(T)\right),
 \quad p_{\gamma,k}(T)=(1-T^{dk})\beta_{\gamma,k}.
\]
Use the polynomial specialization of symmetric functions defined by these power sums. The degree-k one-row Schur polynomial \(s_{(k)}(p)\) is the complete symmetric function; the displayed exponential is exactly its generating series. The usual Schur-Cauchy identity, specialized to two sets of formal power sums, states
\[
 \sum_\lambda u^{|\lambda|}
      s_\lambda(p(T))\overline{s_\lambda(p(\overline{T'}))}
 =\exp\left(\sum_{k\ge1}\frac{u^k}{k}
            p_k(T)\overline{p_k(\overline{T'})}\right).
\]
Here the bar on the second expression means conjugating coefficients, not the formal variable. The identity holds as a formal nonnegative-degree series because in each degree it is a finite polynomial identity in the power sums (equivalently specialize from sufficiently many variables). In this application \(u=x^d\).

The exact local matched factor \(G_\gamma(x,T,T')\) retains only one-row partitions and the empty partition. Thus the full Cauchy factor \(C_\gamma\) dominates it **coefficientwise in Gram order**: each x-degree coefficient of \(C_\gamma-G_\gamma\) is a sum of PSD polynomial kernels \(f(T)\overline f(T')\) from omitted partitions; no positivity of individual coefficients in T is asserted. Products preserve this degreewise PSD order, since the coefficient matrix of a product of PSD polynomial kernels is again Gram of their polynomial products, and coefficient extraction in x is finite summation. Since at each total degree only finitely many primitive factors occur, the full primitive product satisfies \(C_A-Z_{\rm match,0}\) degreewise PSD, with
\[
 C_A=\prod_\gamma C_\gamma
 =\exp\left(\sum_{m\ge1}\frac{x^m}{m}
             (1-T^m)(1-T'^m) A_m\right).                   \tag{2}
\]
To see the last equality, group the repetition \(m=dk\). Its coefficient is \(\sum_{d|m}d\sum_{\gamma:d}|\beta_{\gamma,m/d}|^2=A_m\) exactly: the classical Gaussian trace of the repeated orbit has squared modulus \(1/|\det(I-DF^m)|\), by the same GC classical flat-trace formula used in the earlier Toeplitz-symbol curvature proof, and each primitive represents d roots. No average over native actions is made.

All nonempty Schur specializations at \(T=1\) vanish (power sums all zero). Therefore every polynomial Gram vector in each positive x-degree of \(C_A-Z_{\rm match,0}\) is divisible by \(1-T\); division of the two-variable PSD kernel by \(d_s=(1-T)(1-T')\) preserves positivity, being the corresponding prefix polynomial Gram. If
\[
 J_{p,0}=[x^p](Z_{\rm match,0}-1)/d_s,\quad
 J^{\rm env}_p=[x^p](C_A-1)/d_s,
\]
on the usual p prefix indices, then
\[
                     0\preceq J_{p,0}\preceq J^{\rm env}_p
 \quad \text{for every }p\ge1.                             \tag{3}
\]
All specialized Schur polynomials of degree k have T-degree at most dk, so the same finite prefix support applies.

## 2. Uniform operator bound near identity for the entire native classical Gram

Factor (2) as \(C_A=R(x,T,T')e^Q\), where
\[
 R=\exp\sum_{m\ge1}\frac{x^m}{m}(1-T^m)(1-T'^m),\qquad
 Q=\sum_{m\ge1}\frac{A_m-1}{m}x^m(1-T^m)(1-T'^m).
\]
Use ordinary absolute coefficient \(\ell^1\) norm at radius 1. By (1),
\[
 \|Q\|_{\ell^1}\le4\sum_m |A_m-1|/m<1.2\cdot10^{-44},
 \quad
 \|Q/d_s\|_{\ell^1}\le\sum_m m|A_m-1|<3\cdot10^{-45}.
\]
The second follows from the finite geometric polynomials \(D_m(T)=\sum_{j<m}T^j\) in both sources. Hence
\[
 \|e^Q-1\|_1\le\|Q\|_1 e^{\|Q\|_1},\qquad
 \|(e^Q-1)/d_s\|_1\le\|Q/d_s\|_1 e^{\|Q\|_1}.
\]
Exact identity
\[
 (C_A-1)/d_s=J_R+J_R(e^Q-1)+(e^Q-1)/d_s,\quad
 J_R=x/[(1-x)(1-x TT')]
\]
has degree-p matrix \(I_p\) in its first term. Every monomial shift of \(J_R\) has operator norm at most 1 on the relevant prefix coordinates; a matrix coefficient sum is bounded in operator norm by its coefficient \(\ell^1\) norm. Thus (3) yields
\[
 \boxed{\ 0\preceq J_{p,0}\preceq (1+2\cdot10^{-44})I_p
      \quad\text{for EVERY }p\ge1.\ }                      \tag{4}
\]
At the bare classical map \(A_m=1\) exactly, this sharp upper comparison is \(J_{p,0}\preceq I_p\). For the actual quantum matched Gram \(J_{p,h}\), the independent uniform quantum-classical operator convergence for every \(p\le BN\) gives the same upper bound with \(O_B(N^{-\delta'})\) added, for each fixed B. This is an actual matched structural estimate, not a bound on the actual coherent rank-one vector \(A_p\) or a perturbative physical long-clock result.

## 3. Strict global maximum of the limiting native matched symbol

Fix \(|t|=1\) and \(0<x<1\). For the classical local matched factor at conjugate sources, the Cauchy identity becomes
\[
 G_\gamma(x,t,\bar t)=\sum_{k\ge0} x^{dk}
           |s_{(k)}(p_\gamma(t))|^2
 \le C_\gamma(x,t,\bar t)=e^{S_\gamma},
 \quad S_\gamma=\sum_{k\ge1} x^{dk}|p_{\gamma,k}(t)|^2/k.
\]
These sums converge absolutely at fixed x by the Gaussian trace bounds; the positive sum over all partitions equals the exponential by Cauchy and monotone degree limits. The product of upper bounds converges for x<1 by (1),(2), so the inequalities can be summed in logarithms. At a single period-one actual fixed point \(\gamma_*\) the omitted partition (1,1) gives explicitly
\[
 e^{S_{\gamma_*}}-G_{\gamma_*}
 \ge x^2|s_{(1,1)}(p)|^2,\qquad
 s_{(1,1)}=\tfrac12(p_1^2-p_2)
 =\tfrac12(1-t)[(1-t)\beta_1^2-(1+t)\beta_2].
\]
The actual phase-free fixed-point classical monodromy is trace-norm within \(10^{-12}\) of the bare Gaussian \(X_G=\sqrt q K_G\), \(q=3-2\sqrt2\), by the audited GC estimate (indeed classical distance \(<10^{-60}\) times \(\sqrt q\) suffices). Its operator and trace norms are \(\le.42,\le.51\) as in the half-clock seam proof. The bare traces are \(\beta_{1,G}=1/2\), \(\beta_{2,G}=1/(4\sqrt2)\). For unit t the numbers \(1-t\) and \(1+t\) are orthogonal as real plane vectors. Hence
\[
 |(1-t)\beta_{1,G}^2-(1+t)\beta_{2,G}|^2
 =\tfrac1{16}|1-t|^2+\tfrac1{32}|1+t|^2\ge\tfrac18.
\]
Telescoping trace powers gives \(|\beta_1-\beta_{1,G}|\le10^{-12}\), \(|\beta_2-\beta_{2,G}|\le.84\cdot10^{-12}\), so the actual bracket has modulus \(>.35\) uniformly t. In particular \(|s_{(1,1)}(p)|^2>.03|1-t|^2\) for \(t\ne1\), and the non-strict lower bound holds everywhere. Also
\[
 S_{\gamma_*}\le 4(.51)^2\sum_{k\ge1}(.42)^{2k-2}/k
 \le 4(.51)^2/(1-.42^2)<1.27<\log4.
\]
Since \(G_{\gamma_*}\ge1\) and \(\log(1-y)\le-y\) for \(0\le y<1\),
\[
 \log G_{\gamma_*}\le S_{\gamma_*}
                     -.0075\,x^2|1-t|^2 .                  \tag{5}
\]
The other primitive factors obey ordinary Cauchy upper bound. Subtract the real universal \(\log R(x,t,\bar t)\) in the logarithm of the classical pressure-normalized light factor \(\widetilde L_0=Z_{\rm match,0}/R\) (pressure a_0=1). By (2),(5), for every x in this interval,
\[
 \log\widetilde L_0(x,t,\bar t)
 \le\sum_{m\ge1}\frac{x^m}{m}|1-t^m|^2(A_m-1)
                   -.0075x^2|1-t|^2
 \le [3\cdot10^{-45}-.0075x^2]|1-t|^2 .
\]
The last inequality uses \(|1-t^m|\le m|1-t|\) and (1). The light function is positive and uniformly analytic up to x=1 (already audited scalar-pressure factorization); its positive lower bound follows from the earlier light-symbol proof. Pass to x↑1. With \(c=1/200=.005\) this proves the strict global estimate
\[
 \boxed{\quad 0<\ell_0(\theta)=\widetilde L_0(1,e^{i\theta},e^{-i\theta})
 \le e^{-c|1-e^{i\theta}|^2},\qquad \ell_0(0)=1. \quad}      \tag{6}
\]
Equality with 1 occurs only at \(\theta=0\pmod{2\pi}\). This is substantially stronger than the negative local curvature alone; it is robust at the actual nonlinear coupling through (1). No assertion that actual full coherent symbol is bounded this way.

## 4. Strict positive raw-box boundary correction and Dirichlet domination

Write the real positive light symbol \(\ell_0(\theta)=\sum_k b_{k,0} e^{ik\theta}\) with exponential Fourier summability and \(\sum b_{k,0}=1\). The fixed raw-box correction previously isolated satisfies
\[
 C_0=\tfrac12\sum_k |k|b_{k,0}
 =\frac{1}{4\pi}\int_{-\pi}^{\pi}
   \frac{1-(\ell_0(\theta)+\ell_0(-\theta))/2}{1-\cos\theta}\,d\theta.
\]
The integral identity follows termwise using the even part and
\((1-\cos k\theta)/(1-\cos\theta)=|\sum_{j=0}^{|k|-1}e^{ij\theta}|^2\)
for \(k\ne0\). Exponential coefficient decay justifies termwise integration; the even numerator vanishes quadratically at zero. By (6), for \(0\le u=|1-e^{i\theta}|^2\le4\),
\(1-\ell_0(\pm\theta)\ge1-e^{-cu}\ge (1-e^{-4c})u/4\) by concavity. Therefore
\[
 \boxed{C_0\ge(1-e^{-4c})/4>0.004.}                         \tag{7}
\]
Thus the matched high-clock raw-box correction relative to its exact scalar-pressure plateau is strictly negative: \(K_{\rm box,match}(m)=N e^{mP_h}-C_0+O(N^{-\delta'})\), uniform on the high bands of that theorem, with C0 now rigorously positive. This does not determine the sign relative to N without the pressure correction, nor any full unmarked sign.

Additionally the Toeplitz reference on p coordinates satisfies
\(I_p-T_p(\ell_0)\succeq c_D T_p(|1-e^{i\theta}|^2)\),
\(c_D=(1-e^{-4c})/4>0\), by integrating a squared trigonometric polynomial against (6). The right side is the ordinary discrete first-difference Dirichlet form with zero values immediately outside the p-index interval. This is a positive lower gap for rough prefix directions at the **matched Toeplitz reference**, not the complete unmatched rank-one direction, and should not be confused with a uniform spectral gap at low frequencies.

Independent audit requested, especially classical flat-trace identity and weighted sum (1) from the prior note, finite specialization PSD and prefix division, constants in (4)–(7). The Schur-Cauchy identity is classical; novelty here is its actual orbit-matched application, global gap and quantitative correction, not claiming the identity itself is new.

## 5. Uniform finite-prefix rough-mode gap, not merely a limiting Toeplitz law

The same omitted partition gives a quantitative Loewner deficit on all full classical prefix Gram matrices. It does not require discarding finite Toeplitz boundary perturbations. Fix the period-one primitive \(\gamma_*\) of §3 and write \(C_{\rm other}=\prod_{\gamma\ne\gamma_*}C_\gamma\). In (2) its flat-trace weights are
\[
 A_m^{\rm other}=A_m-|\beta_{\gamma_*,m}|^2>0,\qquad
 d_m=(1-A_m^{\rm other})_+
   \le |A_m-1|+(.51)^2(.42)^{2(m-1)} .
\]
By (1), \(d_m<.261\) uniformly m and
\[
 \sum_m m d_m<3\cdot10^{-45}+
                 \frac{.2601}{(1-.1764)^2}<.384 .
\]
Let \(b_m=-\log\min(1,A_m^{\rm other})\ge0\). Then \(e^{b_m}-1=d_m/(1-d_m)\) and
\[
 B_+:=\sum_m m(e^{b_m}-1)<.384/.739<.53 .
\]
Define \(C_+=R e^{Q_+}\), \(Q_+=\sum_m(e^{b_m}-1)x^m(1-T^m)(1-T'^m)/m\); let \(J_{p,+}=[x^p](C_+-1)/d_s\). Just as in §2, \(\|Q_+\|_1\le4B_+<2.12\), \(\|Q_+/d_s\|_1\le B_+<.53\). Consequently uniformly all p,
\[
 0\preceq J_{p,+},\qquad
 \|J_{p,+}\|_{\rm op}\le1+5B_+e^{4B_+}<30.
 \tag{8}
\]
The positivity is also immediate from the occupation expansion now used.

We claim \(J_{p,{\rm other}}=[x^p](C_{\rm other}-1)/d_s\succeq I_p/30\) for every p. To see the lower bound without any assumption about its boundary conditions, use the exact full occupation expansion of the universal exponential \(R\). For \(\mathbf k=(k_m)_{m\ge1}\) with \(\sum_m m k_m=p>0\), set
\[
 \psi_{\mathbf k}(T)=\frac{\prod_m(1-T^m)^{k_m}}{1-T},
 \quad c_{\mathbf k}=\prod_m \frac1{m^{k_m} k_m!}.
\]
Thus the p-dimensional prefix coefficient vectors satisfy
\[
 I_p=[x^p](R-1)/d_s
      =\sum_{\mathbf k:\,\sum m k_m=p}
                 c_{\mathbf k}\psi_{\mathbf k}\psi_{\mathbf k}^*.
\]
For any unit vector v, \(w_{\mathbf k}=c_{\mathbf k}|\langle v,\psi_{\mathbf k}\rangle|^2\) is a probability distribution on these finite occupations. The two modified exponential kernels give exact pairings: \(v^*J_{p,{\rm other}}v=\sum w_{\mathbf k}\prod_m(A_m^{\rm other})^{k_m}\), \(v^*J_{p,+}v=\sum w_{\mathbf k}e^{\sum_m b_m k_m}\). The first is at least \(\sum w_{\mathbf k}e^{-\sum b_m k_m}\). Cauchy–Schwarz for these two positive tilts and (8) now prove \(v^*J_{p,{\rm other}}v\ge(\sum w_{\mathbf k}e^{\sum b_m k_m})^{-1}>1/30\). This is a uniform all-p lower bound for the entire *positive Cauchy envelope with one primitive removed*, not the native actual matched Gram itself.

The coefficientwise PSD identity used in §1 can be refined exactly:
\[
 C_A-Z_{\rm match,0}
 =(C_{\gamma_*}-G_{\gamma_*})C_{\rm other}
    +G_{\gamma_*}(C_{\rm other}-Z_{{\rm match,other}})
 \succeq_{\rm coeff} x^2 s(T)\overline s(T') C_{\rm other},
\]
where \(s(T)=s_{(1,1)}(p_{\gamma_*}(T))\) is the degree-two polynomial of §3. All nonempty vectors vanish at the first and second source 1, so divide by \(d_s\) as before. At p≥3, the coefficient of \(C_{\rm other}\) of degree p−2 is \(d_s J_{p-2,{\rm other}}\). Let \(E_s:\mathbb C^{p-2}\to\mathbb C^p\) be ordinary polynomial multiplication by s in coefficient coordinates. The preceding positive inequality together with (4) and (8) implies
\[
 \boxed{\
 0\preceq J_{p,0}
 \preceq (1+2\cdot10^{-44})I_p-\tfrac1{30}E_sE_s^*,
 \quad p\ge3. \ }                                         \tag{9}
\]
This same bound plus an \(O_B(N^{-\delta'})I_p\) upper error transfers uniformly to actual quantum \(p\le BN\) via the independently audited operator-norm convergence, with the SAME classical E_s.

The rough-mode gap is explicit. For \(u\in\mathbb C^{p-2}\), Parseval gives
\[
 \|E_s u\|^2
 =\int |s(e^{i\theta})|^2|\sum_j u_j e^{ij\theta}|^2
                                 \frac{d\theta}{2\pi}
 \ge .03 \int |1-e^{i\theta}|^2|\sum_j u_j e^{ij\theta}|^2
                                 \frac{d\theta}{2\pi}
\]
by §3. Thus the p−2 nonzero eigenvalues of \(E_sE_s^*\) (equal to those of \(E_s^*E_s\)) in increasing order at least
\[
 .03\cdot4\sin^2\frac{\pi j}{2(p-1)},\qquad j=1,\dots,p-2 ,
\]
the elementary eigenvalues of the Dirichlet first-difference form on p−2 indices (diagonal 2, nearest neighbor −1, sine basis). The other two eigenvalues of \(E_sE_s^*\) are zero. Equivalently, ordering the eigenvalues of \(J_{p,0}\) *decreasingly*,
\[
 \lambda_1,\lambda_2\le1+2\cdot10^{-44},\qquad
 \lambda_{j+2}\le 1+2\cdot10^{-44}
              -.004\sin^2\!\frac{\pi j}{2(p-1)},\
                      j=1,\ldots,p-2 .
 \tag{10}
\]
This fixes a genuine finite-degree deficit for an extensive set of rough prefix directions, even at macroscopic p, independent of asymptotic Toeplitz trace-norm error. The two-dimensional filter kernel and low frequencies are not assigned a uniform gap; and the coherent actual rank-one direction remains uncontrolled. No inference on the full native BGS limit.

Independent audit requested for (8)–(10), especially the positive occupation normalization and two tilts yielding a full operator lower bound of the one-orbit-removed envelope, and the exact order of coefficientwise subtraction/division. This is an optional strengthening of (4),(6)–(7), not a separate long-clock solution.

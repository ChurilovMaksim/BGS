# Literal subcoherent Weyl annular escape by a deterministic symbol–Koopman bridge

**Claim:** `BGS-TRACE-1105`.

Let \(U_N=e^{iN\tau A_N}M_N\) be the actual fixed map (\(\tau=10^{-80}\), zero characteristic, \(N=41^n\)), with finite Fourier Hamiltonian \(g\) and actual area-preserving map \(F\) in the exact Egorov orientation. Let \(T_N=\operatorname{Ad}(U_N)\) act on normalized Hilbert--Schmidt space. Fix \(0<a<b<\infty\), \(\delta>0,\eta>0\) with \(\delta<2/3-\eta\). For all sufficiently large \(N\), uniformly for \(N^\delta\le R\le N^{2/3-\eta}\) and all \(Y\) with \(T_NY=Y\), \(\|Y\|_{2,N}=1\),
\[
 \sum_{aR\le |v|_\infty\le bR}|\mathrm{tr}_N(D_v^*Y)|^2
       \le \frac{C_{a,b,\delta,\eta,\tau}}{\log N}.
\tag{1}
\]
This covers subcoherent scales and overlaps the supercoherent annulus result. It does not exclude mass spread over \(\asymp\log N\) shells, and does not establish a scalar conclusion for the whole \(|v|=o(N)\) corridor.

## 1. Short literal Weyl transfer: Hilbert--Schmidt \(H^3\) remainder with controlled aliases

Let \(\Lambda_N\) be the full set of centered lattice representatives mod \(N\), \(J_N D_v=e_v\) be the unitary identification of the normalized-HS quantum space with the centered Fourier subspace of \(L^2(\mathbb T^2)\), and \(Q_N=J_NJ_N^*\) its Fourier projection. For any smooth symbol \(c\), the difference between \(\operatorname{Op}_N(c)\) and \(J_N^*Q_N c\) consists exactly of centered Weyl alias coefficients \(\sum_{\ell\ne0}\zeta_{v,\ell}\widehat c(v+N\ell)\), \(|\zeta|=1\). (The exact global product/Weyl covariance conventions may introduce these phases but do not change the estimate.) For every \(s>1\), Cauchy--Schwarz over \(\ell\) and then disjoint residue classes gives
\[
  \|\operatorname{Op}_N(c)-J_N^* Q_Nc\|_{2,N}
     \le C_sN^{-s}\|c\|_{H^s};
\tag{2}
\]
indeed \(\sum_{\ell\ne0}|v+N\ell|^{-2s}\le C_sN^{-2s}\) uniformly in centered \(v\).

The exact Moyal generator for the finite Fourier Hamiltonian differs from the matched classical generator by the quantization of a smooth remainder \(r_N(c)\). For each \(s\ge0\),
\[
 \|r_N(c)\|_{H^s}\le C_s N^{-2}\|c\|_{H^{s+3}}.
\tag{3}
\]
To see this directly, each finitely many Hamiltonian modes \(q\) shifts Fourier index \(k\mapsto k+q\) and multiplies by a constant times \(N\sin(\pi\sigma(q,k)/N)-\pi\sigma(q,k)\). The latter is \(O_q(N^{-2}|k|^3)\) by the global sine Taylor bound. The shift is bounded in the \(H^s\) weight since \(q\) is fixed. Add the terms in weighted \(\ell^2\), without passing to Fourier \(\ell^1\) for \(c\). Formula (2) with \(s=2\) now gives
\[
 \|\operatorname{Op}_N(r_N(c))\|_{2,N}
     \le C N^{-2}\|c\|_{H^3}+C N^{-4}\|c\|_{H^5}.
\tag{4}
\]
This keeps the crucial \(H^3\) in the unaliased main part.

Let \(\mathcal K c=c\circ F\), in the matching orientation (the inverse, if needed, has all the same properties). For any integer \(r\ge0\), Duhamel over the fixed kick time, exact cat Weyl covariance, and telescoping under unitary \(T_N\) yield
\[
 \|T_N^r\operatorname{Op}_N(c)-\operatorname{Op}_N(\mathcal K^r c)\|_{2,N}
 \le C e^{Cr}(N^{-2}\|c\|_{H^3}+N^{-4}\|c\|_{H^5}).
\tag{5}
\]
In each intermediate step, pullback on \(H^s\) costs \(C_s e^{C_s r}\) for the finitely many indices \(s=2,3,5\), by the chain rule, smoothness and area preservation. This justifies telescoping (4) and absorbs the number of terms in \(e^{Cr}\). Reapply the alias estimate (2) after the full classical pullback. For inputs supported on \(|k|\le C_0 R<N/2\), \(\operatorname{Op}_N(c)=J_N^*c\) exactly and
\[
 \|J_NT_N^rJ_N^*c-Q_N\mathcal K^r c\|_{L^2}
 \le C e^{Cr}(N^{-2}R^3+N^{-4}R^5+N^{-2}R^2)\|c\|_2.
\tag{6}
\]
For \(R\le N^{2/3-\eta}\), \(0\le r\le H=\lfloor c_{\delta,\eta,\tau}\log N\rfloor\) with \(c_{\delta,\eta,\tau}>0\) small, the right side is \(O(N^{-\kappa})\|c\|_2\) for some \(\kappa>0\). There is **no claim** this comparison applies to arbitrary high-frequency input.

## 2. Classical cotangent no-wrap shell estimate

Choose \(p\in C_c^\infty(\mathbb R^2)\), \(0\le p\le1\), that is 1 on the required annulus \(a\le|\xi|_\infty\le b\), and vanishes on an inner fixed ball and outside a fixed large ball. Let \(S_R=p(D/R)\) on \(L^2(\mathbb T^2)\), defined precisely by eigenvalues \(p(k/R)\) on \(e_k=e^{2\pi i k\cdot x}\).

For \(G=F^r\) set \(b_r(x,\xi)=p((DG_x)^{-T}\xi)\). The kernel identity and estimates below give
\[
 \|\mathcal K^r S_R\mathcal K^{-r}
                -\operatorname{Op}^{w}_{1/R}(b_r)\|_{L^2\to L^2}
            \le C R^{-1}e^{Cr}
\tag{7}
\]
uniformly for \(0\le r\le c_0\log R\) with \(c_0\) sufficiently small. The notation \(\operatorname{Op}^{w}_{1/R}\) uses phase \(2\pi R(x-y)\cdot\xi\).

To verify (7), Poisson summation writes the exact conjugated kernel as
\[
 R^2\sum_{n\in\mathbb Z^2}\check p(R(Gx-Gy+n)).
\]
There is no Jacobian since \(G\) preserves area. The Weyl kernel on the torus is the Euclidean Weyl kernel periodized in \(y\). With \(u=x-y\) using a fixed centered lift, its \(n\)-term takes the form \(R^2\check p(R DG_{x-(u+n)/2}(u+n))\), since the momentum substitution \(\xi=(DG)^T\varsigma\) has determinant 1. This formula applies after choosing any lift of \(y\); changes merely relabel \(n\). Derivatives, inverse derivatives and \(D^2G\) are bounded by \(C e^{Cr}\). For \(|u|\le\rho_r=c_1 e^{-C_1r}\) with \(C_1\) large, both kernels use consistent local lifts in the \(n=0\) terms, and
\[
 |Gx-Gy-DG_{x-u/2}u|\le C e^{Cr}|u|^2,\qquad
 |DG_{x-u/2}u+t(Gx-Gy-DG_{x-u/2}u)|\ge c e^{-Cr}|u|\quad(0\le t\le1).
\]
The lower bound follows from the minimum singular value of the derivative and the Taylor error after choosing \(\rho_r\). Mean value and Schwartz decay bound the local kernel difference by
\[
 C_M R^3 e^{Cr}|u|^2(1+c R e^{-Cr}|u|)^{-M}
\]
plus \(O_M(R^{2-M}e^{C_Mr})\) for \(n\ne0\). Integrating in \(u\) gives \(O(R^{-1}e^{Cr})\) after taking \(M>4\). For \(|u|>\rho_r\), the exact kernel has that same integrated bound by Schwartz decay and the torus lower bound \(d(Gx,Gy)\ge C^{-1}e^{-Cr}d(x,y)\) from global inverse Lipschitz. For the Weyl kernel use \(|DG_z(u+n)|\ge c e^{-Cr}|u+n|\) for all \(z,n\); summing the lattice tails gives \(O(R^{2-M}e^{C_Mr})\) away from the \(\rho_r\) neighborhood. Choose \(M\ge5\); these arguments are uniform with either variable fixed. Schur's test proves (7).

The cotangent evolution is \((x,\xi)\mapsto(F(x),(DF_x)^{-T}\xi)\). At the literal pin, the covector matrix is uniformly as close as desired here to the fixed hyperbolic matrix \(S^{-T}\) in its bare stable/unstable eigenbasis (or \(S^T\) for the reversed orientation). Its two eigenvalues have magnitude \(>5\), respectively \(<1/5\). For the constant cones defined by \(|u|\ge|s|\) and \(|s|>|u|\), the first cone is strictly forward invariant with expansion by at least 2 in \(|u|\); the second is backwards invariant with expansion by at least 2 in \(|s|\). This follows by coordinatewise bounds on the small perturbation and its inverse. Crucially, cotangent space has **no wrapping or need to start a new local run**. Every vector's orbit is a stable-dominated block followed by an unstable-dominated block, one or both possibly empty; each block visits a fixed nonzero shell only \(O_{a,b}(1)\) times because the dominant coordinate changes by factor at least 2 in its expanding direction. Thus, pointwise on the full cotangent bundle,
\[
 0\le \overline b_H(x,\xi):=H^{-1}\sum_{r=0}^{H-1}b_r(x,\xi)\le C_{a,b}/H .
\tag{8}
\]

All \(C^m\) seminorms of \(b_r\), for each fixed \(m\), are \(O_m(e^{C_mr})\): use derivatives of \(F^r\), inverse derivative, and that on the support of any derivative where \(p\) is evaluated \(|\xi|\le C e^{Cr}\). This also holds for \(\bar b_H\). Sharp Gårding applied to \(C/H-\bar b_H\) gives
\[
 \left\|H^{-1}\sum_{r=0}^{H-1}\mathcal K^r S_R\mathcal K^{-r}\right\|
 \le C/H+C R^{-1}e^{CH}.
\tag{9}
\]
The averaged operator on the left is positive exactly, so only its upper quadratic bound is needed. The Gårding estimate with its finite derivative seminorm dependence is the usual Euclidean one, e.g. Dyatlov–Jézéquel, [*Semiclassical Measures for Higher-Dimensional Quantum Cat Maps*](https://link.springer.com/article/10.1007/s00023-023-01309-x), §2.1 near (2.7). To see it on this \(L^2(\mathbb T^2)\) without assuming a finite torus characteristic: periodize the kernel of the nonconstant, \(x\)-periodic symbol and test the Euclidean inequality on \(M^{-1}\chi(x/M)u(x)\) with \(u\) periodic smooth. For fixed \(R,H\), the kernel of the nonconstant piece decays faster than any power of \(|x-y|\), since the symbol is compact in \(\xi\) with bounded derivatives, and the constant is the identity. Dominated convergence and periodic averaging give its torus quadratic form times \(\|\chi\|_2^2\) as \(M\to\infty\), with the same error constant. More explicitly write \(z=x-y\); replacing \(\chi((x-z)/M)\) by \(\chi(x/M)\) has expectation error \(O_{R,H}(M^{-1})\) using the finite first kernel moment. This proves the claimed transfer. Taking \(H=c\log N\) small depending on \(\delta>0\) makes the second term in (9) polynomially small for \(R\ge N^\delta\).

## 3. Transfer of the entire averaged multiplier, not just fixed matrix entries

Let \(P_c\) be Fourier projection onto a fixed-width band \(|k|\le C_0R\) containing the support of \(S_R\); then \(S_R=P_c S_R P_c\) and its inverse image \(S_{N,R}=J_N^*S_RJ_N\) is the corresponding exact quantum Weyl multiplier. As operators on \(L^2\) put \(B_r=J_N T_N^rJ_N^*P_c\) and \(C_r=Q_N\mathcal K^r P_c\). These have norms at most 1; (6) gives \(\|B_r-C_r\|\le C N^{-\kappa}\). The factorization
\[
 J_N T_N^r S_{N,R}T_N^{-r}J_N^*=B_r S_R B_r^*,\qquad
 Q_N\mathcal K^r S_R\mathcal K^{-r}Q_N=C_r S_R C_r^*
\]
therefore bounds their operator norm difference by \(2 C N^{-\kappa}\). This handles the high-frequency right input by the adjoint, rather than incorrectly assuming (6) on a full large space. For invariant \(Y\), its expectation of \(S_{N,R}\) equals the expectation of the conjugate at every \(r\), so use their average, the factorization, and (9). The \(p=1\) shell gives (1).

## 4. Consequence across all fixed polynomial exponents, and limits
Combining with the supercoherent fixed-\(\eta\) annulus corridor above \(R=N^{1/2+\eta}\) (in the annular escape note) gives \(O(1/\log N)\) per fixed-factor shell, uniformly throughout every interval of polynomial scales \(N^{\alpha_1}\le R\le N^{\alpha_2}\) with \(0<\alpha_1\le\alpha_2<1\). For example take \(\eta=1/24\) in (1), giving upper \(N^{5/8}\), and \(\eta=1/16\) in the supercoherent theorem, giving lower \(N^{9/16}\), so there is a genuine overlap. Cover a fixed scaled log-radius interval by geometrically spaced shells. For trace-zero invariant states, all weak limits of the Weyl probability law of \(\log(1+|v|_\infty)/\log N\) are locally absolutely continuous on \((0,1)\), with bounded density on compact subintervals: any interval there carries at most \(C(\text{length}+1/\log N)\). The native low-band bound further excludes an atom at zero by letting its exponent tend to zero. A possible atom at 1 remains compatible even with all physical chord radii \(d=|v|/N\to0\) subpolynomially; a continuous distribution over \((0,1)\) is also unexcluded. No pinned trace or full BGS result is being asserted.

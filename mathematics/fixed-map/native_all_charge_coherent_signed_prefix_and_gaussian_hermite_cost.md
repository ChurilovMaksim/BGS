# A single phase-sensitive short pulse for all tensor bidegrees: sharp Hermite rather than radial cost

Let \(\mu_N\) be the actual open, or eligible exactly closed, chronological \(K=41\) high-mark/adjacent-bit pulse of length \(\ell=\lceil C_*\log^2(2N)\rceil\), \(N=41^n\). Use the genuine **marked** product \(Y\), retaining its full scalar phase. More generally the only mathematical assumption on the unitary law is that for every fixed \(a,b\ge0\), \(a+b>0\),
\[
 \|\mathbb E_\mu[Y^{\otimes a}\otimes\bar Y^{\otimes b}]
                         -\Pi_{a,b}\|_{\rm op}=O_{a,b}(N^{-\infty}), \tag{1}
\]
where \(\Pi\) is the corresponding Haar matrix moment. In particular this assumes accurate **unequal** degrees, not merely projective design data. For each fixed \(d\ge1\) seek one real signed weight \(w(Y)\) reproducing *every* matrix coefficient simultaneously for all bidegrees of total degree at most \(d\):
\[
 \mathbb E w=1,\qquad
 \mathbb E[w(Y) Y^{\otimes a}\otimes\bar Y^{\otimes b}]
                  =V^{\otimes a}\otimes\bar V^{\otimes b}
               \quad(1\le a+b\le d).                                 \tag{2}
\]
The target \(V\in U(N)\) is arbitrary, not just a scalar or a projective equivalence class. In particular \(EwY=V\) preserves the actual complex one-body amplitude. For \(V=U_N^\ell\) the **same short physical prefix**, with exactly this one weighting, can replace up to \(d\) occurrences of \(U_N^\ell\) or its adjoint in *any* deterministic tails, at any family of long clocks, with the original expectation exactly recovered. This includes the mixed-charge products of Fourier traces in the factorial criteria, not only \(s\) outgoing and \(s\) incoming prefix slots.

Let \(1<p\le\infty\) be fixed and \(r=p/(p-1)\) (\(r=1\) at infinity). Let \(G\) be standard circular complex Gaussian with \(\mathbb E|G|^2=1\) and put \(X=\Re G\), of real density \(e^{-x^2}/\sqrt\pi\). For real monic degree-\(d\) polynomials define
\[
 m_{d,r}^{\mathbb R}
      =\min_{P}\|P(X)\|_r,\qquad P_{d,r}=\mathop{\rm argmin}_{P}\|P(X)\|_r.
\]
At all sufficiently large finite \(N\) the constraints (2) are exactly solvable. Uniformly in the target,
\[
 \boxed{\quad\min_{w\ {\rm real},\ (2)}\|w\|_p
               =(1/m_{d,r}^{\mathbb R}+o(1))N^d.\quad}              \tag{3}
\]
Writing \(x_V(Y)=\Re\operatorname{Tr}(V^*Y)\) and
\[
 g(x)=\operatorname{sgn}(P_{d,r}(x))
        |P_{d,r}(x)|^{r-1}/(m_{d,r}^{\mathbb R})^r,
\]
there is an *exact* feasible density \(w=N^d g(x_V(Y))+b(Y)\) with \(\|b\|_\infty=o(N^d)\). Thus even the leading waveform uses only a phase-sensitive scalar trace of the short prefix against the short target. At \(V=U^\ell\) it contains no Heisenberg-time \(U^m\) or \(\operatorname{Tr}U^m\). All asymptotically \(L^p\)-minimizing real weights differ from \(N^dg(x_V(Y))\) by \(o(N^d)\) in \(L^p\) for \(p<\infty\), and in every fixed finite \(L^t\) for \(p=\infty\).

**Examples.** For \(p=2\), the optimal cost is \((\sqrt{2^d/d!}+o(1))N^d\): the monic orthogonal polynomial is \(2^{-d}H_d\) for the physicists' Hermite polynomial. For \(d=1,p=\infty\), the real median is zero, \(m_{1,1}^{\mathbb R}=\mathbb E|X|=1/\sqrt\pi\); a single signed weight reconstructs the true complex matrix \(V\) itself with best cap \((\sqrt\pi+o(1))N\). At \(d=2s\), the full \(L^2\) constant is larger than the purely balanced \(s\)-copy constant by \(2^s s!/\sqrt{(2s)!}\). Thus the extra phase-sensitive tests change the optimal cost, not just the language of the constraints.

## 1. Scalar lower bound and finite-dimensional conditioning

The monic minimum exists by equivalence of norms on a fixed polynomial space and coercivity. For \(r>1\) it is unique by strict convexity. At \(r=1\) differentiation along polynomials of degree below \(d\) is valid because the Gaussian law has no mass at the finitely many roots. The same differentiation, or the usual \(L^r\) first-order condition, gives in all cases
\[
 \mathbb E[g(X)X^j]=0\quad(j<d),\qquad \mathbb E[g(X)X^d]=1,\qquad
             \|g(X)\|_p=1/m_{d,r}^{\mathbb R}.                       \tag{4}
\]
The final nonzero moment follows by pairing with \(P_{d,r}\). There are \(d\) distinct real sign-changing roots: otherwise multiply their linear factors with one sign to obtain a lower-degree test with strictly positive pairing. If \(r=1\), equality in the triangle inequality for two minimizing monic polynomials forces their signs to agree a.e., hence all \(d\) roots coincide and so do the polynomials. This justifies the unique waveform above.

The function \(P_{d,r}(x_V(Y))\) belongs to the real coefficient space \(\mathcal F_{\le d}\) of (2). All mixed moments of \(\operatorname{Tr}(V^*Y)\) agree asymptotically with those of a standard circular Gaussian, uniformly in \(V\): (1) costs only polynomial trace factors at every fixed order, and Haar has that limit with convergent moments. Thus every fixed moment of \(x_V\) converges to the corresponding \(X\) moment, with uniform integrability at larger powers and a determinate limit. Equations (2) and real Hölder give
\[
 \|w\|_p\,\|P_{d,r}(x_V(Y))\|_r
                \ge P_{d,r}(\Re\operatorname{Tr}(V^*V))
                =P_{d,r}(N)=N^d+O_d(N^{d-1}),
\]
proving the lower bound in (3).

We record the dimension-independent correction input and why it applies despite all central charges. Equip the real span \(\mathcal F_{\le d}\) of all real and imaginary parts of the indicated matrix coefficients with Haar \(L^2\). Choose its real orthonormal feature vector \(F(Y)\), including the constant. Its dimension is \(O_d(N^{2d})\); conjugate degrees are included, and by Schur orthogonality the complexified feature basis can be realized using \(\sqrt{d_\lambda}\) times ordinary unit-vector coefficients in one isometric copy of each participating irreducible. Thus all fixed products of these features and fixed polynomials in \(\Re\operatorname{Tr}(V^*Y)\) compare between \(\mu\) and Haar at superpolynomial accuracy by (1), even after polynomial matrix/vector dimension factors. In particular \(G_\mu=\mathbb E_\mu FF^T=I+O_d(N^{-\infty})\) in operator norm. The analysis map \(h\mapsto\mathbb E_\mu[hF]\) has \(L^2\to\ell^2\) norm \(\sqrt{\|G_\mu\|}\).

For completeness the heat/Gram correction argument for one fixed balanced channel applies to this *whole direct sum*. In the unnormalized Hilbert--Schmidt Lie metric, \(\sum_j X_j^*X_j=NI\) on each fundamental or conjugate leg for an orthonormal anti-Hermitian basis. On a representation with \(h\le d\) legs, Cauchy in the \(h\) insertions bounds its positive Casimir by \(h^2N\le d^2N\) in operator norm. Hence \(\mathcal F_{\le d}\) is contained in the Laplacian spectral subspace \(-\Delta\le d^2N\). [Meckes and Meckes, *Spectral measures of powers of random matrices*, Appendix, Theorem 15](https://arxiv.org/pdf/1210.2681#page=11) give Haar log-Sobolev with constant \(6/N\) in the Hilbert--Schmidt convention. The standard differentiation of \(\log\|\exp(t\Delta)u\|_{q(t)}\) using this inequality gives \(L^2\to L^4\) contraction at \(t=3\log(3)/N\) (choose \(q-1=\exp(Nt/3)\)); applying it to \(\exp(-t\Delta)f\) on this finite spectral subspace yields \(\|f\|_{4,H}\le C_d\|f\|_{2,H}\). No central-character condition is used by this estimate. Transferring the second/fourth moments to \(\mu\) as above, \(\|f\|_{1,\mu}\ge c_d\|f\|_{2,H}\) by interpolation. For every error vector \(e\) in feature coordinates, real Hahn--Banach on the coefficient subspace of \(L^1(\mu)\) now gives a scalar \(b(Y)\) such that
\[
                 \mathbb E_\mu[bF]=e,\qquad
                         \|b\|_\infty\le c_d^{-1}\|e\|_2.            \tag{5}
\]
This handles all polynomially many equations at once. The full fixed-\(d\) argument needs no moment determinacy for general high-degree polynomial chaos.

## 2. Why one real Gaussian controls every charge simultaneously

At \(V=I\) under Haar, conjugation-average any \(f\in\mathcal F_{\le d}\), producing a class function \(f_c\) with the same evaluation at \(I\) and pairing against \(g(\Re\operatorname{Tr}Y)\); its \(L^2\) norm does not grow. With \(T_j=\operatorname{Tr}Y^j\), the resulting class space has the fixed finite complex spanning list of distinct monomials
\[
  \prod_{j=1}^d T_j^{a_j}\bar T_j^{b_j},\qquad
                       \sum_j j(a_j+b_j)\le d.                      \tag{6}
\]
Indeed restrict to diagonal \(Y\): the averaged test is a symmetric Laurent polynomial of total absolute degree at most \(d\). Sum each eigenvalue Laurent monomial over distinct coordinate labels; inclusion--exclusion on equality partitions expresses the sum as products of power sums, with zero exponent giving \(N\) and no increase of total absolute degree. Conversely each term of (6) is a test of the indicated mixed degrees. The coefficients of every Haar-\(L^2\)-normalized class test in this list are bounded uniformly in \(N\) for fixed \(d\): the Gram matrix converges to the moment Gram for \(\sqrt j\) times independent standard complex Gaussians. The latter is positive definite, since all distinct polynomials in independent complex coordinates and their conjugates are linearly independent on a set with positive Lebesgue density. This uses the fixed joint Haar power-trace theorem, e.g. [Diaconis–Shahshahani, *On the eigenvalues of random matrices*, §2](https://doi.org/10.1017/S0021900200106989); the fixed-degree stable statement is enough.

At \(I\), all \(T_j=N\). Dividing evaluation by \(N^d\) kills every monomial of (6) except the entire top family
\[
                                T_1^a\bar T_1^b,\qquad a+b=d.
\]
Crucially they **all** have limiting evaluation one. Write \(G=X+iB\) for independent real Gaussians \(X,B\) of variance \(1/2\). Conditional on \(X=x\),
\[
 \mathbb E[(x+iB)^a(x-iB)^b\mid X=x]
\]
is an ordinary *monic* polynomial in \(x\) of degree \(a+b\): all terms using \(B\) have lower powers of \(x\). The coefficients are real by symmetry. Thus (4) makes the limiting pairing of \(g(\Re G)\) equal to one for *every* top monomial, not merely for a real linear combination of them. Every lower monomial gives zero: independence of the other power traces factors their moments, whether they vanish or not, and the remaining first trace has total degree \(<d\). Hence for fixed \(d\)
\[
 \sup_{\|f\|_{2,H}\le1}
 \left|\mathbb E_H[g(x_V(Y))f(Y)]-N^{-d}f(V)\right|\longrightarrow0.    \tag{7}
\]
Here the weighted moments converge using the joint Gaussian limit, fixed higher moment bounds and the finite discontinuity set for the sign. Uniformity over normalized \(f\) follows from the uniform coefficient bounds for the fixed class list, not from moment convergence of a growing family without control. Left Haar translation gives (7) for arbitrary \(V\) without changing the supremum.

## 3. Exactification, all near optimizers, and the native scalar phase

Approximate \(g(x)\), of fixed polynomial growth with at most finitely many discontinuities, by a **single fixed** real polynomial \(P(x)\) in Gaussian \(L^2\) to arbitrary accuracy. Polynomials are dense there: orthogonality makes all derivatives at zero of the Gaussian-weighted Laplace transform vanish, which is an entire function by Cauchy--Schwarz; uniqueness of Fourier transforms on the imaginary axis gives zero. The same \(L^2\) approximation transfers asymptotically to \(x_V(Y)\) under both \(\mu\) and Haar, by convergence in law, higher fixed moments and no Gaussian atoms at discontinuities. The analysis norm of §1 bounds the *whole Euclidean feature-vector error* of replacing \(g\) by \(P\) under each law. The features against this one fixed polynomial then compare by (1), uniformly after summing all coordinates. Letting \(N\to\infty\) first, then the approximation error to zero, gives
\[
      \|\mathbb E_\mu[g(x_V(Y))F(Y)]-\mathbb E_H[g(x_V(Y))F(Y)]\|_2=o(1).
\]
Using (7) the residual of \(N^dg(x_V(Y))\) in (2) is therefore \(o(N^d)\) in \(\ell^2\). Equation (5) corrects it **exactly** with essential supremum \(o(N^d)\). This proves the claimed existence and upper bound in (3). For any real near minimizer, (2) tested on \(P_{d,r}(x_V)\) asymptotically saturates real Hölder against that normalized polynomial. For \(p<\infty\) the midpoint of the normalized weight with the norming vector of the polynomial has \(L^p\) norm tending to one; uniform convexity of \(L^p\) yields convergence to that vector in \(L^p\). For \(p=\infty\), after division by the cap the sign defect weighted by \(|P_{d,1}(x_V)|\) tends to zero; outside any \(\delta\)-neighborhood in value of the roots this controls the sign directly. The limit has no atoms at these roots; boundedness then gives convergence in every finite \(L^t\). No growth of \(d,p\) with \(N\) is asserted.

For the \(p=2\) constant, Rodrigues' formula for Hermite polynomials at density \(e^{-x^2}/\sqrt\pi\) gives the monic orthogonal polynomial \(2^{-d}H_d(x)\) of squared norm \(2^{-d}d!\). The \(d=1\) median calculation uses \(\mathbb E|X|=1/\sqrt\pi\). Signs of actual coherent amplitudes, unlike the spectrum of a channel, change with global \(U(1)\) phase.

**A genuine necessity of the stronger design hypothesis.** If \(H\) is Haar and \(Y=e^{-i\arg\operatorname{Tr}H}H\) (phase arbitrary on the null zero-trace set), every balanced tensor moment of \(Y\) is *exactly* Haar, pathwise cancelling the scalar. But \(\operatorname{Tr}Y\) is always real and nonnegative; even an arbitrary real signed integrable \(w\) makes \(\operatorname{Tr}\mathbb E[wY]\) real, so (2) is impossible for a target with nonreal trace such as \(V=iI\). It would be invalid to invoke this phase-sensitive theorem after discarding a closed native scalar cocycle merely because its balanced moments are unchanged. Conversely the actual all-order design for the *marked* product includes the needed unequal degrees. A positive weight at \(V=U^\ell\) must already have \(Y=V\) almost surely in its weighted law by the scalar test \(\Re\operatorname{Tr}(V^*Y)\le N\) together with \(EwY=V\); the exact all-clock no-internal-mark result then gives the same unique literal zero path in the eligible zero-offset models. Nothing here evaluates the long deterministic signed covariance of the unmarked map.

## 4. A single prescribed nonzero charge has a different sharp radial weight

There is also a closed-form reduction when only one chosen bidegree \((u,v)\), \(u\ne v\), is required in addition to the mean-one condition (and its conjugate, automatic for real weights). Put \(a=|u-v|\), \(s=\min(u,v)\), \(h=u+v\), \(R=|G|^2\sim{\rm Exp}(1)\), and let \(\Theta=\arg G\) be uniform independently. Replace the denominator in (3) and exponent there by
\[
 m_{a,s,r}=\|\cos(a\Theta)\|_r
       \min_{P\ {\rm real\ monic},\,\deg P=s}
                \big(\mathbb E[R^{ar/2}|P(R)|^r]\big)^{1/r},
 \qquad h.
\]
Thus the sharp cost is \((1/m_{a,s,r}+o(1))N^h\). The leading real waveform is the norming function of \(\Re(G^a)P(|G|^2)\), evaluated with \(G=\operatorname{Tr}(V^*Y)\), where \(P\) is the weighted-exponential minimizing polynomial. To verify the reduction, the central Laurent tests now have charge \(a\) or \(-a\), plus the constant; the positive and negative degrees cannot exceed the prescribed budgets (or their interchange). The only highest terms are \(G^a R^s\) and its conjugate. Pairings with any monomial with unmatched higher-trace angular exponents vanish. With all higher exponents matched the first trace has charge \(\pm a\), times some \(R^j\), \(j\le s\), with \(j=s\) only for the two highest terms. Reflection of \(\Theta\) kills the imaginary part, and the radial minimizing-polynomial first variations kill all \(j<s\); the pairing is one for \(j=s\). The constant pairing is zero by \(\Theta\mapsto\Theta+\pi/a\). Conversely the real test \(\Re(G^a)P(R)\) lies in the prescribed coefficient space using lower bidegrees \((u-j,v-j)\) via the unitary identity \(N^{-1}\sum_{ik}|Y_{ik}|^2=1\), giving the matching scalar Hölder bound. The weighted density on \((0,\infty)\) is positive, so existence, uniqueness, sign changes and normalization of the real monic minimizer follow as in §1 (degree zero means \(P=1\)). The same fixed-dimensional central-test comparison, \(L^2\) polynomial approximation and feature correction apply: for the latter approximation use real polynomials on \((\Re G,\Im G)\), dense in the two-dimensional Gaussian \(L^2\) by the same Laplace-transform argument; the angular zero rays and radial roots have Gaussian mass zero. This single-charge formula is not the balanced formula with an arbitrarily inserted factor of two in the trace.

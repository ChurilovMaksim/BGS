# Undressed native two-hop bound from the signed echo

**Claim:** `BGS-TRACE-1090`.

Consider the literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), \(A_N=\operatorname{Op}_N(g)\) with the actual smooth real centered Hamiltonian. All traces and Schatten norms are normalized. In a fixed Floquet eigenbasis, without assuming simplicity, set
\[
  W_{ab}=|\langle\psi_a,A_N\psi_b\rangle|^2,\qquad
  e_h=(e^{ih\theta_a})_a,\qquad
  C_h=\langle e_h,W e_h\rangle_N,\quad P_h=\langle e_h,W^2e_h\rangle_N ,
\]
where \(\langle\cdot,\cdot\rangle_N=N^{-1}\sum_a\overline{x_a}y_a\). Here \(C_h=\operatorname{tr}_N(A_N U_N^h A_N U_N^{-h})\) is the signed native Hamiltonian echo and \(P_h\) the **undressed** positive two-hop Fourier moment. Let \(c_0=\int g^2\,d\lambda=66033/160000\), the exact normalized trace of \(A_N^2\) for large \(N\). Write \(F\) for the actual classical map in a fixed Egorov orientation and let
\[
    \kappa_*=\tfrac12\min_{\pi\in J(F,\lambda)}
                   \int (g(x)+g(y))^2\,d\pi(x,y)>0,
       \qquad a_*=-c_0+\kappa_* .
\]
Here \(J(F,\lambda)\) is the compact set of \(F\times F\)-invariant couplings of its area measure. The separate dynamical transport proof gives
\[
 2\kappa_*=\sup_{k\ge1} k^{-1}W_2^2(\rho_k,-\rho_k),
 \quad \rho_k=\operatorname{law}_{x\sim\lambda}(g(x),\ldots,g(F^{k-1}x)),
 \quad \kappa_*> W_2^2(\rho_1,-\rho_1)/2.
\]
The product joining gives \(\kappa_*\le c_0\). The bare slope/rail argument is used here only through this already established native classical cost.

**Result.** Uniformly over all signed clocks \(h\), including the exact \(h=jT\) on the literal Pell sequence,
\[
 \boxed{\quad P_h\le \kappa_* C_h+c_0(c_0-\kappa_*)+o_\tau(1).\quad} \tag{1}
\]
Moreover for every fixed \(0<\kappa<\kappa_*\) there is a uniform quantified version
\[
 P_h\le \kappa C_h+c_0(c_0-\kappa)
              +O_{\tau,\kappa}\!\left(\frac{\log\log\log N}{\log\log N}\right).
                                                                    \tag{2}
\]
In particular a weighted revival \(P_h\to c_0^2\) requires \(C_h\to+c_0\), not strong opposite-phase alignment or cancellation in the signed echo. Any actual bound \(C_h\le c_0-\delta\) yields a strict improvement of at least \(\kappa\delta+o(1)\) over the trivial \(c_0^2\) bound for \(P_h\) on those clocks. This is a joint signed/positive constraint on the undressed covariance. It does not assert such a signed upper input at a prescribed sparse Pell clock and does not prove rare decay.

## 1. Operator covariance bound for bounded com\-mutant tests

For any diagonal \(X=\operatorname{diag}(x_a)\) in this basis, \(X\) commutes exactly with \(U_N\), and
\[
  S=\|X\|_{2,N}^2=\|x\|_{2,N}^2,\qquad
  C_X=\operatorname{tr}_N(A_N X A_N X^*)=\langle x,W x\rangle_N.
\]
In fact the following holds for any commuting \(X\) (normality is not needed for the estimate):
\[
 (-c_0+\kappa)S-E_N\|X\|\,\|X\|_{2,N}-E_N S
 \ \le C_X\le\
 c_0 S+E_N\|X\|\,\|X\|_{2,N}+E_N S,\qquad
 E_N\ll_{\tau,\kappa}(\log N)^{-1/2}.                          \tag{3}
\]
Here \(\|X\|\) is operator norm, and both sides of \(C_X\) are real by cyclicity and self-adjointness of \(A_N\).

Use the exact positive anti-Wick coherent-state coupling \(\Gamma_X^N\) from the dynamical joining proof, of mass \(S\). Its pairing for \(b(x)c(y)\) is \(\operatorname{tr}_N(\operatorname{AW}_N(b)X\operatorname{AW}_N(c)X^*)\). For each fixed smooth test \(b\), each marginal differs from \(S\int b\,d\lambda\) by \(O_{\tau,b}((\log N)^{-1/2}\|X\|\|X\|_{2,N})\): \(XX^*,X^*X\) commute with \(U_N\), have Hilbert--Schmidt norm at most \(\|X\|\|X\|_{2,N}\), and the native centered estimate applies to \(\operatorname{AW}_N(b)\). In this last step the AW/Weyl equivalence can be used quantitatively: on each fixed Fourier mode the periodized Gaussian Weyl expectation differs from one by \(O(\min(1,|v|/\sqrt N))\), by the normalized shift and modulation differences. Fourier summation for a fixed smooth symbol gives operator error \(O_b(N^{-1/2})\).

Fix \(k\) so \(d_k^2/(2k)>\kappa\), \(d_k^2=W_2(\rho_k,-\rho_k)^2\). The compact transport dual for the symmetric cost \(\|u+v\|^2\) on two copies of \(\rho_k\) has a common potential after averaging the two dual potentials. Choose a polynomial \(p\) uniformly approximating a nearly maximizing continuous common potential on the compact support of \(\rho_k\), and subtract the approximation error so that
\[
 p(G_k(x))+p(G_k(y))
     \le \sum_{j<k}(g(F^j x)+g(F^j y))^2 ,
 \qquad \frac1k\int p(G_k(x))\,d\lambda(x)>\kappa,
 \quad G_k(x)=(g(x),\ldots,g(F^{k-1}x)).
\]
Such a choice follows from compact transport duality and approximation of continuous functions on a compact box; every object here is fixed independently of \(N,X,h\). The integral over \(\Gamma_X^N\) of the left side is \(2S\int p(G_k)d\lambda+O(E_N\|X\|\sqrt S)\) since \(p(G_k)\) is smooth. By fixed signed Egorov, the \(j\)-th term on the right can be evaluated using \(A_j=U_N^{-j}A_NU_N^j\): its two marginal square moments are \(\operatorname{tr}_N(A_j^2 XX^*)+\operatorname{tr}_N(A_j^2 X^*X)=2c_0 S+O(E_N\|X\|\sqrt S)\), and its mixed term \(2\operatorname{tr}_N(A_j X A_j X^*)\) equals \(2C_X\) exactly by commutation. The AW/Weyl and fixed product replacements cost \(O(N^{-1/2}S)\). Divide by \(2k\) to prove the lower half of (3). The upper half is directly Hilbert--Schmidt Cauchy, using the same two \(A_N^2\) marginal estimates. All errors are uniform in arbitrary commuting tests with the displayed norms; in particular this argument does not assume these tests are functions of finitely many short powers of \(U_N\).

## 2. Spectral localization for the actual two-hop matrix

The matrix \(W\) is real symmetric with nonnegative entries and row sums \((A_N^2)_{aa}\le\|A_N\|^2\le D\) for a fixed \(D\). It has operator norm at most \(D\) on both normalized \(\ell^2\) and \(\ell^\infty\). Let \(\mu_{N,h}\) be its spectral probability measure in the unit vector \(e_h\), supported in \([-D,D]\). For each fixed polynomial \(f\), \(x=f(W)e_h\) has uniformly bounded entries by the row-sum bound, and
\[
 S=\int |f(\lambda)|^2\,d\mu_{N,h}(\lambda),\qquad
 C_X=\int \lambda |f(\lambda)|^2\,d\mu_{N,h}(\lambda).
\]
This test belongs to the **literal** \(U_N\)-commutant simply by putting \(x\) on the Floquet diagonal. It need not be a smooth function of the quasienergy. Apply (3), take any sequence \(N,h_N\) and any limiting \(\mu\), and use uniform polynomial approximation to compactly supported bumps on \([-D,D]\). If \(\mu\) assigned positive mass below \(-c_0+\kappa\) or above \(c_0\), the \(|f|^2\) inequalities would be violated by a localized bump. Let \(\kappa\uparrow\kappa_*\). Every such limit is supported on \([a_*,c_0]\). The chord inequality there is
\(\lambda^2\le\kappa_*\lambda+c_0(c_0-\kappa_*)\). Integrate and use compactness/contradiction for uniformity to obtain (1). In particular no claim about the full spectrum of \(W\) was made: possible spiky eigenvectors were bypassed by testing the spectral measure in the bounded-entry vectors \(e_h\).

For (2), put \(a=-c_0+\kappa\), \(b_0=c_0\), and choose \(B>D+|a|+|b_0|\) fixed. Take
\[
 f_-(\lambda)=\left(\frac{B-\lambda}{B-a}\right)^L,\qquad
 f_+(\lambda)=\left(\frac{B+\lambda}{B+b_0}\right)^L.
\]
For \(x=f_\pm(W)e_h\), both norms in (3) are bounded by \(C^L\), from the \(\ell^\infty\) and \(\ell^2\) row-sum bounds. Choose \(L=\lfloor c_\kappa\log\log N\rfloor\) with \(c_\kappa>0\) small so \(E_N C^{2L}=O(1)\). On the lower outlier interval \(\lambda\le a-\delta\), \(0<\delta<1\), one has \(|f_-|^2\ge\exp(c\delta L)\), while \(f_-\le1\) on \([a,D]\). Apply the lower inequality (3) to \(\int(\lambda-a)|f_-|^2\,d\mu\) to see
\(\mu(\lambda\le a-\delta)\ll \delta^{-1}\exp(-c\delta L)\): the positive contribution on \([a,D]\) is bounded by the fixed interval length. The upper tail follows in the same way using \(f_+\). Set \(\delta=C'\log L/L\) with \(C'\) sufficiently large. Integrating the chord over \([a-\delta,b_0+\delta]\) introduces \(O(\delta)\), and the omitted interval has mass \(O(L^{-2})\) and fixed bounded integrand. This proves (2). The bound is direct on the same-z undressed covariance via the actual nonnegative row matrix, not a perturbation or a randomized deck comparison.

## 3. Optional fixed-offset strengthening

Along a subsequence with \(q_{h_N-j}\to a_j\) for every fixed \(j\), the same spectral limit \(\mu\) dominates
\(\sum_{j\in\mathbb Z}|a_j|^2\delta_{c_j}\), where \(c_j=\int g(x)g(F^jx)\,d\lambda(x)\). Indeed the fixed-\(j\) row \(W e_j\) differs from \(c_j e_j\) by \(o(1)\) in normalized \(\ell^2\): its entry is \(e^{ij\theta_a}(A_N U_N^j A_N U_N^{-j})_{aa}\), and this centered fixed-product diagonal obeys the native commutant estimate. The \(e_j\) for any fixed finite list are asymptotically orthonormal because \(q_\ell\to0\) at fixed nonzero \(\ell\). For fixed polynomial \(f\), Bessel applied to \(f(W)e_{h_N}\) then gives
\[
        \int |f|^2\,d\mu \ge \sum_{j\in J}|f(c_j)|^2 |a_j|^2
\]
for each finite \(J\). Approximate the square root of nonnegative continuous tests uniformly, and increase \(J\), to deduce measure domination. The chord defect on \([a_*,c_0]\) is precisely \((c_0-\lambda)(\lambda-a_*)\ge0\). Thus the limiting difference between the right side of (1) (without its error) and \(P_{h_N}\) is at least
\[
      \sum_j |a_j|^2(c_0-c_j)(c_j-a_*).
\]
This makes the effect of strong neighboring scalar traces observable in the native two-hop matrix, but does not estimate those traces at unproved high clocks.

## Scope

This gives a strict same-clock upper relating the actual, non-randomized \(P_h\) to the actual signed \(C_h\), and it identifies a necessary positive alignment for a maximal weighted revival. Its numerical strictness is set by the native dynamical transport cost, not by an arbitrary Hermitian comparator. It cannot alone make \(P_{jT}\) small at a designated fixed-pin Pell difference: neither \(C_{jT}\to0\) nor a suitably strong pointwise upper on \(C_{jT}\) has been established. Even \(C_{jT}\to0\) would yield a strict constant upper here, not by itself decay. The canonical unmarked limit remains open.

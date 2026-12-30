# A sharp generator-scale Egorov theorem for all-order Planck free propagation

Fix d≥1, the smooth symplectic torus \(\mathbb T^{2d}\), odd levels N→∞ and Hilbert dimension \(D=N^d\). Use ordinary integer-labeled Weyls \(W_j\), \(W_jW_k=e^{\pi i\omega(j,k)/N}W_{j+k}\), \(W_j^*=W_{-j}\), including the usual signs upon passing between representatives of a residue. Choose the sign of the fixed standard skew form \(\omega\) consistently. For \(e_j(x)=e^{2\pi i j\cdot x}\), use the actual torus Weyl quantization \({\rm Op}_N f=\sum_j\hat f(j)W_j\). Write \(\|B\|_2^2=\mathrm{Tr}(B^*B)/D\) in the physical Hilbert space. For any deterministic unitary \(U_N\) and fixed smooth symplectic diffeomorphism \(g\) set
\[
 \epsilon_N=\max_{j\in\{e_1,\dots,e_{2d}\}}
       \|U_N W_j U_N^*-{\rm Op}_N(e_j\circ g)\|_2 ,
\]
where the j in this set are the integral coordinate basis vectors. The convention uses forward **observable** pullback; replacing a physical map by its inverse has no effect on the integrated tangent criterion.

**Theorem.** If \(\epsilon_N=o(N^{-1/2})\), the actual positive two-ended aperture of every fixed integer iterate satisfies
\[
 \lim_N S_N(U_N^h)
 =\int_{\mathbb T^{2d}}\frac{2^d\,dx}
              {\sqrt{\det(I+Dg^h(x)^\top Dg^h(x))}}.                    \tag{1}
\]
In particular this alone supplies the fixed-lag dynamical interface of 96a67c94 (d3280d8f in dimension two), for every smooth g and **every** sequence with the given quantitative two-generator-type property (2d generator tests in dimension 2d). Ordinary \(O(N^{-1})\) generator Egorov decisions in normalized Hilbert--Schmidt or operator norm more than suffice. No assumptions on subprincipal symbols, a chosen Hamiltonian path, tracial closeness to a selected quantization, an exponentially hyperbolic direction, or Egorov for moving test symbols are required. The original one-frozen-field/propagator free-Haar law, together with all distinct affine clock shifts and the probability scopes of that criterion, therefore holds exactly when no invariant positive-volume base set carries a measurable positive-definite metric preserved by \(Dg\). This is an assertion for the given sequences, not a quantization-existence assertion for every topological or boundary condition.

**The exponent is sharp even for g the identity.** At precisely \(O(N^{-1/2})\), with arbitrarily small positive constant, an explicit sequence with the identity as classical map on every fixed smooth symbol has full marked free propagation, the *opposite* of the identity quantization. Its original eigenphases even occur in identical pairs in d=1 and can all be confined in an arbitrarily short arc. Thus the loss of information at the threshold is not merely a failure of a quantitative proof of (1). The theorem and example do not concern microscopic unheated BGS universality.

## Growing frequencies from the fixed generators, not a moving-symbol Egorov hypothesis

Let \(n=2d\), take a fixed integer \(b>d\), and use all Sobolev norms with respect to normalized torus Lebesgue measure. Weyl orthogonality in distinct residues and Cauchy--Schwarz inside the alias classes show
\[
 \|{\rm Op}_N w\|_2\le C_b(\|w\|_{L^2}+N^{-b}\|w\|_{H^b}).                \tag{2}
\]
Indeed the inverse weights \((1+|k|/N)^{-2b}\) are uniformly summable in each residue, regardless of its signs. Moreover \(\|{\rm Op}_N w\|_{\rm op}\le\sum_k|\hat w_k|\). Put
\[
 \mathcal L(f,h)=
  \sum_{p,q}\omega(p,q)\hat f(p)\hat h(q)e_{p+q}
  =-\frac{1}{4\pi^2}(\nabla f)^\top J\nabla h,\qquad
                  \omega(p,q)=p^\top Jq .
\]
There is the following asymmetric *actual matrix* bound:
\[
 \begin{split}
 \|{\rm Op}_N f\,{\rm Op}_N h
 -{\rm Op}_N(fh+(i\pi/N)\mathcal L(f,h))\|_2
 \le C_b N^{-2}\!\!\sum_p (1+|p|)^{b+2}|\hat f(p)|
       \big(\|h\|_{H^2}+N^{-b}\|h\|_{H^{b+2}}\big).                    \tag{3}
 \end{split}
\]
For each p first retain the exact lifted Weyl product before aliasing. Its Taylor remainder is the Fourier multiplier in q of modulus at most \(C|p|^2|q|^2/N^2\), followed by multiplication by \(e_p\). Apply (2), using \((1+|p+q|)^b\le(1+|p|)^b(1+|q|)^b\), then sum with \(|\hat f(p)|\). No absolute Fourier-sum bound for the growing factor h is used. For *two fixed* smooth factors the same remainder is \(O_{f,h}(N^{-2})\) even in operator norm by summing both Fourier series absolutely. Set \(f_j=e_j\circ g\), \(B_j={\rm Op}_N f_j\). For any signed basis vector j, \(f_{-j}=\bar f_j=f_j^{-1}\), so \(\mathcal L(\bar f_j,f_j)=0\), \(B_j^*B_j=I+O_{\rm op}(N^{-2})\). Consequently \(\|B_j\|_{\rm op}\le1+C_gN^{-2}\); adjoints give the same input error \(\epsilon_N\) on the negative coordinate signs.

For a signed basis vector j and any integer k, **symplecticity**, in the form \(Dg\,J\,Dg^\top=J\), gives the pointwise identity
\(\mathcal L(f_j,f_k)=\omega(j,k) f_{j+k}\). For each fixed Sobolev order r, \(\|f_k\|_{H^r}\le C_{r,g}(1+|k|)^r\) by iterated chain rule. In particular (2) uniformly bounds \(\|{\rm Op}_N f_{j+k}\|_2\) for \(|k|\le B\sqrt N\) with fixed B. Applying (3), and replacing the linearized scalar by the *same* Weyl phase that occurs for the original generators (scalar error \(O((1+|k|)^2/N^2)\)), gives
\[
 \|B_j{\rm Op}_N f_k-e^{\pi i\omega(j,k)/N}{\rm Op}_N f_{j+k}\|_2
                  \le C_{B,g}N^{-2}(1+|k|)^2 .                         \tag{4}
\]
Neglecting the Weyl phase at each step would accumulate an order-one error on this scale.

Express any k as the sum of \(\ell=|k|_1\) signed coordinate increments, with no backtracking, and form its ordered Weyl product by successively left-multiplying. Every prefix length is at most \(\ell\). Remove its exact unit phase to obtain \(W_k\). Replacing its *conjugated* unitary letters by \(B_j\) costs at most \(\ell\epsilon_N(1+C_g N^{-2})^\ell\) in normalized HS, by telescoping, exact unitary norms, and the just-proved fixed-letter operator bound. In the product of the \(B_j\), use (4) successively: the same phase is gained at every step and cancels exactly, and errors already made are multiplied only by a further fixed \(B_j\) whose operator norm is at most \(1+C_gN^{-2}\). For \(|k|_1\le B\sqrt N\) this proves
\[
 \|\mathrm{Ad}(U_N)W_k-{\rm Op}_N f_k\|_2
     \le C_{B,g}\big(|k|_1\epsilon_N+(1+|k|_1)^3 N^{-2}\big).          \tag{5}
\]
This construction does not use a purported dimension-independent operator norm for highly oscillating quantized symbols.

For each **fixed smooth** v, the full \(L^1\) Fourier sum in k of (5) over \(|k|_1\le\sqrt N\), with weights \(|\hat v(k)|\), costs \(O_{v,g}(\epsilon_N+N^{-2})\). The discarded part has arbitrarily high power decay in N: unit norm of the quantum character, (2) and \(\|f_k\|_{H^b}\ll_g(1+|k|)^b\) bound the tail by \(C\sum_{|k|_1>\sqrt N}|\hat v(k)|(1+(1+|k|)^b/N^b)\). Hence
\[
 \|\mathrm{Ad}(U_N){\rm Op}_N v-{\rm Op}_N(v\circ g)\|_2
                         \le C_{v,g}(\epsilon_N+N^{-2}).                 \tag{6}
\]
For each fixed positive h, telescope (6) on the finite list \(v=e_j\circ g^r,\ 0\le r<h\), using HS isometry of the exact conjugation. This proves that \(U_N^h,g^h\) have generator error \(O_{h,g}(\epsilon_N+N^{-2})\), so (5) for this *pair* tends uniformly to zero on every fixed Planck square. One must not telescope single-step errors on a long calendar. Negative h follows for the final double-ended return by cyclic symmetry and area-preserving change of basepoint; for a symplectic matrix the determinants for the inverse and the matrix coincide since its singular values are reciprocal in pairs.

## The exact aperture readout

In the unit HS Weyl basis, \(S_N(U_N^h)=D^{-1}\sum_{a,k}\Phi_N(a)\Phi_N(k)
 |\tau_D(W_k^*U_N^hW_aU_N^{-h})|^2\), with periodized \(e^{-\pi|k|^2/(2N)}\). Its exact finite Fourier replacement in the output index k is the weighted sum of \(\tau_D(V_a^* W_t V_a W_t^*)\), \(V_a=U_N^hW_aU_N^{-h}\): the input a weight, written with all lifts, is \(D^{-1}e^{-\pi|a|^2/(2N)}\) and the t weight is \((2/N)^d e^{-2\pi|t|^2/N}\). This follows by the ordinary \(2d\)-dimensional Gaussian Poisson sum, exact Weyl phases, and HS orthogonality as in ed030a9a §1; a global orientation sign of the phase is immaterial. The weights have bounded total mass and uniformly vanishing Gaussian tails for \(|a|,|t|>B\sqrt N\).

On these bounded squares replace \(V_a\) by \({\rm Op}_N(e_a\circ g^h)\) using (5) for the hth pair. The trace error is \(o_{B,h}(1)\) by HS Cauchy since \(V_a\) is unitary. Conjugation by \(W_t\) is exactly translation by \(Jt/N\) on the symbol (up to the fixed sign convention). For \(f=e_a\circ g^h\), the HS inner product with this translate differs from the \(L^2\) inner product by \(o_{B,h}(1)\): truncate at \(|k|<N/3\), where all retained residue phases agree in the inner product; the normalized HS and classical \(L^2\) sizes of the omitted tail are \(O_{B,h}(N^{-b/2})\) by (2) and the \(H^b\) bound. A local lift and bounded second derivatives of the fixed \(g^h\) approximate its difference \(g^h(x+Jt/N)-g^h(x)\) by \(Dg^h(x)Jt/N\) with phase error \(O_{B,h}(N^{-1/2})\) after multiplication by a. All these estimates precede the fixed smooth Gaussian integrals. The \(a/\sqrt N,t/\sqrt N\) Riemann sums yield at each x
\[
 \int_{\mathbb R^{2d}}\!\int_{\mathbb R^{2d}}
   e^{-\pi|A|^2/2}\,2^d e^{-2\pi|B|^2}
                      e^{2\pi i A^\top Dg^h(x)J B}\,dB\,dA
     =\frac{2^d}{\sqrt{\det(I+Dg^h(x)Dg^h(x)^\top)}}.
\]
Gaussian tails then let the cutoff grow. This proves (1); \(h=0\) gives one. Apply precisely the fixed-dimension criterion cited in the statement, not an assertion that \(U_N\) itself is Haar distributed.

## A critical oscillating symbol which reverses the classification

In position dimension one take \(\ell_N=\lfloor\sqrt N\rfloor\), a nonzero fixed real t, \(F(y)=t\cos(2\pi y)\), and the actual deterministic diagonal unitary
\[
                 A_N e_j=e^{2\pi i F(\ell_N j/N)}e_j .
\]
It commutes with the modulation generator. The squared normalized HS discrepancy for the shift generator and the identity classical map equals
\[
 N^{-1}\sum_j\left|e^{2\pi i(F(y_j+\ell_N/N)-F(y_j))}-1\right|^2,
                    \qquad y_j=\ell_N j/N .
\]
The y-grid is uniform of order \(N/\gcd(\ell_N,N)\ge N/\ell_N\to\infty\), without a primality assumption. Uniform Taylor expansion and Riemann sums yield
\(\sqrt N\,\epsilon_N\to 2\pi(\int_0^1 |F'|^2)^{1/2}>0\), proportional to |t|. Operator-norm generator error is also \(O(|t|/\sqrt N)\), while every fixed smooth test has vanishing operator-norm Egorov error for the identity: telescope its fixed Fourier words and sum the rapidly decreasing coefficients. Thus the example does not fail to quantize identity in the ordinary qualitative fixed-symbol sense.

Compute the true fixed h return with the exact diagonal autocorrelation identity (2) in d3280d8f. Here the two changes are not small in the fast y-variable: for \(a/\sqrt N\to A,\ b/\sqrt N\to B\), the phase differences see finite increments \(a\ell_N/N\to A,\ b\ell_N/N\to B\). The independent uniform \(y_j\) sum and both Gaussian Riemann sums (uniform by smoothness on bounded squares, then truncate tails) give
\[
 s_h=\int_0^1\!dy\int_{\mathbb R^2}2e^{-\pi A^2-4\pi B^2}
 e^{2\pi i h [F(y+B)-F(y+A+B)-F(y)+F(y+A)]}\,dA\,dB.                 \tag{7}
\]
The limit is the hth Fourier coefficient of the probability law of the bracket modulo one. For a.e. A,B neither is an integer; then the bracket is a nonconstant sinusoid in uniform y, of amplitude \(4|t\sin(\pi A)\sin(\pi B)|\). Its pushforward assigns zero mass to every singleton mod one (the countably many possible lifts of a singleton have null preimages). Fubini gives an atomless return measure. The exact positive aperture criterion therefore proves the **full** free-Haar/frozen-field law for this \(A_N\) on every deterministically shifted diverging interval. For the identity sequence the limiting spectral measure is instead the unit atom at zero and the full law fails. For d>1 take \(A_N\otimes I\) in the other d−1 position components; the tensorized aperture factorizes into the same S times \(S_{N,d-1}(I)\to1\), and the physical field and resulting one-date law are the genuine dimension-d field of 96a67c94. Formula (7) for this example is not the identity-map tangent formula; its role is precisely to show why the little-o order is necessary for a general theorem.

The counterexample does not claim abstract Egorov exponents are individually necessary for any specific classifying conclusion. Its finite unheated eigenphases are in the arc \([-2\pi|t|,2\pi|t|]\) modulo \(2\pi\), and for d=1 their nonzero indices occur in identical ± pairs; the full marked free law is compatible with this. Neither individual-clock freeness, unweighted local sine statistics, nor control of arbitrarily growing dimension follows here.

**Direct sources.** ed030a9a §1 (one-character alias calculus and positive two-ended Fourier readout for the original kicked system), 96a67c94 / d3280d8f (fixed-lag tangent criterion and the single-field free law; the exact finite autocorrelation for diagonal unitaries), 28a12f7a through these sources. The variable-frequency one-sided Weyl product estimate, short generator implication, and matching counterexample are proved above. The given-unitary theorem requires no external quantization, regularity, or isotopy result. This is not a new general fixed-observable Egorov theorem; the point is the sharp conversion of finitely many fixed-generator data into the Planck-scale full marked criterion.

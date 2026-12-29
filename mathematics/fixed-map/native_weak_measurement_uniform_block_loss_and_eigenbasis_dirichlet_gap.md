# Weak native measurement: dimension-free block loss and a uniform eigenbasis Dirichlet gap

Use the actual lossless normalized measured channel \(\Phi_N=\mathcal M_N\mathcal U_N\) of the logarithmic depolarization theorem, where \(\mathcal U_N=\operatorname{Ad} U_N\) and \(\mathcal M_N(X)=\sum_a A_a X A_a\); the positive coherent effects include the exact positive completion, so \(\sum_a A_a^2=I\). All maps preserve the scalar and traceless subspaces, and the actual unmeasured conjugation is unitary in Hilbert--Schmidt norm. On this space \(\mathcal M_N\) is self-adjoint positive: \(\langle X,A_aXA_a\rangle=\|A_a^{1/2}XA_a^{1/2}\|_2^2\); it has operator norm at most one by the bistochastic Schwarz inequality. Put \(D_N=I-\mathcal M_N\), so \(0\le D_N\le I\) and
\[
        D_N(X)=\tfrac12\sum_a[A_a,[A_a,X]],\qquad
       \langle X,D_NX\rangle=\tfrac12\sum_a\|[A_a,X]\|_2^2. \tag{1}
\]
No approximate completeness or substitution of the finite physical unitary is used. Let \(r_N=\lceil C_*\log N\rceil\) be the actual measured block of the lossless gap theorem, so for large \(N\) the traceless operator norm of \(\Phi_N^{r_N}\) is at most \(1/2\).

**Theorem.** Uniformly for every \(0<\varepsilon\le1\), the actual weak measurement \(\Phi_{N,\varepsilon}=(1-\varepsilon)\mathcal U_N+\varepsilon\Phi_N\) has traceless induced Hilbert--Schmidt bound
\[
   \|\Phi_{N,\varepsilon}^m|_{\operatorname{Tr}=0}\|
       \le (1-\varepsilon/16)^{\lfloor m/r_N\rfloor/2}\le C e^{-c\varepsilon m/\log N}.
                                                               \tag{2}
\]
Furthermore for every traceless eigenoperator \(X\) of the **unmeasured** \(\mathcal U_N\), at any phase and including the entire eigenspace at a degenerate phase,
\[
             \sum_a\|[A_a,X]\|_2^2\ge\frac{c}{\log N}\|X\|_2^2.   \tag{3}
\]
For any orthonormal eigenbasis of the unmeasured physical \(U_N\), the classical symmetric bistochastic overlap matrix \(P_{ij}=\sum_a|(A_a)_{ij}|^2\) has full Dirichlet gap at least \(c/\log N\) on vectors of sum zero. This statement remains true for any choice of eigenbasis inside unmeasured degeneracies. It is not a bound on unmeasured eigenangle gaps or the unmeasured trace.

## 1. Rotating-frame comparison, dimension free and with no block-length loss

Suppress \(N\) and let \(r=r_N\). In the rotating frame put \(D_j=\mathcal U^{-j}D\mathcal U^j\), \(M_j=I-D_j\), \(W_j=I-\varepsilon D_j\), for \(1\le j\le r\). These are all selfadjoint positive contractions. The exact ordered products are
\[
       \mathcal U^{-r}\Phi^r=M_r\cdots M_1,\qquad
       \mathcal U^{-r}\Phi_\varepsilon^r=W_r\cdots W_1.
\]
For a unit traceless initial vector \(X\), let \(w_{j}=W_j\cdots W_1X\) and \(\delta_\varepsilon=1-\|w_r\|^2\). Since \(I-W_j^2=2\varepsilon D_j-\varepsilon^2D_j^2\ge\varepsilon D_j\), telescoping actual squared norm loss gives
\[
              \sum_j\|D_j^{1/2}w_{j-1}\|^2\le\delta_\varepsilon/\varepsilon.
\]
The exact noncommuting telescope of the two products is
\[
 W_r\cdots W_1-M_r\cdots M_1
     =(1-\varepsilon)\sum_{j=1}^r M_r\cdots M_{j+1}D_j W_{j-1}\cdots W_1.
\]
Pair its action on \(X\) with any unit vector \(Y\). For the reverse strong trajectory \(Y_j=M_{j+1}\cdots M_rY\), the analogous squared norm telescope uses \(I-M_j^2\ge D_j\) and gives \(\sum_j\|D_j^{1/2}Y_j\|^2\le1\). Hence Cauchy--Schwarz on the paired telescope gives the dimension-free comparison
\[
        \|(W_r\cdots W_1-M_r\cdots M_1)X\|
                       \le(1-\varepsilon)\sqrt{\delta_\varepsilon/\varepsilon}.
                                                               \tag{4}
\]
In particular there is no factor \(\sqrt r\) from summing defect norms separately. The actual strong block norm is at most one half on traceless vectors. If \(\delta_\varepsilon<\varepsilon/16\), (4) gives \(\|w_r\|\le1/2+1/4=3/4\), contradicting \(\|w_r\|^2>1-\varepsilon/16\ge15/16\). Thus every weak block loses at least \(\varepsilon/16\) in squared norm. Repeating true powers and using contraction for the remainder proves (2). The bound is uniform even as \(\varepsilon\to0\).

## 2. Conservative observability and unmeasured spectral eigenspaces

The same positive-energy pairing gives a length-independent conservative observability lower bound. Let \(v_j=M_j\cdots M_1X\), \(\delta=1-\|v_r\|^2\ge3/4\) for a unit traceless \(X\). Define \(H(X)=\sum_j\langle X,D_jX\rangle\), the sum evaluated on the constant initial vector in the rotating frame, equivalently on the conservative unitary trajectory in the physical frame. The exact telescope \(X-v_r=\sum_j D_jv_{j-1}\), paired with \(X\), gives
\[
        1-\sqrt{1-\delta}\le\operatorname{Re}\langle X,X-v_r\rangle
                      \le\sqrt{H(X)\delta}.
\]
Here again \(\sum_j\|D_j^{1/2}v_{j-1}\|^2\le\delta\) by strong squared norm loss. Since \(1-\sqrt{1-\delta}\ge\delta/2\),
\[
        \sum_{j=1}^r\langle\mathcal U^jX,D\mathcal U^jX\rangle
                                  =H(X)\ge\delta/4\ge 3/16. \tag{5}
\]
In particular if \(\mathcal U X=zX\), \(|z|=1\), all summands equal \(\langle X,DX\rangle\) and (1),(5) give (3). This handles an arbitrary traceless vector in any exact phase eigenspace, not just individual matrix units or a basis of a simple spectrum. No eigenangle simplicity assumption is needed.

In an arbitrary orthonormal eigenbasis of \(U_N\), a diagonal matrix \(X=\operatorname{diag}(x_i)\) with \(\sum_i x_i=0\) is an unmeasured invariant traceless vector. Positivity, selfadjointness and exact squared completeness give \(P_{ij}\ge0\), \(P_{ij}=P_{ji}\) and \(\sum_j P_{ij}=1\). By (1),
\[
          \langle X,DX\rangle=\tfrac12\sum_{i,j}P_{ij}|x_i-x_j|^2
                              \ge(c/\log N)\sum_i |x_i|^2.
\]
This is the exact classical Dirichlet gap of the local-effect overlap matrix for every chosen unmeasured eigenbasis. It is a statement about eigenvector connectivity, not eigenphase spacing.

## 3. What the weak channel does not yet bound

The weak channel is also exactly bistochastic with Kraus operators \(\sqrt{1-\varepsilon}U_N\) and \(\sqrt\varepsilon A_aU_N\). Therefore the no-mark history satisfies the exact positivity inequality
\[
           (1-\varepsilon)^m|\operatorname{Tr}U_N^m|^2
                              \le\operatorname{Tr}_{\rm HS}\Phi_{N,\varepsilon}^m.
\]
While (2) is a dimension-free block-rate improvement, the dimension prefactor in the crude trace bound is still \(N^2-1\). At \(\varepsilon\asymp(\log N)/N\), \(m\asymp N\), its norm damping is only a fixed exponential factor; dividing by the no-mark probability does not yield a nontrivial estimate of the original trace norm. Even an operator norm upper at the ideal per-step rate comparable to \(\varepsilon\) would not by itself overcome that dimension and the no-mark attenuation simultaneously. A genuine signed spectral trace estimate or a controlled effective-rank/coherent contribution is needed. The bare cat specialization of the measured theorem gives an exact non-CUE unmeasured variance, so no inference by measured-channel analogy is permissible for the literal nonlinear pin. This companion establishes the actual conservative and weak measurement coercivity, not the unmeasured canonical signed complement.

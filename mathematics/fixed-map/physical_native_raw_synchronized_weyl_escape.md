# Direct logarithmic Weyl escape for analytic synchronized observables

12 December 2026. Standalone extension for independent review, using **raw_synchronized_analytic** R1–R5, in particular its exact comb transfer, positive frame and squarefree inversion. This argument is for the original fixed physical map, \(\tau=10^{-80}\), all sufficiently large odd N, \(m\asymp N\). No mixing or Ehrenfest-time approximation is used for the operator escape. Constants may depend on the fixed mask bounds and compact clock band.

## E1. Statements

At every fully retained comb block of \(b=\lceil C_0\log N\rceil\) dates in R4–R6, uniformly over the evolving fibre characters:

* For a coupled mask satisfying R1 the second singular value is \(\le1-c/\log N\). If also \(Da_j|_{\Delta}=0\), it is \(\le1-c\). In the latter case the weaker requirement \(|1-a_j|\le C V_0\) suffices.
* In the **one-root** case, suppose the masks have the same analytic bounds as in R and
\[
           |a_j(z)|\le1-c_0\, d(z,y_j)^2
\]
with **arbitrary real centers** \(y_j\). The **first** singular value is \(\le1-c/\log N\). No surviving exceptional direction is allowed. Consequently the complete one-root rooted sum in R4, with these masks, obeys
\[
 \boxed{\displaystyle
 \left|\sum_{X\in Z_m}\beta(HX)D(X)
            \prod_{j<m} a_j(F^jHX)\right|
        \le C e^{-c m/(\log N)^2}\|D\|_{\mathcal A_m}.}              \tag{E1}
\]
The conjugate-root version follows by conjugation. This in particular removes both imprimitive slices in the coupled sum at exponentially small cost on the displayed scale.
* For the coupled masks, any retained word with at most \(m/(4b)\) missing dates differs from a rank-at-most-one operator by trace norm \(O(e^{-c m/(\log N)^2})\), improved to \(O(e^{-c m/\log N})\) for flat masks. This need not identify the surviving direction, its trace, or the unweighted signed sum.

Constant unit phases on the diagonal can be removed in advance. All rates in (E1) concern genuinely **localized** tests; they do not transfer to the undamped BGS trace.

## E2. Escape of a Weyl frequency

Use R's character-shifted orthonormal matrix basis \(E_\rho=N^{-1/2}W_\rho\) in the Hilbert–Schmidt space between two fibres, \(\rho\in(\omega+\mathbb Z^2)\cap[-N/2,N/2)^2\). Here \(\omega=\theta'-\theta\bmod1\). Let \(|\rho|\) denote the Euclidean norm of this representative. Define
\[
 u_\pm=\rho_q\pm\rho_p/\sqrt2,\quad
 r^2=\rho_q^2+\rho_p^2/2=(u_+^2+u_-^2)/2,\quad
 H(\rho)=\log(1+r^2),
\]
\[
 U=\{|u_+|\ge |u_-|\},\qquad
 U'=\{|u_+|\ge2|u_-|,\ |\rho|\le N/4\}.
\]
In this note the multiplier H is unrelated to the conjugacy H in R. With \(P_D\) denoting the projection on frequencies in D, write
\(G=(2P_U-I)H,\ G'=(2P_{U'}-I)H,\ E_G(v)=\langle v,Gv\rangle\).
Use the same definitions in every fibre. Thus \(\|G\|,\|G'\|\le 3\log N\) for \(N\ge3\).

The matrix evolution \({\cal V}\) is the exact metaplectic step followed by the kick K. Let \(P_s\) select \(|\rho|<1/4\), at most one direction, and \(P_h\) select \(|\rho|>N/40\). The basic one-step estimate is
\[
 \boxed{\displaystyle
 E_G({\cal V}v)-E_G(v)
    \ge .02\|(I-P_s)v\|^2-10^{-68}\|v\|^2
                   -10\log N\,\|P_h v\|^2 .}                       \tag{E2}
\]
The tiny fixed error is *per step* and will be absorbed into a fixed positive increment, not sent to zero.

First the bare step sends the low modes exactly to \(L^{-T}\rho=S^T\rho\), without wrap for \(|\rho|\le N/40\). On the \(u_\pm\) coordinates this is multiplication by \(\lambda^{\pm1}\) with \(\lambda=3+2\sqrt2\). The output has norm \(\le\sqrt2\lambda|\rho|<N/4\). An input in U maps to \(U'\) and has \(r_{\rm out}\ge\lambda r/\sqrt2\); an output outside \(U'\) requires input outside U and gives \(r_{\rm out}\le\sqrt5\,r/\lambda\). The remaining case changes the sign from minus to plus. Thus \(G'(\rho_{\rm out})-G(\rho)\) is nonnegative and is at least .02 for \(|\rho|\ge1/4\), using \(r^2\ge1/32\). For high modes use the trivial \(6\log N\) loss; the bare step permutes all modes up to phases.

We verify that the kick satisfies \(E_G(Kv)\ge E_{G'}(v)-10^{-68}\|v\|^2\). Write \(K=\exp D\) with D the skew-Hermitian generator including time \(t_*=\tau/(2\pi)\). R5 gives, for an integer symbol frequency n, a shift \(\rho\to\rho+n\) modulo N with multiplier of modulus
\[
             \le 2\pi\tau |g_n|\, |n|\,|\rho|                         \tag{E3}
\]
including all possible unit scalars from reduction. The symbol has \(|n|\le10,\ \sum |g_n|\le6/5\). Since distance of each coordinate to \(N\mathbb Z\) is 1-Lipschitz, the change of r in such a shift is at most 10 **including at the square seam**. Hence the change of H is at most \(500/(1+r)\): use \(|(\log(1+r^2))'|\le1\) for \(r\le20\), and \(2/(r-10)\) above 20. The sums down every column and across every row of \(|[D,H]|\) are bounded by \(10^5\tau\), by (E3), \(|\rho|\le\sqrt2 r\), and the finite shifts, each a permutation. Cauchy–Schwarz for a matrix with bounded row and column sums gives the same operator bound. Integrating the unitary conjugation yields
\[
             \|KHK^*-H\|\le10^5\tau.                              \tag{E4}
\]

The buffer in \(U'\) gives a stronger, weighted off-cone leakage estimate
\[
                       \|H P_{U'} K^* P_{U^c}\|\le10^9\tau .        \tag{E5}
\]
Indeed a path of k shifts from \(x\in U'\) to \(U^c\), or the reverse, has \(k\ge1\) and \(k\ge r(x)/100\). Otherwise its total displacement is \(<r(x)/10\), no wrap from x is possible, and the margin \(|u_+|-|u_-|\ge\sqrt{2/5}\,r(x)\) cannot close because each form has Euclidean Lipschitz norm \(\sqrt{3/2}\). Thus every frequency along such a path has Euclidean norm \(\le200k\) even after modular reduction, by distance to the nearest lattice representative. The absolute sums in each row and column of paths in the k-th Taylor term are bounded by
\[
                   200k (10^5\tau k)^k/k!
                       \le200k(3\cdot10^5\tau)^k .
\]
Here \(H(x)\le2r(x)\), and one may sum over all sequences of shifts using (E3) with the common frequency bound on contributing paths only. This works from either end; for \(K^*\) use the generator \(-D\). Summation proves (E5).

Put \(w=Kv,\ w_+=P_Uw,\ w_-=P_{U^c}w\). Expanding the quadratic form with (E5), positivity \(0\le H P_{U'}\le H\) and (E4) gives
\[
 \langle v,H P_{U'}v\rangle
  \le \langle w_+,KHK^* w_+\rangle+3\cdot10^9\tau\|v\|^2
  \le \langle w,H P_Uw\rangle+(3\cdot10^9+10^5)\tau\|v\|^2 .
\]
Subtract the H terms using (E4) again. This proves the claimed kick estimate and then (E2). The use of H in (E5), rather than an unweighted small norm, avoids any \(\tau\log N\) loss.

## E3. From escape to the two-root singular gap

Use R's anti-Wick operators \(A_j\) and loss
\(\ell_j(v)=\|v\|^2-\|A_j v\|^2\ge0\). R12–R13 give
\[
    \|P_h v\|^2+\|(I-A_j)v\|^2\le C\ell_j(v).
\]
Thus a unit-ball vector at this step satisfies
\[
 E_G({\cal V} A_jv)-E_G(v)
 \ge .02\|(I-P_s)v\|^2-10^{-68}
                      -C\log N(\ell_j(v)+\sqrt{\ell_j(v)}).         \tag{E6}
\]
For flat masks \(|1-a_j|\le C V_0\) one can replace the last parenthesis by just \(\ell_j(v)\), decreasing .02 to .01. Indeed let \(T=\int V_0\,dM\). By R12 it is diagonal in the Weyl basis, hence commutes with G, and \(\langle v,Tv\rangle\le C\ell_j(v)\). Frame Cauchy–Schwarz gives
\[
 |\langle Gv,(I-A_j)v\rangle|
 \le C\langle Gv,TGv\rangle^{1/2}\langle v,Tv\rangle^{1/2}
 \le C\log N\,\ell_j(v).
\]
Expanding \(E_G(A_jv)-E_G(v)\) and using the squared norm bound pays the same cost. Apply (E2) to \(A_jv\) and use
\(\|P_h A_jv\|^2\le C\ell_j(v)\) and
\(\|(I-P_s)A_jv\|^2\ge\frac12\|(I-P_s)v\|^2-C\ell_j(v)\).
This proves the flat improvement.

Suppose two orthonormal input vectors span a subspace on which a b-block has minimum singular ratio at least \(1-\delta\), \(\delta<.01\). At each date their images \(v_j^{(i)}\) have norms at least \(1-\delta\) and, by contraction and the rank of \(P_s\), satisfy
\[
             \sum_{i=1}^2\|(I-P_s)v_j^{(i)}\|^2
                      \ge 2(1-\delta)^2-1>.9.
\]
Each sequence has \(\sum_j\ell_j\le 2\delta\). Sum (E6) over dates and both inputs. The left side is bounded above by \(12\log N\). The right side is at least
\[
 .008 b-C\log N(\delta+\sqrt{b\delta})
\]
or \(.008b-C\log N\,\delta\) in the flat case. Taking \(b=\lceil C_0\log N\rceil\) with \(C_0\) fixed sufficiently large, then a sufficiently small \(c>0\), contradicts this for \(\delta=c/\log N\), or for \(\delta=c\) in the flat case. This proves the second-singular-value estimates.

## E4. A single localized state cannot be the exceptional direction

For a one-root mask centered at \(y_j\) set \(\ell_j=\|v_j\|^2-\|A_jv_j\|^2\) along a retained unit-ball trajectory \(v_{j+1}=V A_jv_j\) in evolving one-copy fibres. Frame compression gives
\[
 \int d(z,y_j)^2\langle v_j,dM(z)v_j\rangle \le C\ell_j,\qquad
                \|(A_j-\gamma_j I)v_j\|\le C\sqrt{\ell_j},
\]
where \(\gamma_j\) is the phase of \(a_j(y_j)\), arbitrary if that value is zero. In fact
\(|a_j(z)-\gamma_j|\le 2\,\mathrm{Lip}(a_j)d(z,y_j)+1-|a_j(z)|\);
the uniform strip gives the Lipschitz bound.

Double the **state**, not the center: \(w_j=v_jv_j^*\) in the equal-character Hilbert–Schmidt space, with \(\|w_j\|=\|v_j\|^2\). The two-copy frame density on \(w_j\) is the product of the one-copy densities. Therefore by the triangle inequality,
\[
 \langle w_j,Tw_j\rangle\le C\ell_j,\qquad
 \|P_h w_j\|^2\le C\ell_j,\qquad
 \|w_{j+1}-{\cal V}w_j\|\le C\sqrt{\ell_j}.
\]
Here T is the two-copy diagonal test in E3, and the last bound uses cancellation of the scalar phase in the rank-one matrix. The only tiny frequency in equal characters is zero, corresponding precisely to \(N^{-1/2}I\), whose overlap with \(w_j\) is \(\|v_j\|^2/\sqrt N\). Thus
\(\|(I-P_s)w_j\|^2=(1-1/N)\|v_j\|^4\).
If the output norm after b dates were \(\ge1-c/\log N\), this quantity would exceed .9 throughout for large N. The same telescoping contradiction as in E3 now applies to this single sequence of matrices, using (E2) and the three displayed bounds. This proves the first-singular-value estimate. No uniform lower bound on the mask at the moving center was needed.

## E5. Retained words, physical sums and imprimitive slices

For words missing at most \(m/(4b)\) dates, at least \(m/(2b)\) disjoint b-blocks are fully retained. All other factors are contractions. In one copy, multiply the operator-norm bounds and then pay dimension N for the trace. Apply R6 and R9–R11 of the synchronized note (its numbered formulas), with squarefree parameter 2. The remaining tail costs \(O(N2^{-m/(4b)})\|D\|_{\mathcal A_m}\), proving (E1). In two copies take the second exterior power: a retained block has exterior norm \(s_1s_2\le1-\delta\). Hence \(s_2\) of the whole product is at most \((1-\delta)^{m/(4b)}\), and singular-value truncation costs at most \(N^2\) times this in trace norm. This proves the retained-word assertions. They do not assert that the surviving direction is the identity at arbitrary characters.

For coupled masks fix an imprimitive first point. The second-root sum obeys (E1) uniformly, with \(D\) restricted to that slice at no greater Fourier norm. Sum using the bounded total first-root imprimitive absolute mass from R7. The opposite slice is identical. To handle their intersection in inclusion–exclusion, its **absolute** mass is \(O(e^{-c'm})\|D\|_{\mathcal A_m}\). Indeed for imprimitive points with a proper period \(d\mid m\), the pointwise weight is bounded by \(C e^{-(m/2d)S_d\phi}\) in R's conventions. If \(d<m/2\), use \(\inf\phi>0\), the bounded pressure-normalized sum at d and \(m/2-d\ge m/6\). At \(d=m/2\) it is bounded by a constant times the area Gibbs weight. For this last population apply R7's disjoint-word proof with a single moving target at each date: a window passing a small-radius test is included in a ball twice the radius, of stationary area \(O(r_0^2)\). Choose fixed \(r_0\) small, then a fixed window length and at least \(c' d\) disjoint windows not crossing the seam. By the Gibbs product upper bound, passing half or more costs \(O(e^{-c''d})\) after the subset union bound. Otherwise the product of masks costs \(O(e^{-c''d})\) in absolute value. This is uniform in the fixed other root; its bounded total imprimitive mass completes the argument. The same-orbit terms apart from the appropriate diagonal are already exponentially suppressed by R7.

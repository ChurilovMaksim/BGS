# Exact bivariate triangular R kernel and holomorphic scaled-marker deletion of the actual phase-cap class

**Companion to d0d0adbe.** The same actual selected all-upper W6 canonical integer-area phase-cap library has \(o(1)\) absolute output coefficient mass throughout every fixed Heisenberg band, uniformly for **independent complex scaled numerator markers** \(T=e^{z/N},S=e^{w/N}\) on compact \(z,w\) sets, and for all fixed scaled Euler derivatives in those two markers. No marker symmetrization is needed. The key is that true self-inversive triangular reflection swaps the two degrees, so the exact reindexing used for the common-radius formula in d0d0adbe actually preserves each individual reindexed degree. A reflection without the swap would give a different kernel and need not enjoy this property. This is a general exact finite bivariate algebra identity plus the same actual selected physical library, not the full neutral/multipoint ratio hierarchy or a claim that the generic unmatched sector vanishes.

## 1. Exact general two-variable value kernel

Keep \(H_N\) and universal \(R(x,T,S)=(1-xT)(1-xS)/[(1-x)(1-xTS)]\) of TRACE1210. Let \(P=T^AS^B,\ Z=TS,\ g=N-A-B\). For all nonnegative integers \(A,B\le p\) and all complex \(T,S\), the exact finite output coefficient is
\[
 [x^m]H_N(x^pT^AS^BR)=
 \begin{cases}
 P\left({\bf1}_{m=p}+(1-T)(1-S)
           \displaystyle\sum_{n=0}^{\min(m-p-1,g-1)} Z^n\right), &g\ge1,\\
 P{\bf1}_{m\ge p}, &g=0,\\
 0, &g<0.
 \end{cases}                                                     \tag{1}
\]
The sum is empty if its upper bound negative. Equality is a polynomial identity, not requiring a positive radius nor absolute convergence on a boundary circle.

Proof: expand R as in d0d0adbe; in row n with \(\alpha,\beta\in\{0,1\}\), \(\delta=\alpha+\beta\), the direct source degrees are \(A+n+\alpha,B+n+\beta\). Reflection when \(2n+\delta<g\) replaces these by
\[
 (N-B-n-\beta,\; N-A-n-\alpha)
      =(A+n'+\alpha,\; B+n'+\beta),\qquad n'=g-n-\delta.
\]
This is individual equality of both degrees, not merely equality of their sum; in particular the prefactor is P on both branches. Reindexing reflected output lower clock gives \(m\ge p+n'+1\), and its new condition \(2n'+\delta>g\), \(n'\le g-\delta\). Direct plus reflection thus enumerate one copy of each nonnegative row index up to \(g-\delta\) with that lower clock, both signs unchanged. Four terms for \(n\le g-2\) give \(P Z^n(1-T)(1-S)\). At \(n=g-1\) the three terms give \(P Z^{g-1}(1-T)(1-S)-P Z^g\); row \(n=g\) gives only \(P Z^g\). At \(m=p+g\) the missing \(P Z^g\) is supplied exactly by the reflected **constant** monomial, whose two degrees are \(N-B=A+g,N-A=B+g\). For every \(m\ge p+g+1\) the sole last row supplies it instead. Direct constant is \(P{\bf1}_{m=p}\). For g=0 only direct constant and direct \(n=0,\alpha=\beta=0\) survive, and g<0 none. This proves (1), including g=1. In particular (1) differentiates in any marker variables independently; one needs no special complex-conjugate marker averaging. The mixed first Euler coefficient reduces to TRACE1210(D) on T=S=1.

## 2. Uniform complex scaled marker bound, actual full matched completion and Cauchy

Fix B0>0, compact bidisk \(|z|,|w|\le K<\infty\), \(T=e^{z/N},S=e^{w/N}\), \(M=\lfloor B_0N\rfloor\). For every raw monomial and original matched R completion, (1) gives
\[
 \sup_{|z|,|w|\le K}\sum_{m=0}^M
      \left|[x^m]H_N(x^pT^AS^BR)\right|
 \le C_{K,B_0}({\bf1}_{A+B<N}+N{\bf1}_{A+B=N}).                  \tag{2}
\]
Indeed on an admitted monomial A+B\(\le N\) so \(|P|\le e^K\); \(|Z|^n\le e^{2K}\) for n≤N; \(|(1-T)(1-S)|=O_K(N^{-2})\); at most N complete terms per output and at most \(O(N)\) outputs. Equality shell is solely P step. There is no need to appeal to positivity at complex markers.

Apply the full triangular phase-cap physical proof d0d0adbe §§2–4 unchanged using (2): exact actual common matched factor \(R A_N\) with uniform truncated \(\ell^1\) norm for \(A_N=L_{light}\exp E_{heavy}\), positive marker-shell N norm O(N^-2), every actual own-target corrected quotient as nonnegative degree-shift defect series, and canonical per-fixed-schedule integrated signed gain \(C^kN^{-k-c_0k}\) after chart sum. All nonempty physical defect selections have additional \(O_D(N^{-D})\) for any fixed D. The transposition free-base chart sum is still performed before modulus. Every leading first-marker subset has homogeneous degree sum \(\sum_i c_i d_i\), \(c_i\in\{0,1,2\}\); equality shell after an actual \(A_N\) monomial is a one-duration hyperplane when any \(c_i>0\), exact count at most \(\binom M{k-1}\), otherwise entirely spectator-only O(N^-2). Worst O(N) defect shell paid by (4) of d0d0adbe, no homogeneous assumption on the actual higher-lap correction. This is the identical count (6)–(7) with constants depending on K. It holds uniformly in all complex compact markers, since the finite triangle has no larger kernel norm there. Hence the selected actual completed germ \(F_N^{cap}\) satisfies
\[
 \sup_{|z|,|w|\le K}\sum_{m=0}^M
 |[x^m](H_N F_N^{cap})(x,e^{z/N},e^{w/N})|=o(1).                \tag{3}
\]
All exponents after projection are finite nonnegative integers, so for each m this scaled-marker coefficient is entire in z,w. Apply Cauchy on the product of fixed circumferences of radius \(\epsilon>0\) about any \((z,w)\) in a compact smaller bidisk, integrate coefficientwise then sum absolute values. Uniform bound (3) on larger bidisk gives for every fixed \(r,s\ge0\)
\[
 \sup_{|z|,|w|\le K}\sum_{m=0}^M
 \left|\partial_z^r\partial_w^s
     [x^m](H_N F_N^{cap})(x,e^{z/N},e^{w/N})\right|=o(1).
\]
Here the derivative exactly equals \(N^{-(r+s)} D_T^rD_S^s\) evaluated at the same scaled markers, because \(\partial_z T^j=(j/N)T^j\), with no asymptotic chain-rule approximation. Any uniformly bounded additional clock weights preserve all these statements; e.g. fixed denominator scaling and canonical mixed energy are included. No random phases, conjugation averaging, equality-seam removal, or full-germ positivity used. This is a broad holomorphic two-marker deletion for the actual selected class only. It retains all previous physical limitations and does not by itself prove general native weak local spectra/Sine₂.

**Important convention:** the exact equality of individual degrees relies on the true swapped self-inverse map \((r,s)\mapsto(N-s,N-r)\). If one erroneously used an unswapped map, reindexing would interchange the prefactor and make the above uniform bivariate statement unproved. The literal model uses the swapped map, so this obstruction is absent.

# Actual two-translation defect at typical long separations

**Claim:** `BGS-TRACE-1088`.

Use the original \(U_N=K_NM_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\). Write \(q_m=\operatorname{tr}_N(U_N^m)\), \(B_{N,z}=K_zK_N^*\) for the actual translated midpoint kick product, and \(b_{N,z}=\operatorname{tr}_N B_{N,z}\). For two fixed bounded quantum labels \(v,w\), including either adjacent coordinate label, put \(C_v=B_{N,v/N}-b_{N,v/N}I\) and define \(C_w\) likewise. The exact ordered trace with two physical defects at separation \(d\) is
\[
  T_m(d;v,w)
       =\operatorname{tr}_N(B_{N,v/N}U_N^dB_{N,w/N}U_N^{m-d}).
\]
For \(1\le d\le m-1\) this is the ordered literal product with two distinct replacement dates. At the endpoints the insertions are algebraically co-located; multiplication defines the trace for all signed integers \(m,d\). It has a uniform typical-long-separation factorization:
\[
 \sup_{m,d_0\in\mathbb Z}
  \frac1h\sum_{d=d_0}^{d_0+h-1}
  \left|T_m(d;v,w)-b_{N,v/N}\,b_{N,w/N}\,q_m\right|^2
      \ll_{v,w,\tau} \frac1{\min(h,\log N)}
             \qquad(h\ge1).                              \tag{1}
\]
This covers intervals of physical Heisenberg separations regardless of location. For both fixed one-cell marks the two multipliers have nonzero limits near 1. Thus an absolute \(o(1)\) bound on the same long-interval mean square of \(T_m\) is **equivalent** to \(q_m=o(1)\), for a sequence \(m=m_N\), \(h=h_N\to\infty\). It does not give smallness at an individual specified separation, including a Pell separation.

## Proof

The exact algebraic centering gives
\[
 T_m(d)-b_v b_wq_m
    =b_v\operatorname{tr}_N(C_w U^m)+b_w\operatorname{tr}_N(C_v U^m)
       + \operatorname{tr}_N(C_v\,\operatorname{Ad}(U)^d(C_w)\,U^m).
                                                               \tag{2}
\]
The two scalar centered traces are \(O_{v,w,\tau}((\log N)^{-1/2})\) uniformly m by the established literal one-defect profile and the centered log-time commutant projection. In that proof each \(C_v\) has the normalized, fixed smooth centered principal symbol
\(c_v=e^{ib_{0,v}}-\int e^{ib_{0,v}}\) and an operator-norm \(O_{v,\tau}(N^{-1})\) remainder from the actual interaction derivative at a bounded quantum displacement. The original Anosov map has exponential fixed Hölder correlations. Log-time Egorov with a sufficiently small fixed \(c_*>0\) therefore gives
\[
 |\operatorname{tr}_N(C_v^*\, \operatorname{Ad}(U)^r C_v)|
 \le C_{v,\tau}e^{-c'_\tau |r|}+C_{v,\tau}N^{-\eta}
       \qquad(|r|\le c_*\log N),                              \tag{3}
\]
with analogous estimates for \(w\) and for the adjoint marks. All times entering matrix-symbol substitution in (3) are within this corridor; no physical long-time Egorov is used.

On the doubled Hilbert space put \(V=U\otimes\bar U\), \(A=C_v\otimes\overline{C_v}\), \(B=C_w\otimes\overline{C_w}\), \(W=U^m\otimes\overline{U^m}\). Then exactly
\[
 G(d)=\left|\operatorname{tr}_N(C_v\operatorname{Ad}(U)^d(C_w)U^m)\right|^2
     =\operatorname{tr}_{N^2}(A\,\operatorname{Ad}(V)^d(B)\,W)\ge0 .
\]
Let \(L\le c_*\log N\) and \(S_L=L^{-1}\sum_{a=0}^{L-1}\operatorname{Ad}(V)^a\). Normalized HS norm of \(S_L B\) is \(O_{w,\tau}(L^{-1/2})\), since its squared expansion at lag r is exactly the square modulus of (3) for w, and the sum of those squares over \(|r|< L\) is bounded. The same holds for \(S_L A^*\) and, by invariance of \(W^*\) under \(\operatorname{Ad}(V)\), for \(S_L(A^*W^*)\). Constants are bounded independently of m. The triangular average
\[
 \sum_{|r|<L}\frac{L-|r|}{L^2}G(d_c+r)
   =\left\langle S_L(A^*W^*),\operatorname{Ad}(V)^{d_c}S_L B
     \right\rangle_{2,N^2}
\]
(up to the equivalent shift convention for \(S_L\)), hence its absolute value is \(O_{v,w,\tau}(L^{-1})\). Here \(\langle X,Y\rangle=\operatorname{tr}_{N^2}(X^*Y)\); cyclicity puts the test \(A^*W^*\) on the first input, and \(S_L^*S_L\) has exactly the displayed symmetric triangle. Because \(G\ge0\), this majorizes \(c/L\) times the unweighted sum on the middle half, regardless of the central shift \(d_c\). Use one triangle for an interval with \(h\) below a constant multiple of \(\log N\), and cover longer intervals by blocks of size comparable to \(\log N\) (the bound \(O(1)\) for the unweighted sum of the terminal block preserves the \(O(1/\log N)\) average). Combine (2) to get (1).

## High-conductor contrast and exact rare-separation identity

If one nonzero translation is fixed independently of d but varies with N with \(N d(z)\to\infty\), then the same positive Fejér argument gives \(o(1)\) absolute mean square for two defects whenever the separation interval length tends to infinity, uniformly in m and arbitrary fixed-across-d other mark with uniformly bounded operator norm. Indeed use the uncentered high-conductor \(B_{N,z}\). Its fixed nonzero quantum autocorrelations tend uniformly to zero by the actual translated relative map noncentrality and near-shift phase argument in the deterministic one-defect profile. Its doubled Cesàro block norm is then \(\limsup_N\le L^{-1/2}\) in norm at fixed L; the other mark has bounded norm and no dephasing is needed. Send first N and the interval length to infinity and then L to infinity. This case does not recover the one-cell endpoint: even the one-defect multiplier itself tends to zero at high conductor.

At the exact matched rare separation \(d=T\), set \(P=U^T\). The inverse mark \(B_v^*\) coincides with \(B_{N,-v/N}\) modulo \(O_{v,\tau}(N^{-1})\) since their fixed quantum-radius principal symbols are conjugate by real linearity of the shift derivative. For \(m=2T\), any exact unitary B satisfies the cyclic identity
\[
 \operatorname{tr}_N(BP B^*P)-q_{2T}
      =\tfrac12\operatorname{tr}_N([B,P][B^*,P]).
\]
In particular a nearly scalar Pell \(P\) makes that difference small, not the trace itself. This shows why pair-color phase variation, exact rare separation, or small \(q_d,q_{m-d}\) on typical clocks do not independently eliminate the marked trace. In an eigenbasis of U the marked observable is \(N^{-1}\sum_{a,b}(B_v)_{ab}(B_w)_{ba}e^{id(\theta_b-\theta_a)}e^{im\theta_a}\), so dephasing in the separation retains a diagonal term multiplied by the full return \(q_m\), rather than generating the product \(q_d q_{m-d}\). No literal unmarked asymptotic follows.


### Equivalent direct HS frame proof

At a physical pair of distinct dates take \(1\le d\le m-1\); \(d=0,m\) simply denotes the algebraic co-located expression. The Fejér argument applies uniformly through them. A shorter proof, independently noted in review, uses the single-space HS vectors \(\operatorname{Ad}(U)^d C_w\) for d in one interval of length \(L\le c_*\log N\). By (3), the absolute row sums of their Gram are \(O(1)\). The frame bound for the fixed test \((U^m C_v)^*\) gives an unweighted sum of the \(L\) terms \(G(d)\) at most \(O(1)\), uniformly m and in the interval shift. Cover general intervals exactly as above. If the moving mark (or the other mark after swapping the two by cycle reversal) is a high-conductor sequence fixed across d, its uncentered Gram tends to the identity on every fixed block length \(L\); send N and h to infinity first, then L to infinity. This gives the same high-conductor extension directly.

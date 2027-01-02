# Exact two-height positive Poisson Ward PDE, eliminating the common Hilbert gauge
This is a finite identity for the **global** Gaussian reflection generator, not a stationarity assertion. It reduces its signed mixed optical return terms, after the exact common-angle integration, to real positive Poisson fields and derivatives with respect to the two damping heights. It complements f6428b1a (actual full local soft swap screening), 58524398 (native optical algebra), and the actual soft outer field readout. It does not by itself remove the remaining local mixed scalar Hilbert-gauge replacement from f6428b1a.

## 1. Statement
For arbitrary unitary U of dimension N let D_b(θ)=det(I−e^(−b/N+iθ)U), 0<b<c, and
    F=e^(b−c)|D_b/D_c|² in [0,1], M(b,c)=E_θ F.
Use global Gaussian v=γ/√N with standard iid complex normal γ, and U_φ=e^(iφ vv*)U. Put W(θ)=E_γ [∂_φ² F(U_φ)|_(φ=0)]. There is an **exact** finite identity
    2 E_θ W = (∂_b²−∂_c²)M + (2/N)[(B_b−B+A)∂_b − (B_c−B−A)∂_c] M,       (1)
where
    A=coth((c−b)/(2N)), B=coth((b+c)/(2N)), B_b=coth(b/N), B_c=coth(c/N).
Thus the limiting differential operator has coefficients
    2/b−4/(b+c)+4/(c−b),
    −2/c+4/(b+c)+4/(c−b)
in front of ∂_b and ∂_c respectively. The normalization is for raw Gaussian; normalized Haar sphere second derivative differs by exactly N/(N+1).

## 2. Eliminate scalar gauge by common-angle stationarity
Let R_b=(I−e^(−b/N+iθ)U)^−1−I. In the U eigenbasis write L_(b,j)=1+2(R_b)_j=P_(b,j)+iQ_(b,j), and denote their normalized sum by L_b=P_b+iQ_b. Then P_b is the positive normalized Poisson field. Put r_b=Tr R_b/N and d=r_b−r_c=(L_b−L_c)/2, Δ=R_b−R_c.
The exact Gaussian Wick expression 58524398 at C=I reads
    W/(2F)=|d|²+Re[(1+2r_c)d]
      + N^-2 Σ_j [|Δ_j|²+Re((1+2(R_c)_j)Δ_j)].
Here the C²Δ term has **not** been discarded; it completes the single-index linear factor in the swap part.
The scalar first line equals
    (1/4)[P_b²−P_c²+(Q_b−Q_c)²−2Q_c(Q_b−Q_c)].
Exactly ∂_θF=N F(Q_b−Q_c). Twice ordinary periodic integration by parts gives
    E F[(Q_b−Q_c)²−2Q_c(Q_b−Q_c)]
     = E F(3∂_θQ_c−∂_θQ_b)/N .
No gauge cutoff, density/UI or independence is used; all functions are smooth for b,c>0 at fixed N.

## 3. Exact same-index optical swap completion
At a single eigenphase put p=P_(b,j), q=Q_(b,j), P=P_(c,j), Q=Q_(c,j). For brevity d_θ denotes ∂_θ. The identities
    L_(b,j) L_(c,j)=1+A(L_(b,j)−L_(c,j)),
    L_(b,j) overline(L_(c,j))=−1+B(L_(b,j)+overline(L_(c,j)))
follow by direct rational multiplication (the second uses the same circle angle). Also d_θ Q_(b,j)=Re[(L_(b,j)²−1)/2] and |L_(b,j)|²=−1+2B_b p, hence
    p²=B_b p+d_θ q,
    q²=−1+B_b p−d_θ q,
    qQ=[−2+B(p+P)−A(p−P)]/2.
Substitute into
    p²−P²+(q−Q)²−2Q(q−Q)
      = 2(B_b−B+A)p+2(B_c−B−A)P−4 d_θ Q.
The second line of W/(2F) is its sum divided by 4N². Combining with §2 gives
    E W=(1/2) E F[
      P_b²−P_c²−(∂_θ Q_b+∂_θ Q_c)/N
      +(2/N)((B_b−B+A)P_b+(B_c−B−A)P_c)] .
Cauchy–Riemann for e^(−b/N+iθ) gives −∂_θ Q_b/N=∂_b P_b, likewise c.
Finally ∂_b F=F P_b and ∂_c F=−F P_c, so
    (∂_b²−∂_c²)M=E F(P_b²−P_c²+∂_bP_b+∂_cP_c).
This proves (1), including all finite normalization factors.

## 4. Positive real readout and scope
At fixed b,c interior with b<c, log F=−∫_b^c P_s ds. Pointwise P_s at different heights over a fixed compact positive interval are uniformly comparable, directly from the Poisson formula. Hence F≤exp(−κ P_b) and also F≤exp(−κ'P_c) with strictly positive constants independent of N, while |∂_b P_b|≤C_b P_b and similarly c. All terms on the right of (1) are therefore uniformly integrable bounded local functions of the **positive** fields (indeed pointwise uniformly bounded for b,c fixed). The actual soft outer positive field readout f45bf6b0 can replace each of these fields, at finitely many fixed heights, in such bounded tests. The height derivatives can also be approximated uniformly under F by fixed finite differences and then by the readout, using |∂_b²P_b|≤C_b P_b within a compact positive height window and this exponential suppression. Similarly F is approximated by exponentials of Riemann sums of the positive fields using the derivative bound on P_s, comparability in height, and uniform suppression.

Thus the **global** Ward condition is exactly a two-height scalar PDE with no common imaginary Hilbert gauge, and is expressible using only actual soft outer positive field diagnostics. This is not a proof of native reflection stationarity: the local optical derivation f6428b1a has a residual mixed scalar Hilbert term before global screening, and even global PDE vanishing requires actual signed phase dynamics. The clock and clustered comparator still prevent deducing (1)'s zero right side from relative QE, weak matching, or positivity alone. No Sine₂/J₂ claim.

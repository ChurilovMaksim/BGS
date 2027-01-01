# Universal positive attenuation inverse determinant cap, including noncommuting monotone apertures

**Scope.** Strengthens the exact soft-return positive attenuation setting of `general_soft_Husimi_induced_return_Schur_and_Hardy_log_energy_cap.md`. The rank-one positive-real log germ already occurs in sharp aperture TRACE1869; we use its lower real part with the attenuation strength, telescope arbitrary positive soft apertures, and extend to monotone noncommuting apertures. This bounds the complete inverse determinant ratio (a signed fermionic induced determinant), not both ratio directions, complex color values, or any separate geometric W6 coefficient family.

## 1. Complete signed inverse ratio for arbitrary positive attenuation

If $A$ is a finite contraction, $P=vv^*$ a rank-one orthogonal projection, and $0\le e\le1$, the determinant lemma and the positive-real Cayley transform give
$$\frac{\det(I-z(I-eP)A)}{\det(I-zA)}=1-e+e\langle v,(I-zA)^{-1}v\rangle,\quad \Re(\cdots)\ge1-e/2,$$
for $|z|<1$. In particular the *inverse* ratio has modulus at most $(1-e/2)^{-1}\le2^e$, the last inequality the convex chord bound $-\log(1-e/2)\le e\log2$.

For arbitrary $0\le E\le I$ diagonalize $E=\sum_j e_j P_j$, and successively apply these rank-one attenuation factors to a contraction $A$. All intermediate operators remain contractions and their product attenuation is $Q=I-E$. Exact determinant ratios telescope, yielding
$$\boxed{|\det(I-zA)/\det(I-zQA)|\le2^{\operatorname{Tr}E}\quad(|z|<1).}$$
For unitary $A=U$ the ratio is precisely $\det(I-\mathcal R_E(z))$, with the exact positive soft first-return determinant of the previous source. Thus its entire signed determinant (not just logarithm) has an absolute $H^\infty$ cap $\exp(C\operatorname{Tr}E)$; if $\operatorname{Tr}E=o(\log N)$ this is $N^{o(1)}$. This is a genuine all-coefficient analytic norm on the induced determinant. It gives no corresponding bound on $\det(I-zQA)/\det(I-zA)$, whose boundary poles can be arbitrarily large, nor on an unnormalized classical absolute trajectory sum.

## 2. Positive monotone comparison with genuinely noncommuting apertures

For any unitary (indeed contraction) $U$ and two positive apertures $0\le E_t\le E\le I$ in Loewner order, set $Q_t=I-E_t$, $Q=I-E$, so $0\le Q\le Q_t\le I$. Then
$$\boxed{|\det(I-zQ_t U)/\det(I-zQU)|\le 2^{\operatorname{Tr}E}.}$$
No commutativity of $E_t,E$ is assumed. Suppose first $Q_t>0$, set $A_t=Q_t^{1/2}UQ_t^{1/2}$ and $C=Q^{1/2}Q_t^{-1/2}$. Both are contractions since $C^*C=Q_t^{-1/2}Q Q_t^{-1/2}\le I$. By Sylvester,
$$\det(I-zQ_t U)=\det(I-zA_t),\qquad \det(I-zQU)=\det(I-z C A_t C^*)=\det(I-z C^*C A_t).$$
Apply §1 to the positive relative attenuation $E_{\rm rel}=I-C^*C=Q_t^{-1/2}(E-E_t)Q_t^{-1/2}$. In the eigenbasis of $E_t$ with eigenvalues $t_j<1$ and diagonal $e_j=\langle v_j,E v_j\rangle\in[t_j,1]$,
$$\operatorname{Tr}E_{\rm rel}=\sum_j\frac{e_j-t_j}{1-t_j}\le\sum_j e_j=\operatorname{Tr}E,$$
because $e_j-t_j\le e_j(1-t_j)$ by $t_j(1-e_j)\ge0$. For singular $Q_t$, replace both apertures by $(1-\eta)$ times themselves and let $\eta\downarrow0$, preserving order and the bound, using continuity and zero-free determinants on the interior disk.

In particular for positive soft POVM colors $E=\sum_j E_j\le I$ and real unblocking coefficients $0\le t_j\le1$, the partially restored operator $B(t)=I-\sum_j(1-t_j)E_j$ satisfies
$$|\det(I-zB(t)U)/\det(I-z(I-E)U)|\le2^{\operatorname{Tr}E}.$$
This is the positive-parameter complete induced determinant bound. It may aid real attenuation comparison, but is not a multivariate complex Cauchy bound. The separate effective-rank Hardy cap for complex colors is genuinely different.

## 3. Sharp scope obstruction for complex colors even at bounded trace

Take $U=I_N$, $E=\epsilon I_N$ with $\epsilon=1/N$, so $\operatorname{Tr}E=1$. The single complex color $t=i$ gives contraction $B=I-\epsilon(1-i)I$. Choose $z=(1-\epsilon^2)e^{-2i\epsilon}$ strictly inside the disk. Then the scalar inverse *original* determinant ratio satisfies
$$\left|\frac{1-z}{1-z(1-\epsilon+i\epsilon)}\right|\longrightarrow\frac2{\sqrt2}=\sqrt2$$
by first-order Taylor expansion. The corresponding determinant modulus tends exponentially to infinity (at least $c^N$ for some fixed $c>1$), in stark contrast to the uniform trace-one positive attenuation cap. This already rules out extension to arbitrary complex unit-disk color parameters even if the full aperture trace is bounded. It does not contradict the square-root/rank Hardy log bound: here the aperture is full-rank and $\operatorname{Tr}\sqrt E=\sqrt N$.

An analogous obstruction for the induced ratio relative to the fully blocked $Q$ is $U=I$, $E=\epsilon I$, $t=-1$: the scalar return $\mathcal R_E(z)=\epsilon z/(1-(1-\epsilon)z)$ tends to one as real $z\uparrow1$, so $\det(I+\mathcal R_E(z))$ tends to $2^N$. Again $\operatorname{Tr}E$ can be one. No counterexample to the actual native map is asserted; these are exact general finite-matrix boundary controls.

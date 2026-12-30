# The actual static exterior transfers the positive cubic Ward quota through its one-body partial trace

**Native statement.** On the unchanged $N=41^n$, zero-twist, literal $U_N=e^{iN10^{-80}A_N}M_N$, use the actual centered diagonal generator aperture and the exact fixed static scattering operator of TRACE-1548 at carrier one. We restore its scalar block as the identity on the scalar line, so the exact full $Q=\operatorname{Ad} U_N=U_N\otimes\bar U_N$ has the splitting $P\oplus E$, where $P$ is the orthogonal centered diagonal projector of dimension $N-1$ and $E=I-P$ includes the scalar. Use normalized Hilbert--Schmidt norm on the one-body Hilbert space, and ordinary traces and Hilbert--Schmidt norm on the full two-leg space. The static exterior $W$ on E, including its scalar restoration, is the actual unitary $D+C(I-A)^{-1}B$ of that theorem (block notation below); it need not be an adjoint of any manufactured one-body propagator. Put $K_Y(r)=(1-r^2)(I-rY)^{-1}(I-rY)^{-*}$ for a unitary Y, with $K_W$ embedded by zero on P, and $\Lambda=\operatorname{Tr}_{\bar{\mathbb C^N}}/N$ the normalized physical partial trace. Define
\[
        C_Q(r)=\Lambda(K_Q(r)),\qquad C_W(r)=\Lambda(EK_W(r)E).
\]
For $1/2\le r<1$ and $h=1-r$, write $e_N(r)=C\sqrt{h+1/\log N}/(hN)$ (absolute constant allowed to depend on the fixed native map). Then the **whole positive partial traces** satisfy
\[
 \begin{split}
 \|C_Q(r)-C_W(r)\|_{2,N}
     &\le e_N(r)+2\sqrt{e_N(r)\|C_W(r)\|_{2,N}},\\
 \|C_Q(r)-C_W(r)\|_{2,N}
     &\le e_N(r)+2\sqrt{e_N(r)\|C_Q(r)\|_{2,N}}.                  \tag{1}
 \end{split}
\]
In particular
\[
 \left|\sqrt{\|C_Q(r)\|_{2,N}}-\sqrt{\|C_W(r)\|_{2,N}}\right|\le\sqrt{e_N(r)}.              \tag{2}
\]
At every fixed $a>0$, set $r=e^{-2a/N}$; then $e_N(r)=O_a((\log N)^{-1/2})$. Boundedness of either positive partial-trace HS norm is equivalent to boundedness of the other, and when bounded the norms squared differ by $o(1)$. Thus by the exact positive Poisson cubic/one-body-excess comparison, the actual unmarked combined Ward cubic quota (a fixed-then-large bound $\limsup_N E X_{e^{-a/N}}^3\le1+C/a^2$ for all fixed $a\ge a_0$) holds if and only if
\[
 \limsup_{N\to\infty}(\|C_W(e^{-2a/N})\|_{2,N}^2-1)\le C'/a^2\quad\text{for every fixed }a\ge a_0,      \tag{3}
\]
up to absolute constants between C and C'. This extends the prior actual static exterior transfer, which bounded only **scalar** Poisson trace differences and the full signed band ratios. No actual upper bound on (3) is proved. In particular neither the uniform cubic equality profile, its marked Ward versions, nor the literal BGS law follows from (1) alone. The transfer uses the special flat partial trace of the real native aperture, not an arbitrary rank-(N−1) deletion.

## 1. Physical inputs and an exact flat partial-trace bound

In the orthonormal generator basis $\psi_j$, the full diagonal projector on the operator Hilbert space is $\sum_j |\psi_j\otimes\bar\psi_j\rangle\langle\psi_j\otimes\bar\psi_j|$, whose ordinary physical partial trace is $I$. Subtracting the normalized operator-identity line (partial trace $I/N$) gives exactly
\[
       \operatorname{Tr}_{2}P=(1-1/N)I,\qquad
       \operatorname{Tr}_{2}(Q^m P Q^{-m})=(1-1/N)I\quad(m\in\mathbb Z).       \tag{4}
\]
The second follows because $Q^m=U_N^m\otimes\bar U_N^m$ is a product of the actual one-body propagators. This is the flat **projection partial trace**, not a claim that the actual Floquet individual eigenstates are flat.

Use the original TRACE-1548 input $\|A\|\le\rho<1$ on P (matrix blocks of Q in the P,E splitting), and its actual uniform aggregate spectral-arc bound $\mu(J)=\operatorname{Tr}(P E_Q(J)P)\le C N(|J|+1/\log N)$. Restoring the scalar changes neither since scalar is orthogonal to P. Write $R_Q=(I-rQ)^{-1}$ and $Z=h R_Q P=h\sum_{m\ge0}r^m Q^m P$. The exact positive angular dyadic bound from this aggregate arc estimate is
\[
 J_h:=\|Z\|_{\rm HS}^2=\operatorname{Tr}(P h^2|I-rQ|^{-2}P)
         \le C N(h+1/\log N).                                           \tag{5}
\]
Indeed on dyadic shells $|phi|\asymp2^j h$ the scalar multiplier $h^2/|1-re^{i\phi}|^2$ is $O(2^{-2j})$, and the arc estimate sums to (5); no unweighted near-phase rank bound is used.

Because $h\sum r^m=1$, the Hilbert-space convex squared-norm inequality gives
\[
 ZZ^*\le h\sum_{m\ge0}r^m Q^m P Q^{-m},\qquad \|Z\|\le1.
\]
Taking partial trace and applying (4) yields $\operatorname{Tr}_{2}(ZZ^*)\le I$. For its exterior compression use $E=I-P$ and the elementary positive inequality $EYE\le2Y+2PYP$ for $Y\ge0$ (vector squared-norm triangle with $Y^{1/2}$). Since $ZZ^*\le I$, this gives
\[
 \operatorname{Tr}_{2}(E ZZ^* E)\le4I,\qquad
             \operatorname{Tr}(E ZZ^* E)\le J_h.                        \tag{6}
\]
Both (5) and (6) are actual estimates. The former tracks angular response; the latter tracks physical tensor flatness, and neither alone would control the required normalized HS excess.

## 2. Exact rank-factor resolvent identity and positive matrix error

Write $Q=\begin{pmatrix}A&B\\C&D\end{pmatrix}$, $X=(I-A)^{-1}B:E\to P$, so $\|X\|\le(1-\rho)^{-1}$, and $W=D+CX$ is unitary by the standard static graph identity. For $Q_0=I_P\oplus W$ the exact TRACE-1548 rank factor reads
\[
    Q-Q_0=(Q-I)P[\,I_P,-X\,],                                         \tag{7}
\]
where $[I_P,-X]$ maps the full splitting to P. Put $R_{Q_0}=(I-rQ_0)^{-1}$, $R_W=(I-rW)^{-1}$ embedded on E. The ordinary resolvent identity together with $r R_Q (Q-I)=hR_Q-I$ gives
\[
 R_{Q_0}-R_Q=(I-hR_Q)P[\,I_P,-X\,]R_{Q_0},\qquad
 R_W-E R_Q E=h E R_Q P X R_W.                                          \tag{8}
\]
The second identity follows by compressing the first to E on both sides: $E(I-h R_Q)P=-h E R_Q P$ and $[I_P,-X]R_{Q_0}E=-X R_W$. Thus (8) uses the **true** static W, never a damped replacement. Set $L_Q=\sqrt{1-r^2} R_Q$, $L_W=\sqrt{1-r^2}R_W$ embedded, and $F=L_Q-L_W$. Its exact sum is
\[
 F=P L_Q+ E L_Q P- E Z X L_W.                                          \tag{9}
\]
For the three displayed terms $F_j$, we bound the positive one-body operators $Y_j=\Lambda(F_jF_j^*)$ both in op norm and normalized trace:
\[
       \|Y_j\|\le\frac C{hN},\qquad
       \operatorname{tr}_N Y_j\le\frac{C(h+1/\log N)}{hN}.              \tag{10}
\]
For the first, $F_1F_1^*=P K_Q P\le ((1+r)/h)P$, then apply (4). Its trace is $(1-r^2)J_h/h^2$. For the second, $F_2F_2^*=(1-r^2)E ZZ^*E/h^2$; apply (5),(6). For the third, unitarity of W gives $L_W L_W^*\le ((1+r)/h)E$, and hence $F_3F_3^*\le C h^{-1} E ZZ^*E$ by the actual op bound on X, so apply (5),(6) again. The normalized one-body trace of $\Lambda(Y)$ for any full two-leg $Y$ is $\operatorname{Tr}Y/N^2$. This supplies the precise scale in the second inequality of (10). All operator inequalities are on the full physical two-leg space before its partial trace; no use of phase matching of exterior eigenvectors is made.

Since $FF^*\le3\sum_jF_jF_j^*$, taking the positive partial trace and then using (10) gives for $Y=\Lambda(FF^*)\ge0$,
\[
 \|Y\|_{2,N}^2\le \|Y\|\operatorname{tr}_N Y
         \le \frac{C(h+1/\log N)}{h^2N^2}.                              \tag{11}
\]
Choose the constant in $e_N(r)$ so $\|Y\|_{2,N}\le e_N(r)$ uniformly.

## 3. Complete positivity gives the normalized HS comparison

Because $L_Q=L_W+F$ and $C_W=\Lambda(L_WL_W^*)$, we have
\[
 C_Q-C_W=Y+\Lambda(F L_W^*)+\Lambda(L_W F^*).
\]
The 2-by-2 block matrix with entries $FF^*,FL_W^*,L_WF^*,L_WL_W^*$ is PSD. The normalized partial trace $\Lambda$ is completely positive, so applying it entrywise gives a PSD block with diagonal Y and $C_W$. Its cross entry is $Y^{1/2}T C_W^{1/2}$ for some contraction T (the usual block Cauchy--Schwarz factorization; regularize the positive diagonal blocks by a vanishing scalar if singular). Schatten Hölder in normalized norms yields
\[
 \|\Lambda(F L_W^*)\|_{2,N}\le \|Y^{1/2}\|_{4,N}\|C_W^{1/2}\|_{4,N}
     =\sqrt{\|Y\|_{2,N}\|C_W\|_{2,N}}.
\]
This and (11) prove the first line of (1). Express $L_W=L_Q-F$ instead to obtain the second. For $x=\|C_Q\|_{2,N}$, $y=\|C_W\|_{2,N}$, the reverse norm triangle and (1) imply $x\le(\sqrt y+\sqrt{e_N})^2$ and $y\le(\sqrt x+\sqrt{e_N})^2$, which is (2). In particular no circular a priori boundedness assumption was made in deriving this transfer.

At each fixed $a>0$, $hN\to2a$ and $e_N\to0$. Boundedness and asymptotic equality of the two squared norms follow, separately for every such width. Apply the prior positive cubic Palm/partial-trace comparison (the identity (6) in its own numbering), where $q=r$ here and the one-body Poisson density uses radius $\sqrt r=e^{-a/N}$. A fixed-then-large bound on either excess therefore gives the same on the other with identical limsup at each fixed a; then absolute constants relate it to the positive cubic excess. This proves (3). The actual static outside unitary W has known unistochastic mixing and several signed sparse-deletion theorems; none is silently promoted to the partial-trace norm bound. The present proof isolates the exact *positive* exterior observable needed for the unmarked cubic compactness step, not a native evaluation of it. Finite controls and Lean algebraic kernels are separate.

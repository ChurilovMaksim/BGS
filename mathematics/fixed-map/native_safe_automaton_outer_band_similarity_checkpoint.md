# Actual safe-run automaton retains a nearly identical physical outer band

This is a structural companion to the original corrected smooth-run Fredholm automaton and full Abel/Schur transfer. It is not a new scalar form-factor estimate. Use their unchanged TRACE-765 operator \(E_N\), actual marked lifts \(T_i=M_{\chi_{i,N}}E_N\), zero-color step \(F_0=E_N-\sum_iT_i\), and finite color run-safe generator \(\mathscr A\) on the state space \(0,(i,j)\), \(1\le j<r_i\). There are fixed finitely many disjoint apertures, and we take \(r_i=\lceil C_i\log N\rceil\) with sufficiently large fixed constants.

**Claim.** For any prescribed \(A>0\), these run lengths can be chosen so that the safe generator has exactly \(N\) outer eigenvalues (including algebraic multiplicity), all at radial distance \(O(N^{-2})\) from the unit circle, with its remaining spectrum in a fixed disk \(|\lambda|<\rho<1\). If \(\mathscr A_o\) denotes its outer spectral restriction and \(E_o\) the original \(N\)-dimensional outer restriction of \(E_N\), there is an explicit invertible identification \(J_s\) with
\[
 \|J_s\|+\|J_s^{-1}\|\le C_A\sqrt{\log N},\qquad
 \|J_s^{-1}\mathscr A_oJ_s-E_o\|\le C_A N^{-A}.
 \tag{1}
\]
In particular, choosing the arbitrary accuracy exponent to be at least 2, the conjugated safe outer restriction differs from the original \(U_N\) by \(O(N^{-2})\) in operator norm (after the original fixed-conditioned TRACE-765 identification), and differs from the corrected band by \(O(N^{1-A})\) in trace norm. This is actual finite-rank spectral persistence, not just a determinant comparison at radius \(e^{-a/N}\). It shows that the local run decay cannot itself create a global spectral gap of the complete no-run transfer.

## 1. Fixed contours, determinant count and polynomial resolvent

The original long marked lift theorem gives for each fixed color a block length \(t_{i,N}\le C_0\log N\) tending to infinity such that
\(\sup_{j<t_{i,N}}\|T_i^j\|\le C\), \(\|T_i^{t_{i,N}}\|\le C N^{-1/2}\), and \(\|T_i\|_1=O(N)\), all in the fixed-condition adapted Hilbert norm. Thus
\[
      \|T_i^j\|\le C(CN^{-1/2})^{\lfloor j/t_{i,N}\rfloor}.
\]
Choose fixed \(0<\delta<1/2\) so small that \(C_0\log(1+\delta)\le1/8\); put \(\rho=(1+\delta)^{-1}\). For every \(|z|\le1+\delta\), each complete block has norm at most \(CN^{-3/8}\) after weighting by \(|z|^{t_{i,N}}\); a residual block is bounded by \(CN^{1/8}\). It follows that \(\sum_{j\ge0}|z|^j\|T_i^j\|\le C(\log N)N^{1/8}=O(N^{1/4})\), and the all-\(T_i\) determinant has no zeros on this disk. Choosing \(r_i\) sufficiently long as a fixed multiple of \(\log N\), a final nuclear step gives for any prescribed fixed \(D>0\)
\[
 \sup_{|z|\le1+\delta}\|(zT_i)^{r_i}\|_1=O_D(N^{-D}).
 \tag{2}
\]
This choice is possible independently of the large duration constant, since \(\delta\) is fixed relative to the single complete block rate, not to \(r_i\).

The exact Fredholm automaton identity is
\[
 \det(I-z\mathscr A)\prod_i\det(I-zT_i)
 =\prod_i\det(I-(zT_i)^{r_i})
      \det(I-zE_N+\sum_i D_i(z)),\quad
 D_i(z)=(I-zT_i)(zT_i)^{r_i}(I-(zT_i)^{r_i})^{-1}.
\]
The perturbation has arbitrarily small nuclear norm by (2). The original outer band is similar with bounded condition number to \(U_N+O(N^{-2})\); its inverse is uniformly bounded as well, and its eigenvalues have radial distance \(O(N^{-2})\) from one by the norm and inverse-norm bounds. The inner spectral radius is at most \(1/2\) with uniformly decaying powers, by TRACE-765. Consequently \((I-zE_N)^{-1}\) is uniformly bounded on \(|z|=1+\delta\), by the unitary resolvent estimate and a Neumann perturbation on the outer band and the inner power series. It is \(O(N^2)\) on each circle \(|z|=1\pm C_2/N^2\), with \(C_2\) a sufficiently large fixed constant compared with the outer norm defect. The quotient of the displayed automaton determinant product by \(\det(I-zE_N)\) is therefore \(1+O(N^{-D+2})\) on all three circles, by the trace-class determinant estimate, increasing \(D\) if needed. Rouché's theorem applied to the entire determinant product counts exactly \(N\) zeros inside the fixed outer circle and the \(1+C_2/N^2\) circle, none inside the \(1-C_2/N^2\) circle. The all-\(T_i\) factors are nonzero there, so these counts belong to the safe generator. The inner roots of the original lift do not enter any of these contours. This proves the claimed spectral annulus and rank \(N\) of the safe outer projection.

We also need a norm bound on the safe resolvent on \(|\lambda|=\rho\), not merely its determinant. Retain the block notation of the exact Fredholm automaton proof: \(J\) its nilpotent same-color increment, \(V\) the sum of all state coordinates, \(V_i\) the color-coordinate sum, \(U_i\) the embedding of \(T_i\) into state \((i,1)\), \(U_0\) the embedding of \(F_0\) into state 0, \(U=U_0+\sum_iU_i\). Let \(z=\lambda^{-1}\), \(U_i'=(I-zJ)^{-1}U_i\), \(U'=(I-zJ)^{-1}U\), \(L=I+\sum_i zU_i'V_i\). The known factorization is
\[
    I-z\mathscr A=(I-zJ)L(I-z L^{-1}U'V).
\]
Since \(J^j\) is a direct-sum block shift with norm at most \(\max_i\|T_i^j\|\), the nilpotent resolvent is \(O(N^{1/4})\) on this contour by the preceding geometric block sum. Also all coordinate-sum operators have norms \(O(\sqrt{\log N})\), and \(U\) has norm \(O(1)\) since finitely many colors are fixed. In each color block Woodbury gives
\[
 L_i^{-1}=I-zU_i'(I+B_i)^{-1}V_i,\quad
 (I+B_i)^{-1}=(I-zT_i)(I-(zT_i)^{r_i})^{-1},
\]
where the latter is uniformly bounded by (2) and the bounded single step. Hence \(L^{-1}\) has norm \(O(N^{1/3})\). The inverse of the last factor is
\[
 I+zL^{-1}U'(I-zV L^{-1}U')^{-1}V.
\]
The effective inverse \((I-zV L^{-1}U')^{-1}=(I-zE_N+\sum_iD_i(z))^{-1}\) is uniformly bounded on the contour, by the original resolvent and (2). Combining the polynomial bounds (with, for example, the conservative bound \(CN^3\)) gives
\[
             \sup_{|\lambda|=\rho}\|(\lambda-\mathscr A)^{-1}\|
                    \le C N^3.
 \tag{3}
\]
The exponent can be fixed independently of the chosen long duration constants; the constants may depend on them, and all state dimensions grow only logarithmically in \(N\).

## 2. Explicit almost-intertwiner and exact safe band

Let \(\mathcal H_o=\operatorname{ran}\Pi_N\) be the original outer space with its inherited Hilbert norm. Identify its identity map into the full original space as the ordinary inclusion. The actual \(E_o\) is invertible, and \(\sup_{j\le \max_i r_i}\|E_o^{-j}\|\le C\): use the fixed-conditioned similarity to \(U_N+O(N^{-2})\), whose inverse powers are bounded by \((1-CN^{-2})^{-j}\). Define the block map \(J_0:\mathcal H_o\to\bigoplus_{\mathscr S}\mathcal H\) by
\[
 (J_0v)_0=F_0E_o^{-1}v,\qquad
 (J_0v)_{i,j}=T_i^j E_o^{-j}v-T_i^{j+1}E_o^{-j-1}v,
               \quad 1\le j<r_i.
 \tag{4}
\]
Every product here has the \(E_o^{-j}\) acting first in its own outer band; no commutation of \(E_N\) and \(T_i\) is used. Put \(D_*=\sum_iT_i^{r_i}E_o^{-r_i}\), a map from the original outer space into the full original space. By telescoping (4) and using \(F_0+\sum_iT_i=E_N\),
\[
 VJ_0=I-D_*,\qquad \|D_*\|=O_D(N^{-D}),
 \qquad \|J_0\|\le C\sqrt{\log N}.
 \tag{5}
\]
The last estimate follows from the uniform bounds for each \(T_i^j\) and \(E_o^{-j}\) up to the logarithmic state index.

A check of the actual transition rules proves
\[
              \|\mathscr A J_0-J_0 E_o\|=O_D(N^{-D}).
 \tag{6}
\]
Indeed the zero-state coordinate of this difference is \(-F_0D_*\). At first state of color \(i\), the \(\mathscr A\) input is \(T_i(VJ_0-V_iJ_0)\), and \(V_iJ_0=T_iE_o^{-1}-T_i^{r_i}E_o^{-r_i}\). Subtracting \((J_0 E_o)_{i,1}=T_i-T_i^2E_o^{-1}\) leaves \(-T_i\sum_{k\ne i}T_k^{r_k}E_o^{-r_k}\). Every coordinate \((i,j)\), \(j\ge2\), interwines exactly by the same-color increment. Only finitely many error coordinates occur, all bounded by long tail suppression (2). This proves (6).

Let \(P_s\) be the safe outer spectral projection, so \(I-P_s\) is the Riesz projection on the contour \(|\lambda|=\rho\) and \(\operatorname{rank}P_s=N\) by Section 1. The elementary resolvent difference identity applied to (6) is
\[
 (\lambda-\mathscr A)^{-1}J_0-J_0(\lambda-E_o)^{-1}
 =(\lambda-\mathscr A)^{-1}(\mathscr A J_0-J_0 E_o)(\lambda-E_o)^{-1}.
\]
On this contour the \(E_o\) resolvent is uniformly bounded and its integral is zero because its spectrum is entirely outside. Integrate and use (3) to obtain
\(\|(I-P_s)J_0\|=O_D(N^{3-D})\). Also \(\|P_s\|\le C N^3\) from the same contour. Thus the projected map \(J_s=P_sJ_0\) satisfies \(J_s=J_0+O_D(N^{3-D})\). By (5), \(VJ_s=I+o(1)\) as a map into the original space, since \(\|V\|=O(\sqrt{\log N})\). It follows that \(J_s\) is injective with inverse norm at most \(2\|V\|\) on its range, and since \(\operatorname{rank}P_s=N\) this range is the full safe outer space. Its own norm is \(O(\sqrt{\log N})\).

The outer restriction commutes with \(P_s\). Therefore
\[
 \|J_s^{-1}\mathscr A_oJ_s-E_o\|
 \le\|J_s^{-1}\|\|P_s\|\|\mathscr A J_0-J_0E_o\|
          =O_D(\sqrt{\log N}\,N^{3-D}).
\]
Taking \(D>A+4\) proves (1); the trace norm bound follows from its finite dimension \(N\). These estimates are directly compatible with the full Abel/Schur stability theorem of the transfer companion, now for the genuine finite safe outer band as well. In particular its finite Schur law is asymptotically indistinguishable from that of the actual physical \(U_N\), even though it need not itself have unitary eigenvalues.

This identifies exactly why removing long localized runs is not already radial tightness: it preserves nearly the entire physical exterior operator rather than producing a new spectral gap. A genuinely signed angular estimate on that retained band, rather than a stronger bound on the discarded \(T_i^{r_i}\) alone, remains necessary.

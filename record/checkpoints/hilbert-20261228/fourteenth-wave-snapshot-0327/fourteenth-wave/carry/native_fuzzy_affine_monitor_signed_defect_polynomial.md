# Actual fuzzy affine monitors: signed small-defect deletion without calendar entropy

**Scope.** This is a soft-monitor extension of the native arbitrary-phase triple gap (ninth wave) and varying-weight multishore gap (tenth wave), independent of the scalar marked information obstruction. It deletes actual signed sums with unknown violations of a prescribed affine relation calendar, but does not delete unrestricted records. The gain is that one sums all exact locations and values of the allowed defects before taking absolute values. In particular the admissible number of violations is of order $N^{1/3}$ (not just $N^{1/3}/\log N$ from a naive union).

## 1. Dimension-free hard-to-soft finite triple principle

Let $V$ be unitary on any finite Hilbert space, and $P_1,P_2,P_3$ be arbitrary orthogonal projections with
\[
        \|P_3VP_2VP_1V\|\le 1-g,\qquad 0<g\le1.
\]
For any commuting-at-the-same-date orthogonal coordinate filters $E_i$ (i.e. $E_iP_i=P_iE_i$), define the complex soft factors
\[
        T_i(z)=E_i(P_i+z(I-P_i))V,\qquad |z|\le1.
\]
Then
\[
         \boxed{\|T_3(z)T_2(z)T_1(z)\|
                            \le1-\frac{g}{12}(1-|z|).}\tag{1}
\]
The same conclusion holds with different $z_i$ and $|z_i|\le r\le1$, using $r$ on the right. No commutation of different-time projections or of $V$ with any projection is assumed.

**Proof.** Put $x_0=y_0=x$, $\|x\|=1$, and $x_i=T_i(z_i)x_{i-1}$, $y_i=P_iVy_{i-1}$. Let $B_i=E_iP_i$ and $\ell_i=\|(I-B_i)Vx_{i-1}\|$ for $i=1,2,3$. Since $B_i$, $E_i-B_i$, and $I-E_i$ are orthogonal projections resolving the identity, the exact loss of squared norm at this soft factor is at least $(1-r^2)\ell_i^2$. Also define $b_i=\|(I-P_i)Vy_{i-1}\|$. We compare the soft and hard paths using $\|x_i-P_iVx_{i-1}\|\le\ell_i$, because the difference is the sum of the orthogonal pieces $-(P_i-B_i)Vx_{i-1}$ and $z_i(E_i-B_i)Vx_{i-1}$. Induction by contraction of $P_iV$ gives $\|x_i-y_i\|\le\sum_{j\le i}\ell_j$. Hence $b_i\le\ell_i+\sum_{j<i}\ell_j$. Hard Pythagoras gives
\[
       g\le1-(1-g)^2\le1-\|y_3\|^2=\sum_{i=1}^3 b_i^2
          \le\sum_{i=1}^3 i\sum_{j\le i}\ell_j^2
          \le6\sum_{j=1}^3\ell_j^2.
\]
Summing the soft squared losses yields $1-\|x_3\|^2\ge(1-r^2)g/6$. Taking square roots via $\sqrt{1-u}\le1-u/2$ and using $1-r^2\ge1-r$ proves (1). In particular narrower same-date filters cannot defeat this loss. The argument works in any dimension, including rank-zero filters, and does not rely on positivity of matrix entries.

## 2. Actual physical affine relation calendars

Keep the literal native odd-dimensional $U_N$, $\tau=10^{-80}$, and $Q=\operatorname{Ad}U_N$ on the one-copy traceless Hilbert space $\mathcal K$ of dimension $D=N^2-1$. Use $r$ disjoint physical macroblocks of the same length $d\in[aN,bN]$ with arbitrary free seams, and $V=Q^{\otimes r}$. Here $r=2$ uses the established two-shore relative offset triple theorem; $3\le r\le6$ uses the established independently varying multishore weight theorem. A tuple of actual rooted block records $\mathbf w=(w_1,\ldots,w_r)$ has offset labels $(c_{1,t},\ldots,c_{r,t})$ at each date $t$. At a deterministic list of $M\ge a' N$ pairwise disjoint consecutive triples within the block length prescribe three exact affine conditions
\[
             -\sum_{i=1}^r\lambda_i^{(t)}c_{i,t}=a_t\pmod N.
\]
For $r=2$ take the native relative difference weights; for $3\le r\le6$ at the earliest date of each triple use a separated nonzero weight vector as in the tenth-wave theorem (no common stripe multiples up to 233), and the later dates may use independently varying nonzero weights obeying the same total coefficient cap. The phases $a_t$ are arbitrary deterministic residues. These exact eigenspace projectors are denoted $P_t$. The established triple gap, including any terminal $V$ factor, is $1-g_N$ with $g_N=cN^{-2/3}$ for a fixed sufficiently small $c>0$. At other dates allow arbitrary coordinate filters, including free times. At marked dates also allow coordinate filters $E_t$ commuting with $P_t$.

Let $q(\mathbf w)$ be the number of failed individual affine conditions among the $3M$ marked dates. This count ignores entirely the other dates: neither the location of the failures nor their residual value is fixed. One may require every block record to be nonzero and the records to be mutually distinct up to sign, or instead any fixed exact partition of nonzero block records by equality up to sign, retaining the relative signs. Let $\mathcal F$ denote such a selection, with any of the stated additional coordinate constraints. For $r$ macroblocks in the original chronological trace let $Z_{\rm raw}(\mathbf w)$ be their exact signed path score, with all seams summed to their actual $Q$ powers. Consider the complex polynomial
\[
              H(z)=\sum_{\mathbf w\in\mathcal F} z^{q(\mathbf w)}
                                            Z_{\rm raw}(\mathbf w).
\]
On a nonzero-record selection the actual scalar line contributes exactly zero, so the one-copy centered tensor closure computes the physical signed trace. Then
\[
      \boxed{|H(z)|\le C_rD^r\exp[-g_N M(1-|z|)/12],\quad |z|\le1.}\tag{2}
\]
Indeed, expansion of $E_t(P_t+z(I-P_t))V$ is exactly the desired per-date score with multiplier one on success and z on failure. It retains all possible labels for each allowed history, without any sampling or replacement. The other times contribute orthogonal filters and $V$ factors. Product expansion across the $d$ dates with the usual terminal cyclic permutation and norm-one free seam factors closes the chronological one-copy trace, giving dimension cost $D^r$. Group the disjoint three-factor pieces and apply (1). This works with extra exact signed partition constraints: expand finitely the exclusions of zero words and of whole-record equality with signs $\pm$. Any intersection of these complete-record equality conditions is precisely a per-date commuting offset-coordinate projection, which can be multiplied into $E_t$. Inconsistent signed cycles force the corresponding records to zero; they are handled by this same finite inclusion-exclusion, not by treating dependent records as independent. The finite number of terms is absorbed into $C_r$. Thus this calculation retains exact signed distinctness, including seam closure, throughout.

Write $H(z)=\sum_{j=0}^{3M}H_jz^j$. At $|z|=1/2$, Cauchy's bound from (2) gives $|H_j|\le C_rD^r2^j e^{-g_N M/24}$. Set $J_N=\lfloor g_N M/(48\log2)\rfloor$ (eventually a positive constant multiple of $N^{1/3}$). Then
\[
             \boxed{\sum_{j\le J_N}|H_j|\le C e^{-c' N^{1/3}}.}\tag{3}
\]
All polynomial factors, including $D^r$ and the at most $3M+1=O(N)$ counts, are absorbed in the stretched exponential, with a possibly smaller $c'>0$. This also permits arbitrary bounded weights depending only on the total number of failures in this range. In particular setting those weights to one deletes the genuine union of every calendar with at most $J_N$ failed conditions, **without** an entropy factor $\binom{3M}{J_N}$. If one deletes a prescribed deterministic list of possible affine calendars, the bound sums over that list subject to its own counting or exact union cost; it does not license a union over all possible phase values at every date.

The result uses exact finite operator algebra and the already established actual hard triple gap. The new estimate is uniform on the complex disk, not just for real attenuation. It does not claim that a wide permitted phase set at every date retains a fixed-step hard gap (the actual tenth-wave coarse-set obstruction shows otherwise), nor does it claim cancellation when a positive fraction of the $3M$ conditions fail. At $z=1$ all failures lose their attenuation and (2) has no decay. The original unmarked signed boundary is therefore still open.

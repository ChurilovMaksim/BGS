# Complete fluctuation law of one short native probe at a whole Heisenberg band

This concerns the **centered and variance-normalized fluctuation of an entire band sum**, not a CLT for selected individual clocks and not a claim that the native mean takes its CUE value. TRACE-437 had single-coordinate-state concentration; TRACE-1294 had the centered one-clock and fixed-clock-tuple CLT; TRACE-2011 had a short-pulse weak marking principle. None of those conclusions is asserted as new. Here the exact fluctuation scale, all subsequential laws, an if-and-only-if Gaussian criterion, and a sharp square-root microscopic-occupancy threshold are determined. The counterexample to improving that threshold is given in the companion note.

Let $U=U_N$ be the literal unchanged unitary, $N=41^n$, with eigenphases $\theta_i$ in turns (labels with multiplicity). The argument works for any prescribed deterministic unitary with
\[
 M_N:=\sup_I\#\{i:\theta_i\in I\}=o(N), \tag{1}
\]
where $I$ has length $1/N$ on the circle. Condition (1) is **unconditional on the literal tower**: [BGS-FM-007, proof of Theorem 3 after (9)](https://github.com/ChurilovMaksim/BGS/blob/2f1a41217ee7909469028b35c7749d225d13de2a/mathematics/fixed-map/frozen_seven_cut_reduction.md) gives $M_N\le C N/\log N$ using only short logarithmic traces. No bounded positive pair-count, individual spacing, simplicity or estimate on the value of the long-time pin is required. Draw one genuine fixed-alphabet balanced-design pulse $Y$ (open or an admissible exactly conditioned law) with $\|\mathbb E R_{k,k}(Y)-\Pi_{k,k}\|=O_k(N^{-\infty})$ for each fixed $k$. Fix any deterministic unit $e$, and use $\psi=Ye$ **once for all clocks**. Haar $\psi$ is also admissible. Put $v_m=16(1-4|m/N-3/2|)_+^2$, $T=\sum_m v_m\asymp N$.

## Finite matrices and the answer

In any orthonormal eigenbasis put $p_i=|\langle u_i,\psi\rangle|^2$ and
\[
 C_{ij}=\sum_m v_m\cos(2\pi m(\theta_i-\theta_j)),\quad
 A=\mathbf1^{\mathsf T}C\mathbf1=N^2 V_N,\quad
 H=\sum_m v_m|\langle\psi,U^m\psi\rangle|^2=p^{\mathsf T}Cp .
\]
Thus $C$ is a real positive semidefinite Gram matrix, $C_{ii}=T$. Degenerate eigenspaces are harmless; their measured weights are grouped automatically. Define
\[
 \mu=\frac{A+NT}{N(N+1)},\quad B=C-\mu\mathbf1\mathbf1^{\mathsf T},\quad d=T-\mu,
 \quad J=B-dI,\quad l=2(C\mathbf1-(A/N)\mathbf1),
\]
\[
 s^2=\|l\|^2+4Nd^2+2\|J\|_F^2,\qquad
 Z_N=\sqrt{N(N+1)(N+2)(N+3)}\,(H-\mu)/s.                         \tag{2}
\]
The matrix $J$ is symmetric with zero diagonal. For Haar $\psi$, $\mathbb E H=\mu$ and $\operatorname{Var}H=s^2/[N(N+1)(N+2)(N+3)]$ **exactly**. For the actual marked pulse the deviations of these mean/variance formulas are $O(N^{-\infty})$; all fixed moments of $Z_N$ agree with their Haar counterparts to that precision. In the regime (1), $d\sim T$ and $s\gtrsim N^{3/2}$, so all normalizations are genuine.

**Fluctuation theorem.** Every subsequential weak limit of $Z_N$ has the form
\[
 \sigma G_0+\sum_{k\ge1} c_k(E_k-1)
 +\sum_{k\ge1}[\lambda_k(G_k^2-1)+a_k G_k],                        \tag{3}
\]
where the $G$ are independent standard real Gaussians, the $E$ are independent mean-one exponentials, the two families are independent, and
$\sigma^2+\sum c_k^2+\sum(2\lambda_k^2+a_k^2)=1$. Series are in $L^2$. No assertion that every possible parameter list is realized by a native subsequence is made. The limiting standard Gaussian occurs along a specified sequence **if and only if**
\[
       \|l\|_\infty/s\to0\quad\hbox{and}\quad \|J\|_{\rm op}/s\to0.  \tag{4}
\]
Both conclusions apply to the actual tower without a conditional moment claim. Conditions (4) are spectral diagnostics, not known to hold there. A universal simple sufficient condition is $M_N=o(\sqrt N)$. It cannot be enlarged to $M_N=O(\sqrt N)$ for arbitrary passive spectra: even macroscopically equidistributed, positive-pair-tight examples with $V_N\to0$ can have a non-Gaussian limit. There is no uniform-in-order design assumption.

## Exact exponential representation

For Haar, $p_i=E_i/S$, $S=\sum_i E_i$, in distribution, with the independent exponentials above; $S$ is independent of the simplex proportions, by the change of variables to sum and normalized coordinates. Thus $\mathbb E p_i p_j=(1+\delta_{ij})/[N(N+1)]$, proving the mean. Write $X_i=E_i-1$, $D_i=(X_i^2-2X_i-1)/2$. The pair $(X_i,D_i)$ has zero mean and identity covariance (centered exponential moments $1,2,9$ at orders $2,3,4$). Different pairs are independent; the two coordinates of one pair are not. Direct expansion gives the centered numerator
\[
 Q:=S^2(H-\mu)=\sum_i l_i X_i+2d\sum_i D_i+\sum_{i\ne j}J_{ij}X_iX_j. \tag{5}
\]
Indeed $\mathbf1^TB\mathbf1+\operatorname{Tr} B=0$ and $2(B\mathbf1+d\mathbf1)=l$. All three summands in (5) are pairwise orthogonal in $L^2$; the oriented off-diagonal sum has variance $2\|J\|_F^2$. This gives $\mathbb E Q^2=s^2$ and the exact Haar variance, since $\mathbb E S^4=N(N+1)(N+2)(N+3)$. Moreover $Z_N-Q/s\to0$ in Haar $L^1$, since $\|Q/s\|_2=1$ and the $L^2$ difference between $\sqrt{N(N+1)(N+2)(N+3)}/S^2$ and one is $O(N^{-1/2})$ by Gamma inverse moments.

For fixed integer $k$ the normalized numerator $Q/s$ has uniformly bounded $k$-th absolute moment. For independent centered blocks with all fixed moments bounded, the fixed even-moment expansion gives $\|\sum a_i X_i\|_k+\|\sum a_i D_i\|_k\le C_k\|a\|_2$: partitions with a singleton vanish, all other coefficient power sums are bounded by the appropriate Euclidean powers. For the off-diagonal sum, split sites independently into two fair sets. Four times the conditional average over this split of $\sum_{i\in I,j\notin I}J_{ij}X_i X_j$ equals the complete oriented sum. Jensen and the linear bound twice, using the $L^{k/2}$ triangle inequality for the conditional squared coefficients, yield $C_k\|J\|_F$. The same bounds hold for any mixtures with standard Gaussian blocks below. Gamma inverse moments and Hölder transfer uniform fixed moments to $Z_N$.

## The small row estimate from actual microscopic occupancy

Twice summation by parts gives $|C_{ij}|\le C N/(1+(N\|\theta_i-\theta_j\|)^2)$. In detail the sampled $v$ has $\ell^1$ norm $O(N)$ and its second differences have $\ell^1$ norm $O(N^{-1})$, since its distributional second derivative is a finite measure. Together these give the bound at every frequency. In each signed shell of width $1/N$ there are $O(M_N)$ phases. Hence
\[
 \max_i\sum_j|C_{ij}|\le C NM_N,\quad
 \max_i\sum_j C_{ij}^2\le C N^2 M_N,\quad \|C\|_{\rm op}\le C NM_N.
\]
In particular $\mu=O(1+M_N)=o(N)$ and $d\sim T$. With $b_N=M_N/N+1/N=o(1)$,
\[
 (d^2+\max_i\sum_{j\ne i}J_{ij}^2)/s^2\le C b_N.                  \tag{6}
\]
Indeed $\sum_{j\ne i}J_{ij}^2\le C(N^2M_N+N\mu^2)$ and $s^2\gtrsim N^3$. Thus a single site cannot carry appreciable **quadratic row** variance, even if its linear coefficient is large. The rough bound $\|l\|_\infty+\|J\|_{\rm op}=O(NM_N)$ also proves the claimed sufficient square-root threshold, using $M_N\ge1$.

For calibration, $\|l\|^2\le4\|C\mathbf1\|^2\le4\|C\|_{\rm op}A$ by positivity, and $\|C\|_F^2\le\|C\|_{\rm op}NT$. Substitution in (2) gives $\operatorname{Var} H\le C(M_N/N)(1+V_N)+O(N^{-\infty})$. Thus the familiar mean/concentration reduction is recovered for this physical design preparation, but it does not determine the centered fluctuation law (3) or the pin.

## Retaining heavy linear sites before Gaussian replacement

Take $\epsilon=b_N^{1/8}$ and $I=\{i:|l_i|>\epsilon s\}$, $L=I^c$. By (2), $|I|\le\epsilon^{-2}$. Retain $\sum_{I}l_i X_i/s$ exactly. Delete the $D_i$ on $I$ and every off-diagonal edge touching $I$ in (5). By orthogonality and (6) the normalized $L^2$ cost is $O((|I| b_N)^{1/2})=o(1)$; the same bound holds for the Frobenius/normalized operator loss in the off-diagonal matrix. The undeleted heavy variables are now independent of the entire light polynomial.

Replace each light block $(X_i,D_i)$ by a pair $(g_i,h_i)$ of independent real standard Gaussians. Conditional on every other site, the increment is $[(l_i+2\sum_{j\ne i}J_{ij}X_j)X_i+2d D_i]/s$, with already-replaced $g_j$ used when applicable. Conditional means and variances match. The third-order Taylor remainder of $\exp(itx)$ bounds the sum of replacement errors by
\[
 C_t\sum_{i\in L} u_i^{3/2}\le C_t\sqrt{\max_{i\in L} u_i}\sum_i u_i=o(1),\qquad
 u_i=s^{-2}(l_i^2+4d^2+4\sum_{j\ne i}J_{ij}^2).
\]
The fixed third bound for conditional coefficients follows from the preceding linear estimate; $\sum_i u_i\le2$, and the light maximum is $O(\epsilon^2+b_N)$. Thus $Z_N$ under Haar has the same asymptotic characteristic functions as the explicit hybrid
\[
 W_N=s^{-1}\big[\sum_{i\in I}l_i(E_i-1)+l_L^Tg+2d\,\mathbf1_L^Th+g^TJ_{LL}g\big]. \tag{7}
\]
Its variance is $1-o(1)$. The diagonal of $J_{LL}$ is zero. Its heavy and Gaussian components are independent. This is a quantitative comparison of characteristic functions for each fixed real $t$, not a total-variation comparison of finite atomic and continuous laws.

Fixed moments of $Z_N$ transfer to the true $Y$: $H$ is a polynomial of fixed bidegree $(2,2)$ in $Y$; its $k$-th power has only polynomial dimension/coefficient losses for fixed $k$, and $s\gtrsim N^{3/2}$. Under Haar, uniform integrability at all fixed orders was proved above. The hybrids (7) have uniformly bounded exponential moments in a fixed neighborhood of zero: their independent centered exponential and Gaussian-quadratic factors have bounded normalized coefficients, and centered log transforms there sum to at most $C t^2$ times the sum of their squared coefficients. Hence every hybrid weak subsequential limit is moment determinate. Along any converging hybrid subsequence, Haar characteristic comparison gives that same weak limit and then convergence of every fixed moment. Moment transfer, tightness from the second moment and uniform integrability from higher moments give the same weak limit for the true $Y$. This uses determinacy of the actual hybrid limit, **not** unrestricted determinacy of a degree-four chaos.

## All limiting laws and exact Gaussian criterion

Diagonalize $J_{LL}/s$ by a real orthogonal matrix. Write its eigenvalues $\lambda_{Ni}$ and the corresponding coordinates of $l_L/s$ as $a_{Ni}$. The normalized heavy coefficients are $c_{Ni}=l_i/s$ on $I$. Sort $c$ by decreasing modulus, and independently sort the pairs $(\lambda,a)$ by decreasing $|\lambda|$, appending zeros when necessary. On a diagonal subsequence each fixed list entry and the residual independent Gaussian variance converge. The sums of $c^2$ and $2\lambda^2+a^2$ and the $h$-variance are at most one. For clarity about any escaping variance, keep the first $k$ entries in each list and inspect the rest. On the heavy tail $|c|\le C/\sqrt{k+1}$, the centered exponential log characteristic function is $-t^2 c^2/2+O_t(|c|^3)$. On the Gaussian tail each independent term has exact log characteristic
\[
 -it\lambda-\tfrac12\log(1-2it\lambda)-t^2 a^2/[2(1-2it\lambda)].
\]
Its difference from $-t^2(2\lambda^2+a^2)/2$ is $O_t(|\lambda|(\lambda^2+a^2))$ when $|\lambda|$ is small; after the first $k$, $|\lambda|\le C/\sqrt{k+1}$ regardless of the ordering of $a$. Taking the subsequence limit and then $k\to\infty$ leaves precisely the Gaussian remainder of variance $1-\sum c_k^2-\sum(2\lambda_k^2+a_k^2)$. The series converge by square summability, proving (3).

The very same expansions show (4) suffices for a standard Gaussian. Conversely (7) has fourth cumulant exactly
\[
      6\sum c_{Ni}^4+48\sum_i(\lambda_{Ni}^4+\lambda_{Ni}^2a_{Ni}^2). \tag{8}
\]
All terms are nonnegative. It follows either by differentiating the displayed log transforms or by independent fourth cumulant additivity. If (4) fails, pass to a subsequence where a violating ratio is bounded below. A large linear site is necessarily retained in $I$; a large operator eigenvalue survives restriction to $L$ since the removed rows have normalized Frobenius norm $o(1)$. Equation (8) then stays bounded away from zero. The exponential integrability of the hybrids precludes convergence to a Gaussian on this subsequence; the Haar/design transfer above precludes it for the original fluctuation. This proves necessity. Threshold countermodel and finite controls are separate. No central form-factor value, including $V_N\to8/3$, follows from this theorem alone.

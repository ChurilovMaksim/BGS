# A dynamical transport gap for the original long-time Hamiltonian echo

**BGS-TRACE-1070.**

Consider only the literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), and \(A_N=\operatorname{Op}_N(g)\) with the actual real Hamiltonian. Let \(F\) be the actual classical map in either fixed Egorov orientation, \(\lambda\) normalized area on the torus, and \(c_0=\int g^2\,d\lambda=66033/160000\). Write \(q_m=\operatorname{tr}_N U_N^m\), \(t_m=|q_m|^2\), and \(C_m=\operatorname{tr}_N(A_NU_N^m A_NU_N^{-m})\). Normalized traces and HS norms are used throughout.

For \(k\ge1\) let \(\rho_k\) be the stationary law of
\[
 G_k(x)=(g(x),g(Fx),\ldots,g(F^{k-1}x)),\qquad x\sim\lambda ,
\]
and let \(\check\rho_k\) be its simultaneous reflection. Define \(d_k^2=W_2(\rho_k,\check\rho_k)^2\), with Euclidean squared cost. Then
\[
 D_{\rm dyn}^2:=\sup_{k\ge1}\frac{d_k^2}{k}
   =\inf_{\pi\in J(F,\lambda)}\int (g(x)+g(y))^2\,d\pi(x,y)
   \ \ge \ \frac{d_2^2}{2}\ >\ d_1^2\ >0,                       \tag{1}
\]
where \(J(F,\lambda)\) is the compact set of \(F\times F\)-invariant couplings with both marginals \(\lambda\). For the actual long clock, uniformly over **all** integers \(m=m_N\),
\[
 C_m\ \ge\ c_0(2t_m-1)+\tfrac12(1-t_m)D_{\rm dyn}^2-o_\tau(1).
                                                                    \tag{2}
\]
In particular one can use \(d_2^2/4\) for the correction coefficient. It is not only the transport cost of the one-time spectrum of \(A_N\): native dynamics strictly increase that cost. Moreover the factor is \(1-|q_m|^2\), stronger than the previous polar-factor \((1-|q_m|)^2\) correction. The proof does not estimate an individual \(q_m\), the two-hop energy, or the full form factor.

## 1. Positive residual native self-joining

For \(V=U_N^m\), \(q=q_m\), \(Y=V-qI\) and \(b=1-|q|^2\), we have exactly \(YY^*=Y^*Y=bI-\bar q Y-qY^*\), \(\|Y\|\le2\), \(\operatorname{tr}_N(YY^*)=b\). For every fixed smooth torus observable \(a\),
\[
        \operatorname{tr}_N(\operatorname{Op}_N(a)Y)=o_\tau(1)
                       \quad \text{uniformly in }m.            \tag{3}
\]
Indeed \(Y\) commutes with \(U_N\) and has zero trace. Replace the centered observable by the average of its first \(J\) conjugates; for fixed \(J\) the normalized HS norm tends to the classical \(L^2\) norm of the centered \(J\)-term ergodic average by fixed Egorov and trace calculus. The latter tends to zero as \(J\to\infty\), by classical ergodicity. The normalized HS norm of \(Y\) is at most one. This order of limits is uniform in \(m\); a quantitative log corridor is not needed. It also applies with \(A_N^2\) in place of \(\operatorname{Op}_N(a)\), by the fixed product estimate.

Here is an explicit way to take positive semiclassical limits without assuming that finite Weyl symbols are nonnegative. Let \(\chi_N\) be a normalized periodized Gaussian of width \(\sqrt N\) in the position index and \(\chi_z=W_z\chi_N\) its Weyl translates, with phase-space grid indexed to agree with the ordinary symbol convention. Weyl twirling gives \(\sum_z|\chi_z\rangle\langle\chi_z|=NI\). Define \(\operatorname{AW}_N(a)=N^{-1}\sum_z a(z)|\chi_z\rangle\langle\chi_z|\). For each fixed smooth \(a\), \(\|\operatorname{AW}_N(a)-\operatorname{Op}_N(a)\|\to0\): on each fixed Fourier mode the twirled operator is the corresponding Weyl matrix times the ground-state expectation of that fixed Weyl displacement, which tends to one (modulation and shift are of relative size \(O(N^{-1/2})\) on this Gaussian). Extend by absolutely convergent Fourier series, using that both quantizations have norm at most one on a single mode. No lower frame for individual Floquet eigenvectors is invoked.

The positive measure
\[
 \Gamma^N_Y=N^{-3}\sum_{z,w}|\langle\chi_z,Y\chi_w\rangle|^2\,\delta_{(z,w)}
\]
has mass \(b\) and exactly
\[
 \int a(x)c(y)\,d\Gamma^N_Y
   =\operatorname{tr}_N\big(\operatorname{AW}_N(a)Y
                             \operatorname{AW}_N(c)Y^*\big).
\]
Its marginal integrals differ from \(b\,\operatorname{tr}_N\operatorname{AW}_N(a)\) by \(o(1)\), by (3) and the displayed formula for \(YY^*\). Egorov for one fixed step, together with \([Y,U_N]=0\), gives asymptotic \(F\times F\) invariance of all fixed smooth product tests, again uniformly in \(m\). Product tests are dense in the continuous functions. Along any sequence of clock/dimension pairs, extract a subsequence with \(t_m\to t\) and weak \(\Gamma^N_Y\to\Gamma\). The limit has marginals \((1-t)\lambda\) and is invariant. Thus \(\Gamma=(1-t)\pi\) for a native self-joining when \(t<1\), and \(\Gamma=0\) when \(t=1\).

The exact expansion
\[
 C_m=t_m\operatorname{tr}_N A_N^2
       +2\Re\big(\bar q_m\operatorname{tr}_N(A_N^2Y)\big)
       +\operatorname{tr}_N(A_NY A_NY^*)
\]
consequently has subsequential limit \(t c_0+(1-t)\int g(x)g(y)\,d\pi\). This is at least the claimed bound from the joining infimum, since the two marginals give \(\int(g(x)+g(y))^2=2c_0+2\int g(x)g(y)\). If uniformity in (2) failed, a violating sequence would have one of the subsequences just considered. For a finite-time version replace the joining infimum by its lower bound \(d_k^2/k\); no infinite-time classical matching is necessary to use it.

## 2. Finite block optimal-transport hierarchy is exact

Because the time-interval marginals of \(\rho_{k+\ell}\) are \(\rho_k,\rho_\ell\) by stationarity, splitting the nonnegative Euclidean cost into two blocks gives \(d_{k+\ell}^2\ge d_k^2+d_\ell^2\). Thus \(d_k^2/k\) tends to its supremum. For an invariant \(\pi\), the induced coupling of \(G_k(x)\) with \(-G_k(y)\) has normalized cost exactly \(\int(g(x)+g(y))^2\,d\pi\), giving one inequality in (1). For the other, lift an optimal \(k\)-block transport plan to a coupling \(\pi_k\) of points on the two tori by disintegration of their area marginals over the continuous maps \(G_k\) and \(-G_k\). Average \(\pi_k\) under \(F\times F\) over \(0,\ldots,k-1\). Its single-date cost is exactly \(d_k^2/k\), both marginals remain area, and the difference with its pushforward is at most \(2/k\) in total variation. Any weak subsequential limit is invariant, and the cost is continuous. This proves equality and the sharpness of the classical variational hierarchy. This is not a classification of which self-joinings are limits of the particular quantum powers.

## 3. Strict native two-date gain: different extremal fibers

Use \(u,p\) in radians and
\[
 x=\cos 7u,\quad b(u)=(1+\cos u)(.1+.01\sin u),\quad
 a_0(u)=(1-\cos u)/100,\quad h(p)=-.6\cos p+.8\sin p .
\]
The actual symbol is
\[
 g=x(1-b)+b-.1+(1+x)a_0h .
\]
Here \(0\le b\le .22\) and \(0\le a_0\le .02\). Therefore
\[
     g+1.1=(1+x)(1-b+a_0h)+2b\ge .76(1+x)+2b.
\]
Both terms vanish simultaneously exactly on \(u=\pi\), for every \(p\); this is the entire minimum set. Expanding at \(u=\pi+\delta\), uniformly in \(p\),
\[
    g+1.1=\Lambda(p)\delta^2+O(|\delta|^3),
    \quad \Lambda(p)=.1+(49/2)(1+.02h(p))>0.
\]
The normalized area conditional on \(g<-1.1+\epsilon\) therefore converges to the probability on the min rail with smooth positive density proportional to \(\Lambda(p)^{-1/2}\,dp\). One direct proof rescales \(\delta=\sqrt\epsilon\,r\); the quadratic uniform lower bound restricts \(r\) to a fixed compact set and dominated convergence gives the width \(2/\sqrt{\Lambda(p)}\) at each \(p\).

On the other hand the maximum exceeds \(.9\), because at \(u=6\pi/7\) and \(h=1\) it is \(.9+2a_0(u)>.9\). At any maximum, \((1+x)a_0>0\): its zero set has either \(u=0\), where \(g=.9\), or \(x=-1\), where \(g=-1.1+2b\le-.66\). Thus \(p\) must uniquely maximize \(h\) modulo \(2\pi\), and the possible \(u\) are the zeros of the nonconstant analytic \(g(u,p_{\max})-\max g\). There are finitely many on the circle. Every subsequential weak limit of the area conditional on \(g>\max g-\epsilon\) is therefore supported on a fixed finite set.

The function \(p\mapsto g(F(\pi,p))\) is real analytic and not constant. For the bare \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(p=0,\pi/4\) send the first coordinate of \((\pi,p)\) to \(\pi,0\) respectively, giving values \(-1.1,.9\). For \(S^{-1}\), the two first coordinates are also \(\pi,0\) modulo \(2\pi\). The literal physical map in either orientation differs by \(O(\tau)\) under one fixed step, including the fixed derivative factors of \(g\); the nonconstant separation survives at this pin. Every level set of a nonconstant real analytic circle function is finite, so the successor value \(g(Fx)\) conditioned near the minimum has an **atomless** limiting law. Conditioned near the maximum, every subsequential limit of that successor value has finite support.

To conclude strictness, the one-date law \(\rho_1\) is atomless (real analytic nonconstant symbol has zero-area level sets) and its CDF is strictly increasing on its compact interval of support (intermediate open intervals have nonempty open preimage). Its decreasing quantile involution \(K\) is a continuous strictly decreasing bijection from this interval onto itself. The unique minimizing coupling of \(a,b\) for the cost \((a+b)^2\) under identical \(\rho_1\) marginals has \(b=K(a)\): this is the unique monotone squared-cost transport of \(a\) to \(-b\); alternatively eliminating every crossed pair strictly lowers the convex squared-distance cost. If the two-date minimum were \(2d_1^2\), marginal costs at both dates must individually minimize, hence a pair of processes with both law \(\rho_2\) would satisfy \(b_i=K(a_i)\) for \(i=0,1\) almost surely. Under that coupling, conditioning \(a_0<-1.1+\epsilon\) is the same as conditioning \(b_0>K(-1.1+\epsilon)\). Therefore the \(K\)-pushforward of the conditional \(a_1\) distribution equals the conditional \(b_1\) distribution for these shrinking windows. The former tends to an atomless law (continuity and injectivity of \(K\)), while subsequential limits of the latter have finite support. Contradiction. The two-date optimal plan exists by compactness, so \(d_2^2>2d_1^2\), not merely nonattainment in a noncompact class.

Finally \(d_1^2>0\) quantitatively: \(g\le.94\), while \(g<-1.068\) for \(|u-\pi|\le .035\) at all \(p\). The first follows by maximizing the expression for \(g\) over \(|h|\le1\) and then over \(x\le1\); the second follows from \(2b\le.11\delta^2\), \(1+x\le(49/2)\delta^2\) and \((1-b+a_0 h)\le1.02\), giving \(g+1.1<26\delta^2\). The reflected law has mass at least \(.035/\pi\) above \(1.068\), so \(d_1^2\ge(.035/\pi)(.128)^2>1.8\cdot10^{-4}\). Strict improvement of \(d_2^2/2\) over this unknown exact \(d_1^2\) is qualitative here, not a numerically certified margin.

## 4. Scope

This is stricter than a free Hermitian spectral matching lower bound even after taking \(N\to\infty\), and identifies the precise classical optimization that native quantum commutation makes available. It is a necessary constraint on pairs \((|q_m|^2,C_m)\) at arbitrary signed clocks, including an early Pell sequence. It retains all times and requires no microscopic gap or nonresonance assumptions. It is not a decay estimate for \(q_{kT}\) or \(P_m\). Self-joinings include the diagonal and require no time calibration; the mechanism alone does not force the attainable native quantum limit to be the independent joining or exclude a coherent early return.


Literature/priority check (23 December): the equality between a limiting additive finite-block transport cost and stationary joining cost is classical, not a new general optimal-transport theorem. It is the Gray–Neuhoff–Shields generalization of Ornstein's d-bar distance, Ann. Probab. 3 (1975), 315–328; see also L. Rüschendorf and T. Sei, "On optimal stationary couplings between stationary processes," Electron. J. Probab. 17 (2012), DOI 10.1214/EJP.v17-1797, https://arxiv.org/abs/1108.4086, especially the introductory representation discussion. The self-contained compact lifting proof above records exactly how the real-valued observable process is lifted to the actual torus phase space; the native application established here is the native quantum residual joining construction/echo bound and strict two-date gain for the literal symbol, not priority for the classical process metric or coupling theorem.

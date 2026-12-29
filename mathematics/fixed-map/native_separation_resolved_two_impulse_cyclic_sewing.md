# Separation-resolved two-impulse sewing at one physical Heisenberg clock

Work on the literal tower $N=41^n$, $\tau=10^{-80}$. Fix polynomial order $k\ge2$, a cyclic successor $\sigma$ and two distinct upper labels $a,b=\sigma^u a$, $1\le u<k$. Use the actual disjoint adjacency monitor of TRACE2335 and the envelopes and unnormalized cyclic-order sum $A=A_{k,N}=\sum_{\tau'}N^{c(\sigma^{-1}\tau')-k}$ of TRACE2347. Here $\tau'$ ranges over the $(k-1)!$ lower cyclic successors and $p_d=\operatorname{Tr}U_N^d$. For any prescribed power $D$ choose $r=\lceil C(\log N)^5\rceil$ as there. Use two gap vectors with only two imbalances $g_i-h_i=d(1_{i=a}-1_{i=b})$. The labeled trace $C_{\sigma,\tau'}(g,h)$ is the actual potentially complex physical word intersection, not its scalar reduction. Write $S_{u}(d)=\sum_{\tau'}C_{\sigma,\tau'}(g,h)$. Equal-duration realizations exist for every $m\ge kr+|d|$: put the positive parts of the two imbalances in $g$, their negative parts in $h$, then add the same slack vector of mass $m-kr-|d|$ to both. The slack may vary with the lower order.

**Theorem.** With a purely combinatorial $0\le P_u<1$, uniformly over all signed $d$, all feasible durations and all slack allocations,
\[
 S_u(d)/A=P_u+(1-P_u)|p_d/N|^2+O_D(N^{-D}). \tag{1}
\]
For $w_j=(N-j)^{\overline k}=\prod_{t=0}^{k-1}(N-j+t)$ define
\[
 R_u=\frac{\sum_{j=0}^{k-1}(1-1_{j\ge u}-1_{j\ge k-u})w_j}{\sum_{j=0}^{k-1}w_j},\qquad
 P_u=\frac{N R_u-1}{N^2-1}. \tag{2}
\]
These formulae remain valid for $k>N$; $w_j=0$ for $j\ge N$. In the critical regime $k/\sqrt N\to s>0$, set $x=s^2/2$. Uniformly over $1\le u<k$,
\[
 NP_u=K_x(u/k)+o(1),\qquad K_x(v)=\frac{\cosh x-\cosh(x(1-2v))}{\sinh x}. \tag{3}
\]
A uniform random second label produces $N\overline P\to\coth x-1/x$. For microscopic or sublinear separation $\min(u,k-u)=o(k)$, $N S_u(d)/A=|p_d|^2/N+o(1)$ uniformly, **without any prior spectral upper bounds except unitarity**. In fact for $h=\min(u,k-u)=o(k)$, $N P_u\sim 2xh/k$. At macroscopic separation the extra term on this scale is $NP_u(1-|p_d/N|^2)$, not an unconditional additive $K_x(v)$.

**Proof.** Give the cyclic successor $\tau'$ probability $N^{c-k}/A$ for $c=c(\sigma^{-1}\tau')$. In the scalar contraction the two impulses cancel when $a,b$ lie in the same relative cycle, contributing $N^{c-k}$; if not, their respective cycles contribute the product $|p_d/N|^2$ times $N^{c-k}$. The relative loop envelope of TRACE2347 bounds the *absolute* replacement error for each order regardless of zeros or phases, hence also the error after division by $A$, which proves (1) with $P_u$ the same-cycle probability. The identity order $\tau'=\sigma$ has nonzero mass and separates the two labels, so $P_u<1$.

For a fixed class representative $\alpha$ set $F_\alpha(N)=\sum_{\tau'} N^{c(\alpha^{-1}\tau')}$. Put $t=(a\ b)$. Then $(\sigma t)^{-1}\tau'=t\sigma^{-1}\tau'$; left multiplication by $t$ splits a common cycle and joins two different cycles. Thus $F_{\sigma t}/F_\sigma=NP_u+(1-P_u)/N$. The cycle type of $\sigma t$ is $(u,k-u)$. The classical central class calculation of TRACE1023 §1 gives
\[
 F_\alpha=\frac1k\sum_{j=0}^{k-1}(-1)^j\chi_j(\alpha)(N-j)^{\overline k}.
\]
Indeed Schur--Weyl expands $N^{c(\pi)}$ into irreducible characters with coefficients $s_\lambda(1^N)$, and summing the long cycle leaves hooks $\lambda=(k-j,1^j)$, of dimension $\binom{k-1}{j}$ and long-cycle character $(-1)^j$. The Schur coefficient equals $\binom{k-1}{j}\binom{N+k-j-1}{k}$: the hook-content numerator is $(N-j)^{\overline k}$ and the hook-length denominator is $k(k-j-1)!j!$. This includes the vanishing case for more than $N$ rows. The trace of the central class on the hook supplies the remaining factor $(k-1)!/\binom{k-1}{j}$. For a permutation of cycle lengths $(\ell_i)$, its standard-representation exterior-power generating polynomial is $\prod_i(1-(-z)^{\ell_i})/(1+z)$; see also TRACE1492. At the long cycle this gives $(-1)^j\chi_j=1$. At $(u,k-u)$ it gives $1-1_{j\ge u}-1_{j\ge k-u}$ because $j<k$. This proves (2). Equivalently, writing $B_j=(N-j)^{\overline{k+1}}$, the signed ratio is $(B_0+B_k-B_u-B_{k-u})/(B_0-B_k)$ by telescoping.

At critical scale $N>k$ eventually. Uniformly in $0\le j<k$, Taylor's formula yields
\[
 \log(w_j/N^k)=\frac{k(k-1)}{2N}-\frac{jk}{N}+O(k^3/N^2)=x(1-2j/k)+o(1).
\]
A continuous function has uniformly convergent partial Riemann sums on all initial intervals; alternatively the exponential has bounded derivative here. Since the denominator divided by $kN^k$ tends to $\sinh x/x>0$, the numerator divided by the same quantity tends uniformly to the integral of $e^{x(1-2t)}$ on $[0,h/k]$ minus that on $[1-h/k,1]$. This proves (3) after using $NP_u=R_u+O(1/N)$. Integrating (3) gives its averaged expression. For $h=o(k)$, each of the $h$ initial and final summands in their difference is uniformly $N^k(e^{x}-e^{-x}+o(1))$ after pairing. Consequently $R_u\sim2xh/k$, and subtracting $O(1/N)=o(h/k)$ preserves the equivalence. Finally $0\le |p_d/N|^2\le1$ and the uniform physical remainder can be taken $O(N^{-D-2})$, giving the form-factor assertion without assuming a small trace.

**Canonical single-duration consequence.** Choose integer $m=2N$, $k\sim s\sqrt N$, $h=o(k)$ (for example $u=1$). The entire support $5N/4\le d\le7N/4$ of the canonical $w(d/N)=16(1-4|d/N-3/2|)_+^2$ fits $m-kr$ eventually. At this *same* total physical duration on both shores,
\[
 \sum_d w(d/N)\, S_u(d)/A
 = N^{-2}\sum_d w(d/N)|p_d|^2+o(1).
\]
Indeed only $O(N)$ terms enter and the bound per term is $P_u+O(N^{-D})=o(1/N)$. This is an equivalence with a genuinely eigenangle-sensitive observable summing factorially many lower orders, not an evaluation of either side. A fixed $k=2$ already isolates the same trace product by the scalar formula of TRACE2345. The new conclusions concern how that observable survives the critical proliferation of lower cyclic orders and the explicit change with separation. Multiple extractions count labeled words, not the original unmarked dictionary or a union of events. No Sine$_2$, $8/3$, or physical signed-remainder conclusion follows without separately controlling these measurements.

**Priority.** The finite permutation polynomials and hook characters are classical, not a new enumeration: see [Stanley, Two Enumerative Results on Cycles of Permutations](https://arxiv.org/abs/0901.2008), especially §§2--3, and TRACE1023/1492. [Bernardi--Du--Morales--Stanley](https://arxiv.org/abs/1202.6471) and [Chen](https://arxiv.org/abs/1909.13388) study separation/coalescence and cycle counts for random products; the present labels have *specified cyclic separation in a fixed first long cycle*, with the cycle-count bias $N^c$ and $k\asymp\sqrt N$. No claim of priority for general separation probabilities is made.

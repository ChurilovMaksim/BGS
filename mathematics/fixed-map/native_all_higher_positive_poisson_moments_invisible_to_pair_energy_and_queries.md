# All positive Poisson moments above order two can diverge invisibly to the actual weak law, pair energy and every sub-Heisenberg query budget

**Theorem (a sharp higher-order information obstruction, not a native counterexample).** Retain the actual simple spectrum of $U_N=e^{iN10^{-80}A_N}M_N$ on the $41^n$ tower, and its actual eigenbasis. The argument works more generally with any sequence of simple spectra whose traces satisfy $\max_{m\le2H_N}|p_m|=O(N^{1-b})$ for some $b>0$, $H_N\asymp\log N$; the known native TRACE-113 supplies this input through a small fixed $H_N=\lfloor c\log N\rfloor$. For every specified total query horizon $L_N=o(N)$ there exist deterministic simple $W_N$ **commuting with the actual $U_N$** in that same basis, such that:

* $\det W_N=\det U_N$ and $\operatorname{Tr}W_N^m=\operatorname{Tr}U_N^m$ for $|m|\le H_N$ exactly. Also $L_N\|W_N-U_N\|_{\rm op}=o(1)$, so every arbitrary adaptive protocol with $L_N$ calls (including controlled or inverse calls, auxiliary quantum systems, the fixed bare matrix as a second operator, and common true physical instruments) is indistinguishable in output trace distance, as in the actual arbitrary-sub-Heisenberg query theorem.
* The one-origin common microscopic weak point laws of $W_N$ and $U_N$ are asymptotically identical: all fixed finite interval count vectors can be coupled with mismatch probability $o(1)$, without assuming that either sequence converges.
* Write $p_m=\operatorname{Tr}U_N^m$, $p'_m=\operatorname{Tr}W_N^m$. For **every** fixed $a>0$,\[
 {\cal E}_{N,a}(p'-p):=\frac1N\sum_{m\ge1}\frac{e^{-am/N}}m|p'_m-p_m|^2\longrightarrow0.              \tag{1}
\]
Thus for every fixed positive fraction the normalized log-trace prefixes have square roots differing by $o(1)$, as do the entire soft radial energies; if the actual soft cap or prefix is bounded their *values* differ by $o(1)$. Likewise every fixed bounded positive compact clock weight $w$ has
\[
 \sum_m w(m/N)|\operatorname{Tr}(W_N^m-U_N^m)/N|^2=o(1),                 \tag{2}
\]
so its pair energy has square root difference $o(1)$, and absolute difference $o(1)$ if the actual energy is bounded (also for signed/complex clock weights under the corresponding positive absolute cap). This includes the literal canonical band. No actual upper bound on the pair energy is assumed for (1)–(2).
* Nevertheless for the ordinary normalized positive Poisson density of the alternative spectrum, with the original scale and angle convention,\[
 X_{W,N,a}(s)=\frac1N\sum_j\frac{1-e^{-2a/N}}{|1-e^{-a/N}e^{i(s+\theta'_j)}|^2},\qquad
       E_s X_{W,N,a}^p\longrightarrow+\infty\quad\textbf{for every fixed }a>0,\ p>2.      \tag{3}
\]
The same single sequence $W_N$ works simultaneously for the continuum of $a,p$. In particular the actual positive cubic criterion of the combined Ward split--join identity cannot be inferred merely from weak convergence, any bounded regularized pair cap, even convergence of the original fixed canonical energy, exact native short complex powers/eigenbasis, and arbitrary robust observations of sub-Heisenberg dynamics. Conditional on the original input having the desired weak Sine₂ law with bounded pair cap, all these data transfer to the comparison while the entire positive unmarked cubic profile diverges. We do not decide whether the actual original input itself has the required cubic profile. This is stronger than the previous single $N^\alpha$ cluster comparator (which allows only specified small query horizons and does not keep the actual microscopic weak laws with a vanishing full radial **difference**); the construction uses arbitrarily many slowly growing but sufficiently sparse tiny clusters in the actual spectrum.

## 1. Sparse exact barycentric edits

In turns order the original phases $0\le x_1<\cdots<x_N<1$. Choose $K=K_N\to\infty$ with $K\le N^{1/8}$ and $L_N K/N\to0$. Let $k=\lfloor\sqrt K\rfloor$ (large enough to be at least 2), $f=f_N=1/[k\log^2(2+k)]$, and $\eta_N=1/k$. Partition the sorted labels into consecutive groups of size k, leave fewer than k final labels, and call a group good if its span $g_g$ is at most K/N. Their disjoint spans sum to at most one, so the count $G_N$ of good groups satisfies $G_N=(1-o(1))N/k$ (there are at most N/K bad groups, and k/K→0). For each good group define its **potential** edit by moving its k labels to distinct equally spaced microcluster positions with the same arithmetic average, entirely within the original group span and of turn diameter at most $\eta_N/N$. These choices are deterministic and possible because the original simple group's barycenter lies strictly inside its interval. No actual labels move outside their group. For each good group define the complex trace difference $\Delta_{g,m}$ of this edit. The simple triangle and the second-order exponential Taylor bound, with equal sum about the common barycenter, give
\[
    |\Delta_{g,m}|\le C k\min(1,(mK/N)^2).                               \tag{4}
\]
In fact the total trace difference summing **any subset** of good edits satisfies $|\Delta_m|\le C m^2 k \sum_g g_g^2\le C m^2 kK/N$. Determinant is preserved before any further correction, since each edited group preserves the sum separately.

Let $\Delta^{\rm all}$ be the signed label measure of the potential edits of all good groups, minus their original labels. For **every** cyclic interval its signed count is at most $2k$ in absolute value: all completed groups inside/outside contribute zero and only the two boundary groups can be partly changed. Thus its cumulative signed count from the seam is at most k in absolute value (using either endpoint convention). This deterministic bound applies to the actual gap geometry, not only to regular comparison clocks.

## 2. Positive log-energy cost of the full signed edit, including infrared

Let $\mu=\Delta^{\rm all}$ in unfolded coordinates modulo length N, total mass zero, with unnormalized Fourier coefficients $d_m^{\rm all}=\sum_g\Delta_{g,m}$ (conjugation of the convention does not affect the squares). For every length $R$ the signed count has zero origin mean, and Parseval gives
\[
  v_\mu(R)=E_s|\mu((s,s+R])|^2
       =\frac{2}{\pi^2}\sum_{m\ge1}\frac{|d_m^{\rm all}|^2}{m^2}\sin^2(\pi mR/N)\le4k^2.         \tag{5}
\]
The line uses the one uniform origin $s$ in unfolded units; we freely identify it with uniform turn/radian origin later. Integrate this positive series against $R^{-2}$ on $[1,N/2]$, retaining for each $m\le N/8$ just $R\in[N/(8m),N/(4m)]$, all within that interval. The sine-square is then at least $\sin^2(\pi/8)$ and the reciprocal integral is $4m/N$. Consequently
\[
   \frac1N\sum_{1\le m\le N/8}\frac{|d_m^{\rm all}|^2}{m}\le C k^2 .     \tag{6}
\]
This is the positive spatial-tail argument with zero mean signed labels (no clock baseline subtraction and no assumption on pair positivity of a signed autocorrelation).

For $0<a\le1$, use the normalized circular Poisson kernel of width $a/2$ in unfolded units,
\[
  P_a^{(N)}(x)=\frac1N\frac{1-e^{-a/N}}{|1-e^{-a/(2N)}e^{2\pi i x/N}|^2}.
\]
Its total integral is one and its derivative has $L^1$ norm at most $2P_a^{(N)}(0)\le C/a$, since the kernel decreases from 0 to N/2 in distance and is symmetric. The signed measure's cumulative primitive is periodic of magnitude at most k, and periodic integration by parts yields $\|P_a^{(N)}*\mu\|_\infty\le C k/a$, including possible atoms on the seam by the distributional identity. Its nonzero Fourier coefficients are $N^{-1}e^{-a|m|/(2N)} d_m^{\rm all}$. Parseval thus gives $N^{-2}\sum_{m\ge1}e^{-am/N}|d_m^{\rm all}|^2\le C k^2/a^2$. For $m>N/8$ use $N/m\le8$ and combine with (6). The resulting signed radial log-energy estimate is
\[
       {\cal E}_{N,a}(d^{\rm all})\le C k^2(1+a^{-2}),\qquad 0<a\le1.       \tag{7}
\]
It uses no actual bound on the underlying $U_N$ energy. This avoids applying positive-definite Fejér shifted-block estimates to the autocorrelation of a signed edit, which would not be justified by the same argument as for a positive pair measure.

## 3. Sparse deterministic selection with vanishing full radial edit energy

Initially select potential edits by independent Bernoulli variables $B_g$ of mean f and consider the temporary random difference $d_m=\sum_g B_g\Delta_{g,m}$. Exact independence gives
\[
      E|d_m|^2=f(1-f)\sum_g|\Delta_{g,m}|^2+f^2|d_m^{\rm all}|^2.       \tag{8}
\]
There are at most N/k groups. By (4), for $0<a\le1$ the first term's total normalized logarithmic cost is at most
\[
 C f k\sum_{m\ge1}\frac{e^{-am/N}}m\min(1,(mK/N)^4)
      \le C f k(1+\log(K/a)).                                        \tag{9}
\]
For $m\le N/K$ sum the fourth-power tail directly, bounded by a constant; above $N/K$ until $N/a$ the harmonic sum costs $1+\log(K/a)$; the positive exponentially weighted remainder beyond $N/a$ is bounded by an absolute constant (compare to $\int_1^\infty e^{-u}du/u$ and at most one initial term). Choose $a_N=1/\sqrt{\log(2+k)}$. By $K\asymp k^2$, (7)–(9) give
\[
 E {\cal E}_{N,a_N}(d)\le C f k(1+\log(K/a_N))+C f^2 k^2(1+a_N^{-2})=o(1).        \tag{10}
\]
The expected number of selected groups is fG_N, tending to infinity because $k\le N^{1/16}$. Its variance is at most fG_N; Chebyshev gives probability tending to one of a selected count between fG_N/2 and 2fG_N. Markov's inequality at any bound tending to zero but dominating the positive expectation in (10), e.g. its square root, gives probability tending to one of radial edit cost o(1). Choose one deterministic outcome meeting both requirements for every sufficiently large N. Denote the resulting edited phases by $y_j$ and selected groups by $J_N$. Then $|J_N|\asymp fN/k$ and the fraction of labels ever edited is $O(f)\to0$. Equation (10) holds for the selected deterministic trace difference, not as a remaining random ensemble. There was no selection of the physical coupling or of the common spectral origin.

## 4. Exact native complex-prefix repair at negligible edit cost

Apply the short smooth moment inverse of the companion arbitrary-sub-Heisenberg query theorem to the just-edited simple phases and targets $p_m$ of the actual $U_N$. For completeness the hypotheses follow immediately from the barycentric Taylor bound on any subset: $A=\max(1,\max_{m\le2H}|\sum_j e(my_j)|)=O(N^{1-b}+H^2 kK/N)$, and $B=\max_{m\le H}|p_m-\sum_j e(my_j)|/m\le C HkK/N$. Hence $HA/N+H^3 B/N=o(1)$, so its centered trigonometric-coefficient contraction obtains an increasing circle diffeomorphism $\Phi$ fitting every prescribed complex power and preserving the determinant inside the parameterization. Its actual bounds are
\[
    \delta_N=N\|\Phi-\mathrm{id}\|_\infty\le C H B\le C H^2 kK/N=o(1),\qquad
    \|\Phi'-1\|_\infty\le C H^2 B/N=o(1).                              \tag{11}
\]
These are degree-one lift estimates, not a rotation fitted afterwards. All clusters retain diameter at most $(1+o(1))\eta_N/N$; distinctness and the cyclic ordering are preserved. For this further shift, each trace changes by at most $2\pi m\delta_N$ by summing the pointwise exponential Lipschitz bound, and thus its full radial cost (also at the chosen moving width) obeys
\[
      {\cal E}_{N,a_N}(d^{\rm repair})\le \frac{C\delta_N^2}{N}\sum_{m\ge1}m e^{-a_N m/N}
      \le C N\delta_N^2/a_N^2\le C H^4 k^2K^2/(N a_N^2)=o(1),             \tag{12}
\]
since $K\le N^{1/8}$, $k^2\le K$, $H=O(\log N)$ and $a_N^{-2}=O(\log N)$. Use the square-root triangle inequality to combine (10),(12), then monotonicity of the positive radial weighting in a: every fixed a eventually exceeds $a_N$. This proves (1), with the stronger moving-width edit bound. For a fixed finite normalized prefix the weight comparison is $1\le e^{a_N B}e^{-a_N m/N}$ for $m/N\le B$; for any fixed compact clock weight use the bound $w(t) t e^{a t}$ against (1), proving (2). The absolute pair energy statements follow from the Hilbert-space reverse triangle and boundedness of the initial norm.

Define $W_N$ using the final repaired phases in the same actual eigenbasis. Each original labelled phase moved by at most $(K+\delta_N)/N$ in turns, so $\|W_N-U_N\|\le 2\pi(K+\delta_N)/N$ and the arbitrary adaptive-query bound follows by the exact prior trace-distance hybrid. The total determinant and the true prefix are (11)'s exact identities. For weak local count vectors, first compare original and pre-repair common origin: a discrepancy in a fixed bounded interval can occur only if one of $O(fN)$ edited labels lies inside before or after, whose joint probability by uniform origin is at most $O(f)$ via the union bound. The repair moves all labels by at most $\delta_N$ in unfolded units, producing mismatch only at endpoint strips of total length $O(\delta_N)$ with exact intensity one. Finite collections give the corresponding bounds uniformly. Hence the weak laws coincide on every subsequence, with only the actual common origin.

## 5. All higher moments diverge on this very same sequence

For each selected group, its final k labels lie within a common unfolded interval of length $(1+o(1))\eta_N\to0$. In the actual normalized Poisson density at any fixed width a, the contribution $X_{g,a}(s)$ of those k labels is nonnegative, and if the unfolded origin lies within distance 1 of the cluster's center it is at least $c_a k$ for all large N. This is the elementary positive Poisson lower bound on bounded microscopic distances, using $N(1-e^{-a/N})\to a$. The origin event has probability $2/N$. Events for different clusters may overlap; for every real $p\ge1$ this is harmless since $(\sum_g X_{g,a})^p\ge\sum_g X_{g,a}^p$ by positivity. Hence for each fixed $a>0, p>2$,
\[
       E X_{W,N,a}^p\ge c_{a,p}|J_N| k^p/N\ge c'_{a,p} f k^{p-1}
          =c'_{a,p}\frac{k^{p-2}}{\log^2(2+k)}\longrightarrow+\infty.       \tag{13}
\]
This uses the very same selected sequence, chosen before specifying any fixed a,p. For p=2, (1) instead controls the normalized squared Fourier mass at any fixed radial width (e.g. dominate $(m/N)e^{-a m/N}$ by a constant times $e^{-(a/2)m/N}$). Thus the threshold above order two isolates precisely why the positive cubic Ward statistic is new information, even if ordinary pair energy and weak laws were known for the literal fixed pin. The construction modifies the matrix, which is not the physical operator being tested; it does not disprove actual BGS or assert any realization of these invisible high-order defects by the literal kick. It is an information separation theorem complementing the prior query, prefix, and weak-to-pair transfer results. All analytic arguments, finite controls, and Lean algebraic kernels remain separately scoped.

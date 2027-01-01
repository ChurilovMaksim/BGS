# A vanishing physical-time window for every deterministic source: true full spectral testing against the equally heated clock

Let $t=t_N\in(0,T]$ for a fixed finite $T$, with
$$
 t_N\log N\longrightarrow\infty .
$$
On every odd dimension and arbitrary deterministic $N$-spectrum $x_N$ define $P_N^x,Q_N,P_N^0$ and the one-common-angle Gaussian laws $\mathcal G_x,\mathcal G_H,\mathcal G_0$ exactly as in [the fixed-time all-source comparison](any_deterministic_source_projective_heat_gaussian_comparison.md), but with the actual varying physical time $t_N$ in the Gaussian means and variances. Bars denote independent uniform common rotations, which minimize TV among arbitrary common rotation strategies. Then, uniformly in arbitrary deterministic source spectra for each such schedule,
$$
\begin{split}
 \big|{\rm TV}(\bar P_N^x,\bar P_N^0)-{\rm TV}(\mathcal G_x,\mathcal G_0)\big|&=o(1),\\
 \big|{\rm TV}(\bar P_N^x,Q_N)-{\rm TV}(\mathcal G_x,\mathcal G_H)\big|&=o(1).
\end{split}\tag{1}
$$
In the second comparison, when $t_N\to0$, both distances in fact tend to one irrespective of the source; the first comparison is the substantive equally heated-clock test. The complete result is not a fixed-time statement followed by an interchange of limits. The proof needs new simultaneous tall-column surgery and a simpler genuine triangular detection mechanism for arbitrarily large whitened shifts.

Put $v_j=1-e^{-jt}$, $\mu_j=e^{-jt/2}p_j/\sqrt j$, $\zeta_j=\mu_j/\sqrt{v_j}$, and $F_4=\sum|\zeta_j|^4$. On any family $F_4\le M$ for fixed $M$, the actual and dimensionwise Gaussian **full oriented likelihoods** have absolute $L^2$ difference $o(1)$ in a source-independent determinant-exact reference coupling; likewise their common-rotated versions. On any sequence $F_4\to\infty$ the actual and Gaussian optimally rotated TV gaps from their equally heated clock tend to one. In particular physical TV is classified at this vanishing-noise scale by the same moving Gaussian one-angle experiment, not merely by convergence of finitely many traces. This is a global distinguishability statement after genuine heat, not deheating or weak unheated BGS.

## 1. Uniform grand norm for the low fourth-energy class

Write $a=e^{t/2}$, $q=e^{-t}$. Eventually $t\ge1/\log N$. From $F_4\le M$,
$$
 |p_j|\le\min(N,M^{1/4}\sqrt{jv_j}\,e^{jt/2})\le\min(N,M^{1/4}\sqrt j\,a^j).
$$
Use $J=\lceil4\log N/t\rceil$, $j_0=\lceil 2\log N/t\rceil$, and the exact trace character diagonal $M_r$ of the fixed-time source. For each of the radii below, its product log normalizer is $O_T(1/t)$: expand $-\log(1-r^{2j})$ into its positive series and sum in $j$, using $r=e^{-c t}$ where $c$ is bounded away from zero. The following three bounds hold uniformly:
$$
\begin{split}
 \log M_{q\exp(2t/\log N)}&=O_{M,T}(1/t+\sqrt{\log N/t})=o(\log N),\\
 \log M_{\exp(-t/2+t/\log N)}&=O_{M,T}(N/t),\\
 \log M_{q\exp(2\delta t)}&=O_{M,T,\delta}((1+N^{4\delta})/t),\quad 0<\delta<1/10.
\end{split}\tag{2}
$$
For the first sum restrict initially to $j\le J$: the tilt is bounded by $e^{8+o(1)}$, while $\sum|\mu_j|^2\le\sqrt{JM}$ on this set. Above $J$ the $N^2$ cap gives $O_T(N^{-2}/t)$ by geometric summation. The first claim uses the precise $t\log N\to\infty$. For the second and third sums split at $j_0$: below it sum respectively a geometric $M^{1/2}\exp((t/2+t/\log N)j)$ and $M^{1/2} e^{2\delta tj}$, above it use $N^2 r^j/j$. At $j_0$ the low sums' largest terms are $O_T(N)$ and $O_T(N^{4\delta})$, respectively. Both summed tails are bounded by these largest terms times $O_T(1/t)$ (the factor $1/j$ can be discarded). 

Set $K=\lfloor\log^4 N\rfloor$. For $K<D\le N/\log^2N$ the bound $c\ge(m+b)^2+D-D^2/N$ and the first tilted norm in (2) give an exponential tail $\le\exp(-c_1\log^2 N)$ in the squared coefficients, including the $O_T(1+t^{-1/2})$ middle-integer Gaussian sum. The model tail $D>K$ follows directly from that same bound. For $D>N/\log^2 N$ and maximum column height less than $\delta N$, use $c\ge(m+b)^2+(1-\delta)D$ and the third tilted norm; the gain at least $c_\delta t N/\log^2N$ dominates $O(N^{4\delta}/t)$. For $D>N\log^5N$, the universal $c\ge(m+b)^2+D/2$ and second tilt give a gain $tD/\log N\ge N\log^3N$, beating $O(N/t)$. These three arguments leave only long columns at intermediate degrees. The single-column bound in the fixed-time proof would cost $\log M_{a^{-1}}$, which alone has not been shown small enough relative to $tN$ here.

## 2. Iterated large-column surgery avoids that loss

For the generating elementary symmetric coefficients choose $\eta=t/8$. The actual cap gives
$$
 |e_h(p)|\le \exp(\eta h+S_N),\quad
 S_N=\sum_{j\ge1}e^{-\eta j}|p_j|/j=O_{M,T}(N^{3/4}/t).
 \tag{3}
$$
Indeed below $j_0$ the summands are at most $M^{1/4} e^{3tj/8}/\sqrt j$, and geometric summation gives the bound; above $j_0$ use $N$ and the same exponential tail. The formula is Cauchy's bound for the generating determinant at radius $e^{-\eta}$. It also holds with the conjugated alphabet.

For $D\le N\log^5N$ apply the exact mixed first-column Bernstein identity from the critical moving experiment successively, on either alphabet with column height at least $\delta N$, until the remaining two partitions have all heights less than $\delta N$. Expand every branch, not merely a selected shape. For one branch let $L$ be the sum of removed column heights, $S$ the number of additionally removed horizontal-strip boxes in both alphabets, $D'=D-L-S$ the residual degree, and $m_*$ the number of column surgeries. Then $m_*\le D/(\delta N)=O_\delta(\log^5N)$ and $L\ge\delta N$. At each step an elementary factor has degree $h=\ell+u-v\le\ell+u+v$, where $u,v$ count the horizontal strips; if $h<0$ the term is zero. Thus their product has absolute squared magnitude at most
$$
 \exp(2\eta(L+S)+2m_* S_N).
$$
The number of possible pairs of partitions of degrees at most $D$ is at most $\exp(O(\sqrt{D+1}))$ by the ordinary partition generating product; the number of complete branches is bounded by this expression to the power $1+m_*$. Its logarithm is $o(tN)$, uniformly in this intermediate range, since $t\ge1/\log N$.

We compare the original true linear Casimir with the exact boxes removed in this **same branch**. In the middle-weight coordinates it is the sum of $f(h)=h(1-h/N)$ over all physical edge columns, whose heights are at most $N/2$. Removing a chosen whole column adds $f(\ell)\ge\ell/2$ to the decrease. Removing one horizontal-strip box lowers a column height from $h$ to $h-1$, giving the nonnegative decrement $f(h)-f(h-1)=1-(2h-1)/N$. A strip removes at most one box from each column; the number of deletions in columns with height at least $\delta N$ before that step is at most $D/(\delta N)$ per step (across both alphabets). Therefore the total $S_{\rm tall}$ of these exceptional deletions is $O_\delta((D/N)^2)=O_\delta(\log^{10}N)$, while every other deletion costs at least $1-2\delta$. The residual columns have height below $\delta N$. Telescoping exactly,
$$
 c_{\rm lin}\ge L/2+(1-2\delta)(S-S_{\rm tall})+(1-\delta)D'.
$$
The squared residual character is bounded by $M_{q e^{2\delta t}}\exp((1-2\delta)tD')$ using (2). After multiplying by the original squared heat weight $e^{-t c_{\rm lin}}$, the exponent depending on the branch boxes is thus bounded above by
$$
 -t L/4-t(3/4-2\delta)(S-S_{\rm tall})-\delta tD' + t S_{\rm tall}/4 .
$$
All discarded errors are $o(tN)$: $m_*S_N=O(N^{3/4}\log^6N)$, the branch counting cost as above, $N^{4\delta}/t=o(tN)$, and $t S_{\rm tall}=o(tN)$. Using the squared triangle bound with the branch count, each original high-column character's squared coefficient (excluding the harmless $m+b$ part) is $\le\exp(-c_\delta tN)$ uniformly. The number of original partitions in the intermediate degrees contributes only $\exp(o(tN))$ (including the number of possible degrees), and the sum over $m$ is $O_T(1+t^{-1/2})$. Hence the complete remaining height sector is exponentially tiny at scale $tN$. We did not assume that one first column dominates total degree, and the strips are paid by the original physical Casimir rather than by an incompatible final partition.

Restrict now to $D\le K$ and $|m|\le L_0=\lfloor\log^2N\rfloor$ (the other middle charges cost $\exp(-c\log^3N)$). The endpoint model squared norm is $N^{o(1)}$ by the first bound of (2) and the circle determinant factor. The relative multiplier difference of the retained true and ideal heat is $O_T((K+L_0)^2/N)$ by the exact Casimir expansion. The reference coupling and growing Haar trace approximation of the fixed-time source apply with the present polylogarithmic $K,L_0$: the Gaussian coordinate mismatch is at most $\exp(-N^{1/2})$, and stable Haar fourth moments, determinant shift and finite charge sums still cost $o(1)$ in absolute $L^2$. The full model and actual tails just proved are negligible, so the determinant-exact entire-density comparison follows. On the retained degree block the physical common-angle projection and the model projection select the same middle-zero and balanced charges; both kill or contract the rest. The clock itself has $F_4=o(1)$ by its exact traces at multiples of $N$. The same reference coupling therefore proves both TV comparisons in (1) on the bounded $F_4$ branch.

## 3. The arbitrary-source divergent regime has an invariant test at the actual time

Retain the damped normalized-martingale proof in the fixed-time source at $J=\lceil4\log N/t\rceil=O(\log^2 N)$. Its triangular drift and exact positive/pseudo complex brackets remain unchanged at every finite $N,t$. In the bounded maximum case $\sup|\zeta_j|\le A$, the unwhitened amplitudes $\mu_j$ are at most $A$, so the stop through $2J$, deterministic bracket approximation and positive-matrix square-root coupling give a Euclidean error $O_P((1+\log N)^C/\sqrt N)$, for an absolute exponent $C$, in the first $J$ damped terminal normalized traces (all constants can be uniform for $t\le T$). Whitening multiplies by at most $1/\sqrt{1-e^{-t}}=O_T(\sqrt{\log N})$; the total Euclidean error remains polylogarithmic over $\sqrt N$. The fourth whitened-energy tail past $J$ is $o(1)$ by the exact $N$ trace cap. With $S=\sum_{j\le J}|\zeta_j|^4\to\infty$, the invariant statistic of the whitened observed vector
$$
 \mathcal T(w)=\sum_{j\le J}|\zeta_j|^2(|w_j|^2-1)
$$
has mean $S$, variance at most $(1+2A^2)S$ under the actual Gaussian prediction, and mean zero, variance $S$ under the equally heated clock Gaussian. The Euclidean coupling transfers the gap at threshold $S/2$ to the true heat, since the whitened Gaussian vector has norm $O_P(\sqrt J)$ and the weights are bounded. The clock has the very same Euclidean martingale coupling: its means through $2J<N$ vanish exactly and even its maximum over all modes tends to zero, by the cap and its first nonzero trace at $N$. After whitening the error is again polylogarithmic over $\sqrt N$. Thus the same raw radial statistic is valid on the true clock, without inferring statistic transport merely from abstract Markov equivalence. Both true and Gaussian gaps against their equally heated clock tend to one.

For unbounded maximum whitened amplitude we use a **first-crossing** device that avoids any assumption $k t\to\infty$. Suppose $\max|\zeta_j|\to\infty$ and all potential candidates are within $J$ (beyond it the trace cap makes the maximum $o(1)$). Write $\phi_j(u)$ for the damped unnormalized traces. If some initial $|\phi_j(0)|\ge N^{1/4}$, take the smallest such index $k\le J$. All strictly earlier modes start below $N^{1/4}$. Stop the earlier modes at $2(N^{1/4}+(1+\log N)^2)$; the same martingale suprema and triangular drift give a no-stop event of probability tending to one, since integrated drift there is $O_T(J^2(N^{1/4}+(1+\log N)^2)^2/N)=o(1)$. Crucially the drift of $\phi_k$ involves only these earlier modes, so its integrated drift is also $o(1)$ regardless of its own size. Terminal martingale size is $O_P(\sqrt{kv_k})$ by the exact conjugate bracket, negligible against $N^{1/4}$. Hence the observed whitened modulus at this index diverges in probability, whereas the true clock has the standard Gaussian modulus up to $o_P(1)$ in the direct Euclidean coupling just noted, uniformly for the moving index.

If instead all initial $|\phi_j(0)|<N^{1/4}$ through $J$, stop all of them at the preceding threshold and select the index $k$ maximizing $|\zeta_k|$. The same uniform drift bound is polylogarithmic over $\sqrt N$, negligible even against the small possible raw signal, because $|\phi_k(0)|=\sqrt{kv_k}|\zeta_k|\ge c_T(\log N)^{-1/2}$ eventually. Its terminal martingale is again $O_P(\sqrt{kv_k})$, relative $o_P(1)$ to this raw signal by $|\zeta_k|\to\infty$. Thus the true whitened modulus test separates from the coupled true clock; the Gaussian version separates directly by its diverging mean modulus. Applying the usual subsequence dichotomy for bounded or diverging maxima proves the clock comparison on all sequences $F_4\to\infty$.

For Haar when $t_N\to0$ there is an even simpler exact modulus test. The genuine first trace has exact damped deterministic mean and noise with complex variance at most $1-e^{-t}\le t$; its modulus is within $t^{1/4}$ of the deterministic damped modulus with probability $1-o(1)$, regardless of the initial trace size. Haar's first trace converges in law to a proper complex Gaussian, whose modulus distribution is continuous; convergence of its one-dimensional CDF is uniform, so a moving interval of length $2t^{1/4}$ has probability $o(1)$. The same holds for the Gaussian prediction. If along a subsequence $t_N$ is bounded below, the radial and first-crossing tests above also compare to Haar with uniformly bounded whitening factors: under Haar the centered statistic has bounded mean $A^2\sum_{j\ge1}(1/v_j-1)=O(1)$, variance $O(S)$ by exact stable moments; a divergent whitened modulus also separates. The previously established bounded-energy true/reference coupling covers this subsequence as well.

Finally every violating sequence for (1) has a further subsequence on which $F_4$ is bounded or diverges and $t_N$ tends to zero or stays away from zero. The proved conclusions in all four cases give the asserted uniform absolute errors. We do not claim the same window when $t_N\log N=O(1)$: the product norm $O(1/t)$ and the low-degree comparison at that time would require further mechanisms. This result is complementary to local heat universality and leaves the original unheated fixed-phase signed and Sine-two claims open.

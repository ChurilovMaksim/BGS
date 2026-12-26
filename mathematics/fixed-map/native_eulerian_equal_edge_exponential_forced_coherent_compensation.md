# Exponential equal-edge Eulerian rewirings and forced internal coherent compensation

**Registry:** BGS-TRACE-1391.

# Eulerian rewirings and exponentially large compensating sectors {#sec:eulerian-forced-compensation}

The ordinary cyclic diagonal does not exhaust the pairs of paths having identical edge weights. This distinction is substantial at Heisenberg time. The following result uses the exact unitary step, uniform one-step stochastic mixing, and the polynomial entry bound, without any independent-phase hypothesis.

Retain the actual kick-eigenbasis step $M=M_N$, set $P_{uv}=|M_{uv}|^2$, and suppose $$\|P-J_N\|_{2\to2}\leq\rho<1,\qquad
 p_*=\max_{u,v}P_{uv}\leq C N^{-c_0},\qquad
 J_N=N^{-1}\mathbf1\mathbf1^{\mathsf T}.$$ For the physical diagonal kick $D_t$, write $U_t=D_tM$. For a rooted cyclic word $\mathbf i=(i_0,\ldots,i_{m-1})$, let $$A_t(\mathbf i)=\prod_{r\bmod m}(U_t)_{i_{r+1},i_r},\qquad
 E_{uv}(\mathbf i)=\#\{r:i_r=v,\ i_{r+1}=u\}.$$ Its directed edge multiplicity array $E(\mathbf i)$ determines the entire scalar amplitude, including its phase. In particular, words with the same array have identical amplitudes for every real $t$.

Let $S_{\rm same}(m)$ denote the pair sum over all equal directed edge arrays, including all rooted words, and $S_{\rm diff,t}(m)$ its complement. Then $$|\operatorname{Tr}U_t^m|^2=S_{\rm same}(m)+S_{\rm diff,t}(m).
 \label{eq:eulerian-exact-sector-split}$$ The first term is nonnegative and independent of $t$; the second is real by pair symmetry. Denote by $S_{\rm same,nr}$ the nonrotational part of the equal-edge sector (the target is not a cyclic rotation of the source).

::: theorem
[]{#thm:eulerian-exponential-compensation label="thm:eulerian-exponential-compensation"} Fix $0<a<b<\infty$. Along every sequence $aN\leq m\leq bN$, $m/N\to s$, one has $$\liminf_{N\to\infty}\frac1N\log S_{\rm same,nr}(m)
 \ \geq\
 \Phi(s):=e^{-s}\sum_{d=3}^{\infty}\frac{s^d}{d!}
                                      \log((d-1)!)>0.
 \label{eq:eulerian-entropy-rate}$$ Consequently there is $c>0$, uniform for $aN\leq m\leq bN$ and real $t$, such that, for all sufficiently large $N$, $$S_{\rm same,nr}(m)\geq e^{cN},\qquad
 S_{\rm diff,t}(m)\leq -e^{cN}.
 \label{eq:eulerian-forced-exponential-sign}$$ The two sectors thus have exponentially large compensating magnitudes; their sum is the original squared trace, bounded above by $N^2$.
:::

::: proof
*Proof.* We first establish the occupation and repeated-edge estimates needed for the enumeration. Write $A=A_0$ and $$Z_m=\operatorname{Tr}P^m=1+O(N\rho^m),\qquad
 \mu_m(\mathbf i)=Z_m^{-1}|A(\mathbf i)|^2.$$ This is the closed incoherent probability on rooted cyclic words. Under $\mu_m$, write $d_v=\#\{r:i_r=v\}$.

For any fixed set of distinct labels, their occupation counts jointly converge to independent Poisson variables of mean $s$, uniformly in the selected labels along $m/N\to s$. Here is the factorial-moment argument. Expand a fixed mixed factorial moment of total order $k$ over the distinct prescribed positions, whose exact joint probability is $Z_m^{-1}$ times the product of the $k$ required entries of the stochastic powers at the successive cyclic gaps. Choose $H=C_k\log N$ such that long-gap entries are $N^{-1}(1+o(1))$ uniformly. Configurations with all gaps at least $H$ supply the limiting product of factorial moments. In the remaining configurations, group the $k$ positions into $q\geq1$ clusters separated by long gaps. For a given cluster-size pattern their number is $O_k(m^qH^{k-q})$, and their weight is at most $C_kN^{-q}p_*^{k-q}$: every short positive stochastic power has maximal entry at most $p_*$. Thus their combined contribution is $O_k((m/N)^q(Hp_*)^{k-q})=o(1)$ for $q<k$. Uniform tightness and moment determinacy of independent Poisson variables complete the argument. The one- and two-label versions in particular imply, by a second moment calculation, convergence in probability of the empirical fraction of labels of each fixed occupation $d$ to $e^{-s}s^d/d!$.

Next put $$R(\mathbf i)=\sum_{u,v}E_{uv}(\mathbf i)(E_{uv}(\mathbf i)-1),$$ the number of ordered distinct edge-start positions with coincident directed edge. For lag $2\leq h\leq m-2$, the exact probability of coincident edges at two prescribed starts of lag $h$ is $$\frac1{Z_m}\sum_{u,v}
   P_{u,v}^2(P^{h-1})_{v,u}(P^{m-h-1})_{v,u}.
 \label{eq:eulerian-edge-collision-bridge}$$ If both bridging lags are at least $H=C\log N$, this is $O(p_*/N)$, by $\sum_{u,v}P_{u,v}^2\leq Np_*$. If one positive bridging lag is less than $H$, the other is long, and the bound is $O(p_*^2)$ for these short-gap configurations, using the entrywise cap on every positive stochastic power. For $h=1$ or $h=m-1$, coincidence requires a double self-loop, with probability $Z_m^{-1}\sum_v P_{v,v}^2(P^{m-2})_{v,v}=O(p_*^2)$. Consequently $$\mathbb E_{\mu_m}R=O(Np_*+N\log N\,p_*^2)=o(N).
 \label{eq:eulerian-edge-collision-small}$$ In particular the parallel-edge factorial contribution satisfies $$L(\mathbf i):=\sum_{u,v}\log(E_{uv}(\mathbf i)!)
                \leq \tfrac12R(\mathbf i)=o(N)
 \quad\text{in probability}.
 \label{eq:eulerian-parallel-factorial}$$

We now count Eulerian realizations of a given source word's directed multigraph. Its occupied vertices form a strongly connected balanced directed multigraph, since the original cyclic path traverses them all. Label every physical edge occurrence by a distinct auxiliary identity. Fix the root $i_0$. At every other occupied vertex choose one outgoing edge along a shortest directed path to the root. These selected edges have strictly decreasing distance to the root and give a last-exit tree. At the root order all outgoing edge identities arbitrarily; at every other occupied vertex order its outgoing edge identities arbitrarily subject only to the selected tree edge being last.

Starting at the root, successively traverse the next unused outgoing edge in these prescribed orders. A stopped trail must be at the root: at a different endpoint it would have used one more incoming than outgoing edge, contrary to balance and exhaustion of the outgoing edges there. If a stopped closed trail has not used all edges, choose a vertex with an unused outgoing edge. Its last tree edge remains unused, and hence the next vertex along that edge has an unused incoming edge. Balance of the closed trail implies that this next vertex has an unused outgoing edge as well. Following the last-exit tree reaches the root, contradicting its exhaustion. Thus every prescribed choice of orders gives a full Eulerian tour. All the orders are recoverable from the labeled tour.

Writing $F(\mathbf i)=\sum_{v:d_v\geq1}\log((d_v-1)!)$, the number of rooted labeled tours so obtained is at least $$d_{i_0}!\prod_{v\ne i_0,\ d_v\geq1}(d_v-1)!
               \geq e^{F(\mathbf i)}.$$ A given rooted sequence of vertex labels arises from at most $\prod_{u,v} E_{uv}!$ labeled tours, since this is the number of assignments of the parallel edge identities to its specified directed edge occurrences. There are therefore at least $$e^{F(\mathbf i)-L(\mathbf i)}-m
 \label{eq:eulerian-nonrot-count}$$ distinct nonrotational rooted target words with exactly the original directed edge array, whenever the right-hand side is positive. We subtracted the maximal possible number $m$ of source rotations.

By empirical Poisson convergence, $$\frac{F(\mathbf i)}N\longrightarrow\Phi(s)
                    \quad\text{in probability under }\mu_m.$$ Indeed, this follows immediately for a finite truncation of $\log((d-1)!)$, taken as zero for $d=0,1,2$. For the remaining tail, $\log((d-1)!)\leq d\log d\leq\eta_Dd^2$ for $d>D$, with $\eta_D\to0$; the uniform second occupation moment gives $\mathbb E_{\mu_m}(N^{-1}\sum_vd_v^2)=O(1)$. Markov's inequality thus removes the tail uniformly. The displayed series for $\Phi$ is continuous and strictly positive on compact positive $s$-intervals.

Combining with [\[eq:eulerian-parallel-factorial\]](#eq:eulerian-parallel-factorial){reference-type="eqref" reference="eq:eulerian-parallel-factorial"}, for each $\eta\in(0,\Phi(s))$, a set of source words of $\mu_m$-probability $1-o(1)$ have $F-L\geq(\Phi(s)-\eta)N$. By [\[eq:eulerian-nonrot-count\]](#eq:eulerian-nonrot-count){reference-type="eqref" reference="eq:eulerian-nonrot-count"}, each has at least $e^{(\Phi(s)-\eta)N}-m$ distinct nonrotational equal-edge targets. Every corresponding pair has exactly the positive weight $|A(\mathbf i)|^2$. Summing over the rooted source words gives $$S_{\rm same,nr}(m)\geq
 Z_m(1-o(1))\big[e^{(\Phi(s)-\eta)N}-m\big].$$ This proves [\[eq:eulerian-entropy-rate\]](#eq:eulerian-entropy-rate){reference-type="eqref" reference="eq:eulerian-entropy-rate"}. Compactness of $[a,b]$ and the positive minimum of $\Phi$ give its uniform exponential consequence. Finally [\[eq:eulerian-exact-sector-split\]](#eq:eulerian-exact-sector-split){reference-type="eqref" reference="eq:eulerian-exact-sector-split"} and $|\operatorname{Tr}U_t^m|^2\leq N^2$ imply [\[eq:eulerian-forced-exponential-sign\]](#eq:eulerian-forced-exponential-sign){reference-type="eqref" reference="eq:eulerian-forced-exponential-sign"} after reducing $c$. ◻
:::

A simple local manifestation of this phenomenon is the reconnection at two interlaced double visits. Suppose distinct labels $x,y$ occur exactly twice, at positions $r_1,s_1,r_2,s_2$ in cyclic order. With $\sigma(r)=r+1$, replace the successor permutation by $$\sigma'=\sigma(r_1\,r_2)(s_1\,s_2).$$ The first swap splits the cycle at the two $x$-visits; interlacing places the two $y$-visits in different resulting cycles; the second swap merges them. Since both swaps interchange successors of equal labels, the directed edge array is exactly unchanged. If the two predecessor labels and the two successor labels at each of $x,y$ are distinct, the intrinsic predecessor-to-successor pairing map is changed precisely at these labels. The resulting cyclic word is not a rotation of the source. This explicit reconnection illustrates how coherently identical edge weights can occur without any short shift or common long positional alignment.

For nonnegative canonical weights on a fixed Heisenberg interval, the exact splitting [\[eq:eulerian-exact-sector-split\]](#eq:eulerian-exact-sector-split){reference-type="eqref" reference="eq:eulerian-exact-sector-split"} must retain both sectors: their normalized aggregates can still be exponentially large with opposite signs. The theorem is not an estimate of their compensated difference. In particular it neither proves nor disproves the convergence of the complete unmarked canonical statistic to its random-matrix benchmark. It establishes instead a required mechanism of nonperturbative cancellation, even for a uniformly mixing one-step transition and uniformly delocalized individual kick-basis entries.

::: corollary
[]{#cor:eulerian-equal-occupation-compensation label="cor:eulerian-equal-occupation-compensation"} Under the same hypotheses, the complete signed pair sum over equal occupations but different directed edge arrays is at most $-e^{cN}$, uniformly in the Heisenberg interval and real coupling.
:::

::: proof
*Proof.* The equal-edge sector belongs to the equal-occupation sector. The complete equal-occupation signed sum is exactly $$\int_{\mathbb T^N}
       |\operatorname{Tr}(\operatorname{diag}(z)M)^m|^2\,dz ,$$ by the finite Fourier occupation projector, with normalized Haar measure. It lies in $[0,N^2]$ by unitarity. Subtract the equal-edge lower bound in Theorem [\[thm:eulerian-exponential-compensation\]](#thm:eulerian-exponential-compensation){reference-type="ref" reference="thm:eulerian-exponential-compensation"}. The physical diagonal phases cancel throughout this equal-occupation sector, so the resulting complete complementary sign holds at every real coupling, including the literal pin. ◻
:::

Thus exponential compensation is already necessary inside the exact global occupation class, without invoking contributions of differing occupations. The latter still remain part of the unmarked problem.

::: corollary
[]{#cor:eulerian-classwise-cancellation label="cor:eulerian-classwise-cancellation"} For an occupation vector $\mathbf n$, let $\mathcal E(\mathbf n)$ be its directed edge arrays which occur among rooted words. For $e\in\mathcal E(\mathbf n)$, put $B_e=\sum_{\mathbf i:E(\mathbf i)=e}A_0(\mathbf i)$. Define $$D_{\mathbf n}=\sum_{e\in\mathcal E(\mathbf n)}|B_e|^2,\qquad
 F_{\mathbf n}=\left|\sum_{e\in\mathcal E(\mathbf n)}B_e\right|^2,
 \qquad
 \nu_N(\mathbf n)=\frac{D_{\mathbf n}}{\sum_{\mathbf u}D_{\mathbf u}} .$$ If $c>0$ is chosen so that the equal-edge sector is at least $e^{cN}$ as in Theorem [\[thm:eulerian-exponential-compensation\]](#thm:eulerian-exponential-compensation){reference-type="ref" reference="thm:eulerian-exponential-compensation"}, then $$\nu_N\left\{\mathbf n:
          F_{\mathbf n}\geq e^{-cN/2}D_{\mathbf n}\right\}
               \leq N^2e^{-cN/2}.$$ The ratio is considered only when $D_{\mathbf n}>0$, which has full $\nu_N$-measure.
:::

::: proof
*Proof.* Exactly $\sum_{\mathbf n}D_{\mathbf n}=S_{\rm same}(m)\geq e^{cN}$, whereas the finite Fourier occupation projection gives $\sum_{\mathbf n}F_{\mathbf n}\leq N^2$. Hence the $\nu_N$-expectation of $F_{\mathbf n}/D_{\mathbf n}$ is at most $N^2e^{-cN}$, and Markov's inequality proves the result. ◻
:::

In particular exponential relative compensation occurs in a set of occupation classes of asymptotically full edge-diagonal mass. The measure $\nu_N$ is not the uniform distribution on occupation vectors, nor the incoherent occupation distribution.

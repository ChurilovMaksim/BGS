# Nonnative sharp logarithmic weighted-charge cap despite constant monitored gap

**Registry:** BGS-TRACE-1511.

## A comparison with sharp logarithmic weighted charge concentration {#subsec:nonnative-log-row-sharp-comparison}

The following comparison is not the fixed classical map. It shows that logarithmic mixed Weyl-entry estimates, exact projective phase independence, the stochastic pair Gram identities, and even a constant complementary monitored contraction do not by themselves imply an order-one canonical statistic.

Fix $c>0$. For $N=41^n$ choose a power $L=41^j$ dividing $N$ such that $2c\log N<L\leq82c\log N$. For all sufficiently large $N$ this is possible. Let $D_0$ have every $L$-th root of unity with multiplicity $N/L$. Write $b_i\in\{0,\ldots,L-1\}$ for the corresponding residues and choose $$\theta_i=2\pi b_i/L+\epsilon_i,\qquad
  |\epsilon_i|<N^{-4},$$ with no nontrivial integer projective phase relation modulo $2\pi$. Such perturbations exist in every open perturbation box by exclusion of countably many affine hyperplanes. For a concrete choice, if $p_1,\ldots,p_N$ are the first $N$ primes, take $\epsilon_i=N^{-5}\sqrt{p_i}/\sqrt{p_N}$. Rational linear independence of the square roots of distinct primes and transcendence of $\pi$ give the asserted projective independence. Let $D=\operatorname{diag}(e^{i\theta_i})$ and consider $$U=VDV^*,$$ where the unitary $V$ will be chosen below. All comparison quantities concern this $U$, not the prescribed nonlinear propagator.

#### Logarithmic mixed Weyl bounds.

Use the normalized Hilbert--Schmidt inner product $\langle X,Y\rangle_{2,N}=N^{-1}\operatorname{Tr}(X^*Y)$ and the ordinary orthonormal Weyl basis $W_a$, with $a\in(\mathbb Z/N)^2$. Write $Q=\operatorname{Ad} U$. For $1\leq |r|\leq c\log N<L$, $$\operatorname{Tr}D_0^r=0,\qquad
 |\operatorname{Tr} D^r|\leq N|r|N^{-4}=o(1).$$ Choose $V$ initially with Haar probability measure on $U(N)$. The expectation of $\operatorname{Ad}(V D^r V^*)$ commutes with every unitary conjugation. The conjugation representation on traceless complex matrices is irreducible, and the trace of an adjoint action on the full operator space is the squared modulus of the matrix trace. Consequently the expected operator is scalar on the traceless component, with eigenvalue $$\lambda_r=\frac{|\operatorname{Tr}D^r|^2-1}{N^2-1}
            =O(N^{-2}).$$ For nonzero $a,b$, the function $$f_{a,b,r}(V)=
 \operatorname{tr}_N\!\left(
 W_a^*V D^r V^* W_b V D^{-r}V^*
 \right)$$ is $4/\sqrt N$-Lipschitz in the ordinary (unnormalized) Hilbert--Schmidt distance. This follows by telescoping the four unitary factors involving $V$ and $V^*$ and applying normalized trace Cauchy--Schwarz to each product. The real and imaginary parts have the same Lipschitz bound.

We use the Haar concentration inequality in E. S. Meckes, *The Random Matrix Theory of the Classical Compact Groups*, Cambridge University Press (2019), Theorem 5.17, p. 159. For a real $K$-Lipschitz function on $U(N)$ in the unnormalized Hilbert--Schmidt metric, the upper-tail estimate is $\exp(-(N-2)t^2/(24K^2))$; apply it to both signs of both parts of $f_{a,b,r}$. Taking $t=N^{-1/3}$ and summing the probabilities over $O(N^4\log N)$ label pairs and clocks gives probability tending to one of $$\big|\langle W_a,Q^rW_b\rangle_{2,N}\big|
   \leq C N^{-1/3},
 \qquad
 a,b\neq0,\quad 1\leq |r|\leq c\log N .
 \label{eq:comparison-log-mixed-Weyl}$$ Terms with one scalar label and one nonzero label vanish identically. Thus a deterministic $V$ exists for each $N$ with all these bounds. Positive Fejér tests give the $O(1/\log N)$ uniform nonzero-label spectral arc bound for arcs of angular radius $O(1/\log N)$, including the exact stationary diagonals of the Weyl commutant projector. In particular the centered stochastic pair Gram norm is $O(1/\log N)$. The stochastic unmonitored compressed powers on total zero also satisfy the full short-filter Hilbert--Schmidt bounds: their entries are squared one-copy Weyl entries, so [\[eq:comparison-log-mixed-Weyl\]](#eq:comparison-log-mixed-Weyl){reference-type="eqref" reference="eq:comparison-log-mixed-Weyl"} gives the same high-label squared-mass estimate with polynomial error.

#### The weighted microscopic charge concentration.

Index the spectral pairs by $\alpha=(i,j)$ and write $\xi_\alpha=\theta_i+\theta_j$. With the eigenbasis $\phi_i=Ve_i$, set $a_i(k)=\langle\phi_i,W_k\phi_i\rangle$ and define the exact pair Gram $${\cal W}_{ij,ln}
   =N^{-2}\sum_{k\in(\mathbb Z/N)^2}
       a_i(k)a_j(k)\overline{a_l(k)a_n(k)} .$$ This is positive semidefinite and entrywise nonnegative: its entries are the diagonal matrix-unit expectations of the orthogonal common-Weyl twirl $$P_0=N^{-2}\sum_k(\operatorname{Ad}W_k)^{\otimes2}.$$ The term $k=0$ gives the all-ones matrix divided by $N^2$; thus ${\cal W}\geq {\boldsymbol 1}{\boldsymbol 1}^*/N^2$. The weighted total-charge spectral measure $\nu_{P_0}$ of $Q^{\otimes2}$ with observation $P_0$ is the measure assigning weight ${\cal W}_{\alpha,\beta}$ to $\xi_\alpha-\xi_\beta$.

Partition the ordered pair indices by $b_i+b_j\bmod L$. Each bin contains exactly $N^2/L$ indices. Phases of two indices in the same bin differ by at most $4N^{-4}$ on the circle. For $I_N=[-1/N,1/N]$, writing $1_B$ for the indicator vector of a bin $B$, positivity and the exact uniform Gram term give $$\nu_{P_0}(I_N)
  \geq \sum_B 1_B^*{\cal W}1_B
  \geq L \frac{(N^2/L)^2}{N^2}
  =\frac{N^2}{L}.
 \label{eq:comparison-microscopic-weighted-lower}$$ The preceding row bounds give the matching upper order $O(N^2/\log N)$. Thus the logarithmic weighted cap is sharp within this comparison class, even though its exact zero-charge sector has only the matched unordered pairs.

#### Canonical recurrence clocks.

For each $m$ divisible by $L$ with $m\leq2N$, $$D_0^m=I,\qquad \|D^m-I\|\leq mN^{-4}=O(N^{-3}).$$ In particular $|\operatorname{tr}_N U^m|=1-O(N^{-3})$. A fixed interior interval of the original canonical window has the squared-tent weight $w(m/N)$ bounded below and contains $\asymp N/L$ such clocks. At the other clocks the unperturbed normalized trace vanishes and the error is $O(N^{-3})$. It follows that the comparison statistic satisfies $$V_N^{\rm cmp}
  :=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2
  \asymp N/L.$$ For the unmonitored fourth moment $${\cal Q}_m^{\rm cmp}
  :=\operatorname{Tr}(P_0 (Q^{\otimes2})^m)
  =N^{-2}\sum_k |\operatorname{Tr}(W_k U^m)|^4
  \geq N^{-2}|\operatorname{Tr}U^m|^4,$$ the same clocks imply $$\frac1N\sum_m w(m/N){\cal Q}_m^{\rm cmp}
       \geq c_1 N^2/L$$ for a fixed $c_1>0$.

#### A constant complementary monitored contraction.

The comparison may also be chosen with a stronger monitored gap than the logarithmic complementary gap established for the literal map. We give a separate verification, which does not change any of the recurrence clocks above.

For nonzero $a,b$ let $$X_{ab}=N\langle W_a,QW_b\rangle_{2,N}
       =\operatorname{Tr}(W_a^* V D V^* W_b V D^*V^*).$$ There exists a fixed $\eta>0$ such that, uniformly for all nonzero $a,b$ and all sufficiently large $N$, $$\mathbb{P}_V\{|X_{ab}|\geq\eta\}\geq0.9.
 \label{eq:comparison-uniform-small-ball}$$ To verify uniformity, consider any sequence of dimensions and labels $a_N,b_N$. The deterministic unitaries $W_{a_N}^*$, $W_{b_N}$ have uniformly bounded norm, so all their joint normalized $*$-moments converge along a subsequence by diagonal compactness. The deterministic $D$ has limiting Haar-circle $*$-moments: $\operatorname{tr}_N D^j\to0$ for every fixed nonzero $j$, since $L\to\infty$. The deterministic families have second-order limit distributions on this subsequence, with all trace cumulants of order at least two equal to zero.

Apply J. A. Mingo, P. Śniady and R. Speicher, *Second order freeness and fluctuations of random matrices: II. Unitary random matrices*, Advances in Mathematics **209** (2007), 212--240, Theorem 3.15 and Definition 2.5 (DOI `10.1016/j.aim.2006.05.003`). The theorem supplies second-order freeness of a deterministic family and an independently Haar-rotated deterministic family, with Gaussian trace fluctuations. The word defining $X_{ab}$ is cyclically alternating and centered in the limit. For its covariance with its complex conjugate, the identity cyclic matching contributes one, because all four factors are unitary. The odd cyclic rotations match distinct centered free algebras and vanish. The sole other even rotation contains $\operatorname{tr}_N D^2$ or its conjugate, so it too vanishes. Thus $\operatorname{Var}(X_{ab})\to1$ along the subsequence. The mean tends to zero by the preceding adjoint expectation calculation. The real and imaginary parts converge jointly to a possibly degenerate Gaussian on $\mathbb R^2$ with covariance trace one. After a real orthogonal rotation, some component has variance at least $1/2$, so the probability that the Euclidean norm is at most $\eta$ is at most an absolute $C\eta$, uniformly over these limiting Gaussians. Choose $\eta$ with $C\eta<0.1$. The closed-ball Portmanteau bound and subsequence contradiction prove [\[eq:comparison-uniform-small-ball\]](#eq:comparison-uniform-small-ball){reference-type="eqref" reference="eq:comparison-uniform-small-ball"} uniformly. No rate of second-order convergence is needed.

In the exact total-zero Weyl basis the monitored compression has entries $|\langle W_a,QW_b\rangle_{2,N}|^2$. The scalar coordinate is separated; on the $d=N^2-1$ nonzero labels its restriction $P$ is doubly stochastic. For any two nonzero rows set $$F_{ab}(V)=\sum_{k\ne0}\min(P_{ak},P_{bk}).$$ For each column $k$, [\[eq:comparison-uniform-small-ball\]](#eq:comparison-uniform-small-ball){reference-type="eqref" reference="eq:comparison-uniform-small-ball"} and the union bound give probability at least $0.8$ that both intensities are at least $\eta^2/N^2$. Hence $\mathbb E F_{ab}\geq0.7\eta^2$ for large $N$, uniformly over rows. The normalized Hilbert--Schmidt variation of the row-amplitude vector of $Q$ is at most $4\|V-V'\|_{\mathrm{HS}}/\sqrt N$. The corresponding probability row has $\ell^1$ variation at most twice this, by the difference-of-squares inequality and unit row norms. The absolute variation of the minimum of two real numbers is at most the sum of their individual variations. Consequently $F_{ab}$ is $16/\sqrt N$-Lipschitz in $V$. Haar concentration and the union bound over the $d^2$ row pairs give, with probability tending to one, $$F_{ab}(V)\geq\delta>0$$ for every $a,b\ne0$, with $\delta=0.35\eta^2$ fixed. Intersect this event with the event [\[eq:comparison-log-mixed-Weyl\]](#eq:comparison-log-mixed-Weyl){reference-type="eqref" reference="eq:comparison-log-mixed-Weyl"}.

For completeness, the Dobrushin estimate here is elementary. Split the difference of two probability rows into its equal-mass positive and negative parts. Their normalized images under $P$ are convex combinations of rows, every pair of which has overlap at least $\delta$. It follows that $\|(p-q)P\|_1\leq(1-\delta)\|p-q\|_1$. The uniform row is stationary, since $P$ is doubly stochastic. Iterating from individual coordinate rows gives $$\|P^m-J_d/d\|_{\infty\to\infty}\leq2(1-\delta)^m,\qquad
 \|P^m-J_d/d\|_{1\to1}\leq2 ,$$ where $J_d$ is the all-ones matrix. The Schur norm inequality therefore gives $$\|P^m-J_d/d\|_{2\to2}\leq2(1-\delta)^{m/2}.$$ Together with the separated scalar coordinate this is a constant complementary contraction off the two invariant directions, equivalently the identity and the copy swap. A deterministic choice of $V$ satisfying both this estimate and [\[eq:comparison-log-mixed-Weyl\]](#eq:comparison-log-mixed-Weyl){reference-type="eqref" reference="eq:comparison-log-mixed-Weyl"} thus exists for every sufficiently large $N$.

The countermodel establishes that logarithmic mixed singleton decay, its short-filter spectral-overlap consequences, the exact pair Gram, exact projective phase independence, and strong rank-two monitored contraction can coexist with [\[eq:comparison-microscopic-weighted-lower\]](#eq:comparison-microscopic-weighted-lower){reference-type="eqref" reference="eq:comparison-microscopic-weighted-lower"} and divergent canonical energy. It does not satisfy the prescribed native classical map, and no assertion is made that it satisfies all genuine geometric or affine-coset operator estimates of that map. In particular it is not evidence that the actual fixed-map BGS limit fails. It identifies the need for additional Heisenberg-scale information beyond these particular estimates.

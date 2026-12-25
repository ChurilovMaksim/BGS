# Two-way nonnative spectral comparison under vanishing eigenangle perturbations

**Registry:** BGS-TRACE-1347.

## A two-way canonical spectral perturbation comparison {#sec:spectral-jitter-rounding}

The preceding coherent joining analysis exhibits individual Pell recurrences after rounding the eigenangles of the true map. The following comparison strengthens that obstruction to conflicting values of the entire weighted canonical statistic, without changing any eigenvector. It is a nonnative spectral comparison: neither perturbed unitary is asserted to have the original Hamiltonian generator.

::: proposition
[]{#prop:spectral-jitter-rounding label="prop:spectral-jitter-rounding"} For any unitary $U_N$ in dimension $N=41^n$, choose an orthonormal eigenbasis. There exist deterministic unitaries $U_N^{\rm jitter},U_N^{\rm round}$ diagonal in that same basis, with simple eigenphase spectra and without nonzero balanced integral angle relations, such that $$\begin{aligned}
 \|U_N^{\rm jitter}-U_N\|&=O((\log N)/N),&
 \mathcal V_N(U_N^{\rm jitter})&\longrightarrow 8/3,\\
 \|U_N^{\rm round}-U_N\|&=O(1/N),&
 \liminf_N\mathcal V_N(U_N^{\rm round})&\ge35648/1681>21.2.
\end{aligned}$$ Here $\mathcal V_N(V)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}V^m|^2$ for the original $w(t)=16(1-4|t-3/2|)_+^2$. In particular, for the literal $U_N$ both comparisons preserve its original leading fixed-time Egorov identities and its chosen eigenvectors. More generally, normalized operator-norm differences for words with a total of $o(N/\log N)$ unitary or adjoint factors and arbitrary contractive insertions tend to zero.
:::

::: proof
*Proof.* Write the original phases as $\theta_i$ in radians. For jitter choose independent Gaussian shifts $\delta_i$ with variance $\sigma_N^2/N^2$, where $\sigma_N=\sqrt{C\log N}$ with fixed sufficiently large C. Replace each phase by $\theta_i+\delta_i$. The Gaussian tail bound and union bound give $\max_i|\delta_i|\le\sqrt{6C}(\log N)/N$ with probability at least $1-2N^{-2}$, hence the asserted unitary norm bound. Nontrivial balanced integral angle relations modulo $2\pi$ lie in a countable union of affine hyperplanes, Gaussian-null; simple spectrum is a special case.

By independence the exact expected power trace intensity is $$\mathbb E|\operatorname{Tr}(U_N^{\delta})^m|^2
 =N+e^{-\sigma_N^2(m/N)^2}(|\operatorname{Tr}U_N^m|^2-N).$$ The multiplier on the entire original support $5/4\le m/N\le7/4$ is a prescribed inverse power of N if C is sufficiently large. The original trace intensity is at most $N^2$. Thus $\mathbb E\mathcal V_N(U_N^\delta)=N^{-1}\sum_m w(m/N)+o(1)\to\int w=8/3$.

For concentration, discard the deterministic diagonal trace terms and write the residual as $N^{-2}\sum_m w(m/N)\sum_{i\ne j} Z_{ij,m}$ with $Z_{ij,m}=e^{im(\theta_i-\theta_j+\delta_i-\delta_j)}$. Expand its absolute squared fluctuation as the sum of covariances of $Z_{ij,m}$ with $\overline{Z_{kl,n}}$. Disjoint ordered index pairs have zero covariance. Pairs sharing exactly one index have their two unique Gaussian variables with coefficients of magnitudes m and n, so the expectation of their product has modulus at most $e^{-\sigma_N^2(m^2+n^2)/(2N^2)}$; the expectation-product term is smaller. There are $O(N^3)$ such pairs and $O(N^2)$ clock pairs before dividing by $N^4$, giving $o(1)$ by a sufficiently large fixed C. Identical or reversed ordered pairs have Gaussian coefficients of magnitudes $|m-n|$ or $|m+n|$. In both cases the covariance magnitude is bounded by $e^{-\sigma_N^2(m-n)^2/N^2}+O(N^{-A})$, with A large. There are $O(N^2)$ choices and $$\sum_{m,n\in[5N/4,7N/4]} e^{-\sigma_N^2(m-n)^2/N^2}
 \le C N(1+N/\sigma_N)=O(N^2/\sigma_N).$$ After normalization this gives $O(1/\sigma_N)$. Therefore the total variance tends to zero. Chebyshev, the maximum jitter bound, and the probability-one nondegeneracy allow deterministic choices at each large N with all these properties and canonical value tending to $8/3$.

For rounding, use the actual bare Pell period $T=5N/41$. Round every original angle to the nearest $T$-th root angle and add a generic deterministic offset of magnitude at most $N^{-3}$, avoiding the countably many angle-relation hyperplanes. This keeps the eigenvectors unchanged, gives simple spectrum, and changes the unitary by at most $\pi/T+N^{-3}$. At the four fixed upper clocks $m=jT$ for $j=11,12,13,14$, the rounded unitary differs after its power from identity by $O(N^{-2})$. Hence each squared normalized trace is $1-o(1)$. The canonical terms are nonnegative; these four alone give the lower bound $$\sum_{j=11}^{14}16(1-4|5j/41-3/2|)^2
     =\frac{3600+19600+11664+784}{1681}.$$ All remaining clocks are immaterial for this lower bound. Finally the elementary product telescope bounds differences of unitary words by the number of changed unitary factors times the uniform norm error, proving the stated temporal stability range. ◻
:::

The comparison does not yield either result for the original physical generator; it identifies a precision barrier for any argument using only leading semiclassical geometry, unchanged eigenvectors, and clock words confined to the stated pre-Heisenberg range. In particular exact phase nondegeneracy, global Haar convergence of the original phase measures when available, and preservation of that global convergence under the uniformly vanishing angle shifts do not circumvent this barrier.

# The literal Heisenberg propagator depolarizes a growing physical digit subsystem

Let $p=41$, $N=p^n$, $U=e^{iN10^{-80}A_N}M_N$ be the original zero-characteristic unitary, $Q=\mathrm{Ad}\,U$, $\tau_N=\mathrm{Tr}/N$, and $\Gamma=(\mathbb Z/N)^2$. The fixed dynamics are never randomized. Let $D\asymp N$ be integer. Write $\mathbb E_m$ for an empirical average of **the actual integer clocks** on a translated $D$-length interval. It may be the uniform average there, or any nonnegative weights of total one bounded by $C/D$ there. The bounds are uniform over its position. The original, unshifted canonical squared-tent band with its weights normalized to sum one is included. An $L^2_m$ rate describes how many actual clocks in that same band can be exceptional; it is not an ensemble of perturbed dynamics.

## 1. Complete signed transport on physical quantum registers

For $K=p^j\mid N$, split the actual position $x=d+Ky$, $0\le d<K,\ 0\le y<N/K$. The input on the **low digit quantum register** is arbitrary, including coherences and entanglement with an external reference. Put the unobserved higher digits in their maximally mixed state. Propagate with $U^m$, trace out the higher digits, and denote the resulting completely positive trace-preserving $K$-dimensional channel by
\[
  \Phi_m(X)=\mathrm{Tr}_{y}[U^m (X\otimes I_{N/K}/(N/K)) U^{-m}].
\]
Write $\mathcal D_K(X)=\tau_K(X) I_K$. Then
\[
   \left(\mathbb E_m\|\Phi_m-\mathcal D_K\|_\diamond^2\right)^{1/2}
       \le C K^{5/2}/\sqrt{\log N}.                                      \tag{1}
\]
For $K^5=o(\log N)$ the **full reduced quantum channel** tends to depolarizing at density-one clocks under the specified empirical law, in diamond norm (uniformly over entangled inputs). For the smooth canonical clock average itself the stronger *mean-channel* result is
\[
   \|\mathbb E_m\Phi_m-\mathcal D_K\|_\diamond \le C K^{5/2}/\log N .      \tag{2}
\]
Here (2) uses the normalized sampled squared tent, or nonnegative normalized translates/dilates of a fixed compact continuous piecewise $C^2$ window with derivative of bounded variation and nonzero integral at width comparable to $D$; it is **not** asserted for arbitrary jagged weights. It allows $K^{5/2}=o(\log N)$. Independent fixed changes of the physical Weyl-Clifford frames on the input and output are allowed, even depending on dimension, chosen before the clock. In particular the assertions are not restricted to classical outcomes in the position basis. Taking a maximum over all Clifford frames *after* observing a single clock is not assumed in (1).

**True row input and signed polarization.** TRACE1506, equation (all-label-log-spectral-row), gives for each nonzero ordinary Weyl $W_s$ and its probability $\mu_s=\langle W_s,E_Q(\cdot)W_s\rangle_{\mathrm{HS},N}$ the uniform bound $C/\log N$ for every angular arc of length $\le c/\log N$. Define the generally complex paired spectral measure $\sigma_{ba}=\langle W_b,E_Q(\cdot)W_a\rangle$. Cauchy--Schwarz on partitions gives $|\sigma_{ba}|(J)\le(\mu_b(J)\mu_a(J))^{1/2}$ for any Borel set $J$, hence its total variation is at most one. For nonzero $a,b$, its variation on every arc of length $1/D$ is at most $C/\log N$. The true signed coefficient is $c_{ba}(m)=\tau_N(W_b^*U^m W_a U^{-m})=\int e^{im\theta}\,d\sigma_{ba}(\theta)$. The scalar vector is an exactly reducing eigenvector, so entries involving just one zero label vanish, $c_{00}=1$.

Two elementary circle estimates, uniform in $a,b\ne0$, are
\[
   \mathbb E_m|c_{ba}(m)|^2\le C/\log N,\qquad
   |\mathbb E_m c_{ba}(m)|\le C/\log N\quad\text{for the smooth weights in (2)}. \tag{3}
\]
To see the first even at arbitrarily translated starts, majorize the interval by a constant times a **shifted** triangular time window of width $3D$ normalized by $D$. Positivity is used only on $|c_{ba}(m)|^2$. Its spectral integral kernel is the normalized Fejér kernel times a unimodular phase from the start, dominated by $C/(1+D^2\operatorname{dist}(\theta-\phi,2\pi\mathbb Z)^2)$. Integrate first in $\theta$ against $|\sigma_{ba}|$ using inverse-square summation of successive $1/D$ arcs from $\phi$, and then in $\phi$ against a measure of mass at most one. This is the polarized and translated variant of the diagonal estimate used in TRACE1535. For (2), a normalized sampled smooth window has second differences of $\ell^1$ norm $O(D^{-2})$: integrate the bounded variation measure of its first derivative against interval averages and include the normalization. Its total $\ell^1$ is one, so two differences bound the absolute Fourier kernel by the same $C/(1+D^2\operatorname{dist}(\theta,2\pi\mathbb Z)^2)$. One integration against $|\sigma_{ba}|$ proves the second estimate. Arbitrary modulation in clock time shifts the spectral center and leaves the latter bound unchanged.

**Growing quantum register, not $K^2$ independent classical tests.** Regard the physical copy $\mathcal A_K=M_K\otimes I$ in normalized HS space. Its elementary matrix $E_{db}\otimes I=P_d T^{b-d}$ where $T\psi(x)=\psi(x+1)$, and $P_d$ is the position filter $x\equiv d\bmod K$. There is no carry ambiguity: only output positions $d+Ky$ survive and their chosen input is exactly $b+Ky$. The filter is a linear combination of the $K$ characters $Z^{lN/K}$, $0\le l<K$, $Z\psi(x)=e^{2\pi ix/N}\psi(x)$. Hence the *entire* algebra sits in the span of at most $(2K-1)K$ ordinary Weyls with labels $(t,lN/K)$, $|t|<K$. The traceless algebra sits in the span with the single zero label removed by HS orthogonality. Using projections onto spans, instead of summing bounds for each digit matrix, avoids a growing Fourier-norm loss. Independent Clifford changes merely permute the two corresponding label lists and change phases.

Take normalized HS orthonormal traceless bases in the input and output algebras. Let $G_m$ be the matrix of the compressed conjugation $Q^m$ between them. The scalar component is exactly the depolarizing channel; trace preservation and unitality give zero off-scalar blocks. Thus $G_m$ is the nonzero block of the superoperator $\Phi_m-\mathcal D_K$ (using ordinary HS bases on both sides gives the same matrix). For both the individual operator and its smooth clock mean, its squared Frobenius norm is no larger than the sum of the squared entries in the two enlarged ordinary-Weyl lists. This follows twice by orthogonal projection contraction in HS norm and holds without independence among entries. By (3),
\[
 \mathbb E_m\|G_m\|_{\rm F}^2\le C K^4/\log N,\qquad
 \|\mathbb E_m G_m\|_{\rm F}\le C K^2/\log N                             \tag{4}
\]
in the corresponding two cases.

For clarity, any linear map $\Delta:M_K\to M_K$ obeys $\|\Delta\|_\diamond\le \sqrt K\,\|\Delta\|_{\mathrm{superop,F}}$. Indeed its unnormalized Choi matrix $J=\sum_{ab}E_{ab}\otimes\Delta(E_{ab})$ has $\|J\|_2=\|\Delta\|_{\mathrm{superop,F}}$ by entries. A trace-norm unit input on any ancilla tensored with $M_K$ is a convex combination (by singular value decomposition with nonnegative weights) of $|x\rangle\langle y|$ for unit bipartite $x,y$. Write $x=(A\otimes I)\sum_i|ii\rangle,\ y=(B\otimes I)\sum_i|ii\rangle$, where $A,B$ map $\mathbb C^K$ to the ancilla, $\|A\|_2=\|B\|_2=1$. The output is $(A\otimes I)J(B^*\otimes I)$, with trace norm at most $\|A\|_{\rm op}\|J\|_2\|B^*\otimes I\|_2\le\sqrt K\|J\|_2$. Applying this to (4) proves (1),(2). No estimate of the full $N$-dimensional channel in diamond norm is asserted.

## 2. Simultaneous all-subgroup mixing of the genuine Weyl energy

The positive distribution $P_m(s)=|\tau_N(W_s^*U^m)|^2$ has mass one; its ordinary symplectic characters are the true $c_{aa}(m)$, up to a harmless global Fourier sign (TRACE1535). It is not a distribution on perturbed gates. For every subgroup $H\le\Gamma$, every coset $t+H$, the smooth weights of (2) thus give
\[
 |\mathbb E_m P_m(t+H)-|H|/N^2|\le C/\log N,                             \tag{5}
\]
uniformly even for affine sets of density bounded away from zero or vanishing arbitrarily slowly. Indeed the coset indicator has coefficient $1/[\Gamma:H]$ times unit phases on its annihilator and zero elsewhere. In particular the true primitive-displacement fraction at the original clocks is $1-p^{-2}+O(1/\log N)$, while the fraction of labels of depth exactly $d<n$ is $(1-p^{-2})p^{-2d}+O(1/\log N)$; each fixed $d$ has a determined positive limit. In the exact positive frame 892b74f2, (5) gives for **all** its $Q_0=p^k<N/2$, with $w$ the unnormalized canonical squared tent and $V_N=\sum_m w_m P_m(0)$,
\[
 \frac{Q_0^2}{N}\mathbb E_B[T_B-V_N]=
 \frac{\sum_m w_m}{N}\left(1-\frac{Q_0^2}{N^2}+O(1/\log N)\right).
\]
Here the excluded set is the complete torsion subgroup of size $Q_0^2$; orientation averaging concerns measuring the single fixed dynamics. At $Q_0=N/p$ the previously negligible density correction is $1/p^2$, not zero. Neither side gives $V_N$ by itself.

There is also a genuine one-clock statement. Simultaneously for all affine subgroups, **including those selected after seeing the propagator at that clock**,
\[
 \left(\mathbb E_m\sup_{H,t}|P_m(t+H)-|H|/N^2|^2\right)^{1/2}
       \le C(\log N)^{-1/4}.                                              \tag{6}
\]
For $L=p^\ell$, let $p_m^{(L)}$ be the ordinary reduction of $P_m$ onto the $L^2$ residues mod $L$. Quotient Parseval and the first estimate in (3) give $\mathbb E_m\sum_x|p_m^{(L)}(x)-L^{-2}|^2\le C/\log N$, hence the rms total-variation distance from uniform is $\le CL/\sqrt{\log N}$. Every subgroup of index $\le L$ contains $L\Gamma$, and thus its cosets are events of this single reduction. When $[\Gamma:H]>L$, the finite abelian $p$-group $\Gamma/H$ has a quotient of order exactly $L$ (successively use its cyclic factors); thus $H$ is contained in an index-$L$ subgroup. Its coset mass is at most $L^{-1}$ plus that same total variation; its uniform density is also at most $L^{-1}$. The supremum in (6) is therefore bounded pointwise by the single total variation plus $L^{-1}$. Choose the $p$-power $L$ comparable to $(\log N)^{1/4}$. This is an additive discrepancy; it does not identify a $1/N^2$ relative single-cell probability.

A coordinate-free weak consequence for the actual commuting energy data is joint real-torus and $p$-adic equidistribution in empirical probability. At each finite depth $d$, map $s$ to $(s/N\bmod1,\ s\bmod p^d)$. Every nontrivial fixed character of that product lifts to a nonzero label for all sufficiently large $n$, so (3) makes the second moment of its $P_m$-integral tend to zero. Finite trigonometric approximation of continuous functions gives convergence to Haar product. Equivalently use any embeddings of the finite residues into $\mathbb Z_p^2$ that preserve the low digits; cylinder approximation gives the joint $\mathbb T^2\times\mathbb Z_p^2$ weak limit in probability. This statement concerns the commuting **displacement labels**, not simultaneous measurements of incompatible physical position/momentum observables.

**Boundaries.** The higher digits have actually been traced out in (1), and the $K$-digit input is coupled only to a maximally mixed higher-digit environment, not arbitrary preparation on the entire Hilbert space. Generic true-unitary reduced channels need not depolarize (the identity leaves the register intact). Finite readouts or averages over unphysical kicks were not substituted. The canonical scalar involves the single point $s=0$ at the much finer scale $\mathbb E_mP_m(0)\sim 1/N$, which (1)–(6) do not resolve. No conclusion on the full $8/3$ plateau or weak Sine-2 follows.

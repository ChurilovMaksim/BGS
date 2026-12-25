# Complete centered Heisenberg state fluctuations and deterministic coherent-energy obstruction

**Registry:** BGS-TRACE-1294.

## Centered Heisenberg return fluctuations and the coherent trace obstruction {#sec:native-centered-heisenberg-fluctuations}

The single-state recurrence theorem does not, by itself, evaluate the return energy. We now separate the two mechanisms at the scale of an individual Heisenberg clock. The centered fluctuations do obey a Gaussian decorrelation theorem for the actual map, whereas the coherent component is not eliminated by the randomness of the trial state. A comparison exhibiting an arbitrarily large discrepancy from the reference energy makes the need for control of this component explicit.

::: theorem
[]{#thm:native-heisenberg-centered-clt label="thm:native-heisenberg-centered-clt"} Let $U_N$ be the original fixed-strength, zero-boundary propagator on the tower $N=41^n$, and put $$q_m=N^{-1}\operatorname{Tr}U_N^m,\qquad
 Z_m(v)=\sqrt N\bigl(\langle v,U_N^mv\rangle-q_m\bigr).$$ The state $v$ is either a Haar unit vector or a flat state $N^{-1/2}(z_1,\ldots,z_N)$ in the native split-position basis, with independent uniform ninth roots of unity $z_j$. Let $m_1,\ldots,m_r$, for a fixed $r$, be independent integer clocks, independent also of $v$, distributed on fixed positive Heisenberg bands $aN\le m_j\le bN$, $0<a<b<\infty$, with each atom at most $C/N$. Then the conditional joint law over the state of $(Z_{m_1},\ldots,Z_{m_r})$ converges, in probability over the clocks, to $r$ independent proper circular complex Gaussians with variance one. The convergence of conditional characteristic functions is in clock $L^1$ as well, and persists after testing against arbitrary uniformly bounded measurable functions of the clock tuple. In particular, it can be tested against bounded functions of the deterministic coherent shifts $\sqrt N q_{m_j}$.

For a single random state, the empirical clock law of the centered variables $Z_m(v)$ on each such band converges weakly in state probability to the proper circular complex Gaussian of variance one. No analogous assertion about the *uncentered* variables, or their energy, is made here.
:::

::: proof
*Proof.* We use the native short scalar trace bound and, in the flat-state case, the uniform all-clock split-diagonal intensity bound. These inputs hold at the literal coupling; no independence assumptions about the matrix entries of the propagator will be used.

#### A uniform Gaussian comparison for a fixed clock tuple.

Let $$D_m=\operatorname{diag}(U_N^m),\qquad R_m=U_N^m-D_m$$ in the split-position basis. For the flat state we have the exact identity $Z_m=N^{-1/2}z^*R_mz$. Given $c_1,\ldots,c_r\in\mathbb C$, write $$\operatorname{Re}\sum_{j=1}^r c_jZ_{m_j}
   =N^{-1/2}z^*Hz,\qquad
 H=\frac12\left(\sum_{j=1}^r c_jR_{m_j}+
                       \sum_{j=1}^r\bar c_jR_{m_j}^*\right).$$ The matrix $H$ is Hermitian with zero diagonal, and $\|H\|_{\rm op}\le 2\sum_j|c_j|$, since $\|R_m\|_{\rm op}\le 2$ by unitarity and $\|D_m\|_{\rm op}\le1$. Thus the Euclidean norm of each row of $H$ is bounded uniformly, with no restriction on the clocks in this estimate.

Replace the coordinates of $z$, one at a time, by independent standard complex Gaussian variables $g_i$, with $\mathbb E|g_i|^2=1$ and $\mathbb E g_i^2=0$. Their first and second real moments equal those of a uniform ninth root of unity. Both distributions have uniformly bounded fourth absolute moments. Conditional on all coordinates except the $i$-th, the real quadratic form appearing in the characteristic function is a constant plus $$2N^{-1/2}\operatorname{Re}(\bar z_i h_i),
 \qquad h_i=\sum_{j\ne i}H_{ij}z_j ,$$ where the other $z_j$'s denote the current independent mixture of root and Gaussian variables. The absence of a diagonal term is important. The conditional increments under replacement have identical first and second moments. Taylor's formula for the exponential through degree two, with its bounded third derivative on the real line, bounds the characteristic-function error of this replacement by $C N^{-3/2}\mathbb E|h_i|^3$. Independence, zero mean, zero complex second moment, and the bounded fourth absolute moments give $$\mathbb E|h_i|^4
    \le C\left(\sum_{j\ne i}|H_{ij}|^2\right)^2.$$ Indeed, expanding the fourth moment leaves only paired indices and terms for which all four indices coincide. Hence $\mathbb E|h_i|^3\le C\|H\|_{\rm op}^3$. Summing over the $N$ coordinate replacements, the total error is $O_c(N^{-1/2})$.

The Gaussian quadratic form can be diagonalized by a unitary matrix without changing the law of its coordinates. If $h_i'$ are the real eigenvalues of $H$, its trace being zero gives $$N^{-1/2}g^*Hg
    =N^{-1/2}\sum_i h_i'(E_i-1)$$ in distribution, where $E_i$ are independent unit-mean exponential variables. The characteristic function of $E_i-1$ at $t$ is $e^{-it}(1-it)^{-1}$, and its logarithm is $-t^2/2+O(|t|^3)$ near zero. Since $\max_i|h_i'|\le\|H\|_{\rm op}=O_c(1)$, the sum of the cubic remainders is $O_c(N^{-1/2})$. Combining the replacements with this calculation proves the uniform approximation $$\label{eq:native-heisenberg-cf}
 \mathbb E_v\exp\!\left(i\operatorname{Re}\sum_jc_jZ_{m_j}\right)
   =\exp\!\left(-\frac{\operatorname{Tr}(H^2)}{2N}\right)
       +O_c(N^{-1/2}).$$ In particular this step is valid for completely arbitrary clock tuples, including repeated times.

#### Covariances on the Heisenberg clock scale.

Distinct nonzero directed phase characters $\bar z_i z_j$, $i\ne j$, are orthogonal; the unconjugated products are instead paired with reversed characters. We therefore have the exact formulas $$\mathbb E_v Z_m\overline{Z_n}=N^{-1}\operatorname{Tr}(R_mR_n^*),
 \qquad
 \mathbb E_v Z_m Z_n=N^{-1}\operatorname{Tr}(R_mR_n).$$ The previously proved uniform all-clock split-diagonal bound in Theorem [\[thm:native-single-state-recurrence\]](#thm:native-single-state-recurrence){reference-type="ref" reference="thm:native-single-state-recurrence"} and its proof gives $$D_m=q_mI+D'_m,\qquad
 \operatorname{Tr}D'_m=0,\qquad
 N^{-1}\|D'_m\|_{\rm HS}^2\le\delta_N,\quad\delta_N\to0$$ for every integer $m$, where the Hilbert--Schmidt norm here is unnormalized. Orthogonal projection onto diagonal entries, the exact identity $U_N^mU_N^{*n}=U_N^{m-n}$, and Cauchy--Schwarz give $$\begin{aligned}
 \mathbb E_v Z_m\overline{Z_n}
      &=q_{m-n}-q_m\bar q_n+O(\delta_N),\label{eq:native-heisenberg-cov}\\
 \mathbb E_v Z_m Z_n
      &=q_{m+n}-q_mq_n+O(\delta_N).\label{eq:native-heisenberg-pseudocov}
\end{aligned}$$ These are covariance formulas of the trial-state fluctuations, not assumptions about correlations between long orbits.

For completeness, let $\sigma_N=N^{-1}\sum_j\delta_{\theta_j}$ be the unweighted empirical eigenphase probability. As in the single-state theorem, the short trace bound gives $$\sup_\theta
   \sigma_N\{\phi:|\phi-\theta|_{\mathbb T}\le L^{-1}\}
       \le C/L,\qquad L\asymp\log N.$$ Convolution with a probability preserves this cap, so it holds also for $\sigma_N*\widetilde{\sigma_N}$, where the tilde is reflection. Choose a Fejér kernel of integer length $J>2BN$, $J\asymp_BN$, for any fixed $B>0$; its Fourier coefficients through $|m|\le BN$ are at least $1/2$. Since $\widehat{\sigma_N*\widetilde{\sigma_N}}(m)=|q_m|^2\ge0$, $$\sum_{|m|\le BN}|q_m|^2
  \le 2\int F_J\,d(\sigma_N*\widetilde{\sigma_N})
  \le C_B N/L.                                                  \tag{1}$$ For the last bound split the circle into successive arcs of length $1/N$ relative to zero, each of mass $O(1/L)$, and use $F_J(t)\le C_BN/(1+N^2|t|_{\mathbb T}^2)$.

Each $m_j$, $2m_j$ and, for $j\ne\ell$, $m_j\pm m_\ell$, has maximal atom $O(1/N)$ and is supported in a bounded Heisenberg interval of signed clocks. The bound for sums and differences follows because convolution of probabilities cannot increase their maximal atom, and the bound for doubling follows by injectivity. By (1), all corresponding values of $q$ tend to zero in clock probability. This includes accidental zero differences with their correct small probability. Since $q_0=1$ exactly, [\[eq:native-heisenberg-cov\]](#eq:native-heisenberg-cov){reference-type="eqref" reference="eq:native-heisenberg-cov"}-- [\[eq:native-heisenberg-pseudocov\]](#eq:native-heisenberg-pseudocov){reference-type="eqref" reference="eq:native-heisenberg-pseudocov"} show that the complex covariance matrix tends to the identity and the pseudo-covariance matrix to zero in clock probability.

The variance of the real functional in [\[eq:native-heisenberg-cf\]](#eq:native-heisenberg-cf){reference-type="eqref" reference="eq:native-heisenberg-cf"} is $\operatorname{Tr}(H^2)/N$; the same character orthogonality proves this identity. By the preceding covariance limits its value tends in clock probability to $\frac12\sum_j|c_j|^2$, the variance for independent proper circular Gaussians. Inserting it into [\[eq:native-heisenberg-cf\]](#eq:native-heisenberg-cf){reference-type="eqref" reference="eq:native-heisenberg-cf"} gives the conditional convergence claimed in the theorem. Characteristic functions are bounded by one, so convergence in clock probability to this constant implies convergence in clock $L^1$; multiplication by any uniformly bounded measurable clock function preserves the error bound. Conditional tightness follows from the uniformly bounded second moments of the centered variables, and the characteristic functions determine the conditional Gaussian law.

For the one-state empirical law, take a bounded continuous real test $\Psi$. The single-clock limit gives the first moment over the state of its conditional-on-state clock average. The two-independent- clock limit gives the second moment, converging to the square of the Gaussian test average. Hence the one-state test average converges in $L^2$ over the state, particularly in probability. A countable convergence-determining test family, together with tightness (the uniform second-moment bound suffices), yields the stated weak empirical convergence in probability. No rate of $\delta_N$ sufficient to make this assertion almost sure is assumed.

#### Haar-state version.

In an eigenbasis the weights of a Haar unit vector have the law $E_j/S_0$, where $E_j$ are independent unit-mean exponentials and $S_0=\sum_jE_j$. Thus $$Z_m=\frac{N}{S_0}\frac{1}{\sqrt N}
      \sum_i(E_i-1)(e^{im\theta_i}-q_m).$$ For each fixed real linear functional of the vector of centered returns, the coefficients in this independent sum are uniformly bounded. The same exponential characteristic-function expansion used above gives a Gaussian comparison with error $O_c(N^{-1/2})$ before multiplication by $N/S_0$. Its second moment is uniformly bounded, and $S_0/N\to1$ in probability. The normalization changes the characteristic functions by $o(1)$, uniformly over clock tuples: split according to $|S_0/N-1|\le N^{-1/4}$, for example, and use the bounded second moments. The exact covariance and pseudo-covariance before this normalization are the right sides of [\[eq:native-heisenberg-cov\]](#eq:native-heisenberg-cov){reference-type="eqref" reference="eq:native-heisenberg-cov"}--[\[eq:native-heisenberg-pseudocov\]](#eq:native-heisenberg-pseudocov){reference-type="eqref" reference="eq:native-heisenberg-pseudocov"} without their $O(\delta_N)$ terms. The same Fejér clock argument therefore applies, without any assumption about eigenvectors. This proves the Haar claim as well. ◻
:::

### Coherent-shift deconvolution and the energy-tail criterion

We next identify precisely the limitation of centered Gaussian decorrelation. Fix a deterministic clock probability $\pi_N$ as in Theorem [\[thm:native-heisenberg-centered-clt\]](#thm:native-heisenberg-centered-clt){reference-type="ref" reference="thm:native-heisenberg-centered-clt"}. Write $$\mu_m=\sqrt Nq_m,\qquad A_m(v)=\sqrt N\langle v,U_N^m v\rangle
             =\mu_m+Z_m(v).$$ Let $\kappa_N$ denote the law of $\mu_m$ for $m\sim\pi_N$, and $\rho_N^v$ the empirical law of $A_m(v)$ under that same clock probability, for a fixed state. We use the real-functional complex characteristic convention $\widehat\kappa(c)=\int e^{i\operatorname{Re}(cz)}\,d\kappa(z)$.

::: theorem
[]{#thm:native-coherent-shift label="thm:native-coherent-shift"} For either state law of Theorem [\[thm:native-heisenberg-centered-clt\]](#thm:native-heisenberg-centered-clt){reference-type="ref" reference="thm:native-heisenberg-centered-clt"} and every fixed $c\in\mathbb C$, $$\label{eq:native-coherent-shift}
 \widehat{\rho_N^v}(c)-e^{-|c|^2/4}\widehat{\kappa_N}(c)
    \longrightarrow0\qquad\text{in state }L^2 .$$ More precisely $\kappa_N$ converges weakly to a deterministic probability $\kappa$ if and only if $\rho_N^v$ converges weakly in state probability to $\kappa*{\rm CN}(0,1)$. Any deterministic probability limit of $\rho_N^v$ has this form with a weak coherent limit. In particular a proper circular variance-two Gaussian law of the uncentered empirical state amplitudes is equivalent to a proper circular variance-one Gaussian law of the deterministic coherent shifts; neither is a consequence of centered decorrelation.

Moreover, for $X=\mu,A,Z$ set $$T_{X,N}(R)=\mathbb E_{m\sim\pi_N}
             |X_m|^2{\bf1}_{\{|X_m|>R\}}.$$ The following two energy-tail conditions are equivalent: $$\begin{aligned}
 &\lim_{R\to\infty}\limsup_N T_{\mu,N}(R)=0,\label{eq:native-coherent-ui}\\
 &\lim_{R\to\infty}\limsup_N
       \Pr_v\{T_{A,N}(R)>\epsilon\}=0
                  \quad\text{for every }\epsilon>0.\label{eq:native-state-ui}
\end{aligned}$$ Thus deterministic coherent energy uniform integrability is precisely equivalent to empirical state energy uniform integrability in probability. The noise itself has uniformly controlled fourth moments.

For $\pi_N(m)=w_0(m/N)/\sum_h w_0(h/N)$, a weak variance-one Gaussian coherent-shift law plus [\[eq:native-coherent-ui\]](#eq:native-coherent-ui){reference-type="eqref" reference="eq:native-coherent-ui"} suffices for the complete canonical value $V_N\to8/3$. Equivalently a weak variance-two Gaussian empirical amplitude law in state probability plus [\[eq:native-state-ui\]](#eq:native-state-ui){reference-type="eqref" reference="eq:native-state-ui"} suffices. These joint conditions are not asserted to hold for the actual map, nor to be necessary for convergence of the single second moment alone.
:::

::: proof
*Proof.* The stable single-clock convergence in the preceding theorem gives $$\mathbb E_v\widehat{\rho_N^v}(c)
 =e^{-|c|^2/4}\widehat{\kappa_N}(c)+o(1).$$ For two independent clock choices $m,n$ the stable limit yields $$\begin{split}
 \mathbb E_v|\widehat{\rho_N^v}(c)|^2
 &=\mathbb E_{m,n}\!\left[
        e^{i\operatorname{Re}(c(\mu_m-\mu_n))}
        \mathbb E_v e^{i\operatorname{Re}(c(Z_m-Z_n))}\right]\\
 &=e^{-|c|^2/2}|\widehat{\kappa_N}(c)|^2+o(1).
 \end{split}$$ The coherent multiplier has modulus one, so the result holds without any tightness assumption on the shifts. These two identities give [\[eq:native-coherent-shift\]](#eq:native-coherent-shift){reference-type="eqref" reference="eq:native-coherent-shift"} by expanding the mean squared difference.

If $\kappa_N$ converges weakly, it is tight. The centered fluctuations have uniformly bounded second moment over the state, uniformly in the clocks. The triangle inequality and Markov's inequality therefore give tightness in state probability of the uncentered empirical measures. The characteristic-function comparison, which converges in probability for every fixed $c$, determines their limit as the indicated convolution. Conversely if $\rho_N^v$ converges weakly in probability to a deterministic $\rho$, then [\[eq:native-coherent-shift\]](#eq:native-coherent-shift){reference-type="eqref" reference="eq:native-coherent-shift"} implies $$\widehat{\kappa_N}(c)\longrightarrow e^{|c|^2/4}\hat\rho(c)
 \quad\text{for every }c .$$ The limit equals one at zero and is continuous there. The characteristic-function continuity theorem gives a probability limit $\kappa$ with this characteristic function, and $\rho=\kappa*{\rm CN}(0,1)$. The Gaussian variance equivalence is the particular case of characteristic functions $e^{-|c|^2/4}$ and $e^{-|c|^2/2}$.

For the energy-tail statement we first prove the noise bound. For flat phases $Z_m$ is a character polynomial of support degree two with its second moment bounded by one; the elementary finite-site noise inequality in the proof of Theorem [\[thm:native-single-state-recurrence\]](#thm:native-single-state-recurrence){reference-type="ref" reference="thm:native-single-state-recurrence"}, applied to its real and imaginary parts, gives $\sup_{N,m}\mathbb E_v|Z_m|^4\le C$. For Haar phases the pre-normalization independent sum in the previous proof has uniformly bounded fourth moment by independence and the uniformly bounded coefficients. On $S_0\ge N/2$ the normalization factor is bounded by two; on the complement, use $|Z_m|\le2\sqrt N$ and the exponentially small lower-tail bound for $S_0$ obtained by exponential Markov. This proves the same bound for Haar states. It follows that $$\sup_N\mathbb E_v T_{Z,N}(R)\le C/R^2 .$$

The deterministic triangle inequality gives, pathwise for each state, $$\begin{split}
 T_{A,N}(2R)&\le4T_{\mu,N}(R)+4T_{Z,N}(R),\\
 T_{\mu,N}(2R)&\le4T_{A,N}(R)+4T_{Z,N}(R).
 \end{split}$$ For the first inequality, if $|A|>2R$ either of its summands exceeds $R$. If only one does, its modulus is at least $|A|/2$; if both do, twice the sum of their squares bounds $|A|^2$. The second inequality follows by considering $\mu=A-Z$. Forward implication of the two uniform integrability conditions uses the first inequality and the uniform noise-tail estimate with Markov's inequality. For the reverse implication, if $T_{\mu,N}(2R)>8\epsilon$ along a subsequence, the second inequality requires $T_{A,N}(R)>\epsilon$ or $T_{Z,N}(R)>\epsilon$ at every state for those dimensions. The probability of this union tends to zero in the iterated large-$N$, large-$R$ limit by [\[eq:native-state-ui\]](#eq:native-state-ui){reference-type="eqref" reference="eq:native-state-ui"} and the uniform noise-tail bound, a contradiction. This proves the equivalence.

Finally for the canonical clock probability the exact relation $$V_N=\left(\frac1N\sum_m w_0(m/N)\right)
               \mathbb E_{\pi_N}|\mu_m|^2$$ follows directly from the definition of $\mu_m$. The parenthesis tends to $8/3$, and the asserted Gaussian weak law with uniform integrability makes the expectation tend to one. This gives the sufficiency claims and completes the proof. ◻
:::

### A falsifier for weak random-clock amplitude universality

The preceding distinction between the coherent shifts and their energies cannot be elided. It remains essential even if the comparison spectra are simple, have no projective algebraic phase-product relations, and obey exact split-diagonal mixing.

::: theorem
[]{#thm:native-coherent-obstruction label="thm:native-coherent-obstruction"} There exist two deterministic comparison sequences of unitary matrices on the same dimensions $N=41^n$, neither of which is the literal fixed nonzero-kick map, with the following properties. Their spectra are simple, with no nonzero balanced integer charge whose product of eigenvalues is algebraic; in the chosen position basis their all-clock diagonal returns are exactly scalar. For both sequences, on every compact positive Heisenberg band with a clock probability as in Theorem [\[thm:native-heisenberg-centered-clt\]](#thm:native-heisenberg-centered-clt){reference-type="ref" reference="thm:native-heisenberg-centered-clt"}, the uncentered normalized empirical return law of either a flat phase state or a Haar state converges weakly in state probability to exactly the same proper circular variance-one Gaussian. Nevertheless their complete canonical values obey respectively $$V_N^{(1)}=o(1),\qquad
 V_N^{(2)}\ge \frac{35648}{1681}-o(1)>21-o(1).$$ In particular weak amplitude-law convergence, even in the presence of these exact diagonal and phase properties, cannot by itself decide the canonical form factor.
:::

::: proof
*Proof.* For the first spectral list take the regular $N$-gon. Its trace vanishes except at multiples of $N$; as the canonical window is supported on $[5/4,7/4]$, its value is exactly zero before perturbation.

For the second list take the eigenphases of the bare cat quantization with classical matrix $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$. The exact bare squared-trace identity counts the kernel of $S^m-I$ modulo $41^n$ (the previously established arithmetic trace and prime-power Smith formulas). Direct integer calculations give $$S^5-I
   =41\begin{pmatrix}82&116\\58&82\end{pmatrix},\qquad
 \det\begin{pmatrix}82&116\\58&82\end{pmatrix}=-4,$$ while the determinants of $S^r-I$ for $r=1,2,3,4$ are $-4,-32,-196,-1152$, respectively, all units modulo $41$. Thus the order modulo $41$ is exactly five, and the two $41$-adic Smith exponents of $S^5-I$ are both one. By prime-power lifting, at $m\ne0$ $$|\operatorname{Tr}M_N^m|^2
   =\begin{cases}
       1, & 5\nmid m,\\
       41^{2\min(n,\,1+v_{41}(m/5))},&5\mid m.
     \end{cases}$$ Its projective period is exactly $5N/41$. In particular at $m=5kN/41$, $k=11,12,13,14$, the normalized squared trace is one. These four clocks are in the canonical window; their positive contributions alone give $$\begin{split}
 V_N^{(2)}&\ge
    \sum_{k=11}^{14}16(1-4|5k/41-3/2|)^2\\
  &=\frac{16}{41^2}(15^2+35^2+27^2+7^2)
    =\frac{35648}{1681}>21 .
 \end{split}$$ The bare trace-up-to-logarithmic-times bound is also uniform here: for nonzero $m$ the displayed trace formula bounds its modulus by $41|m|$ (and by one off the divisible clocks). For the regular list the same bound is trivial at short clocks. Consequently both spectral lists have the coarse phase-arc cap used above.

For either list $q_m=\operatorname{Tr}U_N^m/N$ satisfies $\sqrt N q_m\to0$ in probability over every compact positive Heisenberg clock band as specified in the theorem. In the regular case the exceptional multiples of $N$ have bounded cardinality. In the bare case the trace formula shows that $\sqrt N|q_m|>\epsilon$ forces $v_{41}(m/5)\ge n/2-O_\epsilon(1)$ when $5\mid m$; the number of such integer clocks in the band is $O_\epsilon(\sqrt N)$. Their total probability is $O_\epsilon(N^{-1/2})$. The nondivisible case gives $N^{-1/2}$.

To remove exact arithmetic degeneracies without affecting these calculations, perturb each angle in either list by at most $N^{-3}$. We can choose the perturbations so as to exclude every balanced nonzero integer-charge relation with any fixed algebraic constant: each such equation in the angle cube has a finite or countable union of proper real hyperplane sections as its solution set. There are countably many charges and algebraic constants, so their union has Lebesgue measure zero. In particular all phases are simple. This choice excludes balanced multiplicative relations; it is not an assertion of unrestricted algebraic independence of the eigenbasis or spectrum. Fix one such deterministic realization at each dimension. The normalized trace error is bounded by $$|q_m^{\rm new}-q_m^{\rm old}|\le |m|N^{-3};$$ on bounded Heisenberg bands it is $O(N^{-2})$. It preserves the random-clock statement about $\sqrt Nq_m$, alters $V_N$ by at most $O(N^{-1})$ by summing over $O(N)$ clocks, and preserves the uniform short trace guard. Thus the canonical bounds above hold after perturbation.

Conjugate the two diagonal spectral matrices to the fixed discrete Fourier basis, whose eigenbasis coordinate intensities are exactly $1/N$. The diagonal of every power is now precisely $q_m I$, so the split-diagonal intensity defect is zero. All inputs of the centered Gaussian theorem are satisfied for both comparison sequences; its proof applies under these inputs even though the sequences are not native. Their coherent shifts tend to zero in clock probability, so Theorem [\[thm:native-coherent-shift\]](#thm:native-coherent-shift){reference-type="ref" reference="thm:native-coherent-shift"} (with coherent weak limit the point mass at zero) shows that their uncentered one-state empirical law is the same ${\rm CN}(0,1)$. Their incompatible canonical bounds prove the claim. ◻
:::

This example concerns intentionally chosen nonnative comparison matrices and is not a counterexample to universality of the fixed nonzero kick. Its role is to isolate the unresolved deterministic coherent energy or tail control. Phase-random fluctuations of the trial state are genuinely Gaussian-decorrelated at Heisenberg clocks for the native map, but this result cannot suppress rare coherent return events.


#### A vanishing critical-clock spectrum with divergent canonical energy.

There is a stronger cross-scale comparison, also independent of any W6 orbit-diagonal assertion for the comparison matrix. It exhibits vanishing complete critical shifted gap profiles and negligible positive spectral traces throughout each fixed positive critical-clock band, but divergent ordinary Heisenberg energy.

Fix the same $a>1$ as in a given short trace bound. On dimensions $N=41^n$ and the unfolded circle of circumference $N$, take $$Q_N=\lceil\log N/\log a\rceil,\quad
 P_N=\lfloor N/Q_N\rfloor,\quad r_N=N-Q_NP_N,\quad
 \varepsilon_N=N^{-1/2}.$$ At each of the $Q_N$ equally spaced centers place the identical packet of $P_N$ phases with unfolded coordinates $$x_{j,\ell}=\frac{jN}{Q_N}+\frac{\ell\varepsilon_N}{P_N}
      \pmod N,\qquad 0\le j<Q_N,\quad 0\le\ell<P_N .$$ For $r_N>0$ complete the spectrum with a rotated regular $r_N$-point clock, choosing its rotation to avoid exact collisions. Its trace modulus equals $r_N{\bf1}_{r_N\mid m}$; if $r_N=0$, the term is absent. The packet trace is exactly $$p_m^{\rm pkt}=
    Q_N{\bf1}_{Q_N\mid m}
      \sum_{\ell<P_N}e^{2\pi i m\ell\varepsilon_N/(NP_N)} .$$ It vanishes off positive multiples of $Q_N$ and has modulus at most $Q_NP_N\le N\le a^{Q_N}\le a^m$ on them. The residual clock is bounded by $C_a a^m$ at every nonzero clock, since $\sup_{j\ge1} j/a^j<\infty$. Thus the complete spectrum obeys the same uniform short trace envelope for every positive integer $m$.

On the canonical window the internal packet sum divided by $P_N$ is $1+O(\varepsilon_N)$, since $m/N$ is bounded. At multiples of $Q_N$ the normalized squared trace is consequently $1+o(1)$, uniformly, including the bounded residual contribution. At other clocks it is at most $Q_N^2/N^2$. The Riemann sum of the exceptional multiples, of mesh $Q_N/N$, proves $$\frac{Q_N}{N}V_N\longrightarrow\int w_0(t)\,dt
               =8/3,\qquad V_N\longrightarrow+\infty .$$ Indeed the normalized contribution of the other clocks after multiplication by $Q_N/N$ is $O(Q_N^3/N^2)$.

Compare this with the critical scale $L=N^2/H_N$ of the critical-clock theorems, where $H_N\asymp\log N$ and $Q_N\asymp H_N$. On each fixed positive high-clock band $b_1L\le m\le b_2L$, $0<b_1<b_2<\infty$, the internal geometric increment satisfies $$t_m=\frac{m\varepsilon_N}{NP_N}
      \asymp_{b_1,b_2}\frac{Q_N}{H_N\sqrt N}.$$ For large $N$ it is positive and at most $1/2$. Thus the internal geometric sum has modulus at most $2/|1-e^{2\pi i t_m}|\le C_{b_1,b_2}/t_m$. It follows that $$|p_m|\le C_{b_1,b_2}H_N\sqrt N+Q_N,\qquad
 \sup_{b_1L\le m\le b_2L}\frac{|p_m|^2}{m}
       =O_{b_1,b_2}(H_N^3/N)\longrightarrow0 .$$ This positive trace estimate holds at every individual clock in the specified band. In particular the ratio of the full positive spectral trace energy to $\sum_m a_m m$ tends to zero for any nonnegative nonzero weights $a_m$ supported in this band, including exact Pell residue or shrinking residue selections. We compare the spectral trace with a linear-clock normalization; no W6 orbit expansion or signed diagonal subtraction is asserted for these comparison matrices.

In the shifted critical profile normalization, put $$\nu_N=N^{-1}\sum_{i,j}\delta_{[x_i-x_j]_N},\qquad
 \eta_{N,s}=\frac{H_N}{N}
  \left(y\mapsto (N/H_N)[y-c_s]_N\right)_*\nu_N,\qquad c_s=41s/5.$$ For each fixed $R>0$, and in fact uniformly in any moving center $c$, every radius-$RH_N/N$ arc about a reference coordinate plus $c$ intersects at most one packet for large $N$. It contains at most $1+O_R(H_NP_N/(N\varepsilon_N))=O_R(\sqrt N)$ points of that packet; the residual clock adds at most one. Taking the sum over all $N$ reference points, with circular seams interpreted modulo $N$, gives $$\frac{H_N}{N^2}
  \#\{(i,j): |[x_i-x_j-c]_N|\le RH_N/N\}
         =O_R(H_N/\sqrt N)\longrightarrow0 .$$ Consequently all shifted critical profiles vanish vaguely along the full sequence, with a local bound uniform even in moving centers. The canonical coherent energy nonetheless diverges.

As before, perturb individual angles, in radians, by at most $N^{-4}$ using a deterministic generic perturbation making the spectrum simple and excluding all nonzero balanced algebraic phase products. The total trace changes by at most $mN^{-3}$, preserving the uniform exponential short trace bound, both clock-scale conclusions, and the random-clock conclusions below. Indeed the unfolded point shift is $O(N^{-3})$, much smaller than the critical arc width or the packet spacing, so the narrow-arc bound also survives by widening those arcs by $O(N^{-3})$. Conjugate the resulting spectrum into the Fourier basis for exact all-clock diagonal mixing. At independent clocks on compact positive ordinary Heisenberg bands, the exceptional $Q_N$-multiples have probability $O(Q_N^{-1})$, while at all other clocks $|\sqrt N q_m|\le(Q_N+o(1))/\sqrt N\to0$. The same fluctuation and deconvolution theorems therefore yield the identical weak variance-one Gaussian empirical uncentered state law, yet with divergent canonical energy.

This nonnative construction separates the critical-clock spectral defect, the weak one-state fluctuations, and the ordinary Heisenberg coherent tail. Even zero critical shifted profiles and uniformly negligible high-clock positive traces do not imply bounded ordinary canonical energy under the coarse phase cap and diagonal mixing hypotheses alone. An additional genuine native mechanism controlling the coherent means in the ordinary window is necessary.

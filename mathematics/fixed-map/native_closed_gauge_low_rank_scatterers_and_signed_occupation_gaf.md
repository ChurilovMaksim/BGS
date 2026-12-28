# Moving low-rank scatterers under one actual closed gauge: joint trace crossover and the signed occupation-amplitude field

Use the actual literal odd-dimensional native $U=U_N$, scalar coordinate modulation $Z$, and the physical action operator $L=6I-S-S^{-1}$ on $G=(\mathbb Z/N)^m$ of TRACE2064. Use **one** uniform $s=-Lv\in\operatorname{im}L$ (uniform $v\in G$) in all traces. Take $m/N\to\kappa\in(0,\infty)$. We give a finite-rank unitary comparison, then a limit for analytic counts of actual *signed coherent position-word amplitudes* under this closed-gauge law. Neither asserts anything about the single unmodified mark $s=0$.

## 1. Uniform coupled Wick rule for moving scatterers

Fix finitely many probes. At date $j$ in probe $a$, allow a deterministic unitary $V_{j,a}$ with $V_{j,a}-I=E_{j,a}(V_{j,a}-I)E_{j,a}$ for an orthogonal support. Let $k=\max_{j,a}\operatorname{rank}E_{j,a}$ (the all-zero case is immediate) and $\delta=k/N$. Write $D_Z$ for dropping off-diagonal entries in the actual position basis, and put
\[
 \mu_+=\max_{j,a}\|D_Z(E_{j,a})\|,\qquad
 \mu_-=\max_{j,a}\|D_Z(U^*E_{j,a}U)\|,\qquad \epsilon=\sqrt{\mu_+\mu_-}.
\]
Suppose $k\epsilon=o(1)$. Write
\[
 X_a=\operatorname{Tr}\prod_{j}^{\rm chron} Z^{s_j}V_{j,a}U,\qquad
 K_{ab}^{(N)}=\prod_j \frac{\operatorname{Tr}(V_{j,b}^*V_{j,a})}{N}.
\]
Every fixed mixed moment of $(X_a)_a$ equals that of a centered proper complex Gaussian vector of covariance $K^{(N)}$, up to $o(1)$, uniformly under the stated estimates. Thus convergence of the covariance matrices implies joint Gaussian convergence with all finite mixed moments. The covariance is positive semidefinite even before passing to the limit (Gram matrices and their entrywise product), and its diagonal is one. Probes can coincide, giving singular limits.

* For bounded ranks it suffices that *either* all scatterer supports *or* all their one-step backward images have maximum position diagonal $o(1)$. Thus fixed or moving momentum-site scatterers qualify. **Coordinate apertures qualify as well:** if every support lies on at most $k'$ moving coordinate sites then $\mu_-\le Ck'/N$ by the true native position flatness $\max_{xy}|U_{xy}|\le C/\sqrt N$ (TRACE557 (4)). In particular arbitrary time-dependent unitary mixing within such apertures is permitted for $k'=o(N^{1/3})$. When both maximum diagonals are $O(k/N)$, $k=o(\sqrt N)$ suffices.
* Under common *independent full Weyl marks* at each date instead of the scalar closed gauges, **all** support orientations of rank $k=o(\sqrt N)$ work. For unequally charged traces specify the actual ordered Weyl factors $Z^{a_j}X^{b_j}$ with the displayed phase, $a_j,b_j$ independent uniforms at each date, $X$ the elementary cyclic shift. Balanced moments are insensitive to this common scalar convention. This variant does not identify a full-mark ensemble with the scalar physical closed subgroup.

### Exact projected transfers and two-sided support bounds

For a fixed trace moment with $p$ positive and $q$ conjugate factors set $R=U^{\otimes p}\otimes\bar U^{\otimes q}$. At date $j$ write $D_j$ for the corresponding tensor product of its specified $V_{j,a}$ or conjugates; the physical step is $D_jR$. Subgroup Fourier orthogonality as in TRACE2064 gives a **sum**, not an average, over $h\in\ker L$, each term the ordinary cyclic tensor trace with matching-date scalar character projector $P_{-h_j}$ preceding $D_jR$. There are at most $N^2$ terms by the homogeneous second-order recurrence. A nonzero cyclic $h$ has no adjacent zeros, hence at least $m/2$ nonzero entries. Independent scalar marks are also allowed (only $h=0$ occurs).

Let $\mathcal A_j=I-\bigotimes_{\rm slots}(I-E_{j,a}^{(\pm)})$, with conjugated support in a conjugate slot. The slot projections commute, $\mathcal A_j\le\sum_{\rm slots} E_{j,a}^{(\pm)}$, and $D_j-I=\mathcal A_j(D_j-I)\mathcal A_j$. Constants may depend on the fixed moment order. Compressing a slot projection to any exact $P_t$ equals compressing its common group average: the simultaneous translation acts by the same scalar on both sides. The single-slot average is just $D_Z(E)$. This holds also for unbalanced charges. After conjugation by $R$ the same argument applies to the support $U^*EU$. Consequently
\[
 \|\mathcal A_jP_t\|\le C\sqrt{\mu_+},\qquad
 \|\mathcal A_j R P_t\|\le C\sqrt{\mu_-},\qquad
 \|P_{t'}(D_j-I)R P_t\|\le C\epsilon.                              \tag{1}
\]
For $p=q=r$, the native pairing span $\mathcal I$ of dimension $r!$ lies in $P_0$ and is fixed by $R$. Write $\Pi$ for its projection. A normalized matching $u_\pi$ has each one-slot density $I/N$, hence $\|\mathcal A_j u_\pi\|^2\le C\delta$. Their Gram $G_{\sigma\pi}=N^{\#\operatorname{cycles}(\sigma^{-1}\pi)-r}$ is uniformly conditioned, so $\|\mathcal A_j\Pi\|\le C\sqrt\delta$. Both $\mu_\pm\ge\delta$ by the trace of the maximal-rank support; the hypothesis implies in particular $\delta=o(1)$.

For $p\ne q$, all native two-step affine blocks have norm $\le\rho_{p,q}<1$ by TRACE1939 (alternatively TRACE1968 without bare spectators). Each projected step differs from the native one by $O(\epsilon)=o(1)$, hence every perturbed two-step block has norm bounded by a fixed $\rho'<1$ on every calendar. The sum of the unbalanced traces is $O(N^{p+q+2}(\rho')^{\lfloor m/2\rfloor})$. For balanced degree, whenever one endpoint character is nonzero the entire native one-step block has norm $\le\theta_r<1$ by TRACE2053; unrestricted projected steps are contractions for unitary scatterers. The $\ge m/2$ nonzero source characters bound the sum of all nonzero-$h$ terms exponentially even allowing $1+o(1)$ on other edges.

It remains to treat the genuine cyclic zero-character word $T_j=P_0D_j R P_0$ on $\operatorname{ran}P_0$. Split into $\mathcal I\oplus F$ orthogonally. The fast-to-fast block on $F$ has norm $\le\rho<1$ by (1) and TRACE2053. From slow to fast the off-diagonal block norm is $\le C\sqrt{\delta\mu_+}$ since $R\Pi=\Pi$; from fast to slow it is $\le C\sqrt{\delta\mu_-}$ using the left support on $\Pi$ and the right support on $RP_0$. The **product** of these asymmetric coupling bounds is $O(\delta\epsilon)$, not $O(\epsilon)$.

Expand the cyclic trace over slow/fast sectors at each date. The all-fast contribution is bounded by $N^{2r}\rho^m$. Every other term except the all-slow has cyclic excursions from slow through fast and back; start and end edges within a single excursion are distinct and the intervening $t\ge0$ fast-to-fast factors cost $\rho^t$. Start the ordinary trace at some slow vertex, bounding its trace by $r!$ times the norm, not by $N^{2r}$. For $u$ excursions choose their $u$ distinct departure dates and upper-bound the sum over lengths by independent geometric sums (which can overcount, harmlessly). Every cyclic sector pattern with excursions has a unique such collection of departure dates/lengths. Slow-to-slow factors are contractions. The sum of absolute mixed bounds is at most
\[
 r!\{[1+C\delta\epsilon/(1-\rho)]^m-1\}=o(1).                         \tag{2}
\]
Only the finite-dimensional chronological slow product remains. This argument neither swaps distinct date-dependent operators nor assumes they have a common spectral projection.

Write $a_i$ for the probe on positive slot $i$ and $b_l$ for that on negative slot $l$. The matching diagonal inner product of $P_0D_j R P_0$ is exactly
\[
 d_{\pi,j}=\prod_{i=1}^r N^{-1}\operatorname{Tr}(V_{j,b_{\pi(i)}}^* V_{j,a_i}).
\]
For $\sigma\ne\pi$ the inner product is a product of the normalized traces of ordered one-body factors around cycles, times $G_{\sigma\pi}$, by direct index contraction. Each cycle product differs from identity by rank at most $2rk$ and bounded operator norm, so its normalized trace differs from 1 by $O(\delta)$, as does $d_{\pi,j}$. The offdiagonal difference from $G_{\sigma\pi}d_{\pi,j}$ is thus $O(\delta/N)$; the diagonal difference is zero. Multiplying by the uniformly bounded Gram inverse gives the coordinate matrix $\operatorname{diag}(d_{\pi,j})+O(\delta/N)$. The coordinate basis is fixed over the whole chronology. Since $|d_{\pi,j}|\le1$, the full slow trace differs from $\sum_\pi\prod_jd_{\pi,j}$ by $O(\exp(Cm\delta/N)-1)=o(1)$. This sum is exactly the proper Gaussian Wick pairing formula for $K^{(N)}$. Higher-moment uniform integrability and Gaussian moment determinacy prove the convergence, also for singular covariance.

For the full ordered Weyl variant at balanced degree the two simultaneous translations commute; averaging both is the exact full-character projector $P_0^{(2)}$. Averaging a one-slot support over both gives $\operatorname{rank}(E)I/N$ exactly, also after rotation by $U$. The proof applies with $\mu_+=\mu_-=\delta$ and TRACE2049 as fast gap. At unbalanced charge $l=p-q\ne0$, one-step mark averaging is $P_Z P_X$ for the two separate one-axis invariant projections in the ordered convention. Their generators commute up to $e_N(\pm l)$. Thus $P_Z R_{p,q}(X)^tP_Z=0$ unless $lt=0\bmod N$, so $\|P_ZP_X\|^2=\|P_ZP_XP_Z\|\le\gcd(N,l)/N\le |l|/N$. Exponential vanishing follows without treating projective unequal charges as commuting.

## 2. A signed occupation-amplitude field at the full Heisenberg clock

At each date $j$ select disjoint arbitrary moving coordinate sets with projections $E_{j,c}$, $1\le c\le b$, whose total rank is bounded independently of $N,j$. Suppose $\lambda_{c,N}=N^{-1}\sum_j\operatorname{rank}E_{j,c}\to\lambda_c$. Define the honest holomorphic trace polynomial
\[
  Y_N(z)=\operatorname{Tr}\prod_j^{\rm chron}
          Z^{s_j}\Big[I+\sum_c(z_c-1)E_{j,c}\Big]U,\qquad z\in\mathbb C^b .
\]
Under the same closed action gauge, as a random entire function locally uniformly on $\mathbb C^b$ it converges to
\[
  Y(z)=e^{-\frac12\sum_c\lambda_c}
        \sum_{\nu\in\mathbb Z_{\ge0}^b}g_\nu
        \prod_c \frac{\lambda_c^{\nu_c/2}z_c^{\nu_c}}{\sqrt{\nu_c!}},
 \qquad  g_\nu\ \text{independent standard proper complex Gaussians}.        \tag{3}
\]
Zero intensities delete the corresponding positive powers. All fixed mixed moments of finitely many coefficients, evaluations and derivatives converge. At exact physical occupation-count vector $\nu$, the coherent amplitude has asymptotic variance $\prod_c e^{-\lambda_c}\lambda_c^{\nu_c}/\nu_c!$; distinct exact count vectors have independent Gaussian amplitudes in the limit. The $\nu=0$ coefficient is the entire signed trace of words avoiding all marked moving sites. The sum of all coefficients at $z=(1,\ldots,1)$ is the genuine unperturbed **closed-gauge-marked** native complex trace, not an ensemble where the marks are redrawn after fixing the count.

Indeed the word expansion in the $Z$-eigenbasis multiplies each actual ordered complex position transition amplitude by $z_c$ for every visit to the $c$-th aperture at its date, as well as by the actual scalar mark phases. It is the coefficient of a holomorphic polynomial (a coherent sum *before* any squared modulus), not an inferred phase or sign of a count histogram.

For finitely many parameters in a fixed complex polydisc the site matrices need not be unitary but their norms are uniformly bounded. All support inequalities (1) continue to hold with polydisc/degree dependent constants, since $D_j-I=\mathcal A_j(D_j-I)\mathcal A_j$ still holds. Now $\delta=O(1/N)$, $\mu_-\le C/N$, $\mu_+\le1$. The fast bound is unchanged. For zero-character slow factors $\|\Pi(D_j-I)R\Pi\|\le C\delta$ from the two slow supports, so the product of the norms of any collection of slow factors is at most $(1+C/N)^m=O(1)$, preserving (2). For nonzero $h$, other edges have norm at most $1+O(\epsilon)=1+o(1)$ by (1), which cannot overwhelm the $\ge m/2$ contracting edges. All fixed unbalanced moments still vanish. The slow diagonal and finite-dimensional multiplication proof is unchanged, with the bounded total growth $(1+C/N)^m$. On one pair the overlap is
\[
 N^{-1}\operatorname{Tr}(V_j(w)^*V_j(z))
       =1+N^{-1}\sum_c\operatorname{rank} E_{j,c}(z_c\bar w_c-1).
\]
Disjointness at that same date is essential. The product tends locally uniformly to $\exp[\sum_c\lambda_c(z_c\bar w_c-1)]$, the covariance of (3); all pseudo-covariances vanish. In particular a single moving rank-one phase scatterer $z=e^{i\theta}$ has correlation with the intact trace $\exp[\kappa(e^{i\theta}-1)]$, an order-one crossover at $m\sim\kappa N$ even though its single-step operator perturbation need not be small.

For the compact-open topology and all coefficient moments there is no extrapolation of a torus-only limit. Uniform moment bounds of any fixed even order hold for each evaluation on each enlarged compact polydisc by the proof above. Iterated Cauchy's formula on a still larger boundary and Hölder bound the moment of the interior supremum by a constant times the uniform boundary moment. Montel/Arzelà–Ascoli on a countable exhaustion gives tightness in the compact-open holomorphic topology (apply Cauchy also to derivatives); finite-dimensional laws on a countable dense set determine each subsequential law. Series (3) converges locally absolutely almost surely by finite expectation of its series of absolute sup bounds on each compact. The same supremum moments give uniform integrability of any finite product of coefficient/derivative evaluations, which are continuous here. Thus (3) and its joint coefficient assertion follow without equating a finite-$N$ occupation polynomial with independent coefficients.

**Scope and precedence.** TRACE2064 supplies the exact physical closed-action mark subgroup, TRACE2053 the balanced one-axis one-step native affine gap, TRACE1939 the unbalanced two-step affine gap, TRACE557 (4) the native scalar-coordinate flatness, and TRACE2049 the full-Weyl balanced gap only in the full-mark variant. TRACE1370 already proves Poisson occupation for a different positive incoherent word measure; our conclusions concern the complex amplitudes of all words at each count within one common physical mark ensemble. Common-mark Gaussian parameter fields from small-op smoothly varied coupling are not claims about these moving order-one site scatterers or their exact signed occupation-count coefficients. Delocalization on at least one twirled shore is an actual hypothesis in the single-axis theorem: a comparator surgically preserving position sites need not satisfy it. Neither the added scatterers nor the nonunitary parameter values are claimed to be the original one-body map, and this result gives no unmarked $s=0$ coefficient, unmarked eigenangle law, or closure of BGS.

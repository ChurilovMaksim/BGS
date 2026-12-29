# The true Heisenberg propagator is distinguishable from every bare-covariant channel in one use

**Fixed-strength theorem, no pulse.** On $N=41^n$, with the actual zero characteristic, $\tau=10^{-80}$, $U=e^{iN\tau A_N}M$, let $T=5N/41$ be the period of $\operatorname{Ad}M$. The Frobenius scalar product is $\langle X,Y\rangle_N=\operatorname{tr}_N(X^*Y)$ with normalized trace. Write $\Pi_\zeta$ for the complete character spaces of $\operatorname{Ad}M$, $\zeta^T=1$, **including** their degeneracies. At integer date $d$ define the probability vector and its collision probability
\[
 p_d(\zeta)=\|\Pi_\zeta U^d\|_{2,N}^2,\qquad P(d)=\sum_{\zeta^T=1}p_d(\zeta)^2 .
\]
There are absolute native constants $c,C>0$ such that for $L=\lfloor c\log N\rfloor$ and **every** interval $\mathcal D$ of $B\ge L$ consecutive integers, however late,
\[
                 \frac1B\sum_{d\in\mathcal D}P(d)\ \le C/L.          \tag{1}
\]
In particular at all but an $O(1/\log L)$ fraction of the dates in any fixed positive-width Heisenberg band, $P(d)\le C\log L/L$ and the collision entropy is at least $\log L-\log\log L-O(1)$ (natural logs). This is a statement about the **uninterrupted matrix $U^d$ itself**, not an averaged dynamics or bare-transported product of independently sampled kicks.

Say a CPTP channel is bare-covariant if it intertwines conjugation by $M$ with itself. For the unhalved diamond norm, at exactly those dates,
\[
 \inf_{\Lambda\ \mathrm{bare\text{-}covariant}}
       \|\operatorname{Ad}(U^d)-\Lambda\|_{\diamond}
       \ \ge\ 2(1-\max_\zeta p_d(\zeta))
       \ \ge\ 2\big(1-\sqrt{C\log L/L}\big).                        \tag{2}
\]
The entire class includes arbitrary noisy channels, all unitaries commuting with $M$, all intertwining up to scalar, and the zero-kick comparison $\operatorname{Ad} M^d$. It allows a different comparator at each date. One common maximally entangled input and one target projection for each $d$ provide the bound **simultaneously** for all such comparators. For *any* $s=s_N=o(L)$, the diamond distance still tends to two on density-one dates against all channels whose normalized Choi state is a mixture of unit vectors supported on at most $s$ bare charge sectors each, with arbitrary sectors varying between vectors. More precisely the mean deficit from two is at most $2\sqrt{Cs/L}$ in every allowed interval. For the actual pure one-use Choi state its relative entropy of asymmetry with respect to the bare conjugation clock is $H(p_d)\ge-\log P(d)$. These are channel and symmetry statements, not averages of eigenvalue spacings.

**The collision is a positive clock correlation.** Use the genuine short-time all-charge theorem TRACE1513, native_full_period_relative_propagator_dephasing_bare_readout.md. It bounds $\sup_{\zeta,1\le |h|\le L}\|\Pi_\zeta(U^h M^{-h})\|_{2,N}^2\le C N^{-\eta}$ for fixed $\eta>0$. Right multiplication by $M^{-h}$ is unitary in this norm and commutes with every bare charge projection, so exactly the same bound holds for $U^h$. Since the $p_h$ sum to one, $P(h)\le C N^{-\eta}$ on the whole indicated initial range. That short-time theorem alone gives no pointwise estimate for $\Pi_\zeta U^d$ at a chosen Heisenberg date.

Set $R_j=M^j$ and $Q(X)=UXU^*$. Fourier analysis of the *bare* charge vector gives the exact identity
\[
 P(d)=\frac1T\sum_{j=0}^{T-1}
       \left|\operatorname{tr}_N(U^{-d}R_j U^d R_j^*)\right|^2
     =\frac1T\sum_{j=0}^{T-1}\left|\langle R_j,Q^{-d}R_j\rangle_N\right|^2.       \tag{3}
\]
Each inner clock function is a Fourier coefficient of a positive finite spectral probability for $Q$; its modulus square is the Fourier coefficient of that probability convolved with its reflected copy. Consequently the **single common sequence** $P(d)$ is both nonnegative pointwise and positive definite, even, and $P(0)=1$. This removes any union bound over the $T$ different bare sectors. For the Fejer kernel of order $L+1$, integrating its nonnegative kernel against that probability has value at most $1+2\sum_{h=1}^L P(h)=O(1)$. Inserting any additional character in the integral cannot increase its absolute value. The resulting translated triangle of nonnegative coefficients dominates half the sum over its centered block of $L$ integers. Cover an arbitrary $B$-interval by at most $\lceil B/L\rceil$ enlarged blocks: (1) follows. No long-time Egorov, decorrelation hypothesis, or time-origin randomization enters.

There is also a genuine multi-date version. For $q=\lfloor\sqrt{\log\log L}\rfloor$, $K\le L$, arbitrary prescribed integer offsets $b_1,\ldots,b_K$ independent of $d$, the translated multiplicative sampling lemma, (4) of native_heisenberg_stride_generator_spectral_histogram_and_wandering.md, applies verbatim to $P$. Thus
\[
 \mathop{\rm avg}_{d\in\mathcal D}\sum_{k\le K}P(b_k+kd)
   \ \le C K L^{-1+1/q+o(1/q)}.                                     \tag{4}
\]
Taking $K=\lfloor L^{1-4/q}\rfloor$ makes the sum tend to zero in mean. In particular at density-one strides **each** of these nearly logarithmically many dates separates the true channel from every bare-covariant comparator with diamond distance $2-o(1)$. The good set may depend on the offset list; it is not uniform over offset choices after seeing $d$.

**Coherent channel and test.** Let $|\Omega\rangle=N^{-1/2}\sum_i|i,i\rangle$ and $v_d=(U^d\otimes I)|\Omega\rangle$. Vectorization is an isometry for normalized Frobenius norm. The symmetry $R=M\otimes\bar M$ acts on $v_X$ exactly as $X\mapsto MXM^*$, and its projections $E_\zeta$ have $\|E_\zeta v_d\|^2=p_d(\zeta)$. A covariant $\Lambda$ has invariant normalized Choi density $\sigma=(\Lambda\otimes I)(|\Omega\rangle\langle\Omega|)$: transport the first input conjugation through $\Lambda$ and use $(M\otimes\bar M)|\Omega\rangle=|\Omega\rangle$. Thus $\sigma$ is block diagonal, including arbitrary coherence *inside* repeated sectors. More generally, if $w$ is a unit vector on a set $S$ of at most $s$ sectors, Cauchy gives
\[
 |\langle w,v_d\rangle|^2\le \sum_{\zeta\in S}p_d(\zeta)
                      \le\sqrt{sP(d)} .
\]
Convexity gives the same for the indicated mixtures; for invariant density take $s=1$, with the sharper $\max p_d$. The two-outcome projection $|v_d\rangle\langle v_d|$ accepts the true output with probability one. Its false-accept probability is bounded as above, hence trace distance in unhalved norm is at least twice the bias. The diamond distance dominates this on the Bell input and never exceeds two. Jensen in (1) proves the stated mean results. Twirling the pure $|v_d\rangle\langle v_d|$ over $R^j$ yields one orthogonal rank-one block of mass $p_d(\zeta)$ per occupied sector; direct diagonalization gives relative entropy $H(p_d)$ and Jensen gives $H(p_d)\ge-\log P(d)$. Relative entropy of asymmetry and its twirl formula are classical (Gour--Marvian--Spekkens, DOI 10.1103/PhysRevA.80.012307); the physical collision estimate is the new input here.

**Target-independent two-use witness.** The one-use projector in (2) uses the target. There is also one measurement depending **only on $M$**, never on $U$ or $d$, on two independent Bell outputs. For $\mathcal T$ the $R$-twirl, and $S$ the swap of the two output-plus-reference registers, put $W=S-(\mathcal T\otimes I)(S)$. This is Hermitian with $\|W\|_{\rm op}\le2$. On two copies of any common normalized Choi state $\rho$ its expectation is
\[
 \operatorname{Tr}\rho^2-\operatorname{Tr}\rho\mathcal T(\rho)
       =\|\rho-\mathcal T(\rho)\|_2^2.
\]
It is zero on *every* covariant comparator, $1-P(d)$ on the true unitary. The single two-outcome effect $(I+W/2)/2$ consequently has acceptance bias $(1-P(d))/4$ between the two hypotheses. Independent repetitions amplify this fixed bias if desired. This witness by itself does not give the maximal one-use bound (2) and is not asserted against time-dependent or correlated two-use cheating channels.

**Information in bare conjugations.** The $T$ pure Choi vectors $R^jv_d$ have Gram overlaps whose squared mean along differences is exactly $P(d)$. For any $2\le k\le T$, sample $k$ distinct labels uniformly without replacement. The expected normalized squared Frobenius error of their Gram matrix $G$ from $I_k$ is $(k-1)(TP(d)-1)/(T-1)\le(k-1)P(d)$. For a deterministic family of $k$ labels with no larger error, take a polar isometry for its column map (extend it on the zero space; $N^2\ge k$). Its orthonormal columns differ in mean squared norm from the true vectors by at most $\|\sqrt G-I_k\|_{\rm F}^2/k\le\|G-I_k\|_{\rm F}^2/k$. Measuring in that orthonormal family gives average message error at most this quantity, since $1-|\langle u,v\rangle|^2\le\|u-v\|^2$ for unit vectors. In fact average over $d$ **before** choosing the labels: one fixed codebook of $k=o(L)$ bare conjugations for the whole interval has mean over $d$ of its average decoding error at most $Ck/L$, with the receiver's measurement allowed to depend on $d$. Thus a known true Heisenberg clock is a one-query code for $\log k$ nats against this bare phase-reference test on typical dates. This statement concerns choosing conjugated propagators and discrimination; it does not perturb the native spectrum in (1).

**Full bare commutant and actual first-order statistic.** Independently of higher charge sectors let $E=\Pi_1$, the normalized-HS orthogonal projection onto the *entire* commutant of $M$. The scalar $a_d=\|EU^d\|_{2,N}^2=\sum_b\operatorname{tr}_N(P_b U^d P_b U^{-d})$ (bare full eigenprojections $P_b$) is itself even, nonnegative and positive definite: it is the sum of positive clock correlations of $Q$ on $P_b$, and $a_0=1$. The same initial TRACE1513 bound and translated triangle give $\mathrm{avg}_{d\in\mathcal D} a_d=O(1/L)$. Apply also to $a_{2d}$ using the initial range $\lfloor L/2\rfloor$. On density-one dates both vanish. In particular $U^d$ is at normalized-HS distance $1-o(1)$ from the whole bare matrix commutant and $\sqrt2-o(1)$ from every unitary in that commutant, uniformly also if chosen from the data. More exactly its norm-distance to each such unitary is $\sqrt2+o(1)$ by $|\operatorname{tr}_N(V^*U^d)|\le\sqrt{a_d}$. The single bare fidelity $|\operatorname{tr}_N(M^{-d}U^d)|$ vanishes there; TRACE1513 already has an all-clock scalar overlap bound for most *bare residues*, and (1) should not be confused with that result.

Where $p=\operatorname{Tr}U^d\ne0$, the first left gradient in the **ordinary** trace convention of $F_d(X)=|\operatorname{Tr}X^d|/d$ is $G_d=-\operatorname{Im}(e^{-i\arg p}U^d)$. It exists at every physical positive date by the separately proved native intensity tangent theorem. Since $E$ commutes with adjoints, $\|EG_d\|_{2,N}\le\sqrt{a_d}$, and $\|G_d\|_{2,N}^2=(1-\operatorname{Re}(e^{-2i\arg p}\operatorname{tr}_N U^{2d}))/2$ with $|\operatorname{tr}_N U^{2d}|\le\sqrt{a_{2d}}$. Therefore $\inf_{H\in\{M\}'}\|G_d-H\|_{2,N}=1/\sqrt2+o(1)$ on these same density-one dates, even for complex $H$. This is separation from all bare-commuting gradients at *first order alone*. It is not a lower bound for the difference between the two scalar trace moduli, nor does the channel result establish the weak sine law or signed remainder.

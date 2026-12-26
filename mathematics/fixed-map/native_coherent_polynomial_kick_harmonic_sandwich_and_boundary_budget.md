# Coherent polynomial kick harmonic sandwiches and all-length phase-conditioned boundary budget

**Registry:** BGS-TRACE-1455.

# Coherent high-kick harmonic sandwiches and phase-conditioned boundary transfer

#### Coherent sandwiched high kick harmonics. {#par:native-coherent-sandwiched-high-kick}

Put $K_N=\exp(iN\tau A_N)$, with the literal fixed coupling, and write $M=M_N$ in an arbitrary exact orthonormal generator eigenbasis. Fix $0<\eta<A<\infty$ and let $W_k=M K_N^k M$. Let $F(E,E')$ be the fixed nonzero algebraic exception polynomial of the joint-energy bracket separation theorem, including its swapped copy, and let $\mathcal E$ include the finite critical energies and identically-zero vertical and horizontal exceptional slices of this polynomial. For every compact finite union of regular energy intervals $K$ disjoint from $\mathcal E$, we prove $$\sup_{\substack{E_i,E_l\in K\\N^\eta\le |k|\le N^A}}
        |(W_k)_{il}|\longrightarrow0.
 \label{eq:sandwiched-high-kick-entry}$$ Consequently, writing $T^{(k)}=(|(W_k)_{il}|^2)$ for the doubly stochastic transition of the actual sandwiched unitary, $$\sup_{N^\eta\le |k|\le N^A}
    \frac{|\operatorname{Tr}W_k|+\operatorname{Tr}T^{(k)}
                           +\|T^{(k)}\|_{\mathrm{HS}}^2}{N}
 \longrightarrow0.
 \label{eq:sandwiched-high-kick-traces}$$ The Hilbert--Schmidt norm here is ordinary unnormalized matrix norm. In particular the first term is a coherent mixed-word trace, $\operatorname{Tr}(K_N^k M_N^2)$, at polynomially growing kick harmonics. Neither this mixed word nor $T^{(k)}$ represents the full alternating physical long power $U_N^m$.

*Uniform deletion of bad intermediate labels.* Fix arbitrary tolerance $\varepsilon>0$ and endpoints $E_i,E_l\in K$. The row and column probability argument of the joint-energy norm-excision theorem gives uniformly small probability into shrinking neighborhoods of every fixed finite target-energy set, for regular source energies in $K$: any contrary limiting regular eigenstate measure is atomless, and each prescribed joint energy intersection is finite. In particular we may omit narrow fixed critical and exceptional energy bands for intermediate labels $j$ at cost at most $\varepsilon^2$ (up to a fixed constant) in each of $\sum_j P_{ij}$ and $\sum_j P_{jl}$, where $P_{ij}=|M_{ij}|^2$. The remaining intermediate energies lie in finitely many compact regular action annuli.

Choose an integer $r>A+1$, $r\ge2$. By the preceding nonpolynomial action-energy theorem, the $r$-th derivative of each inverse action energy $e_c(I)$ is analytic and not identically zero, with finitely many zeros on an extended compact regular interval. We omit narrow fixed energy neighborhoods of these zeros at the same uniform row and column probability cost. The remaining action intervals have $|e_c^{(r)}|$ bounded below.

For the pair exception $F$, the same uniform row/column proof applies to the mass on $|F(E_i,E_j)|\le\delta$ or $|F(E_j,E_l)|\le\delta$: otherwise pass to a limiting regular source energy in $K$ and its atomless semiclassical measure. The corresponding limiting vertical or horizontal slice has finitely many target energies, since $K$ excludes identically-zero slices, and their joint fibres have zero measure. Choosing $\delta>0$ sufficiently small makes each discarded probability uniformly small. Subdivide the retained endpoint and intermediate energy intervals into finitely many sufficiently fine fixed bins with enlarged margins, so that for each pair of endpoint bins the retained intermediate bins lie in regular transverse graph charts for both adjacent matrix entries. Uniform continuity permits the discarded bins to lie within the previously allowed larger exceptional neighborhoods. Assigning each discarded term to a bad first-row or second-column event gives $$\sum_{j\ {\rm discarded}} |M_{ij}M_{jl}|
 \le \left(\sum_{j\ {\rm bad\ first}}|M_{ij}|^2\right)^{1/2}
       +\left(\sum_{j\ {\rm bad\ second}}|M_{jl}|^2\right)^{1/2}
 =O(\varepsilon)$$ by Cauchy--Schwarz and unitarity. These are uniform row and column estimates, not merely normalized Hilbert--Schmidt deletion.

*Cancellation of exact intermediate cluster mixing.* On the extended retained regular charts use the reverse action-lattice completeness and cluster polar construction of the collective compactness theorem. Exact eigenstates in each cluster of energy diameter $O(h_{\rm sc}^{K_0})$, $h_{\rm sc}=1/N$, admit a full orthonormal polar mode-label basis, with at most one label per regular action component. The polar modes are arbitrary-power close to the sampled WKB action modes. Choose $K_0>A+3$ and the residual orders sufficiently large. Retain whole intermediate clusters inside the selected bins. The clusters crossing any one of the finitely many fixed bin boundaries involve only $O(1)$ labels, since the corrected energies on each regular component have spacing comparable to $h_{\rm sc}$. Their entry contribution is $o(1)$ by the native polynomial maximum-entry bound $|M_{ij}|^2\le CN^{-c}$.

On each retained full cluster, $K_N^k$ differs in operator norm by $O(N^{A+1-K_0})$ from the operator diagonal in its polar mode-label basis with entries $\exp(ikN\tau e_c(I_j;h_{\rm sc}))$: both operators differ from the same scalar cluster phase by at most this quantity, since the exact and approximate cluster energies differ by $O(h_{\rm sc}^{K_0})$. Summing the mutually orthogonal cluster blocks preserves the operator-norm error, as does multiplication by $M$ on either side. Thus the arbitrary exact intermediate cluster mixing cancels in the spectral sum. Each endpoint exact eigenvector is itself a finite unitary mixture of the polar labels in its cluster; enlarged chart margins ensure the same retained regular charts apply. It suffices to estimate each of the finitely many endpoint mode pairs.

*Growing-harmonic stationary-phase estimate.* For a retained branch the one-step WKB matrix entry in the polar action labels is $h_{\rm sc}^{1/2}a_\gamma(I,I';h_{\rm sc})e^{iS_\gamma(I,I')/h_{\rm sc}}$, up to arbitrary-power remainders, with smooth amplitudes of uniformly bounded fixed derivatives on the compact charts. Thus each pair of branches of the two bare factors contributes, on a contiguous shifted intermediate action lattice, a sum of the form $$h_{\rm sc}\sum_j a(I_j;h_{\rm sc})
    \exp\!\left(iN\left[
      k\tau e_c(I_j;h_{\rm sc})+S_1(I_i,I_j)+S_2(I_j,I_l)
                  \right]\right).$$ The amplitude and its fixed derivatives in $I_j$ are uniformly bounded for endpoint parameters in the compact charts. Products involving the arbitrary-power WKB and polar remainders give $o(1)$ after summation over the $O(N)$ intermediate labels. The corrected action energy converges in $C^r$ to the principal energy $e_c$ on each retained interval.

As a function of the continuous lattice index $j$, the $r$-th phase derivative (in turns) has constant sign and magnitude comparable to $\lambda=|k|N^{1-r}$, uniformly for $N^\eta\le|k|\le N^A$. Indeed the $\tau k\,e_c^{(r)}$ term dominates the uniformly bounded derivatives of $S_1+S_2$, because the literal $\tau\ne0$ is fixed and $|k|\ge N^\eta$. The derivative bound persists under the corrected action energy. We have $\lambda\to0$ and $N^r\lambda\to\infty$ uniformly by $r>A+1$. The preceding fixed-order van der Corput derivative principle gives a normalized $o(1)$ for the unweighted sums on these intervals, uniformly in endpoints and harmonics. It gives the same uniform normalized estimate for partial sums: if their lengths are $o(N)$ use the trivial sum bound, otherwise along a contradicting subsequence their lengths are comparable to $N$, and the same derivative hypotheses apply. The amplitude has bounded variation on each fixed interval, so Abel summation yields $o(1)$ for the displayed weighted sum. There are finitely many retained bins, branches and endpoint cluster labels for each fixed tolerance. The discarded amplitude is $O(\varepsilon)$, and $\varepsilon>0$ was arbitrary. This proves [\[eq:sandwiched-high-kick-entry\]](#eq:sandwiched-high-kick-entry){reference-type="eqref" reference="eq:sandwiched-high-kick-entry"}.

The classical energy law is atomless, and the exceptional endpoint set is finite. We may thus choose $K$ of arbitrarily large classical energy measure; the omitted quantum rank fraction tends to the omitted classical measure by the energy Weyl law. On $K$, the first two normalized traces in [\[eq:sandwiched-high-kick-traces\]](#eq:sandwiched-high-kick-traces){reference-type="eqref" reference="eq:sandwiched-high-kick-traces"} tend to zero by the uniform entry estimate; omitted diagonal labels cost at most their number. On $K\times K$, $\sum(T^{(k)}_{il})^2\le \max_{K\times K}T^{(k)}_{il}\,\sum T^{(k)}_{il}=o(N)$. The omitted rows or columns cost at most twice their number, since the transition is doubly stochastic and $0\le T^{(k)}_{il}\le1$. Taking the dimension limit before the omitted energy measure tends to zero proves [\[eq:sandwiched-high-kick-traces\]](#eq:sandwiched-high-kick-traces){reference-type="eqref" reference="eq:sandwiched-high-kick-traces"}.

*Actual boundary harmonics.* In the centered kick-diagonal split of $Q_b=\operatorname{Ad}M$, write the blocks as $A,B,C_b,D_b$. The full kick adjoint equals the identity on the diagonal and $K_R(k\tau)$ on the exterior. Exact block multiplication gives $$P Q_b(P+K_R(k\tau))Q_b P
    =A^2+B K_R(k\tau)C_b
    =T^{(k)}|_{\mathbf1^\perp},$$ where $P$ is the centered kick-diagonal projection and the exterior operator is extended by zero to $P$. Double stochasticity ensures the displayed centered compression is reducing. By the previous native maximum-entry and singular-gap estimates, $\|A\|_{\mathrm{HS}}^2\le CN^{1-c}$ and $\|A\|\le\rho<1$. Hence $|\operatorname{Tr}A^2|=o(N)$ and $\|A^2\|_{\mathrm{HS}}^2=o(N)$. The scalar removal changes the transition trace by one. We conclude uniformly for $N^\eta\le |k|\le N^A$ that $$\frac1N|\operatorname{Tr}(B K_R(k\tau)C_b)|\longrightarrow0,
 \qquad
 \frac1N\|B K_R(k\tau)C_b\|_{\mathrm{HS}}^2\longrightarrow0 .$$ For the actual outgoing block $C=K_R(\tau)C_b$, the factor $B K_R(k\tau)C$ has the same statement with harmonic shifted by one. These are coherent boundary-harmonic estimates, not operator-norm vanishing or estimates of the full long-clock static exterior trace.

*Oriented sandwiches and positive boundary phase measures.* The same proof applies to all four fixed orientations $W_k^{\sigma,\nu}=M^\sigma K_N^k M^\nu$, $\sigma,\nu\in\{+1,-1\}$. Indeed $M^{-1}=M^*$ has conjugate-transposed entries of $M$; its WKB chart is the reciprocal graph with the opposite, swapped action phase and the same compact regular amplitude bounds. The symmetric exception polynomial and the excluded vertical and horizontal energy values accommodate both orientations. The uniform bad row and column probability estimates exchange for $M^*$, and intermediate full-cluster phase replacement is unchanged. The derivatives of the two reciprocal or ordinary bare actions remain uniformly bounded, still dominated by the growing $k\tau\,e_c^{(r)}$ term. Thus [\[eq:sandwiched-high-kick-entry\]](#eq:sandwiched-high-kick-entry){reference-type="eqref" reference="eq:sandwiched-high-kick-entry"}--[\[eq:sandwiched-high-kick-traces\]](#eq:sandwiched-high-kick-traces){reference-type="eqref" reference="eq:sandwiched-high-kick-traces"} hold for all four choices, with the first trace now interpreted as the trace of the indicated oriented word.

In particular, for $K_R=K_R(\tau)$ the exact centered block identities are $$\begin{aligned}
 P Q_b(P+K_R^k)Q_b^*P
   &=AA^*+B K_R^kB^*=T^{(k)}_{+,-}|_{\mathbf1^\perp},\\
 P Q_b^*(P+K_R^k)Q_bP
   &=A^*A+C_b^* K_R^k C_b=T^{(k)}_{-,+}|_{\mathbf1^\perp}.
 \end{aligned}$$ Here each $T^{(k)}_{\sigma,\nu}$ is the entrywise squared modulus of the respective sandwiched unitary, and $K_R^k$ denotes its extension by zero on the inside when appearing in $P+K_R^k$. The centered scalar subtraction changes the trace by one, and $\operatorname{Tr}AA^*=\operatorname{Tr}A^*A=o(N)$. Hence for every fixed $0<\eta<A$, $$\sup_{N^\eta\le |k|\le N^A}
   N^{-1}\left(
       |\operatorname{Tr}(B K_R^k B^*)|
       +|\operatorname{Tr}(C_b^* K_R^k C_b)|
           \right)\longrightarrow0 .
 \label{eq:sandwiched-positive-boundary-harmonics}$$

These two expressions are the Fourier coefficients of positive finite boundary phase measures on the literal kick's exterior eigenphase circle. More precisely, for any circular arc $I$ let $$\mu_B(I)=\operatorname{Tr}(B\Pi_{K_R}(I)B^*),\qquad
 \mu_C(I)=\operatorname{Tr}(C_b^*\Pi_{K_R}(I)C_b).$$ Their total masses are at most $N-1$ because the blocks are contractions, and their $k$-th Fourier coefficients, up to the common sign convention, are exactly the two traces above. For every fixed $\beta>0$ and $L_0<\infty$ we obtain $$\sup_{|\zeta|=1}\frac1N
 \left[
 \mu_B(\{|\lambda-\zeta|\le L_0 N^{-\beta}\})
 +\mu_C(\{|\lambda-\zeta|\le L_0 N^{-\beta}\})
 \right]\longrightarrow0 .
 \label{eq:sandwiched-kick-polynomial-boundary-arcs}$$ Indeed choose $H=\lfloor c_{L_0}N^\beta\rfloor$ with $c_{L_0}>0$ sufficiently small and use the normalized Fejér filter $$f_H(\theta)=\left|H^{-1}\sum_{j=0}^{H-1}e^{ij\theta}\right|^2 .$$ It is nonnegative and bounded below by a fixed positive number on the corresponding centered chord arc. Its Fourier coefficients are bounded in modulus by $1/H$, and vanish for $|k|\ge H$. By positivity, a constant times the shifted filter integral bounds each arc mass. Choose fixed $0<\eta<\beta<A$. The harmonics $|k|<N^\eta$ contribute at most $C N N^\eta/H=o(N)$, using the total mass bound, while the remaining harmonics contribute $o(N)$ by [\[eq:sandwiched-positive-boundary-harmonics\]](#eq:sandwiched-positive-boundary-harmonics){reference-type="eqref" reference="eq:sandwiched-positive-boundary-harmonics"}. The estimates are independent of the arc center.

Finally let $f$ be any bounded spectral function, possibly depending on $N$, supported on an arc $I$ of the width in [\[eq:sandwiched-kick-polynomial-boundary-arcs\]](#eq:sandwiched-kick-polynomial-boundary-arcs){reference-type="eqref" reference="eq:sandwiched-kick-polynomial-boundary-arcs"}. The support identity $f(K_R)=\Pi_{K_R}(I)f(K_R)\Pi_{K_R}(I)$ and Schatten Cauchy--Schwarz give the coherent boundary response estimate $$\begin{aligned}
 \|Bf(K_R)C_b\|_1
 &\le\|B\Pi_{K_R}(I)\|_{\mathrm{HS}}\,
         \|f(K_R)\Pi_{K_R}(I)C_b\|_{\mathrm{HS}}\notag\\
 &\le\|f\|_\infty\sqrt{\mu_B(I)\mu_C(I)}
      =o(N)\|f\|_\infty ,
 \label{eq:sandwiched-coherent-phase-conditioned-boundary}
\end{aligned}$$ uniformly in the arc and the function. This also holds with the actual $C=K_R C_b$ in place of $C_b$, by absorbing the factor $K_R$ into the spectral function without changing its support or supremum norm. Thus the coherent phase-conditioned boundary transfer of the literal kick is small in normalized trace norm on every fixed polynomial phase resolution. These are spectral arcs of the kick difference multiplier $K_R$, not of the full static exterior scattering $S_0$. In particular no bound on the latter's microscopic spectrum or on the complete long-clock signed trace follows from [\[eq:sandwiched-coherent-phase-conditioned-boundary\]](#eq:sandwiched-coherent-phase-conditioned-boundary){reference-type="eqref" reference="eq:sandwiched-coherent-phase-conditioned-boundary"}.

#### All-length phase-conditioned first-return energy.

In the actual centered kick-diagonal split of $Q$, write $B,C,D$ for the incoming, outgoing and exterior blocks as above, and $K_R=K_R(\tau)$. Let $f$ be any bounded spectral function supported on a chord arc $I$ of $K_R$ of radius $L_0N^{-\beta}$, with $\beta>0$ and $L_0<\infty$ fixed. For every exterior residence time $m\ge0$ define the coherent, phase-conditioned first-return operator on the diagonal space by $$F_m=B f(K_R)D^m C .$$ Uniformly over the arc and the function we have the all-length budget $$\sum_{m\ge0}\|F_m\|_{\mathrm{HS}}^2
       \le \|f\|_\infty^2\,\mu_B(I)
       =o(N)\|f\|_\infty^2,
 \qquad
 \sup_{m\ge0}\|F_m\|_1=o(N)\|f\|_\infty .
 \label{eq:phase-conditioned-first-return-budget}$$ All Schatten norms refer to ordinary unnormalized operator classes.

Indeed, row unitarity gives $CC^*=I_R-DD^*$. Therefore for every $M\ge0$, $$\sum_{m=0}^{M}D^m CC^*(D^*)^m
   =I_R-D^{M+1}(D^*)^{M+1}\preceq I_R.$$ No spectral gap for $D$ is required. Multiply this identity by $Bf(K_R)$ and its adjoint, take the trace, and increase $M$ to infinity. Since $f(K_R)f(K_R)^*\preceq\|f\|_\infty^2\Pi_{K_R}(I)$, the resulting sum is at most $\|f\|_\infty^2\mu_B(I)$, which is $o(N)\|f\|_\infty^2$ by [\[eq:sandwiched-kick-polynomial-boundary-arcs\]](#eq:sandwiched-kick-polynomial-boundary-arcs){reference-type="eqref" reference="eq:sandwiched-kick-polynomial-boundary-arcs"}. Also $$\|F_m\|_1
 \le \|B f(K_R)\|_{\mathrm{HS}}\|D^m C\|_{\mathrm{HS}}
 \le \|f\|_\infty\sqrt{\mu_B(I)}\,\sqrt{N-1},$$ using $\|D\|\le1$, $\|C\|\le1$ and the rank-$N-1$ diagonal input. This proves the uniform trace-norm bound.

Thus the mean squared Hilbert--Schmidt energy of the conditioned return over any fixed positive Heisenberg clock band is $o(1)$ for $\|f\|_\infty\le1$, without controlling the length of the individual exterior excursion. The phase mark refers to the literal kick multiplier at the incoming boundary; the intermediate evolution is the true coherent $D^m$. This energy budget supplies neither an unconditioned first-return estimate of the same strength nor the cancellations of the signed determinant expansion, whose clock coefficients carry additional powers of time.

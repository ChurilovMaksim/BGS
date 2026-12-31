# Independent polynomial winding pulses on the true antiperiodic root ensemble

**Scope.** Literal $N=41^n$, $\tau=10^{-80}$, physical-center scalar-free chart and anti-compatible root average $E_+(h)$ as in the companion `native_half_antiperiodic_echo_rms_scattering_and_cross_kraus_purity.md` (SHA256 `3467c17230767447c307269f2fa696a058a2a8f9bfb1f0934d61f68547a735eb`). We derive a true independent-pulse representation of that *ensemble average*, with polynomial winding size and logarithmically separated dates, at the requisite $o(\sqrt N)$ RMS scale. This is not a dephasing of a fixed path or a substitution of independent opposite-sign holonomies. It gives a product of actual paired completely positive channels at moving opposite bases; a quantitative gap on their full nonscalar complement remains to be proved.

## 1. One anti-local shift with exact deck placement

Let $x\in\ker(L^h+I)$, lift with $n=(L^h+I)x\in\mathbb Z^2$, $e=L^h x=n-x$. In the exact scalar-free chart of the companion denote $P_h(y)=U(L^{h-1}y)\cdots U(y)$, $G_z$ the integer deck Weyl. Thus the closed return is projectively

$$V_x=G_n P_h(-x)G_{-n}P_h(x).\tag{1}$$

Here the same physical pair of half transports closes exactly; it is not two fixed-fibre powers at independent bases. Relative stable and unstable transports $S(y,z),T(y,z)$ have the exact covariance and global same-leaf Lipschitz bounds of the antecedent scattering source SHA `1f0ac9b837d08a5a45713e1931ab80d7fb8454b1759ac8eb94052f25a104ed09` and the companion. For $b=s-u$ ($s$ stable, $u$ unstable), define the true winding at arbitrary lifted base $y$ by

$$H_b(y)=S(y+s,y)G_b T(y+u,y)^*.$$

Every deck transition of this formula is the prescribed one in `native_scalar_free_dual_holonomy_coordinate_dictionary.md` (SHA `6f79c90db72ce1d4a6fe386593fd81df8749b8d7029d3ef067fc03692763439f`); gauge scalars disappear only projectively/under squared trace. The opposite winding is $H_{-b}(-y)$, **not** to be replaced by $H_b(y)^*$.

For *any* integer $b$ with $|b|\le R$ polynomial in N let $\delta=(L^h+I)^{-1}b$. This is an anti-compatible perturbation. Decompose as before: departure stable shift $\delta_s=s/(1+\lambda^{-h})$, arrival unstable shift $L^h\delta_u=-u/(1+\lambda^{-h})$; the remaining two endpoint components and the errors of replacing these by $s,-u$ are $O(R\lambda^{-h})$. At the midpoint $j=\lfloor h/2\rfloor$ both shifts are $O(R\lambda^{-h/2})$. Exact relative transport covariance on the two halves of this half-return, first via the stable displacement and then via the unstable displacement, telescopes to

$$P_h(x+\delta)=T(e-u,e)^*P_h(x)S(x+s,x)+O_{\rm op}(R\lambda^{-h/2}).\tag{2}$$

For explicit justification, on the initial $j$ steps compare $x+\delta_s$ with $x$ by exact stable covariance, leaving initial correction $S(x+\delta_s,x)$ and terminal inverse stable transport whose norm difference from I is at most $C |L^j\delta_s|$. Adding the unstable $\delta_u$ throughout these $j$ steps costs at most $C\sum_{k<j}|L^k\delta_u|\le C R\lambda^{-h/2}$ by the global Lipschitz bound and unitarity telescope. On the final $h-j$ steps compare $L^j x+L^j\delta_u$ with $L^j x$ by exact unstable covariance, leaving terminal correction $T(e+L^h\delta_u,e)^*$ and initial unstable transport within $C |L^j\delta_u|$ of I. Including the contracting stable shift throughout costs $C\sum_{k\ge j}|L^k\delta_s|\le C R\lambda^{-h/2}$. Replace endpoints by $s,-u$ using the same-leaf Lipschitz bound. These estimates are uniform in the arbitrary base lift $x$. Applying to $-x,-\delta$ gives the corresponding second-half comparison with signs reversed.

The shifted return (1) has deck $n+b$. Since $e=n-x$, exact integer covariance gives $T(e-u,e)^*=G_n T(-x-u,-x)^*G_n^*$ projectively and $T(-e+u,-e)^*=G_{-n}T(x+u,x)^*G_n$ projectively. Substituting both versions of (2) in (1), multiplying projective decks, and moving the last $S(x+s,x)$ factor cyclically to the front yields

$$\boxed{\operatorname{Tr}V_{x+\delta}=\mathrm{phase}\ \operatorname{Tr}\big(H_b(x)G_nP_h(-x)H_{-b}(-x)G_{-n}P_h(x)\big)+O(CNR\lambda^{-h/2}).}\tag{3}$$

This controls genuine opposite local insertions without any small-winding approximation to their matrices. At all positive proportional clocks $h\asymp N$ it is exponentially accurate for polynomial R. Averaging over uniform x in the anti-root group is exactly invariant under $x\mapsto x+\delta$, so (3) may be averaged once or many times; no reweighting of x is needed.

## 2. Many disjoint pulses and quantitative error

Let $0\le t_1<\cdots<t_k<h$ be cyclically separated by at least $2J+2$, with $J=\lceil C_1\log N\rceil$, and let $b_i$ be independent variables in arbitrary finite polynomial-radius winding sets, $|b_i|\le R=N^\beta$ with fixed $\beta$. Constants may depend on $\beta$. Define

$$x'=x+\sum_{i=1}^kL^{-t_i}(L^h+I)^{-1}b_i\pmod{\mathbb Z^2}.$$

Because $L$ is integral unimodular all shifts are in the same anti-compatible finite group. For every fixed choice of all $b_i$, translation is a bijection of this finite group, so

$$\mathbb E_x\mathbb E_{\mathbf b}|\operatorname{Tr}V_{x'}|^2=E_+(h)\tag{4}$$

exactly. In particular this introduces genuine independent variables without changing the positive average to be estimated.

Here are explicit real lifts and seams. For a pulse at time $t_i$, set $\delta_i=(L^h+I)^{-1}b_i$. On cyclic times with $0\le q-t_i<h$ use $\Delta_i(q)=L^{q-t_i}\delta_i$; on $h\le q-t_i<2h$ use $\Delta_i(q)=-L^{q-t_i-h}\delta_i$, extended with period $2h$. Then $\Delta_i(q+1)=L\Delta_i(q)$ except at arrival times $t_i,t_i+h$. At arrival $t_i$ its new lift equals $L\Delta_i(t_i-1)+b_i$; at arrival $t_i+h$ the increment is $-b_i$. These are exact integer deck jumps, not small-error estimates. Formula (1) and the projective deck convention implement each jump by $G_{b_i}$ or $G_{-b_i}$ in the scalar-free return. The total perturbed lift $x_q+\sum_i\Delta_i(q)$ follows the same chronological chart cocycle, with all original background deck jumps also unchanged. Additional integer jumps add exactly; their central products contribute only unit scalar factors.

The stable/unstable formulas in §1 give

$$|\Delta_i(q)|\le C R\lambda^{-\operatorname{dist}(q,\{t_i,t_i+h\})},\tag{5}$$

where dist is cyclic integer distance. Before its arrival $t_i$ the lift is the unstable tail ending, in the unjumped next base, at $u_i+O(R\lambda^{-h})$; after $t_i$ it is the stable tail beginning at $s_i+O(R\lambda^{-h})$. The opposite signs apply at $t_i+h$. With the chosen separation, outside all windows $[t_i-J,t_i+J]$ and $[t_i+h-J,t_i+h+J]$ the sum of norms is at most $C R\lambda^{-J}$ (geometric series, uniform in k). Inside a given window, omitting every other pulse costs at most $C R\lambda^{-J}$ pointwise, again by separation and geometric summation. Consequently one may use background evolution outside windows, and actual single-pulse shifted evolution inside, at total operator-norm error $O(h R\lambda^{-J})$, by the global one-step Lipschitz estimate and ordinary telescope through unitary products. No estimate of the full product derivative is required.

For completeness the remaining single-pulse window replacement is also exact covariance up to the same small error: on its preceding J steps retain only the unstable tail; the stable error summed over these steps is $O(R J\lambda^{-(h-J)})$. The initial unstable offset is $O(R\lambda^{-J})$ and its terminal value before the jump is $u_i+O(R\lambda^{-h})$. Relative covariance therefore replaces the perturbed prefix by $T(x_{t_i}+u_i,x_{t_i})^*$ times the true background prefix with error $O(R\lambda^{-J}+R J\lambda^{-(h-J)})$. On the following J steps retain the stable tail, producing background postfix times $S(x_{t_i}+s_i,x_{t_i})$ at its beginning, with the same error. At the intervening exact deck jump $+b_i$ the three local factors multiply to $H_{b_i}(x_{t_i})$. At the opposite date the jump is $-b_i$ and the factor $H_{-b_i}(x_{t_i+h})$; after the actual background deck conversion the latter is projectively $H_{-b_i}(-x_{t_i})$. These replacements compare the same true chronological matrices, and work also for a window crossing the arbitrary displayed clock seam by rerooting the cyclic trace.

The result, with all exterior factors the original fixed-background $U(x_q)$ (including their exact deck transitions), is a cyclic return product $\mathcal V(x,\mathbf b)$ with an insertion $H_{b_i}(x_{t_i})$ precisely at date $t_i$ and its opposite-base counterpart precisely at date $t_i+h$, and with no pulse at all other dates. For a pointwise unit phase,

$$|\operatorname{Tr}V_{x'}-\mathrm{phase}\ \operatorname{Tr}\mathcal V(x,\mathbf b)|\le C N h R\lambda^{-J}+C N k R J\lambda^{-(h-J)}.\tag{6}$$

Choose $C_1$ so $C_1\log\lambda>\beta+3$; both terms in (6) are then $o(\sqrt N)$ for $h\asymp N$. This remains true when $k$ is of its maximum available order $h/\log N$. The estimate is uniform over all background roots, all b draws and all the stipulated separations. It does not approximate the loop matrices by ordinary Weyls or assert factorization of their signs. Using (4) and the reverse $L^2$ triangle inequality gives

$$\boxed{\big|\sqrt{E_+(h)}-\sqrt{\mathbb E_x\mathbb E_{\mathbf b}|\operatorname{Tr}\mathcal V(x,\mathbf b)|^2}\big|=o(\sqrt N).}\tag{7}$$

## 3. Exact conditional paired-channel chronology

For each background x, cut the full return at half clock and synchronize the two h-step halves, retaining the background deck at the seam (or conjugate into matched opposite-fibre charts). The elementary tensor-swap trace identity $\operatorname{Tr}(S_{\rm phys}(A\otimes B))=\operatorname{Tr}(AB)$, with $S_{\rm phys}$ the physical Hilbert-space swap, shows that after taking squared modulus, the independent local variables enter as paired channels on $\operatorname{End}(\mathbb C^N\otimes\mathbb C^N)$, interleaved by the true paired background unitaries. At each date $t_i$ the channel is exactly

$$\Phi_i=\mathbb E_{b_i}\operatorname{Ad}\big(H_{b_i}(x_{t_i})\otimes H_{-b_i}(-x_{t_i})\big),\tag{8}$$

up to the fixed base/chart conjugations already retained in the intervening background factors. The closing seam is $\operatorname{Ad}S_{\rm phys}$ in the usual synchronized chart. There is no $\mathbb E\Phi_1\otimes\mathbb E\Phi_2$ replacement: the same independent random $b_i$ is used in the two opposite factors of (8), and only **distinct dates i** are independent conditional on x. The channel at each date is a true bistochastic CP map. The ordered conditional expectation is the product of these CP means and the actual fixed intervening paired adjoint unitaries, by finite independence. The scalar invariant contributes one exactly. Mixed scalar/traceless factors either give zero seam or are controlled by the maintained one-copy channel gap with the appropriate spectator. The full remaining balanced two-copy collective problem is not a consequence of that one-copy gap (nor of the unbalanced same-sign two-positive projective norm theorem).

For example a genuine uniform gap $1-\|\Phi_i|_{\rm all\ traceless\ pair}\|\ge cN^{-a}$ with $a<1$, after an appropriate fixed number of consecutive pulses if necessary and uniformly in the occurring opposite bases, would give exponentially small nonscalar contribution by $k\asymp N/\log N$ pulses and the polynomial trace prefactor $N^4$. But such a bound is not asserted here. It must handle the actual correlated paired gates, not two independent unitary designs. The result gives a precise independent-date ensemble reduction with variable actual opposite bases for the native Half average, at its required RMS precision; neither full Half nor the unmarked $J_2$ is proved.

## 4. A weaker sufficient quadratic criterion using marginal frame potentials (root's observation)

Full paired gap in (8) is stronger than is necessary. Condition on the background x and, if used, all outer base sampling labels. Split the synchronized half chronology into two nonempty consecutive blocks of independent pulse variables. Write each actual two-shore forward product in block i as $X_i\otimes Y_i$; the two matrices within this pair may be arbitrarily correlated. The two blocks are independent conditional on the fixed background, because their inner winding variables are disjoint. All intervening fixed unitary factors, including fixed chart/seam conversions other than the physical swap, are absorbed in the products themselves. Set

$$M_i=\mathbb E\operatorname{Ad}(X_i\otimes Y_i),\qquad
F_2(X_i)=\mathbb E_{X_i,X_i'\,\mathrm{ind}}|\operatorname{Tr}(X_i^*X_i')|^4,$$

and similarly $F_2(Y_i)$; the prime pair is a second independent draw of the whole correlated block, and each marginal is a genuine probability law. In ordinary unnormalized Frobenius norm on the channel matrices,

$$\|M_i\|_F^2=\mathbb E|\operatorname{Tr}(X_i^*X_i')|^2|\operatorname{Tr}(Y_i^*Y_i')|^2\le\sqrt{F_2(X_i)F_2(Y_i)}.$$

This is the exact adjoint trace identity $\operatorname{Tr}(\operatorname{Ad}V)=|\operatorname{Tr}V|^2$ followed by scalar Cauchy-Schwarz, with no change of the joint distribution. Since $\operatorname{Ad}S_{\rm phys}$ is unitary, ordinary HS Cauchy-Schwarz gives the conditional positive echo bound

$$0\le \operatorname{Tr}(\operatorname{Ad}S_{\rm phys} M_2M_1)\le\|M_1\|_F\|M_2\|_F\le\big(F_2(X_1)F_2(Y_1)F_2(X_2)F_2(Y_2)\big)^{1/4}.\tag{9}$$

Thus it suffices to prove $F_2=o(N)$ for each of the four marginal physical products **in average over the background**: by Hölder the same right side with each factor replaced by its background expectation bounds the averaged quantity in (7). Together with the RMS transfer this would give $E_+(h)=o(N)$ (or the weighted canonical counterpart), without proving full anti-paired mixing or independent signs. This identifies a potentially more accessible precise marginal degree-two task. The known one-copy channel gap only gives first-moment design; the scalar fourth-moment ladder gives one-step frame-potential bound $O(N^{2-c})$, not $o(N)$; fixed-polynomial rank small-set expansion on the positive two-factor space does not yet pay the required dimension. Likewise the established same-sign proper-period signed cyclic-fold estimates are not these positive relative unitary frame potentials. No proof of the required marginal frame-potential estimate is claimed here.

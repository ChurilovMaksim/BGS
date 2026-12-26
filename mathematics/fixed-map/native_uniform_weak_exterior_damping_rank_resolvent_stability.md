# Uniform weak exterior damping and rank-sensitive positive resolvent comparison

**Registry:** BGS-TRACE-1448.

# Quantitative weak exterior damping and rank-sensitive positive stability

#### Uniform weak exterior damping from the actual row-energy inequality. {#par:native-broad-uniform-weak-exterior-damping}

In the same exact centered broad split $Q|_{I^\perp}=(A,B;C,D)$ and $T=T_N=O(\log N)$ with $\|A^T\|\le1/2$, introduce the true marked contraction $$W(w)=(P+wR)Q|_{I^\perp},\qquad |w|\le1 .$$ Uniformly throughout this full complex disk, $$\boxed{\quad
       \|W(w)^{T+1}\|^2\le1-\frac{1-|w|^2}{64},
 \qquad
       \|W(w)^m\|\le
        \exp\!\left[-\frac{1-|w|^2}{128}
                    \left\lfloor\frac{m}{T+1}\right\rfloor\right].
 \quad}                                                      \tag{14}$$ In particular its true algebraic spectral radius is at most $\exp[-(1-|w|^2)/(128(T+1))]$. The bound is linear in the damping strength, with only the actual logarithmic block length. No assertion is made about the weakly or unmarked canonical limit.

For the proof, take any centered unit $x_0$, let $x_j=W(w)^j x_0$, and write $p_j=Px_j$, $r_j=Rx_j$, $q_j=R Qx_j$. Then $$p_{j+1}=A p_j+B r_j,\qquad r_{j+1}=w q_j,\qquad
 \|x_j\|^2-\|x_{j+1}\|^2=(1-|w|^2)\|q_j\|^2 .$$ Put $S=\sum_{j=0}^{T}\|q_j\|^2$. Iterating the inside equation from date 1 to date $T+1$, then using the exact row-energy identity $\sum_{j<T}A^jBB^*(A^*)^j\preceq I$ from the preceding theorem, gives $$\|p_{T+1}\|
 \le\tfrac12\|p_1\|+
      \Big(\sum_{j=1}^{T}\|r_j\|^2\Big)^{1/2}
 \le\tfrac12+\sqrt S,\qquad
 \|r_{T+1}\|\le\sqrt S .$$ If $S\le1/64$, orthogonality would imply $\|x_{T+1}\|^2\le(1/2+1/8)^2+1/64=26/64$, whereas exact loss telescoping gives $\|x_{T+1}\|^2=1-(1-|w|^2)S\ge63/64$, a contradiction. Thus $S>1/64$ for every unit input, proving the first inequality in (14). Submultiplicativity and $\sqrt{1-u}\le e^{-u/2}$ prove the power and spectral-radius assertions. At $w=1$ the first inequality reduces to unitary contractivity, while the proof of $S>1/64$ gives a direct exterior observability bound over these $T+1$ clocks for the full unmarked unitary.

This estimate differs from the exact signed high-inside visitation deletion of TRACE-1319 and TRACE-1322, which used a small complex marking disk and did not give this uniform linear-strength power gap for the entire contraction $W(w)$ up to the unit circle. It is also distinct from the opposite interior marking in TRACE-1323. Strong enough exterior damping can therefore suppress the centered marked Heisenberg trace, e.g. if $(1-|w|^2)N/(\log N)^2\to\infty$, by the trivial dimension bound after (14). It cannot be removed by an uncontrolled comparison: at strength $s=O(N^{-1})$, (14) supplies only a gap of order $1/(N\log N)$, and the original unmarked signed and positive Planck problems remain open.

#### Positive Herglotz trace stability under small-rank damping.

For any two contractions $Q,W$ on the same finite Hilbert space (in particular the physical unitary adjoint and a genuine hard or soft marked contraction), define for $|z|=r<1$ $$K_W(z)=2\Re(I-zW)^{-1}-I
       =(I-\bar zW^*)^{-1}(I-r^2W^*W)(I-zW)^{-1}\succeq0 .$$ Only when $W$ is unitary does this simplify to $(1-r^2)(I-zW)^{-*}(I-zW)^{-1}$. If $\operatorname{rank}(Q-W)\le d$, the exact resolvent identity gives rank at most $d$ for the resolvent difference; its ordinary operator norm is at most $2/(1-r)$ by contraction of both operators. Therefore, using $|\operatorname{Tr}X|\le \|X\|_1\le\operatorname{rank}(X)\|X\|$, $$\big|\operatorname{Tr}K_Q(z)-\operatorname{Tr}K_W(z)\big|
                       \le \frac{4d}{1-r}.                 \tag{15}$$ At $r=e^{-a/N}$, fixed $a>0$, this costs $O_a(dN)$, uniformly in angle and damping strength. In particular if an actual marked contraction obtained by removing or damping a rank $O(N)$ aperture is proved to have positive Abel trace $O(N^2)$, the original unmarked unitary has the same bound; if the rank is $o(N)$, their normalized positive trace difference is $o(1)$. A hard fixed broad aperture of rank proportional to $N^2$ is not within this useful comparison range. This is the elementary positive Herglotz counterpart of the existing fixed-rank monitored resolvent comparison and the separately proved signed canonical low-rank damping estimate: (15) applies to arbitrary contractions of the same dimension, with no positivity of their trace coefficients assumed. No actual marked Planck upper bound is supplied by (15).

The small-rank comparison and the broad logarithmic gap cannot be combined merely by replacing the broad mark with a small aperture. Indeed, if $H$ is an orthogonal hole projection of rank $d$ on the centered space of dimension $D=N^2-1$, the subspace $\bigcap_{j=1}^m\ker(HQ^j)$ has dimension at least $D-md$. For every vector in this intersection and every $|w|\le1$, induction gives $((I-H+wH)Q)^jv=Q^jv$ for $1\le j\le m$. Thus $\|((I-H+wH)Q)^m\|=1$ whenever $md<D$, irrespective of the exact dynamics or mark strength. A rank $O(N)$ aperture admits no strict uniform operator-norm decay at logarithmic times. The marked rank $O(N)$ Planck bound required by (15) would therefore need long-time observability or direct angular trace control, not simply the preceding broad no-wrap estimate.

# A logarithmic no-return corridor for shrinking chord apertures {#sec:native-shrinking-positive-fraction-occupancy}

For a polynomially shrinking ordinary chord aperture, the exact relative Weyl jump estimate and hyperbolic cone geometry jointly give a logarithmic interval on which an exterior excursion cannot return. This strengthens the signed high-inside occupancy deletion for such apertures to a fixed positive fraction of permitted exterior dates. The estimate is for complete signed occupation coefficients, not for unmonitored positive Poisson traces.

Let $Q=\operatorname{Ad}U_N$ be the literal adjoint at $N=41^n$, with its exactly reducing scalar removed. In the established bare adapted Weyl label norm $$|l|_* = |l_u|+|l_s|
       =\max(|l_q|,|l_p|/\sqrt2)$$ the forward integer label dilation is $A_{\mathrm{lin}}(u,s)=(\lambda u,\lambda^{-1}s)$, with $5<\lambda=3+2\sqrt2<6$. The inverse convention interchanges the two labels. For a fixed $0<\alpha<1$ set $R_N=N^\alpha$, and let $P$ be the actual hard centered nonscalar projection onto the ordinary labels $|l|_*\le R_N$. This is a physical chord aperture of radius $N^{\alpha-1}$, eventually contained in the fixed broad Green aperture at the literal coupling. At $\alpha=1/2$ its rank is $O(N)$. Write the centered unitary split as $$Q=\begin{pmatrix} A&B\\ C&D\end{pmatrix}$$ on the inside and outside spaces. The symbol $r$ below denotes a complex marking radius, not the physical aperture.

## An exact relative jump cut

The accepted zero-deck lift of the actual Weyl sine generator has entries $$G_N(l+u,l)=2N\widehat g_u\sin(\pi\omega(u,l)/N)$$ up to its fixed global convention sign. The finite folded coefficients are obtained from the corresponding lifted Dyson paths with their exact unit Weyl phases. We use the known bounds $|u|_*\le9$, $\sum_u|\widehat g_u|<2$, and $|\omega(u,l)|\le14|l|_*$. Take $\sigma=1/10$. The elementary absolute column sum with the additional jump weight $e^{\sigma|u|_*}$ is at most $600|l|_*$, since $2N|\sin(\pi\omega/N)|\le2\pi|\omega|$. Along $b$ elementary jumps, the intermediate norms are at most $|l|_*+9j$ at the $j$-th step. Therefore the total absolute kick-path weight multiplied by the exponential of $\sigma$ times the total jump norm is bounded by $$\begin{aligned}
 \sum_{b\ge0}\frac{(600\tau)^b}{b!}
                     \prod_{j=0}^{b-1}(|l|_*+9j)
  &=(1-5400\tau)^{-|l|_*/9}\\
  &\le e^{1200\tau |l|_*}.
\end{aligned}$$ Here the exponential of the norm of a total jump is bounded by the product of the elementary exponential weights. This is the relative Dyson argument of the exact zero-deck transfer, now used as a jump-tail bound. The scalar column remains isolated. Since the cat acts first and increases the adapted input norm by at most six, the sum of absolute full-step contributions whose lifted total kick jump exceeds $J$ is bounded by $$\exp(7200\tau|l|_*-\sigma J).
 \label{eq:shrinking-relative-jump-tail}$$ The bound is taken before any cancellation of the finite-folded paths. It consequently controls the finite-column error, including possible unit seam phases.

Fix $\delta=1/100$, and define a cut matrix $\widetilde Q$ by retaining, for each centered incoming label $l$, only the total kick jumps satisfying $$|u|_*\le\delta\max(R_N,|l|_*).$$ By [\[eq:shrinking-relative-jump-tail\]](#eq:shrinking-relative-jump-tail){reference-type="eqref" reference="eq:shrinking-relative-jump-tail"}, the deleted absolute column sum is at most $e^{-c\max(R_N,|l|_*)}\le e^{-cR_N}$, for a fixed $c>0$, since $\sigma\delta\gg7200\tau$ at the literal pin. Summing squared column norms over the at most $N^2$ labels gives $$\|Q-\widetilde Q\|\le N e^{-cR_N}=:\epsilon_N,
       \qquad \|\widetilde Q\|\le1+\epsilon_N .
 \label{eq:shrinking-cut-error}$$ This column-dependent cut is used only to establish the exterior return corridor; it does not replace the separate actual weighted inside estimate.

## No short exterior return

Suppose a retained cut path exits the inside aperture in one step, starting from $|l|_*\le R_N$. The lifted output norm is at most $(6+\delta)R_N<7R_N=o(N)$, hence its centered residue incurs no wrap. Its stable coordinate has magnitude at most $(\lambda^{-1}+\delta)R_N<0.21R_N$. Since it is exterior, its unstable coordinate has magnitude greater than $0.79R_N$, and in particular it lies in the cone $|s|\le|u|/2$.

For a subsequent exterior step in this cone, the relative jump cut is bounded by $1.5\delta|u|$. As long as the next lifted label remains in the centered chart, its coordinates satisfy $$|u'|\ge(\lambda-1.5\delta)|u|>5|u|,
 \qquad
 |s'|\le(\lambda^{-1}/2+1.5\delta)|u|<0.115|u|.$$ Thus the cone persists and the output stays outside $P$. The upper bound on each successive lifted norm is $7|l|_*$. Choose $$L_N=\left\lfloor
                 \frac{1-\alpha}{2\log7}\log N\right\rfloor .
 \label{eq:shrinking-noreturn-length}$$ Every lift through at most $L_N+2$ steps starting in the original aperture has norm at most $7^{L_N+2}R_N=O(N^{(1+\alpha)/2})=o(N)$. Both original integer coordinates therefore remain strictly within the centered chart, since their maximum magnitude is bounded by $\sqrt2 |l|_*$. This establishes the no-wrap assumption by induction. In particular a final attempted return in that calendar is impossible for the cut path. The individual elementary Dyson increments need not be separately unwrapped; the exact total lifted jump and fold identity concerns the full step and is precisely what the support argument uses.

Let $\widetilde B,\widetilde C,\widetilde D$ denote the cut blocks. We have proved $\widetilde B\widetilde D^{\,j}\widetilde C=0$ for $0\le j\le L_N$. Telescoping the $j+2$ actual and cut block factors, using [\[eq:shrinking-cut-error\]](#eq:shrinking-cut-error){reference-type="eqref" reference="eq:shrinking-cut-error"}, gives $$\|BD^jC\|\le(j+2)\epsilon_N(1+\epsilon_N)^{j+1},
                       \qquad 0\le j\le L_N .
 \label{eq:shrinking-real-noreturn}$$ For longer exterior dwells only the actual contraction bound $\|BD^j C\|\le1$ will be used.

## A fixed complex marking disk

Use the actual polynomial-weight inside bound for every retained ordinary no-wrap coordinate cutoff from the broad Green analysis. In this adapted shrinking aperture its diagonal similarity $W$ has condition ratio at most $C(1+R_N)^8$ and, for all sufficiently large $N$, $$\|WAW^{-1}\|\le1/7 .$$ Define the actual first-return transfer $$F(w)=A+wB(I-wD)^{-1}C,\qquad |w|<1 .$$ For any fixed $0<r_*<1$, [\[eq:shrinking-real-noreturn\]](#eq:shrinking-real-noreturn){reference-type="eqref" reference="eq:shrinking-real-noreturn"} and actual contractivity give, uniformly on $|w|\le r_*$, $$\|F(w)-A\|\le O(e^{-c'R_N})
                     +\frac{r_*^{\,L_N+2}}{1-r_*}.
 \label{eq:shrinking-fixed-disk-feedback}$$ Choose this fixed $r_*$, depending on $\alpha$, small enough that $$|\log r_*|\,\frac{1-\alpha}{2\log7}>8\alpha+2 .$$ Multiplying [\[eq:shrinking-fixed-disk-feedback\]](#eq:shrinking-fixed-disk-feedback){reference-type="eqref" reference="eq:shrinking-fixed-disk-feedback"} by the polynomial condition ratio of $W$ gives $o(1)$ uniformly on the full fixed complex disk. Hence for large $N$ $$\sup_{|w|\le r_*}\|W F(w)W^{-1}\|\le\tfrac12,\qquad
  \sup_{|w|\le r_*}|\operatorname{Tr}F(w)^k|
                               \le d\,2^{-k}\quad(k\ge1),
 \label{eq:shrinking-F-fixed-radius}$$ where $d=\operatorname{rank}P$. This is a trace bound via similarity, not a uniformly contracting unweighted physical transfer. The logarithmic interval of suppressed exterior returns is what permits a fixed complex marking disk despite the polynomial similarity cost.

## Complete signed occupancy coefficients

Let $R=I-P$ on the centered space. Define the complete signed occupancy polynomial by $$\operatorname{Tr}((P+wR)Q)^m
                              =\sum_{j=0}^m a_{m,j}w^j .$$ Thus $j$ counts exterior dates and all their placements, phases, and fragmentations are included. For $j<m$, the exact coefficient identity is $$a_{m,j}=\frac{m}{m-j}[w^j]\operatorname{Tr}F(w)^{m-j}.
 \label{eq:shrinking-exact-occupancy-coefficient}$$ Indeed eliminating the exterior block in the actual determinant gives $$\det(I-z(P+wR)Q)=
      \det(I-zwD)\det(I-zF(zw)).$$ Expand the normalized negative logarithms through their convergent trace series in a neighborhood of the origin (or as formal power series). The first factor contributes only to coefficients $z^m w^m$. For $j<m$ the second factor's coefficient of $z^m w^j$ comes only from its trace term of length $m-j$. Multiplication by $m$ yields [\[eq:shrinking-exact-occupancy-coefficient\]](#eq:shrinking-exact-occupancy-coefficient){reference-type="eqref" reference="eq:shrinking-exact-occupancy-coefficient"}. No sign or probability interpretation of the individual paths is invoked.

By Cauchy's coefficient bound on the fixed disk of [\[eq:shrinking-F-fixed-radius\]](#eq:shrinking-F-fixed-radius){reference-type="eqref" reference="eq:shrinking-F-fixed-radius"}, $$|a_{m,j}|\le
             \frac{m}{m-j}\,d\,r_*^{-j}2^{-(m-j)} .
 \label{eq:shrinking-occupancy-bound}$$ Fix a constant $\eta>0$ so small that $$(1-\eta)\log2-\eta|\log r_*|\ge\kappa>0 .$$ For example $\eta=\log2/[4(\log2+|\log r_*|)]$ suffices. Uniformly for $0\le j\le\eta m$, [\[eq:shrinking-occupancy-bound\]](#eq:shrinking-occupancy-bound){reference-type="eqref" reference="eq:shrinking-occupancy-bound"} is at most $C d e^{-\kappa m}$. Accordingly the sum of absolute complete signed coefficients over this entire occupancy range is bounded by $$\sum_{0\le j\le\eta m}|a_{m,j}|
                                \le C d m e^{-\kappa m}.
 \label{eq:shrinking-positive-fraction-deletion}$$ At every fixed Heisenberg band $c N\le m\le C N$, this is smaller than any inverse power of $N$. Restoring the scalar adds exactly its unit contribution to $j=0$ and nothing to any other coefficient.

The admissible exterior occupancy fraction $\eta$ is fixed and positive for each fixed $\alpha<1$. This improves the previous vanishing permitted fraction at a fixed physical broad aperture, but concerns a shrinking ordinary chord aperture only. Even the Planck-scale label radius $R_N=\sqrt N$, of rank $O(N)$, is included. Damping the exterior in this argument would still have rank $N^2-O(N)$; the rank-$O(N)$ stability for damping the *inside* cannot transfer this selected cancellation to the full canonical statistic. Nor does [\[eq:shrinking-real-noreturn\]](#eq:shrinking-real-noreturn){reference-type="eqref" reference="eq:shrinking-real-noreturn"} suppress the exterior feedback at the Planck marking radius $e^{-c/N}$, where its logarithmic delay factor tends to one. The outside-dense histories, unmonitored positive Abel trace, and full noiseless BGS limit remain open.

#### A static unitary rank reduction at a Planck-sized chord aperture. {#par:shrinking-static-unitary-rank-reduction}

For the same centered block decomposition, with $d=\operatorname{rank}P$, the inside algebraic radius is strictly less than one. Hence $I-A$ is invertible. Define the exact boundary scattering unitary at the pinned phase $$S_0=D+C(I-A)^{-1}B$$ on the outside Hilbert space. To verify unitarity directly set $X=(I-A)^{-1}B$. The exact block multiplication gives $$Q\binom{Xy}{y}=\binom{Xy}{S_0y}.$$ Taking squared norms and using the full centered unitary proves $\|S_0y\|=\|y\|$. The exterior space is finite-dimensional, so $S_0$ is unitary.

More importantly the following factorization is exact: $$Q-\begin{pmatrix}I_P&0\\0&S_0\end{pmatrix}
    =\binom{A-I_P}{C}\!
      \begin{pmatrix}I_P&-(I-A)^{-1}B\end{pmatrix}.
 \label{eq:shrinking-static-rank-factor}$$ The top-right block on the right is $B$, and the bottom-right block is $-C(I-A)^{-1}B=D-S_0$. Thus the two centered unitaries differ by rank at most $d$, independently of their delay norm or the size of the exterior memory.

For any proper arc of the unit circle, choose a point outside the arc and outside the two finite spectra, and use the Cayley transform with pole at that point. It maps the circle minus the pole monotonically to the real line and sends the two unitaries to Hermitian operators. The resolvent identity and [\[eq:shrinking-static-rank-factor\]](#eq:shrinking-static-rank-factor){reference-type="eqref" reference="eq:shrinking-static-rank-factor"} show that the Hermitian difference has rank at most $d$. If its positive and negative inertias are $d_+,d_-$, with $d_++d_-\le d$, the difference of the two cumulative eigenvalue counts at any threshold lies between $-d_+$ and $d_-$, by the min-max principle for positive and negative rank perturbations. Thus the difference on any interval (open, closed, or half-open, with corresponding one-sided counts) has absolute value at most $d$. Pulling back by the Cayley transform proves the same bound for any proper arc of the two unitary spectra. Removing the added block $I_P$ costs at most $d$ further eigenvalues. In particular, writing $n_U(I)$ for the eigenphase count of a unitary $U$ in an arc $I$, with multiplicities, $$|n_Q(I)-n_{S_0}(I)|\le2d
 \label{eq:shrinking-static-count}$$ for every arc, including the whole circle where the dimension difference is exactly $d$. This has no angular endpoint slack. At an angular scale $1/N$ and $R_N=\sqrt N$, $d=O(N)$, so bounded normalized local counts for the full centered $Q$ are equivalent to bounded normalized local counts for the ordinary static exterior unitary $S_0$. No generalized delay pencil is needed for this boundedness criterion.

There is also an exact correspondence of stationary sectors. The equation $Q(x\oplus y)=x\oplus y$ forces $x=Xy$ and then $S_0y=y$, and conversely every such exterior vector gives a stationary vector of $Q$. This bijective linear correspondence proves that the two stationary kernel dimensions coincide. Their stationary eigenvalues therefore contribute the same multiplicity to each respective positive Poisson trace. The actual $41$-tower has simple Floquet spectrum, so this common centered multiplicity is $N-1$; the removed original scalar contributes one additional copy at angle zero.

Finally the nonnegative Poisson kernel at any angle is bounded by $P_\rho(0)=(1+\rho)/(1-\rho)$, and its nontrivial superlevel sets are centered arcs. Apply layer-cake integration of [\[eq:shrinking-static-count\]](#eq:shrinking-static-count){reference-type="eqref" reference="eq:shrinking-static-count"} over these superlevel sets. This gives, uniformly for $|\zeta|=1$ and $0\le\rho<1$, $$\left|\operatorname{Tr}K_Q(\rho\bar\zeta)
      -\operatorname{Tr}K_{S_0}(\rho\bar\zeta)\right|
                      \le 2d\,P_\rho(0) .
 \label{eq:shrinking-static-Abel-rank}$$ The stationary term may be subtracted identically on both sides. Restoring the removed scalar adds at most one $P_\rho(0)$. For $R_N=\sqrt N$, $d=O(N)$, and $\rho=e^{-a/N}$ with fixed $a>0$, the error is $O_a(N^2)$. Thus an $O(N^2)$ positive Abel bound for the literal full adjoint is equivalent to such a bound for the static outside unitary. This exact rank reduction is complementary to the selected occupancy cancellation and does not require a uniform norm bound on the interior resolvent. It does not estimate the actual eigenphase distribution of $S_0$ or the canonical signed limit.

# Literal logarithmic-grid transport and arbitrary-column microscopic energy redistribution

**Registry:** BGS-TRACE-1443.

# Uniform logarithmic-grid energy transport and accretive rank stability

#### Literal logarithmic-grid transport in arbitrary column energy windows. {#sec:native-literal-column-energy-transport}

The unrestricted literal chronology admits a further conclusion, separate from the arbitrary-phase short harmonic theorem. Use $U_N=\exp(iN\tau A_N)M_N$ at the original fixed $\tau$, $h=N^{-1}$, and any exact $A_N$ eigenbasis with energies $E_i$. For a sufficiently small fixed exponent $e>0$ chosen below, put $\Delta_N=N^{-e}$. For an arbitrary list of real column centers $b=(b_j)_{j=1}^N$, let $Q_{b,C}$ be the Hilbert--Schmidt orthogonal coordinate projection onto $|E_i-b_j|\leq C\Delta_N$. The list $b$ need not be independent of the desired clock window or of the chosen eigenbasis. For $b_j=E_j$ this is the equal-energy projection $Q_{C\Delta_N}$.

For each fixed $C\geq0$ and integer $L\geq1$, uniformly over all such $b$ and contractions $V$, $$\sum_{j=0}^{L-1}\|Q_{b,C}(U_N^jV)\|_{2,N}^2
          \leq\|V\|_{2,N}^2+o(1).
 \label{eq:native-literal-column-fixed-grid}$$ There is also a constant $C_*>0$ such that for every integer $T\geq1$, every $m_0\geq0$ and every contraction $V$, uniformly in the column centers, $$\frac1T\sum_{m=m_0}^{m_0+T-1}
                 \|Q_{b,C}(U_N^m V)\|_{2,N}^2
 \leq C_*\left(\frac1{\log N}+\frac1T\right)
 \label{eq:native-literal-column-growing-grid}$$ for all sufficiently large $N$. In particular the mean occupancy tends to zero on every growing clock interval, by [\[eq:native-literal-column-fixed-grid\]](#eq:native-literal-column-fixed-grid){reference-type="eqref" reference="eq:native-literal-column-fixed-grid"} and subdivision into fixed $L$-blocks followed by $L\to\infty$, even if the second bound is trivial for a very short interval. This assertion uses the fixed literal map throughout; it is not a replacement of the adversarial phase-family theorem by an assertion for all higher phase harmonics.

#### Fixed and logarithmic literal transition masses.

For each integer $d$ put $p_d(i,j)=|\langle\psi_i,U_N^d\psi_j\rangle|^2$ in the chosen exact kick basis. Its normalized total mass is one as $U_N^d$ is unitary. For fixed $d$ and continuous $f,g$ on the bounded energy range, the exact joint trace gives $$\frac1N\sum_{i,j}p_d(i,j)f(E_i)g(E_j)
   =\operatorname{tr}_N(f(A_N)U_N^d g(A_N)U_N^{-d})
   \longrightarrow \int_{\mathbb T^2}
                   f(a(z))g(a(G^d z))\,dz .$$ Here the sign of $d$ in $G^d$ may be reversed under the alternative fixed Egorov convention; all following bounds are unchanged by area invariance. For polynomials this is the fixed-symbol trace, product and fixed-time literal Egorov calculus. Uniform polynomial approximation extends it to the displayed continuous tests, and finite sums of products are dense among continuous tests on the energy square. This is therefore weak convergence of the joint-energy measure. For each fixed nonzero $d$, the real analytic function $a-a\circ G^d$ is not identically zero: otherwise its invariance at all multiples of $d$ would contradict the established exponential mixing of the literal classical area measure, since $a$ is nonconstant and has positive variance. Its zero set consequently has area zero. Taking a continuous upper cutoff of a fixed small diagonal-energy neighborhood and then shrinking that neighborhood gives, for every fixed $R>0$, $$\|Q_{2R\Delta_N}(U_N^d)\|_{2,N}^2
      =\frac1N\sum_{|E_i-E_j|\leq2R\Delta_N}p_d(i,j)
                  \longrightarrow0\qquad(d\ne0\ {\rm fixed}).
 \label{eq:native-literal-fixed-joint-mass}$$

We need a quantitative version of [\[eq:native-literal-fixed-joint-mass\]](#eq:native-literal-fixed-joint-mass){reference-type="eqref" reference="eq:native-literal-fixed-joint-mass"} on selected logarithmic dates. We use the ordinary Fourier functional calculus for scaled energy bumps established in the native kick eigenbasis transition theorem, the logarithmic sine-commutator Egorov estimates as used in TRACE-1360, and the established exponential mixing of the literal classical dynamics for fixed-order smooth norms. There are fixed positive constants $\beta,B,D_0,D_1,\lambda$ such that for $2R\Delta_N\leq\delta<1$ and $0\leq d\leq c_0\log N$, with $c_0>0$ sufficiently small, $$\|Q_{2R\Delta_N}(U_N^d)\|_{2,N}^2
 \leq C\big(\delta^\beta+\delta^{-B}e^{-\lambda d}
                          +h\delta^{-D_0}e^{D_1d}\big).
 \label{eq:native-literal-log-joint-mass}$$ We spell out the precise trace and scale estimates, since averaging over the quantum initial state is important here. It suffices throughout to treat the nontrivial range where $h\delta^{-D_0}e^{D_1d}\leq1$; otherwise the total joint mass itself is at most one.

First, $$\sup_{E\in\mathbb R}\operatorname{area}
              \{|a-E|\leq\delta\}\leq C\delta^\beta .$$ At every real point some positive-order directional derivative of $a$ is nonzero by analyticity and nonconstancy. A finite cover of the compact torus selects finitely many directional orders and fixed lower bounds on small chart neighborhoods. Apply the one-dimensional derivative sublevel estimate on slices of these charts, using the maximum selected order to choose $\beta>0$. This is uniform in $E$, since its subtraction does not modify any positive-order derivative; in particular no regular-energy restriction is needed.

Cover the bounded energy range by $O(\delta^{-1})$ centers $l\delta$. Let $\chi_l(E)=\chi((E-l\delta)/\delta)$, where $0\leq\chi\leq1$ is a fixed smooth function equal to one on $[-2,2]$ and supported in $[-3,3]$. Use sufficiently many centers at endpoints as well. If $|E-E'|\leq2R\Delta_N\leq\delta$, both energies are in a common interval on which some $\chi_l$ equals one. Thus the sharp joint energy band is majorized exactly by $\sum_l\chi_l(E)\chi_l(E')$, and its normalized transition mass is bounded by $$\sum_l\operatorname{tr}_N
                    (\chi_l(A_N)U_N^d\chi_l(A_N)U_N^{-d}).$$ Each term is nonnegative, being a trace of a product of two positive operators.

The ordinary Fourier functional calculus gives uniformly in $l$ $$\chi_l(A_N)=\operatorname{Op}_N(\chi_l(a))
                                 +O_{\rm op}(h\delta^{-4}).$$ For this bump estimate the previously established proof compares the true $e^{isA_N}$ with $\operatorname{Op}_N(e^{isa})$ by unitary Duhamel and the ordinary Weyl product residual, bounded by $Ch(1+|s|)^4$; integrate the fixed Fourier transform of $\chi$ at scale $s=t/\delta$. The center contributes only a unit scalar. After replacing both cutoffs, the logarithmic Egorov estimate for the propagated bump costs $O(h^2\delta^{-5}e^{D d})$: fixed-order symbol derivatives of the analytic literal iterates grow at most exponentially in $d$. On the polylogarithmic and small polynomial scales used below the resulting operator errors are power small and the quantized factors have bounded norm by comparison to the original positive contractions. The ordinary Weyl product error for the two symbols is bounded by $Ch$ times the product of their first absolute Fourier moments. In dimension two these are bounded by a fixed multiple of their $H^3$ norms; for the cutoffs and flowed cutoffs this gives $O(h\delta^{-6}e^{D'd})$. Finally the normalized trace of the product symbol differs from its classical integral only by aliases at nonzero $N$-multiples. Fourth derivatives and the summability of the fourth power in dimension two give $O(h^4\delta^{-4}e^{D''d})$. All signs of the exact ordinary Weyl alias convention have modulus one. Enlarging fixed exponents conservatively, the resulting per-bin comparison is $$\operatorname{tr}_N(\chi_l(A_N)U_N^d
                           \chi_l(A_N)U_N^{-d})
 =\int\chi_l(a)\chi_l(a\circ G^d)
                   +O(h\delta^{-D}e^{D_1d}),$$ with $D\geq8$ fixed. Summing the $O(\delta^{-1})$ bins is absorbed into $D_0=D+1$. The estimates use only the fixed finite symbol seminorms of the stated bumps; they make no growing-time Egorov claim beyond $c_0\log N$.

For the classical sum set $\mu_l=\int\chi_l(a)$. Bounded overlap gives $\sum_l\mu_l\leq C$, and the uniform energy sublevel estimate gives $\max_l\mu_l\leq C\delta^\beta$. Therefore $\sum_l\mu_l^2\leq C\delta^\beta$. For a fixed sufficiently high smooth order $r$, exponential mixing bounds each correlation by $$\int\chi_l(a)\chi_l(a\circ G^d)
       \leq\mu_l^2+C\delta^{-2r}e^{-\lambda d}.$$ Sum again to obtain the first two terms of [\[eq:native-literal-log-joint-mass\]](#eq:native-literal-log-joint-mass){reference-type="eqref" reference="eq:native-literal-log-joint-mass"}, with $B=2r+1$, completing its proof.

Choose a fixed $A>24/\beta$, $\delta=(\log N)^{-A}$, and $$d_0=\lceil K\log\log N\rceil,\qquad
 K>(24+AB)/\lambda .$$ Choose $c_0>0$ small enough that $c_0D_1<1/4$ and all the preceding logarithmic Egorov estimates hold. Then [\[eq:native-literal-log-joint-mass\]](#eq:native-literal-log-joint-mass){reference-type="eqref" reference="eq:native-literal-log-joint-mass"} gives, for every fixed $R$, $$\|Q_{2R\Delta_N}(U_N^d)\|_{2,N}
        \leq C_R(\log N)^{-12}
       \quad (d_0\leq d\leq c_0\log N).
 \label{eq:native-literal-sparse-joint-mass}$$ Indeed the first two positive terms are $O((\log N)^{-24})$, and the last is $O(N^{-3/4}(\log N)^{AD_0})$. This controls an aggregate joint mass of all kick energies, not individual quantum source rows. Averaging over the full source trace allows the use of classical mixing at this larger logarithmic scale.

#### Uniform unstable-leaf finite type at every fixed or growing date. {#sec:native-literal-uniform-leaf-sublevel}

For the actual map, the preceding sparse-date argument can be strengthened to all positive logarithmic dates. The key new input is a uniform classical sublevel estimate, valid for every integer $d\geq1$: $$\operatorname{area}
       \{|a(x)-a(G^d x)|\leq\delta\}
                          \leq C\delta^{\beta_0},
       \qquad 0<\delta<1 ,
 \label{eq:native-literal-uniform-leaf-sublevel}$$ with a fixed $\beta_0>0$, independent of $d$. Here it is essential that the second point is the actual iterate of the first point.

Use the actual analytic unstable-leaf coordinates $\gamma_x(t)$ of TRACE-1270, Section 1. They are uniformly analytic on a common small complex disc, with uniformly bounded fixed derivatives on inner discs and continuous dependence on $x$ with those derivatives (by the uniform graph transform, inverse-product construction and Cauchy estimates). Their normalization gives the exact local relation $$G\gamma_x(t)=\gamma_{Gx}(a_x t),
                     \qquad 5<a_x<7,$$ wherever the indicated points lie in their local charts. Write $\Lambda_d^-=\prod_{j=1}^d a_{G^{-j}x}$. Inverse iteration stays in the charts on a common small real interval, because its normalized coordinate shrinks by at least a factor five at every step. Thus there is the exact identity $$G^{-d}\gamma_x(t)=
       \gamma_{G^{-d}x}(t/\Lambda_d^-),
                         \qquad \Lambda_d^-\geq5^d .$$

Every full unstable leaf of the actual map is dense: structural conjugacy with the hyperbolic bare toral automorphism maps full unstable leaves onto full unstable leaves, since these are characterized by convergence of backward orbits and the conjugacy and its inverse are uniformly continuous. The bare full leaves are dense irrational lines. At any $x$, therefore, the analytic function $t\mapsto a(\gamma_x(t))$ has some nonzero positive-order derivative at zero. Otherwise analytic uniqueness makes it locally constant and continuation through overlapping analytic plaques makes $a$ constant on the connected full leaf; density would make $a$ constant everywhere. By continuity of each fixed derivative in $x$ and compactness, finitely many derivative orders suffice. There exist $K\geq1$ and $c_*>0$ such that at each $x$ some $1\leq j(x)\leq K$ has derivative magnitude at least $2c_*$ at zero. The uniform derivative bounds up to $K+1$ then ensure magnitude at least $c_*$ for the same chosen derivative throughout a common smaller real interval $|t|\leq r_0$. No transverse differentiability of the unstable parametrizations is assumed.

By invariance of area, prove [\[eq:native-literal-uniform-leaf-sublevel\]](#eq:native-literal-uniform-leaf-sublevel){reference-type="eqref" reference="eq:native-literal-uniform-leaf-sublevel"} with $g_d(y)=a(y)-a(G^{-d}y)$. On $y=\gamma_x(t)$ the $j$-th derivative of the second term equals $(\Lambda_d^-)^{-j}$ times the corresponding derivative of $a\circ\gamma_{G^{-d}x}$ at $t/\Lambda_d^-$. Its magnitude is therefore at most $C_j5^{-dj}$, uniformly in $x$. For all $d$ above a fixed $d_*$ and the chosen derivative $j(x)$ of the first term, the derivative of $g_d\circ\gamma_x$ has magnitude at least $c_*/2$ on $|t|\leq r_0$. The ordinary one-dimensional finite-type sublevel estimate bounds the length of $|g_d\circ\gamma_x|\leq\delta$ on this plaque by $C\delta^{1/K}$, uniformly in $x$ and $d\geq d_*$.

Pass from plaque lengths to area in a finite cover of local unstable foliation boxes. The plaques lie in the common normalized coordinate charts, with parameter length uniformly comparable to arclength by the fixed derivative and tangent bounds. The classical absolute-continuity theorem for unstable foliations of a $C^2$ Anosov diffeomorphism gives locally bounded holonomy Jacobians between transverse smooth sections with uniform transverse angle. See Brin and Stuck [@BrinStuck2002], Theorem 6.2.5 and Proposition 6.2.2 (pp. 145--150). In a small coordinate box the unstable plaques are graphs over a fixed coordinate with bounded slope. By the bounded Jacobian comparison of parallel transversals with the central one, ordinary Fubini bounds area by a fixed multiple of the integral of plaque lengths against its central transverse coordinate measure. This uses absolute continuity of the actual Anosov foliation, not absolute continuity of the topological conjugacy. Thus the finitely many boxes give the same $O(\delta^{1/K})$ area bound.

For the finite remaining dates $1\leq d<d_*$, each analytic function $a-a\circ G^d$ is nonzero by mixing, as shown above. It cannot be a nonzero constant because its invariant integral is zero. Compact finite positive-order derivative covers and the ordinary one-dimensional sublevel estimate on spatial chart slices give a positive exponent for each fixed date. Take the minimum of these finitely many exponents and $1/K$, proving [\[eq:native-literal-uniform-leaf-sublevel\]](#eq:native-literal-uniform-leaf-sublevel){reference-type="eqref" reference="eq:native-literal-uniform-leaf-sublevel"}.

#### Power-small joint mass on the entire logarithmic corridor.

Keep exactly the preceding energy-bin trace majorization, but now choose $\delta=\max(1,2R)\Delta_N$ with $e>0$ small. Besides the lower majorization of the sharp energy band, bounded overlap of the bins gives the pointwise upper bound $$\sum_l\chi_l(a(x))\chi_l(a(G^d x))
       \leq C\,{\bf1}_{|a(x)-a(G^d x)|\leq6\delta}.$$ By [\[eq:native-literal-uniform-leaf-sublevel\]](#eq:native-literal-uniform-leaf-sublevel){reference-type="eqref" reference="eq:native-literal-uniform-leaf-sublevel"} the classical sum of joint traces is $O(\delta^{\beta_0})$ uniformly in every positive $d$. The per-bin quantum errors just proved have only fixed polynomial losses in $\delta^{-1}$; their sum is $O(h\delta^{-D_0}e^{D_1d})$, valid in the same logarithmic Egorov corridor. Choose $0<e<\min(1,1/(4D_0))$ and $c_0D_1<1/4$, below the previously admitted Egorov corridor constant. For every fixed $R$ the required $2R\Delta_N\leq\delta$ holds by construction. Uniformly $1\leq d\leq c_0\log N$, the last error is $O(N^{-1/2})$ and the first is $O(N^{-e\beta_0})$. In particular there exists $\eta>0$ such that the full sharp band satisfies $$\|Q_{2R\Delta_N}(U_N^d)\|_{2,N}\leq C_R N^{-\eta}
                 \qquad(1\leq d\leq c_0\log N).
 \label{eq:native-literal-all-log-joint-mass}$$ This proof, like the sparse-date estimate, bounds the full aggregate transition mass, not each individual quantum row.

#### Rectangular filtering and consecutive-grid Bessel.

Let $B_N$ be the selfadjoint diagonal matrix with diagonal entries $b_j$ in the chosen exact energy basis. The triangular function $f(x)=(1-|x|)_+$ is as above the characteristic function of a probability $\nu$. For fixed $R>C$ define $$\mathcal F_{R,b}(X)=
      \int e^{it A_N/(R\Delta_N)}X e^{-it B_N/(R\Delta_N)}\,d\nu(t).$$ Even though $B_N$ need not be a function of the energy eigenvalue, this is still operator-norm contractive by the probability average of two separately unitary actions. Its exact coordinate multiplier is $f((E_i-b_j)/(R\Delta_N))\in[0,1]$. It is consequently a positive selfadjoint Hilbert--Schmidt contraction with range supported in $|E_i-b_j|\leq R\Delta_N$. For any filtered contractions $Y,Y'$, the product $YY'^*$ is supported in the *equal*-energy band of width $2R\Delta_N$: a nonzero summand in its $(i,i')$-entry has the same intermediate column $k$, so both output energies lie within $R\Delta_N$ of the same $b_k$. This observation is uniform in the arbitrary list of centers.

For increasing dates $d_j$, put $Y_j=\mathcal F_{R,b}(U_N^{d_j}V)$ and $Z=\sum_j U_N^{-d_j}Y_j$. Let $s=\sum_j\|Y_j\|_{2,N}^2$. For $i<j$, the conjugate cross inner product of the summands of $Z$ is $\operatorname{tr}_N(Y_j^*
U_N^{d_j-d_i}Y_i)$. By trace cyclicity and the band support of $Y_iY_j^*$, its absolute value is at most $\|Q_{2R\Delta_N}(U_N^{d_j-d_i})\|_{2,N}$, since the filter is contractive and $\|Y_iY_j^*\|_{2,N}\leq1$. As before $$\langle V,Z\rangle_{2,N}
   =\sum_j\langle U_N^{d_j}V,
            \mathcal F_{R,b}(U_N^{d_j}V)\rangle_{2,N}
   \geq s ,$$ because $f^2\leq f$. If the sum of cross bounds is $e_N$, then $$s^2\leq\|V\|_{2,N}^2(s+e_N).$$ For the fixed dates $0,\ldots,L-1$, [\[eq:native-literal-fixed-joint-mass\]](#eq:native-literal-fixed-joint-mass){reference-type="eqref" reference="eq:native-literal-fixed-joint-mass"} makes $e_N=o(1)$. On the sharp rectangular band of width $C\Delta_N$ the filter is at least $1-C/R$, so take $N\to\infty$ for fixed $R$, then $R\to\infty$. This proves [\[eq:native-literal-column-fixed-grid\]](#eq:native-literal-column-fixed-grid){reference-type="eqref" reference="eq:native-literal-column-fixed-grid"} uniformly over the independently chosen centers and all contractions.

For the quantitative estimate take the consecutive dates $d_j=j$, $0\leq j<J=1+\lfloor c_0\log N\rfloor$. All nonzero differences lie in the range of [\[eq:native-literal-all-log-joint-mass\]](#eq:native-literal-all-log-joint-mass){reference-type="eqref" reference="eq:native-literal-all-log-joint-mass"}. The sum of cross bounds is $O(J^2N^{-\eta})=o(1)$, so $s\leq\|V\|_{2,N}^2+o(1)$. The same applies to any initial segment of at most $J$ dates. Choose $R=2\max(C,1)$, giving $(1-C/R)^{-2}\leq4$. Hence the total sharp-band occupancy of $J$, or fewer, consecutive dates is bounded by a fixed constant, uniformly over any start (absorb $U_N^{m_0}$ into $V$). Partition any contiguous window of length $T$ into consecutive $J$-blocks and at most one shorter remainder. Their cumulative occupancy is bounded by $C(T/J+1)$, proving [\[eq:native-literal-column-growing-grid\]](#eq:native-literal-column-growing-grid){reference-type="eqref" reference="eq:native-literal-column-growing-grid"}. Without the unstable-leaf improvement, the sparse dates $jd_0$ and estimate [\[eq:native-literal-sparse-joint-mass\]](#eq:native-literal-sparse-joint-mass){reference-type="eqref" reference="eq:native-literal-sparse-joint-mass"} would already give $C(\log\log N/\log N+\log\log N/T)$ by subdividing into residues modulo $d_0$. All constants are independent of the choice of the centers, including choices made after the clock block is known.

#### Averaged transition matrix and enlarged compensated response.

For a consecutive clock block of length $T$ let $\overline P=T^{-1}\sum_m P(m)$ with $P(m)_{ij}=|(U_N^m)_{ij}|^2$. It is doubly stochastic. For each column $j$ take a maximizing row $i(j)$, and choose $b_j=E_{i(j)}$. The sharp column-center band contains that entry (including arbitrary energy multiplicities). Since [\[eq:native-literal-column-growing-grid\]](#eq:native-literal-column-growing-grid){reference-type="eqref" reference="eq:native-literal-column-growing-grid"} is uniform in the chosen centers, it implies $$\frac1N\sum_j\max_i\overline P_{ij}
       \leq C\left(\frac1{\log N}+\frac1T\right).
 \label{eq:native-literal-column-max-mean}$$ Both $N^{-1}\operatorname{Tr}\overline P$ and $N^{-1}\|\overline P\|_{\rm HS}^2$ are bounded by this same quantity, using the column sums one for the squared Hilbert--Schmidt norm. For $T\asymp N$ this improves the earlier TRACE-1360 rate, uniformly over the starting clock, to $O(1/\log N)$.

Finally retain exactly the compensated dephasing observable of TRACE-1360, $G_N^A(\tau,\gamma)$, and its previously established gap-composition bound, not a replacement dynamical map. For canonical weights supported in $0<m\leq bN$, that result proves $$|G_N^A(\tau,\gamma)-V_N(\tau)|
 \leq C_b\epsilon_N
       (|\gamma|+(b|\gamma|)^2 e^{b|\gamma|})$$ whenever the average over $1\leq m\leq \lfloor bN\rfloor$ satisfies $\max(N^{-1}\operatorname{Tr}\overline P,
       N^{-1}\|\overline P\|_{\rm HS}^2)
       \leq\epsilon_N$. By [\[eq:native-literal-column-max-mean\]](#eq:native-literal-column-max-mean){reference-type="eqref" reference="eq:native-literal-column-max-mean"} take $\epsilon_N=C_b/\log N$. Consequently for each fixed $c>0$ with $bc<1$, $$\sup_{|\gamma|\leq c\log\log N}
             |G_N^A(\tau,\gamma)-V_N(\tau)|
               \longrightarrow0 ,$$ since the upper bound is $O((\log\log N)^2(\log N)^{bc-1})$. More sharply, for any fixed $\varepsilon>0$ the window $$|\gamma|\leq b^{-1}\big(\log\log N
                     -(2+\varepsilon)\log\log\log N\big)$$ gives $O((\log\log N)^{-\varepsilon})+o(1)$ by the same estimate. This gives an enlarged compensated dephasing corridor for the literal dynamics, not the value of the surviving canonical unmarked statistic. It does not establish complete dephasing, positive Floquet Abel control or Floquet microscopic eigenangle bounds.

#### Accretive comparison over the entire negative real dephasing range. {#sec:native-negative-real-accretive-dephasing}

For the fixed literal map the improved mean diagonal transport also gives a nonperturbative estimate in the negative real direction: $$\left|G_N^A(\tau,\gamma)-V_N(\tau)\right|
       \leq C\min\left(\frac{|\gamma|}{\log N},1\right),
                      \qquad -N\leq\gamma\leq0 .
 \label{eq:native-negative-real-accretive-dephasing}$$ In particular a negative real corridor $|\gamma|=o(\log N)$ preserves the statistic additively to $o(1)$; the full uncompensated diagonal removal $\gamma=-N$ has a bounded additive cost. This last comparison alone does not establish a bound on the removed-diagonal dynamics or a limit for its trace.

Use the notation of the prior compensated dephasing theorem: $Q=\operatorname{Ad}U_N$ on the $N^2$-dimensional matrix Hilbert space, and $D=D_A$ the orthogonal projection onto diagonals in the chosen exact energy basis, of rank $N$. Put $\alpha=-\gamma/N\in[0,1]$ and $Q_\alpha=(I-\alpha D)Q$, which is a contraction. This is the exact compensated operator $Q+(\gamma/N)D Q$; there is no change to the literal underlying $U_N$.

Fix $a_0>0$, $r=e^{-a_0/N}$, and let $z=r e^{it}$. On the range of $D$ define $$R(z)=D(I-zQ)^{-1}D,\qquad
 T(z)=(1-\alpha)I_D+\alpha R(z).$$ Since $Q$ is unitary and $|z|<1$, $\Re(I-zQ)^{-1}\geq\tfrac12 I$. Thus $\Re T(z)\geq (1-\alpha/2)I_D
\geq\tfrac12 I_D$; in particular it is invertible. The finite-dimensional determinant lemma applied to $I-zQ_\alpha=(I-zQ)+\alpha z D Q$ gives $$\frac{\det(I-zQ_\alpha)}{\det(I-zQ)}
 =\det_D\big(I_D+\alpha zD Q(I-zQ)^{-1}D\big)
 =\det_D T(z).$$ All three determinants are nonzero on the open disk and equal one at $z=0$. Logarithmic differentiation and the convergent power-series expansion yield exactly $$\sum_{m\geq1}z^m
          \big(\operatorname{Tr}Q_\alpha^m-\operatorname{Tr}Q^m\big)
         =-\alpha\operatorname{Tr}_D(T^{-1}zR').
 \label{eq:native-negative-real-determinant-identity}$$ No positivity assumption on the traces of $Q_\alpha$ is made.

Set $$H=2\Re(I-zQ)^{-1}-I
       =(1-r^2)(I-zQ)^{-*}(I-zQ)^{-1}\geq0,
                   \qquad H_D=DHD .$$ On the rank-$N$ space write $C_D=\Re T=(1-\alpha/2)I_D+\alpha H_D/2$. Then $T=C_D^{1/2}(I_D+iS)C_D^{1/2}$ with selfadjoint $S=C_D^{-1/2}(\Im T)C_D^{-1/2}$, so $\|(I_D+iS)^{-1}\|\leq1$. Cyclic trace pairing gives $$|\operatorname{Tr}_D(T^{-1}zR')|
       \leq \|C_D^{-1/2}zR'C_D^{-1/2}\|_1 ,$$ where the norm here and below is the ordinary unnormalized trace norm.

By unitary spectral calculus, $Z_0=zQ(I-zQ)^{-2}$ has modulus $|Z_0|=rH/(1-r^2)$. Its polar factor $W$ is unitary and commutes with $H$. Consequently $$C_D^{-1/2}zR'C_D^{-1/2}
  =\frac r{1-r^2}
          (C_D^{-1/2}DW H^{1/2})
                        (H^{1/2}DC_D^{-1/2}).$$ The two factors have identical squared Hilbert--Schmidt norm $\operatorname{Tr}_D(C_D^{-1}H_D)$: for the first factor use $WHW^*=H$. Schatten Hölder and the commuting positive operators $C_D,H_D$ give, for $\alpha>0$, $$|\operatorname{Tr}_D(T^{-1}zR')|
 \leq\frac r{1-r^2}\operatorname{Tr}_D(C_D^{-1}H_D)
 \leq\frac r{1-r^2}
       \min\big(2\operatorname{Tr}_D H_D,2N/\alpha\big).
 \label{eq:native-negative-real-accretive-trace-bound}$$ The first alternative follows from $C_D\geq I_D/2$, and the second from $C_D\geq\alpha H_D/2$, using the common eigenbasis. The case $\alpha=0$ is already trivial. This accretive estimate is the reason no exponentially growing coefficient bound is needed on the negative real side.

The compressed positive Poisson trace obeys $$\operatorname{Tr}_D H_D
   =N+2\Re\sum_{m\geq1}z^m\operatorname{Tr}_D(DQ^mD)
   \leq N+2\sum_{m\geq1}r^m\operatorname{Tr}P(m),$$ because the diagonal entries of $DQ^m D$ in the diagonal kick basis are exactly $|(U_N^m)_{ii}|^2$. By [\[eq:native-literal-column-max-mean\]](#eq:native-literal-column-max-mean){reference-type="eqref" reference="eq:native-literal-column-max-mean"}, on every consecutive length-$N$ block, uniformly over its start, the normalized average of $\operatorname{Tr}P(m)$ is $O(1/\log N)$ after division by $N$. Summing such blocks with the geometric weights $e^{-a_0 k}$ therefore gives $\operatorname{Tr}_D H_D\leq C_{a_0}N^2/\log N$, including the initial $N$ term. Since $r/(1-r^2)=O_{a_0}(N)$, [\[eq:native-negative-real-determinant-identity\]](#eq:native-negative-real-determinant-identity){reference-type="eqref" reference="eq:native-negative-real-determinant-identity"} and [\[eq:native-negative-real-accretive-trace-bound\]](#eq:native-negative-real-accretive-trace-bound){reference-type="eqref" reference="eq:native-negative-real-accretive-trace-bound"} imply, uniformly in $t$, $$\frac1{N^2}\left|\sum_{m\geq1}(re^{it})^m
       (\operatorname{Tr}Q_\alpha^m-\operatorname{Tr}Q^m)
       \right|
 \leq C_{a_0}\min\left(\frac{\alpha N}{\log N},1\right).$$

To extract the exact canonical statistic, use the Fourier polynomial $$W_N(t)=\sum_{m\geq1} w(m/N)r^{-m}e^{-imt}.$$ For the canonical squared-tent weight $w(t)=16(1-4|t-3/2|)_+^2$, the compact function $g(s)=w(s)e^{a_0s}$ is continuous with first derivative of bounded variation. The sum of absolute second differences of its samples $g(m/N)$ is $O(1/N)$: write a second difference as the convolution of its finite distributional second derivative with the triangular kernel of width $2/N$, and sum the bounded overlaps of these kernels. Thus $|W_N(t)|\leq C N$ trivially and $|W_N(t)|\leq C/(N|1-e^{-it}|^2)$ by two discrete summations by parts. Splitting the normalized circular integral at $|t|=1/N$ gives a uniform $L^1$ bound. The normalized weighted trace difference is exactly the integral against $W_N$ of the previous normalized generating difference, by Fourier orthogonality (convergence is absolute since $r<1$ and both propagators are contractions). This proves [\[eq:native-negative-real-accretive-dephasing\]](#eq:native-negative-real-accretive-dephasing){reference-type="eqref" reference="eq:native-negative-real-accretive-dephasing"}.

At $\alpha=1$ the operator is $(I-D_A)\operatorname{Ad}U_N$. The $O(1)$ additive comparison means that boundedness of its canonical weighted trace in absolute value is equivalent to boundedness of the original $V_N$; divergence in modulus is likewise unchanged. It does not bound either quantity, select the limiting sign of the different-path contribution, or show that the two limits coincide.

#### Portable low-rank positive damping. {#sec:native-portable-low-rank-damping}

The bounded-cost branch of [\[eq:native-negative-real-accretive-dephasing\]](#eq:native-negative-real-accretive-dephasing){reference-type="eqref" reference="eq:native-negative-real-accretive-dephasing"} uses no property of the literal transport beyond the rank of the damping. More generally, let $Q$ be any unitary on a space of dimension $N^2$, let $B$ be any positive contraction of rank $k_N$, and put $Q_B=(I-B)Q$. For the same fixed canonical weight one has $$\left|\frac1{N^2}\sum_m w(m/N)
                 \big(\operatorname{Tr}Q_B^m-\operatorname{Tr}Q^m\big)
             \right|\leq C_w k_N/N.
 \label{eq:native-portable-low-rank-damping}$$ No commutation of $B$ with $Q$ is assumed.

Indeed, on the range of $B$ the same determinant lemma now uses $$T_B=I-B+B^{1/2}(I-zQ)^{-1}B^{1/2},
 \qquad C_B=\Re T_B=I-B/2+H_B/2,\quad
 H_B=B^{1/2}H B^{1/2}.$$ Here $C_B\geq I/2$ and $C_B\geq H_B/2$. The derivative of $T_B$ is the corresponding compression of the resolvent derivative by $B^{1/2}$. Normalize by $C_B^{-1/2}$ on both sides as before: the inverse of $C_B^{-1/2}T_BC_B^{-1/2}=I+iS_B$ has norm at most one, since $S_B$ is selfadjoint. The two Schatten factors $C_B^{-1/2}B^{1/2}WH^{1/2}$ and $H^{1/2}B^{1/2}C_B^{-1/2}$ have squared Hilbert--Schmidt norm $\operatorname{Tr}(C_B^{-1}H_B)\leq2k_N$, the last inequality following from $C_B^{-1/2}H_BC_B^{-1/2}\leq2I$. It does not require $C_B$ and $H_B$ to commute. Hence the normalized logarithmic derivative of the determinant ratio is bounded by $2k_N r/(N^2(1-r^2))=O(k_N/N)$, uniformly on $|z|=e^{-a_0/N}$. The identical uniformly bounded $L^1$ canonical Fourier kernel gives [\[eq:native-portable-low-rank-damping\]](#eq:native-portable-low-rank-damping){reference-type="eqref" reference="eq:native-portable-low-rank-damping"}. In particular removing any projection of rank $o(N)$, even fully, costs $o(1)$ in this normalized canonical weighted trace. This portable comparison is for positive damping, not arbitrary additive rank perturbations, and supplies no value of the original trace.

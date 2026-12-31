# Liouville-entropy zero-return-energy horizon for the original unmeasured map

Fix the literal odd-dimensional native $U_N$, raw modular midpoint, zero twist and $\tau=10^{-80}$. Write $p_m=\operatorname{Tr}U_N^m$, $q_m=p_m/N$, $F=\Psi$ for its actual ordinary-midpoint classical map in TRACE-113, $\phi=\log J^u_F$, $h_\ell=\int\phi\,d\ell$ for normalized smooth area, and $P_*=P_F(-\phi/2)$. Origin averaging below is only a single common uniform shift. No phase/mark/noise is introduced in the statement.

**Theorem.** For every fixed $0<c<2/h_\ell$, throughout the original odd sequence,
\[
        \sum_{1\le m\le c\log N}|q_m|^2\longrightarrow0.                    \tag{1}
\]
The improvement over the absolute orbit-majorant horizon is strict: $h_\ell/2<P_*$. For the physical positive determinant ratio $Z_N$ of the cluster-capacity companion, $0<a<b$, this implies
\[
 \liminf\sqrt{N/\log N}\,\mathbb E(1-Z_N)
 \ \ge\ 2\sqrt{2ab/(\pi h_\ell)}
 \ >\ 2\sqrt{ab/(\pi P_*)}.                                                \tag{2}
\]
In particular the critical extremizers of the previous *absolute-pressure* exponent cannot be native. This is a new logarithmic range of **unmarked** squared traces, not a power saving for every trace, not a lower bound of order one for the deficiency, and not a Heisenberg-time or sine-process theorem.

## 1. Uniform analytic marked-edge lemma on the literal map

For finitely many fixed real trigonometric polynomials $d_i$ on the ordinary physical $(q,p)$-torus, assume $0<\kappa\le d_i\le1$, $\sum d_i=1$. Let $D_{i,N}=\operatorname{Op}^{\rm ord}_N(d_i)$. A Fourier mode $e^{2\pi i(kq+lp)}$ descends to $(-1)^{kl}T_N(l,k)$, not to the naked modular midpoint. Include an extra unmarked letter $d_*=1,D_*=I$. For every length $m$, every marked/unmarked pattern $\sigma$, in cyclic chronological order,
\[
 |\operatorname{Tr}[(D_{\sigma_m}U)\cdots(D_{\sigma_1}U)]|
 \le C e^{m\epsilon_N}\!\sum_{x\in{\rm Fix}F^m}\!
 e^{-S_m\phi(x)/2}\prod_{j=1}^m d_{\sigma_j}(F^jx),\qquad \epsilon_N\to0.  \tag{3}
\]
Constants can depend on the *fixed* alphabet, not its word/length. The relative decorating product is essential before any sum over letters. The lifted sectors, periodic points and action phases are those of the original unmarked map; no stationary point is moved.

Here are the additional steps beyond the uniform unmarked TRACE-113. Use its exact one-edge kernel $C_h B_h(Q,q)e^{iS(Q,q)/h}$, $P=S_Q$, $h=(2\pi N)^{-1}$, with bounded strip derivatives of $B_h$, $S=S_0+$ bounded analytic perturbation and $S_0=-(3Q^2-2Qq+3q^2)/8$. Left composition with $D_i$ leaves this oscillatory phase and changes its amplitude **exactly** to
\[
 B_{h,i}(Q,q)=\sum_{k,l}(d_i)_{kl} e^{2\pi i k(Q+\pi hl)}
 e^{i[S(Q+2\pi hl,q)-S(Q,q)]/h}\,B_h(Q+2\pi hl,q).                       \tag{4}
\]
The real displacement preserves horizontal strips. The imaginary part of $[S(Q+2\pi hl,q)-S(Q,q)]/h$ is bounded on a smaller strip independently of $h$ and the real center: for the quadratic part its imaginary part is a fixed linear combination of the bounded imaginary coordinates, and for the rest use the strip derivative bound. All required derivatives are bounded there, for the fixed finite modes. Taylor's integral formula, the Cauchy estimates and the convergence $B_h\to B_0$ give the uniform limit $B_0(Q,q)d_i(Q,S_Q(Q,q))$ on a smaller strip, with the finitely many required derivatives. Boundedness rather than convergence of the unbounded real linear part of $S_Q$ itself is required only inside its exponential. Formula (4) has the original deck law: integer deck translates change $S_Q$ by an integer, and the changed increment of the phase difference contributes $e^{2\pi i l c}=1$ for an integer $c$. The exact comb coherent-sector/Fresnel identity extends to a different $D_i$ at each date termwise: at fixed $m,N$ each original kick expands in an absolutely summable Weyl series, each extra $D_i$ has a finite Weyl series, and the product reduces to a summable family of translated metaplectics with the same linear part. The lattice Gaussian and regularized Fresnel bounds in the TRACE-113 odd-sector source are uniform in the translations. Thus neither a growing-time Egorov estimate nor a semiclassical interchange of an infinite word sum is used.

In the original centered contour kernel (4.1) of the Gaussian source, replace $B_h$ by $B_{h,i}$ and divide the whole edge by the **real** $d_i(Fx)\ge\kappa$. Uniformly for $x$ and these finitely many letters the resulting edge $K'_{h,i}(x)$ tends in trace norm to the same $K_0(x)$ as the original unmarked edge. Indeed the limit of the inserted factor at the centered real point cancels its divisor. The short straight contour has the same Gaussian majorant, the saturated tails have the same linear exponential majorant, and the trace-ideal bound $\|K\|_1\le(\pi^2/24)\|(1-\partial_{y'}^2+y'^2)(1-\partial_y^2+y^2)k\|_2$ applies with the uniform derivatives just proved. The constants may be large for small $\kappa$ but the alphabet is fixed before $N\to\infty$.

Apply the two graph transforms of TRACE-113 to the invertible base $F\times\mathrm{shift}$ on the torus times the two-sided full shift of these finitely many letters. Their estimates use just the uniform trace-norm neighborhood of the reference Gaussian and are unchanged (in particular the rank-one complement has operator norm $<.174$ and trace norm $<.209$). At $h=0$ the cocycle and invariant graphs are independent of all letters. Uniform graph-transform stability gives $|\log|\gamma'_{h,i}|-\log\gamma_0(x)|\le\epsilon_N$ for every bi-infinite itinerary, with the same $\epsilon_N\to0$. Extend each cyclic pattern periodically to this base. Exact annihilation of the mixed products leaves a scalar product plus a residual bounded by $.209(.174)^{m-1}$; since $\gamma_0(x)>1-.0002$, the residual is also bounded by an absolute constant times $\prod_j\gamma_0(F^jx)$. Multiply back the positive divisors **for this same word**. The unchanged unmarked identity $\lambda^{-m/2}\prod_{j<m}\gamma_0(F^jx)=e^{-S_m\phi(x)/2}$ proves (3), including all imprimitive orbits. This proof never compares a full quantum word to a product of its principal symbols in operator norm for growing $m$.

## 2. Positive quantization and full-score quantum averaging

For any given $\eta>0$ choose a finite positive trigonometric alphabet as above and bounded real scores $c_i$ for which, uniformly on the torus,
\[
 |\bar a(x)-\phi(x)|\le\eta,\quad \bar a=\sum_i c_i d_i,
 \qquad \sum_i d_i(x)e^{-c_i/2}\le e^{\eta-\phi(x)/2}.                       \tag{5}
\]
For example take a finite continuous partition subordinate to small oscillation of $\phi$, scores its representative values, convolve all weights with the same product Fejér approximate identity and add a common arbitrarily small convex admixture of the uniform alphabet. This preserves $\sum d_i=1$, yields finite Fourier support and positive uniform floors, and approximates both continuous quantities in (5) with arbitrarily small error. Real Weyl quantization gives self-adjoint $D_i$ and exactly $\sum D_i=I$. These are positive for all sufficiently large $N$: approximate $s_i=\sqrt{d_i-\kappa/2}$ by finite real Fourier polynomials in the absolutely summable Fourier norm (the square root is real analytic with a smaller strip). Then $D_i-\kappa I/2$ differs from $\operatorname{Op}(s_{i,R})^*\operatorname{Op}(s_{i,R})$ by as little as desired, first choosing the fixed Fourier cutoff large and then using the finite Weyl product phase $1+O_R(1/N)$. Consequently $D_i\ge0$, with no random measurement being enacted.

Let $u=\int\bar a\,d\ell$. Fix a smooth $0\le\chi\le1$ with compact support in $[u-\eta,u+\eta]$, $\chi(u)=1$. For $L\to\infty$ define the **single operator**
\[
 C_{L,N}=\sum_{\sigma\in I^L}\chi\left(L^{-1}\sum_{j=1}^L c_{\sigma_j}\right)
 (D_{\sigma_L}U)\cdots(D_{\sigma_1}U).
\]
Then for any $L=L_N\to\infty$,
\[
                 \|C_{L,N}-U^L\|_{2,N}=o(1),                                  \tag{6}
\]
where $\|B\|_{2,N}^2=N^{-1}\operatorname{Tr}(B^*B)$. To see this take Fourier inversion in the score. For fixed real $t$, $G=\sum_i e^{itc_i/L}D_i$ has norm at most one: it compresses the diagonal phase operator by the isometry $v\mapsto(D_i^{1/2}v)_i$. Also $G=I+itA/L+O_t(L^{-2})$ in operator norm, $A=\sum_i c_iD_i$. In the interaction picture $U^{-L}(GU)^L$ is an ordered product of $U^{-j}GU^j$, $1\le j\le L$. Split into blocks of fixed $R$. Each block differs from the corresponding scalar $e^{it uR/L}I$ in normalized Hilbert--Schmidt norm by at most
\[
 \frac{|t|R}{L}\left\|R^{-1}\sum_{j=1}^R U^{-j}AU^j-uI\right\|_{2,N}
     +O_t(R^2/L^2),
\]
by expansion through degree one, using unitary invariance for a translated block. For fixed $t,R$ even the crude absolute exponential-series remainder suffices; the final incomplete block contributes $O_t(R/L)$. All unexpanded full blocks and all intermediate replacement scalar blocks are contractions, so telescoping and $L\to\infty$ yield a limsup at most $|t|$ times the limsup of the displayed norm. For fixed $R$, finite-date Egorov for the actual Hamiltonian kick and metaplectic, and torus Fourier trace isometry, identify its limit with $\|R^{-1}\sum_{j=1}^R\bar a\circ F^j-u\|_{L^2(\ell)}$. Concretely, the finite-date Egorov follows from the torus Weyl commutator (Taylor expansion of its sine divided by $h$, summable derivatives for a smooth transported symbol), Duhamel for the fixed Hamiltonian time, and exact metaplectic covariance; smooth Fourier truncation removes any aliasing in the trace norm identity. Smooth area is ergodic for the transitive smooth volume-preserving Anosov map (also the unique equilibrium of $-\phi$). The mean ergodic theorem sends this last norm to zero as $R\to\infty$. Integrate the resulting HS convergence against $\widehat\chi(t)$ by dominated convergence ($\widehat\chi\in L^1$). The limit scalar is $\chi(u)=1$, proving (6). In particular no growing Fourier cutoff or symbol derivatives are needed at any date.

## 3. Tilt the absolute orbit weight to geometric pressure zero

For $L\le m$ expand $\operatorname{Tr}(U^{m-L}C_{L,N})$ and apply (3). On the support of $\chi$, $\sum c_{\sigma_j}\le(u+\eta)L$. Consequently the entire decorated sum over letters at a given orbit is bounded by
\[
 e^{(u+\eta)L/2}\prod_{j=1}^L\sum_i d_i(F^j x)e^{-c_i/2}
 \le \exp\big[(u/2+3\eta/2)L-\tfrac12\sum_{j=1}^L\phi(F^jx)\big].
\]
The original half-density contributes a full cyclic $e^{-S_m\phi/2}$, so for $m-L\le\nu m$ the product is at most
\[
 \exp[(h_\ell/2+2\eta+\nu\|\phi\|_\infty/2)m]e^{-S_m\phi(x)}                \tag{7}
\]
assuming $\eta$ small so $u+3\eta>0$; the periodic product is independent of cyclic choice of first index. Distinct periodic points at time $m$ are separated at a fixed expansivity scale, so $P_F(-\phi)=0$ yields $\sum_{x\in{\rm Fix}F^m}e^{-S_m\phi(x)}\le C_\eta e^{\eta m}$ by the separated-set definition of pressure. These are precisely the checked geometric equilibrium facts of TRACE-113. Together (3) and (7) now give one uniform upper bound $C_\eta\exp[(h_\ell/2+3\eta+\nu\|\phi\|_\infty/2+\epsilon_N)m]$ for the physical marked trace on this whole band.

Finally use the unmarked TRACE-113 bound $|p_d|\le C\beta^d$ for some fixed $\beta>1$. Choose $b>0$ small enough that the sum of $|q_d|$ for $1\le d\le b\log N$ is $o(1)$. In the matrix Hilbert space with normalized trace inner product, for any interval of consecutive powers of length at most $b\log N$ the Gram matrix of $U^j$ has diagonal $1$ and absolute off-diagonal row sum $o(1)$. Its upper eigenvalue is $1+o(1)$. Therefore, on every such interval,
\[
 \sum_m |N^{-1}\operatorname{Tr}[U^{m-L}(U^L-C_{L,N})]|^2
       \le(1+o(1))\,\|U^L-C_{L,N}\|_{2,N}^2=o(1).                            \tag{8}
\]
The Gram matrix uses only differences, so the estimate applies also to the adjoint powers paired with the indicated trace and does not depend on the position of the interval. This is a joint Bessel bound, not a termwise $o(1)$ multiplied by $\log N$.

Fix $c<2/h_\ell$. The initial segment up to $b\log N$ is already negligible. Choose $\eta,\nu>0$ so $c(h_\ell/2+3\eta+\nu\|\phi\|_\infty/2)<1$. Cover the remaining interval up to $c\log N$ with a bounded number, independent of $N$, of consecutive subintervals $[L,L']$ of width at most $b\log N$ and $L'-L\le\nu L$ (shrinking a fixed proportional mesh and taking integer parts suffices). Use the same $C_{L,N}$ throughout each subinterval. By (7) the marked trace divided by $N$ is $O(N^{-\delta})$ for all of its clocks and some fixed $\delta>0$; by (8) the normalized unmarked-minus-marked traces have squared sum $o(1)$. Adding over the bounded mesh proves (1).

## 4. Strictness and the positive-ratio consequence

Area satisfies $h_\ell=h_\ell(F)=\int\phi\,d\ell$ by the geometric variational equality, hence $P_*\ge h_\ell/2$. If equality held, area would also be the equilibrium of $-\phi/2$. The Gibbs inequalities for the **same** smooth area for both potentials, on every periodic orbit of period $d$ repeated $r$ times, imply $\tfrac12 S_d\phi=dP_*$: compare their Bowen masses and take logarithms divided by $r$. All periodic averages of $\phi$ would therefore be the constant $2P_*$. In particular the actual fixed point multiplier gives $2P_*=\log\Lambda_0>\log\lambda$ (TRACE-113), whereas convexity using $P(0)=\log\lambda$ and $P(-\phi)=0$ gives $2P_*\le\log\lambda$. This contradiction proves strictness. Independently numerical rounding of $10^{-80}$ would not certify this strict gap.

Write $H=\lfloor c\log N\rfloor$, $M=N/H$, $L_0=M^{3/4}$. The usual nonnegative Fejér kernel $F_H$ on the unfolded circle is $H(1+o(1))$ on $|t|\le2L_0$. Fourier summation and (1) imply for the *mean over labels* of their neighbor populations at this distance
\[
 \bar B=\frac1N\#\{(j,k):|y_j-y_k|_{\rm circ}\le2L_0\}\le(1+o(1))M.         \tag{9}
\]
Indeed $N^{-2}\sum_{j,k}F_H(y_j-y_k)=1+2\sum_{m<H}(1-m/H)|q_m|^2=1+o(1)$. No pointwise maximum of populations is claimed. The positive-capacity companion's Palm/Jensen inequality gives
\[
 \mathbb E(1-Z_N)\ge\frac1{\bar B}\int_{-L_0}^{L_0}(1-e^{-\bar B Q_N(t)})\,dt,
\]
where $Q_N$ is its exact physical radial kernel. For clarity, at any common origin take the $k$ participating labels within $L_0$ and use concavity of $s\mapsto1-e^{-s}$ to lower-bound by $\sum_j(1-e^{-kQ_j})/k$. For each contributing $j$, the local $k$ is at most that label's $B_j$-population in radius $2L_0$; $v\mapsto(1-e^{-vQ})/v=\int_0^Qe^{-vs}ds$ is decreasing convex. Integrate first in the origin, then take Jensen over $j$. Replacing $\bar B$ by $(1+o(1))M$ weakens the bound. On $t=\sqrt M s$, $M Q_N(\sqrt M s)\to ab/(\pi^2s^2)$ at $s\ne0$, and $L_0/\sqrt M\to\infty$. Fatou's lemma and $\int_\mathbb R(1-e^{-ab/(\pi^2s^2)})ds=2\sqrt{ab/\pi}$ yield $\liminf\sqrt{N/\log N}\,\mathbb E(1-Z_N)\ge2\sqrt{abc/\pi}$. Let $c\uparrow2/h_\ell$. The same Palm calculation applies to $1/2<\gamma\le1$ by the positive binomial representation of $(1-e^{-s})^\gamma$ from the companion; the constant becomes $C_\gamma(a,b)\sqrt{2/h_\ell}$.

## Sources and scope

Repository inputs: TRACE-113 `fixed_kick_uniform_trace_bound.md`, its cited `odd_trace_and_algebraic_rigidity.md` sections 2--8, `exact_amplitude.md` (1) and the uniform strip amplitude, `gaussian_cocycle_and_modulus.md` (4.1)--(4.7) and two graph transforms, and `native_positive_pin_cluster_capacity_and_sharp_escape.md`. For the classical Gibbs/pressure input see the verified constant-roof specialization of Bowen--Ruelle, *The ergodic theory of Axiom A flows*, Invent. Math. 29 (1975), 181--202, [primary source](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B42%5D.pdf). Its pressure zero is used only as an upper bound on the positive periodic sum. The ergodic HS block device uses fixed-date semiclassical correspondence, not high-order quantum ergodicity or an appeal to Haar eigenfunctions. All algebras and filters in the proof are applied to the original finite $U_N$ and disappear in (1). Neither the endpoint $c=2/h_\ell$ nor a uniform rate of $o(1)$ is asserted. An exactly linear hyperbolic cat has $P_*=h_\ell/2$ instead; strict improvement is not a map-independent assertion.

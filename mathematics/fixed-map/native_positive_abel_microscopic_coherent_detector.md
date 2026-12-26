# Exact positive Abel reduction to the physical microscopic coherent detector

**Registry:** BGS-TRACE-1445.

# Reduction of the total positive Abel trace to diagonal detectors {#sec:positive-abel-microscopic-detector}

The total positive Abel trace admits a direct reduction to a physical diagonal detector. In particular, a fixed hard diagonal hole alone suffices; no additional detector of relative expansion rates is needed for this *positive* reduction. An exact coherent-state twirl gives a narrower microscopic chord detector whose required upper bound is of order $N$.

Let $Q_N=U_N\otimes\overline{U_N}$, acting on the doubled space, and let $$K_\rho=\sum_{m\in\mathbb Z}\rho^{|m|}Q_N^m,\qquad
 S_\rho=\operatorname{Tr}K_\rho,\qquad 0\le\rho<1 .
 \label{eq:abel-detector-definition}$$ The trace $\operatorname{Tr}$ is unnormalized on the doubled dimension $N^2$. This is the positive Poisson operator of the actual unitary $Q_N$. In any orthonormal eigenbasis $\phi_a$ of $U_N$, with eigenphases $\theta_a$, its product eigenbasis $\phi_a\otimes\overline{\phi_b}$ has eigenvalues $$w_{ab}=P_\rho(\theta_a-\theta_b),\qquad
 P_\rho(t)=\frac{1-\rho^2}{|1-\rho e^{it}|^2}.$$ In particular $$S_\rho=\sum_{a,b}w_{ab}
       =\sum_{m\in\mathbb Z}\rho^{|m|}
                                  |\operatorname{Tr}U_N^m|^2.
 \label{eq:abel-detector-full-trace}$$ Repeated eigenphases cause no difficulty: the matrix $w=(w_{ab})$ is a positive semidefinite real symmetric kernel on the eigenvalue labels, since the Fourier coefficients of $P_\rho$ are the nonnegative numbers $\rho^{|m|}$. In particular all its entries are positive.

## A fixed hard physical diagonal hole

Fix a sufficiently small physical radius $r>0$ and let $B_{r,N}$ be the genuine hard chord projector onto differences within that radius, using the physical reflection of the second leg. Choose a finite smooth nonnegative partition of unity $f_i$, $1\le i\le M$, on the physical torus, with every support of diameter strictly smaller than $r$, with a uniform strict buffer. One may take $M\le C r^{-2}$ for small fixed $r$ by an ordinary square partition. Put $A_i=\operatorname{AW}_N(f_i)$ and $$p_{ai}=\langle\phi_a,A_i\phi_a\rangle .$$ Exact positivity and unitality of the coherent quantization give $p_{ai}\ge0$ and $\sum_i p_{ai}=1$ for every $a$. Writing $p_i=(p_{ai})_a$, the doubled product effect therefore satisfies $$\operatorname{Tr}\!\left(K_\rho\sum_i A_i\otimes\overline{A_i}\right)
                              =\sum_i p_i^{\mathsf T}w p_i .$$ The positive semidefinite Cauchy--Schwarz inequality gives $$p_i^{\mathsf T}w p_i
          \ge\frac{(p_i^{\mathsf T}w\mathbf1)^2}{S_\rho}.$$ Since $\sum_i p_i=\mathbf1$, another Cauchy--Schwarz inequality yields the exact, uniform bound $$\operatorname{Tr}\!\left(K_\rho\sum_i A_i\otimes\overline{A_i}\right)
                                  \ge S_\rho/M .
 \label{eq:abel-detector-PSD-partition}$$

The sum of these product effects is exactly the doubled anti-Wick quantization of $a(x,y)=\sum_i f_i(x)f_i(y)$, with the stipulated second reflection. The symbol satisfies $0\le a\le1$, and vanishes when the physical difference is outside a fixed radius strictly smaller than $r$. Choose a smooth difference cutoff $p(x-y)$, with $0\le p\le1$, equal to one on the union of the possible differences of matching support cells and supported strictly inside $r$. Then $a\le p$. By positivity of anti-Wick quantization, $\sum_i A_i\otimes\overline{A_i}\le\operatorname{AW}_{N,2}(p)$. The ordinary difference-character identity gives an exact Weyl multiplier $M_{p,N}$ diagonal in the normalized doubled Weyl basis and satisfying $0\le M_{p,N}\le B_{r,N}$. In fact $W_\ell\otimes\overline{W_\ell}$ acts by Weyl conjugation on $\operatorname{vec}(W_k)/\sqrt N$, with full character $\exp(\pm2\pi i\Omega(\ell,k)/N)$; the physical reflection and the consistent signed symplectic relabeling give the difference grid for this multiplier. There is no change to a physical sum coordinate. The fixed-symbol Weyl--anti-Wick comparison gives $\|\operatorname{AW}_{N,2}(p)-M_{p,N}\|=o(1)$. Since $K_\rho\ge0$, [\[eq:abel-detector-PSD-partition\]](#eq:abel-detector-PSD-partition){reference-type="eqref" reference="eq:abel-detector-PSD-partition"} now implies $$\operatorname{Tr}(B_{r,N}K_\rho)
                         \ge(1/M-o(1))S_\rho .
 \label{eq:abel-detector-fixed-hole}$$ The error is independent of $\rho$. The opposite inequality $\operatorname{Tr}(B_{r,N}K_\rho)\le S_\rho$ holds by $0\le B_{r,N}\le I$. For each fixed $r$, full positive Planck Abel control $S_\rho=O(N^2)$ is therefore equivalent to $\operatorname{Tr}(B_{r,N}K_\rho)=O(N^2)$ at the same radial scale. This is a statement about the actual full positive spectral weights and their product eigenbasis; it is not a uniform lower estimate on the hole mass of each arbitrary near-vector.

## Exact coherent twirl and a microscopic detector

Take the actual normalized fixed-covariance torus Gaussian coherent frame $\psi_x$ on the $N^2$-point physical mesh, with $\sum_x|\psi_x\rangle\langle\psi_x|=NI$. Its Weyl translation covariance is $\psi_x=W_{\ell(x)}\psi_0$ up to a unit phase, for the fixed consistent physical relabeling $\ell(x)$. Define the positive doubled operator $$B_{\mathrm{coh},N}
      =\sum_x|\psi_x\otimes\overline{\psi_x}\rangle
             \langle\psi_x\otimes\overline{\psi_x}|.
 \label{eq:abel-detector-coherent-effect}$$ Its trace is exactly $N^2$. For every signed integer $m$, the exact frame identity and ordinary Cauchy--Schwarz on the $N^2$ centers give $$\begin{aligned}
 \operatorname{Tr}(B_{\mathrm{coh},N}Q_N^m)
   &=\sum_x|\langle\psi_x,U_N^m\psi_x\rangle|^2
     \nonumber\\
   &\ge|\operatorname{Tr}U_N^m|^2 .
 \label{eq:abel-detector-per-clock-Cauchy}
\end{aligned}$$ Indeed $\operatorname{Tr}U_N^m=N^{-1}\sum_x
\langle\psi_x,U_N^m\psi_x\rangle$. Multiplication by the nonnegative Abel coefficients and summation gives $S_\rho\le\operatorname{Tr}(B_{\mathrm{coh},N}K_\rho)$.

In the orthonormal doubled Weyl basis $w_k=\operatorname{vec}(W_k)/\sqrt N$, define $$g_k=|\langle\psi_0,W_k\psi_0\rangle|^2.$$ The exact finite Weyl twirl diagonalizes [\[eq:abel-detector-coherent-effect\]](#eq:abel-detector-coherent-effect){reference-type="eqref" reference="eq:abel-detector-coherent-effect"}: $$B_{\mathrm{coh},N}=N G_N,\qquad
                   G_N=\sum_k g_k|w_k\rangle\langle w_k|.
 \label{eq:abel-detector-Weyl-twirl}$$ For completeness the coefficient of $\psi_x\otimes\overline{\psi_x}$ in $w_k$ is $N^{-1/2}\langle\psi_x,W_k^*\psi_x\rangle$. Relative to $x=0$, Weyl covariance multiplies it by the corresponding character of the mesh. Summing the product coefficients for two labels $k,l$ over all $N^2$ centers gives $N^2$ times their Kronecker delta by finite character orthogonality. The factor $N^{-1}$ from the two coefficient normalizations yields precisely [\[eq:abel-detector-Weyl-twirl\]](#eq:abel-detector-Weyl-twirl){reference-type="eqref" reference="eq:abel-detector-Weyl-twirl"}. Also $\sum_k g_k=N$ by Weyl Parseval for a unit rank-one projection, verifying $\operatorname{Tr}B_{\mathrm{coh},N}=N^2$. We have $0\le G_N\le I$ and $g_0=1$. Thus the exact microscopic weighted reduction is $$S_\rho/N\le\operatorname{Tr}(G_N K_\rho).
 \label{eq:abel-detector-Gaussian-reduction}$$

For centered Weyl residues $k$, the previously established fixed adapted Gaussian periodization, or equivalently the fixed coherent Gaussian overlap tail and exact translation covariance, yields $$g_k\le C e^{-c_0|k|^2/N}+C e^{-c_0 N}$$ for fixed positive constants. Given any fixed $A>1$, choose a fixed $C_A$ sufficiently large that $g_k\le C N^{-A}$ outside the centered radius $C_A\sqrt{N\log N}$. Let $B_{\mathrm{micro},N}$ be the genuine hard chord projection on the labels of that radius, corresponding to physical difference radius $O(\sqrt{\log N/N})$. Then $G_N\le B_{\mathrm{micro},N}+C N^{-A}I$. Applying positivity of $K_\rho$ and [\[eq:abel-detector-Gaussian-reduction\]](#eq:abel-detector-Gaussian-reduction){reference-type="eqref" reference="eq:abel-detector-Gaussian-reduction"} gives $$S_\rho\le\frac{N}{1-CN^{1-A}}\,
                     \operatorname{Tr}(B_{\mathrm{micro},N} K_\rho)
 \label{eq:abel-detector-micro-hard-reduction}$$ for all sufficiently large $N$. This tail argument retains the complete positive trace $S_\rho$ and does not introduce a radial norm error multiplied by a separate dimension factor. The estimate is uniform in $0\le\rho<1$. The hard detector has rank $O(N\log N)$.

In the Planck regime $\rho=e^{-c/N}$, fixed $c>0$, an $O(N)$ upper bound on the actual *unmonitored* positive Poisson detector $\operatorname{Tr}(G_NK_\rho)$, or on the larger hard detector in [\[eq:abel-detector-micro-hard-reduction\]](#eq:abel-detector-micro-hard-reduction){reference-type="eqref" reference="eq:abel-detector-micro-hard-reduction"}, would prove $S_\rho=O(N^2)$. A bound for a monitored survival compression or only at short logarithmic times does not imply this required detector bound.

## Scalar subtraction and sharp order of the remaining target

The normalized scalar vector $w_0=\operatorname{vec}(I)/\sqrt N$ is fixed by $Q_N$, and $g_0=1$. Its contribution to the detector is exactly $P_\rho(0)$. In the full trace, the diagonal phase pairs $a=b$ contribute $N P_\rho(0)$, regardless of degeneracy. Any further equal-phase pairs must remain in the off-diagonal label sum. Subtracting the compulsory diagonal contribution from [\[eq:abel-detector-Gaussian-reduction\]](#eq:abel-detector-Gaussian-reduction){reference-type="eqref" reference="eq:abel-detector-Gaussian-reduction"} gives $$\frac1N\sum_{a\ne b}P_\rho(\theta_a-\theta_b)
        \le\operatorname{Tr}\big((G_N-|w_0\rangle\langle w_0|)K_\rho\big).
 \label{eq:abel-detector-scalar-subtraction}$$ The operator in parentheses is positive, and the estimate is exact even in degenerate eigenspaces.

At $\rho=e^{-c/N}$, $P_\rho(0)$ is comparable to $N$. The remaining detector is required to be $O(N)$, not $o(N)$. Indeed order the eigenphases cyclically, including multiplicity. At least $N/2$ of the cyclic adjacent gaps have length at most $4\pi/N$, because their sum is $2\pi$. Each corresponding ordered distinct-index pair contributes $P_\rho(t)\ge c_c N$ to the off-diagonal sum for all sufficiently large $N$, with a constant depending only on $c$. Thus the left side of [\[eq:abel-detector-scalar-subtraction\]](#eq:abel-detector-scalar-subtraction){reference-type="eqref" reference="eq:abel-detector-scalar-subtraction"} is at least $c'_c N$. In particular the traceless microscopic detector necessarily has at least order $N$, and the proposed sufficient $O(N)$ upper bound is of sharp order.

The reductions in this section do not rely on classical rate-separated geometry or on ruling out invariant hard-trapped joinings. They use the actual positive Poisson kernel, exact frame and Weyl covariance, and ordinary finite-dimensional positivity. They do not bound the microscopic detector from above, do not settle a signed Heisenberg-window correction, and do not evaluate the canonical noiseless BGS statistic.

## An exact comparison showing the limitation of logarithmic energy transport {#subsec:log-energy-transport-detector-obstruction}

The following deliberately nonnative comparison isolates what a logarithmic kick-energy occupancy estimate can and cannot imply. Its generator energies may even be the exact ordered energies of the literal $A_N$; its propagator, however, is not the physical Hamiltonian kick composed with the bare cat.

For sufficiently large $N=41^n$, choose $$L=41^{\lceil\log_{41}(\log N)\rceil},\qquad M=N/L.$$ Then $L\asymp\log N$ and $M$ is an integer. Index the ordered generator basis by pairs $(r,k)$, $0\leq r<M$, $0\leq k<L$, using index $r+kM$. Denote this basis by $e_{r,k}$. For the comparison define the exact unitary $$U^{\rm cmp}e_{r,k}=e^{2\pi ir/N}e_{r,k+1\bmod L}.$$ Its $M$ cyclic blocks have the complete, simple uniform spectrum $\{e^{2\pi i j/N}:0\leq j<N\}$. In particular the normalized scalar traces vanish unless $N$ divides the clock. Hence its canonical statistic is exactly zero, since no positive multiple of $N$ belongs to the support of the prescribed band weight. This is not the random-matrix value, nor a claim about the original map.

Fix a sufficiently small $e>0$ and $\Delta=N^{-e}$. Each energy interval of radius $C\Delta$, for fixed $C$, meets at most one basis index in each residue $r$, for sufficiently large $N$. Indeed this is immediate for equally spaced energies $E_{r,k}=r/N+k/L$. It also holds if the energies are those of the actual ordered $A_N$: the uniform analytic energy sublevel estimate and the smooth functional calculus give $$N^{-1}\sup_b\#\{i:|E_i-b|\leq C\Delta\}
 \leq C'\Delta^\beta+O(N^{-1}\Delta^{-D})=o(1/\log N)$$ for fixed $\beta>0,D<\infty$ and sufficiently small $e$. Such an interval therefore contains fewer than $M$ consecutive ordered indices (multiplicities included), and cannot contain two indices differing by $M$.

Consequently the exact equal-energy sharp band of $(U^{\rm cmp})^d$ of width $C\Delta$ vanishes for every integer $1\leq d<L$. More generally let $b_j$ be arbitrary common column centers, and write $Q_{b,C\Delta}$ for the entry projection onto $|E_i-b_j|\leq C\Delta$. For every matrix $V$, any block of $L$ consecutive clocks circulates each of its rows through all $L$ positions in its residue block exactly once, with unimodular phases. Since the window of a fixed column meets at most one row in each residue, $$\sum_{m=m_0}^{m_0+L-1}
       \|Q_{b,C\Delta}((U^{\rm cmp})^m V)\|_{2,N}^2
 \leq \|V\|_{2,N}^2$$ for every start $m_0$. Thus the full logarithmic Bessel energy-occupancy estimate holds exactly over every such block in this comparison, not merely asymptotically.

Let $D$ be the diagonal matrix-space projection in this generator basis and $Q=\operatorname{Ad}U^{\rm cmp}$. The transition matrix $P(m)_{ij}=|(U^{\rm cmp})^m_{ij}|^2$ is a permutation matrix and $\operatorname{Tr} P(m)=N\mathbf1_{L\mid m}$. At any fixed $a>0$, set $s=e^{-a/N}$. The exact compressed Poisson trace at zero phase is therefore $$\operatorname{Tr}(D\mathcal P_s(Q))
   =N+2N\sum_{j\geq1}s^{jL}
   =N+\frac{2N}{e^{aL/N}-1}
   \sim\frac{2N^2}{aL}.$$ Removing the scalar direction subtracts only $(1+s)/(1-s)=O(N)$. Thus even an exact logarithmic block occupancy bound, all short energy-band returns vanishing, and a simple uniform Floquet spectrum are compatible with a detector of order $N^2/\log N$, not $O(N)$.

The same mechanism appears in the stationary sector: each comparison Floquet eigenvector is flat on its $L$ generator coordinates, so the total fourth-moment overlap sum between the two eigenbases is $N/L$. For any actual or comparison propagator the stationary contribution to the centered detector at zero phase obeys $$\operatorname{Tr}(D_0\mathcal P_s(Q))
 \geq \frac{1+s}{1-s}
       \left(\sum_{i,\alpha}
              |\langle\psi_i^A,\phi_\alpha^U\rangle|^4-1\right).$$ Here $D_0$ is the centered generator-diagonal projection; the displayed contribution is from the diagonal Floquet projectors alone, which are stationary even if there are additional degeneracies. In particular an $O(N)$ centered Planck detector requires a bounded total fourth-moment sum, before estimating the distinct near-resonant Floquet contributions.

This comparison supplies a limitation of the abstract logarithmic transport criterion. It does not obey the literal Floquet construction, does not purport to match its dynamical semiclassical relations, and does not disprove a sharper detector bound for the native map. A sharp detector estimate is a sufficient route to a scalar Abel upper bound; the comparison shows that it is not necessary for bounded canonical energy.

#### Distinct detector scopes in the two nonnative comparisons.

The cyclic-block comparison above concerns the *generator-diagonal* detector $D_A$, not the physical Gaussian $G_N$. The latter also has an elementary, separate obstruction to necessity. Namely take the deliberately nonnative unitary $U^{\rm grid}e_x=e^{2\pi i x/N}e_x$ in the physical position basis, and $Q^{\rm grid}=\operatorname{Ad}U^{\rm grid}$. The trace of $(U^{\rm grid})^m$ is $N$ at multiples of $N$ and zero at every other integer clock. Thus at $r=e^{-a/N}$, $a>0$ fixed, its full positive Abel trace is exactly $$S_r=N^2\left(1+2\sum_{j\ge1}r^{jN}\right)
       =N^2\,\frac{1+e^{-a}}{1-e^{-a}}=O_a(N^2).$$ Every pure position multiplication Weyl $W_{q,0}$, which is diagonal in the same basis, is an exact stationary eigenvector of $Q^{\rm grid}$. For the actual fixed-covariance Gaussian frame fiducial used to define $G_N$, its position probability has $\mathbb E\,d_{\mathbb Z/N}(x,x_0)\le C\sqrt N$ about its center $x_0$ by the periodized Gaussian tail. The character identity and $\lvert e^{iu}-1\rvert\le |u|$ give $$\bigl|\langle\psi_0,W_{q,0}\psi_0\rangle\bigr|
 \ge 1-C'\frac{|q|}{\sqrt N}\ge\tfrac12
 \qquad(|q|\le c\sqrt N)$$ for a sufficiently small fixed $c>0$; multiplying by the irrelevant center phase does not change the modulus. Hence the stationary pure multiplication chords alone, excluding the scalar $q=0$, imply $$\operatorname{Tr}\bigl((G_N-P_{\rm sc})K_{Q^{\rm grid}}(r)\bigr)
 \ \ge\ \tfrac14(2\lfloor c\sqrt N\rfloor)\,P_r(0)
 \ \gg_a N^{3/2}.$$ The hard microscopic chord detector containing these labels likewise has at least this order. Thus an $O(N)$ bound for either physical microscopic detector is sufficient but not necessary for the $O(N^2)$ full positive Abel estimate. This example is distinct from the preceding generator-diagonal logarithmic-transport comparison, and neither is a counterexample for the literal map.

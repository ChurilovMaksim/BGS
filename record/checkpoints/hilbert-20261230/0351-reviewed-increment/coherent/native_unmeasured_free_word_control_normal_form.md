# A statewise unmeasured control normal form at every Heisenberg date

**Status.** This is a joint-dimension, coherent stability theorem for the literal fixed-coupling propagator, not a measured channel theorem. It determines the full state produced by any bounded chronological control from a fixed physical word dictionary, on a density-one set of actual eigenstates, uniformly at **every** date up to $BN$. It also gives an explicit growing corridor for arbitrarily nonstationary changes of the original kick coefficient. It does not determine the unperturbed trace form factor, the signed remainder or the local spectral law.

## Physical system and conclusion

Use the native zero-characteristic $U=U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, along $N=41^n$; all angles below are radians. Let $u,v$ be free letters evaluated at $U,M_N$. Fix a finite inversion-closed set $\mathcal D$ of reduced words (the identity may occur). Its *axial* words are exactly $u^b$, $b\in\mathbb Z$. All other words are off-axis. An arbitrary spectator Hilbert space $\mathcal K$ may change with $N$. Choose arbitrary contractions $C_{j,w}$ on it with $C_{j,w^{-1}}=C_{j,w}^*$ and, optionally, arbitrary selfadjoint contractions $C_{j,A}$. On $\mathbb C^N\otimes\mathcal K$ put
$$
 H_j=\sum_{w\in\mathcal D}w_N\otimes C_{j,w}+A_N\otimes C_{j,A},\qquad
 H_j^0=\sum_{u^b\in\mathcal D}U^b\otimes C_{j,u^b}.
$$
Set $P_0=I$, $P_{j+1}=e^{iH_j/N}(U\otimes I)P_j$ and $E_m=(U^{-m}\otimes I)P_m$. The effective $E_m^0$ is the product of $e^{iH_j^0/N}$ with later dates on the **left**. Thus, on $e_a\otimes\mathcal K$ for $Ue_a=e^{i\theta_a}e_a$, $E_m^0$ is exactly the ordered spectator evolution with generators $\sum_{u^b\in\mathcal D}e^{ib\theta_a}C_{j,u^b}$. These generators generally do not commute with one another.

For every fixed finite $B>0$, every exact orthonormal eigenbasis and every $a$, define $d_{N,a}$ as the supremum of $\|(E_m-E_m^0)(e_a\otimes\xi)\|$ over all the above controls and spectators, all unit $\xi\in\mathcal K$, and all integers $0\le m\le BN$. Then
$$
 \sup_{\text{eigenbasis}} N^{-1}\sum_a d_{N,a}^2=o(1).                                      \tag{1}
$$
In particular the controls, spectator, date and input can be optimized **separately for every actual eigenstate**, before averaging. A spectator may contain a reference of arbitrary dimension. This compares vectors in norm, not merely diagonal observations or normalized traces. It implies trace-norm closeness of their reduced spectator densities (at most $2d_{N,a}$); it makes no assertion in full operator norm on all physical states. The coefficients act on the spectator only; the fixed physical dictionary cannot be replaced by arbitrary state-dependent physical operators.

For the original physical generator alone, even allow all $\|C_{j,A}\|\le a_N$, $a_N\ge1$, and no axial or other controls. Then a uniform quantitative version is
$$
 \left(\sup_{\text{eigenbasis}}N^{-1}\sum_a d_{N,a}^2\right)^{1/2}
 \ll_{B,\tau} a_N(\log N)^{-1/4}+(a_N^2+a_N)\log N/N                    \tag{2}
$$
whenever $a_N\log N/N\le1$ (enlarging the absolute Taylor constant to allow the fixed $\|A_N\|$). In particular $a_N=o((\log N)^{1/4})$ is admissible. For scalar controls and true schedules $\tau_j=\tau+c_j/N^2$, $|c_j|\le a_N$, each laboratory step is *exactly* $e^{iN\tau_j A_N}M_N$, with no replacement of the physical Hamiltonian. This proves uniform coherent stability of its entire ordered trajectory up to $BN$ on density-one native eigenstates, even for arbitrarily chosen signed dates, not only a fixed-coupling comparison. No independence, mixing of the controls, measurement or averaging over the schedule is used.

## 1. Row correlation and the free-axis test

Write $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$, $\|X\|_{2,N}^2=\operatorname{tr}_N(X^*X)$. TRACE993 (`native_fixed_word_free_haar.md`) gives joint fixed-word convergence of $(U,M_N)$ to free Haar unitaries: the substitution $(k,v)\mapsto(kv,v)$ is a free group basis change. For an off-axis reduced word $w$, a nonzero fixed $d\in\mathbb Z$, and $X=w_N$, define $b_{a,d}(X)=\langle Xe_a,U^d Xe_a\rangle$. Uniformly over all eigenbases,
$$
 N^{-1}\sum_a |b_{a,d}(w_N)|^2\longrightarrow0.                                       \tag{3}
$$
Indeed, given a group word $w\notin\langle u\rangle$, strip its maximal outer $u$ powers to write $w=u^p z u^q$ with $z$ starting and ending in $v^{\pm1}$. Then $w^{-1}u^d w=u^{-q}z^{-1}u^d z u^q$ still contains $v$ letters. For any off-axis $y=u^p z u^q$ and $h\ne0$, its conjugate $u^h y u^{-h}$ has different outer exponents, so cannot equal $y$. Thus the $R$ group words $u^h(w^{-1}u^d w)u^{-h}$, $0\le h<R$, are distinct. Their evaluated normalized HS Gram matrix tends to the identity for fixed $R$. All evaluated conjugates of $Y=X^*U^dX$ have the same eigenbasis diagonals. Therefore the left side in (3) is at most $\|R^{-1}\sum_{h=0}^{R-1}U^hYU^{-h}\|_{2,N}^2$, independent of the eigenbasis. Its fixed-$R$ limit is $1/R$; let $R$ tend to infinity. This is the general-word version of the bare/kick row argument in TRACE1044, not a new proof of native freeness.

For the actual centered generator $A=A_N$, the same result with zero right side need not hold at a fixed lag. Instead TRACE1044 (`native_hamiltonian_heisenberg_transport.md`, Eq. (3)) proves, uniformly in eigenbasis and $|d|\le\epsilon\log N$,
$$
 N^{-1}\sum_a |b_{a,d}(A)|^2=|c_d|^2+O_\tau((\log N)^{-1}),\qquad
 \sum_{d\ge1}|c_d|<\infty .                                                         \tag{4}
$$
Here $c_d$ is the native classical autocorrelation of the real centered kick symbol, and the change between its row and column conventions causes no change for the selfadjoint $A$. Its operator norm is uniformly bounded because it is a fixed finite Weyl sum. No quantitative growing-word row bound is asserted for general $w$.

## 2. A dimension-free row estimate valid for arbitrary matrix controls

Let $\alpha=\mathrm{Ad}_{U\otimes I}$. In the interaction picture $E_{j+1}=e^{i\alpha^{-(j+1)}(H_j)/N}E_j$. For any $X$ on the system, any contractions $D_j$ on the spectator, all unit $\xi$, every block of $L$ consecutive dates starting at $s$, and any physical eigenstate,
$$
 \left\|L^{-1}\sum_{j=s}^{s+L-1}\alpha^{-(j+1)}(X\otimes D_j)(e_a\otimes\xi)\right\|^2
 \le h_{L,a}(X):=\frac{\|Xe_a\|^2}{L}+
 \frac2L\sum_{d=1}^{L-1}(1-d/L)|b_{a,d}(X)|.                                    \tag{5}
$$
Expand the squared vector norm as a double sum. A diagonal term is at most $\|Xe_a\|^2$. The system inner product at separation $d$ is $b_{a,\pm d}(X)$ times a unit scalar, since $U^j e_a=e^{ij\theta_a}e_a$; the spectator inner product has magnitude at most one. There are exactly $L-d$ pairs at lag $d$. This proves (5) uniformly in all start dates, without a stationarity assumption on $D_j$.

Let $\mathcal X$ consist of the off-axis word letters evaluated at the matrices and the optional $A$, and $\eta_{L,a}=\sum_{X\in\mathcal X}\sqrt{h_{L,a}(X)}$. For fixed $L$, (3), (4) and Cauchy--Schwarz give
$$
 \limsup_N\sup_{\text{eigenbasis}} N^{-1}\sum_a\eta_{L,a}^2\le C/L,                 \tag{6}
$$
where $C$ depends only on the dictionary and the summable physical correlations. For generator alone the explicit bound, uniformly up to $L\le\epsilon\log N$, is
$$
 N^{-1}\sum_a h_{L,a}(A)\le C_\tau(1/L+(\log N)^{-1/2}).                         \tag{7}
$$
Indeed the average of each $|b_{a,d}(A)|$ is at most $|c_d|+C_\tau/\sqrt{\log N}$. This matters: discarding $c_d$ at every nonzero date would be incorrect.

## 3. Noncommutative chronological comparison

Let $D$ upper bound each $\|H_j\|$ and $\|H_j^0\|$. A product of $L$ factors $e^{iG_j/N}$ with $G_j$ selfadjoint and $\|G_j\|\le D$ differs in operator norm from $I+(i/N)\sum_j G_j$ by at most $e^{DL/N}(DL/N)^2/2$. Multiply the absolutely convergent exponential series in their actual order and bound all terms of degree at least two by the corresponding scalar exponential tail. Do this for both the actual and effective blocks. Their axial first-order terms cancel identically; (5) controls their off-axis first-order difference on $e_a\otimes\xi$. Thus on this subspace a block error is at most $(L/N)\eta_{L,a}+e^{DL/N}(DL/N)^2$. Telescope complete blocks with earlier factors taken effective and later factors actual. The earlier product preserves $e_a\otimes\mathcal K$ and its norm; later factors are unitary. A terminal incomplete block costs at most $2DL/N$ by telescoping individual increments from identity. Uniformly for $m\le BN$,
$$
 d_{N,a}\le B\eta_{L,a}+B e^{DL/N}D^2 L/N+2DL/N.                               \tag{8}
$$
For each fixed $L$, use Minkowski in the average over $a$, take a limsup and use (6), and then send $L$ to infinity. This gives (1) with the supremum over all schedules, times, reference spaces and eigenbases in the advertised order. For (2), rescale the first-order term by $a_N$, take $D=a_N\sup_N\|A_N\|$ and $L=\lfloor\epsilon\log N\rfloor$, and apply (7). The no-rate conclusion (1) extends to some slowly diverging common amplitude $a_N$ for an arbitrary fixed dictionary, by choosing successive thresholds of $N$ for each fixed integer amplitude, not by inserting a guessed logarithmic word rate.

## 4. A kick-sensitive individual-date witness and its limit

For the simple scalar control $H_j=s(M_N+M_N^*)$, $s\ne0$ fixed, both words are off-axis for the actual pair. Equation (1), with rescaled fixed controls, gives
$$
 \sup_{m\le BN}\|U^{-m}(e^{is(M_N+M_N^*)/N}U)^m-I\|_{2,N}\longrightarrow0.       \tag{9}
$$
Set the propagator instead to $M_N$ while retaining the identical control. The interaction propagator is then exactly $e^{i(ms/N)(M_N+M_N^*)}$. The bare eigenangle measures tend to Haar (also a marginal of TRACE993). Along **each** sequence $m/N\to c>0$ its normalized trace tends to
$$
 J_0(2sc)=\frac1{2\pi}\int_0^{2\pi}e^{2isc\cos t}\,dt .
$$
Its squared normalized HS distance from the *best* scalar unitary tends to $2-2|J_0(2sc)|>0$, since the phase function is continuous and nonconstant. This includes each bare revival in the canonical band, $m=q(5N/41)$ for $q=11,12,13,14$, as well as non-revivals. Unlike a density-one result, these individually prescribed dates are not excluded. The separated observable is a **coherent controlled echo** of the true unmeasured propagator, not $|\operatorname{Tr}U^m|^2$. Neither an unperturbed revival exclusion nor the signed canonical $-4/3$ follows from (9). For example rounding $U$'s eigenangles to nearest $(5N/41)$th roots changes $U$ by $O(1/N)$ in operator norm and preserves every fixed-word limit and hence the word-only echo conclusions, while producing exact revivals. This countercontrol does not assert (4) for a rounded sequence.

**Attribution.** Dynamical decoupling by repeated kicks and the projection of a fixed Hamiltonian to block-diagonal parts are classical: P. Facchi, D. A. Lidar and S. Pascazio, *Unification of dynamical decoupling and the quantum Zeno effect*, Phys. Rev. A **69**, 032314 (2004), [publisher](https://doi.org/10.1103/PhysRevA.69.032314). Here the native dimension and the observation dates grow together, the controls may change arbitrarily at each step, the spectator is unrestricted, the supremum is inside the native eigenstate average, and the surviving physical letters are explicitly identified. No uniform spectral-gap or fixed-dimension projection theorem is imported. Native inputs are TRACE993 and TRACE1044. TRACE1953 concerns a distinct generator-diagonal static spectral deformation and does not give the present chronological comparison. No general literature priority or resolution of BGS is claimed.

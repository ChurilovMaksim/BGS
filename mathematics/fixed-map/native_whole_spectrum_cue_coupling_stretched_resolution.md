# Coupling the complete native compatible return spectrum to one CUE spectrum at stretched-exponential resolution

Keep $N=41^n$ sufficiently large, native literal $\tau=10^{-80}$, and the true clock-$m$ projective monodromies. Let $I$ be any axis-parallel twist rectangle of side lengths at least $0<w\le1$; a uniform rooted physical twist is chosen from $\Theta_m\cap I$. Write $\mathrm{Haar}$ for the probability of $PU(N)$ and $\mathrm{CUE}_N$ for the ordinary Haar-unitary eigenvalue law. An aggregate earlier result gave all **fixed-order** compatible Sine₂ tests at extremely late clocks (TRACE537/567; 69a199ce, 5176d703, e03ef005). Here the comparison is directly to the **whole varying-dimensional finite $N$ CUE eigenphase configuration**, with one coupling for all its $N$ points at once rather than a separate moment comparison at each degree. It concerns a genuine periodic return, not a resampled product of its windings.

Take $T_N=\exp\exp(C_\tau N^{\,7+4\kappa}\log^2(2N))$, $\kappa=1+10^{-62}$, as in native_all_harmonic_polylog_winding_and_chronological_transfer, SHA256 a246d19e559614d1913ac60c1373fd2310c5d4e08949cc0234cfd66773b1c5de (called H). For real $x\ge C\log(2N)$ suppose
$$
 m\ \ge\ C T_N(1+x)^{10}
     \left[N^2(\log(2N)+x)+\log(2+m)+\log(1/w)\right].                 \tag{1}
$$
Absolute constants in the display may be chosen sufficiently large for the fixed physical model. Uniformly in the allowed rectangle, there is a coupling of the return's **projective unordered spectrum** and that of a *single* $\mathrm{CUE}_N$ matrix, for which
$$
 \mathbb P\!\left[\min_{a\in\mathbb R/\mathbb Z,\,\pi\in S_N}
  \max_{j\le N}\operatorname{dist}_{\mathbb R/\mathbb Z}
       (\phi_j,\psi_{\pi(j)}+a)>e^{-x}\right]\le C e^{-4x}.              \tag{2}
$$
The phases are in turns, multiplicities included. A genuine uniform common origin in each law can be coupled to remove the optimizing shift without changing either marginal. Equivalently before eigenvalue matching, after conjugacy averaging as a mathematical representative of the class law, the actual projective return and Haar matrices can be coupled within **projective operator distance $e^{-2x}$** except with probability $\le C e^{-4x}$. No actual choice of eigenvectors in a physical chart is Haar-randomized by this statement.

At each sufficiently large **fixed** $N$ and fixed positive $w$, (2) holds with $x=c_{N,w}m^{1/11}$ for all sufficiently late clocks: the leading right side of (1) is proportional to $T_NN^2 x^{11}$ and $\log m=o(m^{1/11})$. At moving dimensions, for instance all clocks $m_N\ge\lceil(1+\log(1/w_N))\,\exp\exp(N^{12})\rceil$ admit $x_N$ growing faster than every power of $N$. More generally take
$$
 D_N=1+\log(2+m)+\log(1/w),\quad z=(m/(T_ND_N))^{1/12}.
$$
If $z\ge C N^2\log(2N)$, then $x=c z$ satisfies (1) after fixing the constants: $m/(T_N z^{10})=D_N z^2$ dominates $N^2(\log(2N)+z)+D_N$. The stated moving schedule has $z$ larger than every power, since $m/D_N\ge c \exp\exp(N^{12})/(1+\log(\exp\exp(N^{12})))$ and $7+4\kappa<12$. The earlier faster onset e03ef005 already suffices just for fixed-order Sine₂. The much stronger spectral fidelity (2) is not claimed at that earlier onset, at Heisenberg times, for every odd dimension, or for the individually pinned original map. The original law of projective spectra is finitely supported at each finite $N,m$, so no *unsmoothed* total-variation comparison to continuous CUE is possible.

## 1. Positive central kernel and the normalized character cancellation

Realize the conjugacy-class measure $\nu_{m,I}$ on $PU(N)$ by taking a genuine conditional compatible twist first, then conjugating its return by an independent Haar frame. This device does not change eigenvalues and avoids comparing unobserved gauge-dependent matrix entries. For integer $t\ge1$ put $f_t(g)=|\operatorname{tr}_N g|^{2t}$, $I_t=\int f_t\,d{\rm Haar}$, and use the smooth positive probability density $\kappa_t=f_t/I_t$. H(4) and its proof give, with absolute constants,
$$
 I_t^{-1}\le\exp(C N^2\log(2+t)),\qquad
 \int_{d(g,I)>\delta}\kappa_t(g)\,dg
          \le I_t^{-1}\exp(-t\delta^2/N).                              \tag{3}
$$
For each $u\in PU(N)$, $f_t(u^{-1}g)=D^{-1}\operatorname{Tr}(\rho_t(u)^*\rho_t(g))$ where $D=N^{2t}$. Decompose the unitary balanced tensor as $\bigoplus_\pi m_\pi\pi$. For each irreducible $\pi$, centralization gives $\int\pi(g)d\nu_{m,I}=(\mathbb E_I\chi_\pi/d_\pi)I$ by Schur's lemma; Haar gives the same on trivial components and zero on nontrivial components. Consequently
$$
 \sup_u\left|\int f_t(u^{-1}g)\,d\nu_{m,I}(g)-I_t\right|
   \le \max_{\pi\ne{\bf1}\text{ in }\rho_t}
                 |\mathbb E_I\chi_\pi|/d_\pi .                          \tag{4}
$$
Indeed $|\operatorname{Tr}\pi(u)|\le d_\pi$ and $\sum m_\pi d_\pi/D=1$. This avoids a sum over all harmonics with a huge dimension loss; it is essential that one reads normalized characters of the *whole actual return* using H(5). There is no claim of a uniform bound on every matrix coefficient of an unaveraged original physical observable.

## 2. Simultaneous all-mode true periodic approximation at the chosen bandwidth

Choose $t=\lceil e^{8x}\rceil$, $Q=1+t$. The common H(3) block for this full representation and each of its components has $M\le C T_N(1+x)^{10}$. Let $B=N^2(\log(2N)+x)+\log(2+m)+\log(1/w)$. Define the centered coding radius $p=\lceil C_1 B\rceil$ with a fixed sufficiently large $C_1$. Put $v=\lfloor\alpha m/M\rfloor$ with small fixed $\alpha>0$ such that $K^v(3/4)^{\lfloor m/M\rfloor}\le C e^{-c m/M}$. By choosing the outer constant in (1) after $C_1,\alpha$, $m/M\ge C_2 B$ with $C_2$ as large as required, so $v\ge2p+2$ and $v\ge C(1+\log Q+\log(2+M))$; here $M\le m$ and $\log M\le\log(2+m)$. Also $m-2p\ge m/2$. The true count comparison of 5176d703(3) gives $P_m(I)\ge w^2/2$: its collar and periodic-boundary errors are $\le c w^2$ by these choices.

More precisely in H(5), divide by $P_m(I)$ and by $I_t$. The combined cost is at most $\exp[2\log(1/w)+C N^2\log(2+t)]\le e^{C_3 B}$. The normalized collar term $\vartheta^p$ can be made $\le e^{-C_4 B}$ by selecting $C_1$ first. The additional factor $e^{Cp}$ multiplying the finite transfer trace costs only $e^{C' C_1 B}$ and is absorbed by $e^{-c m/M}$ on selecting $C_2$ last. The sup telescoping loss $m Q e^{-bv}$ costs an extra $\log m+\log Q\le C B$; the exact geometric and symbolic boundary errors $e^{-b''m}+\rho_0^{m-2p}$ obey the same bound. All contributions are thus $\le e^{-5x}$ after the two divisions and a final absolute enlargement of constants, uniformly in every component and every $u$. Combined with (4), symmetry $f_t(g^{-1})=f_t(g)$ and centrality this proves that $\nu_{m,I}*\kappa_t$ has a density wrt Haar within $Ce^{-5x}$ of 1 in **sup norm**. This does not assert absolute continuity of $\nu_{m,I}$.

## 3. Coupling and simultaneous matching with multiplicities

Draw $U$ from the central representative $\nu_{m,I}$ and $Z$ independently with density $\kappa_t$; $U'=UZ$ has the smoothed law. With $\delta=e^{-2x}$, $t\delta^2/N\ge e^{4x}/N$. For $x\ge C\log(2N)$ the latter dominates $C N^2\log(2+t)+5x$, so by (3)
$\mathbb P[d(U,U')>e^{-2x}]\le e^{-5x}$. Couple $U'$ maximally to Haar $V$; its probability of inequality is the total variation distance, bounded by the sup density estimate, and disintegrate conditionally on $U'$ (or use its explicit overlap density). Thus $(U,V)$ have projective distance at most $e^{-2x}$ outside probability $Ce^{-5x}$, in particular the stated $Ce^{-4x}$. The construction may keep the underlying original sampled twist in the joint space; it does not replace the target by independent products.

To pass to individual eigenangles choose an aligning scalar on this event and lift to ordinary unitaries, so $\|U-V'\|_{\rm F}\le\sqrt N e^{-2x}$. The standard normal-matrix matching inequality is immediate here: if $z_i,\tilde z_j$ are the respective eigenvalues with orthonormal eigenbases, the overlap weights $b_{ij}=|\langle v_i,w_j\rangle|^2$ are doubly stochastic and $\sum b_{ij}|z_i-\tilde z_j|^2=\|U-V'\|_{\rm F}^2$. By the finite Birkhoff decomposition one permutation has sum no larger than this convex mean, so its maximum chord error is $\le\sqrt N e^{-2x}$. Circular distance in turns is at most a constant times the chord distance. With $x\ge C\log(2N)$ this gives (2). The scalar/labeling can be chosen measurably, e.g. first measurable representatives followed by minimization over the compact circle and the finite permutations, with a fixed tie-breaking choice. For literal random-origin lifted spectra, conditionally on the entire pair draw one fresh uniform $\omega$ and shift the other marginal origin by the aligning scalar phase; each individual origin remains independently uniform of its own spectrum. Haar projectivization recovers the ordinary CUE class after the usual uniform scalar, and all projective-invariant or common-origin tests are unchanged.

In particular entire spectral configurations, their uniformly continuous symmetric observables, and all their jointly tested gaps can be compared on the *same draw* at this resolution whenever the observable's modulus of continuity warrants it; for an arbitrary measurable event only neighbourhood-inclusion bounds with the failure probability in (2) follow. Neither an exact atom-recovery assertion nor information about the distinguished zero-twist spectrum follows from this coupling.

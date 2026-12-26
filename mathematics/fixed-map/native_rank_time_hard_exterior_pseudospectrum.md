# Near-full rank logarithmic hard-compression pseudospectrum and subextensive deletion obstruction

**Registry:** BGS-TRACE-1441.

# Rank--time lower bounds for hard-compression pseudospectra

A hard survival aperture can retain many approximate unit-phase states for logarithmic times even when every exact invariant sector has been removed. We give a quantitative rank--time bound for the genuine native operator. The initial localization is an entire high-eigenvalue subspace of a positive coherent-state localization operator, rather than a collection of individual packets. This distinction permits operator-norm control of the propagated Gram matrix without a loss proportional to the dimension of the initial subspace.

## Setting and the actual apertures

Write $D=N^d$ for the dimension of a product of $d$ one-body spaces. Let $Q_N$ be the actual product quantum map, with negative copies conjugated, and let $G$ be its classical product map in the corresponding reflected symplectic coordinates. We use the normalized periodized Gaussian product coherent frame $\{\psi_u:u\in (N^{-1}\mathbb Z/\mathbb Z)^{2d}\}$ and its positive unital anti-Wick quantization $$\operatorname{AW}_N(f)=D^{-1}\sum_u f(u)
                |\psi_u\rangle\langle\psi_u|,
  \qquad \sum_u|\psi_u\rangle\langle\psi_u|=DI.$$ Its uniform squared overlap estimate is $$|\langle\psi_u,\psi_v\rangle|^2
       \le C\exp[-cN\,\operatorname{dist}(u,v)^2]+C\exp(-cN).
 \tag{1}$$ For the actual map the finite torus Weyl--anti-Wick comparison and the short logarithmic operator-norm Egorov estimate have the following form, as used in the native period-four quasimode argument. The derivatives of each fixed order $k$ of $G^j$ are bounded by $C_k\Lambda^{kj}$ for a fixed $\Lambda>1$ on the logarithmic calendar. For smooth masks with derivative bounds $C_kN^{k\rho'}$, including the pullback symbols, with fixed $\rho'<1/2$, the norm error is bounded by $$C N^{-(1-2\rho')}+C(\log N)N^{-(2-3\rho')}.
 \tag{2}$$ The constants are uniform for translations of fixed rescaled smooth bumps satisfying these seminorm bounds. These are finite-dimensional torus estimates for the actual map, not an approximation to its large-time spectral form factor.

Let $P_N$ be a hard orthogonal survival projection. We suppose a classical periodic product orbit $Z_*$ of period $p$ lies strictly inside the aperture in the following precise sense. There is a fixed smooth symbol $0\le p_0\le1$, equal to one on a neighborhood of this finite orbit, whose exact Weyl multiplier $M_N$ satisfies $$0\le M_N\le P_N,\qquad
        \|M_N-\operatorname{AW}_N(p_0)\|=O(N^{-\delta_0})
 \tag{3}$$ for some $\delta_0>0$. A finite number of additional hard monitors $H_{i,N}$, when present, are assumed to satisfy the same condition with $I-H_{i,N}$ in place of $P_N$. We require the interior lower domination in (3); an upper domination of $P_N$ alone would be insufficient.

There are two actual applications. In the doubled case $Q_N=U_N\otimes\overline{U_N}$, take a pair of distinct physical fixed points and a sufficiently small fixed diagonal hole so that their distance is strictly outside it. Here $P_N$ is the exact physical difference aperture outside that hole. To check (3) in the actual chord convention, identify the doubled space with matrices by vectorization. If $W_\ell$ is an ordinary Weyl character, then $W_\ell\otimes\overline{W_\ell}$ acts by conjugation by $W_\ell$. On the normalized matrix basis vector $\operatorname{vec}(W_k)/\sqrt N$ its eigenvalue is $$\exp(\pm 2\pi i\Omega(\ell,k)/N).
 \tag{4}$$ Indeed the two ordinary half-phases in the commutator combine to this full phase; the choice of Weyl multiplication convention fixes the common sign. In physical Fourier coordinates $\ell$ labels $e^{2\pi i\ell\cdot x}$. If $R$ denotes the reflection of the momentum coordinate on the second leg, complex conjugation changes the second character to $e^{-2\pi i\ell\cdot R y'}$ in the reflected coordinate $y'$. Thus the product character represents $e^{2\pi i\ell\cdot(x-y)}$ with $y=R y'$, the actual physical difference. Equation (4) is its exact eigenvalue at the chord grid point given by the fixed signed symplectic relabeling of $k/N$. Consequently a fixed smooth cutoff in the difference quantizes to the diagonal multiplier by its values at precisely these chord points. Choosing the cutoff supported in the interior of the hard exterior and equal to one near the fixed-pair difference gives the first inequality in (3); the ordinary fixed-symbol Weyl--anti-Wick comparison gives the second. The signed symplectic relabeling is included in interpreting the physical hole, rather than substituting an unreflected phase-space sum for the difference.

In the fourfold case, take the explicit native period-four nonpair orbit obtained from the bare tuple $$((1/3,0),(0,0),(0,1/3),(1/3,1/3)).$$ The earlier exact period-four calculation gives a physical signed total with distance between $c_*\tau$ and $C_*\tau$ from zero at every date, strictly inside the broad Green aperture; both physical pairing differences are bounded below by a fixed positive number. The same verified fixed annular total cutoff is dominated by $P_N=P_G-P_R$ for all centered microscopic total radii $R\le N^{a_0}$, where $a_0<1$ is fixed. The two exterior pairing cutoffs are similarly dominated by $I-A$ and $I-B$ for the genuine individual pairing projections at any radius $r\le N^\alpha$, with fixed $\alpha<1$. The quantization is the exact commuting total-residue multiplier and the actual endpoint covariance for the individual channels, as in the preceding period-four argument. Thus (3) holds also here. Only a finite logarithmic shadow of this periodic tuple will be needed; the starting localization ball need not consist of exact bare parallelograms.

## Statement

There exist fixed constants $m_0,c_0,c,C,\kappa,\delta>0$, depending on the fixed orbit and aperture but not on the quantum phase, such that for every sufficiently large actual dimension $N$, every integer $$m_0\le m\le c_0\log N,$$ and every $|\zeta|=1$, there is a subspace $E_{N,\zeta,m}\subset\operatorname{ran}P_N$ of dimension at least $$cD e^{-\kappa m},
 \tag{5}$$ on which, uniformly for unit vectors $v$, $$\|(Q_N-\zeta)v\|\le C/m,\qquad
 \|H_{i,N}v\|\le C N^{-\delta}.
 \tag{6}$$ The same residual bound holds for the hard compression $C_N=P_N Q_N P_N$ acting on $\operatorname{ran}P_N$. In particular at least $cD e^{-\kappa m}$ singular values of $C_N-\zeta I$ on that range are at most $C/m$. All vectors in the trial subspace have norm at least $1/2$ after at most $c_1m$ compressed steps, for a fixed $c_1>0$.

For every fixed $\epsilon>0$, choosing $m$ to be a sufficiently small fixed multiple of $\log N$ gives a trial subspace of dimension at least $c_\epsilon N^{d-\epsilon}$, with residual at most $C_\epsilon/\log N$. Thus the doubled physical exterior has rank $N^{2-\epsilon}$ and the actual fourfold annular nonpair aperture has rank $N^{4-\epsilon}$, up to fixed prefactors, at every unit phase. These bounds concern singular pseudospectra and short logarithmic survival, not eigenvalues of nonnormal compressions.

## A large initial subspace from a positive coherent effect

Choose fixed constants $A<S<B$ such that $A>\log\Lambda$ and $B-S>\log\Lambda$. Choose $c_0>0$ small enough that $$Bc_0<1/8,\qquad c_0(S+\log\Lambda)<\rho'<1/2
 \tag{7}$$ for a fixed $\rho'$. Move one leg of the periodic tuple a distance $t=e^{-Am}$ along its actual local unstable plaque, leaving all other legs at their reference positions. Denote this new product center by $Z$. Its successive centers $Z_j=G^jZ$, $0\le j\le m$, remain within $C e^{-(A-\log\Lambda)m}$ of the periodic reference orbit. By increasing the fixed $m_0$, the entire orbit segment and its small neighborhoods are contained in the region where all the interior symbols in (3) equal one.

The centers at distinct dates are separated by at least $c e^{-Am}$. To see this, compare dates in the same period residue. The local return map on the unstable plaque through the reference point is uniformly expanding, with derivative in arclength bounded below by a number greater than one. If it preserves orientation, consecutive return images of the initial positive unstable displacement differ by at least a fixed multiple of $t$, and subsequent returns increase these separations while the short arcs remain local. This applies also to nonconsecutive returns by monotonic expansion. If it reverses orientation, opposite-parity return images lie on opposite sides of the reference point and are separated by at least $t$, whereas every two returns are orientation-preserving and uniformly expanding. The finite residue step has uniformly bounded inverse derivative. Local arclength and metric distance are comparable by the fixed unstable cone. Dates of different residues for the chosen leg's minimal period are separated by fixed disjoint periodic neighborhoods of that leg. If the product period exceeds that leg's minimal period, the same argument uses the leg's minimal period, so every pair of distinct dates is covered. The short shifted orbit remains local near the periodic reference throughout the calendar by the preceding uniform expansion bound. There is no recurrence of these growing short unstable segments in the local plaque.

Set $R_0=e^{-Bm}$ and let $\mathcal I_N$ be the mesh points in the ball of radius $R_0$ about $Z$. Write $$B_N=\operatorname{AW}_N(1_{\mathcal I_N}).$$ It is an exact positive contraction with $$\operatorname{Tr}B_N=D^{-1}|\mathcal I_N|
          \asymp D R_0^{2d}=D e^{-2dBm}.
 \tag{8}$$ The volume estimate follows from comparison with grid cubes of length $N^{-1}$, since $R_0\ge N^{-Bc_0}\gg N^{-1}$, uniformly in the calendar.

More importantly, the trace defect of this localization effect is small relative to (8). The exact frame resolution gives $$\operatorname{Tr}(B_N-B_N^2)
  =D^{-2}\!\sum_{\substack{u\in\mathcal I_N\\v\notin\mathcal I_N}}
                    |\langle\psi_u,\psi_v\rangle|^2.
 \tag{9}$$ Fix $Bc_0<\rho<1/2$ and separate the starting-ball boundary shell of thickness $w=N^{-\rho}$ from its interior. The shell contains $O(|\mathcal I_N|w/R_0)$ grid points, by the shell volume estimate $O(R_0^{2d-1}(w+N^{-1}))$. Each row of squared coherent overlaps sums exactly to $D$. The contribution of the shell to (9) is therefore at most $C N^{-(\rho-Bc_0)}\operatorname{Tr}B_N$. The interior contribution is superpolynomially small relative to the trace, using (1) for distances at least $w$ and absorbing the polynomial mesh cardinality in $\exp(-cN^{1-2\rho})$. We obtain $$\operatorname{Tr}(B_N-B_N^2)
                    \le C N^{-(\rho-Bc_0)}\operatorname{Tr}B_N.
 \tag{10}$$

Choose $0<\gamma<\rho-Bc_0$ and denote by $E_N^0$ the spectral subspace of $B_N$ for eigenvalues at least $1-N^{-\gamma}$. Its rank is at least $$(1-o(1))\operatorname{Tr}B_N
                       \ge cD e^{-2dBm}.
 \tag{11}$$ Indeed the sum of eigenvalues below the threshold is at most $N^\gamma\operatorname{Tr}(B_N-B_N^2)=o(\operatorname{Tr}B_N)$, and every remaining eigenvalue is at most one. For every unit $v\in E_N^0$, $$\langle v,B_N v\rangle\ge1-N^{-\gamma}.
 \tag{12}$$ Neither (11) nor (12) uses pairwise near-orthogonality of coherent packets.

## Disjoint time subspaces in operator norm

For each $0\le j\le m$, take a smooth mask $a_j$, with values in $[0,1]$, equal to one on the ball of radius $e^{-Sm}/2$ about $Z_j$ and zero outside the ball of radius $e^{-Sm}$. Their supports are disjoint for $m\ge m_0$ after increasing $m_0$ once, by the center separation just proved. The image under $G^j$ of the initial ball is inside the smaller probe ball, since $$C\Lambda^j R_0\le C e^{-(B-\log\Lambda)m}
                                  \ll e^{-Sm}$$ uniformly for sufficiently large $m_0$. Thus $a_j\circ G^j\ge 1_{\mathcal I_N}$ on the mesh. The derivative bounds of the pulled-back masks are at most $C_k e^{k(S+\log\Lambda)m}\le C_kN^{k\rho'}$ by (7). Put $A_j=\operatorname{AW}_N(a_j)$. The exact order comparison, (2) and (12) give, uniformly for every unit $v\in E_N^0$, $$\langle Q_N^jv,A_jQ_N^jv\rangle\ge1-CN^{-\delta_2}
 \tag{13}$$ for a fixed $\delta_2>0$. All constants are independent of the rank of $E_N^0$.

For distinct $j,k$, $A_j+A_k\le I$ exactly, since the nonnegative masks have disjoint supports. For unit $v,w\in E_N^0$, using $0\le A_j\le I$, (13) gives $$\begin{split}
 |\langle Q_N^jv,Q_N^kw\rangle|
 &\le |\langle Q_N^jv,A_j Q_N^kw\rangle|
       +|\langle (I-A_j)Q_N^jv,Q_N^kw\rangle|\\
 &\le C N^{-\delta_2/2}.
\end{split}
 \tag{14}$$ For the first term, square the norm of $A_jQ_N^kw$, use $A_j^2\le A_j\le I-A_k$, and apply (13). For the second use $(I-A_j)^2\le I-A_j$. Thus (14) is a bound on a whole off-date operator Gram block, not on an entrywise Gram matrix subsequently summed over the initial rank.

Define the synthesis map from an external orthogonal direct sum of $m+1$ copies of $E_N^0$ by $$\mathcal S(v_0,\ldots,v_m)=\sum_{j=0}^mQ_N^jv_j.$$ The diagonal blocks of $\mathcal S^*\mathcal S$ equal the identity, and (14) bounds all off-diagonal blocks in norm. The block Schur bound yields $$\|\mathcal S^*\mathcal S-I\|
                       \le C(m+1)N^{-\delta_2/2}
                       =O(N^{-\delta_3})
 \tag{15}$$ for some $\delta_3>0$, since $m\le c_0\log N$. Only the number of dates is summed; the initial rank is unrestricted by this argument.

All the evolving probe masks are supported where the interior symbol $p_0$ equals one. Hence $a_j\le p_0$ and $\operatorname{AW}_N(p_0)\ge A_j$. Equations (3) and (13) imply $$\|(I-P_N)Q_N^j|_{E_N^0}\|\le C N^{-\delta_4},
 \tag{16}$$ reducing the fixed positive exponent as necessary. The same argument for the additional interior symbols gives $\|H_{i,N}Q_N^j|_{E_N^0}\|\le C N^{-\delta_4}$. All these are genuine hard-output operator estimates.

## Sine-window subspaces and singular-value counts

For $|\zeta|=1$ define a linear map from $E_N^0$ by $$Vv=\sum_{j=0}^{m-1}c_j\zeta^{-j}Q_N^jv,\qquad
 c_j=\sqrt{\frac{2}{m+1}}\sin\frac{\pi(j+1)}{m+1}.$$ The coefficient sequence has squared norm one; (15) implies $V^*V=I+O(N^{-\delta_3})$. Extend the sine coefficients by $c_{-1}=c_m=0$. The coefficient sequence of $(Q_N-\zeta)V$ in the same external time direct sum is, up to unit phases, $c_{j-1}-c_j$. Its squared norm is $2-2\cos(\pi/(m+1))$. Hence by (15), $$\|(Q_N-\zeta)V\|\le C/m.
 \tag{17}$$ By (16), the hard aperture leak and each monitor leak of $V$ are at most $C\sqrt m\, N^{-\delta_4}$, using Cauchy--Schwarz over the time coefficients. In particular $P_NV$ is still near-isometric. Its exact polar normalization $$V'=P_NV\big((P_NV)^*(P_NV)\big)^{-1/2}$$ is an isometry from $E_N^0$ into $\operatorname{ran}P_N$, and $\|V'-V\|=O(N^{-\delta_5})$ for some fixed $\delta_5>0$, by spectral calculus on the norm-small Gram perturbation. Choose $E_{N,\zeta,m}=\operatorname{ran}V'$. Equations (11), (16) and (17) prove (5)--(6) with $\kappa=2dB$, after reducing the positive leakage exponent and increasing $C$. The estimates are uniform over all stated $m,\zeta,N$.

The compressed residual is $P_N(Q_N-\zeta)V'$, so has the same bound. Singular-value counting follows from the min-max principle applied to $(C_N-\zeta I)^*(C_N-\zeta I)$ on the trial subspace. For any contraction $C$ and unit $v$ with $\|(C-\zeta)v\|\le C_1/m$, exact telescoping gives $\|C^jv-\zeta^jv\|\le j C_1/m$, hence the survival lower bound $1/2$ for $j\le c_1m$. This also proves the analogous short survival bound under the larger broad compression in the fourfold application, since $E_{N,\zeta,m}\subset\operatorname{ran}(P_G-P_R)\subset\operatorname{ran}P_G$.

## Obstruction after subextensive-rank deletions

Taking a fixed sufficiently large $m$ shows that for every fixed residual threshold $\eta>0$ the normalized count (divided by $D$) of singular values of $C_N-\zeta I$ at most $\eta$ is bounded below by a positive constant independent of $N$ and $\zeta$. Indeed choose $m\ge \max(m_0,C/\eta)$ fixed, and use (5) as $N$ tends to infinity. This is a singular-value distribution assertion and is not a statement about eigenvalue density.

More strongly let $W_N$ be any sequence of exceptional subspaces of rank $r_N=o(D)$, allowing dependence on the phase. For each $N$, choose $$m_N=\left\lfloor \min\left(c_0\log N,\,
             \frac{1}{2\kappa}\log\frac{D}{r_N+1}\right)\right\rfloor .$$ Then $m_N$ tends to infinity and $D e^{-\kappa m_N}\ge \sqrt{D(r_N+1)}$. Thus the trial space has dimension exceeding $r_N$ for every sufficiently large $N$. It has a unit vector in $W_N^\perp$, by the elementary rank bound for the projection of the trial space onto $W_N$. This vector is also in $\operatorname{ran}P_N$ and has full residual at most $C/m_N$ tending to zero. Any further orthogonal compression to $\operatorname{ran}P_N\cap W_N^\perp$ only decreases this residual. Therefore a uniform positive lower residual bound at a unit phase is impossible even after deleting an arbitrary subextensive rank. If the further compressed operator minus that phase is invertible, the norm of its inverse is at least $m_N/C$; if singular, no bounded inverse exists. For example $m_N$ proportional to $\log\log N$ already yields a rank $D$ divided by a fixed power of $\log N$.

In the fourfold application the exact permutation invariants in total zero remain orthogonal to the trial vectors by the hard removal of $P_R$. The bounds concern arbitrary product Hilbert vectors, however; the initial localized subspace need not consist of vectorized unitary matrices or have uniform one-body marginals. No conclusion about near-vectors restricted to those special classes is made. The logarithmic residual is also much larger than the Planck residual of order $1/N$. The theorem obstructs an unqualified uniform hard-compression gap or a uniform inverse theorem based on removing only a subextensive exceptional rank; it does not decide the original noiseless positive Planck Abel trace, the eigenvalues of the hard compression, or the canonical BGS limit.

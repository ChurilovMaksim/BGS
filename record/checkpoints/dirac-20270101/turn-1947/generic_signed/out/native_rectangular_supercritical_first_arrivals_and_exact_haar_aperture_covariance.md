# Supercritical coherent rectangular apertures without bright modes, and the exact Haar critical-aperture form factor

**Scope.** We retain the literal physical $U_N=e^{iN10^{-80}A_N}M_N$, original modular Weyl midpoint, zero character. No randomization is used for the native aperture theorem. A second theorem calculates the exact finite Haar reference for fixed rank physical openings, separate from the full synchronized coincidence detector $P_{\rm site}$ of TRACE824. Closing the latter or the ordinary native $V_N$ cannot be inferred. The rank-only critical moving theorem above introduces bright channels for general index sets of joint rank $N$; the product structure here shows that much larger structured moving detectors need no such channels. The exact Haar calculation also gives a direct counterexample to the idea that deletion of dense short returns forces the disappearance of the full long-flight contact contribution.

## 1. Native rectangular aperture cone above rank $N$

Take $W=U_N\otimes\overline{U_N}$ on $D=N^2$. At each time independently choose a product projection $P_t=A_t\otimes C_t$ where $A_t$ is a physical first-shore coordinate subset projector of rank at most $d_1$, and $C_t$ is any orthogonal projection on the second shore (even full rank, not necessarily coordinate). The same first shore must be thin at every date. For $s<t$ the actual unrestricted endpoint block factors exactly,
\[
 P_t W^{t-s}P_s=(A_t U_N^{t-s} A_s)\otimes(C_t\bar U_N^{t-s} C_s),\qquad
 \|P_t W^jP_s\|\le d_1 C_0^j/\sqrt N,
\]
by the physical fixed-power plane-comb entry estimate and norm one on the other leg. Thus with $H=\sqrt N/d_1\to\infty$, $T=\lfloor\log H/[4\log(2C_0)]\rfloor$, the original first-hit Volterra recursion gives short arrival bounds $\|B_{s,t}\|\le2H^{-3/4}$ through $T$, and norm at most one at all lengths. Nothing in that recursion requires the intermediate complement $I-P_t$ to factor. Consequently the weighted chronological proof of the complete moving cone (81211437) applies at this larger joint rank with **no bright deletion**: for any fixed $\epsilon>0$, all original records at fixed $m$ with $k\ge(1+\epsilon)m/T$ arcs have sum of products of block norms $\le2e^{-\epsilon m\log2/2}$; all records with $\ge40m(\log T)/(T\log H)$ short gaps ($\le T$) have norm sum $\le2e^{-8m\log T/T}$. Arbitrary bounded complex masks on complete first-arrival records are permitted, after summing original interiors. In the unanchored full trace, exact cyclic-root division by the total hit count bounds the normalized absolute bad-record mass by these bounds times $m\max_t\operatorname{rank}P_t/D$ (as in the critical moving theorem e6addbf3), independently of the moving calendar. The zero-hit word is separate. This proves native pruning for rank as large as $Nd_1=o(N^{3/2})$, and for any fixed $d_1\le N^{1/2-\eta}$ the horizon $T\asymp_\eta\log N$.

In particular for the stationary one-shore aperture $P=P_S\otimes I$ at a coordinate set $S$, the exact first-arrival block factorizes as $[P_S U_N((I-P_S)U_N)^{j-1}P_S]\otimes\bar U_N^j$. Even one site gives joint rank $N$ and the short-block norm is uniformly small through a logarithmic horizon. There is no identity bright obstruction for this detector (the full coincidence detector is structurally different and contains the invariant identity vector). This is a genuine norm property of the original complete returns, not a proof of disappearance of every contact.

## 2. Arbitrary two-aperture finite Haar covariance

For Haar $U\in U(N)$ and arbitrary deterministic complex matrices $A,B$ of size $N$, put $p_m(A)=\operatorname{Tr}((AU)^m)$, $m\ge1$. With $\lambda_j=(m-j,1^j)$ the single-cycle hook partitions, the exact finite covariance is
\[
 E_U p_m(A)\overline{p_n(B)}
 =\mathbf1_{m=n}\sum_{j=0}^{\min(m-1,N-1)}
         \frac{s_{\lambda_j}(AB^*)}{s_{\lambda_j}(I_N)} .      \tag{1}
\]
Indeed the single-cycle symmetric-function identity expands the power sum in hook Schur characters with signs $(-1)^j$. Matrix coefficient orthogonality for the finite polynomial irreps of the unitary group at degree $m$ applies to their polynomial matrix representations, also at singular $A,B$: the latter extend continuously as polynomial representations of all matrices, preserving products and adjoints when realized inside the unitary tensor Hilbert space. Thus the orthogonal irrep sum is $\operatorname{Tr}(\pi_\lambda(A)\pi_\lambda(B)^*)/\dim\lambda$; signs square to one. Common scalar rotation of $U$ (or different irrep degrees) removes all cross-clocks $m\ne n$. This is a direct companion of the exact one-port echo covariance (frozen `one_port_exact_haar_echo_and_native_fold_deficit.md`, SHA `877e39b3…`); no large-N Gaussian substitute is used.

If $A=Q_1,B=Q_2$ are two orthogonal projections, the nonzero eigenvalues of $Q_1Q_2$ are those of $Q_2Q_1Q_2$ restricted to $\operatorname{ran}Q_2$, i.e. the squares of the cosines of their principal angles, including 1 for the intersection. This follows by the block complementary determinant or similarity of nonzero product eigenvalues. Schur polynomials in (1) consequently give the exact covariance for apertures in arbitrary relative orientation, even noncommuting ones. For nested or commuting projections $Q_1,Q_2$, the product is the projection onto their intersection; this yields a particularly simple formula depending only on the intersection rank. The mixed covariance is an exact expectation for the same Haar $U$, not an independent redraw for the two apertures.

## 3. Closed finite formula and original canonical pulse at critical rank

Set $Q=I-P_S$ of codimension $r$, $1\le r\le N-1$, $L=N-r$. For a single shore opening $Q\otimes I$, the completely uncontacted compression of the original pair matrix $W$ has exactly $\operatorname{Tr}((QU)^m)\overline{\operatorname{Tr}(U^m)}$ as its trace, because compression can be extended by zero. The same trace for opening both shores with $Q\otimes\bar Q$ is $|\operatorname{Tr}((QU)^m)|^2$. In (1), $AB^*=Q$ for both comparisons, so the two Haar expected zero-hit traces are **identical** even though the monitored spaces are different. The hook dimension from Weyl's product gives, for $a=m-j$ and $0\le j<L$,
\[
 \frac{s_{(a,1^j)}(I_L,0^r)}{s_{(a,1^j)}(I_N)}=
 \frac{(L+a-1)!}{(N+a-1)!}\frac{(N-j-1)!}{(L-j-1)!}
 =\prod_{s=1}^r\frac{L-j-1+s}{L-j-1+m+s} .                    \tag{2}
\]
The term is zero for $j\ge L$. Hence the complete finite Haar zero-hit reference at every positive clock is
\[
 Z_{N,r}(m)=\sum_{k=\max(0,L-m)}^{L-1}
                 \prod_{s=1}^r\frac{k+s}{k+m+s}.              \tag{3}
\]
The exact full reference is $\min(m,N)$, so the complete signed **contact** reference equals $\min(m,N)-Z_{N,r}(m)$ (there is no approximation by a first selected encounter). This is consistent with the classical radial eigenvalue calculation of truncated Haar unitaries; we give (1)–(3) as a direct finite representation derivation and make no priority claim for the truncated-ensemble form factor itself.

For fixed integer $r\ge1$, Riemann sums at $m/N\to t>0$ give
\[
 N^{-1}Z_{N,r}(m)\longrightarrow\int_{(1-t)_+}^1 (x/(x+t))^r dx .        \tag{4}
\]
Convergence is uniform for $t$ in compact positive intervals because the integrand and moving lower boundary converge uniformly. At rank one, the finite formula is a harmonic-number difference $Z_{N,1}(m)=\sum_{k=\max(0,N-1-m)}^{N-2}(k+1)/(k+1+m)$; the exact contact limit for $t>1$ is $t\log(1+1/t)$. For the original tent $w(t)=16(1-4|t-3/2|)_+^2$, the exact Haar reference for the complete one-shore rank-$N$ contact sector is therefore
\[
 \lim_{N\to\infty}N^{-2}\sum_m w(m/N)E_{\rm Haar}\Delta_{m,Q\otimes I}
 =\int_{5/4}^{7/4}w(t)t\log(1+1/t)dt>2.03.                    \tag{5}
\]
For a rational certificate, $f(t)=t\log(1+1/t)$ has $f''(t)=-1/[t(t+1)^2]<0$, so $f$ lies above its endpoint chord. Symmetry of $w$ gives the lower bound $(4/3)[f(5/4)+f(7/4)]$. At the endpoints truncate $\log(1+x)$ after its 32nd alternating term, all rational; the resulting bound is $>203/100$. The direct numerical integral is approximately $2.0424097233$. A simpler positive bound follows from $t\log(1+1/t)\ge t/(1+t)\ge5/9$ and $\int w=8/3$. The full Haar limit is $8/3$, so the zero-hit and contact portions are individually macroscopic; deleting the latter is incorrect even for this simplest critical rectangle and even under the precise canonical clock weights. If $r=r_N\to\infty$ in any manner with $r_N\le N-1$, each product in (3) is bounded by $(N/(N+m))^{r_N}$, hence the whole expected exterior term divided by $N$ tends to zero uniformly on every compact positive clock band. Such openings can have $r_N=o(\sqrt N)$ and still change essentially the entire CUE reference, despite the true native short-return cone of §1.

This explicit Haar obstruction is for a one-shore position aperture (joint rank $N$ at $r=1$) or its two-shore analogue, **not** the full physical synchronous detector requiring equal positions at the same dates. The exact latter canonical-band Haar value is still open; the companion frozen compact obstruction 19780c0c proves nonvanishing for some compact band. These reference calculations do not assert that the actual native aperture has the same value as Haar. In particular neither short-wave physical entry flatness, the critical bright/dark cone, nor the entire matrix-log conservation yields the needed long-flight contact or unmarked $J_2$ asymptotic.

# Fixed seven-letter alphabet: exact two-generator caustic obstruction and transverse escape under the actual third observation

**Scope and result.** At the literal native coupling $\tau=10^{-80}$, residual alphabet $K=7$, and zero preceding cosets, the **first two** actual one-point observation groups restricted to the seven-point grid have finite 49-element orbits and a common singular invariant probability. Their unweighted average of invariant projections has norm exactly one even on centered $L^2(\mathbb T^2)$. This is an actual loss of the two-generator gap, not just an alias in comparison with the continuous group. By contrast the actual third generator at time $1/7$ sends almost every point, in arclength measure on *each* caustic circle below, outside their union. It destroys the constructed tube near-invariants asymptotically maximally for the overlap. Nothing here proves or disproves the full three-generator fixed-$K$ gap, charge support or unmarked BGS.

## 1. The ordinary physical symbol on the transformed caustics

Use the zero-coset physical maps of BGS-TRACE-1917 §1 (one shore):
\[
 A_0^s=T_{v_0}^s,\quad A_1^s=K_1 T_w^s K_1^{-1},\quad
 A_2^s=K_1K_2 T_{w_2}^s K_2^{-1}K_1^{-1},\qquad T_u^s z=z+sJu ,
\]
where $J(x,y)=(-y,x)$, $v_0=(0,1)$, $w=(-4,3)$, $w_2=(-24,17)$, and $K_i$ is the fixed signed time-$\tau$ Hamiltonian map for the $S^{-i}$-transformed symbol. The native ordinary (not raw unshifted) mixed symbol in the native frequency coordinates $(p,q)$ is
\[
 a=A(q)+D(q)\cos(2\pi p-\alpha_0),\qquad
 A(q)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100-1/10,
\]
\[
 r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)),\quad
 D(q)=r(q+1/2)/100=(1+\cos(14\pi q))(1-\cos(2\pi q))/100 .
\]
This is the maintained ordinary-symbol formula in
[native displacement caustics](native_displacement_caustics_sharp_classical_schatten_threshold.md) (there phase space is displayed in the order $q,p$). The labels with first coordinate $\pm1$ in TRACE1917 are the momentum harmonics. In first transformed coordinates put $P=(3,-2)=S^{-1}(1,0)$, $p=P\cdot z$, $q=w\cdot z$; $\det(P,w)=1$, so these are global torus coordinates. The Hamiltonian for $K_1$ is exactly $a(p,q)$ in them. At $q_j=(2j+1)/14$, $0\le j<7$, one has $D(q_j)=D'(q_j)=0$. Hence its vector field is tangent to the circle $C_j=\{q=q_j\}$, and the tangential speed is constant there: in these coordinates the signed vector field is $\pm(-a_q,a_p)/(2\pi)$. Thus $K_1$ restricts on each $C_j$ to a pure $p$-translation; it commutes *there* with $T_w^s$, another $p$-translation. In particular $A_1^s|_{C_j}=T_w^s|_{C_j}$ for every real $s$, exactly, not to first order. Also $A_0^{1/7}$ changes $q$ by $4/7$. Therefore the finite union $C=\bigcup_j C_j$ is preserved by $A_0^{1/7},A_1^{1/7}$ and their inverses. Their restrictions on $C$ are the respective bare translations; in $(p,q)$ their grid increments times seven are $(-3,4),(-1,0)$, of determinant four, a unit modulo seven. Every point of $C$ has exactly 49 points in its orbit under these two maps. Uniform measure on each such orbit and the equal mixture of the seven Haar circle measures are common invariant probabilities. An arbitrary fixed translation conjugacy of $A_1$ translates this two-generator construction intact, since $A_0$ commutes with translations.

## 2. Centered $L^2$ near-invariants at exactly $K=7$

For each $F=A_1^{m/7}$ and each circle, its coordinate expression in the order $(p,q)$ has derivative $\partial_p F_p=1$, $\partial_p F_q=0$ on $C_j$, by the exact translation restriction just proved. The derivative determinant is one by Hamiltonian area preservation. Consequently $\partial_q F_q=1$ there. Uniformly in $p,j,m$ (there are seven grid times), Taylor's theorem on a fixed neighborhood gives
\[
 F_q(p,q_j+x)= q_j+x+O(x^2)
\]
in the local lift; the inverse obeys the same estimate. Let $E_\epsilon=\{\operatorname{dist}(q,\{q_j\})<\epsilon\}$, for $\epsilon<1/14$; write $m_\epsilon=|E_\epsilon|=14\epsilon$ for normalized torus Haar measure. This tube is fixed exactly by $A_0^{m/7}$. Its symmetric difference with the image by any $F=A_1^{m/7}$ has area $O(\epsilon^2)$: for a point inside the tube to exit, $\epsilon-C'\epsilon^2\le |x|\le\epsilon$ is necessary, and the inverse gives the same estimate on entering area. Thus the centered unit vectors
\[
 f_\epsilon=(\mathbf1_{E_\epsilon}-m_\epsilon)/\sqrt{m_\epsilon(1-m_\epsilon)}
\]
satisfy $\max_{i=0,1;m}\|f_\epsilon\circ A_i^{m/7}-f_\epsilon\|_2=O(\sqrt\epsilon)$. In particular the norm of $(\Pi_0+\Pi_1)/2$ on the centered space is one, with $\Pi_i=7^{-1}\sum_{m=0}^6(\cdot)\circ A_i^{m/7}$: each projection moves these vectors by $o(1)$ and its norm is at most one. This calculation uses relative tube volume, not a purported implication from existence of a measure-zero invariant set alone. It does not assert an exact nonconstant invariant $L^2$ vector. Embedding $f_\epsilon$ in one coordinate also rules out a centered two-generator gap for the diagonal action on any fixed product with a constant spectator.

## 3. The actual third generator moves almost all of every circle outside the union

Let $P_2=S^{-2}(1,0)=(17,-12)$; $\det(P_2,w_2)=1$ and $w=4P_2+3w_2$. Write $\mathcal B_i$ for the signed one-shore Hamiltonian vector field generating $K_i$ (the sign is shared, and is irrelevant to the absolute coefficient estimate). For $s=1/7$, putting $C_*=K_1K_2$, the native flow estimates of TRACE1917 §1 give on the periodic lift
\[
 A_2^s z=z+sJw_2+
       \tau\big[(\mathcal B_1+\mathcal B_2)(z+sJw_2)-(\mathcal B_1+\mathcal B_2)(z)\big]+R(z),
 \qquad \|R\|_\infty\le1000M^3\tau^2,\quad M=10^{16}.                 \tag{1}
\]
Indeed $C_*=\mathrm{id}+\tau(\mathcal B_1+\mathcal B_2)+E$, with $\|E\|_\infty\le200M^3\tau^2$ by the two individual flow expansions and a single Lipschitz composition; $\|C_*^{-1}-\mathrm{id}\|_\infty\le2M\tau$. Subtract $C_*(C_*^{-1}z)=z$ from $C_*(C_*^{-1}z+sJw_2)$; replacing $C_*^{-1}z$ by $z$ in the leading difference costs at most $8M^2\tau^2$, and the two $E$ terms at most $400M^3\tau^2$.

Along $C_j$, $w\cdot\mathcal B_1(z)=0$; also $w\cdot Jw_2=-4$, so $z+sJw_2$ lies in another caustic circle and $w\cdot\mathcal B_1(z+sJw_2)=0$. Parametrize $C_j$ by $z=z_j+tJw$, $0\le t<1$ (primitive $w$). The Fourier label $l=aP_2+bw_2$ of the second symbol, with native coefficients $c_{(a,b)}$, has $t$-frequency
\[
 l\cdot Jw=4b-3a,\qquad l\cdot Jw_2=-a,\qquad w\cdot Jl=3a-4b.
\]
Only $a=\pm1$ survive the translation difference. At $t$-frequency $-3$ exactly $(a,b)=(1,0)$ contributes: $a=-1$ would require $4b=-6$. The ordinary native coefficient has modulus $|c_{(1,0)}|=1/200$. Hence for each $j$ the modulus of that Fourier coefficient of the scalar $w$-displacement in (1), after subtraction of the bare constant, is at least
\[
   \tau\,3|e^{2\pi i/7}-1|/200-5000M^3\tau^2
       \ \ge\ \tau\,12/(7\cdot200)-5000M^3\tau^2\ >\ \tau/200.       \tag{2}
\]
We used that the vector-field Fourier coefficient has modulus $|Jl|\,|c_l|$ with our $(2\pi)^{-1}$ convention, and the possible basepoint phase is harmless. In particular the restriction $q(A_2^s z)$ to each $C_j$ is nonconstant as a map to the circle: its lift minus a constant has the nonzero coefficient (2). The map is real analytic (finite trigonometric-polynomial vector fields and their fixed-time flows). For each $q_{j'}$ the analytic function $e^{2\pi i q(A_2^s z)}-e^{2\pi i q_{j'}}$ on $C_j$ is not identically zero; its zero set on that circle has measure zero. Thus normalized arclength-almost every point of each $C_j$ escapes the *entire* union $C$ in this one third-observation step.

In particular $\langle f_\epsilon,f_\epsilon\circ A_2^{1/7}\rangle\to0$, and their squared displacement tends to two. Indeed parametrize the tube by the seven copies of $(p,q_j+\epsilon y)$, $|y|<1$. At almost every $p$ on each circle the limit image is outside $C$ at a strictly positive distance, so for each fixed $y$ the indicator of its membership in $E_\epsilon$ eventually vanishes by continuity. Dominated convergence gives $|E_\epsilon\cap(A_2^{1/7})^{-1}E_\epsilon|/m_\epsilon\to0$. Centering gives the asserted overlap. This rules out using these particular tube states or the circle-Haar mixture against the **three**-observation problem. The zero-measure conclusion alone does not exclude every singular atomic orbit of the three-generator group and does not prove a three-generator gap.

**Boundary and dependencies.** The individual caustic circles and ordinary symbol are from the maintained displacement-caustic theorem; exact transformed observation maps, coefficient normalization and flow bounds are from TRACE1917 §1. The new conclusions concern their seven-grid permutation, exact joint 49-point orbits, centered tube near-invariance, and demonstrable third-observation transverse escape. Companion finite/Lean checks verify the coordinate, support, coefficient-margin and orbit arithmetic, not the analytic Taylor/ODE argument or a full quantum norm gap.

## 4. Consequence for the true two quantum observations on the traceless adjoint tape

Let $N$ run over odd multiples of seven, $h=N/7$, $D_0=Z=W_{v_0}$, $D_{-i}=U_N^{-i}Z U_N^i$ for $i=1,2$ with the literal $U_N$. On the normalized Hilbert--Schmidt space of a single adjoint tape put
\[
 V_{i,N}(m)X=\operatorname{Ad}(D_{-i}^{hm})X,\qquad
 \Pi_{i,N}=\tfrac17\sum_{m=0}^6 V_{i,N}(m),\qquad i=0,1,2 .
\]
These are the zero affine phase, zero preceding coset observations, not the full three-step monitor. There are unit traceless $X_N$ **exactly in** $\operatorname{ran}\Pi_{0,N}$ such that
\[
 \max_m\|V_{1,N}(m)X_N-X_N\|_{\rm HS,n}\longrightarrow0,\qquad
 |\langle X_N,V_{2,N}(1)X_N\rangle_{\rm HS,n}|\longrightarrow0.       \tag{3}
\]
In particular $\lim_{7\mid N,\ N\ {\rm odd}}\|\Pi_{1,N}\Pi_{0,N}\|_{\{\operatorname{tr}=0\}}=1$ and the same is true of the norm of $(\Pi_{0,N}+\Pi_{1,N})/2$ there.

Indeed $f_\epsilon$ depends only on $q$ and is $1/7$-periodic and centered. Approximate it to any prescribed $L^2$ error by a normalized, mean-zero trigonometric polynomial $p_\epsilon(q)$ using only modes $7b$, for example by its one-dimensional partial Fourier sums. For fixed such polynomial, $X_{N,\epsilon}=Q_N p_\epsilon$ is exactly unit in normalized HS norm and traceless for all sufficiently large $N$, by Weyl orthogonality and no collisions or scalar alias among its finitely many labels $7b w$. Also each mode exactly commutes with $D_0^h$ since its commutator phase is $e^{2\pi i h\det(v_0,7bw)/N}=1$. For this fixed polynomial and each of the finitely many $i,m$, the exact fixed-product Egorov comparison in TRACE1917 §1, §4 and its underlying one-shore all-power estimate transfers the classical displacement and scalar product to the limit quantum normalized HS displacement and scalar product. In fact $V_{i,N}(m)$ is a fixed finite number of kicks conjugating the **exact** grid translation $hm/N=m/7$; no long-time Egorov is needed. The fixed smooth transported symbols have limiting HS pairings equal to Haar $L^2$ pairings; the possible opposite pullback convention only inverts the group element, which leaves a displacement norm or the modulus of its autocorrelation unchanged. First choose $\epsilon_l\downarrow0$ and polynomial errors $\to0$; unitarity transfers §§2–3 to these smooth tests. Then choose increasing $N_l\to\infty$ so that for *all* odd multiples $N\ge N_l$ of seven the finite list of fixed-polynomial comparison errors is at most $1/l$ and all exact assertions above apply. Set $X_N=X_{N,\epsilon_l}$ for $N_l\le N<N_{l+1}$. This proves (3) and both norm limits by the contraction property. It is not a statement of any explicit convergence rate, exact nonconstant commutant, three-observation norm limit, physical broad aperture, or deterministic BGS.

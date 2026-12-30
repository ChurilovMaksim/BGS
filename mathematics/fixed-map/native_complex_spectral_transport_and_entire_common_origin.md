# Complex spectral transport at the literal kick: common-origin flatness through nonnormality

**Physical result.** On the native tower let $U=U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, and for a **complex** microscopic displacement set $S(h)=e^{ihA_N/N}U$. Thus the original coupling moves by $h/N^2$; for nonreal $h$ this is a genuinely nonunitary perturbation. Keep algebraic multiplicities including at exceptional points. If an eigenvalue is $e^{2\pi i\zeta/N}$, its unfolded position belongs to $\mathbb C/(N\mathbb Z)$: its imaginary coordinate is **minus** its log-modulus times $N/(2\pi)$. Write $d_N$ for the minimum horizontal-periodic Euclidean distance. For all $|h|\le H_N=o(\sqrt{\log N})$ there is a matching of the $N$ whole complex positions with the actual unchanged eigenangles $a_j$ such that, uniformly,
$$
 \left(\frac1N\sum_{j=1}^N d_N(\zeta_j(h),a_j)^2\right)^{1/2}
 \le C\left(\frac{|h|}{\sqrt{\log N}}+
                    \frac{|h|^2\log N}{N}\right).                       \tag{1}
$$
In fact the estimate holds up to each fixed multiple of $\sqrt{\log N}$, but then does not imply microscopic collapse at the endpoint. The matching can depend on $h$; this is not an analytic label continuation through nonnormal collisions.

For one **same** uniform origin $s\in[0,N)$, put $\mathcal X_N(h)=\sum_{j,k}\delta_{\zeta_j(h)-s+kN}$, a local point measure in the complex plane. Every deterministic $h_N=o(\sqrt{\log N})$, both real and nonreal, gives the same subsequential weak local laws as $\mathcal X_N(0)$; in fact the two observations are close in common-origin probability. There is also a simultaneous assertion: for any fixed compact $K\subset\mathbb C$ and any metric inducing the vague topology on locally finite counting measures on the plane,
$$
 \sup_{h\in K} d_{\rm vague}\big(\mathcal X_N(h),\mathcal X_N(0)\big)
                  \longrightarrow 0\quad\hbox{in probability}.          \tag{2}
$$
This covers bounded complex choices made **after** seeing the origin, without a prior weak-limit hypothesis.

For a fixed entire test $\phi$ with smooth compactly supported Fourier transform define the complex observable $Z_N(h)=\sum_{x\in\mathcal X_N(h)}\phi(x)$. The modulated squared sinc pulse $\phi(x)=e^{3\pi i x}\operatorname{sinc}^2(\pi x/4)$ is included although its Fourier transform is triangular rather than smooth. For every fixed compact $K$ and fixed integer $r\ge1$,
$$
 \mathbb E_s\sup_{h\in K}|Z_N(h)-Z_N(0)|
  +\mathbb E_s\sup_{h\in K}|\partial_h^r Z_N(h)|
          =O_{K,\phi,r}\big((\log N)^{-1/2}\big).                       \tag{3}
$$
Finite families of tests, parameter derivatives, and bounded complex spatial translates may be used together. In particular any weak scalar pulse limit gives a weak limit of its whole compact-open complex response, the same random constant, even if its canonical second moment diverges. We do **not** infer $L^2$ response, universal local statistics, a native energy ceiling, or the absence of individual exceptional levels without further input.

## A dimension-free nonnormal matching estimate near a unitary

Write $\|B\|_2^2=N^{-1}\operatorname{Tr}B^*B$, reserving unadorned norm for the operator norm. Let $W$ be any complex matrix with $\|W-U\|\le1/2$, where $U$ is unitary, and put $\delta=\|W-U\|_2$. All singular values $\sigma_j\in[1/2,3/2]$, and every eigenvalue $\lambda_j$ has modulus in the same interval, including for a defective matrix. Take a unitary Schur basis of $W$ (no eigenbasis of it is assumed), and in that basis set $V=\operatorname{diag}(\lambda_j/|\lambda_j|)$. This unitary matches its own Schur diagonal to the genuine complex eigenvalues. The determinant identity $\sum\log|\lambda_j|=\sum\log\sigma_j$, $r\ge1+\log r$, and Taylor's bound $x^2-1-2\log x\le5(x-1)^2$ on the interval give
$$
 \begin{aligned}
 \|W-V\|_2^2
 &=N^{-1}\big(\textstyle\sum \sigma_j^2+N-2\sum|\lambda_j|\big)\\
 &\le N^{-1}\textstyle\sum(\sigma_j^2-1-2\log\sigma_j)\\
 &\le5N^{-1}\textstyle\sum(\sigma_j-1)^2\le5\delta^2 .                 \tag{4}
 \end{aligned}
$$
The last inequality follows from $\Re\operatorname{Tr}(U^*W)\le\sum\sigma_j$ by a singular value decomposition. The squared diagonal radial errors $N^{-1}\sum(|\lambda_j|-1)^2$ are part of the squared Schur norm on the left. The two **unitaries** $U,V$ admit a matching with mean squared chordal error at most $\|U-V\|_2^2\le(1+\sqrt5)^2\delta^2$: in their spectral bases the doubly stochastic matrix of squared overlaps gives this cost, and its permutation decomposition contains a permutation with no larger cost. This is the normal Hoffman--Wielandt bound, not its generally invalid direct application to $W$. For matched phases, the shortest angular distance in radians is at most $\pi/2$ times the unit chord. Also $|\log|\lambda_j||\le2||\lambda_j|-1|$. Combining the horizontal and vertical bounds and multiplying by $N/(2\pi)$ proves
$$
 \min_{\rm match}\left(N^{-1}\sum_jd_N(\zeta_j,a_j)^2\right)^{1/2}
                         \le 2N\delta .                                 \tag{5}
$$
All eigenvalues and singular values were counted with multiplicity; no condition number of eigenvectors, spectral gap, or perturbative derivative of a nonnormal eigenvalue appears.

## Remove the operator coboundary by genuine similarity

More generally, let $A=A_N$ be any complex matrix with $\|A\|\le M$ (not necessarily normal), $U$ unitary, $D(C)=UCU^{-1}$, and for $T\ge1$ set
$$
 A_T=T^{-1}\sum_{r=0}^{T-1}D^r A,\qquad
 B=\sum_{r=0}^{T-2}(1-(r+1)/T)D^r A,\qquad C=A-A_T .
$$
Then $(1-D)B=C$ by telescoping, $\|C\|\le2M,\ \|B\|\le MT$. Put $t=ih/N$. The matrix $e^{tA}U$ is exactly similar to
$$
 \begin{aligned}
 W&=e^{-tB}(e^{tA}U)e^{tB}
     =[\,e^{-tB}e^{tA}e^{t(B-C)}\,]U\\
  &=[\,I+t A_T+\mathcal E\,]U,\qquad
 \|\mathcal E\|\le C_0 |t|^2 M^2 T\,e^{C_0 |t|M T}.                  \tag{6}
 \end{aligned}
$$
The constant $C_0$ is absolute. For the stated single power of $T$, write the bracket as $e^{-tB}(e^{tA}-I)e^{t(B-C)}+e^{-tB}e^{t(B-C)}$. In the first summand replace $e^{tA}-I$ by $tA$ and the surrounding factors by identities: the error is bounded as in (6) by $\|e^X-I\|\le\|X\|e^{\|X\|}$ and the second-order exponential remainder. For the second summand integrate the exact derivative $-e^{-vB}C e^{v(B-C)}$ along the straight segment from zero to $t$, and replace both surrounding factors by identities with the same error. The surviving linear term is $t(A-C)=tA_T$. This handles complex $t$, noncommuting matrices and $T=1$. In particular $\|W-U\|\le |t|M+\|\mathcal E\|$, whereas $\|W-U\|_2\le |t|\|A_T\|_2+\|\mathcal E\|$. Once the first bound is at most $1/2$, (5) proves the **finite** normalized matching bound
$$
 2|h|\|A_T\|_2 + C_1\frac{|h|^2M^2T}{N}\,
                  e^{C_1 |h|MT/N}.                                     \tag{7}
$$
One may subtract a scalar mean from $A$ provided the known common complex scalar shift is then restored. For a nonreal displacement times the mean, a vertical shift cannot be discarded by a horizontal origin.

At native $T=\lfloor\kappa\log N\rfloor$ with fixed safe $\kappa>0$, the actual centered smooth kick has $\|A_T\|_2^2\le(\sigma_g^2+o(1))/T$. This is the physical trace/Ehrenfest estimate in TRACE416/420 and in the full physical-current companion, not a random matrix hypothesis: the operator squared trace reduces by logarithmic Egorov to the mean squared classical $T$-step average with summable correlations. Averaging the forward rather than backward adjoint gives the same Hilbert--Schmidt norm by conjugating the sum and reversing its order. Its parameter origin here is the fixed literal $U$. Substituting it into (7) proves (1). In particular the *physical displacement* scale in (1) is $o(\sqrt{\log N}/N^2)$, not a change of strength $h/N$. Only this inserted norm estimate is native; (4)--(7) are finite general statements.

## Scalar, complex spectral and whole-field consequences

For a compact smooth planar test $f$, integrate its horizontally translated difference over one common uniform origin, summing every periodic image. With $d$ a chosen shortest matched horizontal displacement and $v=\Im\zeta$,
$$
 \int_{\mathbb R}|f(x+d,v)-f(x,0)|\,dx
 \le |d|\sup_y\|\partial_x f(\cdot,y)\|_1
      +|v|\sup_y\|\partial_y f(\cdot,y)\|_1 .
$$
Thus the expected absolute difference of the two test sums is bounded by a fixed constant times the RMS matching cost. Tightness on each horizontal compact follows also just from the expected projected first intensity being exactly one. This proves the claimed conclusion for independent deterministic moving $h_N$. There is no assumption of real or normal perturbed spectra.

Fix next a complex parameter compact and a bounded neighborhood. For every eigenvalue, $|\Im\zeta|\le |h|M/(2\pi)$, by the operator norm bounds on $S(h)$ and its inverse. For the entire tests of the statement, $\sup_{|v|\le V}\|\phi'(\cdot+iv)\|_1<\infty$ for each finite $V$; for the sinc pulse both the function and derivative are $O_V((1+|x|)^{-2})$ on this strip. The preceding horizontal/vertical integral comparison now proves the same $O(1/\sqrt T)$ estimate for the mean absolute entire pulse difference at each complex $h$ in the neighborhood. The function $Z_N(h)$ is entire in the physical parameter despite possible eigenvalue branching: periodizing the entire spatial test gives the **finite** Fourier sum with coefficients $\widehat\phi(m/N)\operatorname{Tr}S(h)^m/N$, including negative $m$ via the entire inverse, and factors $e^{-2\pi ims/N}$. This holds on complex spatial arguments by analytic continuation of the absolutely locally uniform periodization. The compact sub-mean estimate for analytic functions bounds the supremum of $|Z_N(h)-Z_N(0)|$ on $K$ by a constant times its area integral on the neighborhood. Take expectation and apply Cauchy's derivative estimate on nested neighborhoods to obtain (3). For complex spatial translates use the same sub-mean argument in that variable also. A simpler direct proof of (3) alone uses a smooth Fourier cutoff equal to one on the entire bounded **coupling** frequency interval of the original finite single-shore pulse (for the physical selfadjoint $A$); its translates from real to complex parameter have uniformly Schwartz kernels. Convolution of the real common-origin RMS increment and the uniform real first-moment bound gives the same conclusion. This elementary alternative does not identify a full nonnormal complex point measure.

To prove the simultaneous result (2), put $V=M\sup_{h\in K'}|h|/(2\pi)$ on a bounded open neighborhood $K'$ containing $K$ in its interior. All poles for these parameters lie in $|\Im w|\le V$. For $\Im z>V$ use the ordinary microscopic score
$$
 \begin{aligned}
 H_N(h,z)&=\frac{\pi}{N}\sum_j
              \cot\frac{\pi(\zeta_j(h)-s-z)}{N}\\
 &=\frac{i\pi}{N}\operatorname{Tr}[(I+C_z)(I-C_z)^{-1}],\qquad
 C_z=e^{2\pi i(s+z)/N}S(h)^{-1}.
 \end{aligned}
$$
It is holomorphic in $h$ on this neighborhood by $\|C_z\|<1$. For this fixed $z$ the $L^1$ norm on one horizontal period of the spatial derivative of its single-site cotangent is
$$
 \frac{\pi^2}{N\,\sinh(\pi(\Im z-v)/N)\cosh(\pi(\Im z-v)/N)}
 \le \frac{\pi}{\Im z-V}.
$$
This follows by integrating $1/(\sin^2 t+\sinh^2 c)$ over one period; the same bound applies during the straight vertical interpolation from 0 to $v$. The common-origin integration and (1) therefore bound $\mathbb E_s|H_N(h,z)-H_N(0,z)|$ by $O_{K',z}(1/\sqrt T)$. The holomorphic sub-mean argument upgrades this to the expectation of the **supremum** over $h\in K$. It holds jointly for any finite list of high probes.

Here are the compactness details needed to go from high probes to a whole locally finite zero set even if the complex parameter is chosen after seeing $s$. Take a fixed $z_*=iY$, $Y>V+1$. Positivity at this high probe and the cotangent partial fractions give
$$
 \Im H_N(h,iY)=\sum_{w\in\mathcal X_N(h)}
         \frac{Y-\Im w}{(\Re w)^2+(Y-\Im w)^2}
 \ge c_{Y,V}\sum_{w\in\mathcal X_N(h)}(1+(\Re w)^2)^{-1}.              \tag{8}
$$
At the reference parameter the left side has expectation exactly $\pi$ by the uniform origin. The preceding uniform high-field difference thus makes the total mass on the right tight simultaneously in $h\in K$. Given **any measurable** bounded choice $h_N(s)\in K$, extract joint subsequential weak limits of the weighted finite measures $(1+(\Re w)^2)^{-1}\mathcal X_N(h_N)$ and their reference versions on $[-\infty,\infty]\times[-V,V]$. Tightness of their masses suffices on this compact space. On its interior in the horizontal coordinate, removing the weight gives locally finite counting measures $X,X'$ with multiplicity. For a fixed high $z$, the exact finite compensated score equals
$$
 H_N(h,z)-H_N(h,z_*)=
 \sum_{w\in\mathcal X_N(h)}[(w-z)^{-1}-(w-z_*)^{-1}].
$$
The summand times $1+(\Re w)^2$ is continuous on the compactification, extending to **the same value $z-z_*$** at both horizontal infinities uniformly for $|\Im w|\le V$. This just uses its second-order expansion at large real part. Thus the limit score increment is the meromorphic function
$$
    \sum_{w\in X}[(w-z)^{-1}-(w-z_*)^{-1}]+\beta(z-z_*),              \tag{9}
$$
where $\beta\ge0$ is any mass that escaped to the two added faces; likewise for $X'$. The series is locally uniformly convergent away from its locally finite poles by its finite weighted mass. The common-origin high-field comparison implies (9) agrees for both limits almost surely on a fixed countable dense subset of the open high half-plane. Analytic uniqueness then extends the equality away from the union of their poles: the plane minus a locally finite set is connected. The poles and their residues determine $X=X'$ exactly, including possible multiplicities; an escaping affine term cannot hide an extra pole. This proves vague distance tends to zero in probability for every such measurable choice. The finite multisets vary continuously in $h$ in the vague topology (circle-log coordinates are taken periodically and invertibility excludes a zero eigenvalue). A finite-dimensional multiset of polynomial roots is continuous, even at collisions. A countable dense subset of $K$ consequently gives measurable almost-maximizing choices for the distance in (2). The preceding result for every measurable choice proves (2). This simultaneous assertion is on **fixed** parameter compacts; no uniform-after-origin assertion on the entire growing subcritical window is inferred.

**Controls, relations and limits.** The use of a unitary comparator in (4) matters. The classical Hoffman--Wielandt theorem applies only to the normal pair $U,V$; see [Hoffman--Wielandt 1953](https://doi.org/10.1215/S0012-7094-53-02004-3). For arbitrary normal reference vs nonnormal perturbations general dimension-dependent phenomena are already documented by [J.-G. Sun 1996](https://doi.org/10.1016/0024-3795(94)00354-8). No unrestricted matrix perturbation estimate or literature priority for unitary stability is asserted. For a noncentered scalar generator $A=cI$, all unfolded complex eigenvalues move by $hc/(2\pi)$; at nonreal $hc$ a stationary local law can notice the vertical shift. For an involution $U$ anticommuting with a Hermitian $A$, $(e^{ihA/N}U)^2=I$ for all complex $h$: it may be highly nonnormal although its spectrum is actually fixed. A pure bound on radial drift cannot control angles, as even a scalar unitary rotation shows. Spectral closeness does not control eigenvectors, individual extreme levels, Jordan lengths, or pseudospectra. At real parameters compare prior TRACE416/420 and stronger multi-symbol TRACE2251. TRACE789 treats complex coupling for long physical traces, and the full physical-current companion controls pressure/Schur moments, including radial moduli and squared trace budgets; those are not (1) or the common-origin simultaneous **planar pole process** (2). The single-positive-window excess companion requires a benchmark and saturated second moment for full canonical $L^2$ response, which (3) does not replace. The actual BGS weak law and the canonical signed remainder remain open.

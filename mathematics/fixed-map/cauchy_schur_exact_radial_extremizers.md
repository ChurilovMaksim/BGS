# Exact all-radius clock extremizers, via a Cauchy determinant and a Schur function

**Registry:** BGS-TRACE-1847. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Let $N\ge1$, let $z_a$ be unit complex numbers counted with multiplicity, and let $q$ be their number of distinct values. Set $p_m=\sum_{a=1}^N z_a^m$, $E(r)=\sum_{m\ge1}r^m|p_m|^2/m$ for $0<r<1$, and $L_j(r)=-(N^2/j)\log(1-r^j)$. Then
\[
 E(r)\ \ge\ L_q(r)\ \ge\ L_N(r),                                           \tag{1}
\]
and if $p_1=\cdots=p_{K-1}=0$, $1\le K\le N$, then simultaneously
\[
 E(r)\ \le\ L_K(r).                                                         \tag{2}
\]
Equality in the first inequality of (1) at **one** interior radius holds exactly for the equally weighted regular $q$-clock (up to rotation). Equality in (2) at one radius holds exactly for the equally weighted regular $K$-clock. For ordinary integer multiplicities this requires $q\mid N$ or $K\mid N$, respectively. In (1), the comparison $L_q\ge L_N$ is strict if $q<N$. A gap longer than the number of distinct atoms is impossible. For arbitrary **positive real** masses of total $N$ and any finite support size $q$, the support-dependent lower bound $E\ge L_q$ and gap-dependent upper bound $E\le L_K$ still hold, with the same equality statement omitting divisibility. The extra comparison $L_q\ge L_N$ requires $q\le N$; it is automatic for ordinary integer multiplicities, not for unconstrained real weights. For example, two antipodal weights $1/2,1/2$ of total $N=1$ have $E=L_2<L_1$.

## Exact lower bound by a finite Cauchy Gram identity

Write $w_1,\ldots,w_q$ for the distinct values, and $a_j>0$ for their masses, $\mathbf1^* a=N$. For $s\in(0,1)$ put $G_{jl}=(1-s w_j\overline{w_l})^{-1}$ and $D=\operatorname{diag}(w_j)$. The geometric expansion gives $G\succ0$: the first $q$ powers in its Gram series already yield a nonsingular Vandermonde matrix. The following identity is exact:
\[
 G-\mathbf1\mathbf1^*=sD G D^*,\qquad
 \mathbf1^*G^{-1}\mathbf1=1-s^q.                                           \tag{3}
\]
Indeed $\det(G-\mathbf1\mathbf1^*)/\det G=s^q$ by the first identity and $|\det D|=1$, while the rank-one determinant lemma gives the same ratio as $1-\mathbf1^*G^{-1}\mathbf1$. This proves the second formula. Weighted Cauchy--Schwarz between $G^{1/2}a$ and $G^{-1/2}\mathbf1$ now yields
\[
 N^2+\sum_{m\ge1}s^m|p_m|^2=a^*Ga\ge {N^2\over1-s^q}.
\]
Subtract the zero-frequency term and integrate from $s=0$ to $r$ with measure $ds/s$. The nonnegative series permits termwise integration, and the right side is the corresponding geometric-series integral. This proves (1); $s^j/(1-s^j)$ decreases strictly in each positive integer $j$. If there is equality at even one $r>0$, the nonnegative continuous integrand difference vanishes throughout $(0,r)$; equating convergent Taylor coefficients gives $p_m=0$ for $1\le m<q$ and $|p_q|=N$. In particular the $w_j^q$ agree (equality in the triangle inequality with strictly positive masses), hence the $q$ distinct atoms form a rotated regular $q$-clock. Discrete Fourier inversion of the vanishing lower moments gives equal masses. Conversely such a clock has $|p_m|=N\mathbf1_{q\mid m}$ and attains equality identically.

## Exact upper bound for a missing harmonic prefix

Let $\mu=N^{-1}\sum a_j\delta_{w_j}$ and $\nu=\mu*\widetilde\mu$ on the unit circle, where $\widetilde\mu$ is the image under inversion. Its moments $c_m=|p_m/N|^2$ are real and nonnegative. The analytic function
\[
 H(z)=\int {1+z w\over1-z w}\,d\nu(w)=1+2\sum_{m\ge1}c_m z^m
\]
has positive real part for $|z|<1$. Thus $f=(H-1)/(H+1)$ maps the disk to itself and vanishes to order at least $K$ under the prefix assumption. Apply the Schwarz lemma to $f$, divide out its zero at the origin and use the analytic disk bound on the resulting function. Iterating $K$ times gives $|f(z)|\le|z|^K$ (an identically zero function is harmless at any stage). At $0<s<1$, $H(s)\ge1$ is real, so
\[
 \sum_{m\ge1}s^m|p_m|^2\le N^2 {s^K\over1-s^K}.
\]
Integration proves (2). Equality at a positive radius once again forces identity on a real interval and coefficient equality; $|p_K|=N$ gives support on a coset of the $K$-clock, and Fourier inversion through $K-1$ makes every one of its $K$ masses equal, with no missing sites. The converse is direct. Monotonicity of $L_j$ and the two inequalities give $q\ge K$.

## Simplicity, sharpness and the real native zero carrier

If $K\mid N$, the upper bound is the **exact supremum** over simple configurations with the indicated zero prefix at any fixed $r$. When $N=K$ the clock attains it; when $N>K$, take $N/K$ complete regular $K$-clocks with distinct rotations tending to the same angle. All prefix moments stay zero and $E(r)$ tends to $L_K(r)$ by dominated convergence at the fixed $N,r$. Strict attainment in that simple case is impossible. When $K\nmid N$, the compact set of *all* configurations (allowing ties) with this prefix is nonempty (contains the $N$-clock), and absolute uniform convergence of the series gives a continuous objective. Equality is impossible by divisibility, so even the maximum on this larger set is strictly less than $L_K(r)$. No uniform relative gap in this strict comparison is claimed. The previous prefix-equivalence result gives the sharp asymptotic order for every $K,N$ at $r=e^{-\theta/N}$, including all nondivisible cases.

On the actual fixed tower with simple spectrum, (1) gives the explicit sharp universal lower floor $E(e^{-\theta/N})\ge -N\log(1-e^{-\theta})$ for each fixed $\theta>0$. By TRACE-1548 and the real antiunitary symmetry stated in the prefix-equivalence companion, the native static exterior obeys
\[
 -\log\det(I-e^{-\theta/N}W)\ge -N\log(1-e^{-\theta})-O_\theta(N/\log N).
\]
This is a lower bound for the real negative log determinant at one particular interior scale. Neither saturation nor the missing upper $O(N)$ for the native spectrum nor any native gap distribution is proved. The extra zero prefix in (2) is a comparator hypothesis; the native traces do not generally vanish.

**Prior work and attribution.** Regular polygons minimize completely monotone potentials of squared chordal distance on the circle at fixed cardinality (equivalently, absolutely monotone potentials expressed in the inner product); the simple-spectrum lower bound is consistent with this classical universal-optimality theory; the off-diagonal potential here is $-\tfrac12\log((1-r)^2+r|z-w|^2)$, completely monotone in squared distance after adding a harmless constant on the compact domain. See H. Cohn and A. Kumar, *Universally optimal distribution of points on spheres*, [original research](https://arxiv.org/abs/math/0607446). No novelty is claimed for universal optimality, the rank-one determinant lemma, or the Schwarz lemma. In the present research corpus the ordinary integer-multiplicity order-$N$ clock lower floor already follows by integrating the finite Abel floor of TRACE-007 and the exact fixed-width floor of TRACE-1138, including clock equality as stated there; TRACE-1219 explicitly records those antecedents. The added scope here is the positive weighted support-size bound and the exact missing-prefix upper bound with its equality and divisibility conditions, with self-contained Cauchy and Schur arguments; this focused source check is not a blanket claim of priority for finite moment extremality.

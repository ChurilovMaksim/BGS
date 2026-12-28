# Brownian logarithmic-resolution law of the actual nonabelian curvature

Fix a sufficiently large physical level $N=41^n$, with the literal kick $10^{-80}$, true dual Bloch bundle over the dual two-torus, and genuine stable and unstable connection. The projective curvature is a distribution with values in the real Euclidean adjoint bundle $\mathfrak g=\mathfrak{pu}(N)\simeq\mathfrak{su}(N)$, with any fixed invariant real Hilbert norm. Equivalently we use its faithful inner-superoperator realization on $\operatorname{End}(E)$ with the induced Hilbert norm. Curvature is anti-Hermitian in the self-adjoint-generator convention below. Write $\lambda=3+2\sqrt2$. For clarity take a standard fixed smooth compactly supported, nonnegative, unit-mass flat convolution $J_\ell$ at scale $\ell$, with $\|\nabla J_\ell\|_{L^1}\le C/\ell$. It uses the actual locally constant-unitary transition maps and therefore acts intrinsically. Its kernel is not an arbitrary sequence of approximate identities with unspecified effective scale.

**Theorem.** There is $0<\sigma_N<\infty$ such that at a Haar-distributed **base point** the norm of the smoothed projective curvature $\mathcal C$ satisfies
$$
 \frac{\|J_\ell\mathcal C(b)\|}{\sqrt{2\log_\lambda(1/\ell)}}
 \ \Longrightarrow\ \sigma_N\,\chi_{N^2-1}\qquad (\ell\downarrow0).       \tag{1}
$$
All positive finite moments converge to the corresponding moments of the displayed law. In particular at every fixed $0<p<\infty$ its spatial $L^p$ (quasi-)norm is asymptotic to $\sigma_N(\mathbb E\chi_{N^2-1}^p)^{1/p}\sqrt{2\log_\lambda(1/\ell)}$, not merely unbounded. The same holds for the curvature of the smooth connection with coefficients $J_\ell K_i$. This is an actual smoothed curvature law, not central-limit randomness of the fixed twist-zero eigenvalues.

More strongly, for $0\le t\le T<\infty$ linearly interpolate the smoothed fields at integer $m=\lfloor Mt\rfloor$ with scales $\ell_m=\lambda^{-m}$, using any fixed coarse convention at $m=0$. In a projective frame sampled with Haar measure **once**, at the same Haar base point for all $m$, the interpolated process
$$
           (2M)^{-1/2}\,(J_{\lambda^{-m}}\mathcal C)(b)
$$
converges in law in $C([0,T],\mathfrak g)$ to an isotropic Brownian motion of variance $\sigma_N^2$ per real coordinate per unit time. Convergence of the norms to its radial process holds without any frame sampling. A Haar frame means Haar $PU(N)$ acting by its adjoint, not a gratuitous full orthogonal-frame randomization; isotropic covariance is proved, not assumed. The only averaging in the intrinsic radial conclusion is Haar base integration. Constants are for fixed $N$; no nontrivial asymptotic factor uniform in $N$ or Heisenberg-time design conclusion is asserted.

## 1. Two-sided smooth-time sum up to a bounded error

We use the genuine one-step adjoint-bundle map $\mathcal V(b)$ over $B$ of TRACE1253, and the equally genuine fixed-level Haar peripheral-space theorem TRACE1257/TRACE1522. The exact leaf dilation, self-adjoint generators $A_i=i\partial_{v_i}+K_i$ with continuous log-Lipschitz coefficients in flat fractional charts, and weak distributional curvature/covariance are those of TRACE2131 and checkpoint 14785b600c066890b0928b0b93b3b2e2f95fef57 stage25, native_long_leaf_floquet_compatibility_and_covariant_spectral_windows §§2–4. The curvature is *not* a finite Radon measure by native_nonmeasure_curvature_and_infinite_variation, SHA256 1f0706bad12ae1be729b0eb96654b5bd0158d6b0b59da00ca5c8a2a7119a9a26. We use only this qualitative nonmeasure input to prove strict positivity of a variance at the end. The one-step matrix in the fractional flat charts is smooth at each fixed $N$. Put $Bv_s=\lambda^{-1}v_s,\,Bv_u=\lambda v_u$. The inverse Floquet on coefficient fields is
$$
  (TF)(x)=R(x)F(Bx),\qquad R(x)D=\mathcal V(x)^{-1}D\,\mathcal V(x).
$$
It is a real isometry on the inner Lie subbundle, also on all its $L^p$ spaces. Smooth locally constant chart changes make the following formulas global. On the adjoint representation $\mathcal V$ is an honest unitary, not a choice of phase. Substituting $\mathcal Q A_i\mathcal Q^{-1}=\lambda_i A_i$ gives
$$
 K_i=\lambda_i T K_i+a_i,\qquad a_i=i\mathcal V^{-1}\partial_i\mathcal V ,
 \qquad(\lambda_s,\lambda_u)=(\lambda^{-1},\lambda).
$$
In particular $K_s=\lambda^{-1}TK_s+a_s$ and $K_u=\lambda^{-1}T^{-1}K_u+a'_u$ with $a'_u=-\lambda^{-1}T^{-1}a_u$. These coefficients are Hermitian inner generators, and multiplication by $i$ converts them to the compact real Lie realization. The identity
$$
 X=-i\partial_uK_s,\quad Y=i\partial_s K_u,\quad Z=[K_s,K_u],\qquad
 \mathcal C=X+Y+Z=T\mathcal C                                              \tag{2}
$$
holds distributionally. Differentiate the two coefficient recursions transversely:
$$
 X=TX+f,\qquad Y=T^{-1}Y+g.                                             \tag{3}
$$
For example $f=-i(\partial_u a_s+\lambda^{-1}(\partial_uR)\,K_s\circ B)$; the backward drift is $g=i(\partial_s a'_u+\lambda^{-1}(\partial_s R_-)\,K_u\circ B^{-1})$, $T^{-1}F=R_- F\circ B^{-1}$. These are actual sections, Hölder for every exponent $0<\alpha<1$. They take values in the real inner adjoint subbundle: the derivative of an adjoint action applied to any element has value in that same linear space, and the underlying coefficient fields are inner. Also $Z$ is bounded Hölder. From (2)–(3),
$$
               g=T^{-1}f+(T^{-1}-I)Z.                                   \tag{4}
$$
This sign is essential to obtain reinforcement, not cancellation, between the forward and backward halves.

Write $R_j(x)$ for the product implementing $T^j$ for positive or negative integer $j$. For $d$ any fixed base direction, flat differentiation, unitary telescoping and $\sum_{r=0}^{|j|}\|B^{\pm r}\|=O(\lambda^{|j|})$ give
$$
                    \|\partial_dR_j\|_\infty\le C_N\lambda^{|j|}.
$$
For the bounded distributional tails of (3) the *transverse* expanding direction matters:
$$
 T^m\partial_uK_s=\lambda^{-m}\partial_u(T^mK_s)
        -\lambda^{-m}(\partial_uR_m)\,K_s\circ B^m ;
$$
replace $T^m,u,s,B^m$ by $T^{-m},s,u,B^{-m}$ for the unstable coefficient. These identities are valid against smooth tests; no transverse derivative of a raw $K_i$ is presumed to exist pointwise. With $m=\lfloor\log_\lambda(1/\ell)\rfloor$ the mollified $T^mX,T^{-m}Y$ are bounded in sup norm by $C_N(1+\lambda^{-m}/\ell)\le C'_N$.

There is also a bounded *cumulative* cost for removing the smoothing from the truncated drifts. For either Hölder field $h=f,g$,
$$
 \|J_\ell T^{\pm j}h-T^{\pm j}h\|_\infty\le C_N(\ell\lambda^j)^\alpha
 \quad(0\le j<m).
$$
Indeed transport endpoints separated by $O(\ell)$: the product differs by $O_N(\min(1,\ell\lambda^j))$ and the endpoint field by $O_N((\ell\lambda^j)^\alpha)$ in locally flat comparisons; when the distance reaches the chart radius the sup bound suffices. Equivalently lift to the plane and use constant deck transitions. Summing the geometric series costs $O_N(1)$, not $O_N(m)$. Telescoping (4) and using the boundedness of $Z$ at both ends now proves the key uniform pointwise approximation:
$$
       \boxed{\quad J_\ell\mathcal C
                    =\sum_{j=-m}^{m-1}T^jf+O_N(1) \quad} .              \tag{5}
$$
The error is a section uniformly bounded in norm in $b,\ell$ (for fixed kernel). In particular $f$ does not depend on the mollifier. The curvature computed *after* smoothing the $K_i$ differs from $J_\ell\mathcal C$ by $[J_\ell K_s,J_\ell K_u]-J_\ell[K_s,K_u]=o_N(1)$ uniformly, so (5) covers it also.

## 2. Bounded reverse martingale in the genuine adjoint compact extension

We give details, since the transfer here is the true Hölder section transfer, not a presumed independent-event law, and the zero-mode of its scalar part must be removed. Code $B$ by the finite mixing Markov shift with its stationary Parry probability projecting to Haar. As in native_exact_quantum_modulus_pressure_zero_bloch_transfer §§2–4, choose flat unitary charts on symbolic cylinders, use the actual stable holonomy gauge $D(x)$ so that $A^+(x)=D(\sigma x)A(x)D(x)^{-1}$ is future dependent and Hölder at a weakened positive exponent. In the adjoint, the one-step matrices, chart transitions and gauge values are all in the compact group $G=\operatorname{Ad}PU(N)$; the holonomy gauge is a limit of such products. Work first on the two-sided shift times $G$, with invariant probability Parry times Haar. The skew map is $S(x,h)=(\sigma x,A^+(x)h)$. In the gauge, the section $f$ pulls back to a Hölder function $u(x)$ valued in $\mathfrak g$. Its lifted observable is $F(x,h)=h^{-1}u(x)$. For every integer $j$, the observable $F\circ S^j$ is precisely $T^j f$ expressed in the *same* initial moving projective frame. Concretely, it is $h^{-1} A_j^+(x)^{-1} u(\sigma^jx)$, where $A_j^+$ is the ordered forward cocycle, with its usual inverse-time convention. The random frame is unnecessary to compute any invariant norm.

The observable can be made future dependent by a bounded Hölder coboundary without changing the group harmonic. Choose a deterministic compatible past for each zero-symbol and let $\bar x$ denote $x$ with its future and this past. Define
$$
 w(x,h)=\sum_{j\ge0}\bigl(F(S^j(x,h))-F(S^j(\bar x,h))\bigr).
$$
The two fibre trajectories are identical because $A^+$ depends only on the common future; each difference is bounded by $C_N\theta^j$ for some $\theta<1$. The sum is bounded, retains form $h^{-1}w_0(x)$, and is Hölder with a weakened exponent: if the inputs agree on $[-r,r]$, split at $\lfloor r/2\rfloor$, controlling the first terms by $O_N(r^2\theta^{r/2})$ from telescoping finite products of the unitary Hölder cocycle and the tail by $O_N(\theta^{r/2})$ (we may enlarge $\theta<1$). The observable $F^+=F-w+w\circ S$ depends only on future and $h$: when two futures coincide the differences telescope in the defining sum, also after one shift. It is still of the form $h^{-1}u^+(x)$.

On the one-sided extension let $P$ denote the ordinary probability predecessor operator: $P(H\circ S)=H$, with normalized scalar Parry weights. On observables $h^{-1}v(x)$ it becomes
$$
 P(h^{-1}v)(x,h)=h^{-1}\sum_{\sigma y=x}p(y\mid x)\,A^+(y)v(y).
$$
The Hölder coefficient operator on the right, restricted to the traceless adjoint, has fixed-$N$ spectral radius $<1$ at every sufficiently small fixed positive exponent: the usual compact cylinder Lasota–Yorke estimate gives essential radius $<1$ there, and TRACE1257 §3 excludes every peripheral eigenfunction except Haar invariants. The traceless adjoint has no such vector. No uniform resolvent bound in level is used. It follows that $\psi=\sum_{j\ge1}P^jF^+$ converges in the Hölder harmonic to a bounded $\mathfrak g$-valued observable; $d=F^++\psi-\psi\circ S$ satisfies $P d=0$. In the two-sided extension this gives
$$
                 F=d+H-H\circ S,\qquad H=w-\psi.                     \tag{6}
$$
Both $H$ and $d$ are bounded and equivariant under $h\mapsto hh_0$: each transforms by the fixed real orthogonal $h_0^{-1}$. For the decreasing filtration of the future base and group coordinate at time $j$, $d\circ S^j$ is measurable and its conditional expectation one date later is zero. This follows directly by changing the Haar variable to $A^+(y)h$ in the Parry predecessor formula. Thus these are bounded **reverse** martingale differences, not assumed independent.

Here the skew extension itself is ergodic. For completeness consider first any nontrivial irreducible harmonic of $G$. Its continuous matrix coefficients on $G$ are represented among finite tensor powers of the real faithful adjoint representation (tensor polynomials and their conjugates separate points, are a unital algebra, and are dense by Stone–Weierstrass; orthogonality of matrix coefficients then gives the assertion). Such powers are subrepresentations of the balanced moment spaces of TRACE1257 §3. Every nontrivial irreducible harmonic therefore has the same contracted future transfer, at its own fixed exponent and dimension. On the trivial harmonic the scalar mixing primitive Markov transfer leaves just the constants. It follows by density that the **one-sided** skew extension is mixing: for Hölder future cylinder functions times matrix coefficients, centered correlations decay by applying $P^j$ on this finite collection of harmonics, then pass to $L^2$ density. For the two-sided extension approximate functions in $L^2$ by finite-past functions (including the current group coordinate). Each such function can be expressed as a future-measurable function composed with $S^{-k}$ for some fixed $k$: the group at date zero is obtained by the finite product of future cocycle entries from date $-k$. Invariance and approximation then transfer mixing, in particular ergodicity, to the two-sided extension. No uniform-in-harmonic estimate is needed. Equivalently only degree two and ordinary scalar mixing are needed for the variance averages below.

## 3. Gaussian, nondegeneracy and the logarithmic process

Let $\Sigma=\mathbb E[d\otimes d]$ on the real Euclidean inner algebra. Right Haar invariance and $d(x,hh_0)=h_0^{-1}d(x,h)$ make the real symmetric covariance commute with $\operatorname{Ad}PU(N)$. Its eigenspaces are invariant real ideals in the simple compact algebra $\mathfrak{su}(N)$; hence $\Sigma=\sigma_N^2 I$. If $\sigma_N=0$, then $d=0$ almost surely. By (6), the norm of every bilateral partial sum of $F$ is bounded by $2\|H\|_\infty$ simultaneously almost surely, so (5) would make $J_{\lambda^{-m}}\mathcal C$ bounded in $L^\infty$ for all $m$. Its distributional limit would be a bounded density, contrary to the nonmeasure theorem. Thus $\sigma_N>0$. This proof does not extract a uniform quantitative value from projective simplicity.

For clarity the bounded reverse-martingale limit used here can also be proved directly. For a real direction $v$ let $v_0=P\langle v,d\rangle^2$. The conditional variance at date $j$ given the following future is $v_0\circ S^{j+1}$. Ergodicity gives convergence of its normalized sums over any fixed macroscopic block to the block length times $v^\mathsf T\Sigma v$. This holds jointly for finitely many directions and block endpoints by subtraction of prefix sums. Reverse the order of the increments on each entire observation horizon, so that they are ordinary martingale differences for the increasing revealed future filtration. For a Cramér–Wold sum using fixed piecewise constant directions on consecutive macroscopic blocks, the summands $\delta_j$ normalized by $\sqrt M$ are $O_N(M^{-1/2})$. Their predictable variances $v_j$ have bounded sum converging in probability to the deterministic quadratic variance $V$. For each fixed real $t$, conditionally
$$
  \mathbb E[\exp(it\delta_j+t^2v_j/2)\mid\text{previous reveal}]
                  =1+O_{N,t}(M^{-3/2}).
$$
The product of these compensated factors has modulus bounded by $\exp(C_Nt^2)$, so iteration/telescoping shows its expectation is $1+O(M^{-1/2})$. Bounded convergence in probability of $\sum v_j$ then gives characteristic function limit $\exp(-t^2 V/2)$. This proves all Gaussian finite-dimensional limits with the covariance of Brownian increments; (6) changes sums by $O_N(1)$.

For tightness, any consecutive block of $r$ bounded martingale differences has $\mathbb E\|\sum d_j\|^4\le C_N r^2$ and subgaussian tail $\Pr(\|\sum d_j\|>s\sqrt r)\le C_Ne^{-c_Ns^2}$. Indeed for each coordinate the conditional exponential moment of a mean-zero variable in $[-D,D]$ is bounded by $\cosh(tD)\le e^{t^2D^2/2}$ by convexity and the elementary series. Iterate in reverse reveal order and use a finite-coordinate union bound, then integrate the tail. For the polygonal interpolation of the normalized one-sided partial sums the fourth-moment increment bound is $C_N|t-s|^2$: on gaps of at least one mesh use the block bound with endpoints; inside one or two mesh intervals use bounded slopes $O_N(\sqrt M)$ for the two fractional increments. This gives tightness in the uniform topology (the usual dyadic-mesh fourth-moment criterion). Bounded coboundaries vanish after scaling. The subgaussian block bounds also yield uniform integrability of every finite moment of an individual normalized sum.

By stationarity the partial sums indexed from $-\lfloor MT\rfloor$ to $\lfloor MT\rfloor-1$, in the *same* frame through the compact extension, have the one-sided partial-sum law. Thus the symmetric sum on $[-\lfloor Mt\rfloor,\lfloor Mt\rfloor)$ has, in the unscaled-$\sqrt 2$ convention, limit $\sigma_N(W(T+t)-W(T-t))$, where $W$ is standard Brownian motion on $[0,2T]$. Disjoint annuli of times on the two sides use disjoint increments; this process itself has the law of $\sqrt2\,\sigma_N W(t)$. Integer-end effects vanish uniformly by boundedness of the increment and (5). The $O_N(1)$ remainder of (5) vanishes uniformly on the process scale after interpolation. At arbitrary $\ell\downarrow0$ the same conclusion for one time follows by $m=\lfloor\log_\lambda(1/\ell)\rfloor$ and (5). This proves (1), the moment assertions, the stated functional law and their norm-only versions. Any fixed nontrivial balanced representation of the projective group has injective differential, and its induced HS inner product on $\mathfrak g$ is a scalar multiple of the one above, so the intrinsic norm laws for its differentiated curvature follow with the corresponding fixed norm factor, not ambient dimension.

**Attribution and boundary.** The martingale/coboundary mechanism is classical: M. I. Gordin, “The central limit theorem for stationary processes,” Dokl. Akad. Nauk SSSR 188 (1969), 739–741 [primary publication](https://www.mathnet.ru/eng/dan34921). The conditional characteristic-function step is the bounded-array martingale CLT argument; cf. B. M. Brown, “Martingale Central Limit Theorems,” Ann. Math. Statist. 42 (1971), 59–66 [primary publication](https://doi.org/10.1214/aoms/1177693494). The coding, actual holonomy identification and fixed-level spectral facts here are prior BGS results as specified above. The new physical content is the bounded-error bilateral representation (5), identification of nonzero adjoint fluctuations through native nonflatness/nonmeasure and the resulting intrinsic limit across resolutions. This is not a uniform-in-$N$ estimate on an arbitrary high-rank quasimode, a conditional limit at a prescribed individual base point, or a proof of Sine2.


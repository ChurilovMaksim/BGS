# The $N\epsilon$ short-Ward threshold is sharp, even with full projective group and an extensive flat four-leg frame

**Explicit abstract comparator on every $N=41^n$, not the literal kicked map.** There are smooth functions of the ordinary clock and shift, two unitaries $A,B$, with (i) nonzero normalized trace anchors bounded below independently of $N$, (ii) $[A,B]$ within $O(N^{-1})$ in operator norm of $I$, with Bott index 1, (iii) closed generated group containing $SU(N)$ for large $N$. Nevertheless there is a positive two-copy state $\sigma$ with both one-copy marginals exactly $I/N$, trace-distance defect $\Theta(1/N)$ under each of $A\otimes A,B\otimes B$, and an order-one transverse individual *primitive curvature* reading at frequencies $e_1,e_2$. In four legs there is an exactly orthonormal family of size $\asymp N$ with **operator norm displacement of its entire span** $O(N^{-1/2})$ for each of the two collective conjugations; every vector of the indicated basis has all four single-slot marginals exactly flat and has that same nonvanishing reading on its left two slots. The approximate invariance also extends by telescoping to every word of subpower length at squared $N^{-1+o(1)}$ for the frame. This shows why an exact relative Ward estimate cannot be promoted just from group generation, flat marginals and the near-threshold defects of the basic pair. It does not impose the full native broad-label or independent-leaf tests.

## 1. Near-Weyl pair with two actual nonzero trace anchors in this model

Let $U,V$ be the standard $N$-clock and shift, $UV=\zeta VU$, $\zeta=e^{2\pi i/N}$. For a unitary $T$ put $h(T)=(T-T^*)/(2i)$ and, for a small fixed $\alpha>0$, set

$$A=e^{i\alpha h(U)}U,\qquad B=e^{i\alpha h(V)}V.$$

Since each bare spectrum is all $N$-th roots, $\operatorname{tr}_N(U e^{i\alpha h(U)})=-\alpha/2+O(\alpha^2)$ uniformly, and likewise for $B$ (Taylor remainder in op norm; $\operatorname{tr}_N U^2=0$). Let $\delta_N=|\zeta-1|$. Bare clock commutators satisfy $\|[U,h(V)]_{add}\|,\|[V,h(U)]_{add}\|,\|[h(U),h(V)]_{add}\|\le\delta_N$. Duhamel gives the corresponding exponential commutator errors $\alpha\delta_N$, $\alpha\delta_N$, $\alpha^2\delta_N$, respectively. Moving the factors to compare $AB$ and $\zeta BA$ therefore yields

$$\|[A,B]_{grp}-\zeta I\|_{op}\le(2\alpha+\alpha^2)\delta_N.$$

This also holds throughout the $0\le t\le\alpha$ homotopy. The ordinary principal branch has index 1. Its genuine scaled primitive logarithm $D=N\operatorname{Log}[A,B]_{grp}/(2\pi i)$ is Hermitian and $\|D-I\|_{op}\le C\alpha$ with absolute $C$ for all large $N$ (Lipschitz log on the uniform ball or diagonalization against the scalar $\zeta I$). Since $t\mapsto t+\alpha\sin t$ is a circle diffeomorphism for $\alpha<1$, functional calculus recovers $U$ from $A$ and $V$ from $B$. The pair is irreducible since clock and cyclic shift generate $M_N$ as an algebra. The proof of `native_two_fixed_anchor_uniform_primitive_gap.md` (SHA `edc76f67e84327d5d83833d74ce5fe2c028c42bbb7acafdc0ab29ffd69a08698`) applies to these hypotheses themselves: commutator operator error tends to zero, index 1 coprime to 41, both traces bounded away from zero and irreducibility. The generated pair cannot be imprimitive (its commuting block permutations have fixed points); finite, multiple-simple and proper-simple cases are excluded by that index/center proof. Thus its closed group contains $SU(N)$. This claim does not follow merely from Burnside's algebra theorem.

## 2. Flat near-invariant state and the actual transverse reading

Fix $0<c<1$, e.g. $c=1/2$, and write $Z=U\otimes V$,

$$\sigma=N^{-2}(I+c\,\Re Z),\qquad \Re Z=(Z+Z^*)/2.$$

Its spectrum is between $(1-c)/N^2$ and $(1+c)/N^2$. Both marginals are exactly $I/N$ by the zero bare traces. Since $\operatorname{Tr}Z=\operatorname{Tr}Z^2=0$, $\operatorname{Tr}\sigma Z=c/2$. Consequently for the two *perturbed* word probes $F_{e_1}=A,F_{e_2}=B$,

$$\big|\operatorname{Tr}\sigma (D\otimes I)(A\otimes B)-c/2\big|\le C'\alpha,$$

and analogously on the other slot. Fix $\alpha$ small enough once to make the lower modulus at least $c/4$, while retaining the two nonzero trace anchors. The determinant of the frequency columns is 1, so this is a genuinely transverse reading.

Under $A\otimes A$, $Z$ is carried to $\zeta Z$ up to operator error $\le\alpha\delta_N$, since $A$ commutes with $U$ and $e^{i\alpha h(U)}$ commutes with $V$ up to that error. Similarly $B\otimes B$ carries $Z$ to $\bar\zeta Z$ up to that error. Therefore each trace-distance defect of $\sigma$ is $O(1/N)$. It is also $\gg1/N$ for sufficiently small fixed $\alpha$: eigenphases of $Z$ are the uniformly spaced $N$-th roots with multiplicity $N$. The normalized trace norm of $\Re(\zeta Z)-\Re Z$ equals $2\sin(\pi/N)$ times the grid mean $|\sin(2\pi j/N+\pi/N)|$, tending after division by $\delta_N$ to $2/\pi$. The perturbation costs at most $\alpha\delta_N$ prior to multiplication by $c$. This proves the claimed scale. In contrast an exactly invariant state for these collective gates has the Haar-$SU(N)$ commutant restriction; the actual general short-Ward transverse bound refers to such exact states or requires the $N\epsilon$ cost to vanish, not merely remain bounded.

## 3. Extensive four-leg subspace with uniform operator defect

Let $K=\lfloor\sqrt N/4\rfloor$ and let $\mathcal V_K=\operatorname{span}\{U^aV^b:|a|,|b|\le K\}$ with normalized Hilbert–Schmidt norm. Define an isometry to four physical legs, via the usual Hilbert–Schmidt vectorization, by

$$W\longmapsto Y_W=\sqrt\sigma\,(W\otimes I).$$

Its norm is the **unnormalized** Frobenius norm: $\|Y_W\|_F^2=\operatorname{Tr}\sigma(WW^*\otimes I)=\|W\|_{2,N}^2$. The distinct bare Weyl words give an orthonormal basis of size $(2K+1)^2\asymp N$. For basis $W$ unitary, its left density is exactly $\sigma$, its right density (up to transpose in vectorization) is $(W^*\otimes I)\sigma(W\otimes I)$, so all four one-slot marginals are exactly flat. Each basis vector has the same left transverse reading. The flatness/reading are not asserted separately for every superposition.

On the **whole** band $\mathcal V_K$, $\|[U,W]_{add}\|_{2,N},\|[V,W]_{add}\|_{2,N}\le C K N^{-1}\|W\|_{2,N}$, since conjugation is diagonal on the orthogonal Weyl basis. The same holds for $A,B$ by Duhamel, $\|[U^*,W]_{add}\|_2=\|[U,W]_{add}\|_2$, and similarly for $V$. Put $G=A\otimes A$ or $B\otimes B$. The operator bound $\|G(N^2\sigma)G^*-(N^2\sigma)\|_{op}\le C/N$ from §2 and the uniform positive floor $1-c$ imply $\|G\sqrt\sigma G^*-\sqrt\sigma\|_{op}\le C/N^2$. For example, for positive matrices bounded below by $a>0$, the square-root difference solves a Sylvester equation; the semigroup integral bounds its op norm by the argument difference divided by $2\sqrt a$. The remaining product estimate is

$$\|G Y_W G^*-Y_W\|_F\le (C/N^2)\|W\otimes I\|_F+\|\sqrt\sigma\|_{op}\|[A\text{ or }B,W]_{add}\otimes I\|_F\le C(1+K)N^{-1}\|W\|_{2,N}.$$

Under vectorization this is the four-leg collective $G\otimes\bar G$ defect, uniform over the indicated subspace, and hence squared $O(1/N)$ at $K\asymp\sqrt N$. No cancellation from averaging different generators was used. The obstruction does not meet the true BGS full-scale independent winding geometry, and it concerns the genuine short commutator curvature $D$ of the comparator, not an asserted native Wilson rectangle with this model's values.

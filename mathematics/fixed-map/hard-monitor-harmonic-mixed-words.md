# A two-sided logarithmic window: all adjoint words collapse to their signed displacement on one native subspace

**Registry:** BGS-TRACE-1857. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Let $D=PQP$ be the literal hard four-endpoint contraction on the fixed tower $N=41^n$, $\tau=10^{-80}$, $d=N^4$, and $c=D_2\log(3+2\sqrt2)/2$. Shorten the previously established colored-clock constant $a>0$ if required. Fix $0<\alpha<a$, and put $m=\lfloor\alpha\log N\rfloor$, $\ell=\lfloor3m/4\rfloor$, $p=\lfloor m/8\rfloor$. For a word $w$ in the two letters $D,D^*$, its *signed displacement* $e(w)$ is the number of $D$ letters minus the number of $D^*$ letters. Put $D^{[q]}=D^q$ for $q\ge0$, and $D^{[q]}=(D^*)^{-q}$ for $q<0$. These bracketed powers are not inverses. All statements apply as well after removal of the reducing rank-two permutation block.

**Simultaneous native adjoint-word estimates.** At every sufficiently large tower level there is a subspace $L$ of dimension $\ell M$, where $M\gtrsim_\alpha N^{4-c\alpha}$, and a $\delta>0$ such that simultaneously for every two words of length at most $p$ with $e(w)=e(v)$,
\[
        \|(w(D,D^*)-v(D,D^*))|_L\|\le C_\alpha N^{-\delta}.
                                                               \tag{1}
\]
This is an **ambient norm estimate** on one linear subspace, without compressing the output. All these words are simultaneously near-isometries on $L$: $\|(w|_L)^*(w|_L)-I_L\|\le C_\alpha N^{-\delta}$. There is no factor counting words. In particular every balanced word of tested length is close to the identity on this same subspace. This need not hold on the entire native space, and $L$ is not asserted invariant under either letter.

**Harmonic moment universality.** Given any $k\le M$ and $k$-dimensional contraction $B$ of norm at most $\exp(-20/\ell)$, a single isometry $Z:\mathbb C^k\to L$ satisfies
\[
  Z^*D^q Z=B^q\quad(0\le q\le p),\qquad
  \sup_{|w|\le p}\|Z^*w(D,D^*)Z-B^{[e(w)]}\|\le C_\alpha N^{-\delta}.
                                                               \tag{2}
\]
Here $B^{[q]}=(B^*)^{-q}$ for negative $q$. The pure negative moments are exact by adjunction. In general (2) is **not** close to $w(B,B^*)$; for $B=0$ the balanced word $D^*D$ compresses to nearly $I$, not to zero. At general $\|B\|\le1$ the same conclusion holds with the nonzero moment $B^{[q]}$ replaced by $b_{|q|}B^{[q]}$, where $b_s=(1-\tau_N)\gamma_{\ell,s}$ is the explicit positive sine calibration of the exact-positive-moment companion, $\tau_N=N^{-\delta_1}$, and $b_0=1$. The calibrated pure moments are exact. Each chosen target has its own $Z$. This is an assertion about a positive-power moment map, extended to all short words of the physically monitored contraction; it is not an assertion that arbitrary targets embed as reducing summands.

## 1. Guarding both temporal boundaries

The colored theorem (historically reviewed source `c309ddb4780d267cd5ab3770af613c68bde3f9319ba8ba8f960b7f8809a756fc`) and the normalized starting-column argument (historically reviewed source `207ceed2d6206fb6f34d11c969532943920f674bb444311d904eb6db041673de`, §1) supply an isometry $S:\mathbb C^M\to\mathcal H_{\rm ret}$. With a uniform $\eta=O(N^{-\kappa})$, its native orbit satisfies
\[
 \big\|(D^iS)^* D^jS-\mathbf1_{i=j}I\big\|\le C\eta
       \qquad(0\le i,j<m).
                                                               \tag{3}
\]
The comparison on distinct columns is in operator norm after polarization. The literal retained-space start uses the earlier one-step shift and polar normalization; the bound on $M$ holds at $m+1$ and hence also at this $m$ up to a constant. We do not start a formal inverse orbit. Instead, for each integer $t$ with $-p\le t\le p$, define
\[
 Y_t(e_j\otimes x)=D^{p+j+t} Sx\quad (0\le j<\ell),\qquad G_t=Y_t^*Y_t .
\]
All exponents lie between zero and $2p+\ell-1\le m-1$. The left guard $p$ is essential: nothing in (3) alone says that $D^*S$ has a prescribed predecessor. For $J_\ell e_j=e_{j+1}$, truncated at the last register, and $J_\ell^{[h]}$ as above,
\[
 \|Y_t^*Y_u-J_\ell^{[u-t]}\otimes I_M\|\le C\ell\eta,\qquad
 \|G_t-I\|\le C\ell\eta.                                      \tag{4}
\]
Indeed the $(i,j)$ block is within $C\eta$ of $\mathbf1_{i+t=j+u}I$. The operator block sum bound costs at most $\ell$ and no multiplicity. For large levels $W=Y_0G_0^{-1/2}$ is an isometry, with $L=\operatorname{ran}W$ of dimension exactly $\ell M$.

For $t<p$, $DY_t=Y_{t+1}$ exactly. For $t>-p$, the exact forward identity $DY_{t-1}=Y_t$ and the positive contraction $0\le I-D^*D\le I$ give
\[
 \begin{split}
 \|D^*Y_t-Y_{t-1}\|^2
  &=\|(I-D^*D)Y_{t-1}\|^2\\
  &\le\|Y_{t-1}^*(I-D^*D)Y_{t-1}\|
   =\|G_{t-1}-G_t\|\le 2C\ell\eta .
 \end{split}                                                     \tag{5}
\]
There is no uniform native inverse assumption. Applying a word from right to left, its partial displacements have absolute value at most the number of used letters. Thus one never asks for a forward step from $t=p$ or a backward step from $t=-p$. Every preceding error is propagated by a contraction. Induction therefore gives the single bound
\[
 \|w(D,D^*)Y_0-Y_{e(w)}\|\le p\sqrt{2C\ell\eta}.                \tag{6}
\]
This is deterministic and holds for *all* words, not only after averaging or taking a union bound. Right multiplication by $G_0^{-1/2}$ with norm at most $\sqrt2$ makes (6) an estimate on the isometric image. Comparing any two words of the same displacement through their common approximating $Y_{e(w)}G_0^{-1/2}$ proves (1), with at most twice the one-word error. This also applies to the shortest pure word of that displacement. Also $(Y_t G_0^{-1/2})^*Y_t G_0^{-1/2}=I+O(\ell\eta)$ by (4); (6) and uniform boundedness give the near-isometry claim. Any sufficiently small $0<\delta<\kappa/2$ absorbs the logarithmic factors.

These inequalities can be viewed as a finite operator-norm fragment of bilateral translation: they do not say that the fixed finite matrix has a unitary direct summand. In fact (1) puts the same $\ell M$ vectors in the approximate kernels of *every* balanced-word error $w-I$ and every equal-displacement difference $w-v$ at once. Consequently each such error has at least $\ell M$ singular values $\le C_\alpha N^{-\delta}$, but no estimate on its remaining singular values is implied.

## 2. Transfer to exact positive moments and all short words

For each $0\le s\le p$, $D^sY_0=Y_s$ and hence (4) gives
\[
       \|W^*D^sW-J_\ell^s\otimes I_M\|=O(\ell\eta).             \tag{7}
\]
This is precisely the hypothesis of the abstract robust moment construction in `hard-monitor-exact-logarithmic-power-dilations.md`, historically reviewed SHA-256 `7015820525bb378b1a9b5223f9a27404c6aef1ef947b6dc820ef8bc760799e65`, §§1–2. Apply it **to this buffered $W$**, not to an arbitrary previously chosen code. In outline, the flat positive tapered Poisson polynomial for radius $e^{-20/\ell}$ has a uniform matrix floor $20/(8\ell)$ after a finite target dilation. Since $p\ell\eta=o(1/\ell)$, the continuous normalized matrix Fejér–Riesz factorization plus its finite-dimensional fixed-point argument gives one target isometry $V$ after register reversal with the indicated moments *exact*. The resulting $Z$ lies inside $L$. For the unit-ball boundary class one instead uses the sine autocorrelation polynomial mixed with the strictly positive constant by $\tau_N$; choose $\delta_1$ smaller than a valid positive-power error exponent in (7). No mixed word is fed into that fixed-point argument, and we do not assert exact equality for such words. By (1), on this same $Z$ each tested word differs in ambient norm from its shortest pure word by $O(N^{-\delta})$. Compression and the exact pure moment equalities give (2).

An additional observable statement follows without multiplying compressed matrices. For any words $w,v$ of length at most $\lfloor p/2\rfloor$, the Gram $Z^* w(D,D^*)^*v(D,D^*)Z$ is within $C_\alpha N^{-\delta}$ of the harmonic moment at $e(v)-e(w)$, because the concatenated word has length at most $p$. This controls interference between different adjoint histories, not just individual expectations. For matrix coefficients $A_w$ of any auxiliary size the amplified polynomial difference is bounded by $C_\alpha N^{-\delta}\sum_w\|A_w\|$; this last conclusion uses only the triangle inequality and asserts no stronger free polynomial norm estimate.

## 3. Perturbations: a necessary distinction between bounded propagation and enormous perturbations

To keep $L$ inside any prescribed native host of codimension $g$, require $D^{p+j}Sx$ to belong to that host for $0\le j<\ell$. This loses at most $\ell g$ initial dimensions. All preceding estimates persist on the remaining multiplicity subspace. The host need not contain the outputs of words.

For a specified rank-$r$ perturbation $R$ such that $D+R$ is also a contraction, one can in addition impose $R D^jSx=R^*D^j Sx=0$ for every $0\le j<m$, losing at most $2mr$ more dimensions. The two letters of the perturbed contraction then have the same forward/backward comparisons on every $Y_t$ as in (5), and perturbed pure forward powers agree there at each tested date starting from $Y_0$. Contraction propagation, (6), and the unchanged exact foreground construction give both (1) and (2) for the *same* $L,Z$ on both systems with this reduced multiplicity. This argument cannot tolerate arbitrary norm growth merely because $R$ and $R^*$ kill the unperturbed straight orbit: a backward step carries a small off-orbit error that a subsequent letter could amplify.

If no norm bound is made on $R$, an explicit more expensive sufficient budget remains. For every $j<\ell$, every word $u$ of length $<p$ including the empty word, and each $A\in\{R,R^*\}$, impose
\[
                 A\,u(D,D^*)D^{p+j}Sx=0.
\]
Each is a linear constraint of codimension at most $r$. The total additional loss in multiplicity is at most $2\ell(2^p-1)r$, because the number of ordered words of lengths $0,\ldots,p-1$ is $\sum_{j=0}^{p-1}2^j=2^p-1$. By induction on successive letters all true perturbed and unperturbed word outputs on $Y_0$ now agree **exactly** through depth $p$. Thus the same $L,Z$ still work regardless of $\|R\|$ when the remaining budget suffices. These are sufficient budgets, not optimality claims. In either version replace $M$ by the actual surviving multiplicity and the subspace dimension by $\ell$ times that number; use an endomorphism of the chosen ambient space or compare in their common ambient space.

## 4. Why harmonic, and not arbitrary noncommutative, universality is necessary

For any isometry $Z$ with $Z^*DZ=B$, direct expansion gives the exact positive identity
\[
       Z^*D^*DZ-B^*B=((I-ZZ^*)DZ)^*((I-ZZ^*)DZ).
\]
Thus requiring additionally the exact target word $B^*B$ forces $DZ=ZB$. Requiring $BB^*$ for $DD^*$ as well makes the range reducing. A finite matrix has only finitely many eigenvalues: choosing a scalar $B=z$ in the permitted disk outside its spectrum disproves unrestricted exact mixed-word universality even at $k=1$. This elementary compression identity is the familiar equality mechanism for the Schwarz inequality of completely positive maps (see M.-D. Choi, [Theorem 3.1](https://doi.org/10.1215/ijm/1256051007)); no novelty is claimed for the identity or for the classical notion of a unitary dilation. What the established native inputs supply is a quantitative common two-sided log window, exact pure calibration and high multiplicity for the *actual* adjoint histories. Nothing here proves a bare pinned form-factor law, a complex-spectrum filling, or a full-space almost-normality statement.

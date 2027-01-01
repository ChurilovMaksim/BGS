# Native common-charge coincidence exteriors: joint gap recovery, positive raw sensors, and primitive rank surgery

**Finite physical mechanism and exact stability.** Keep the literal unchanged tower $U=U_N$ at $N=41^n$, zero twist, with the original Weyl midpoint and frozen kick. The previous binary-charge complete coincidence Kac theorem dcfb0ae3 and all-partition mixed-Schur transversality 61f5c8be give full detector cyclicity at every tensor order and the necessary stationary rank. Here we use several nearby **unmarked unaltered integer charge clocks on the same rank-N physical coincidence aperture**. Their raw complementary compressions share a positive metric which can be recovered from any one of them by an exact algebraic formula. Joint ratios of their Cayley transforms recover every original ordered gap tuple except the known N stationary ones, including all actual collisions of labels. A bounded positive raw sensor hierarchy never needs a distinct-label projection or a singular tangent transform; its limit determines full Sine₂ via explicit partition subtraction. A new conditioning-free simultaneous rank surgery estimate acts on the raw exterior matrices before the charge ratios or positive tests are computed, for comparison with another compatible model. Neither a favorable native microscopic approximation of those matrices nor the actual Sine₂ limit is proved.

## 1. Balanced clocks with the same detector and exactly the same stationary sector

Fix any integer k≥2, including odd k. Choose any fixed sign order with p positive and q negative positions, p+q=k and p,q≥1. For example take k−1 ordinary factors and one conjugate anchor as in dcfb0ae3. Select charges $u=(u_1,\ldots,u_k)\in\mathbb Z^k$ of this sign pattern and zero sum whose subset sums are all distinct except empty and full. A construction allowing any prescribed sign order is as follows. Take k−1 signed powers of base B≥4, largest positive, with p positives and q−1 negatives. Assign the last missing negative to be minus their sum (strictly negative). A collision of subset sums reduces after this elimination to a linear combination of distinct powers with coefficients in $\{-2,-1,0,1,2\}$, impossible by strict largest-power dominance unless all coefficients vanish. Before elimination this says all difference coefficients are equal, precisely identical subsets or full vs empty. Reorder to the fixed sign pattern if needed. Multiply the whole vector by an integer L≥3. Then each neighbor $u^{(j)}=u+e_j-e_k$, j<k, has the same sign pattern, sum zero, and this same subset-sum uniqueness: any nonzero old subset difference is a nonzero multiple of L and the perturbation changes it by at most 2. There are exactly k charge clocks, all fixed independently of N.

Define the actual tensor unitaries
\[
 W_v=\bigotimes_{v_l>0} U^{v_l}\otimes\bigotimes_{v_l<0}\overline U^{|v_l|},\qquad v\in\{u,u^{(1)},\ldots,u^{(k-1)}\},
\]
with factors ordered by the fixed sign pattern. Their common eigenbasis has ordered tuples $\mathbf i=(i_1,\ldots,i_k)$ and eigenphases $\Lambda_v(\mathbf i)=\prod_l\lambda_{i_l}^{v_l}$. By grouping charges into subsets of equal eigenlabels and using exact zero-sum projective phase independence TRACE1005, their common unit eigenspace E consists precisely of the N all-equal labels, and every other eigenphase for each v is simple. Indeed zero phase forces each subset exponent sum to be zero; a phase collision makes those same sums equal for every eigenlabel, hence every non-full subset is identified by the subset-sum property.

Use the single rank-N physical all-diagonal detector $P_k=\sum_x |x,\ldots,x\rangle\langle x,\ldots,x|$ in this fixed tensor Hilbert space, and exterior $Q=I-P_k$. The stationary overlap from E into P has coefficient matrix $\psi_i(x)^p\overline{\psi_i(x)}^q$ (ordinary and conjugate slots respectively). Its invertibility is the already-proved mixed-Schur power consequence of 61f5c8be, not a new inference from ordinary intensity alone. TRACE1115 supplies the same cyclic site in every one-copy eigenline. Tensorizing that site sees every simple nonstationary eigenline, even for repeated labels of other types. Thus all these charge unitaries are cyclic at the very same detector, as in dcfb0ae3, with strict exterior spectral radius and full Kac degree $N^k$. Our new input is the collection of nearby generic charges, not the earlier one-charge degree theorem.

## 2. Direct common metric and exact joint gap recovery from the raw exteriors

Write $R=I-E$, $X=R|_Q:Q\mathcal H\to R\mathcal H$. By equality of dimensions and the full stationary overlap, X is invertible: a vector in Q∩E vanishes because its projection to P does. Define on the common physical exterior the raw matrices
\[
 C_v=QW_vQ|_Q,\qquad A_v=I-C_v .
\]
They are all obtained from the true exact integer clock unitaries, without any Vandermonde collision annihilator or independently chosen spectral basis. Since each W fixes E pointwise,
\[
 A_v=X^*(I-W_v|_R)X,\quad A_v+A_v^*=X^*(I-W_v|_R)(I-W_v|_R)^*X>0 . \tag{1}
\]
In particular A_v is invertible. Define $H_v=A_v(A_v+A_v^*)^{-1}A_v^*$. Cancelling the commuting original unitary factors in (1) proves the **single common recovered positive metric**
\[
             \boxed{H_v=H=X^*X>0\quad\text{for every allowed charge }v.}                \tag{2}
\]
There is no need to identify the original E or X in order to calculate this metric from raw exterior data. Because $X=R|_Q$ is a contraction, $H\le I$.

Let $T_v=-A_v^{-1}A_v^*$. The same cancellation gives $T_v=X^{-1}(W_v|_R)^*X$. Thus all T_v commute and share the very same similarity, including their inverse. Form the ratios
\[
 Z_j=T_uT_{u^{(j)}}^{-1}=X^{-1}(W_{u^{(j)}}W_u^{-1}|_R)X,\qquad j<k.               \tag{3}
\]
Their simultaneous eigenvalues are exactly $(\lambda_{i_1}/\lambda_{i_k},\ldots,\lambda_{i_{k-1}}/\lambda_{i_k})$ over **all non-all-equal ordered tuples**, once per tuple, not merely each marginal multispectrum. Put $L_j=HZ_j$ and $V_j=H^{-1/2}L_jH^{-1/2}=H^{1/2}Z_jH^{-1/2}$. These V_j commute and are genuine unitaries in the ordinary Hilbert metric, since $XH^{-1/2}$ is unitary onto R. This common whitening is exact and is not separate whitening of different pencils. No quantitative bound on H's smallest eigenvalue is assumed.

In particular, for any subset of pairwise equality requirements, the finite exact projections onto the corresponding repeated-label relations are obtained by spectral projection of the commuting $Z_i Z_l^{-1}$ at eigenvalue 1, with $Z_k=I$. Exact simple one-copy spectrum means this eigenvalue occurs exactly when the labels are equal. One can recover every equality partition and every distinct-label tuple by a commuting product of these projections. The rest of the theorem will avoid taking these possibly highly ill-conditioned spectral selection limits entirely.

## 3. Bounded raw positive sensors that include actual label collisions

For unit phase z, write s=(N/π)tan(arg(z)/2) in the signed compactified coordinate, s=∞ at z=−1. Define $q(s)=(1+\pi^2s^2)^{-1}$ and $c(s)=(\pi s-i)/(\pi s+i)$ (at infinity c=1). Both extend through exact repeated labels z=1, where s=0 and c=−1. Put $b_N=(N-1)/(N+1)\in(0,1)$ for N≥3. We have the exact bounded rational identity
\[
 c_N(z)=c(s)=-\frac{z-b_N}{1-b_N z},\qquad q(s)=\frac{|1-c_N(z)|^2}{4}.           \tag{4}
\]
In particular the pole of $c_N$ lies strictly outside the unit circle, and no principal tangent inversion or deletion of close/exact gaps is used. Fix one sensor radius $0<r<1$, e.g. r=1/2, and any angle α. Define the analytic rational amplitude
\[
 a_{N,\alpha}(z)=\frac{\sqrt{1-r^2}\,[1-c_N(z)]}{2[1-r e^{-i\alpha}c_N(z)]} .        \tag{5}
\]
On the circle its squared modulus equals $q(s)P_r(e^{-i\alpha}c(s))$, where $P_r(v)=(1-r^2)/|1-rv|^2$. Both rational factors make sense for **every contraction** D, not just normal matrices: $c_N(D)$ is a contraction by the exact operator identity
\[
 I-c_N(D)^*c_N(D)=(1-b_N^2)(I-b_ND^*)^{-1}(I-D^*D)(I-b_ND)^{-1}\succeq0 .         \tag{6}
\]
The Neumann resolvent bound and $\|I-c_N(D)\|\le2$ consequently give uniformly $\|a_{N,\alpha}(D)\|\le M_r=\sqrt{(1+r)/(1-r)}$ without a bound on $(1-b_ND)^{-1}$. In addition (5) after substituting (4) is a scalar linear-fractional rational function of D itself; this fact will supply a uniform rank estimate even though its pole approaches the circle as N grows.

Use the exact raw exterior charge ratios (3), common H, unitary V_j, and define the genuinely positive scalar
\[
 F_{N,k}^{\mathrm{raw}}(\boldsymbol\alpha)=N^{-1}\operatorname{Tr}(B^*B),\quad
 B=\prod_{j<k}a_{N,\alpha_j}(V_j).                                                    \tag{7}
\]
The factors commute in the original full space, and Eq. (3) shows exactly that (7) is the product Poisson convolution on the compact $(k-1)$-torus of the finite positive measure
\[
 \mu^{\mathrm{raw}}_{N,k}=\frac1N\sum_{\mathbf i\,\text{not all equal}}
 \prod_{j<k}q(s_j)\,\delta_{(c(s_1),\ldots,c(s_{k-1}))},\quad
 s_j=(N/\pi)\tan(\arg(\lambda_{i_j}/\lambda_{i_k})/2).                               \tag{8}
\]
The N all-equal tuples excluded in (8) would contribute exactly one unit mass at $(-1,\ldots,-1)$, a known correction independent of N. Thus these are raw ordinary anchored moment sensors, retaining every actual repeated-label tuple of all other types. No arbitrary tolerance or collision projection enters their calculation.

The full Sine₂ target for (8) is the sum over all equality partitions π of [k] into b≥2 blocks of the following pushforward of the unit-density Sine₂ b-point factorial anchored density: label the anchor block C_0 containing k, put its displacement s_0=0, assign one signed displacement s_C to every other block, and map each coordinate j<k to $c(s_{C(j)})$. If the block size is m_C, the weight is exactly $\prod_{C\ne C_0}q(s_C)^{m_C}$ because every index in that block contributes identical q and q(0)=1 for the anchor. Multiply this weight by the usual b×b sine determinant at (s_C), then push to the indicated torus. This target is finite by determinant ≤1 and integrability of q's positive powers. No repeated-label block appears with a factorial multiplicity: an equality partition of ordered tuple positions gives a unique assignment of distinct original labels to its blocks after choosing one fixed block ordering.

For clarity, the following exact partition relation makes raw sensors sufficient without a separate UI premise. Let $\rho_{N,b}$ be the weighted distinct-ordered b-label anchored gap measure, with **one** weight q for each nonanchor block. For a partition π into b blocks, the corresponding portion of (8) is exactly the pushforward of $\rho_{N,b}$ by the above coordinate repetitions, with the additional continuous multiplier $\prod_{C\ne C_0}q(s_C)^{m_C-1}$. This multiplier extends continuously through infinity; choose any deterministic order of the b−1 nonanchor blocks and use the same order on their distinct tuples. These are bounded continuous operations on the compact torus. The all-distinct partition portion is precisely $\rho_{N,k}$. Therefore if raw measures at each k converge to the stated raw target, induction on k starting at k=2, with no other partitions having b≥2 there, subtracts every lower block contribution and proves compactified weighted factorial convergence at each order.

Conversely convergence of all these weighted factorial measures implies all raw target limits by the same finite sum. At each fixed k the single-radius Poisson tests (7) on a countable dense set of phase vectors determine weak convergence of (8): one response bounds mass by the strictly positive minimum of the product Poisson kernel, and equality of all limit responses implies equality everywhere by continuity and then of Fourier coefficients by multiplication with nonzero $r^{\sum_j|m_j|}$. In turn compactified weighted factorial target convergence implies full common-origin weak Sine₂ by the same anchored unweighting and Bonferroni argument of d4b9070c: divide q on bounded compact sets; tangent and unfolded angle differ uniformly by o(1) there; integrate the sole anchor origin on the original length-N circle to get every full compact local factorial test, and use inclusion-exclusion truncated on any continuous compact nonnegative Laplace test. Target absolute terms bounded by $(\int v)^k/k!$ by the sine determinant bound, where $v=1-e^{-f}$, so limiting finite truncations squeeze the Laplace functional. Fixed intensity yields local tightness. This is a sufficient criterion for the weak law, not necessity from weak convergence of arbitrary spectra with unbounded weighted factorial tails. The new feature here is a **raw collision-retaining** positive hierarchy utilizing the rank-N unmarked aperture data alone and finite partition subtraction, rather than distinct-label annihilators.

## 4. Conditioning-free surgery for simultaneous metric forms and primitive raw exterior matrices

A. On any d-dimensional physical space let $H>0$ and $L_1,\ldots,L_{k-1}$ be forms such that $V_j=H^{-1/2}L_jH^{-1/2}$ are contractions, not necessarily commuting. Use (7) for this model with a fixed factor order. For any isometric inclusion J of a physical subspace of codimension h, use the compressed forms $H'=J^*HJ>0$, $L_j'=J^*L_jJ$. Their whitened contractions $V_j'=(H')^{-1/2}L_j'(H')^{-1/2}$ are the compressions of V_j to the **same isometrically identified metric subspace** via $H^{1/2}J(H')^{-1/2}$. In particular use the same positive product-square definition for the smaller response, not an ordinary product asserted positive without commutativity.

Replace each V_j in the full whitened space by its block diagonal part $V_j^\oplus$ with respect to that subspace and its orthogonal complement. It remains a contraction and $\operatorname{rank}(V_j-V_j^\oplus)\le2h$. As (5) is a linear-fractional rational function of its argument with no pole on the closed unit disk, the resolvent identity (or direct linear-fractional subtraction) shows $\operatorname{rank}(a_{N,\alpha_j}(V_j)-a_{N,\alpha_j}(V_j^\oplus))\le2h$; this also follows from the identity for any nonconstant scalar Möbius function by writing it as a constant plus one simple resolvent, or as an affine function if its denominator is constant. By (6), the norm of the difference is at most 2M_r, so its trace norm is at most $4hM_r$. Telescoping the product, without requiring any commutativity among the compressed factors, bounds its trace-norm change by $4h(k-1)M_r^{k-1}$. The trace-norm difference of the squares is at most $8h(k-1)M_r^{2(k-1)}$. Finally the removed block contributes at most $hM_r^{2(k-1)}$. We obtain the uniform estimate
\[
 |F-F'|\le [8(k-1)+1]M_r^{2(k-1)}\,h/N .                                             \tag{9}
\]
This requires no norm or inverse control on H, and no restriction growing with the entire tensor dimension. It includes the raw collision sensors and all repeated gap phases at exactly one, which never become singular in (4)–(5).

B. Now compare **two compatible raw charge models** on the same physical exterior space: collections $A_v=I-C_v$ and $\widetilde A_v=I-\widetilde C_v$ which each satisfy (1)–(3) with its own common invertible X and common charge unitaries, or, more generally, have invertible A_v, strictly positive $A_v+A_v^*$, and yield a positive common H from (2) and contractions $V_j$ from (3). They need not arise from identical underlying Floquet spectra. Suppose their primitive raw differences have ranks $r_0=\operatorname{rank}(A_u-\widetilde A_u)$ and $r_j=\operatorname{rank}(A_{u^{(j)}}-\widetilde A_{u^{(j)}})$. From the exact formula (2) and inverse identity:
\[
 \operatorname{rank}(H-\widetilde H)\le4r_0,\qquad
 \operatorname{rank}(T_v-\widetilde T_v)\le2r_v .                                    \tag{10}
\]
Indeed the H product has three changes with ranks ≤r_0,2r_0,r_0, while the T product has two rank-r_v changes; the inverse operation preserves rank of the difference of invertible matrices. Equation (3) and $L_j=HZ_j$ then give
\[
 \operatorname{rank}(Z_j-\widetilde Z_j)\le2(r_0+r_j),\qquad
 \operatorname{rank}(L_j-\widetilde L_j)\le6r_0+2r_j.                                 \tag{11}
\]
Take a common physical subspace inside the kernels of $H-\widetilde H$ and all $L_j-\widetilde L_j$. Its codimension h is at most $4r_0+\sum_{j<k}(6r_0+2r_j)$, by the rank bound on the intersection. On this physical subspace all the compressed forms are identical, hence the compressed positive sensors coincide exactly. Applying (9) independently to both models proves the **primitive rank estimate**
\[
 \boxed{|F^{\mathrm{raw}}-\widetilde F^{\mathrm{raw}}|\le
 2[8(k-1)+1]M_r^{2(k-1)}\frac{(6k-2)r_0+2\sum_{j<k}r_j}{N}.}                         \tag{12}
\]
This is independent of every condition number, uniformly phase-by-phase and N-by-N, despite the poles approaching the circle, and acts before any spectral ratio, metric recovery or collision calculation. In particular any simultaneous rank-o(N) surgery producing another compatible model preserves the entire fixed-order positive raw limit. This strengthens mere marginal rank interlacing. It does **not** license independent arbitrary low-rank modifications followed by unproved positivity or an assumption of a common metric; compatibility of the comparison collection, or the prescribed simultaneous form compression in part A, is essential. Nor does it assert that arbitrary small-rank physical deletion from the detector yields a new compatible full model. A useful native approximation with primitive rank-o(N) differences remains to be constructed.

The all-order exact input is literal: no stochastic phase samples are introduced, and every raw charge exterior is just another true fixed integer tensor clock of the same original U. The actual asymptotic evaluation of (7), already unresolved at k=2, and the original signed deficit J₂ remain open. The result changes the admissible analytic target to simultaneous raw physical approximations with a rigorous microscopic stability budget, not to an uncontrolled random model.

## 5. Optional direct factorial gates, with uniform rank stability even at exact repeated labels

There is also a direct distinct-label variant of the same raw construction, complementary to the partition subtraction. Put $Z_k=V_k=I$, and for each i<j define the ratio $Z_{ij}=Z_iZ_j^{-1}$ and $V_{ij}=H^{1/2}Z_{ij}H^{-1/2}=V_iV_j^{-1}$. These are unitary in the true common metric model. For $0<\varepsilon<1$ put
\[
        b_\varepsilon(z)=\frac{1-z}{1-(1-\varepsilon)z} .                              \tag{13}
\]
For any contraction D it is well-defined and has norm ≤2, from $b_\varepsilon(D)=I-\varepsilon D[I-(1-\varepsilon)D]^{-1}$ and the Neumann bound. For a finite unitary it converges as ε↓0 in operator norm to the projection $I-E_D(\{1\})$ selecting nonunit phases. In fact this is true for every finite contraction: the eigenspace at eigenvalue 1 is reducing, since $Dx=x$ implies $D^*x=x$ by equality of the contraction norm and $D^*D\le I$; on its finite-dimensional complementary space 1 is not an eigenvalue and the ε→0 inverse has a finite limit. This finite limit need not be uniform in N or a spectral gap.

Insert every pair gate into the product in (7), in any fixed order:
\[
 B_\varepsilon=\prod_{j<k}a_{N,\alpha_j}(V_j)\cdot\prod_{i<j} b_\varepsilon(V_{ij}),
 \qquad F_\varepsilon=N^{-1}\operatorname{Tr}(B_\varepsilon^*B_\varepsilon).           \tag{14}
\]
At each finite N, ε↓0 gives exactly the weighted **distinct-label** joint factorial sensor, since all original factors commute and the product projection removes precisely every collision among the k labels. The already missing all-equal tuples contribute zero to these projections. One may now apply the one-radius convergence criterion directly to $\lim_{\varepsilon\downarrow0}F_\varepsilon$ for each N, without the partition recursion. No uniform interchange of the N→∞ and ε↓0 limits is asserted. The ungated (7) retains the alternative genuinely raw route requiring no such limit.

Both routes are robust to common physical metric-form deletion. For (14) include the forms $L_{ij}=HZ_{ij}$ in the common compression procedure of §4A, **not** ratios of separately compressed elementary unitaries. Their whitened compressed operators are contractions; each gate is linear-fractional with its pole outside the closed unit disk, and its norm is uniformly ≤2 even as ε↓0. Let $m=(k-1)+\binom{k}{2}$ and $K_r=\max(M_r,2)$. The block-diagonal rank argument of (9), now with m factors, gives
\[
        |F_\varepsilon-F_\varepsilon'|\le(8m+1)K_r^{2m}\,h/N                         \tag{15}
\]
for every ε, N and phase vector. The compressed product may not commute, but its square still gives a positive scalar, and each gate on the finite compressed contraction has the finite limit just proved. Thus (15) holds also for the exact factorial gate limits; no uniform rate in ε enters.

For primitive raw comparisons in §4B, now additionally require the pair ratio forms to whiten to contractions on each side (automatic for the actual unitary compatibility of (1)–(3)). For both i,j<k the same rank identity gives $\operatorname{rank}(L_{ij}-\widetilde L_{ij})\le8r_0+2r_i+2r_j$. The anchor forms already have bound $6r_0+2r_i$ in (11). Intersect their kernels and the metric difference kernel as in §4B. Their common physical codimension is bounded by
\[
 h\le(4k^2-6k+6)r_0+2(k-1)\sum_{j<k}r_j.                                           \tag{16}
\]
Combining two applications of (15) gives the analogous primitive-rank continuity of the exact distinct-label sensors with right side $2(8m+1)K_r^{2m}h/N$. This is a fixed-order bound requiring no conditioning in the metrics or gap thresholds. It does not assert an ε_N uniform convergence of the gates themselves, which would require new microscopic information. Together (12) and (15)–(16) treat both collision-retaining raw and directly collision-gated positive tests of the exact same native joint spectrum.

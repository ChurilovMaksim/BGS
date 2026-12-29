# Paired sine-residual cancellation and full native arithmetic-subgroup design at every fixed polynomial spacing

**Registry:** BGS-TRACE-1990. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Full balanced and unbalanced genuine subgroup monitor, any fixed $\beta<1$.** The previous squeezed pairing-chart theorem replaces the usual coherent lower-cap noise O($ N/M^2$) by O($1/M$), but the individual-endpoint cubic sine Egorov residual still forced $ M\gg N^{1/3}$at a chart cutoff scale $\delta=M/N$. We remove this obstruction by an **exact signed cancellation in the tensor sine residual** for a pair of physical endpoints, exploiting their common transport. In adapted center and relative coordinates, the two third-difference operators have opposite leading relative derivative, and their smooth Fourier prefactors agree to first order on the short chord. This gives O($ N^{-2}\delta^{-2}$), not O($ N^{-2}\delta^{-3}$). Together with the iterated exact quantum echo (arbitrary fixed polynomial spacing charge support) and the independently verified squeezed positive pairing-chart drift, this yields the full actual balanced c/log²N gap at every fixed $ h\le N^\beta$, $\beta<1$, as well as the earlier unbalanced strict gap. The result is for actual translated/marked native words at genuinely large residual alphabet $ K=N/h\ge N^{1-\beta}$, not the fixed deterministic unmarked word.

## 1. Statement

Fix $0<\beta<1$ and fixed actual degrees $p,q$. For odd N, $ h\mid N$, $1\le h\le N^\beta$, $ K=N/h$, put $ D_0=R_{p,q}(Z)\otimes D_B$, $ V=R_{p,q}(U_N)\otimes V_B$and $ P_c^{[h]}=K^{-1}\sum_{m\bmod K}e_K(-cm)D_0^{hm}$. Here $ D_B,V_B$are optional arbitrary-dimensional unitaries, $ D_B^N=I$and $[D_B,V_B^{-1}D_BV_B]$ scalar. For all arbitrary affine residues $c_i\bmod K$ and prescribed low cosets $b_i^0\in\{0,\ldots,h-1\}$, uniformly in N,h and that whole spectator class, the triple
\[
        P_{c_2}^{[h]}V D_0^{b_1^0}P_{c_1}^{[h]}V D_0^{b_0^0}P_{c_0}^{[h]}                      \tag{1}
\]
has norm at most $\rho_{p,q,\beta}<1$ for $p\ne q$, and at most $1-c_{r,\beta}/\log^2 N$ on $\mathscr P_{r,N}^\perp\otimes\mathscr B_N$ for $p=q=r\ge1$. Here $\mathscr P_{r,N}$ is the actual collective tensor permutation span. On the actual invariant span the factor action is exactly the spectator-only factor action. The strict unbalanced part is the iterated echo theorem. We prove the balanced extension beyond the squeezed endpoint $h=o(N^{2/3})$ of TRACE1989. All constants are for fixed actual order, not growing actual degree.

## 2. Adapted short-chord Fourier estimates with two signed sine differences

Use the actual ordinary-lift symbol $a=\sum_{k\in\mathcal K}a_k e_k$, a real fixed finite Fourier polynomial, and physical coordinates $ z_i,z'_i\in\mathbb T^2$for outgoing and incoming endpoints in one chosen pairing chart. On incoming operator tensors use transpose quantization. Thus the product quantization of a Fourier factor $ e_k(z_i)$is $ W_k$on that outgoing tensor, and of $ e_k(z'_i)$is $ W_k^{\mathsf T}$on the incoming tensor. For the collective unitary $ K_N^{\otimes r}\otimes\overline{K_N}^{\otimes r}$, the generator is $ iN\tau(\sum_i A_{N,i}-\sum_i A_{N,i}^{\mathsf T})$, with the incoming factors on their own tensor positions. Under a consistent Heisenberg sign convention, the exact commutator residual for a physical-coordinate Fourier generator label k is therefore, **on both endpoints with the same sign**, the same sine residual operator. Indeed transposition reverses the order of the matrix commutator and the minus sign of the incoming generator cancels it. Equivalently, on the ordinary-label Fourier symbol at each endpoint the exact multiplier is, up to a common unit scalar and the chosen overall sign, $2N\sin(\pi\omega(k,l)/N)$ on its mode l, and the classical multiplier is $2\pi\omega(k,l)$. This calculation uses the exact ordinary-lift product, not a local-phase approximation or an incoming symbol with the unreversed generator.

Let $\mathcal T_v f(z)=f(z+v)$ and fix $u_k$ so $e^{2\pi i u_k\cdot l}=e^{\pi i\omega(k,l)}$ on Fourier labels, with the linear lift $u_k$ given by half the alternating form (any consistent sign convention suffices). Put $\epsilon=1/N$ and for a fixed constant directional derivative D write
\[
            \mathcal R_\epsilon(D)=e^{\epsilon D}-e^{-\epsilon D}-2\epsilon D.           \tag{2}
\]
Here $e^{\epsilon D}$ means exact translation by the corresponding constant vector multiplied by $\epsilon$. The residual on one endpoint is exactly a constant times $ N a_k e_k(z_i)\mathcal R_\epsilon(u_k\cdot\nabla_{z_i})$ (or the same common opposite sign), since the sine multiplier is the difference of the two translations divided by i. The same coefficient and orientation occur at its paired incoming endpoint, by the transpose sign calculation above.

Use adapted coordinates $c_i=z_i$ and $d_i=z'_i-z_i$ on the physical torus (local small relative lift on short-chord support). Write $C=u_k\cdot\nabla_{c_i}$, $ D=u_k\cdot\nabla_{d_i}$. The pair of residuals at label k is, with the common scalar and $ Na_k$ temporarily omitted,
\[
   e_k(c_i)\mathcal R_\epsilon(C-D)b+e_k(c_i+d_i)\mathcal R_\epsilon(D)b
   = e_k(c_i)[\mathcal R_\epsilon(C-D)+\mathcal R_\epsilon(D)]b
      +(e_k(c_i+d_i)-e_k(c_i))\mathcal R_\epsilon(D)b .             \tag{3}
\]
This is an exact algebraic identity, including all signs. In particular it does not take an absolute sum over the two independent physical endpoints.

Here b is any smooth short-chord cutoff at scale $\sigma$, or any pullback of such a cutoff by a fixed common smooth one-point map on all actual endpoints (including the uniformly bounded classical partial kick/observation words used in Duhamel). More explicitly on writing $ d_i=\sigma y_i$, the rescaled b in $ (c_1,\ldots,c_r,y_1,\ldots,y_r)$ has support in a fixed bounded set of y and uniform derivatives of every fixed order. This follows, as in the squeezed frame theorem, from the common map F's rescaled difference
\[
         [F(c+\sigma y)-F(c)]/\sigma=\int_0^1 DF(c+t\sigma y)y\,dt
\]
on its small-lift support and the common map's bi-Lipschitz bound. All constants are uniform on the finite word and fixed compact time family. For small $\sigma$, relative lifts on this support are unambiguous. A shift of size O($\epsilon$) in any position preserves a uniformly enlarged rescaled support, provided $\epsilon\le C\sigma$; all needed such shifts below have bounded vectors because k ranges over the fixed finite generator alphabet. The following estimates apply when $\epsilon/\sigma\le1$.

For the first bracket in (3), the operators C,D commute. By oddness of $\mathcal R$ and differentiation along the line $E_t=t C-D$,
\[
 \begin{split}
 [\mathcal R_\epsilon(C-D)+\mathcal R_\epsilon(D)]b
   &=\int_0^1\epsilon (e^{\epsilon E_t}+e^{-\epsilon E_t}-2I) Cb\,dt .                   \tag{4}
 \end{split}
\]
The exact second-difference identity
\[
        e^{\epsilon E}+e^{-\epsilon E}-2I
             =\epsilon^2\int_{-1}^1(1-|s|)e^{s\epsilon E} E^2\,ds                        \tag{5}
\]
follows by two integrations of the one-parameter derivative. Thus (4) is an integral of translates of $\epsilon^3 E_t^2 Cb$. There are at most two relative derivatives; the center derivative C has no $\sigma^{-1}$ cost in the rescaled variables. In every fixed derivative order **of the scaled variables** its norm is O($\epsilon^3\sigma^{-2}$), and its relative support remains uniformly compact after scaling. Multiplication by $ e_k(c_i)$ preserves these bounds.

For the second bracket, the centered third difference remainder has an exact integral representation with third derivatives along D, for example subtract the first-order Taylor terms of $e^{\pm\epsilon D}$ through degree two, whose second-order terms cancel. Hence $\mathcal R_\epsilon(D)b$ has every fixed scaled derivative bounded by O($\epsilon^3\sigma^{-3}$) and uniformly compact rescaled support. On this support
\[
       e_k(c_i+\sigma y_i)-e_k(c_i)
         =\sigma\int_0^1 (y_i\cdot\nabla e_k)(c_i+t\sigma y_i)\,dt                       \tag{6}
\]
has every fixed scaled derivative O($\sigma$). Because shifted cutoff support is still in a fixed bounded rescaled set, (6) is valid there and provides the full missing factor of $\sigma$. Thus the second bracket also has all fixed scaled derivative bounds O($\epsilon^3\sigma^{-2}$). There is no issue at the torus center boundary, where the common map's relative lift and the Fourier prefactors are periodic in c.

A smooth function supported on bounded scaled relative variables with fixed scaled derivatives bounded by A has ordinary Fourier $\ell^1$ norm O(A), uniformly in $\sigma$. For clarity, changing variables $ d=\sigma y$in its coefficient followed by integration by parts in c and y gives for arbitrary fixed sufficiently large m a bound $ C_m A\sigma^{2r}(1+|n|+\sigma|j|)^{-m}$at center/relative labels $ (n,j)$. Summing these integer lattices yields $ C_r A$. The unimodular center/relative physical label transform preserves the unweighted $\ell^1$ norm. Applying this to (3) and restoring N and summing the fixed finite k and r pairs proves the exact collective residual bound
\[
 \boxed{\|\text{quantum-minus-classical generator residual on }b_\sigma\|_{op}
                         \le C_r N^{-2}\sigma^{-2}.}                            \tag{7}
\]
Ordinary Weyl evaluation of every Fourier term is unitary, including all aliases, so no additional dimension or Fourier cutoff cost arises. This is a relative order reduction on the paired short-chord symbol family; one cannot claim (7) for a general symbol with independently varying endpoint cutoffs. The common transport and the exact signed pairing are both essential.

## 3. Scaled capped logarithm with the improved error

For the chart radius $R_\pi$, use exactly the maintained cutoff and capped logarithm
\[
 b_\sigma=\chi(R_\pi/\sigma),\qquad
       f_\delta(R_\pi)=-\int_\delta^{r_0}b_\sigma\,d\sigma/\sigma,
       \qquad \delta=M/(C_1 N).                                      \tag{8}
\]
The fixed smooth cutoff is identically one for argument ≤1/2 and zero for argument ≥1; r0 is a sufficiently small fixed upper radius. For $M\to\infty$, all scales $\sigma\ge\delta$ satisfy the shift condition in §2 for sufficiently large N. Classical common flow pullbacks of bσ stay in that symbol family. Exact unitary Duhamel for one collective actual kick compares each bσ to its classical pullback at a fixed bounded time with error O($N^{-2}\sigma^{-2}$) by (7). Exact bare and Weyl-translation covariance have zero error, and finite word length gives the same order uniformly for the actual coset-perturbed fixed group words. This telescoping uses (7) for the corresponding classical pulled-back cutoff at each intermediate kick, not the evolving quantum symbol. Integrating gives
\[
 \boxed{\|\operatorname{Ad}_{\text{actual collective word}}\operatorname{Op}_N f_\delta-
     \operatorname{Op}_N(f_\delta\circ\text{classical same word})\|_{op}
                          \le C_r N^{-2}\delta^{-2}=O_r(M^{-2}).}               \tag{9}
\]
If the word is realized with subgroup-grid rounded times and low coset perturbations, its associated classical common maps differ in their fixed parameters by O($1/K$), uniformly in the chosen histories. As in the squeezed frame proof, differentiating the rescaled common chord quotient in these parameters preserves uniform scaled derivatives and support; one does not differentiate the two endpoints independently. Consequently their operator Fourier $\ell^1$ comparison costs O($\log N/K$) after integration in (8). This parameter bound concerns the classical comparison only and is independent of the sine cancellation. The usual capped-log operator norm O($\log N$) is unchanged.

## 4. Full polynomial balanced gap with exact squeezed frames

We now combine three established ingredients with (9), specifying all changed parameter margins to avoid extrapolating their previous domains. The iterated echo proof gives actual multiset-pairing support of every balanced near-survivor's actual marginal Husimi weak limit for $h\le N^\beta$ as well: its charge relation and per-equality-class charge balance are established before the final use of $p\ne q$ to force contradiction. The same proof in the balanced case gives only support, not a contraction. For $h=o(\sqrt N)$ this support is also independently in the earlier full subgroup theorem; for $h=O(\sqrt N)$ with a nonzero limiting scale it follows from the critical echo's exact same phase relation. For the supercritical subsequences the bounded-order calibrated echo provides it. Every conditional exact equality pattern has distinct-representative Haar pair law by the same native common observation group invariant uniqueness. This depends on $K\to\infty$ and $h/N\to0$, both valid here. Arbitrary scalar-commutator spectators cancel exactly in those support words; only actual marginal probability is used.

Choose once
\[
               0<\alpha<\min(2/3,1-\beta),\qquad M=\lfloor N^\alpha\rfloor,
               \qquad w=\sqrt M .                                       \tag{10}
\]
There is no lower restriction $\alpha>1/3$ or $\alpha>1/2$. We describe precisely why this is sufficient.

* **Low Weyl delocalization.** The original subgroup comparison for centered actual operator symbols, including orthogonal spectator spectral blocks with re-centered effective twist modulo K, has three main errors $N^{-2}M^3$, $ K^{-2}M^2$, $ M/K$and their extra $ O((M/N)^a)$high Sobolev alias counterparts. These are all bounded by fixed negative powers from (10) and $ K\ge N^{1-\beta}$. Their proof uses no lower bound on M; the former $ M\gg\sqrt N$was needed only for a product coherent lower cap. Thus the stable actual-centered classical gap and sufficiently short $ n_*=\lfloor c_*\log N\rfloor$ artificial-average iteration give, in every actual permutation chart, exactly the prior
\[
               \|(L_M\otimes I_B)x_\pi\|\le C_r(\log N\sqrt L+N^{-\eta_r}) .          \tag{11}
\]
The actual permutation complement implies centered symbol after right multiplication by each tensor permutation, in every spectator direction. The low comparison acts via finite orthogonal spectator phase blocks, independent of spectator dimension. This gives (11) in the entire claimed complement, not only in a rank-one actual state.

* **Squeezed frames.** Use the exact integer-unimodular position transformation $(x,y)\mapsto(c=x,d=y-x)$ and the squeezed periodized gaussian reference $g_{N/w}\otimes g_w$ from the verified squeezed pairing-chart theorem, reindexed separately for each pairing diagram. Since $M\to\infty$, $ M=o(N)$, both widths and both reciprocal widths tend to infinity. Its exact anti-Wick multiplier in adapted center/relative Fourier labels has defect O($|n|/w+w|j|/N$). The paired short-chord scale Fourier sums of these weights are O(1) and O($1/\sigma$), respectively, by the rescaled estimate. Thus (8) and every fixed common-word pullback have squeezed AW error $ O(\log N/w+w/(N\delta))=o(1)$with (10). All these exact positive frame probabilities are probability distributions also for the actual marginal after tracing out spectators. Their fixed-test weak limit is the common usual marginal $\nu$, because the fixed-symbol defect tends to zero; they need not agree at the varying cutoff scale. The commuting relative Weyl observables give the exact relative convolution in each chart; the reference noise second moment is O($ w^2$) in integer Weyl labels. Therefore the squeezed lower cap has mass bounded by $\|(L_M\otimes I_B)x_\pi\|^2+C_r w^2/M^2$, which is o(1) in a putative countersequence $ L\log^2 N\to0$. This proof uses only the squared Weyl coefficient law, not independence of actual endpoint measurements.

* **Positive drift.** Use the genuine fixed sixteen native common words with uniformly positive mean logarithmic small-chord stretch g and a common bi-Lipschitz bound B. Each rounded actual mixed word projectively fixes the full near-survivor with O($\sqrt L$) norm error from the exact all-power subgroup projection identities, independent of the integer powers used. Testing the capped log for a single pairing chart on the actual marginal thus has expectation movement O($\log N\sqrt L$). The improved sine cost (9), rounded-parameter cost O($\log N/K$), and squeezed AW comparison above all tend to zero. This yields zero limiting average capped-log drift separately in each chart's squeezed probability. The lower cap is o(1); on $ B\delta<R_\pi<r_0/(2B)$the mean drift is ≥g, at $ R_\pi\ge Br_0$it is zero, elsewhere it is bounded below by $-\log B$. By common fixed-test weak limit, the closed upper-transition annulus has limsup mass O($ r^2 B^2 r_0^2$), via pairwise Haar on every exact equality pattern whenever a diagram radius is nonzero. The small-radius open region has liminf mass at least $\nu(R_\pi=0)$ before removing its negligible lower cap. Consequently the liminf drift in chart π is at least $g\nu(R_\pi=0)-C_r(\log B)B^2 r_0^2$. Sum the finite r! inequalities. Charge-balanced support gives $\sum_\pi\nu(R_\pi=0)\ge1$; choose r0 fixed sufficiently small and obtain positive liminf (at least g/2), a contradiction. This is exactly the independently reviewed per-chart positive drift argument, with (9) in place of its former O($ N^{-2}\delta^{-3}$) bound. All comparison terms are now o(1) for every fixed $\beta<1$.

If a uniform balanced c/log²N contraction failed, there would exist precisely such a near-survivor countersequence with $L\log^2N\to0$ in the actual permutation complement. The contradiction proves the balanced part of (1). The actual permutation span and its complement reduce all actual collective factors, so the exact invariant spectator-only action remains unchanged. This completes the stated full polynomial-spacing arithmetic-subgroup theorem.

## 5. Exact affine and closed translated-bridge consequences

The exact stabilizing tensor calendar argument remains the same: on the actual invariant span there is the exact conditioned spectator moment; on the actual complement the chronological products of projectors and collective factors have norm bounded by the gap power, grouping exact consecutive triples without overlapping costs, as established previously. For free subgroup marks $b_t=b^0_t+h u_t$ with independent uniform $u_t\bmod K$ and arbitrary surjective affine equations with k scalar rows modulo K, exact character orthogonality has $K^k$ terms. Thus the balanced joint actual-spectator operator deviation from the invariant actual projection times the exact conditioned spectator moment is at most
\[
                K^k\exp[-c_{r,\beta}\lfloor(d-1)/2\rfloor/\log^2N],                      \tag{12}
\]
and the unbalanced full norm at most $K^k\rho_{p,q,\beta}^{\lfloor(d-1)/2\rfloor}$. This works over composite K, every prescribed low mark history, arbitrary allowed affine residues and arbitrary spectator degrees of the scalar-commutator class. Actual trace after a deterministic unit spectator matrix coefficient costs at most $ N^{p+q}$, independent of spectator dimension.

For compatible closed actual translated-kick gauges, the exact subgroup bridge recurrence and gcd phase-coset formulas do not depend on the bound for h; they remain identically valid here. Every allowed low residue path and compatible sparse endpoint anchors on intervals of length ≥2 gives exact 2k' surjective scalar affine equations over K (two last mark columns form a basis modulo K). The conditioned cocycle coordinate coset has size K/g' with $g'=\gcd(K,h,(a_i))$ in the maintained quadratic chain notation, possibly bounded or a singleton. The exact subgroup Gauss Cauchy and linear orthogonality provide the same eventual lower bound per allowed phase and relative equidistribution in its finite coset. By the stable arbitrary-order bare spectator coefficient slicing, the balanced (12) and strict unbalanced power imply uniform all-harmonic actual trace moment decoupling from that exact cocycle law. The same phase-coset Fourier cost ≤2K/g' (and the exact gauge phase correction on actual translated traces) yields full complex Gaussian trace law for actual marked or genuine translated literal kick chronology conditioned on every low residue, compatible sparse anchors, and any nonempty subset of its allowed cocycle phase coset, when $d/\log^3N\to\infty$, $ k'=o(d/\log^3N)$. This is precisely the already verified phase-conditioned proof with (12) as its sole strengthened analytic input; no growth of K/g' is asserted. The free high-coordinate alphabet K still grows by a fixed power of N. Fully deterministic unmarked $ U_N^d$, all fixed zero translations, and the BGS/Sine₂ target are not concluded.

**Dependencies and verification boundary.** Maintained native signed Weyl/transpose calculus (exact odd trace and algebraic rigidity proof §§2, 5, 10), actual pair invariant uniqueness TRACE1917 and positive sixteen-word common shear drift, stable subgroup spectator low-Weyl proof, squeezed frame and per-chart drift TRACE1989 and iterated exact quantum echo TRACE1988 (archival SHA-256 prefixes `49e6d984` and `c4d9a6eb`, respectively). The new analytic step is the exact two-endpoint cancellation (3), the derivative integral (4)–(6), and scaled Fourier/Duhamel estimates (7)–(9). This is an actual signed transport cancellation and permits all fixed polynomial spacings, not an operator norm bound for arbitrary unrelated chart symbols or a growing-actual-order result. Finite and Lean checks cover exact sign and finite-difference kernels and scale budgets, not the full analytic theorem.

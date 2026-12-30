# Exact reciprocal-clock heat cancellation, classification of all universal schedules, and the obstruction at the canonical band

## Scope and normalization

Let $U$ be any $N$-dimensional unitary (no simplicity assumption); $p_m(U)=\mathrm{Tr}(U^m)$, and $P_t f(U)=\mathbb E f(B_tU)$ for normalized unitary Brownian heat, $\mathbb EB_t=e^{-t/2}I$. All sums below involve the **full second moment** $P_t|p_m|^2$, not $|P_t p_m|^2$. No heat is inserted into the definition of the original BGS statistic. The conclusions apply in particular to the specified literal odd-dimensional native $U_N$ at its unchanged physical coupling; they also apply in even finite dimensions as statements about unitary heat, without defining an even-dimensional native map. The original unheated canonical signed $J_2$ remains open.

**Exact cancellation, including all unmatched characters.** For every $N\ge1$, every $A>0$, $T\ge0$, and every initial $U$,
\[
 \sum_{m\ge1}e^{-Am/N}P_{T+A/m}|p_m|^2(U)
 =\sum_{m\ge1}e^{-Am/N}\min(m,N)
 =\frac{1-e^{-A}}{4\sinh^2(A/(2N))}. \tag{1}
\]
The Brownian time is deliberately clock-dependent. The same Brownian path may be used for all clocks because the assertion is linear in expectations. At clocks proportional to $N$, with $T=0$, this is a finite **positive microscopic time**, not zero, and it is not the common constant microscopic time schedule. This is different from the fixed-radius Parseval identity for squared **first** moments in the TRACE2487–2489 packet. Nor is it an inference from the projected matched $8/3$.

**Complete converse for nonrandom schedules.** Fix $N\ge3$. Let real weights $w=(w_m)_{m\ge1}\in\ell^1$, and times $0\le t_m<\infty$. The function
\[
 U\longmapsto\sum_{m\ge1}w_m P_{t_m}|p_m|^2(U)
 \tag{2}
\]
is constant on $U(N)$ if and only if either $w=0$, or there exist $C\ne0$, $A>0$ and $T\ge0$ such that
\[
 t_m=T+A/m,\quad w_m=C e^{-Am/N}\ (m\ge2),\qquad
 w_1=C e^{-A/N}\exp(t_1-T-A).
 \tag{3}
\]
The free finite $t_1\ge0$ is genuine: the first clock has only one nontrivial heat rate, namely $1$. The constant in (2) is its Haar average $\sum_m w_m\min(m,N)$. Even fixed determinant and simple-eigenvalue inputs suffice for the converse. For $N=2$ the cancellation (1) still holds, but its graph is a chain, so the rigidity part is not asserted. For $N=1$ all traces have squared modulus one.

## Exact two-hole graph

Here is the all-clock argument, with the normalization included. Let $S=\{0,\ldots,N-1\}$. Multiply the Weyl alternant with exponent columns $S$ by $p_m$. Its surviving terms move a column $i$ to $i+m\ge N$, since any other destination is occupied. Multiplication by $p_{-m}$ in the same column returns the sea, with exactly $\min(m,N)$ choices. In any other column $j\ne i$, its destination $j-m$ must be strictly negative: the only hole in $S$ was $i$, and $j-m=i$ would imply $j=i+m\notin S$. Thus a nonconstant character removes two holes $i<j$ (now ordered) and adds upper $u\ge N$ and lower $v<0$, with $u+v=i+j$. Conversely there are exactly two ways/clocks:
\[
 M=u-i=j-v,\quad n=u-j=i-v,\qquad M-n=j-i>0. \tag{4}
\]
They produce opposite orientations of the same alternant. Its sorted alternant quotient by the sea is an ordinary irreducible Laurent character, the formulas extending across repeated spectra. Distinct sorted exponent sets are orthonormal by Weyl integration (or integrate the two alternants by Fourier orthogonality). This is the exact all-clock two-hole structure of TRACE2470 and the earlier high-clock two-particle-hole proof. There are finitely many modes per fixed clock; a particular mode occurs in only the two stated clocks.

In the radial normalized heat generator the flat sum of angular second derivatives after conjugation by the centered Weyl denominator has coefficient $1/(2N)$. The increase in centered sum of squares is $u^2+v^2-i^2-j^2=2Mn$, as direct substitution $u=i+M,\ v=j-M$ shows. Thus either orientation is multiplied by $e^{-tMn/N}$. The recentering cancels because the total charge is zero; for even $N$ the local centered half-integer exponents give exactly the same conjugated generator and the character quotient is periodic. See the derivation in the existing proof "Exact finite high-clock two-particle-hole heat compensation and cross-clock covariance", §2. No claim concerns a new Haar character or Brownian generator.

Write $M\sim n$ when at least one such character occurs, equivalently there exist $0\le i<j<N$, $M=n+j-i$, $i-n<0$ and $j+n\ge N$. The coefficient of each associated oriented character in (2) is, up to its fixed sorting sign,
\[
 w_M e^{-t_M Mn/N}-w_n e^{-t_n Mn/N}. \tag{5}
\]
The series (2) is uniformly and $L^2$(Haar) convergent since $|P_t|p_m|^2|\le N^2$. Extraction of any fixed coefficient is legitimate by continuity of the scalar product. Vanishing of each such coefficient suffices for constancy: (2) belongs to the closed span of the constant and the indicated orthonormal functions, and is continuous. Haar has full support. Fixed determinant suffices by central-rotation invariance of (2) and the density of simple spectra on each determinant slice.

For (1), put $w_m=e^{-Am/N}$ and $t_m=T+A/m$. Both terms in (5) are precisely $\exp[-A(M+n)/N-TMn/N]$. Thus the complete signed remainder vanishes. The reference sum follows from $\sum_{m\ge1}\min(m,N)x^m=x(1-x^N)/(1-x)^2$ at $x=e^{-A/N}$.

## Rigidity proof and the one exceptional clock

The clock graph is connected for $N\ge3$: vertices $n\ge N$ connect to $n+1$ and $n+2$ (use holes $0,1$ and $0,2$); all $n\ge1$ connect to $n+N-1$ (holes $0,N-1$). The latter endpoint is in the tail. Since the exponential multipliers are positive and finite, (5) forces any nontrivial solution to have no zero weights and a common sign. Put $\ell_p=\log|w_p|$. For each edge $i\sim j$,
\[
 N(\ell_j-\ell_i)=ij(t_j-t_i). \tag{6}
\]
Summing on a triangle of distinct vertices and dividing by their product yields the collinearity of their three points $(1/i,t_i)$: the cyclic sum of $t_i(1/j-1/k)$ vanishes. Consecutive triples in the tail $n\ge N$ are triangles. Consecutive triangles share two distinct abscissae, so all tail points lie on one line $t_p=T+A/p$. Then (6) gives $\ell_p=\ell_*-Ap/N$ on that tail. Every $2\le n<N$ connects to BOTH $n+N-2$ and $n+N-1$ in the tail (use holes $0,N-2$ and $0,N-1$); these high neighbors connect to one another. The same collinearity and edge equation extend both formulas to every $n\ge2$. Summability forces $A>0$, and the nonnegative tail time limit forces $T\ge0$. At $n=1$, the conditions in (4) force $i=0,j=N-1$, giving the sole neighbor $M=N$. Substitution in (6) gives the displayed formula for $w_1$ exactly. Conversely (3) makes every coefficient (5) zero, including the sole edge at 1. This proves the classification, including real signed weights.

**Time mixtures cannot save a compact positive filter.** Replace $w_m P_{t_m}$ in (2) by $\int_{[0,\infty)} P_t\,\eta_m(dt)$ for finite real measures with $\sum_m\|\eta_m\|_{\rm TV}<\infty$. The same coefficient extraction gives the exact necessary and sufficient condition $\widehat\eta_M(Mn/N)=\widehat\eta_n(Mn/N)$ on every edge, where the hats denote Laplace transforms. If all measures are positive, a nonzero measure has strictly positive transform at every finite rate. The connected graph requires either every clock to be represented or none. This excludes every nontrivial compactly supported clock filter even with arbitrary positive finite-time mixtures chosen separately at each clock. It does not exclude cancellation specific to the one native map. An atom at infinite stationary heat is not an allowed finite-time mixture.

## A pointwise corollary and sharp scope at the canonical band

Positivity of the individual full second moments in (1) gives a genuine dimension-uniform finite-time bound at each adapted heat curve, with no count UI or time averaging: for nonnegative bounded $w$ supported in a compact subinterval of $(0,\infty)$,
\[
 N^{-2}\sum_{p\ge1}w(p/N)P_{T+A/p}|p_p|^2(U)
 \le \|e^{A\cdot}w\|_\infty\,\frac{1-e^{-A}}{4N^2\sinh^2(A/(2N))}. \tag{7}
\]
This covers the literal initial unitary. One cannot read it as an evaluation on an arbitrary chosen band. There is also no universal *positive* lower bound on each band from (1): for a clustered sequence with empty microscopic weak limit the adapted scan is zero on compact positive bands, by the companion Green formula below.

There is an order-one obstruction even with exactly simple spectrum, no intensity loss, and vanishing power traces at every positive $p<N$. Take the rotated regular $N$-gon, any odd $N\to\infty$. For $A=2a$ let $q=e^{-2a}$. The degree-$N$ Blaschke product of its spectrum at radius $e^{-a/N}$ is, up to phase and rotation of the variable, $(z^N-e^{-a})/(1-e^{-a}z^N)$. Thus its index probability is exactly $q\delta_0+(1-q)^2\sum_{j\ge1}q^{j-1}\delta_j$. By the full trace moment identity (8) below, for $1<p/N=u<2$, $T=0$ gives
\[
 P_{2a/p}|p_p|^2/N=(1-q)[1+(u-1)q].
\]
The isolated coefficient term vanishes since $N$ does not divide $p$. Integrating the canonical weight $16(1-4|u-3/2|)_+^2$ of mass $8/3$ symmetric about $3/2$, the limit is $(8/3)(1-q)(1+q/2)$, strictly **below** CUE by $(4/3)(q+q^2)$. This array satisfies the complete exact balance (1) for every $a$ and $T$, and its microscopic intensity remains exactly one. In the unheated canonical band its energy is identically zero. This is a comparator for nonselection by kinematics, not a purported counterexample at the specified native $U_N$. It rules out transferring the global identity to the native compact window solely by positivity, matched-sector calculation or short-trace vanishing.

## Companion: positive invertible Green scan and complete weak-law readout

In this section it suffices to take odd $N$, the convention of the previously verified universal Blaschke-to-full-heat formula. Write $b_k=|\beta_k(a)|^2$ for the genuine Taylor coefficient probabilities of $B_a=D_r^*/D_r$, $D_r(z)=\det(I-e^{-a/N}zU)$, fixing $a>0$. They satisfy $\sum b_k=1,\ \sum k b_k=N,\ b_0=e^{-2a}$. The exact identity in "Positive radial regularity and compact-band time transport of the actual microscopic Dyson trace energy", Eq. (1), with $s=(2a/p)N/(4\pi^2)$ gives at each $p\ge1$
\[
 E_p:=P_{2a/p}|p_p|^2=\frac{b_p}{d}+g_p,\qquad d=4\sinh^2(a/N),\qquad
 g_p=\sum_{k\ge0}\min(p,k)b_k,\quad g_0=0. \tag{8}
\]
This substitution samples a different positive time at each frequency to keep the **same height** in every $b_k$. With $\Delta^2 g_p=g_{p+1}-2g_p+g_{p-1}$, $\Delta^2g_p=-b_p$. Hence
\[
 (d-\Delta^2)g=dE,\qquad 0\le g_p\le N,\qquad
 g_p=d\sum_{j\ge1}\frac{e^{-\lambda|p-j|}-e^{-\lambda(p+j)}}{2\sinh\lambda}E_j,\quad \lambda=2a/N. \tag{9}
\]
The displayed positive Dirichlet Green kernel has zero boundary, and direct substitution gives a unit point source at $j$, using $d=2\cosh\lambda-2$. Its row sums are bounded by $1/d$, by summing the unrestricted full-line kernel. Since $|E_j|\le N^2$ all sums converge. Uniqueness of bounded solutions with zero boundary follows because homogeneous solutions are linear combinations of $e^{\pm\lambda p}$. This recovers every $b_p=d(E_p-g_p)$, and hence the whole ordinary degree probability from the scan. At $p=1$, the kernel row is exactly $e^{-\lambda j}$ and $g_1=1-b_0$, an independent derivation of (1) at $T=0$. Applying $P_T$ to the identity extends it to all $T$.

The limiting form is invertible as well. If the probability measures $\mu_N=\sum b_k\delta_{k/N}$ converge weakly to a probability $\mu$, then vaguely on $(0,\infty)$
\[
 N^{-2}\sum_{p\ge1}E_p\delta_{p/N}\ \longrightarrow\
 \mathcal L_a(\mu)=\frac{\mu|_{(0,\infty)}}{4a^2}
       + h(u)\,du,\qquad h(u)=\int\min(u,v)\,\mu(dv). \tag{10}
\]
This follows directly from (8), $N^2 d\to4a^2$ and uniform compact Riemann sums for the bounded Lipschitz family $u\mapsto\min(u,v)$ times any continuous compact probe. The weak first moment bound $\int v\,d\mu\le1$ follows from the finite mean one, without UI. Conversely (10) determines $\mu$ uniquely among probabilities of finite first moment: in distributions on $(0,\infty)$, $-h''=\mu|_{(0,\infty)}$, $h(0)=0$, $h$ bounded; therefore $(1-\partial_u^2/(4a^2))h=\mathcal L_a(\mu)$. The homogeneous bounded Dirichlet solution is zero (in distributions a homogeneous solution is a sum of the two exponential fundamental solutions). Recover the positive-axis measure from $-h''$ and its missing atom at 0 from total mass one. The finite means one give tightness of $\mu_N$, so even *convergence* to a particular admissible scan limit is equivalent to convergence to its unique inverse. If the original common-origin spectra converge weakly to $\Xi$, Theorem B of TRACE2419 provides the required $\mu=\mu_{\Xi,a}$ without count UI. Thus, no averaging in time is needed on this particular scan. An empty limiting process has $\mu=\delta_0$, yielding zero on every such positive band (e.g. all eigenvalues coincident; origin mass of their compact visibility is $O(1/N)$).

**Full weak-law readout from second moments, using only positive integer shifted copies.** One ordinary unreplicated scan is not generally complete: for example a random shift of the periodic configuration with cyclic gaps $(1/2,1,3/2)$ and its reflection are distinct stationary laws but have identical ordinary scans at every height. This follows by periodic finite arrays on circles of odd length $3(2k+1)$ and complex conjugation of the starting unitary; ordinary heat power-squares are invariant under conjugation of all matrix entries. But *positive* integer probes suffice for full identifiability. Given rational shifts $s_j$ and positive integers $k_j$ of odd total $K$, let $W_N=\bigoplus_j(e^{2\pi i s_j/N}U_N)^{\oplus k_j}$, dimension $D=KN$. Use one base width $a>0$, hence height $Ka$ for this scan of $W_N$ (same actual radius $e^{-a/N}$). This is a deliberately specified deterministic probe of the original spectrum: the shifted copies share their **entire** spectrum, not independent samples. Only the probe is heated in the positive second moment. Define its reference as $\mathcal L_{Ka}(\mu)$ in (10), with $\mu$ specified by the characteristic function
\[
 \widehat\mu(Kt)=
 \mathbb E_\Xi e\!\left(\sum_j k_j\int_0^t R_{\Xi,a}(s_j+v)\,dv\right),
 \quad R_{\Xi,a}(s)=\int\frac{2a\,\Xi(dy)}{a^2+4\pi^2(y+s)^2},
 \quad e(v)=e^{2\pi i v}. \tag{11}
\]
All stationary target processes of intensity at most one are allowed. The reference for the BGS target is taken on one common Sine$_2$ configuration, not the CUE scan of size $D$. Measures in (11) exist as phase-field spectral probabilities (via the finite-interval Plancherel construction of TRACE2419); their first moments are at most one by the same phase-derivative and one-sided support argument below for subsequential limits. For a general target, nonnegative support also follows by approximating it locally by periodic configurations in expectation, or by the analyticity of integer Blaschke products. Alternatively it suffices here to take any stationary target realizable as a weak subsequential limit of unit-intensity periodic arrays, including Sine$_2$ via CUE. This last formulation alone is used in the theorem, so no realizability assertion is required.

For every such fixed target, the full original common-origin laws converge weakly to it if and only if **all the above quadratic scans** converge vaguely on positive compact clock bands to (10)–(11). To prove necessity, the Blaschke product for the block sum using the common radius is, up to a constant phase, exactly $\prod_j B_a(e(s_j/N)z)^{k_j}$. Parseval for its increment at shift $Kt/D=t/N$ gives (11) with the actual periodically unfolded native configuration. Passing to any point-process weak limit uses the bounded complex exponential and the uniform first-moment tail of the Cauchy kernels as in TRACE2419, Eq. (12). This gives weak index measure convergence (the characteristic function at zero is continuous); the finite mean remains bounded. Apply (10). For target Sine$_2$ the reference may equivalently be obtained by this calculation on finite Haar spectra, averaging with their shared origin and using their known weak local convergence; all formulas are linear in the mean index probability.

For sufficiency, any subsequence has a weakly convergent further subsequence of rooted spectra by exact intensity one and compact count tightness. Let its weak limit be $\Xi'$. Necessity and invertibility of (10) imply equality of (11) for $\Xi'$ and the target at every fixed shift list and every positive integer vector of odd total. For any positive vector $\lambda$, let $t\downarrow0$ and choose $k_j(t)=\lfloor\lambda_j/t\rfloor$ (eventually positive), adjusting one entry by one to make the total odd. Then $t k_j(t)\to\lambda_j$, while $t^{-1}\int_0^t R_{\Xi,a}(s_j+v)dv\to R_{\Xi,a}(s_j)$ almost surely by continuity. There is no uniform large-replica assumption: equality is first established **on limiting laws** separately for every fixed integer vector and every $t$. Dominated convergence now yields equality of joint characteristic functions of the field at every positive frequency vector. Zero coordinates follow by continuity. For each fixed nonnegative $\lambda$, using $c\lambda$ for all $c\ge0$ and complex conjugation for $c<0$ gives the whole one-dimensional characteristic function of the nonnegative variable $\lambda\cdot R$. Thus its Laplace transform agrees, yielding equality of the joint Laplace transform on the positive orthant and therefore the joint laws of the nonnegative fields. All finite lists of rational shifts determine their continuous-field laws. The single Cauchy-width field determines the original point-process law by the semigroup and analytic continuation/approximate-identity argument of TRACE2419, §2. This proves sufficiency without fractional powers, signed replicas, count-square UI, or an assumption of independent phase copies. It is an identification theorem, not an actual estimate on replicated native scans, and says nothing by itself about unbounded unheated pair moments.

**Dependency and scope note.** Direct inputs: the native finite two-hole Weyl character algebra (TRACE2470 and the high-clock heat generator derivation), frozen positive Blaschke full heat moment formula (TRACE2487–2489 packet, above Eq. (8)), and the ordinary/finite-shift point field transform, weak continuity and Cauchy-width uniqueness in TRACE2419. Formula (1) and the classification are independently proved without the frozen heat-to-Blaschke input. This work does not assert bibliographic priority for Weyl characters, Green kernels or inverse transforms.


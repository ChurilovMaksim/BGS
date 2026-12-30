# Fixed toral metaplectics: infinite order exactly characterizes affine free scrambling of the Planck mark, not unheated spectral chaos

Let \(T\in{\rm SL}_2(\mathbb Z)\) be **fixed** independently of dimension and \(U_N(T)\) its canonical unitary metaplectic implementation on the odd torus of dimension \(N\). Precisely, with Weyls in the modular midpoint gauge, \(\mathrm{Ad}(U_N(T)) W_d=W_{Td}\) for \(d\in(\mathbb Z/N)^2\); the implementing unitary is unique up to scalar. Existence also follows directly: \(W_d\mapsto W_{Td}\) preserves the modular Weyl product and adjoint (as \(T\) preserves the symplectic form), so is a star automorphism of the full matrix algebra, hence inner. To see the last step without external input, take the images of the matrix diagonal units, choose a unit vector in the first rank-one range, and transport it with the images of the first column units; this gives an orthonormal basis implementing every matrix unit. In the ordinary integer Weyl gauge phases may appear; they have unit modulus. Choose any scalar of modulus one for each \(U_N(T)\). The Gaussian mark \(H_N\) and its law \(\mu\) are the *same actual centered Planck model* of 0dbb27fc/31159233: the definition of this mark uses the coherent frame, not the dynamics. Only the propagator has been replaced by the comparator \(U_N(T)\).

**Classification.** The following are equivalent:

1. \(T\) has infinite order in \(\mathrm{SL}_2(\mathbb Z)\).
2. On every prespecified translated integer calendar of diverging length \(T_N\), \((H_N,U_N(T)^m)\) converges in all fixed normalized mixed star moments in **mean absolute error over the calendar** to the free pair \((h,v)\) with \(h\) of law \(\mu\) and \(v\) Haar unitary.
3. The same mark propagated at arbitrary finitely many distinct fixed affine integer slopes, with arbitrary deterministic dimension-dependent offsets, converges in this same sense to freely independent copies of \(\mu\).

The probability modes of ab222a07 apply: in probability on odd \(N\to\infty\), almost surely on \(N=41^n\) with arbitrary interdimension couplings, and uniform over all intervals of divergent prescribed minimum length in each fixed polynomial clock horizon. This is a comparator classification, *not* a claim that the actual kicked map is metaplectic. In particular neither hyperbolicity nor positive Lyapunov exponent is necessary in this class. The fixed, smooth zero-entropy shear below satisfies the complete marked conclusion and yet has a provably non-Sine unheated local spectrum with divergent normalized band form factor. No new dynamics is chosen in response to the time or the realization of the mark.

## 1. From the exact metaplectic aperture to all-order affine freeness

With \(\Phi\) as in ab222a07 §1, the actual two-ended soft return, in HS dimension \(N^2\), is exactly
\[
 S_{k,N}=N^{-1}\sum_{d\bmod N}\Phi(d)\Phi(T^k d).
\]
Its normalized scale is \(N^{-1}\), not \(N^{-2}\). For each **fixed** signed integer \(k\), take centered representatives and split the first Gaussian at \(|d|=D\sqrt N\). Its exterior contribution is uniformly \(o_D(1)\), since \(\sup\Phi\le C\) and its normalized Gaussian lattice tail is uniformly small. On the compact part \(T^k\) is fixed, so eventually there is no wrap in either label; all noncentral Gaussian images are exponentially small. Riemann summation on the two-dimensional \(N^{-1/2}\) mesh gives
\[
 \lim_{N\to\infty} S_{k,N}
   =\int_{\mathbb R^2} e^{-\pi(|z|^2+|T^kz|^2)/2}\,dz
   ={2\over\sqrt{\det(I+T^{k\top}T^k)}}
   ={2\over\sqrt{2+\|T^k\|_F^2}}=:s_k.                                   \tag{1}
\]
For an infinite-order integer matrix \(\|T^k\|_F\to\infty\) as \(|k|\to\infty\): bounded integer matrices form a finite set and a repeated power would imply finite order. Thus \(s_k\to0\) without any hyperbolicity hypothesis.

Here is why *fixed*-clock estimates give the needed arbitrary shifted-calendar conclusion without passing a fixed-time Egorov formula directly to Heisenberg time. \(S_{k,N}\ge0\), and it is a Fourier coefficient of a positive measure \(\sigma_N\): take the spectral measure of \(D_\Phi/\sqrt N\) for conjugation by \(\mathrm{Ad}(U_N(T))\) on the HS operators of the operator Hilbert space. Its total mass \(S_{0,N}\) is bounded. For a fixed integer \(H\), every arc of radius \(c/H\) has mass at most
\[
 {C\over H}\sum_{|k|\le H}|S_{k,N}|
\]
by integrating the positive normalized Fejér kernel centered there. After \(N\to\infty\) this upper bound tends to zero as \(H\to\infty\) by (1) and Cesàro. For any interval of length \(L\ge 2H\), its mean Fourier coefficient is the integral against \(\sigma_N\) of the shifted normalized exponential sum, bounded by one near angular zero and \(C H/L\) off the radius-\(c/H\) arc. Consequently the limsup over arbitrary translated \(L=T_N\to\infty\) of the mean of the positive numbers \(S_{k,N}\) is zero, first keeping \(H\) fixed, then sending \(H\to\infty\). This handles arbitrarily slow clocks and even exceptionally short periods of the finite quantization if these periods diverge. No bound uniform in \(k\) was assumed in (1).

For explicit self-containment about the single-ended input in ab222a07: its positive-Gaussian mixed comparison (4) gives \(S(A,I)\le\sqrt{S(A,A)S(I,I)}\). Multiplying \(W_e^* A W_d\) inside a single trace and putting \(k=e-d\) expresses \(S(A,I)\) exactly as
\[
 \sum_k |\tau(W_k^*A)|^2\,N^{-1}\sum_d\Phi(d)\Phi(d+k).
\]
On each fixed shortest-label square \(|k|_*\le D\sqrt N\) the last factor is bounded **below** by \(c_D>0\): take a fixed square of \(cN\) labels near zero on which both envelope factors are bounded below. Thus the Weyl mass of \(A=U^m\) in each such square tends to zero in calendar mean. The multiplier tails of each \(\mathcal C_\nu\) from ab222a07 vanish outside growing squares. Exact \(\sum_k|\tau(W_k^*A)|^2=1\) finishes (3) there. Both shifted-return hypotheses used in that source are now proved for the comparator. All subsequent Gaussian Wick, shortest-component, purity, remote-unitary and concentration arguments in ab222a07 §§2–4 use only these two propagator estimates and the same one-date mark. They yield conclusions 2 and 3. This single-ended comparison is also established for arbitrary deterministic unitaries in the companion 28a12f7a.

If \(T^q=I\) for a fixed \(q\ge1\), exact modular Egorov implies \(U_N(T)^q\) commutes with every Weyl, hence is scalar. At the positive-density clocks \(q\mid m\), \(|\tau(U_N(T)^m)|=1\), incompatible with 2. At these dates \(H_m=H\) exactly, and \(\tau H^2\to\int x^2d\mu=1/2\) rather than the centered mixed second moment zero. This disproves 3 already for slopes 0 and 1 and zero offsets. This necessity concerns the stated **canonical** implementation, not an arbitrary time-dependent affine translation.

## 2. A fixed integrable shear whose complete *unheated* microscopic law is arithmetic

Let \(p=41,\ N=p^n\) and
\[
     Ue_j=\exp(2\pi i j^2/N)e_j,\qquad j\in\mathbb Z/N.
\]
Conjugating an ordinary Weyl gives the slope-two shear on its frequency and a harmless phase; in the modular midpoint convention the phase in this Weyl covariance is exact as well. Depending on position-shift convention the shear is \(b\mapsto b+2a\) or its inverse. The underlying map fixes the position coordinate, has iterates of derivative growing only linearly, and is a parabolic integrable toral automorphism. This is a single fixed classical map quantized in all dimensions, *not* a varying large shear. Equation (1) gives \(s_k=(1+k^2)^{-1/2}\). It therefore exhibits the full affine free-shift/marked Haar law of §1.

We next compute the original, noiseless unfolded point process itself, at a uniform angular origin, period \(N\) in unfolded units. Let \(\Theta\) be uniform in \([0,1)\), independent of a compatible uniform residue \(K\) modulo all powers of \(p\) (equivalently, one infinite sequence of independent uniform base-\(p\) digits). For a nonzero such residue \(u\) write \(v_p(u)\) for its largest divisibility exponent. Define
\[
 M(u)=
 \begin{cases}
  2p^r,&v_p(u)=2r\text{ and }u/p^{2r}\bmod p\text{ is a nonzero square},\\
  0,&\text{otherwise}.
 \end{cases}
\]
The value at \(u=0\) may be specified arbitrarily; no \(K+\ell\), \(\ell\in\mathbb Z\), equals zero with positive probability. The exact local weak limit of the original spectrum is
\[
              \Xi=\sum_{\ell\in\mathbb Z} M(K+\ell)\,\delta_{\ell-\Theta}. \tag{2}
\]
Indeed use the common coupling of the finite uniform root by \(K\bmod p^n+\Theta\). The atom at \(\ell-\Theta\) has multiplicity the number of \(j\bmod p^n\) with \(j^2\equiv K+\ell\bmod p^n\). Once \(n>v_p(K+\ell)\), it has exactly the displayed value: an odd valuation is impossible, an even valuation \(2r\) reduces to a unit square equation modulo \(p^{n-2r}\). Each of the two simple square roots of a square nonzero residue modulo \(p\) lifts uniquely one power at a time (the linear coefficient \(2j\) is a unit), and the free extra \(r\) digits yield \(p^r\) lifts of each reduced root. A nonsquare unit has none. For every fixed finite set of \(\ell\)'s these multiplicities stabilize simultaneously almost surely. This proves local vague convergence under the coupling and hence weak convergence in distribution; it asserts no coupling of separate physical experiments.

This limiting point process is stationary and ergodic of intensity exactly one. Shifting the origin by an integer adds that integer to \(K\); invariance under the unit shift forces a bounded invariant function at each fixed \(\Theta\) to be constant in \(K\): conditional averages on the finite residue algebras are invariant under a transitive cyclic permutation, and these finite-prefix approximations converge in \(L^1\). Invariance under all real shifts now forces constancy in \(\Theta\) also, by invariance of Lebesgue measure under rotations (or invariance under a countable dense subgroup followed by \(L^1\) continuity). Stationarity itself follows from the uniform carry in \(K\) and rotation in \(\Theta\). At each grid position the event giving \(M=2p^r\) has probability \((1-p^{-1})p^{-2r}/2\). Thus \(\mathbb E M=1\), whereas \(\mathbb E M^2=\infty\). All occupied locations have even multiplicity, at least one doubled site occurs in every \(p\) consecutive grid positions (the class \(1\bmod p\) is a unit square), and all distinct locations are at least one unfolded unit apart. This law is not Sine, Poisson or empty; its failure of Sine has nothing to do with loss of the mean intensity.

There is also an exact unmarked positive-band obstruction. For integer \(m\),
\[
 {|\operatorname{Tr}U^m|^2\over N}
 ={1\over N}\sum_{j,k\bmod N}e^{2\pi i m(j^2-k^2)/N}=\gcd(m,N).             \tag{3}
\]
Use the bijection \((j,k)\mapsto(j-k,j+k)\) since \(N\) is odd. The inner character sum is \(N\) precisely when \(N\) divides \(m(j-k)\), zero otherwise. For any fixed bounded-variation compactly supported weight \(w\) on \((0,\infty)\), in particular the canonical positive band,
\[
 N^{-2}\sum_{m\ge1} w(m/N)|\operatorname{Tr}U^m|^2
    =(1-1/p)n\int_0^\infty w(t)\,dt+O_w(1).                                \tag{4}
\]
Indeed \(\gcd(m,p^n)=1+\sum_{s=1}^n(p^s-p^{s-1}){\bf1}_{p^s\mid m}\); each corresponding Riemann sum with mesh \(p^s/N\) differs from its integral by \(O_w(p^s/N)\), summable geometrically. At unit weight over a complete clock period the value is exactly \(1+(1-1/p)n\). Thus the raw positive-band statistic diverges for a nonnegative test of nonzero integral, despite the all-orders free propagation law with the **same** physical mark. There is no contradiction: raw \(|\operatorname{Tr}U^m|^2/N\) is a dimension-amplified statistic not determined by the unscaled normalized star moments in §1.

**Sources/position.** The comparison uses the true mark covariance/one-date law 0dbb27fc and 31159233, the all-order criterion proof ab222a07 and its companion 28a12f7a for the general single-aperture reduction (also checked directly above). Primary context includes Andries–Benatti–De Cock–Fannes, [multi-time averages on quantized tori](https://arxiv.org/abs/math-ph/9901010), and Pogorzelska–Alicki, [numerical toral measurement/freeness comparisons](https://arxiv.org/abs/quant-ph/0611092); the separate positioning_and_scope.md for ab222a07 gives additional precise comparisons. Free independence has been proposed as a signature for other observable classes, models and time limits. This example tests only the precise frozen random Planck mark and calendar normalization stated here. It refutes inference of microscopic BGS or classical hyperbolicity from **that** complete statistic, not every proposed use of free probability in quantum chaos. No new external mathematical contract or proof of the original kicked-map BGS conjecture.

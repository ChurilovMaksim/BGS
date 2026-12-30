# The full additive center/relative coproduct decomposes exactly into a finite torus of twisted source-sector traces

**Scope.** This is a constructive companion to the exact additive level coproduct source SHA 3122b2ab14028a321057f96cb474f981b6a34f1674418e3483b4c20d6c38ccff. All source levels are odd; the auxiliary target levels, some even, are the canonical ordinary comb Hilbert spaces of that source. We retain all relative modes and all finite deck sectors. The entire auxiliary trace has an exact decomposition into twisted original-generator source traces. For equal source levels and fixed r, only (r!)² sectors occur, independently of N and of clock. The zero-twist source tensor is extracted by an exact finite Fourier projector, not an ensemble substitution. This is an interlevel identity; it does not evaluate these twisted traces or provide an estimate of the original microscopic limit.

## 1. Deck projections with no growing multiplicity at equal levels

Keep the weighted isogeny A, source diagonal F=diag(n_1,...,n_r), target D=diag(d_0,...,d_{r-1}), A^T F A=D, Delta=|det A|. In the target ordinary position grid Y=prod_a ((1/d_a)Z/Z) introduce
\[
 H=\{y\in Y:A y=0\pmod{\mathbb Z^r}\},\qquad
 V=\{y\in Y:F A y\in\mathbb Z^r\}.
\]
H is the position deck group, has size Delta, and V is the valid grid of the zero-twist source; |V|=Delta prod_i n_i. Write
\[
 \mathcal L=A^T F\mathbb Z^r/D\mathbb Z^r
       \subset \mathbb Z^r/D\mathbb Z^r .
\tag{1}
\]
It is well-defined because D Z^r⊂A^T F Z^r, and is isomorphic to Z^r/A Z^r. Thus |L|=Delta. As A^-1=D^-1 A^T F, we have H=D^-1 L in Y. The annihilator V^perp on the dual group of Y is *exactly* L: for k=A^T F v, e(k·y)=e(v^T F A y)=1 on V; this subgroup has the same size Delta as V^perp (index of V in Y). In particular H⊂V, and for k,l in L the pairing k^T D^-1 l is integral, also directly equal to v^T F w for representatives k=A^T F v, l=A^T F w.

On tensor_a H_{d_a}, let M_k f(y)=e(k·y) f(y) and T_l f(y)=f(y+D^-1 l). For k,l in L these commute, since the phase commutator is e(k^T D^-1 l)=1. They constitute an honest abelian unitary deck group L×L, order Delta². The range projection of the zero-twist J in the coproduct theorem is therefore the exact Fourier average
\[
 \boxed{\ P={1\over\Delta^2}\sum_{k,l\in\mathcal L} M_k T_l.\ }\tag{2}
\]
Indeed averaging the M_k imposes support on V, and averaging T_l projects onto invariance under H on that support, equivalent to being constant on each of the Delta preimages. They are commuting orthogonal projections.

For equal n_i=N, Delta=r!, so (2) has constant-many terms for each fixed number of copies. These are geometric deck operations of the auxiliary isogeny, not statistical independence of physical phases or adaptively chosen path constraints.

## 2. Twisted comb Hilbert spaces and the exact joint sector decomposition

For a single positive source level n and twist theta=(theta_q,theta_p) in (R/Z)^2, let H_n^theta be the twisted comb model: position grid (j+theta_q)/n, j integer, coefficient extension f_{j+n}=e(theta_p)f_j, with norm over n consecutive j. Its distribution realization is
\[
 \mathcal C_{n,\theta}f=n^{-1/2}
 \sum_{j\in\mathbb Z} f_j\delta(q-(j+\theta_q)/n).
\tag{3}
\]
The ordinary integer Weyl R_{(a,b),n}=(-1)^{n ab}T^{plane}_{(a,b)} acts on (3) by the character e(b theta_q−a theta_p): substitute the support and use its quasi-periodic coefficient. Conversely these two coordinate characters impose precisely this support and coefficient extension. Periodization of a Schwartz function into this model has coefficients
\[
 (\Theta_{n,\theta}\psi)_j=n^{-1/2}
 \sum_{a\in\mathbb Z}e(-a\theta_p)\psi((j+\theta_q)/n+a).
\]
Poisson summation with the character twist is the same proof as for the zero-character model; its pairing identity makes unitary plane maps intertwining integer translations descend as unitary maps between the relevant twisted combs. Changing representatives theta_q,theta_p by integers describes the same distribution subspace with the same norm (just reindexing or phases), so there is no ambiguity in the return traces below.

Write Z=A^{-T}Z^r/Z^r, of size Delta. Choose theta_q,theta_p in Z (arrays over source levels), and write theta_i=(theta_{q,i},theta_{p,i}). For y in target grid Y with F A y−theta_q integral, define
\[
  (J_\theta f)(y)=\Delta^{-1/2} f_{F A y-\theta_q},
\tag{4}
\]
where f is a tensor source coefficient vector with the prescribed quasi-periodic extensions. Otherwise set (4) to zero. This is well-defined on Y modulo integer y, since theta_p^T A m is integral for m∈Z^r. Every shifted source point x=(j+theta_q)/n has exactly Delta preimages in Y: A^-1(x+z)=D^-1 A^T(j+theta_q+Fz) is in Y precisely using A^T theta_q integral. All quasi-periodic factors have modulus one, so J_theta is an isometry.

For k=A^T F v and l=A^T F w representing L, the two deck characters on the image of J_theta are
\[
 M_k J_\theta=e(v^T\theta_q)J_\theta,\qquad
 T_l J_\theta=e(w^T\theta_p)J_\theta .
\tag{5}
\]
The first follows from the support condition; the second from x→x+w and integer coefficient extension. These characters are well-defined since changing v or w by A times an integer gives trivial character on Z. Conversely all Delta characters of L∼=Z^r/A Z^r are obtained this way. The Delta² images are mutually orthogonal by the distinct deck-character eigenvalues, and each has dimension prod n_i. Their total dimension equals prod d_a = Delta² prod n_i. Hence they form the **entire** auxiliary Hilbert space, an exact direct sum of tensor products of source twisted comb spaces. In particular P is exactly the theta_q=theta_p=0 sector projector.

## 3. Full dynamical covariance of the sectors

In the source twist theta_i the ordinary Weyl (integer labels) acts as
\[
 (W_n^{\theta_i}(k,l)u)_j=
 e\big(k(j+\theta_{q,i}+l/2)/n\big)u_{j+l},
\]
using the quasi-periodic coefficient extension. This follows by sampling the same plane ordinary Weyl translation. The proof of (5) in the main coproduct source works identically on the shifted grids:
\[
 J_\theta W_{n_i}^{\theta_i,(i)}(d)
 =\left(\bigotimes_a W_{d_a}(A_{ia}d)\right)J_\theta .
\tag{6}
\]
The shifts preserve validity, and the half-phase equality is still exactly A D^-1 A^T=F^-1.

Since the integer metaplectic L preserves the parity signs, its plane unitary maps source twisted space theta_i to space L theta_i, by ordinary covariance of the two integer translation characters. Denote the induced unitary by B_n(theta_i):H_n^{theta_i}→H_n^{L theta_i}. Let
\[
 V_n(\theta_i)=e^{i\tau n A_n^{L\theta_i}} B_n(\theta_i),
 \qquad A_n^{\vartheta}=\sum_d g_d W_n^{\vartheta}(d),
\]
where g is the true ordinary physical symbol with its +1/2 correction. These are plane-defined twisted maps, not an assumption of independent spectral randomness. For theta_i=0 they reduce to V_n(0)=zeta_n^-1 U_n with the exact scalar zeta_n=e_8(3n−1).

The source array (theta_q,theta_p) is mapped by L simultaneously on copy indices, so Z×Z is stable. The real coordinate pullback C_A of product combs in (3) again equals Delta times the target comb of J_theta f: the distribution Jacobian and coefficient normalization are exactly the same as in the main source. The shifted source phases are retained by (4). Since C_A intertwines the bare plane metaplectics as in (6) of that source, the fixed target bare product maps J_theta to J_{L theta} times the product of B_{n_i}(theta_i). Using (6) for the actual correlated kick then gives the full exact block covariance
\[
 \boxed{\ 
 \widetilde U_{\mathbf n} J_\theta
 =\left(\prod_i\zeta_{n_i}\right)
       J_{L\theta}\bigotimes_i V_{n_i}(\theta_i).\ }\tag{7}
\]
This uses precisely the same full interacting auxiliary U_tilde, including its globally fixed scalar, as the zero-sector coproduct. No further averaging or replacing the nonlinear map is involved.

Equivalently the auxiliary kick commutes with the finite deck group: each image of a source Weyl in (6) shifts within a valid-grid coset and its phase multiplier is invariant along H. The bare auxiliary maps permute deck operators by the dual integer linear action, with no extra phase: relative to ordinary Weyls M_kT_l differs by exp(−pi i k^T D^-1 l), where the pairing is integral on L. Under bare covariance (k,l)→(3k+2l,4k+3l); the new pairing minus the old one is 12<k,k>+16<k,l>+6<l,l>, an even integer. Thus the sign is preserved. These checks are consistent with (7); the distribution proof already fixes all phases.

## 4. Exact all-clock sum and finite Fourier recovery of the original trace

For a positive integer clock m let V_n^(m)(theta)=V_n(L^(m−1)theta)...V_n(theta), well-defined between character Hilbert spaces by their actual plane descent. Equation (7) and the orthogonal sector decomposition imply
\[
 \boxed{\ 
 \operatorname{Tr}\widetilde U_{\mathbf n}^{m}
 =\left(\prod_i\zeta_{n_i}\right)^m
 \sum_{\substack{\theta_q,\theta_p\in Z\\L^m\theta=\theta}}
    \prod_i\operatorname{Tr} V_{n_i}^{(m)}(\theta_i).
 \ }\tag{8}
\]
Only returned sectors can contribute to the trace; offdiagonal blocks in the orthogonal sector decomposition have zero trace. Since equivalent twists modulo integers are actual identical distribution spaces, the return trace needs no arbitrary chosen closing branch phase.

More generally for a marked deck trace with k=A^T F v, l=A^T F w, weight the summand of (8) by e(v^T theta_q+w^T theta_p). Finite Fourier inversion on L×L then picks out any specified returned twist sector. In particular its trivial-character coefficient is
\[
 {1\over\Delta^2}\sum_{k,l\in\mathcal L}
             \operatorname{Tr}(M_k T_l \widetilde U_{\mathbf n}^m)
       =\prod_i\operatorname{Tr} U_{n_i}^m .
\]
This reproduces exactly the earlier intertwining trace with explicit finite deck projection. For r=2 positive equal N the group Delta=2 gives four sectors and the modulus of that coefficient is the true |p_m|². The source pair is U_N tensor U_N, not conjugate; the target center 2N is auxiliary. For r=3 positive equal odd N, Delta=6 gives 36 sectors, center 3N odd, and the 2/3 power of that coefficient's modulus is |p_m|². The clock may be arbitrarily large.

**What tracing the relative factor accomplishes, and what it does not.** Equations (7)–(8) are a full spectral decomposition by finite flat-character sectors, not just classical diagonal orbits or a relative oscillator approximation. They identify the complete interacting auxiliary trace with finitely many exact twisted source trace products, not a separately evaluated center trace. For equal levels these are constant-many sectors; nevertheless every sector retains genuine full nonlinear physical phases and long-clock trace values. There is no independent Haar averaging over twists (finite character projection is exact). Nothing here bounds the signed interacting sector traces at m~N, and the explicit interaction of the frozen main coproduct remains of order one in its generator. Thus retaining relative degrees of freedom yields an exact global interlevel identity, but it does not in itself evaluate the original L_N(s), V_N, J2 or weak limit.

Classical context: theta-group isogeny and flat-character decomposition are standard geometry (Mumford theta groups). We prove the needed finite deck/comb decomposition explicitly using the exact ordinary phase convention of the physical model; source input is the frozen main coproduct and its checked odd comb descent, not a new independent phase premise or a novelty claim for classical isogeny theory.

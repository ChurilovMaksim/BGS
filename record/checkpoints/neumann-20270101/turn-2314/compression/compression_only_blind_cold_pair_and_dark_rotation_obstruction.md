# A single compression tests the complete cold pair limit; exact charged Hardy annihilations and hidden winding

**Inputs and scope.** Use the one frozen good physical port of the companion 63e45eb4 (or average over an independent exact Haar port). Only the eigenvalues with algebraic multiplicity of the one actual compression are needed for the following **uniform global phase** criterion. No target two-dimensional resonance law, original eigenangles, output eigenvectors, or choices of a boundary condition tuned to the spectrum. This is a new open-data criterion and exact positive trace separation, NOT a proof its two native hypotheses hold.

## 1. Recover the full phase-blind experiment from the open spectrum alone

Fix \(P=vv^*, Q=I-P,\ C=QU|_{v^\perp}\), dimension \(N-1\); \(A=QU\) on the full space has the same nonzero eigenvalues and one additional zero. Set \(d(z)=\det(I-zC)\) and
\[
 S(z)=zv^*U(I-zA)^{-1}v,\qquad
 p_q(z)=\det(I-z[Q+qP]U)=d(z)(1-q S(z)),\quad |q|=1 .              \tag{1}
\]
This follows from the one-dimensional determinant lemma and the block triangular form of \(A\). With \(n(z)=d(z)S(z)\), the self-inversive relation for the polynomial \(p_q=d-qn\) gives
\[
 n(z)=(-1)^{N+1}\det U\,z^N\overline{d(1/\bar z)}.
\]
Indeed coefficient reversal of a unitary characteristic polynomial has constant \((-1)^Nq\det U\); equate the terms linear in \(q\). Thus up to a single unimodular constant (absorbed by a UNIFORM \(q\)),
\[
 S(z)=z\prod_{|\eta|<1}\frac{z-\bar\eta}{1-z\eta},                  \tag{2}
\]
where \(\eta\) are the eigenvalues of \(C\), including zeros with multiplicity. For \(|\eta|=1\) the numerator is \(-\bar\eta(1-z\eta)\): its factor cancels from \(S\), but **the eigenvalue remains with its original multiplicity in EVERY output \(p_q\)** via \(d\). There is no cyclicity assumption. The other eigenvalues of the output are the reciprocals \(z^{-1}\in\mathbb T\) of the boundary solutions \(qS(z)=1\). These roots are simple before adding any coincident dark labels; (2) has strictly positive angular derivative. The phase-dependent eigenvalue distribution jointly at all translated windows with the SAME \(q\), plus every scalar below, therefore follows exactly from the original single open spectrum. This is not a phase-labelled reconstruction for a prechosen nonuniform phase law when \(\det U\) is unknown.

An intrinsic realization useful for self-averaging is the following. Record \(D_N\), the point measure of the unit-modulus dark eigenvalues on the unfolded circle; put
\[
 d\sigma_N(x)=\frac{1}{N}\left[1+\sum_{|\eta|<1}
 \frac{1-|\eta|^2}{|e^{-2\pi ix/N}-\bar\eta|^2}\right]dx .          \tag{3}
\]
It is the positive angular phase travel in turns of \(S(e^{-2\pi ix/N})\) when the physical unfolded coordinate increases (the actual argument decreases). Its mass per period is \(1+\#\{|\eta|<1\}\); \(D_N+\sigma_N\) has normalized intensity one. At a uniform origin, take \(u\) uniform on \([0,1)\) independent of the ENTIRE rooted pair \((D_N,\sigma_N)\). For \(C(t)=\sigma_N((0,t])\) at \(t\ge0\), \(C(t)=-\sigma_N((t,0])\) at \(t<0\), the exact uniform-phase output satisfies jointly for any finite list of intervals
\[
 Y((a,b])=D_N((a,b])+\lfloor u+C(b)\rfloor-\lfloor u+C(a)\rfloor . \tag{4}
\]
At deterministic endpoints, orientation/sign of the uniform phase offset is immaterial, but ONE \(u\) is shared across all observations. Formula (4) passes to stationary vague limits \((D,\sigma)\), even if \(\sigma\) develops atoms. Indeed the endpoint counts/integrals converge at a.s. continuity endpoints by stationarity and their finite mean mass; after adjoining independent uniform \(u\), all the floors have probability zero of a discontinuity. Rational intervals and tightness determine the resulting point law. Thus no local analytic Schur compact limit may silently replace (3), which can have a singular boundary part.

A purely open sufficient route to phase-blind ergodicity is that every limiting base \((D,\sigma)\) is ergodic and for no \(k\in\mathbb Z\setminus\{0\}\) does there exist a measurable unit-modulus \(b\) on that base with
\[
 b(\theta_t\omega)=e^{2\pi i k C_\omega(t)} b(\omega)
 \quad\text{for all rational }t\text{ up to null sets}.              \tag{5}
\]
The product extension is spatial translation on the base plus addition of \(C_\omega(t)\) modulo one on \(u\). Fourier-expand an invariant bounded function in \(u\); its mode 0 is constant, and each higher mode's absolute value is base invariant. A nonzero such coefficient divided by its (constant) modulus would yield (5), with possibly opposite integer sign. So the extension and its point-process factor (4) are ergodic. This is a sufficient measurable-circle criterion, not a proof of (5)'s failure for the native tower or a claim that ergodicity of the base alone suffices. It is different from real additive escaped Herglotz gauge coboundaries. Rooting a stationary circle measure creates the additive cocycle under fixed translations; with atoms, use rational endpoints of zero fixed mass first.

## 2. Positive scalar energy and exact full pair equivalence

Write \(r=e^{-a/N}\) with a single fixed \(a>0\). The following positive scalar depends only on the same open spectrum:
\[
 {\cal O}_{N,a} =
 {1\over N^2}\sum_{m\ge1}r^{2m}|\operatorname{Tr}C^m|^2+
 {1\over N^2}\int_{\mathbb T}
 \frac{|zS'(z)|^2}{1-|S(z)|^2}\bigg|_{z=r e^{it}}\frac{dt}{2\pi}.    \tag{6}
\]
In fact this is EXACTLY \(N^{-2}\sum_{m\ge1}r^{2m}\mathbb E_q|\operatorname{Tr}([Q+qP]U)^m|^2\). The logarithmic \(z\)-derivative of (1) gives analytic trace generating function equal to the open trace generating function plus \(qzS'(z)/(1-qS(z))\); its \(q\)-mean is the open term. Phase Parseval gives the positive fraction in (6); origin Parseval gives the trace sum. Alternatively the coefficient of \(q^k\) at time \(m\) is \((m/k)[z^m]S(z)^k\) for \(1\le k\le m\). These series converge at every \(r<1\); no phase averaging of separate independent time observations occurs. The open trace includes ALL dark eigenvalues. In particular at the finite radius (6) bounds below the open trace energy, and its nonnegative correction is bounded above by
\[
 {r^2\over N^2(1-r^2)^2}\int(1-|S(re^{it})|^2)\,{dt\over2\pi},
                                                                    \tag{7}
\]
by Schwarz–Pick. This is a bound for the actual compression with no model assumption. It need not by itself yield the sine threshold.

**Criterion.** Original cold weak unit Sine₂ **and** uniform integrability of the squares of all fixed-window counts hold if and only if (i) the laws of (4) satisfy the bounded spatial self-averaging criterion (7) of the parent (for all subsequences; a single frozen native port suffices), and (ii) at one fixed \(a>0\)
\[
 \limsup_N {\cal O}_{N,a}\le C_*(a):=\frac{1-e^{-2a}}{4a^2}.         \tag{8}
\]
Consequently the canonical \(J_2\to-4/3\) follows on the literal tower IF these two open-data tests are proved there. There is no claim of an equivalence with the scalar \(J_2\) by itself. Either direction may also use Haar-direction annealing, with (6) appropriately averaged over that one sampled port.

Proof. The normalized circular Poisson density of the uniform-phase closed output is \(L_{a,N}=(1/N)\sum_j(1-r^2)/|1-r e^{i(t+\theta_j)}|^2\). It has exact mean one and exact second moment \(1+2{\cal O}_{N,a}\) under common uniform angle \(t\) and uniform \(q\). An upper bound gives uniform second moments of every fixed-window count, since the nonnegative unfolded kernel is uniformly bounded below on any fixed window at this fixed \(a\). Hence first counts are UI (do NOT infer squared UI yet). Blind rigidity identifies every ergodic subsequential output as Sine₂ of density \(\lambda\), equal to the input; the first-count UI now forces \(\lambda=1\). At fixed \(a\), the density variables converge in law to the Poisson-smoothed unit Sine density: for common-origin tails outside radius \(R\) the kernel is bounded by \(C_a/(1+x^2)\), and exact first intensity gives \(O_a(1/R)\) in mean. The sine second moment is \(1+2\int_0^\infty e^{-2at}\min(t,1)dt=1+2C_*(a)\): its factorial kernel is \(1-(\sin\pi x/\pi x)^2\); the total centered structure factor is \(\min(|t|,1)\) in cycles per unfolded unit. Thus (8) and the weak lower bound give convergence of the second moment to the second moment of the limit. The nonnegative squares are now UI by convergence in law and of their expectations. A fixed-window count is bounded by a constant times \(L_{a,N}\); square UI follows for the phase output. Interlacing with the actual input gives \(C_X(I)\le C_Y(I)+1\) for each fixed interval (including multiplicities), hence input square UI, and the known native weak/pair transfer applies. This adapts the already maintained single-positive-Abel mixture pin, not a new sine structure-factor constant.

Conversely if the actual input has weak unit Sine and fixed-window squared-count UI, the genuine phase continuity and sine invariance yield weak unit Sine output (for the one frozen good port by the corresponding companion). Interlacing gives its own fixed-window square UI. Truncate the Poisson kernel at \(R\); the \(L^2\) norm of the omitted tail is \(O_a(1/R)\) uniformly, by summing \(C_a(1+j^2)^{-1}\|C_{[j,j+1]}\|_2\) over unit bins using stationarity. The compact part has converging second moments by UI and the weak law. Hence (8) holds with equality; spatial ergodicity of sine gives (i). In particular, without (8), along an ergodic-output subsequence one has either unit density and \(\liminf {\cal O}_{N,a}\ge C_*(a)\), or lower density and \({\cal O}_{N,a}\to\infty\) for EVERY fixed \(a>0\). Otherwise a bounded further energy subsequence would force preservation of first intensity. No such inequality need hold for an arbitrary unprepared port.

Sharp seed control: uniform spectral weights on a simple rigid \(N\)-clock give \(S=z^N\), \(C\) nilpotent, \({\cal O}_{N,a}=1/(e^{2a}-1)\) and every phase just rotates the same clock. Its mixed output is spatially ergodic but its input is not sine. At \(a=2\) the normalized energy is even below (8). This does not satisfy the independent Haar or genuine good fixed-design port hypothesis.

## 3. Exact unequal-charge Hardy jets, and their limit

For every actual finite open Schur function (2), put \(b_{k,m}=[z^m]S^k\). For \(k>\ell\ge1\),
\[
 \sum_m m^j b_{k,m}\overline{b_{\ell,m}}=0
 \qquad(0\le j\le k-\ell).                                          \tag{9}
\]
Indeed \(D^j S^k\), \(D=z\,d/dz\), contains a factor \(S^{k-j}\); cancel against \(\overline S^\ell=S^{-\ell}\) on the circle. The remaining analytic function has zero at zero since \(D\) preserves the vanishing order at zero of every factor it differentiates, and the net order is at least \(k-\ell>0\). Radius one is legitimate for each finite rational inner function after the dark factors were removed. The full common-root correlation of \(k\) holomorphic shifted factors and \(\ell\) antiholomorphic shifted factors has all mixed jets through total order \(k-\ell\) zero when all offsets coincide: differentiate the antiholomorphic boundary factors as reciprocals \(1/S\); each differentiation can cost at most one extra uncancelled \(S\), and the same zero-order check holds at zero. Thus this is stronger than analytic mean zero of purely positive products or plain orthogonality at zero shift. For the genuine two-offset matrix element at scaled separation \(t\), (9) yields the unconditional bound
\[
 \left|\sum_m b_{k,m}\overline{b_{\ell,m}}e^{imt/N}\right|
 \le |t|\sqrt{k\ell}\,(\deg S)/N .                                   \tag{10}
\]
Use \(|e^{ih}-1|\le |h|\) and \(\sum m |b_{k,m}|^2=k\deg S\) (boundary winding) on either side. Higher Taylor bounds involve actual higher return moments not uniformly controlled by winding. In particular no vanishing at a **fixed nonzero** offset follows from (9),(10).

Even vanishing of ALL genuinely unbalanced multi-offset moments of the local Schur field itself is insufficient in general. Fix an integer \(m\ge2\), take \(N=mM\) (choose \(m=41\) on the 41-tower if desired), take \(M\) random teeth with the circular beta density \(\beta=2m\), and put \(m\) labels at each tooth. Use a genuine independent \(N\)-Haar direction. Aggregating its squared coordinates gives independent-of-teeth Dirichlet\((m,\ldots,m)\) weights. With conjugate tooth positions if necessary, the active Schur function is \(S=z f\), where \(f\) is the disk Schur function of this circular spectral measure. Killip–Nenciu, *Matrix models for circular ensembles*, Proposition 4.2, equations (4.3),(4.4), printed pp.15–16 in arXiv:math/0410034, gives independent rotation-invariant Verblunsky parameters for exactly this joint tooth-and-weight law. Schur recursion \(f_j=(\alpha_j+zf_{j+1})/(1+\bar\alpha_j z f_{j+1})\) with terminal unit \(\alpha\) shows multiplying all parameters by a common unit multiplier multiplies \(f\), hence \(S\), by that multiplier. The distribution of the ENTIRE finite active analytic function is invariant under every such rotation. Thus every genuinely unbalanced mixed bounded product at different fixed offsets and disk heights (even at boundary points with the common origin) has zero expectation. The unweighted input nevertheless converges to \(m\) times the tooth counting measure of density \(1/m\) with Sine\(_{2m}\) tooth law (the circular beta local limit, e.g. Najnudel–Virág, Theorem 13). Its total density is one and it is not simple. The dark multiplicity \(m-1\) travels with each tooth, thereby retaining relative phase information invisible in the marginal law of \(S\). These are comparison arrays, not physical BGS.

For finite simplicity, split each tooth into \(m\) deterministic distinct angular offsets of size at most \(\epsilon_N=o(1/N)\); distinct other teeth have continuous joint laws, so the resulting spectrum is simple almost surely. For each fixed \(N\) use the same true individual Haar weights before and after splitting. As offsets shrink, the circle boundary values of \(S\) converge away from the finite original tooth set for almost every angle and realization, via the weighted scalar finite resolvent and its Schur transform; \(|S|\le1\) allows dominated convergence of the common-origin mean absolute difference. Choose deterministic offsets small enough to make this expectation \(<1/N\). Angular translation preserves this mean, and Poisson extension bounds the same \(L^1\) difference at every smaller radius. A telescoping bound therefore gives convergence of EVERY fixed-order mixed moment, uniformly even over all predetermined angular offsets and radii at that order. The unmarked process still has the same multiplicity limit, since unfolded movements are \(o(1)\). Finite dark counts are now zero, but near-boundary zeros of the compression can deposit singular winding in (3). Omitting the angle-speed record because each finite spectrum is simple would thus be unsafe. For the counterexample the invariance is an ensemble statement as is the assumed moment test; no claim of uniform convergence of arbitrary empirical high moments after conditioning on a chosen circular beta sample.

**Prior and status.** The finite Clark correspondence and its dark factor are classical/maintained; compare TRACE2036, native_reversible_one_port_complex_resonance_law.md (SHA256 ed83f0777891ed77886554c9901485860dc60e9642793f041cc05f2bde2ce904), and TRACE1869, native_regularized_clark_mean_transfer.md (dbaff46713733d9d09c109c63a89414637fb57adc0d992ba8fa0eec3bc63c35c). The existing complete identification in TRACE2036 assumes an identified two-dimensional resonance DPP; here (4),(8) require neither that law nor a width-cutoff estimate. See also the already maintained single-positive-Abel Ward mixture pin (1ca6c95fdc85743e0674967d29721f576584b62e0b3058c0edb7b591ead778a2) for the universal sine threshold. Primary comparison sources: https://arxiv.org/pdf/math/0410034#page=15 , https://doi.org/10.1155/S1073792804141597 , https://doi.org/10.1007/s00440-021-01034-8 . Neither (5) nor (8) is established on the fixed-strength physical tail. Exact (6),(7),(9),(10) do hold there.

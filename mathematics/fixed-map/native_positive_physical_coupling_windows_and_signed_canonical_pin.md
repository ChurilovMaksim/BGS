# Positive physical coupling windows at the literal canonical pin

Fix the actual map $U=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on the native tower and the original squared-tent band $x=m/N\in[5/4,b],\ b=7/4$. Write
\[
 q_m(h)=N^{-1}\operatorname{Tr}[(e^{ihA_N/N}U)^m],\qquad
 V(h)=\sum_m w(m/N)|q_m(h)|^2 .
\]
Thus $h$ changes **only** the one real physical coupling by $h/N^2$. Use the actual fixed-center signed word amplitudes $\Psi_\tau(X,Y)$ and normalized generator difference $D=(\sum a_{X_j}-\sum a_{Y_j})/m$. Their **physical Fourier frequency** is $\omega=xD$, not $D$ or $N D$. The zero and arbitrarily near-zero charges are never thrown away. In what follows the deterministic functions $V$ and $V^2$ are integrated against specified *positive real* coupling distributions; these are neither independent row phases nor a random propagator at each clock. Two unconditioned expectations below use the same physical family at all clocks.

## An unconditional identity from two positive windows, without variance information

Let $d_c$ be the actual scalar pressure cutoff in the companion `native_fixed_kick_canonical_charge_cutoff_and_pressure_curvature.md`, and fix $B>b d_c$. For $b'>0$ let $P_{b'}F=\int_{\mathbb R}F(h) [(3b'/(4\pi))\operatorname{sinc}^4(b'h/2)]\,dh$ where $\operatorname{sinc}(t)=\sin(t)/t$ continuously at zero. Then some $\epsilon>0$ satisfies, on the **unrescaled** original canonical scale,
\[
 V(0)=\frac{P_B V-12P_{2B}V+32P_{4B}V}{21}+O(N^{-\epsilon}).       \tag{1}
\]
Equivalently the two honest positive means are the probability mixture $(P_B+32P_{4B})/33$ and $P_{2B}$, with respective coefficients $11/7$ and $-4/7$. Their error amplification in uniform additive norm is at most $15/7$. Each of the original three distributions may independently be conditioned on $|h|\le N^\alpha$ for any fixed $1/3<\alpha<1$ without changing (1) beyond a possibly smaller power. Thus genuine two-window benchmarks tending to $8/3$ would suffice **without a rate, a fourth-moment hypothesis, or a full parameter profile**. No value of either of these positive means is proved here.

Here is why signed cancellation may safely precede physical averaging. The actual scalar macroscopic entropy bound at literal $\tau$ continues to hold with the extra phase $e^{ihxD}$ uniformly for $|h|\le N^\alpha$ for each fixed $\alpha<1$. Indeed in its Fourier-reader proof translate the imaginary tilt by $xh$ on the two shores; take any $\alpha<\beta<1$, cut the reader at $N^\beta$, and allow $O(N^\beta)$ imaginary tilt in the same Schur flags. Their trace-norm invariance error times $\log N$ is $O((\log N)(N^\beta+\log N)/N)=o(1)$. The fixed real entropy tilt and fixed support cone do not change; tails past $N^\beta$ are smaller than any prescribed power after sufficiently many fixed integrations by parts. The same argument applies separately to either shore. Choose a smooth compact $\chi$ equal to one on a neighborhood of $[-d_c,d_c]$, supported where $|D|<B/b$. Multiplying $1-\chi$ by a smooth physical-range cutoff if needed, the strict pressure gap gives a finite exponential polynomial $F(h)$ (the canonical sum filtered by $\chi(D)$), with frequencies in $[-B,B]$, for which
\[
 |V(h)-F(h)|=O(N^{-c})\quad (|h|\le N^\alpha),\qquad
 |V(h)|+|F(h)|=O(N)\quad (h\in{\mathbb R}).                           \tag{2}
\]
For the last bound, express the smooth $\chi$ by its fixed $L^1$ Fourier transform. In each integrand the two shores are powers of genuine unitaries at a real shift, so their unnormalized trace product is at most $N^2$, uniformly in $h$. No absolute sum over individual word weights is used. Nor is the filtered scalar $F$ assumed nonnegative.

The Fourier multiplier of $P_{b'}$ at $\omega$ is
\[
 K(\omega/b'),\qquad K(u)=(2-|u|)_+^3/4-(1-|u|)_+^3 .
\]
Indeed the transform of the fourth sinc power is the convolution of four uniform intervals and normalization gives $K(0)=1$. On $|u|\le1$ it is exactly $1-3u^2/2+3|u|^3/4$. The coefficients $(1,-12,32)/21$ at frequency scales $(B,2B,4B)$ sum to one and cancel **both** nonconstant powers exactly. Consequently their combination applied to $F$ gives $F(0)$ at each finite $N$, no matter how close the physical frequencies are or what the signs of their coefficients may be. Apply (2), and use the $O(H^{-3})$ probability tails at $H=N^\alpha$ to discard the remote error at a cost $O(NH^{-3})$. This proves (1), including conditioning (the omitted mass and normalizing constants are estimated with the same global bound). Every positive mean in (1) itself has a **computed exact** whole-pair sum with multiplier $K(xD/b')$; the numerical value or limit of that signed sum is not supplied by this identity.

**Two strictly local probability windows are enough, too.** For any fixed $r>0$ and positive even integer $l$ take the real integrable signed kernel
\[
 k_l(h)=\frac{\sin[(B+2r)h]}{\pi h}\,
             \operatorname{sinc}^2(rh/2)\operatorname{sinc}^{\,l}(rh/l).
\]
Its Fourier transform is the indicator of $[-B-2r,B+2r]$ convolved with the probability law of two independent uniform intervals of radius $r/2$ and $l$ intervals of radius $r/l$, centered. The smoothing law has support $[-2r,2r]$ and no endpoint atom. Thus the transform equals one on $[-B,B]$, and $\int k_l=1$. We have $|k_l(h)|\le C_{B,r}(1+|h|)^{-3}$, and for $|h|\ge 2l/r$ gain a factor $2^{-l}$. Take $l$ the next even integer above $C\log N$ for a sufficiently large fixed $C$. Truncate $k_l$ at $H=2l/r$ and divide by its signed mass $1+O(2^{-l})$. Its positive and negative parts have masses $M_+,M_-$, respectively, and define two probability distributions $P_+,P_-$ by dividing by their respective masses. They are nonzero for all large $N$: near zero the kernel is positive, while on a fixed interior interval of the first negative sine lobe avoiding the other zeros it tends uniformly to the strictly negative kernel with the last sinc factor removed. Now $M_+-M_-=1,\ M_++M_-\le C_{B,r}$ and
\[
 V(0)=M_+P_+V-M_-P_-V+O(N^{-c'}).
                                                                            \tag{3}
\]
Indeed before truncation $\int k_l F=F(0)$ exactly on each finite physical frequency; outside $[-H,H]$ amplitude $O(N)$ costs $O(N2^{-l})$, while inside (2) costs $O(N^{-c}\|k_l\|_1)$. Both inputs in (3) have absolutely continuous, nonnegative densities supported strictly within a **true coupling displacement** $O((\log N)/N^2)$, not just most of their mass there. There is no atom at the answer and no shared determinant/spectral side data. Their positive mixture/difference is a signed estimator; a single positive unbiased reproducer of an open band would have to be a point mass. In fact equality $\mathbb E e^{i\omega h}=1$ on any open interval containing zero forces $h=0$ almost surely, by equality in the triangle inequality at two incommensurate nonzero frequencies.

## A sharp *single* positive window: pin versus true first and second moments

For $a>0$ let $\mathbb E_a$ refer instead to the single probability density
\[
 p_a(h)=\frac{2a^3}{\pi(a^2+h^2)^2},\qquad
 k_a(t)=(1+a|t|)e^{-a|t|}.
\]
Thus $\mathbb E_a V$ is *exactly* the complete signed two-word sum with multiplier $k_a(xD)$. Similarly $\mathbb E_a V^2$ is the complete four-word two-clock sum with multiplier $k_a(xD+x'D')$, **not** a product of the two one-clock multipliers. Subtract the squared first moment to obtain the true nonnegative variance. This includes every possible cancellation with zero/small frequency and between clocks.

We need a sharp analytic inequality independent of frequency spacings. If $f(h)=\sum_j c_j e^{i\omega_j h}$ with all frequencies in an interval of length $W$, then
\[
 |f(0)|^2\le(1+a W/4)\,\mathbb E_a|f|^2.                               \tag{4}
\]
If that interval contains zero, there is also
\[
 |f(0)-\mathbb E_a f|^2\le(aW/4)\,\mathbb E_a|f-\mathbb E_a f|^2.       \tag{5}
\]
Both constants are sharp across unrestricted finite exponential polynomials with dense frequencies in the indicated interval (include zero for the centered statement). These are ambient constants, not assertions about optimality for the native spectrum.

Here are details. For the finite frequency dictionary its Gram is $k_a(u-v)$ since $k_a(t)=\int e^{ith}p_a(h)\,dh$, as follows by differentiating the Cauchy transform or directly by Fourier inversion. The Fourier image of $L^2(p_a\,dh)$ under $r\mapsto H(u)=\int e^{iuh}r(h)p_a(h)\,dh$ has squared norm, by Plancherel,
\[
 \|H\|_{\cal H}^2=(4a^3)^{-1}
       \int_{\mathbb R}(|H''|^2+2a^2|H'|^2+a^4|H|^2)\,du .
\]
The transform is injective, and every $H\in H^2(\mathbb R)$ is in this image: inverse Fourier followed by division by the strictly positive density gives finite $L^2(p_a)$ norm by this same identity. For an interval $[u_-,u_+]$ extend the constant one there by $k_a$ measured from its nearest endpoint outside. Its value and first derivative match at the endpoints. This is the least-energy $H^2$ extension: the difference of any two extensions and its first derivative vanish on the boundary, and twice integrating by parts on each half-line gives zero cross term with this extension since $(\partial^2-a^2)^2 k_a=0$ away from the contact. Equivalently first approximate zero-boundary variations by smooth compactly supported ones on the half-lines. For an interval of zero length use the single centered reproducing kernel. Each exterior half contributes half the norm one of the full kernel $k_a$ (its transform representer at zero has norm one). The constant interval contributes $aW/4$. Therefore the minimum squared norm of an evaluation representer is $1+aW/4$. Restriction to any finite dictionary can only lower this norm, and increasing a countable dense dictionary recovers it by continuity of $H$ and orthogonal projection. This proves the sharp form of (4). In the input $L^2(p_a)$, the evaluation representer pairs to one with the frequency-zero constant if present; removing that orthogonal component leaves squared norm $aW/4$ for (5), with the same closed-span sharpness. Complex amplitudes need no positivity assumption.

For a finite dimension put $\Delta_A=\lambda_{\max}(A_N)-\lambda_{\min}(A_N)$. Each one-clock single-shore amplitude has true frequency interval of width $x\Delta_A$. Apply (4) and sum over $m$ with the positive actual weight. The scalar $V$ itself is an exponential polynomial in $[-b\Delta_A,b\Delta_A]$; (5) applies with zero included. These give the **exact finite** inequalities
\[
 V(0)\le(1+ab\Delta_A/4)\mathbb E_a V,\qquad
 |V(0)-\mathbb E_a V|\le\sqrt{ab\Delta_A/2}\ \operatorname{SD}_a(V).   \tag{6}
\]
They hold at any real center without an entropy hypothesis. At the literal pin the pressure improves both bandwidths. With $J$ the one-shore invariant energy deficit of the companion, let $W_{1/4}=\operatorname{diam}\{u:J(u)\le\Lambda/4\}$. For each fixed $a_{\max},\eta>0$ there are power-small errors uniformly in $0<a\le a_{\max}$ such that
\[
\begin{split}
 \sqrt{V(0)} &\le \sqrt{1+ ab(W_{1/4}+\eta)/4}\ \sqrt{\mathbb E_a V}
                      +O(N^{-\epsilon_\eta}),\\
 |V(0)-\mathbb E_a V|
      &\le\sqrt{ab(d_c+\eta)/2}\ \operatorname{SD}_a(V)
                      +O(N^{-\epsilon_\eta}).
\end{split}                                                              \tag{7}
\]
Indeed by (2) with the appropriate slack the scalar retained band has width $2b(d_c+\eta)$. Globally its residual is $O(N)$ and the density has $O_{a_{\max}}(H^{-3})$ tail. Hence the residual is $O(N^{-\epsilon})$ in $L^2(p_a)$ for fixed $2/3<\alpha<1,\ H=N^\alpha$, as well as pointwise at zero. Centering is a contraction in $L^2$, so (5) for the filtered scalar yields the second line of (7) by triangle inequality. For the first line take a smooth single-shore energy cutoff supported in an interval of length at most $W_{1/4}+\eta$ and identically one near $\{J\le\Lambda/4\}$. By the one-shore entropy bound the discarded *raw* amplitude has exponent strictly below $1/2$ per clock, uniformly for $|h|\le N^\alpha$ (including superpolynomial bounds off the admissible body). Normalize by $N$ and sum its squares over $O(N)$ clocks to obtain power-small residual vector norm. Globally the retained and discarded normalized amplitudes are bounded per clock by fixed Fourier $L^1$ norms, so the vector has squared-norm budget $O(N)$. Its residual thus also has power-small norm in the time-parameter $L^2(p_a; \ell^2_m(w))$, even if only $\alpha>1/3$ is used. Apply (4) separately on each true one-shore band, sum in $m$, and use the triangle inequality before squaring again. This is why the improved statement has additive error for the **square root**, not unconditionally for the growing energy. The means, including the second moment if used, may be conditioned on $|h|\le N^\alpha,\ \alpha>2/3$ at power-small cost: globally $|V|^2=O(N^2)$. For standard deviations compare in $L^2$ (or compare variance using the global $O(N)$ bound on the means and the tail separately).

In particular, for $a=a_N\downarrow0$, $\mathbb E_{a_N}V\to8/3$ alone yields $\limsup V(0)\le8/3$. Adding $a_N\operatorname{Var}_{a_N}V\to0$ gives the true two-sided limit at the literal pin. For fixed $a>0$ convergence of the single positive mean and vanishing variance also suffice. These are **sufficient measured conditions**, not facts proved for these moments. The unconditional identities (1),(3) need no fourth reading; neither route proves weak Sine statistics.

**Why both shape and target matter.** If an atomless probability $\mu$ has any positive exponential moment $\int e^{c|h|}d\mu<\infty$ (in particular a fixed positive compact window or a Gaussian), then for every nondegenerate interval of permitted frequencies there is **no** uniform finite $C$ with $|f(0)|^2\le C\int |f|^2d\mu$ for every such finite exponential polynomial. Otherwise Riesz representation on their closed span would give $r\in L^2(\mu)$ with the Fourier transform of $r\,d\mu$ equal to one on the interval (up to conjugation). By Cauchy it extends holomorphically to $|\Im z|<c/2$. The identity theorem and uniqueness for Fourier transforms of finite measures would force $r\,d\mu=\delta_0$, impossible. Polynomially tailed $p_a$ avoids that obstruction; conditioning here is permitted through the additional **native global polynomial growth**, not a universal compact-window constant. This is not a counterexample for the literal matrix curve or an optimal native condition number. The Matérn spectral/Sobolev correspondence is classical (e.g. [Lindgren–Rue–Lindström, section 2](https://doi.org/10.1111/j.1467-9868.2011.00777.x)); the elementary finite-band proof above fixes our normalization. TRACE418 concerns a physical *relative short echo*, and the companion physical-current estimate proves local symmetric stability on a much smaller single-endpoint displacement without a benchmark. Here the exact native pair/four-word multipliers, entropy-admissible bandwidth at **canonical additive scale**, and positive real-window transfer are the point. No scientific-priority claim is made for elementary Fourier window identities or the abstract reproducing kernel.

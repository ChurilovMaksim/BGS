# A critical Gaussian envelope and shrinking central-charge bounds for the actual coherent Heisenberg trace

**Scalar application.** Work in the actual generator eigenbasis of the odd-dimensional fixed $U_N=e^{iN10^{-80}A_N}M_N$. For length-$m$ rooted cycles put $A(x)=\prod_j(U_N)_{x_{j+1}x_j}$, $\Psi(x,y)=A(x)\overline{A(y)}$ and $D=(\sum_j a_{x_j}-a_{y_j})/m$; no word restrictions, kick or origin averages are imposed. Both the Fourier difference and its sign are literal. Use $m/N$ in a fixed compact subset of $(0,\infty)$. Write $g$ for the ordinary-chart energy and $\sigma_g^2>0$ for its actual area Green–Kubo variance. Set $T=\lfloor\kappa\log N\rfloor$ for a sufficiently small fixed $\kappa>0$ for the actual map. This note does not optimize the size of $\kappa$.

For **every** prescribed $\delta=\delta_N\downarrow0$ with $T\delta^2\to\infty$ and each fixed $\chi\in C_c^\infty(\mathbb R)$, the actual unaveraged signed sum satisfies
$$
 \limsup_N\sup_m \frac{1}{T\delta^2}
 \log\!\left[\frac1{N^2}\left|\sum_{x,y}\Psi(x,y)\chi(D/\delta)\right|\right]
 \le -\inf_{x\in\operatorname{supp}\chi}\frac{x^2}{4\sigma_g^2}.       \tag{1}
$$
This is an upper bound, not a probability LDP, and the normalization is $N^2$ **per clock**. It is effective in *shrinking* charge, not a diagonal existence argument for an unspecified slow sequence. For example the relative gains on an annulus are $\exp[-c(\log N)^{1-2\alpha}]$ for $\delta=(\log N)^{-\alpha},\,0<\alpha<1/2$, and a negative power of $\log N$ at $\delta=C\sqrt{\log\log N/\log N}$. A smooth **entire exterior** $1-\chi_0(D/\delta)$ with fixed $\chi_0=1$ on $[-1,1]$, supported in $[-2,2]$, has relative bound $C\exp[-cT\delta^2]$, uniformly for $1\le T\delta^2$ and $\delta\le\delta_0$. This also bounds the sum of absolute values of its smooth dyadic *bin subtotals*, not variation inside a bin. This upper bound does not imply $o(1)$ after canonical $N^{-2}$ weighting and $O(N)$ summation on the general small-charge range.

At the **critical** scale, with $\zeta$ complex, define the single fixed-kick record
$$ f_{N,m}(\zeta)=N^{-2}\sum_{x,y}\Psi(x,y)\exp(\zeta\sqrt T D).
$$
For each compact set of $\zeta$, uniformly in the clocks and that set,
$$ |f_{N,m}(\zeta)|\le \exp\{\sigma_g^2(\Re\zeta)^2+o(1)\}.          \tag{2}
$$
Thus the critical normalized records form a normal family. No identification of their limit, or nonzero lower bound, is claimed. On the imaginary axis the same record is precisely $N^{-2}|\operatorname{Tr}U(\tau+\Im\zeta\sqrt T/(Nm))^m|^2$; here this exact identity is only an interpretation of the Fourier reader of the *original* signed words, not an averaging hypothesis.

**Finite transfer majorization, which removes a prefactor at arbitrarily slow moderate speeds.** More generally let $Q$ be unitary on dimension $d_N$, $B$ a bounded selfadjoint matrix, $W=e^{(s+i\xi)B/m}Q$ with $s\ge0$. Use $-B$ for the opposite real tilt and adjust the reader sign correspondingly. For $s>0$ let $x_j=(m/s)\log|\omega_j(W)|$ decreasing with algebraic multiplicity, and let $\lambda_j(H_T)$ be the decreasing spectrum of the *single* Hermitian $H_T=T^{-1}\sum_{j=0}^{T-1}Q^{-j}B Q^j$. Uniformly for $s/m=o(1)$, $|\xi|/m=o(1)$,
$$
 \sum_{j\le R}x_j\ \le\ \sum_{j\le R}\lambda_j(H_T)+R e_N,\qquad
 e_N\le C\big(s/m+T(s+|\xi|)/m\big)                                 \tag{3}
$$
for **every** $R$ at once. The $R$ leading generalized eigenvalues have an orthonormal invariant Schur flag $P$. For $\rho=P/R$, the exact compression identity
$$2\log|\det(W|_{\operatorname{ran}P})|
 =\operatorname{Tr}_{P}\log(PQ^*e^{2sB/m}QP|_{\operatorname{ran}P})$$
(where the left side means twice the logarithm of the modulus of the **restricted determinant**) gives $R^{-1}\sum_{j\le R}x_j=\operatorname{Tr}\rho Q^* B Q+O(s/m)$ by dimension-free norm Taylor expansion; any split inside a modulus tie is harmless. Principal angles/invariance give $\|Q\rho Q^*-\rho\|_1\le2\|W-Q\|\le C(s+|\xi|)/m$. Telescoping costs at most $CT(s+|\xi|)/m$ to replace $Q^*BQ$ in the expectation by $H_T$. The variational top-$R$ trace bound proves (3). These finite flag identities build on the companion frozen fixed-kick macroscopic entropy-spectrum note. The further point here is *simultaneous partial sums* against a **quantitative Birkhoff operator** rather than a fixed threshold against asymptotic entropy.

To see the useful consequence without a mesh, the stop-loss sums $\sum_j(x_j-t)_+$ are the maxima over $0\le R\le d_N$ of the partial sums minus $Rt$. They are therefore dominated by the stop-loss sums for $\lambda_j(H_T)+e_N$. Integrating against $s^2 e^{st}dt$ gives
$$ |\operatorname{Tr}W^m|\le e^{s e_N}\operatorname{Tr}e^{sH_T}.     \tag{4}
$$
At $s=0$ the elementary unitary bound suffices. For $s=O(T)$, $|\xi|\le N^{1/3}$ and $m\asymp N$, the multiplicative error in (4) is $e^{o(1)}$ uniformly. The all-flag step avoids a factor of $\log N$ that would invalidate (1) at slowly divergent speeds.

**Physical quantum-to-classical mgf.** Take $Q=U_N\otimes\bar U_N$, $B=A_N\otimes I-I\otimes\bar A_N$, $d_N=N^2$. Its fixed ordinary symbol is $b(z,z')=g(z)-g(z')$, with second coherent frame conjugated. The model's fixed-symbol logarithmic Egorov (e.g. the fixed-derivative proof of (Q2) in native_polynomial_commutant_gap.md) gives, for some $\eta>0$ by choosing $\kappa$ small, 
$$ \|H_T-\operatorname{Op}_N(b_T)\|=O(N^{-\eta}),\quad
 b_T=T^{-1}\sum_{j<T} b\circ (F\times F)^j.                         \tag{5}
$$
Indeed the one-copy operator error for a fixed smooth symbol is $O(N^{-1}e^{C T})$, its requisite fixed derivative norms are $O(e^{C' T})$, and this particular two-copy observable is just the difference of the one-copy averages. No Heisenberg-time propagation of symbols is used.

For precision one may take a positive coherent quantization on the exact torus grid. Translate a normalized coordinate Gaussian packet of width $\sqrt N$ grid sites by the $N^2$ Weyl translations; normalized averaging of its one-dimensional projectors equals $I/N$ by orthogonality of the Weyl basis. Tensor and conjugate for the second copy. With $d_N=N^2$, put $\mathrm{AW}_N(h)=d_N^{-1}\sum_z h(z)|v_z\rangle\langle v_z|$ on the $d_N^2$ grid. It is unital. For a fixed derivative order $k$,
$$ \|\operatorname{Op}_N(h)-\mathrm{AW}_N(h)\|\le C N^{-1/2}\|h\|_{C^k}.
$$
Here a grid harmonic quantizes to its ordinary Weyl times the packet's (possibly conjugated) expectation of that Weyl. For low frequencies $u$, the defect of this multiplier from one is bounded by $C(1+|u|)^2/\sqrt N$: the normalized periodic Gaussian changes in norm by $O(N^{-1/2})$ under each elementary shift or modulation (sum its squared finite difference or second spatial moment), telescope the powers and bound the ordinary midpoint phase by $C|u|^2/N$. For frequencies beyond any wrap both harmonic operators are contractions, so the same estimate holds trivially. This proves the claimed bound by the Fourier $\ell^1$ moment for $k$ large enough; no continuous frame normalization or unsupported positivity of Weyl quantization is required. Choose $\kappa$ smaller if needed for $\|b_T\|_{C^k}$. Grid averaging $e^{s b_T}$ differs multiplicatively from its area integral by at most $\exp[O(|s|\|\nabla b_T\|_\infty/N)]=e^{o(1)}$ for $|s|=O(T)$.

By eigenvalue stability (5) may now be replaced by $\mathrm{AW}_N(b_T)$ in (4) at relative factor $e^{o(1)}$. In an orthonormal eigenbasis of $\mathrm{AW}_N(b_T)$ use scalar Jensen with probabilities $d_N^{-1}|\langle v_j,v_z\rangle|^2$, then sum over $j$. This gives the normalized trace at most the normalized grid average of $e^{s b_T}$. In particular, with the original fixed word trace $P_m(z)=\sum_{x,y}\Psi(x,y)e^{zD}$,
$$ d_N^{-1}|P_m(s+i\xi)|\le e^{o(1)}
       \int e^{s b_T}\,d(\mathrm{area}\otimes\mathrm{area}) ,
       \quad |s|=O(T),\ |\xi|\le N^{1/3}.                         \tag{6}
$$
For negative $s$ apply (3)–(4) to $-B$. For complex perturbations this is a bound for the full power trace, not its operator norm. The positive area moment is an upper envelope at *Ehrenfest* time, not a distribution for the Heisenberg word pair.

For clarity put $p(t)=P_F(-\log J_F^u+t g)$, $p(0)=0$. Gibbs coding and the leading Ruelle eigenvalue give, for $t\to0$, uniformly at large $T$,
$$ \log\int e^{t\sum_{j<T}g\circ F^j}\,d\mathrm{area}
    =T p(t)+O(|t|+\rho^T),\qquad 0<\rho<1.                            \tag{7}
$$
Normalize the one-sided base transfer so $L_0 1=1$ and its stationary dual is the Gibbs law. A Hölder energy on a two-sided coding is cohomologous to a one-sided one; the discarded two bounded endpoint terms multiply the integral by $e^{O(|t|)}$. Now integrate $L_t^T1$ against the base dual. The normalized leading spectral projection has integral $1+O(|t|)$ by analytic perturbation and the rest has a uniform relative bound $O(\rho^T)$ near $0$. The finite Markov coding of the mixing physical Anosov map carries the same area Gibbs state; one can use the mixing presentation (or its finite cyclic components under the period power, with the bounded last iterates). This also explains why a mere unspecified prefactor of the central limit theorem is not needed at the critical scale. The standard pressure derivatives and positivity are verified in the companion charge-curvature note: area is centered, $p''(0)=\sigma_g^2>0$ since periodic minimizing means differ from area; see [Parry–Pollicott, §§2,4, Appendix III](https://smf.emath.fr/system/files/filepdf/AST_1990__187-188__1_0.pdf). Because the two area endpoints here are independent *only inside the upper integral*, their centered pressure is $\psi(t)=p(t)+p(-t)=\sigma_g^2 t^2+O(t^4)$. Insert $s=\sqrt T\Re\zeta$ in (6) and use (7) to obtain (2).

**Shrinking reader without a hidden loss.** Set $v=T\delta^2$ and fix a real $\ell$. Fourier-invert in the scaled variable $x=D/\delta$ using $g_v(x)=\chi(x)e^{-v\ell x}$. The exact integrand is $\widehat g_v(\eta)P_m(\ell T\delta+i\eta/\delta)$. For every fixed $J$,
$$ |\widehat g_v(\eta)|\le C_{\chi,\ell,J}(1+v)^J(1+|\eta|)^{-J}
 e^{-v\inf_{\operatorname{supp}\chi}\ell x}.
$$
The Fourier $L^1$ cost is polynomial in **$v$**, not $T$. For $|\eta|\le\delta N^{1/3}$ insert (6)–(7) to bound the normalized transfer by
$\exp[v\sigma_g^2\ell^2+O(v\delta^2)+o(1)]$ (constant depends on fixed $\ell$). The complement uses the exact elementary norm bound $\exp(\|B\||\ell|T\delta)$ and a sufficiently large fixed $J$: since $\delta\ge T^{-1/2}$ eventually, for $\delta\to0$ that tail is $N^{-c}$ for some $c>0$, hence superexponentially small on speed $v=o(\log N)$. This proves the localized power $\sigma_g^2\ell^2-\inf_{\rm supp}\ell x$. A finite smooth partition near each compact support point and optimization $\ell=x/(2\sigma_g^2)$ yield (1), including disconnected supports. No absolute variation estimate of the original unsmoothed signed path measure has been taken.

For the whole exterior take the identity $1-\chi_0(x)=\sum_{j\ge0}[\chi_0(2^{-j-1}x)-\chi_0(2^{-j}x)]$, evaluated only on the bounded physical energy range. Each shell is a dilation of one fixed smooth function supported on $1\le|x|\le4$. Split signs. The preceding Fourier bound with a fixed sufficiently small tilt of the correct sign gives $C(1+v_j)^J e^{-c_1v_j}$ on shell $\delta_j=2^j\delta$, $v_j=T\delta_j^2$, uniformly while $\delta_j$ is fixed-small: $T\psi(\ell\delta_j)\le C\ell^2v_j$. The high-frequency estimates here can be made $O(N^{-A})$ for any prescribed fixed $A$ by increasing $J$, uniformly $\delta_j\in[T^{-1/2},\delta_0]$. For larger $\delta_j$ up to the bounded physical diameter there are only a fixed number of shells; the same calculation still works by choosing the fixed $|\ell|$ sufficiently small for the entire diameter. The total $O(\log T)$ high-frequency errors can be absorbed by raising $A$. Summing $v_j=4^j v$ now gives the claimed $Ce^{-cv}$ for $v\ge1$; no uncontrolled factor $\log\log N$ remains for slowly increasing $v$.

**Scope.** The same argument for one fixed real smooth semiclassical observable of any fixed mixed tensor power, when the word Fourier reader is available and the symbol correspondence has a polynomial norm error, uses its own classical area variance and local rate $x^2/(2\sigma_b^2)$ if that variance is positive. For the scalar two-shore difference this reproduces $4\sigma_g^2$ in (1). Normalized signed critical records may have different subsequential limits; there is no Gaussian law or heat kernel for their actual signed coefficients. The companion macroscopic quantum-entropy spectrum has a stronger geometry-dependent fixed-charge bound; its limiting curvature alone does not permit a moving cutoff in (1). The classical W6 path moderate deviation theorem concerns a different positive geometric source. Schenck's [fixed-damping Weyl laws](https://arxiv.org/abs/0811.3134) and the standard [torus propagation of Nonnenmacher](https://arxiv.org/abs/1004.4964) are related background, not the asserted inverse-Fourier fixed-coupling bound. Neither (1) nor (2) evaluates the central canonical remainder or proves weak Sine.

## A gain against the actual logarithmic canonical budget, even after the modulus at each clock

On any fixed interval of admissible times $I=\{m:aN\le m\le bN\}$, $0<a<b$, let $L=\lfloor c\log N\rfloor$ with $c>0$ small enough for the native short trace bound $\max_{1\le h<L}|\operatorname{tr}_N U^h|\le N^{-\epsilon}$ at some $\epsilon>0$ (TRACE113 as used in TRACE1829; $\operatorname{tr}_N=\operatorname{Tr}/N$). All assertions in this section require this additional actual short-flatness input. The following holds on the native tower, and on any other sequence with the stated short-flatness input. In the notation of (1),
$$
 \limsup_N\frac1{T\delta^2}\log\!\left[
 \frac L{|I|}\sum_{m\in I}\frac1{N^2}
       \left|\sum_{x,y}\Psi(x,y)\chi(D/\delta)\right|\right]
 \le-\inf_{x\in\operatorname{supp}\chi}\frac{x^2}{8\sigma_g^2}.       \tag{8}
$$
In particular the annular loss is measured against $N/\log N$, the already improved **unfiltered** canonical budget (bounded fixed $w$), not just against $N$. The factor-two difference between (1) and (8) comes from an $L^2$ frame estimate, not from changing the physical variance. At critical scale, uniformly for $\Re\zeta$ bounded and $|\Im\zeta|\sqrt T\le N^{1/3}$,
$$ \frac L{|I|}\sum_{m\in I}|f_{N,m}(\zeta)|
       \le \exp\{2\sigma_g^2(\Re\zeta)^2+o(1)\}.                      \tag{9}
$$
In particular the complete analytic critical profile tends to zero locally uniformly in probability for a uniformly sampled *time* from the actual band. This last assertion is deduced from a deterministic average over all band times, not an independent extra phase or random propagator. For any compact $K$, subharmonicity gives $\sup_K|f|\le C_K\int_{K'}|f|$ on a fixed larger compact; integrate (9) and use Markov. The charges $D=O(T^{-1/2})$ themselves have not been evaluated relative to the putative canonical order-one scale.

**Proof.** Set $z=s+i\xi$, $|s|=o(\log N)$, $|\xi|\le N^{1/3}$. For a block of at most $L$ consecutive dates in $I$ choose a center $m_0$ in the block. The scalar two-shore $P_m(z)$ factors as the one-shore traces of $W_+(m)^m$ and the conjugate of $W_-(m)^m$, where $W_\pm(m)=\exp[(\pm s+i\xi)A_N/m]U_N$. Normalize each trace by $N$. Replacing $m$ in the *denominator only* by $m_0$ incurs $O((|s|+|\xi|)L e^{C|s|}/N)=N^{-2/3+o(1)}$ per normalized trace, by one-step Duhamel and telescoping $m$ powers. The per-trace crude size is $\le e^{C|s|}=N^{o(1)}$, so the errors summed even within each full block are $O(N^{-1/2})$ in the product for large $N$.

For either frozen $W=W_\pm(m_0)$ let $v_j=\omega_j/|\omega_j|$ and $a_j=|\omega_j|^{m_0}$. Replacing $|\omega_j|^m$ by $a_j$ costs at most $C |s|L e^{C|s|}/N$ per normalized trace; the remaining trace is exactly $N^{-1}\sum_j a_jv_j^m$, with the same bound on the block error. For $1\le h<L$, since $|\log|\omega_j||\le|s|\|A_N\|/m_0$, the normalized trace of the angular parts satisfies
$$ \left|N^{-1}\sum_j v_j^h\right|
 \le |\operatorname{tr}_N U_N^h|
       +C h (|s|+|\xi|) e^{C h |s|/m_0}/m_0 .
$$
Indeed first compare angularized powers to the actual trace of $W^h$, then $W^h$ to the true $U_N^h$ by telescoping. Thus the Gram matrix of the consecutive rows $N^{-1/2}(v_j^m)_j$ has operator norm at most $1+o(1)$ by its absolute row sums, **regardless of the starting date**. It follows that
$$ \sum_{\rm block}\Big|N^{-1}\sum_j a_jv_j^m\Big|^2
       \le(1+o(1))N^{-1}\sum_j a_j^2.                                 \tag{10}
$$
No frame inequality for nonorthogonal eigenvectors of $W$ was used. Apply (3) and its stop-loss transfer on this *one-shore* flag to the convex function $e^{2|s|x}$, with the appropriate sign for $A_N$. Equations (5)–(7) on one shore show
$$ N^{-1}\sum_j a_j^2\le
 \exp\{T p(\pm2s/T)+O(|s|/T+\rho^T)+o(1)\}
$$
when $|s|/T\to0$, uniformly in both signs and the Fourier range. At $s=0$ the left side equals 1. Both unitary-perturbation and semiclassical errors are absorbed multiplicatively since the centered area pressure is nonnegative. Cauchy–Schwarz applied to the two factors in (10), followed by the block decomposition (including a possibly partial last block), gives
$$
 \frac L{|I|}\sum_m d_N^{-1}|P_m(s+i\xi)|
 \le \exp\left\{\tfrac T2\,[p(2s/T)+p(-2s/T)]+o(1)\right\}.        \tag{11}
$$
At $s=O(\sqrt T)$ this is (9); at $s=\ell T\delta$ the cost is $2\sigma_g^2\ell^2v+O(v\delta^2)+o(1)$. Now apply the same scaled Fourier inversion and smooth partition as for (1), taking the modulus before the clock sum. The far Fourier tail has one extra $L$ which is absorbed by its polynomial-in-$N$ decay. Optimizing each local direction gives (8). This deterministic bound still does not exclude an occasional very large power trace or yield the central signed canonical target.

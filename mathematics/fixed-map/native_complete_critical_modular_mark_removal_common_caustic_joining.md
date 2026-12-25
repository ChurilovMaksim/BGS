# Complete critical modular innovation mark removal by kick caustics and invariant joining geometry

**Registry:** BGS-TRACE-1344.

## A second-derivative witness for the original kick and its inverse participation {#sec:kick-hessian-ipr}

Let $c_a=\operatorname{tr}_N(W_a^*K_N)$ be the ordinary Weyl coefficients of the fixed short kick, $p_a=|c_a|^2$, and $J=L_0$ its exact zero modular innovation weighted permutation after the cat. We prove a stronger form of finite weak-innovation interpolation for the literal coupling and prime-power tower.

::: theorem
[]{#thm:kick-ipr-linear label="thm:kick-ipr-linear"} There is a fixed $\delta>0$ such that $$\label{eq:kick-ipr-bound}
 \max_a p_a\le C_\tau N^{-1},\qquad
 \sum_a p_a^2\le C_\tau N^{-1-\delta},\qquad
 \|J\|_{\mathfrak S_2}^2\le C_\tau N^{1-\delta}.$$ Use the original canonical $w(t)=16(1-4|t-3/2|)_+^2$ and write $$V_N=N^{-2}\sum_m w(m/N)\operatorname{Tr}Q^m,\quad
 G_N(\gamma)=N^{-2}\sum_m w(m/N)\operatorname{Tr}(Q+\gamma J/N)^m.$$ Uniformly for bounded complex $\gamma$, $$\label{eq:kick-linear-response}
 G_N(\gamma)=V_N+\gamma a_{N,1}+O_\Gamma(N^{-\delta}),\qquad
 0\le a_{N,1}\le C_\tau,$$ where the exact first marker coefficient is $$\label{eq:kick-first-echo}
 a_{N,1}=N^{-3}\sum_m m w(m/N)\sum_a p_a
       |\operatorname{Tr}(W_a K_N^*U_N^m)|^2.$$ Thus two distinct positive fixed compensated critical mark evaluations suffice to reconstruct $V_N$ and $a_{N,1}$ to $O(N^{-\delta})$. This result does not yet evaluate either weak mark or the unmarked statistic.
:::

::: proof
*Proof.* **A uniform second-derivative witness.**

The exact ordinary midpoint symbol in $x=2\pi q$, $y=2\pi p-\alpha_{\rm phase}$ is $$\begin{aligned}
 g&=f_0(x)+a(x)\cos y,\qquad r=(1-\cos7x)(1+\cos x),\\
 f_0&=\cos7x+r/10+r\sin x/100-1/10,\\
 a&=(1+\cos7x)(1-\cos x)/100 .
\end{aligned}$$ The previously established short-kick mixed graph action $\Phi$ satisfies the literal normalized analytic bound $\|\Phi/\tau-g\|_{.17}<10^{-59}$, so its real second derivatives differ from those of $g$ by less than $10^{-55}$. Set $c=\cos x$, $s=\sin x$. Direct algebra gives $$\begin{aligned}
 a&=(1-c^2)(8c^3-4c^2-4c+1)^2/100,\qquad 100a_x=-sP(c),\\
 P(c)&=-512c^7+448c^6+672c^5-560c^4\\
     &\quad-224c^3+168c^2+14c-8,\\
 100f_0''&=A(c)+sB(c),\\
 A(c)&=40960c^8-282240c^7-76160c^6+493920c^5\\
     &\quad+42560c^4-246960c^3-7000c^2+30860c+140,\\
 B(c)&=5184c^8+4096c^7-9072c^6-6720c^5\\
     &\quad+4760c^4+3136c^3-735c^2-368c+13.
\end{aligned}$$ The following rational certificate isolates all roots of $P$. Each interval has radius $10^{-8}$ about its stated rational center; the middle column gives the exact signs at its two endpoints. The right column is a strict rational lower bound for $|A|-|B|$ at the center, by Horner substitution. $$\begin{array}{r|c|r}
\text{center}&\text{signs}&\text{lower bound}\\\hline
-.90488726 &(+,-)&4843\\
-.62348980 &(-,+)&4712\\
-.25300731 &(+,-)&4422\\
 .22252093 &(-,+)&4232\\
 .56284416 &(+,-)&3563\\
 .90096887 &(-,+)&3848\\
 .97005041 &(+,-)&444
\end{array}$$ All intervals are disjoint, so degree seven proves exhaustion. At $c=\pm1$ the lower bound is at least 3626. The sum of the absolute derivative coefficients of $A,B$ is 6374362. Within $2\cdot10^{-6}$ of these centers or endpoints it follows that $|A|-|B|>430$, hence $|f_0''|>4.30$. Since $|a''|\le(98+14+2)/100=1.14$, there $|g_{xx}|>3$.

Outside these neighborhoods every root of $P$ is at distance $>10^{-6}$ and $|s|>10^{-3}$. The leading-coefficient product gives $|a_x|>5.12\cdot10^{-45}$. The three roots of the squared cubic factor of $a$ are among the roots of $P$, by the exact factorization $$P=-2(8c^3-4c^2-4c+1)(32c^4-12c^3-32c^2+9c+4).$$ Thus $a>6.4\cdot10^{-43}$ outside the neighborhoods. At least one of $|\cos y|,|\sin y|$ is at least $1/\sqrt2$; use $g_{yy}=-a\cos y$ or $g_{xy}=-a_x\sin y$. This proves a real second derivative witness of modulus $>10^{-45}$ everywhere. The actual action perturbation preserves a uniform strictly positive witness, which may be chosen pure directional by polarization. Also the Hessian of the actual action has nonzero determinant somewhere: at $c=0,s=1,y=0$, one has $a=.01$, $a''=.14$, $f_0''=1.53$, mixed derivative zero, and $\det D^2 g=-.0167$. The real analytic determinant of the normalized action is therefore not identically zero.

**Finite coefficients and quantitative participation.**

On each exact Fourier plane wave $e_p(q)=e(Npq)$, $p=j/N$, the stripped kick column $b_N(q,p)$ admits the actual mixed approximation $e^{iN\Phi(q,p)}b(q,p)$ with fixed smooth amplitude and error $C_\tau/N$ in normalized grid $L^2$, uniformly in p. Summing over p gives the same full two-grid error. The midpoint Weyl action $W_{k,\ell}e_p=e(kq+\ell p+k\ell/(2N))e_p$ shows exactly that the kick Weyl coefficients are the discrete two-dimensional Fourier coefficients of $b_N$ up to unit phases. Parseval transfers the normalized graph error to coefficient $\ell^2$ error $O(N^{-1})$.

For the sampled smooth graph the discrete Fourier coefficient is the sum of continuous coefficients at the indices $\nu+N\kappa$, $\kappa\in\mathbb Z^2$. The noncentral aliases have a derivative of the exponent bounded below by $cN(1+|\kappa|_\infty)$ in some coordinate because $\|\nabla\Phi\|\ll1$. Repeated integration by parts gives a summable error of arbitrary inverse power. The principal integral is $$\int_{\mathbb T^2}e^{iN\Phi(z)-2\pi i\nu\cdot z}b(z)\,dz .$$ A fixed finite smooth partition with the pure second directional derivative witness and the one-dimensional order-two van der Corput bound on its slices gives $O_\tau(N^{-1/2})$, uniformly in the linear carrier. This also bounds the exact finite coefficients, proving the first part of [\[eq:kick-ipr-bound\]](#eq:kick-ipr-bound){reference-type="eqref" reference="eq:kick-ipr-bound"}.

For averaged improvement set $D=\det D^2(\Phi/\tau)$ in torus coordinates. Fixed real analyticity and nontriviality give $\operatorname{area}\{|D|\le t\}\le Ct^\sigma$ for some $\sigma>0$. To see it, use finitely many patches with a positive lower bound on one directional derivative of finite order (at every point one exists, or the analytic function vanishes on an open set). In a positive order j patch the elementary one-dimensional sublevel estimate on lines, $O(t^{1/j})$, follows from the mean-value divided-difference formula at $j+1$ suitably spaced sublevel points. Integrate slices and sum; order zero patches have empty small sublevel.

Split the WKB amplitude by a smooth cutoff of $D/\eta$, zero for $|D|\le\eta$ and one for $|D|\ge2\eta$. For $\eta\ge N^{-1}$ the bad sampled graph has squared normalized grid norm $O(\eta^\sigma)$: each bad grid cell lies in $|D|\le2\eta+C/N$ by the fixed Lipschitz bound. Parseval yields the same total squared coefficient mass.

On the good support the normalized Hessian has least singular value at least $c\eta$. Cover it by $O(\eta^{-2})$ convex coordinate patches of diameter $c'\eta$, with smooth partition derivatives of fixed orders bounded by fixed powers of $\eta^{-1}$. At a good point Hessian variation on its patch is at most half its least singular value, by the bounded third derivatives and sufficiently small $c'$. Hence the normalized phase gradient, with any linear carrier, is bi-Lipschitz from below by $c\eta$ on that patch, using the constant Hessian plus error along each segment. The area where its gradient has modulus at most t is $O((t/\eta)^2)$. Set $\Lambda=N\tau$ and use the gradient cutoff at $\Lambda^{-1/2}$. The near-gradient region contributes $O_\tau(N^{-1}\eta^{-2})$ per patch; in dyadic shells of gradient modulus comparable to $t\ge\Lambda^{-1/2}$ use two integrations by parts with the normalized gradient vector field divided by $i\Lambda$ times its squared norm. The product rule, including derivatives of the amplitude and shell cutoff, bounds the twice-adjoint amplitude by $C_\tau N^{-2}\eta^{-M_1}t^{-4}$ for a fixed finite $M_1$ (larger bounded t is harmless). Multiply by the area bound and sum the geometric shells to get $O_\tau(N^{-1}\eta^{-M_1-2})$ per patch. Summing patches gives $$\|c_{\rm good}\|_\infty\le C_\tau N^{-1}\eta^{-M}$$ for a finite fixed M. Noncentral aliases are bounded likewise by repeated integration by parts with fixed polynomial cutoff-derivative losses and summable alias frequencies; enlarge M. This explicit gradient estimate requires no uniform count of critical points.

Take $\eta=N^{-\epsilon}$ for fixed small $\epsilon>0$ with $\epsilon\le1/2$ and $\epsilon M<1/4$. The good coefficient supremum is $O(N^{-3/4})$, with bounded squared mass. The bad supremum is $O(N^{-1/2})$ because it is the difference of the full and good graph coefficients; its squared mass is $O(N^{-\epsilon\sigma})$. The true finite graph error has $\ell^2$ norm $O(N^{-1})$. Using $|z_1+z_2+z_3|^4\le27\sum|z_i|^4$ proves $$\sum_a p_a^2\le C_\tau(N^{-3/2}+N^{-1-\epsilon\sigma}+N^{-4}),$$ which is [\[eq:kick-ipr-bound\]](#eq:kick-ipr-bound){reference-type="eqref" reference="eq:kick-ipr-bound"} with $\delta=\min(1/2,\epsilon\sigma)>0$.

**Complete linear critical response.**

The diagonal kick coefficients $k_N(q)=\operatorname{tr}_N(W_q^*K_NW_qK_N^*)$ equal the finite symplectic Fourier transform of $p$, up to a unit character sign. The exact weighted permutation structure of $J$ then gives $\|J\|_{\mathfrak S_2}^2=N^2\sum_a p_a^2$. Every chronological word with at least two $J$ factors has absolute trace at most $\|J\|_{\mathfrak S_2}^2$ by using two factors in Schatten 2 norm and all remaining contractions in operator norm. The exact compensation expansion and $\sum_{k\ge2}\binom{m}{k}(|\gamma|/N)^k\le e^{7\Gamma/4}$ give a total higher-marker error $O_\Gamma(N^{-\delta})$ in the canonical normalization.

For one mark, cyclicity gives $C_{m,1}=m\operatorname{Tr}(JQ^{m-1})$. The exact modular Fourier gauge expression $J=N^{-2}\sum_\theta D_\theta QD_{-A^{\mathsf T}\theta}$, $D_\theta=\operatorname{Ad}W_{\mathcal J\theta}$ in the consistent symplectic convention, and cat covariance give the trace as the average of $|\operatorname{Tr}(R_\theta U_N^m)|^2$, with $R_\theta=W_{\mathcal J\theta}K W_{-\mathcal J\theta}K^*$. Expand K in its actual Weyl basis; exact finite character orthogonality then yields $$\operatorname{Tr}(JQ^{m-1})=\sum_a p_a|\operatorname{Tr}(W_a K^* U_N^m)|^2.$$ The total unweighted sum of squared traces on the right is $N^2$ by normalized Weyl Parseval. Therefore this trace is nonnegative and at most $C_\tau N$ by the proven coefficient supremum. Substitution proves [\[eq:kick-first-echo\]](#eq:kick-first-echo){reference-type="eqref" reference="eq:kick-first-echo"} and [\[eq:kick-linear-response\]](#eq:kick-linear-response){reference-type="eqref" reference="eq:kick-linear-response"}. The stated two-evaluation rule follows by eliminating the constant and linear coefficients at two distinct fixed parameters. ◻
:::

## Elimination of the complete first marker by analytic caustics and invariant joinings {#sec:caustic-joining-marker}

The remaining first coefficient in Theorem [\[thm:kick-ipr-linear\]](#thm:kick-ipr-linear){reference-type="ref" reference="thm:kick-ipr-linear"} can be eliminated without an occupancy hypothesis. The mechanism uses the actual short-kick geometry together with exact stationarity of all powers of the original unitary.

::: theorem
[]{#thm:complete-critical-marker label="thm:complete-critical-marker"} In the literal fixed-map setting, uniformly over all integer clocks, $$\label{eq:all-clock-first-marker-delete}
 \sup_{m\in\mathbb Z}N^{-1}\operatorname{Tr}(JQ^{m-1})\longrightarrow0.$$ The trace here is real nonnegative. Consequently, uniformly for $\gamma$ in any bounded complex set, the exact compensated critical mark satisfies $$\label{eq:all-clock-weak-mark-delete}
 G_N(\gamma)=V_N+o(1).$$ One arbitrary fixed positive $\gamma$ therefore suffices for an asymptotically exact compensated critical-mark readout of the original canonical statistic. Neither that marked value nor the unmarked limit is evaluated by the theorem.
:::

::: proof
*Proof.* **Finite exceptional detunings.**

Use the true normalized analytic mixed short-kick action $\Phi$ established above, whose Hessian has rank at least one everywhere and determinant not identically zero. Put $$\mathcal B=\{\xi\in\mathbb R^2:
   \{z\in\mathbb T^2:(2\pi)^{-1}\nabla\Phi(z)=\xi\}
   \text{ has an accumulation point}\}.$$ This set is finite. Indeed, at every point choose analytic coordinates $u,v$ with $u$ one gradient component and $v$ an independent original coordinate, using the nonzero gradient-component derivative. Take a coordinate rectangle with compact closure inside a larger analytic rectangle. The remaining gradient component is a function $h(u,v)$; $h_v$ is not identically zero on the larger rectangle, else the actual analytic Hessian determinant vanishes on an open set and hence identically. Choose a fixed $v_0$ such that $h_v(\cdot,v_0)$ is not identically zero on the larger $u$ interval. Its zeros in the compact smaller $u$ interval are finite. Any gradient fibre accumulating in the smaller rectangle has a fixed $u_0$ and an accumulating set of $v$ values; analyticity in $v$ implies $h(u_0,\cdot)$ is constant on the larger interval. Thus $h_v(u_0,v_0)=0$ and each candidate $u_0$ supplies at most one gradient value, namely $(u_0,h(u_0,v_0))$ (with the two coordinates possibly interchanged). Cover the torus by finitely many such smaller rectangles. This proves finiteness, without asserting the absence of additional caustics in the true nonlinear action. Every element of $\mathcal B$ is a gradient value.

We strengthen the uniform exact finite kick coefficient bound $Np_a\le C_\tau$ to $$\label{eq:kick-caustic-concentration}
 \lim_{N\to\infty}
 \sup_{\operatorname{dist}(a/N,\mathcal B)\ge d}Np_a=0
 \qquad(d>0\text{ fixed}).$$ The label is centered in this formula. By compactness it is sufficient to prove it along every sequence of centered detunings $a/N\to\xi\notin\mathcal B$. The exact mixed graph approximation reduces the finite coefficient to its continuous principal integral with error $O(N^{-1})$, including summable noncentral aliases. Use finitely many local coordinate rectangles with a uniform pure directional second derivative witness, and choose that direction as the local $x$ coordinate, the other as $y$. At the limiting carrier $\xi$, cover each compact support by patches nonstationary in $x$ and smaller implicit-function patches near its $x$-critical set. The former contribute $O(N^{-1})$ uniformly for nearby carriers. The latter admit a unique analytic stationary solution $x=X(y,\xi'_x)$ on an enlarged rectangle for $\xi'$ near $\xi$. With the support of the smooth partition strictly inside this larger chart, one-dimensional nondegenerate stationary phase in $x$ gives the factor $N^{-1/2}$ times a $y$ integral with uniformly smooth amplitude and analytic reduced phase $$\psi(y;\xi')=\Phi(X(y,\xi'_x),y)-2\pi(\xi'_x X(y,\xi'_x)+\xi'_y y),$$ with remainder $O(N^{-1})$ after integration in $y$. The formula remains uniform when the stationary point is outside the amplitude support by smooth extension by zero inside the larger chart.

The limiting reduced phase cannot be constant on an open $y$ interval, since its derivative is $\partial_y\Phi(X,y)-2\pi\xi_y$ and the $x$ equation is $\partial_x\Phi=2\pi\xi_x$; constancy would give a positive-dimensional gradient fibre at $\xi$. At every $y$ in the compact supports there is therefore a nonzero derivative of finite positive order. A finite patch cover gives the corresponding derivative lower bounds, persisting for nearby carriers by continuity. Integration by parts in the order-one case and derivative-form van der Corput otherwise show the remaining integral is $o(1)$ along the sequence. This proves the coefficient is $o(N^{-1/2})$ for every such sequence, hence [\[eq:kick-caustic-concentration\]](#eq:kick-caustic-concentration){reference-type="eqref" reference="eq:kick-caustic-concentration"}. No restriction on the shape of the finite exceptional fibres is used.

**Analytic graphs and their recurrence.**

The exact midpoint Weyl convention associates the translation $$t_{k,\ell}=(-\ell/N,k/N)\pmod{\mathbb Z^2}$$ to $W_{k,\ell}$, since its action on the Fourier plane wave is multiplication by $e(kq+\ell p+k\ell/(2N))$. The true short-kick mixed generating phase is $2\pi qp+\Phi(q,p)$, with output $q$ and input $p$; its exact classical map $\kappa$ obeys $$q_{\rm in}=q+(2\pi)^{-1}\Phi_p(q,p),\qquad
 p_{\rm out}=p+(2\pi)^{-1}\Phi_q(q,p).$$ These are the verified short-flow characteristic equations, in the same ordinary midpoint convention. Thus each gradient value $\xi=(2\pi)^{-1}\nabla\Phi$ gives a realized classical kick displacement $t_\xi=(-\xi_2,\xi_1)$.

For $\xi\in\mathcal B$ let $G_\xi(y)=\kappa(y-t_\xi)$. It is analytic and isotopic to the identity. It has a fixed point: if $\kappa(z)=z+t_\xi$, take $y=z+t_\xi$. It is not the identity, as otherwise $\kappa$ would be a translation, contradicting the nonzero Hessian of its periodic mixed action. Let $F$ be the actual analytic Anosov state map quantized by $U_N$, structurally conjugate to its hyperbolic integer cat $L$. No such $G_\xi$ can commute with a positive power of $F$. To prove this, conjugate by the structural homeomorphism to get $H$ commuting with $L^k$, isotopic to the identity and with a fixed point. Lift $H(x)=x+f(x)$ with $f$ bounded periodic. The commutation relation implies $$f(L^k x)-L^kf(x)=n\in\mathbb Z^2$$ with $n$ constant by continuity. Subtract $c=(I-L^k)^{-1}n$; then the bounded periodic remainder satisfies $g(L^kx)=L^kg(x)$. Iteration in both directions forces $g=0$ by hyperbolicity. So $H$ is a translation; a translation with a fixed point is the identity on the torus. This contradicts the nonidentity of $G_\xi$.

In particular the analytic maps $F^jG_\xi F^{-j}$, $j\ge0$, are pairwise distinct. Two such graphs meet only on a Haar-null set of second-coordinate base points: two distinct real analytic torus maps cannot coincide on a positive-area set, by applying the analytic zero-set property to a nonzero difference of coordinate circle characters. If $\mu$ is any invariant probability of $F\times F$ with second marginal Haar, these graphs consequently have pairwise $\mu$-null intersections and all carry the same mass. Infinitely many graphs imply $$\label{eq:caustic-joining-null}
 \mu\{(x,y):x=\kappa(y-t_\xi)\}=0\qquad(\xi\in\mathcal B).$$ This holds for every invariant joining, without assuming product structure or ergodicity.

**All-clock stationary joining limit and the echo histogram.**

For any sequence of integers $m_N$, regard $U_N^{m_N}$ as a normalized Hilbert--Schmidt unit vector, equivalently $N^{-1/2}\operatorname{vec}(U_N^{m_N})$ in the physical tensor space with conjugate second representation. It is exactly invariant under $U_N\otimes\overline{U_N}$ and both reduced states are $I/N$. The established positive product coherent Husimi frame therefore gives a probability with both marginals tending to Haar. Every subsequence has a further weak limit $\mu$; fixed-time Egorov and exact invariance give invariance under $F\times F$. Indeed the expectations of fixed tensor symbols are the normalized traces $\operatorname{tr}_N(A^*\operatorname{Op}(f)A\operatorname{Op}(g)^*)$, $A=U_N^{m_N}$, and the fixed-symbol anti-Wick comparison error tends to zero uniformly for unit vectors. The conjugate representation on the second factor gives the same transformed classical coordinate. This argument makes no approximation of the growing power $m_N$.

Write $Z_N=K_N^* U_N^{m_N}$. Fixed short-time Egorov on its first factor gives the weak two-factor measure $(\kappa^{-1}\times\mathrm{id})_*\mu$. The ordinary Weyl coefficients $u_b=\operatorname{tr}_N(W_b^*Z_N)$ have squared moduli summing to one. For every fixed integer character $v$, the exact finite Weyl multiplication law is $$\sum_b |u_b|^2e(v\cdot t_b)
   =\langle Z_N,\operatorname{Ad}W_v Z_N\rangle_{2,N}
   =\operatorname{tr}_N(Z_N^*W_vZ_NW_v^*).$$ The character sign is fixed by the stated translation, since its symplectic exponent on label $b$ is $\ell_v k_b-k_v\ell_b$. In the semiclassical limit the last expectation is the tensor character $e(v\cdot x)e(-v\cdot y)$. Hence the Weyl translation probability converges to the pushforward of $\mu$ by $\kappa^{-1}(x)-y$. The exact echo coefficient $d_a(m)=\operatorname{tr}_N(W_aK_N^*U_N^m)$ has modulus $|u_{-a}|$, so its probability on the translation $t_a$ instead is pushed forward by $y-\kappa^{-1}(x)$. A mass at $t_\xi$ in the latter measure would be exactly the mass in [\[eq:caustic-joining-null\]](#eq:caustic-joining-null){reference-type="eqref" reference="eq:caustic-joining-null"}, hence zero.

It follows that $$\label{eq:all-clock-echo-caustic-null}
 \lim_{d\downarrow0}\limsup_{N\to\infty}\sup_{m\in\mathbb Z}
  \sum_{\operatorname{dist}(t_a,t_{\mathcal B})\le d}|d_a(m)|^2=0,$$ where $t_{\mathcal B}=\{t_\xi:\xi\in\mathcal B\}$ on the torus. Otherwise choose shrinking $d_j$, increasing $N_j$, and integers $m_j$ exhibiting positive mass. Extract the preceding weak probability limit. Portmanteau for every fixed closed neighborhood of the finite set, then continuity from above, forces positive limiting mass on it, contradicting [\[eq:caustic-joining-null\]](#eq:caustic-joining-null){reference-type="eqref" reference="eq:caustic-joining-null"}.

**Elimination of the remaining marker.**

The exact echo formula yields $\operatorname{Tr}(JQ^{m-1})=N^2\sum_a p_a|d_a(m)|^2$ and $\sum_a|d_a(m)|^2=1$. For fixed $d>0$, use the previously proved uniform $Np_a\le C_\tau$ near the finite set and [\[eq:kick-caustic-concentration\]](#eq:kick-caustic-concentration){reference-type="eqref" reference="eq:kick-caustic-concentration"} off it: $$N\sum_a p_a|d_a(m)|^2
 \le C_\tau\sum_{\operatorname{dist}(t_a,t_{\mathcal B})\le d}|d_a(m)|^2
     +\sup_{\operatorname{dist}(t_a,t_{\mathcal B})>d}Np_a.$$ All bad action detunings lie well within the centered chart by the fixed short-action slope, so the corresponding torus translation distance and Euclidean local detuning distance agree near this set; no seam ambiguity changes the off-set assertion. Take the supremum over m, limsup N, and then $d\downarrow0$ using [\[eq:all-clock-echo-caustic-null\]](#eq:all-clock-echo-caustic-null){reference-type="eqref" reference="eq:all-clock-echo-caustic-null"}. This proves [\[eq:all-clock-first-marker-delete\]](#eq:all-clock-first-marker-delete){reference-type="eqref" reference="eq:all-clock-first-marker-delete"}, hence $a_{N,1}=o(1)$ after the original complete clock sum. The independent polynomial deletion of every higher-marker contribution in Theorem [\[thm:kick-ipr-linear\]](#thm:kick-ipr-linear){reference-type="ref" reference="thm:kick-ipr-linear"} gives [\[eq:all-clock-weak-mark-delete\]](#eq:all-clock-weak-mark-delete){reference-type="eqref" reference="eq:all-clock-weak-mark-delete"}. The first-marker argument is qualitative and does not assert a polynomial rate. ◻
:::

The mechanism is not restricted to the precise Fourier polynomial of the literal example. It applies to an analytic short kick on the two-torus with a global real analytic mixed action, nonsingular mixed graph, uniform fixed-time sampled Weyl graph approximation in normalized $L^2$ of order $N^{-1}$, Hessian rank at least one everywhere and determinant not identically zero, with the actual analytic full map structurally conjugate to a hyperbolic toral automorphism. One also needs the ordinary exact finite Weyl modular gauge identity and the fixed-symbol Egorov and positive coherent comparison used above. Under these explicit hypotheses the same proof gives all-clock first-marker $o(N)$ and polynomial higher-marker deletion for any fixed bounded clock weight of support $m=O(N)$, in the $N^{-2}$ normalization and after the exact critical compensation. The explicit Hessian certificate establishes the extra action hypothesis for the literal example. This general statement concerns an innovation mark, not the noisy or hard-aperture spectrum. In particular no extrapolation from strongly attenuated marks at scale $(\log N)/N$, and no evaluation of the original unmarked Heisenberg law, is asserted.


**Relation to the earlier exact native purity theorem.** TRACE-1027 yields $\sum_a p_a^2\asymp_\tau N^{-3/2}$ and exact finite Parseval gives $\|J_N\|_{\rm HS}^2\asymp_\tau\sqrt N$. The present rank-one Hessian proof is an independent portable lower-assumption route to the weaker power saving, not an improvement over the native purity exponent. Higher marker counts on the literal map have normalized bound $O(N^{-1/2})$. The invariant-joining deletion of the first mark is separate.

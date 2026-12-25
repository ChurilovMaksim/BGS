# Scale-resolved actual holonomy multiplicativity and noncentral curvature

**Registry:** BGS-TRACE-1297.

## Winding multiplicativity and genuine noncentral holonomy curvature {#sec:native-winding-curvature}

The preceding mesoscopic comparison identifies the quantitative range in which the actual loop matrices can be treated as nonlinear conjugacy characters. Here we strengthen this comparison to multiplicativity in operator norm, and show that genuinely noncentral commutators nevertheless occur with positive strength and weight in the larger actual polynomial library. We also isolate a limitation of the critically scaled principal symbol calculus itself.

::: theorem
[]{#thm:native-subcritical-multiplicativity label="thm:native-subcritical-multiplicativity"} Write $W_l=W_l(0)$ for the true zero-twist loops, and put $b_\tau=(1+10^{-70})^{-1}$ as in the earlier homogeneous commutator estimate. Uniformly for integer windings $|l|,|k|\le R$, $$\label{eq:native-loop-multiplicativity}
 \|W_l W_k-W_{l+k}\|_{\rm op}
     \le C(1+R)N^{1/2-b_\tau}+C R^2/N.$$ In particular actual loop multiplication is asymptotically abelian and character-like in operator norm for every fixed subcritical polynomial radius $R\le N^\alpha$, $\alpha<b_\tau-\tfrac12$.

There nevertheless exist a fixed integer winding $l_*\ne0$ and fixed $c_*,p_*>0$, independent of dimension, for which the actual common polynomial tight library has weight at least $p_*$ on windings $k$ satisfying $$\label{eq:native-macro-projective-defect}
 \inf_{|c|=1}\|W_k W_{l_*}W_k^*-cW_{l_*}\|_{2,n}\ge c_*,
 \qquad \|T\|_{2,n}^2=N^{-1}\operatorname{Tr} T^*T.$$ These are true noncentral concatenated contractible holonomy commutators (their net winding is zero). If one winding is fixed, however, such a phenomenon requires nearly macroscopic or larger windings of the other: $$\label{eq:native-fixed-macro-scale}
 \sup_{|k|\le N^\beta}\|[W_k,W_l]\|_{\rm op}\longrightarrow0
 \quad\text{for every fixed }l,\ \beta<b_\tau .$$ No conclusion about two simultaneously growing critical windings, a full tensor gap or the pinned trace is asserted.
:::

::: proof
*Proof.* **Hölder modulus of the literal conjugacy.**

The actual $F,F^{-1}$ in the fixed adapted linear eigenframe have Lipschitz bound $\Lambda=\lambda^{1+10^{-70}}$ by the same exact finite Fourier derivative margin used in the homogeneous commutator proof. The true structural conjugacy $hF=Lh$ is uniformly close to the identity. For an initial distance $t$, the physical orbit segments through positive and negative dates $n=\lfloor\log(\varepsilon/t)/\log\Lambda\rfloor$ stay within a fixed small threshold $\varepsilon$. Thus their $h$-images under $L$ stay in a fixed small lift-tracking chart through these dates, since $h$ is uniformly near identity and $\varepsilon$ can be chosen small compared with the linear lift uniqueness threshold. On these dates the representatives of their difference obey the exact linear recursion: the linear image of one small representative is also smaller than the uniqueness threshold. The two extreme dates bound the initial stable and unstable components by $C\lambda^{-n}$. Consequently $$|h(x)-h(y)|_{\mathbb T^2}\le C\,d(x,y)^{b_\tau}.$$ For $f_l=e(l\cdot h)$ this gives the uniform modulus $|f_l(x)-f_l(y)|\le C|l|d(x,y)^{b_\tau}$.

**Anti-Wick product estimate.**

Use the same exact discrete Gaussian coherent frame as in the mesoscopic approximation. Its isometric analysis map is $$C:H_N\longrightarrow\ell^2((\mathbb Z/N)^2),\qquad
 (C\psi)_w=N^{-1/2}\langle\psi_w,\psi\rangle .$$ Writing $\Pi=CC^*$, we have $\mathcal A_N(f)=C^*M_f C$ for discrete multiplication $M_f$ on the grid and $\Pi_{w,w'}=N^{-1}\langle\psi_w,\psi_{w'}\rangle$. There is a uniform Gaussian overlap bound $$\label{eq:native-coherent-gaussian-overlap}
 |\langle\psi_w,\psi_{w'}\rangle|
       \le C\exp(-c|w-w'|_N^2/N)$$ in centered finite labels. Indeed in the reference periodized Gaussian overlap with $W_{(q,p)}$ expand the period sums in the two factors, relabel the first position by $n\in\mathbb Z$ and the difference of period indices by $r\in\mathbb Z$. The exponent of the two position Gaussians contains $$n^2+(n-q+rN)^2
   =2(n-(q-rN)/2)^2+(q-rN)^2/2.$$ Apart from a scalar the modulation of the $n$ sum is $e(pn/N)$. Poisson summation bounds its absolute value by $\sqrt{N/2}\sum_{s\in\mathbb Z}
   e^{-\pi(p+sN)^2/(2N)}$, uniformly in the shifted real center. The Gaussian square normalization is comparable to $N^{-1/2}$, cancelling the square-root factor. The remaining period sum contributes $\sum_r e^{-\pi(q-rN)^2/(2N)}$. Both period sums are bounded by a constant times the centered Gaussian decay, including the at most two comparable tails at a cell edge. Finite Weyl covariance gives [\[eq:native-coherent-gaussian-overlap\]](#eq:native-coherent-gaussian-overlap){reference-type="eqref" reference="eq:native-coherent-gaussian-overlap"} on the whole frame.

For any two symbols the exact product difference is $$\mathcal A_N(f)\mathcal A_N(g)-\mathcal A_N(fg)
       =C^*M_f[\Pi,M_g]C .$$ With $g=f_k$, the modulus of the commutator kernel is bounded by $$\frac{C|k|}{N}\exp(-c|w-w'|_N^2/N)
                  (|w-w'|_N/N)^{b_\tau}.$$ The row and column sums are $O(|k| N^{-b_\tau/2})$ by the two-dimensional Gaussian moment sum. The Schur test gives $$\|\mathcal A_N(f_l)\mathcal A_N(f_k)
                 -\mathcal A_N(f_{l+k})\|
       \le C |k| N^{-b_\tau/2}.$$ Use now the previously proved genuine mesoscopic estimate $$\|W_l-\mathcal A_N(f_l)\|
   \le C(1+|l|)N^{1/2-b_\tau}+C|l|^2/N .$$ The anti-Wick operators are contractions. A two-factor replacement and a final replacement of the sum symbol give [\[eq:native-loop-multiplicativity\]](#eq:native-loop-multiplicativity){reference-type="eqref" reference="eq:native-loop-multiplicativity"}, since $|l+k|\le2R$ and $b_\tau/2\ge b_\tau-1/2$. This argument controls products of any fixed number of subcritical loops; it does not silently allow a growing number of factors.

**Non-Haar character and macroscopic curvature.**

Let $\mu=h_*m_{\rm area}$. This is the true pushforward of area, not assumed Haar on the linear cat. Its strict entropy inequality follows directly from the already established literal geometric-pressure result: actual area is the unique Gibbs equilibrium for the negative unstable potential $-\phi$, $P(-\phi)=0$ and $P(0)=\log\lambda$. The four literal fixed-point unstable multipliers differ at every nonzero prescribed coupling by the exact derivative-trace identity in the pressure theorem, so the pressure function $t\mapsto P(t\phi)$ is strictly convex. Were area also the maximal-entropy measure, its single variational affine function $h_{\rm area}+t\int\phi\,dm_{\rm area}$ would touch pressure at both $t=0,-1$, contradicting strict convexity between them. It follows that $\mu\ne$ Haar, since $h$ conjugates both dynamics. This argument does not discard a remainder of a perturbative pressure expansion and applies to the physical inverse time orientation as entropy is unchanged.

By uniqueness of Fourier coefficients of probability measures choose a fixed $l_*\ne0$ with $m_*=\int e(l_*\cdot z)\,d\mu(z)\ne0$. The full support of $\mu$ gives $|m_*|<1$, because equality in the circle triangle inequality would make that character constant on the entire support. The fixed-winding unique principal symbol and normalized Weyl trace identity (fixed finite holonomy truncation, then the uniform geometric tail) give $m_N=\operatorname{tr}_N(W_{l_*})\to m_*$. The actual common polynomial one-design, with $\epsilon_N=o(1)$, has conjugation channel $\Phi_N(T)=\sum p_{N,k} W_k T W_k^*$ satisfying $\|\Phi_N(T)-N^{-1}\operatorname{Tr}(T) I\|_{\rm op}
 \le C\epsilon_N$ for each contraction $T$. Indeed the Choi order gives this directly on positive inputs, and decomposing a contraction into real and imaginary Hermitian parts and adding identity where necessary gives the asserted bound.

Set $A=W_{l_*}$ and use true normalized one-copy HS norm. Then exact expansion yields $$\sum_k p_{N,k}\|W_k A W_k^*-A\|_{2,n}^2
   =2-2\Re\operatorname{tr}_N(A^*\Phi_N(A))
   =2(1-|m_N|^2)+O(\epsilon_N).$$ For any unit scalar $c$, trace invariance and trace Cauchy--Schwarz give $|1-c||m_N|\le\|W_k A W_k^*-cA\|_{2,n}$. Hence $$\|W_k A W_k^*-A\|_{2,n}
 \le (1+|m_N|^{-1})
       \inf_{|c|=1}\|W_k A W_k^*-cA\|_{2,n}.$$ The averaged squared projective defect is consequently bounded below by a positive fixed number $q$ (a fixed small multiple of $|m_*|^2(1-|m_*|^2)/(1+|m_*|)^2$ suffices). Every defect is at most two. Splitting its bounded squared expectation shows mass at least $q/8$ on defects $\ge\sqrt{q/2}$, proving [\[eq:native-macro-projective-defect\]](#eq:native-macro-projective-defect){reference-type="eqref" reference="eq:native-macro-projective-defect"}. The loop commutator is the genuine concatenation of the four respective stable/unstable loops and inverses, with zero net winding, so its distance from scalar is precisely this noncentral contractible-holonomy defect.

**Fixed winding versus larger winding.**

For each fixed $l$ use its fixed finite-$J$ smooth approximate symbol $a_{l,J}$ from the principal-symbol theorem. Its weighted Fourier sum $\sum_v |v|_1|\widehat a_{l,J}(v)|$ is finite. The exact elementary-Weyl commutator bound of the actual smooth obstruction, together with the Weyl product telescope for unwrapped integer $v$, thus gives $$\|[W_k,\operatorname{Op}_N(a_{l,J})]\|
       \le C_{l,J}(1+|k|)N^{-b_\tau}.$$ All alias phases disappear in these norms. The actual loop approximation gives $\limsup_N\|W_l-\operatorname{Op}_N(a_{l,J})\|
 \le C\tau |l|\lambda^{-J}$. For $\beta<b_\tau$ first let $N\to\infty$ on the stated winding range, then $J\to\infty$. This proves [\[eq:native-fixed-macro-scale\]](#eq:native-fixed-macro-scale){reference-type="eqref" reference="eq:native-fixed-macro-scale"} and the scale requirement following [\[eq:native-macro-projective-defect\]](#eq:native-macro-projective-defect){reference-type="eqref" reference="eq:native-macro-projective-defect"}. The constants are asymptotically positive at the literal strength, not numerical lower bounds on moderate dimensions. ◻
:::

### Why the critical finite truncation is not yet a curvature calculation

The available homogeneous commutator estimates identify the precise difficulty at two simultaneously growing windings. Let $E_i(l),E_j(k)$ be the exact normalized relative factors of the stable or unstable comparison products, with signed flow dates $i,j$ (negative for unstable). Their physical translated displacements obey $|d_i|\le C|l|\lambda^{-|i|}/N$ and $|d_j|\le C|k|\lambda^{-|j|}/N$. Before flow-date conjugation the exact relative Duhamel comparison for $Y_{d,s}=K_{d,s}^*K_s$ gives $$\|[Y_{d,\tau},A]\|
     \le CN\tau |d|\mathfrak d(A),
 \qquad \mathfrak d(U_0^r A U_0^{-r})
     \le \Lambda^{|r|}\mathfrak d(A).$$ Reverse relative order is obtained by adjoint and reference-kick conjugation, with only the established fixed factor in the seminorm. Testing on the ordinary Weyl axes therefore gives $\mathfrak d(Y_{d_i,\tau})\le C\tau |l|\lambda^{-|i|}/N$. Conjugating the full pair of relative factors by the common original $U_0^i$, and using the homogeneous seminorm propagation over their date difference, yields $$\label{eq:native-critical-factor-barrier}
 \|[E_i(l),E_j(k)]\|
    \le C\tau^2\frac{|l||k|}{N}
               \lambda^{-|i|-|j|}\Lambda^{|i-j|}.$$ Fixed bare and reference-kick factors in the relative recursions change only constants. This is an exact bound on actual finite factors, which can also be capped by the trivial norm two. Individually $\|E_i(l)-I\|\le C\tau |l|\lambda^{-|i|}$. At critical $|l|,|k|\asymp\sqrt N$, the first prefactor no longer supplies a vanishing power. For $0\le i\le j$ the remaining factor is $\lambda^{-2i}(\Lambda/\lambda)^{j-i}$, and for opposite-sign dates it is $(\Lambda/\lambda)^{|i|+|j|}$. The true norm tails of the loop comparisons are controlled by $C\tau \sqrt N\lambda^{-J_N}$ and become small above the half-logarithmic date (a positive fixed margin in $J_N/\log_\lambda N$ suffices for inverse powers). Summing [\[eq:native-critical-factor-barrier\]](#eq:native-critical-factor-barrier){reference-type="eqref" reference="eq:native-critical-factor-barrier"} over early-late factor pairs through these dates does not give a uniformly vanishing error after fixed truncation $J$, then $N\to\infty$ and finally $J\to\infty$: the upper budget has no geometric decay in the date separation. The trivial cap does not fix the intermediate range. Thus a signed/projective cancellation within the assembled products, or a genuinely stronger long-date commutator estimate, is required to justify a critical curvature symbol by this route. This is a limitation of the available estimate, not an assertion that the actual long tail produces a nonzero effect.

### Singular conjugacy and the critical principal-symbol calculus

There is a further precise obstruction to extracting a noncentral critical signal merely by quantizing the classical conjugacy characters. At every fixed $C_0>0$ the leading anti-Wick approximants obey $$\label{eq:native-critical-principal-HS}
 \sup_{|l|,|k|\le C_0\sqrt N}
 \|\mathcal A_N(f_l)\mathcal A_N(f_k)
                  -\mathcal A_N(f_{l+k})\|_{2,n}\longrightarrow0 .$$ Thus the principal-symbol quantizations themselves remain multiplicative, commutative and approximately unitary in normalized Hilbert--Schmidt norm at the critical radius, although we have not identified the true physical loops at that radius with these approximants.

::: proof
*Proof.* **Pointwise higher-than-linear modulus.**

Write $\chi$ for the positive Lyapunov exponent of normalized physical area, constant almost everywhere by ergodicity. The audited area entropy formula identifies it with the metric entropy of area, so the strict pressure argument above gives $\chi<\log\lambda$. Both time orientations have the same positive exponent by area preservation. Choose $0<\eta<(\log\lambda-\chi)/4$. At almost every reference point $z$, Birkhoff along both positive and negative time gives for every initial length $n$ a bound $C(z,\eta)e^{(\chi+\eta)n}$ on the product of the corresponding one-dimensional unstable derivative expansions (enlarge the prefactor to handle finitely many initial dates).

This gives an orbit-closeness upper bound for arbitrary nearby points, not just typical neighbors. At each date of the reference orbit take a unit stable/unstable frame. Uniform angle and the one-step literal cone bounds ensure that the derivative between these frames is diagonal with expansion $J^u>1$ and contraction $J^s<1$; its max-coordinate norm is $J^u$. In either orientation, the mean derivative along a short real segment differs from the reference derivative by $O(\varepsilon)$ uniformly in these frames when the points are within $\varepsilon$, by the fixed $C^2$ bounds and uniform angle. Choose the small chart threshold for unique lift tracking and so that $J^u+C\varepsilon\le e^\eta J^u$. Then displacement growth along any prefix on which the chart condition holds is at most $C(z,\eta)e^{(\chi+2\eta)|j|}$. Induction using this estimate at each prefix shows that any neighbor within $c(z,\eta)\varepsilon e^{-(\chi+2\eta)n}$ of z stays in the small chart through $|j|\le n$. Choosing the threshold smaller if needed by uniform continuity of $h$, its conjugate difference under all these $L$ dates remains in a linear lift-tracking neighborhood. The linear extreme-date argument bounds the original $h$-difference by $C\lambda^{-n}$. With $n=\lfloor\log(c(z,\eta)\varepsilon/t)/(\chi+2\eta)\rfloor$ for physical distance $t$ small, this gives uniformly over all sufficiently close neighboring $z'$ of this $z$ $$d(h(z'),h(z))\le C'(z,\eta)
  d(z',z)^{\,\log\lambda/(\chi+2\eta)}.$$ The exponent is strictly larger than one; in particular $h$ has derivative zero at physical-area almost every point in local charts. There is no assertion about this pointwise regularity at exceptional periodic points, nor about global Lipschitz regularity.

**Critical normalized HS kernel estimate.**

With the same coherent analysis projection $\Pi$ as above, for a grid multiplier $g$ the identity $$\frac1N\|[\Pi,M_g]\|_{\rm HS}^2
 =\frac1{N^3}\sum_{w,w'}|\langle\psi_w,\psi_{w'}\rangle|^2
                         |g(z_w)-g(z_{w'})|^2$$ is the expectation over uniform center $w$ and independent Weyl displacement $v=w'-w$ with probability $p_v=N^{-1}|\langle\psi_0,W_v\psi_0\rangle|^2$, the exact ambiguity probabilities of the Berezin channel. Both centered second moments are $O(N)$ by the earlier modulation Parseval and Gaussian Poisson proof. Hence physical displacement larger than $M/\sqrt N$ has probability at most $C/M^2$.

For $|l|\le C_0\sqrt N$ and $g=f_l$, compare the discrete center average with area by integrating over each grid cell while fixing the discrete displacement of its second endpoint. By the global Hölder estimate above, changing from the grid endpoint to the continuous cell endpoint costs at most $C N^{1/2-b_\tau}=o(1)$ at both phase factors, hence also $o(1)$ for their bounded squared difference. For continuous area center $z$ and every fixed $M$, the pointwise higher-than-linear modulus just proved implies $$\sup_{\substack{|l|\le C_0\sqrt N\\ |t|\le M/\sqrt N}}
        |f_l(z+t)-f_l(z)|\longrightarrow 0
 \quad\text{for area-almost every }z.$$ Indeed an exponent $\gamma>1$ bounds this by $C(z)M^\gamma N^{(1-\gamma)/2}$. Dominated convergence, followed by $M\to\infty$ for the ambiguity tail, shows $$\sup_{|l|\le C_0\sqrt N} N^{-1}\|[\Pi,M_{f_l}]\|_{\rm HS}^2
        \longrightarrow0 .$$ The exact anti-Wick product identity used above and the HS ideal inequality for its isometric or norm-one outer factors now prove [\[eq:native-critical-principal-HS\]](#eq:native-critical-principal-HS){reference-type="eqref" reference="eq:native-critical-principal-HS"}. Taking $k=-l$ also proves $\|\mathcal A_N(f_l)^*\mathcal A_N(f_l)-I\|_{2,n}\to0$ by adjoint compatibility of the anti-Wick map. ◻
:::

It follows that any genuine noncentral curvature of the true loops at the two-critical-winding scale must reside in a correction to the leading anti-Wick conjugacy characters; a formal smooth Poisson bracket of $h$ is not a justified source of such a signal. In this setting a normalized HS critical comparison would already be useful: for a vector whose one-leg density is trace-norm close to $I/N$, the squared norm of a one-copy error is the trace against that marginal of the error adjoint square, which is small if the error is small in normalized HS and bounded in operator norm. No such comparison for actual critical loops is proved here. The complete near-charge tensor residual and pinned BGS limit remain open.

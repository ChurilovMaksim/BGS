# Smooth coboundary normal forms and enlarged physical spectral matching corridors

**Registry:** BGS-TRACE-1481.

::: theorem
Let $U=U_N=e^{iN\tau A_N}M_N$ be the original zero-boundary propagator at $\tau=10^{-80}$, $N=41^n$. Let $a$ be any fixed real smooth torus symbol. In the ordinary Weyl convention of the model, write $$F=S\circ\Phi_g^{\tau/(2\pi)},\qquad
 b=a\circ F,\qquad h=-\frac{\{a,b\}}{2\pi},\qquad c=a-b ,$$ where $\{a,b\}=a_qb_p-a_pb_q$ and $\Phi_g$ is the original Hamiltonian flow. All these are fixed symbols, independent of $N$. Consider two families of additional physical kicks appended to $U$: $$V_N(t)=e^{it\operatorname{Op}_N(c)}U,\qquad
 V_N^{\mathrm{corr}}(t)=
   \exp\left(i\left[t\operatorname{Op}_N(c)
                       -\frac{t^2}{2N}\operatorname{Op}_N(h)\right]\right)U .$$ Equivalently the physical appended Hamiltonian symbols are $\epsilon c$ and $\epsilon c-\epsilon^2h/2$, with $\epsilon=t/N$. These are not changes of the original single kick coefficient.

For every fixed $p\geq1$, the eigenangles of $V_N(t)$ and $U$ can be matched with shortest unfolded displacements $d_i$ satisfying $$\left(\frac1N\sum_i|d_i|^p\right)^{1/p}
 \leq C_p\left(
       \frac{t^2}{\sqrt{\log N}}+
       \frac{|t|^4\log N}{N}+\frac{|t|^3+|t|}{N}\right)
 \label{eq:native-smooth-coboundary-cost}$$ uniformly in particular for $|t|=o((\log N)^{1/4})$. Thus every fixed matching moment vanishes uniformly on any such symmetric parameter window.

For the corrected family there is a stronger maximum-displacement matching: $$\max_i |d_i^{\mathrm{corr}}|
 \leq C\,\frac{|t|+t^2+|t|^3}{N}
 \label{eq:native-corrected-coboundary-max-cost}$$ uniformly on $|t|\leq T_N=o(N^{1/3})$. In terms of the physical parameter this permits $|\epsilon|=o(N^{-2/3})$.

The two respective matching conclusions imply uniform comparison of bounded continuous weak local point-field functionals with the original field (and between any two parameters in the respective windows), under a uniform unfolded origin. In the first family, an evaluated averaged canonical statistic on the window transfers to every parameter if its averaged local count has a bounded fixed moment of order $q>2$. In the corrected family a bounded averaged second count moment is sufficient. No averaged canonical evaluation is asserted here.
:::

::: proof
*Proof.* *Actual fixed-symbol Weyl estimates.* In the ordinary convention of the model, the Fourier label $u=(k,l)$ has action $$(W_u f)(x)=e^{2\pi i k(x+l/(2N))}f(x+l/N).$$ For $v=(k',l')$, direct multiplication gives the exact identity $W_uW_v=e^{\pi i(k'l-kl')/N}W_{u+v}$, including the exact phases under any aliases. The Fourier coefficient of the Poisson bracket from this pair has factor $4\pi^2(k'l-kl')$. Therefore the sine expansion of the commutator gives, for fixed smooth $a,b$, $$[\operatorname{Op}_N(a),\operatorname{Op}_N(b)]=\frac{i}{2\pi N}\operatorname{Op}_N(\{a,b\})
     +O_{\mathrm{op}}(N^{-3}).
 \label{eq:native-smooth-coboundary-weyl-commutator}$$ Indeed, every $W_{u+v}$ is unitary, so the error is bounded by the absolute Fourier sum $$C N^{-3}\sum_{u,v}|\widehat a(u)|\,|\widehat b(v)|\,|u|^3|v|^3 ,$$ which is finite for fixed smooth symbols. This argument uses ordinary Weyl labels directly and does not replace them by a truncated classical product.

With $X_g=(g_p,-g_q)$, the same expansion gives $$iN[A_N,\operatorname{Op}_N(f)]
   =\operatorname{Op}_N(X_gf/(2\pi))+O_{\mathrm{op}}(N^{-2}).$$ For $f_s=f\circ\Phi_g^{s/(2\pi)}$ the requisite weighted Fourier norms are bounded uniformly for $s$ in a fixed bounded time interval. Comparing the derivative of $\operatorname{Op}_N(f_s)$ to the exact conjugation derivative with unitary Duhamel gives fixed-time Egorov with $O_{\mathrm{op}}(N^{-2})$ error. The exact metaplectic ordinary Weyl pullback for this checkerboard matrix is $f\mapsto f\circ S$: the raw and ordinary gauges are compatible since $S\equiv I\bmod2$. As fixed by the model convention, conjugation by $U$ therefore pulls back by $F=S\circ\Phi_g^{\tau/(2\pi)}$, with the same operator-norm error.

Set $$G=\operatorname{Op}_N(a),\quad B=UGU^*,\quad D=G-B,\quad
 C=[G,B],\quad H=iNC .$$ The preceding estimates imply $$\begin{split}
 B&=\operatorname{Op}_N(b)+O_{\mathrm{op}}(N^{-2}),\\
 H&=\operatorname{Op}_N(h)+O_{\mathrm{op}}(N^{-1}),\\
 \|C\|&=O(N^{-1}),\qquad
 \|[G,C]\|+\|[D,C]\|=O(N^{-2}).
 \end{split}
 \label{eq:native-smooth-coboundary-nested-bounds}$$ To see the last estimate, insert the leading smooth bracket in $C$ from [\[eq:native-smooth-coboundary-weyl-commutator\]](#eq:native-smooth-coboundary-weyl-commutator){reference-type="eqref" reference="eq:native-smooth-coboundary-weyl-commutator"}; its commutator with either leading smooth symbol costs another factor $N^{-1}$, and commuting the $O_{\mathrm{op}}(N^{-2})$ remainder with bounded operators costs $O(N^{-2})$. The real symbol $h$ has zero area mean by integration by parts on the torus. Thus the original physical sign of $b$ and the sign of the principal bracket $h$ are both fixed, not arbitrary conventions.

*First-order finite gauge and higher moments.* First use the exact finite coboundary kick $V^{\mathrm{ex}}(t)=e^{itD}U$. Following the finite gauge of FLOW001, its conjugate is $$Q(t)=e^{-itG}V^{\mathrm{ex}}(t)e^{itG}=W(t)U,\qquad
 W(t)=e^{-itG}e^{itD}e^{itB}.$$ It has the same complete spectrum. Direct differentiation, using $[D,B]=C$, gives $$\begin{split}
 W'(t)W(t)^*
    &=-iG+i\operatorname{Ad}_{e^{-itG}}D
      +i\operatorname{Ad}_{e^{-itG}e^{itD}}B\\
    &=i\operatorname{Ad}_{e^{-itG}}
                    \bigl(\operatorname{Ad}_{e^{itD}}B-B\bigr)
      =-\int_0^t\operatorname{Ad}_{e^{-itG}e^{iuD}}C\,du .
 \end{split}$$ The formula holds with signed integration also for $t<0$. Write $Q'=(i/N)K_tQ$ with $K_t$ selfadjoint. Telescoping the two unitary conjugations in the last integral yields $$\begin{split}
 \|K_t-tH\|&\leq Nt^2\left(\|[G,C]\|
                                  +\tfrac12\|[D,C]\|\right)
                       =O(t^2/N),\\
 \|Q(t)-U\|&\leq \tfrac12 t^2\|C\|=O(t^2/N).
 \end{split}
 \label{eq:native-smooth-coboundary-gauge}$$ The second bound follows by integrating the norm of the exact logarithmic derivative, so no exponentially growing norm factor is introduced.

Fix $p\geq1$, take a fixed even $2r\geq p$, and let $J=\lfloor c_r\log N\rfloor$ with $c_r>0$ sufficiently small. Apply the centered Gibbs moment and logarithmic Weyl estimates of the higher-moment physical spectral-flow theorem to $H=\operatorname{Op}_N(h)+O_{\mathrm{op}}(N^{-1})$. In particular the normalized Schatten $p$-norm of its $J$-date conjugation average under $U$ is $O_p((\log N)^{-1/2})$. The fixed $O_{\mathrm{op}}(N^{-1})$ symbol error is negligible. By a date-by-date unitary telescope and [\[eq:native-smooth-coboundary-gauge\]](#eq:native-smooth-coboundary-gauge){reference-type="eqref" reference="eq:native-smooth-coboundary-gauge"}, the corresponding average under $Q(t)$ differs in operator norm by $$O\bigl(J\|Q(t)-U\|\bigr)=O(Jt^2/N).$$ In each orthonormal eigenbasis $\psi_i(t)$ of $Q(t)$, such averaging leaves the diagonal of $H$ unchanged. Scalar spectral Jensen and the norm triangle therefore give $$\left(\frac1N\sum_i
    |\langle\psi_i(t),H\psi_i(t)\rangle|^p\right)^{1/p}
    \leq C_p(\log N)^{-1/2}+C Jt^2/N .$$ Together with $K_t=tH+O_{\mathrm{op}}(t^2/N)$ this bounds the diagonal $p$-norm of $K_t$ by $$C_p |t|(\log N)^{-1/2}+C J|t|^3/N+C t^2/N .$$ Follow continuous eigenphase branches from $0$ to $t$, using local Hermitian logarithms of the analytic unitary path and the compressed derivative formula at multiplicities. Their unfolded velocities are $\langle\psi_i(s),K_s\psi_i(s)\rangle/(2\pi)$. Shortest circular displacement is bounded by absolute integrated velocity. Minkowski's inequality in the normalized finite $\ell^p$ space and integration along the path therefore yield $$\left(\frac1N\sum_i|d_i^{\mathrm{ex}}|^p\right)^{1/p}
       \leq C_p\left(\frac{t^2}{\sqrt{\log N}}
                        +\frac{|t|^4\log N+|t|^3}{N}\right).$$ These estimates establish the requisite semiclassical inputs of the finite FLOW001 gauge for the actual smooth physical system and extend its second-moment argument to every fixed matching moment.

Since $D=\operatorname{Op}_N(c)+O_{\mathrm{op}}(N^{-2})$, exponential Duhamel gives $\|V_N(t)-V^{\mathrm{ex}}(t)\|=O(|t|/N^2)$. For two nearby unitaries $V,W$, the principal Hermitian logarithm $J_0=-i\log(VW^*)$ has norm at most a fixed multiple of $\|V-W\|$. Following the unitary geodesic $e^{isJ_0}W$ matches the eigenangles with maximum circular displacement at most $\|J_0\|$, by the instantaneous compressed derivative bound. Thus the fixed-symbol replacement costs an additional $O(|t|/N)$ maximum unfolded displacement. This proves [\[eq:native-smooth-coboundary-cost\]](#eq:native-smooth-coboundary-cost){reference-type="eqref" reference="eq:native-smooth-coboundary-cost"} on the stated window, without a gap or density assumption.

*Second-order corrected finite normal form.* There is a separate deterministic correction that needs no central moment estimate. The matrix $$P(t)U=e^{itG}Ue^{-itG},\qquad P(t)=e^{itG}e^{-itB}$$ is an exact conjugate of the original. Set $X=iD$ and $Z(t)=tX+\tfrac12 t^2 C$, both constructed from skew-Hermitian generators. Direct differentiation and one further conjugation derivative show $$P'P^*=iG-i\operatorname{Ad}_{e^{itG}}B
       =X+tC+O_{\mathrm{op}}\bigl(t^2\|[G,C]\|\bigr).$$ For $R(t)=e^{Z(t)}$, the exact exponential differentiation formula gives $$R'R^*=\int_0^1\operatorname{Ad}_{e^{sZ(t)}} Z'(t)\,ds,
 \qquad [Z(t),Z'(t)]=\tfrac12t^2[X,C].$$ The integral differs from $Z'(t)=X+tC$ by at most $\tfrac12\|[Z(t),Z'(t)]\|=O(t^2/N^2)$, since all conjugating exponentials are unitary and $\|[D,C]\|=O(N^{-2})$. Thus the logarithmic derivatives of $P$ and $R$ differ by $O(t^2/N^2)$. Integrating the exact unitary comparison with $P(0)=R(0)=I$ proves $$\|P(t)-e^{Z(t)}\|\leq C |t|^3/N^2 .$$ This holds with both signs of $t$; no convergence of a large-norm Baker--Campbell--Hausdorff series is needed.

Now $C=-iH/N$, hence $Z(t)=i[tD-t^2H/(2N)]$. By [\[eq:native-smooth-coboundary-nested-bounds\]](#eq:native-smooth-coboundary-nested-bounds){reference-type="eqref" reference="eq:native-smooth-coboundary-nested-bounds"}, replacement in this skew-Hermitian exponent by $i[t\operatorname{Op}_N(c)-t^2\operatorname{Op}_N(h)/(2N)]$ costs $O((|t|+t^2)/N^2)$. Exponential Duhamel incurs the same norm error. It follows that $$\|V_N^{\mathrm{corr}}(t)-e^{itG}Ue^{-itG}\|
          \leq C\frac{|t|+t^2+|t|^3}{N^2}.$$ The unitary-geodesic matching above now gives [\[eq:native-corrected-coboundary-max-cost\]](#eq:native-corrected-coboundary-max-cost){reference-type="eqref" reference="eq:native-corrected-coboundary-max-cost"}, uniformly on $|t|\leq T_N=o(N^{1/3})$. In physical coefficients the corrected symbol is $\epsilon(a-b)+\epsilon^2\{a,b\}/(4\pi)$, as $\epsilon=t/N$. This is an explicitly designed smooth approximate conjugacy family, not a generic coefficient perturbation theorem.

*Weak and signed transfer.* The costs between any two parameters in a window follow by composing their bijections through the original phase multiset and using the circular triangle inequality, in $\ell^p$ for the first family and in maximum norm for the corrected family. For bounded continuous local point-field functionals, comparison under a uniform common origin follows from the same translation estimate as in the higher-moment spectral-flow theorem: for a compact smooth counting test $f$, the expected absolute discrepancy is at most $\|f'\|_{L^1}N^{-1}\sum_i|d_i|$. Uniform intensity gives tight local laws and hence the indicated weak-functional comparison. It does not assert existence of a weak limit.

If the averaged reference parameter field in the first family has a bounded $q$-moment with $q>2$, the one-sided packing and signed kernel transfer of the higher-moment physical spectral-flow theorem apply verbatim, because all fixed matching costs vanish. In the corrected family the stronger maximum bound permits the endpoint $q=2$ by a direct kernel estimate. For reference field $B$, write $x_i$ for its unfolded angles and $$C_N(B)=\frac1N\sum_{j=0}^{N-1} n_j(B)^2$$ for the fixed unit-bin collision cap. Let $e_N=o(1)$ be the uniform maximum unfolded displacement to a target field $A$. With the period-$N$ canonical kernel $k_N(x)=N^{-1}\sum_m w(m/N)e^{2\pi i mx/N}$, two discrete summations by parts give $|k_N'(x)|\leq C(1+|x|)^{-2}$ on the shortest circular interval. Interpolate each pair gap along the matching; its distance remains comparable to the original gap on the scale $1+|x|$ since $e_N=o(1)$. Hence the one-line additive estimate is $$\big|V_N(A)-V_N(B)\big|
   \leq \frac{C e_N}{N}\sum_{i,j}
           (1+d_{\mathrm{cyc}}(x_i,x_j))^{-2}
   \leq C' e_N C_N(B).$$ The last inequality follows by the fixed-bin offset convolution or dyadic shell count of TRACE1419. The averaged second origin-window count controls $\mathbb E C_N(B)$: each same-bin ordered pair contributes to the count squared in a radius-one moving origin window for an origin set of length at least one, and that count moment is bounded by a fixed covering from the unit-window moment. Integrating the displayed estimate over the reference parameter gives a vanishing uniform signed difference, without any moment assumption at the target. Thus any limit of such an evaluated averaged canonical statistic equals the pointwise one on the corrected window. ◻
:::

FLOW001 already contains the finite coboundary gauge identity and the underlying second-order commutator structure. The additional content here is its verification for the actual fixed smooth ordinary Weyl dynamics, the all-fixed-moment first-order spectral matching and the two-term fixed-symbol corrected appended kick with the stated polynomial maximum-matching corridor. These are comparison statements for specially chosen appended physical families. They neither evaluate an average in those families nor replace the original fixed single-generator, zero-boundary problem.

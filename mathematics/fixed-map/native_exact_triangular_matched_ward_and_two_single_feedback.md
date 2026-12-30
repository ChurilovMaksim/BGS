# The exact combined triangular Ward kernel and the complete two-single signed Ward feedback

**Scope and direct connection.** Keep the literal map $N=41^n$, zero twist, $\tau=10^{-80}$, and the actual W6 primitive Fredholm ratio. Use the exact finite triangular direct/reflected representation of TRACE1210, and the actual screened unmarked Ward loop from native_screened_ward_trace_and_resolvent_split_join.md. The new result evaluates jointly the matched pair and mixed third-clock contribution to that Ward loop, at every clock up to a fixed multiple of $N$. It also computes the full two-single signed imbalance response, including all common repetitions and both amplified numerator seams, in terms of actual scalar trace energies. A particularly useful linear combination eliminates the seam exactly. No assumption on actual CUE or Sine2, no phase reassignments, no absolute deletion of the generic unmatched complement.

Write $p_m=\operatorname{Tr}U_N^m$, $G_m=\sum_{k=1}^{m-1}p_k p_{m-k}$, and
$$
 D_{m,N}=N(|p_m|^2-m)+\Re(\overline{p_m}G_m),\qquad
 W_m=N|p_m|^2+\Re(\overline{p_m}G_m)=Nm+D_{m,N}.
 \tag{1}
$$
Under the exact triangular matched/unmatched representation let $K_m^{\rm match}$ be the matched pair coefficient and define $W_m^{\rm match}$ using the same projected ratio and the combined source derivative below. Then for every fixed $B$,
$$
 W_m^{\rm match}=Nm+O_B(N), \qquad 1\le m\le BN .
 \tag{2}
$$
Thus the complete normalized signed unmarked Ward coefficient in a bounded compact band is the *combined unmatched triangular response*, to additive $O_B(1/N)$ after summing with scale $N^{-3}$, not the unmatched second trace alone. The reference already cancels exactly, including times above the dimension.

For the total exact two-single signed calendar with one positive and one negative primitive multiplicity difference of size one, both at period $d$, distinct primitives and all common repetitions, write $K_{2,I}(m)$ and $W_{2,I}(m)$ for its mixed-pair and combined Ward coefficients summed over an arbitrary set $I$ of periods $aN\le d\le 7N/4$, $a>0$. Use the actual light-shell coefficients $A_{j,N}, B_{j,N}$, heavy cumulative coefficient $C_N$, and seam $J_N(d)$ of TRACE1218 section 5 (native_triangular_two_primitive_early_clock_feedback.md). Define
$$
 u=(m-d)_+,\quad q_\ell=\min(u,(N-\ell d)_+),\quad
 F=q_0-2q_1+q_2,\qquad
 F^W=q_0(N+m-q_0)-2q_1(N+m-d-q_1)+q_2(N+m-2d-q_2).
 \tag{3}
$$
Uniformly for $5N/4\le m\le7N/4$,
$$
 \boxed{W_{2,I}(m)=
 \sum_{d\in I}\left(\frac{|p_d|^2}{d^2}-\frac1d\right)
 \left[F^W(m,d)+(m+N/2) C_N(m-d)J_N(d)\right]
 +O_a(N^2/\log N).}                                             \tag{4}
$$
The striking exact difference from the already proved pair feedback is
$$
 F^W=mF+q_0(N-q_0), \qquad m>N.                                  \tag{5}
$$
In particular **the difference after subtracting $(m+N/2)$ times the pair coefficient is seam-free even at the amplified half-clock and dimension seams**:
$$
 \boxed{
 W_{2,I}(m)-(m+N/2)K_{2,I}(m)=
 \sum_{d\in I}\left(\frac{|p_d|^2}{d^2}-\frac1d\right)
 [q_0(N-q_0)-(N/2)F]+O_a(N^2/\log N).}
 \tag{6}
$$
There is no isolated half-period or hidden large boundary term in (6). In normalized weighted form this supplies a continuous signed integral transform of the actual earlier trace energies on *every* macroscopic period set, not just intervals separated from the seams. It is an alternative sector in the actual combined Ward residual; neither the remaining calendars nor the complete native $D_{m,N}$ are evaluated.

## 1. Exact combined source derivative

Use $x=AB$, $T=C/A$, $T'=D/B$, with bar on the negative numerator and denominator coefficients only, and the exact triangular $H_N$ of TRACE1210:
$$
 x^p T^r T'^s\longmapsto
 x^pT^rT'^s1_{\{r+s\le N\}}+
 x^{p+N-r-s}T^{N-s}T'^{N-r}1_{\{r+s<N\}}.
$$
Every original coefficient has $p\ge\max(r,s)$ before projection. For $D_U(z)=\det(I-zU_N)$ put $P(z)=\sum_{m\ge1}p_mz^m=-zD_U'(z)/D_U(z)$. At source one the first and second numerator ratio derivatives are exactly
$$
 \partial_T\frac{D_U(zT)}{D_U(z)}=-P(z),\qquad
 \partial_T^2\frac{D_U(zT)}{D_U(z)}
           =P(z)^2+P(z)-zP'(z).
$$
These are germ identities; the second follows by differentiating $D_U'/D_U=-P/z$. By the common-origin center average the mixed first derivative of the full ratio gives $|p_m|^2$ at degree $m$. The symmetrized mixed third derivative
$$
 \frac12(\partial_T^2\partial_{T'}+\partial_T\partial_{T'}^2)
$$
gives $(m-1)|p_m|^2-\Re(\overline{p_m}G_m)$ at that degree. Therefore on any represented germ $F$ define
$$
 \mathcal W_m(F)=[x^m]\left[(N+m-1)\partial_T\partial_{T'}
 -\frac{\partial_T^2\partial_{T'}+\partial_T\partial_{T'}^2}{2}\right]
                  H_N F\big|_{T=T'=1}.
$$
On the actual full physical ratio this equals $W_m$. This derivative acts on every matched or unmatched represented contribution separately. On a monomial at *output* clock $m$ and numerator powers $r,s$ its weight is
$$
 \phi_m(r,s)=rs\big(N+m-(r+s)/2\big).
 \tag{7}
$$
At the triangular numerator equality $r+s=N$, this is exactly $(m+N/2)rs$, hence the Ward-minus-$(m+N/2)$-pair functional annihilates all such terms even before summing. The isolated $p=m$ term and the reflected seam have different origins and are not conflated.

## 2. Exact shifted reference response including every seam

Use the same reference $R=(1-xT)(1-xT')/[(1-x)(1-xTT')]$. For every monomial shift $x^pT^rT'^s$ with nonnegative $p,r,s$, $p\ge\max(r,s)$, set $L=r+s$, $D_0=N-L$ and $q=\min((m-p)_+,D_0)$ when $D_0>0$. Then exactly for every integer $m\ge1$,
$$
 \mathcal W_m(x^pT^rT'^s R)=
 \begin{cases}
  \phi_m(r,s)1_{\{m=p\}}+q(N+m-r-s-q),&D_0>0,\\
  \phi_m(r,s)1_{\{m\ge p\}},&D_0=0,\\
 0,&D_0<0.
 \end{cases}                                                     \tag{8}
$$

To prove this expand
$R=1+\sum_{m_0\ge1}x^{m_0}\sum_{n=0}^{m_0-1}(TT')^n(1-T)(1-T')$,
with displacement $a,b\in\{0,1\}$, $\delta=a+b$, sign $(-1)^\delta$. The exact reflection reindexing used in TRACE1210 (D) applies unchanged to the symmetrized higher derivative: the direct terms at output $m$ obey $2n+\delta\le D_0$, $m\ge p+n+1$, while reflected terms reindex by $n'=D_0-n-\delta$ with $2n'+\delta>D_0$, $n'\le D_0-\delta$, $m\ge p+n'+1$. Their output powers are exactly $(r+n'+a,s+n'+b)$. Hence the two images give one copy of the signed rows for $0\le n\le D_0-\delta$ subject to the same clock inequality; all derivative weights are the genuine (7).

For $0\le n\le D_0-2$ the complete four-sign row gives
$$
 \sum_{a,b}(-1)^{a+b}\phi_m(r+n+a,s+n+b)
     =N+m-r-s-2n-1.
$$
This follows by taking the mixed first difference of $rs$, $r^2s$, $rs^2$: their differences are respectively $1$, $2r+1$, $2s+1$ at the row coordinates. At $n=D_0-1$ the excluded $(a,b)=(1,1)$ term is $\phi_m(N-s,N-r)$, producing its exact deficit compared with that complete row. At $n=D_0$ only the identical positive weight remains. If the clock ends at $m=p+D_0$, the reflected constant term of $R$ supplies precisely the deficit. If $m>p+D_0$ the last row supplies it instead. For $D_0=1$ the argument contains no initial full rows and still gives the stated result. Summing the $q$ complete linear row responses gives $q(N+m-L-q)$ since $\sum_{n=0}^{q-1}(2n+1)=q^2$. The direct constant term is $\phi_m(r,s)1_{m=p}$. For $D_0=0$ there is only this constant and the unreflected $n=0,a=b=0$ row, giving the second line of (8); for negative $D_0$ nothing survives.

At $p=r=s=0$, $q=\min(m,N)$ and $q(N+m-q)=Nm$ exactly for every clock. Notice this is not the diagonal ramp evaluated after cubic differentiation alone; the linear and third derivative terms have been combined before extraction.

## 3. Uniform actual matched evaluation

Use the actual factorization of TRACE1210 section 3 (or the equivalent scalar pressure factorization TRACE1221)
$$
 Z_{\rm match}=R L_{\rm light}\exp E_{\rm heavy},\quad
 E_{\rm heavy}=\sum_d\eta_d x^d(1-T^d)(1-T'^d),
 \qquad |\eta_d|\le C N^{-2} e^{Cd/N^2}.
$$
The light factor has uniformly exponentially summable coefficients, and its one-source margins equal one; hence the nonzero-$p$ row sums and column sums are zero. Through $p\le BN$ the heavy difference $\exp E_{\rm heavy}-1$ has $\ell^1$ norm $O_B(N^{-1})$, every positive total-numerator-degree shell norm $O_B(N^{-2})$, and every positive $x$-degree shell norm $O_B(N^{-2})$; the same bounds hold after multiplying by the light factor for the exceptional numerator shell $N$ and the positive isolated clock shells. These are precisely the explicit coefficient convolutions in TRACE1210 sections 4,6.

For $m,p\le BN$ and $L<N$, compare $q(N+m-L-q)$ in (8) with its unshifted value $Nm$. The difference is bounded by $C_B N(p+r+s)$: the truncated min changes by at most $p+r+s$, the quadratic expression is $C_B N$-Lipschitz in $q$, and the extra $L$ costs at most $NL$. The isolated $\phi_m(r,s)1_{\{m=p\}}$ costs at most $C_B N p^2$. For the light terms with $L\ge N$, necessarily $p\ge N/2$, and the total effect is exponentially small even after $O_B(N^3)$ as worst multiplier. For all other light terms the total coefficient sum at each positive $p$ vanishes, so subtract the unshifted value $Nm$ and sum the preceding error against the bounded light moments, obtaining $O_B(N)$. Moreover away from $m=N$ and zero clocks, the small light shifts yield *exact* cancellation of their correction: for $m/N$ separated below one and above zero, $q=m-p$, hence $(m-p)(N+p-L)$ is affine in $L$ at fixed $p$; for $m/N$ separated above one, $q=N-L$ and the formula is $m(N-L)$. The one-source margins annihilate either light polynomial, leaving only exponentially small light tails. This observation does not remove the heavy pressure correction.

For the heavy error $L_{\rm light}(\exp E_{\rm heavy}-1)$, the ordinary min response in (8) is $O_B(N^2)$, so its total norm $O_B(N^{-1})$ costs $O_B(N)$. The exceptional $L=N$ response and the isolated $p=m$ term are $O_B(N^3)$, while their respective shell norms are $O_B(N^{-2})$, giving the same $O_B(N)$ bounds. No high-degree $\ell^1$ cap on the actual unmatched ratio is used. This proves (2). For any bounded weights on $O(N)$ clocks the normalized scale $N^{-3}$ makes these errors $O(1/N)$.

## 4. All macroscopic two-single signed cells: exact transfer and seams

At fixed $d\asymp N$ let $\alpha_d=|S_d|^2-W_d$, $S_d=\sum_{\gamma:d}\operatorname{Tr}T_\gamma$, $W_d=\sum_{\gamma:d}|\operatorname{Tr}T_\gamma|^2$. The actual signed local $J/G$ aggregation of TRACE1218 sections 1,5, including its uniform W17 repeat and coefficient-Cauchy inputs, gives the entire exact two-single sector as
$$
 x^d(1-T^d)(1-T'^d) Z_{\rm match}\alpha_d+\mathcal E_d.
$$
Through a fixed multiple of $N$ clocks its coefficient absolute error is exponentially small (before projection). Cubic source derivatives cost only a polynomial $O(N^3)$; hence this remains negligible uniformly in the chosen period set. In particular no restriction on the common matched repetitions is introduced.

Apply (8) to the four shifts $x^d T^{\epsilon d}T'^{\epsilon'd}$ times the matched light-heavy factors. The exact ordinary response at zero extra shift is (3), by substituting $p=d$, $L=(\epsilon+\epsilon')d$. For arbitrary extra light coefficient $x^pT^rT'^s$, the ordinary response, globally across the cutoff, is
$$
 q'(N+m-r-s-(\epsilon+\epsilon')d-q'),\quad
 q'=\min((m-d-p)_+,(N-r-s-(\epsilon+\epsilon')d)_+).
$$
It is zero if $q'=0$ even when $L$ exceeds $N$. Its difference from the unshifted response is bounded by $C_BN(p+r+s)$, using the same Lipschitz argument as above (for nonzero min, the numerator cutoff bounds its second argument). Thus the light correction costs $O_B(N)$ by its first moment and coefficient sum one. The ordinary heavy error costs $O_B(N)$ by its $O(N^{-1})$ total norm. This part treats periods arbitrarily close to either hinge.

For the isolated input-degree correction at $d+p=m$ with total numerator less than $N$, its (7) weight is at most $C_B N$ times the corresponding pair weight $r_{\rm tot}s_{\rm tot}$. The pair proof of TRACE1218 section 5 bounds its **absolute** sum by $O(1)$ per $d$ (positive residual heavy clock shell $O(N^{-2})$, or exponentially small light tail when the residual is macroscopic, or for $d$ near $m>N$ only unshifted small light numerator remains). Consequently multiplying this absolute argument by $C_B N$ bounds our isolated correction by $O_B(N)$. No cancellation from the isolated correction is reused with a varying multiplier.

For the exceptional total numerator equality $r_{\rm tot}+s_{\rm tot}=N$, however, (7) is *identically* $(m+N/2)$ times the pair weight. Thus every such contribution, from every shifted term and light/heavy factor together, is exactly this common multiple of the corresponding pair seam. TRACE1218 section 5 isolates the heavy zero-numerator shell and shows that its seam plus light coefficients equal $C_N(m-d)J_N(d)$ up to $O(1)$ per period including all small residual shells; the rest of the equality-shell heavy contribution has the same absolute $O(1)$ bound. We therefore retain the **exact same** $C_N(m-d),J_N(d)$, now multiplied by $(m+N/2)$, at cost $O_B(N)$ per period. This is valid even for the near-half clock with $J_N(d)\asymp N^2$. For clarity the actual pair seam is
$$
 J_N(d)=-[2B_{N-d,N}+d(N-d)A_{N-d,N}]1_{\{d\le N\}}
 +[B_{N-2d,N}+d(N-d)A_{N-2d,N}]1_{\{2d\le N\}}.
$$
Because our multiplier is common across a fixed output clock, the previous exact light-plus-heavy coefficient summation and all seam parity issues are untouched.

This proves (4) first with $\alpha_d$ and per-period multiplier error $O_B(N)$. The conservative actual Fejér coarse arc cap of TRACE1218 yields $\sum_{d\in I}|\alpha_d|=O_a(N/\log N)$ (the bound is on the signed scalar absolute sum, not on the number of orbits). Thus that error sums to $O_a(N^2/\log N)$. Replacing $\alpha_d$ by $|p_d|^2/d^2-1/d$ costs $O_B(N)$ for the ordinary $O_B(N^2)$ multipliers: exponential signed imprimitive errors, plus $O(N^{-2})$ squared-weight error per period. For the potentially amplified seam, TRACE1218 gives the summable bound
$$
 |J_N(d)|\le C N^2\left[e^{-c(N-d)}1_{d\le N}
                      +e^{-c(N-2d)}1_{2d\le N}\right].
$$
The sum of these bounds is $O(N^2)$. Multiplying by $C_N=O_B(1)$, $m+N/2=O(N)$ and the $O(N^{-2})$ squared-weight error costs $O_B(N)$ after summing, still within the claimed error. This verifies every seam in (4).

## 5. Exact sign comparison, seam-free macroscopic transform

If $m>N$, either $d>m$ and all $q_\ell=0$, or $u=m-d\ge0$. For $\ell\ge1$, when the numerator cap is positive one has $u>N-\ell d$, hence $q_\ell=(N-\ell d)_+$, so $q_\ell(N-\ell d-q_\ell)=0$. Write each term in (3) as $m q_\ell+q_\ell(N-\ell d-q_\ell)$. This proves (5) exactly. Now subtract $(m+N/2)$ times the full TRACE1218 pair formula from (4). Both explicit seams, including their pressure cumulative factor, cancel identically; the pair error $O_a(N/\log N)$ times $m+N/2=O(N)$ has exactly the allowed error size. The result is (6).

As an illustration the exact ordinary sign profiles are:
* for $0<d\le N/2$, $F=-(d+N-m)_+$ and $F^W=dF$;
* for $d>N$, $F=q_0$ and $F^W=mq_0+q_0(N-q_0)$, nonnegative;
* for $N/2<d<N$, $F=q_0-2(N-d)$, still $F^W=mF+q_0(N-q_0)$. A negative pair multiplier can now have positive Ward multiplier (e.g. scaled $m/N=5/4,d/N=3/5$). Thus the sign change does not merely multiply a prior pair bound by a positive constant.

For a fixed bounded Lipschitz clock weight $\omega$ supported in $[5/4,7/4]$, define for real $t>0$
$$
 Q_\ell(v,t)=\min((v-t)_+,(1-\ell t)_+),\quad
 f(v,t)=Q_0-2Q_1+Q_2,\quad
 g(v,t)=Q_0(1-Q_0)-\tfrac12 f(v,t),\quad
 \mathcal G_\omega(t)=\int\omega(v)g(v,t)\,dv .
$$
These are continuous and piecewise Lipschitz, including $t=1/2,1$. Multiplying (6) by $N^{-3}\omega(m/N)$ and summing output clocks, using uniform Riemann error $O(1/N)$ for $\mathcal G_\omega$, yields for **every** subset $I\subset[aN,7N/4]$,
$$
 \begin{split}
 &N^{-3}\sum_m\omega(m/N)
      [W_{2,I}(m)-(m+N/2)K_{2,I}(m)]\\
 &\quad =
 N^{-2}\sum_{d\in I}\frac{\mathcal G_\omega(d/N)}{(d/N)^2}|p_d|^2
       -\sum_{d\in I}\frac{\mathcal G_\omega(d/N)}{d}
       +O_a(1/\log N).
 \end{split}                                                     \tag{9}
$$
The Riemann replacement uses $\sum|\alpha_d|=O_a(N/\log N)$, so the uniform $O(1/N)$ multiplier error is harmless even for adaptive period subsets. No Riemann approximation of the selected period set is needed. When $I$ comes from a fixed interval or finite union, the last deterministic sum tends to $\int_I\mathcal G_\omega(t)/t\,dt$ in scaled coordinates. The near-half and near-dimension periods require no exceptional exclusions in (9). The same proof as TRACE1218 section 6 allows $aN$ replaced by $D_N\gg N/\log N$ with uniform summed error $o(1)$, since the dyadic estimate $\sum_{D_N\le d\le 7N/4}|\alpha_d|=O(N^2/(D_N\log N)+\log N)$ multiplies a normalized $O(1/N)$ error. If needed, that extension uses the exact same W17 uniformity there, no new hypothesis.

The transform (9) is a new joint seam-free calibration of actual signed two-single calendars. Analogously, the complete unmatched Ward residual minus the weighted complete unmatched pair residual has no numerator-equality monomial at all, by (7). But the other reflected and direct rows remain, and the unknown scalar energies occur in (9). There is no unjustified contraction or sign inference for the complete unmatched calendar (it need not be positive). The result identifies the joint signed mechanisms that a further Volterra/loop argument has to exploit rather than estimating the two original absolute remainders separately.

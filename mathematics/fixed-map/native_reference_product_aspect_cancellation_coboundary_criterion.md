# Exact fixed-joining reference cancellation coboundary criterion

**Registry:** BGS-TRACE-1436.

## Exact fixed-joining reference cancellation criterion {#subsec:native-reference-cancellation-coboundary}

A complementary sector of the product-aspect estimates consists of forward and backward reference log-aspects that cancel. For a fixed invariant joining, persistent two-sided cancellation along the entire arithmetic tower has an exact measurable-cocycle description.

Let $T=F\times F$, let $\mu$ be any fixed invariant probability on the product torus, and put $$z=(x,y),\quad p(z)=\phi(x)=\log\lambda_x,\quad
 g(z)=\phi(x)-\phi(y),\qquad 0<p_{\min}\le p\le p_{\max},$$ where $\lambda_x$ is the exact moving saddle multiplier and the first leg is primary. The stable chart contracts by its inverse, so the backward expanding multiplier is exactly the corresponding prior-date product. For a primary log threshold $H>0$ set $$n_+(z,H)=\min\{n:\sum_{j=0}^{n-1}p(T^jz)\ge H\},\qquad
 n_-(z,H)=\min\{n:\sum_{j=1}^{n}p(T^{-j}z)\ge H\}.$$ The two reference log-aspects sum to $$B_H(z)=
 \log(b^+_{n_+}/a^+_{n_+})+\log(b^-_{n_-}/a^-_{n_-})
                  =\sum_{j=-n_-}^{n_+-1} g(T^j z).$$ This is the exact native primary stopping convention. Interchanging the primary leg changes the roof and the sign of $g$, without changing the coboundary property.

::: theorem
[]{#thm:reference-product-cancellation-coboundary label="thm:reference-product-cancellation-coboundary"} Let $H_n=\tfrac12 n\log41+O(1)$ be the sampled primary thresholds along the tower. Then $$\lim_{K\to\infty}\sup_{n\ge1}\mu\{|B_{H_n}|>K\}=0
 \quad\Longleftrightarrow\quad
 g=h_0\circ T-h_0\text{ for a finite measurable }h_0.$$ The same equivalence holds with uniform $L^2(\mu)$ boundedness and an $L^2$ transfer, and with uniform essential boundedness and a bounded transfer. Finitely many omitted samples have no effect. The hypothesis is two-sided tightness of the reference log-product, not merely failure of a one-sided threshold.
:::

::: proof
*Proof.* Form the compact expansion-clock suspension $$\begin{aligned}
 \Omega&=\{(z,u):0\le u\le p(z)\}/((z,p(z))\sim(Tz,0)),\\
 d\bar\mu(z,u)&=(\textstyle\int p\,d\mu)^{-1}d\mu(z)\,du
 \quad(0\le u<p(z)).
\end{aligned}$$ Its continuous flow $\Phi_t$ preserves $\bar\mu$. The base law of this representation has density $p/\int p\,d\mu$ bounded above and below. Write $r(z,u)=g(z)/p(z)$ on each roof piece, $$A_t(w)=\int_0^t r(\Phi_s w)\,ds,\qquad
 G_H(w)=\int_{-H}^{H}r(\Phi_s w)\,ds .$$ The integrated cocycle is continuous in $(w,t)$: on bounded time intervals there are uniformly finitely many roof crossings and the integral is a sum of continuous full terms $g(T^j z)$ and partial-interval length times $g/p$. Vanishing partial lengths handle the change of crossing count and the roof seam. No continuity of $r$ itself across seams is needed.

The integral on the exact two-sided primary stopping interval from $(z,0)$ is $B_H(z)$, and both endpoint overshoots are at most $p_{\max}$. Hence $$|B_H(z)-G_H(z,0)|\le2p_{\max}\|r\|_\infty .$$ Changing the initial phase from zero to any interior $u$ also changes the centered integral by at most this constant. The base-law comparison therefore transfers tightness, uniform $L^2$ bounds, or essential sup bounds of $B_H$ to the same properties of $G_H$ under $\bar\mu$, and conversely. By invariance $G_H(w)=A_{2H}(\Phi_{-H}w)$ has distribution equal to $A_{2H}$. The sampled times $2H_n$ have uniformly bounded gaps; the bounded increment estimate $|A_s-A_t|\le\|r\|_\infty|s-t|$ and $A_{-t}(w)=-A_t(\Phi_{-t}w)$ transfer any of these bounds to all real times.

Suppose first that the laws of $A_t$ are uniformly tight. The continuous skew-product flow $\Psi_t(w,s)=(\Phi_t w,s+A_t(w))$ admits an invariant probability $m$ with base marginal $\bar\mu$: average $(\Psi_t)_*(\bar\mu\otimes\delta_0)$ over $0\le t\le L$, use tightness and weak compactness, and pass to a limit as $L\to\infty$. The usual time-interval translation error at a fixed time $\tau$ is at most $2|\tau|/L$ for tests of sup norm one; continuity gives invariance. Disintegrate $m(dw,ds)=\bar\mu(dw)m_w(ds)$. Uniqueness of disintegration gives $m_{\Phi_t w}=(T_{A_t(w)})_*m_w$ almost everywhere for each fixed $t$, where on the real fibre $T_c$ denotes translation by $c$. The lower median of the fibre probability is a finite measurable $h(w)$, and medians commute with translations. Thus $$h(\Phi_t w)-h(w)=A_t(w).
                         \tag{*}$$ Fubini implies this for almost every pair $(w,t)$ on each bounded time interval.

To avoid evaluating an almost-everywhere equality on a null section, use same-roof pairs $u,u'=u+t$; this change of variables gives, for $\mu$-almost every $z$, $h(z,u')-h(z,u)=(u'-u)r(z)$ for almost every pair in the roof. Thus $h(z,u)-u r(z)$ has a common almost-everywhere value $h_0(z)$, measurably definable as its median over $u$. For pairs $u$ in the roof at $z$ and $u'$ in the next roof, use $t=p(z)-u+u'$; the same Fubini argument yields $$h(Tz,u')-h(z,u)=(p(z)-u)r(z)+u'r(Tz).$$ Substitute the two roof-affine identities to obtain $h_0(Tz)-h_0(z)=p(z)r(z)=g(z)$.

Under uniform second-moment bounds the same averaged measures and their weak limit have bounded second moments on the real fibre (truncate and use lower semicontinuity). Take the fibre mean rather than the median; it is translation-equivariant and belongs to $L^2(\bar\mu)$ by Jensen. The roof argument recovers an $L^2(\mu)$ transfer, since roof lengths are bounded above/below and $r$ bounded. For the uniform essential sup version the weak limit is supported in a fixed compact real fibre, giving a bounded transfer in exactly the same way.

Conversely define $h(z,u)=h_0(z)+u r(z)$ from the discrete transfer. Roof endpoints agree by the coboundary equation; along a common invariant full-measure set the piecewise roof computation gives $(*)$. The invariant base law implies uniform tightness of $A_t$ by the elementary union tail estimate for the two terms $h\circ\Phi_t-h$, or uniform $L^2$ or essential sup bounds in the stronger cases. Transfer to the sampled $B_H$ by the preceding bounded-overrun and phase comparison. No ergodicity of the joining was needed. ◻
:::

A bounded transfer makes every one-sided relative expansion sum bounded, both signed directions, on a common full-measure invariant set. Thus the complete aspect histories, not just their reference product, fall in the bounded-aspect geometric stratum. A merely measurable transfer does not imply this assertion. Even so it gives an exact measurable invariant slope $s(z)=e^{-h_0(z)}>0$ on the two unstable axes: $s(Tz)=\lambda_y s(z)/\lambda_x$, so $(1,s(z))$ maps to the corresponding direction at $Tz$ under the exact diagonal derivative. This is not a statement that the joining is supported on integral affine leaf segments or that this slope is smooth. Fixed time-shift graphs $y=F^kx$ do provide bounded coboundaries by telescoping; their area joining cannot survive the diagonal hole at all dates by area recurrence near fixed points.

The variable-aspect FUP only gives failure of selected one-sided threshold assignments; it does not establish tightness of the absolute product log on a single fixed invariant joining at all reference scales. In the actual Heisenberg problem both the quantum state and its positive frame measure vary with $N$, and fixed-time weak convergence cannot transfer the growing stopped-window constraints to every scale on a fixed limit. The theorem provides a precise obstruction in the persistent fixed-joining case, not a bound on the unmarked Planck Abel mass.

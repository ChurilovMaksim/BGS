# The hidden cold tag has exact Gevrey order two and a quenched two-sided edge cost

In the deterministic odd-dimensional two-site block arrays of exact source 3b091314, condition on any fixed finite number $k\ge1$ of **complete calibrated** actual cold port fields at the same origin. Here we compute the regularity and tails of the remaining posterior distribution of the unobserved scalar $c$. The argument likewise applies to the actual strictly interior zero lists if $k\ge2$, by identification of the calibrated fields in that model. There is no assertion about this posterior for the prescribed native map, nor about all cold inputs.

Set $P=6\pi$, $d=2\pi$, $x_j=V+Pj$, $y_j=x_j+d$, $f(x)=x/(1+x^2)$ and $a_j=f(x_j)-f(y_j)$. Knowing the support phase $V$, both outer endpoints $e_\pm=\Im H_*(i)\pm\sum_j|a_j|$ are explicitly fixed. The sign coefficients of the regularized tag are those in (4) of 3b091314. Write $b_j=2|a_j|$ and $B=2d/P^2=1/(9\pi)$; then $b_j\sim B/j^2$ on both tails. At either endpoint the inward deficit $X=|c-e_\pm|$ is a sum of independent, conditionally Bernoulli costs $b_j E_j$, where the posterior error probabilities $q_j=\Pr(E_j=1\mid\mathcal H_k)$ are observable. On each tail these probabilities are iid in the distribution of the observed fields, with the same law $Q_k$ at both ends by the fair hidden-bit symmetry. Given a fixed $V$ the two tails are independent. Specifically $Q_k$ is the law of the logistic $q=(1+e^{-D_k})^{-1}$ from (2) of the parent under the fair prior, unchanged by $q\mapsto1-q$. The finitely many exceptional coefficient signs do not affect the results.

**Theorem.** For almost every observation the conditional law of $c$ has a compactly supported smooth density in Gevrey class 2 (derivatives bounded by $C A^n(n!)^2$). It is not in **any local Gevrey class $s<2$ at either outer endpoint**. Its support is the same finite union of compact intervals for every such observation at a given block phase $V$. At both endpoints one has the precise quenched cost
\[
 \lim_{\epsilon\downarrow0}\epsilon\log\Pr\bigl(|c-e_\pm|\le\epsilon\mid\mathcal H_k\bigr)
   =-\kappa_k^2/4,\qquad
 \kappa_k=2\int_0^\infty \mathbb E_{Q_k}\big[-\log(1-q+q e^{-B/u^2})\big]\,du .
 \tag{1}
\]
The constant is deterministic, finite and strictly positive. In the successive limit of many but finitely many calibrated probes,
\[
                    \lim_{k\to\infty}\frac{\kappa_k^2}{4k}=B=\frac1{9\pi}.
 \tag{2}
\]
The limits here are first in the actual cold law, then to the edge, then in row number, not a simultaneous limit in dimension, precision and probes.

## Compact support and the upper regularity bound

Each finite sign cylinder has positive probability once the observations are fixed. The signed-series map on the product of bit spaces is continuous since $\sum_j|a_j|<\infty$. Its conditional support is therefore its full image, independent of the realized probabilities. On either one-sided tail sequential absolute coefficients $u_n$ satisfy $u_n\le\sum_{l>n}u_l$ for all large $n$, since $u_n\asymp n^{-2}$ and the tail is of order $1/n$. At each choice of sign the two possible remaining closed intervals now overlap and cover the preceding interval; choosing recursively and letting the residual tails shrink to zero shows the whole tail support is an interval. Their Minkowski sum, translated by the finitely many possible initial signs and the known constant, is a finite union of compact intervals with the claimed outer endpoints.

Let $F$ be the conditional characteristic function of the tag. Independence and $|1-q+q e^{itb}|^2=1-4q(1-q)\sin^2(tb/2)$ give
\[
 |F(t)|\le \exp[-2\sum_j q_j(1-q_j)\sin^2(t b_j/2)] .
\]
For large $|t|$ choose positive indices $j$ in $[c_1\sqrt{|t|},c_2\sqrt{|t|}]$, with $c_1<c_2$ such that $B/[c_1,c_2]^2$ lies strictly inside $(\pi/2,\pi)$. Throughout that window the sine squared has an absolute positive lower bound. The strong law, applied to differences of ordinary prefix sums, ensures the $q_j(1-q_j)$ there have positive limiting average $\mathbb E q(1-q)$ simultaneously for all real $|t|\to\infty$. Thus $|F(t)|\le C\exp(-c\sqrt{|t|})$. Fourier inversion and $\int_0^\infty t^n e^{-c\sqrt{t}}dt=2(2n+1)!/c^{2n+2}$ give the stated Gevrey-2 bound. The (allowed) constants may depend on $k$ and the realization.

## The quenched edge Laplace sum

In a fixed observed environment, $L(t)=\mathbb E(e^{-tX}\mid\mathcal H_k)$ obeys
\[
       -\log L(t)=\sum_j h(q_j,t b_j),\qquad h(q,s)=-\log(1-q+q e^{-s}).
\]
We claim $-\log L(t)/\sqrt t\to\kappa_k$ almost surely. Put $T=\sqrt t$. On $\delta T\le|j|\le K T$, the second argument tends uniformly to $B/(|j|/T)^2$. The function $h$ is 1-Lipschitz in $s\ge0$, bounded there by $s$ and by $-\log(1-q)$. Subdivide $[\delta,K]$ into rational subintervals; differences of prefix strong laws for the iid variables $h(q_j,s)$ for a countable dense set of $s$, and the Lipschitz bound, give the Riemann integral in (1) on this compact range. The omitted $|j|<\delta T$ portion is bounded after normalization by $2\delta\mathbb E[-\log(1-q)]+o(1)$: this logarithm is at most $\log2+|D_k|$ and is integrable. The $|j|>KT$ portion is at most $C/K$ by $h\le tb_j$. The same bounds give convergence of the defining integral. Let $\delta\downarrow0$, $K\to\infty$ to finish. This step averages the quenched **logarithms**, not the likelihoods themselves; replacing $\mathbb E h$ by $-\log\mathbb E e^{-sE}$ can change the constant.

For clarity we prove the needed elementary case of de Bruijn's classical exponential Tauberian relation (for context, J. Voss, [Upper and Lower Bounds in Exponential Tauberian Theorems](https://arxiv.org/abs/0908.0642)); the conditional constant, transfer-field model and regularity conclusions here do not follow from the Tauberian relation alone. Write $a=\kappa_k/2$. The inequality $\Pr(X\le\epsilon)\le e^{t\epsilon}L(t)$, with $t=(a/\epsilon)^2$, gives the required upper limit $-a^2$. For the reverse, let $dP_t=e^{-tX}dP/L(t)$. For any $0<\delta<1$, compare $L((1-h)t)$ and $L((1+h)t)$ with $L(t)$ at sufficiently small fixed $h>0$. The exponential upper bounds for the tilted upper and lower tails at $(1\pm\delta)a/\sqrt t$ have respective logarithms divided by $\sqrt t$ bounded above by
\[
  \kappa_k(1-\sqrt{1-h})-h(1+\delta)a,
  \qquad \kappa_k(1-\sqrt{1+h})+h(1-\delta)a.
\]
Both are negative for sufficiently small $h$. Thus the intervening interval has tilted probability tending to one. Taking $\epsilon=(1+\delta)a/\sqrt t$ and undoing the tilt there gives $\liminf\epsilon\log\Pr(X\le\epsilon)\ge-(1+\delta)^2 a^2$. Let $\delta\downarrow0$. This proof works in each good observed environment, at either endpoint.

Suppose the smooth compactly supported density were Gevrey $1<s<2$ on a neighborhood of one outer edge. All its derivatives vanish at that edge by smoothness and zero density outside. Taylor's estimate from the edge gives $|f_c(e_\pm\mp u)|\le C(Au)^n(n!)^{s-1}$. Choosing $n$ comparable to $(2Au)^{-1/(s-1)}$ implies an inward mass at most $C'\epsilon\exp(-c'\epsilon^{-1/(s-1)})$; this contradicts (1). The analytic class $s=1$ (and any stronger class) is excluded as well. This is a fixed finite-$k$ smoothness obstruction, independently of any numerical inverse algorithm.

## As the number of fields increases

Integration by parts in (1), substituting $s=B/u^2$, gives
\[
 \kappa_k=2\sqrt B\int_0^\infty s^{-1/2}\,\mathbb E\big[(1+e^{s-D_k})^{-1}\big] ds.
\]
Indeed $\partial_s h=(1+e^{s-D_k})^{-1}$; the integration boundary terms vanish by the two envelope bounds above. Conditional on the underlying $+$ bit, $D_k/k\to1$; conditional on $-$, it tends to $-1$. The positive-bit per-row mean is $\psi(2)-\psi(1)=1$ by differentiating the gamma recurrence, and the log-Gamma variances are finite. In particular $\sup_k\mathbb E(D_k/k)^2<\infty$. Substitute $s=kr$. For $r>0$, $r\ne1$, the mean logistic tends to $\tfrac12\mathbf1_{r<1}$. On $r>1$ it is bounded by $\Pr(D_k/k>r/2)+e^{-kr/2}\le C/r^2+e^{-r/2}$, an integrable majorant after multiplication by $r^{-1/2}$; near zero simply use one. The resulting integral is $\frac12\int_0^1r^{-1/2}dr=1$, proving (2).

**One-field constant in closed form.** For $k=1$ the posterior $q$ is $G_x/(G_x+G_y)$, whose prior mixture of Beta$(2,1)$ and Beta$(1,2)$ is exactly uniform on $(0,1)$. Integration gives $\mathbb E h(q,s)=1-s/(e^s-1)$. Consequently
\[
       \kappa_1=-\sqrt{\pi B}\,\zeta(1/2)=-\zeta(1/2)/3,
       \qquad \kappa_1^2/4=\zeta(1/2)^2/36 .
\]
For the last integral, the standard Mellin identity $\Gamma(w)\zeta(w)=\int_0^\infty t^{w-1}/(e^t-1)dt$ initially follows by summing $e^{-nt}$ for $\Re w>1$. Split at one, subtract $1/t$ in the first part, and retain the elementary continuation $1/(w-1)$. On $0<\Re w<1$ that term equals the negative integral of $t^{w-2}$ from one to infinity. Taking $w=1/2$ now evaluates $\int_0^\infty[1-t/(e^t-1)]t^{-3/2}dt=-\sqrt\pi\,\zeta(1/2)$. This is an edge constant of the calibrated **single-field** observation in this nonnative cold example; no calibration of a single opening from its interior zeros is implied.

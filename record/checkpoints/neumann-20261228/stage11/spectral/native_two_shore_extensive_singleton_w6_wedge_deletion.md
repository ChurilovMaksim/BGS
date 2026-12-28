# Extensive singly-unmatched time on both shores of the literal W6 residual

Work on the original $N=41^n$, zero characteristic, $\tau=10^{-80}$, with the exact W6 primitive Fredholm ratio and the finite triangular direct/both-numerator-reflected representation of TRACE1210. This theorem concerns the full signed imbalance classes of that representation, not a phase-averaged model. Put $\lambda=3+2\sqrt2$. Fix $B>1$ and $0<\epsilon<2$, and define
\[
  D_N=\left\lfloor(2-\epsilon)\frac{\log N}{\log\lambda}\right\rfloor,\qquad
  W_N=M_{B,\epsilon}\,\frac{N\log\log N}{\log N}.                       \tag{1}
\]
Increasing the fixed constant $M_{B,\epsilon}$ below is permitted. For each represented primitive multiplicity difference $\Delta_\gamma=k_\gamma-\ell_\gamma$, observe its complete **period and signed excess histogram**
$H_{j,d}=\#\{\gamma:\ d_\gamma=d,\ \Delta_\gamma=j\}$ for $j\ne0$. Do not observe individual labels at a given period. Common repetitions are unrestricted and unobserved. The physical center requires balance
\[
 M(H)=\sum_{j>0,d}jd H_{j,d}=\sum_{j<0,d}|j|d H_{j,d}.
\]
Define the singly-unmatched **long** loads on each shore, separately:
\[
 h_+(H)=\sum_{d>D_N}d H_{1,d},\qquad h_-(H)=\sum_{d>D_N}d H_{-1,d}.
\]
For nonzero balanced $H$ let $Z_H$ be its exact complete signed ratio germ (including all common repetitions), and write $E_H=Z_H/R=\sum e_H(p,r,s)x^p T^rT'^s$ with the usual universal $R=(1-xT)(1-xT')/((1-x)(1-xTT'))$. Summing these over $H$ is the actual renormalized unmatched error in TRACE1212. Let $K_H(m)$ be its physical triangular mixed-derivative response, i.e. the response of $R E_H$.

**Theorem.** Uniformly in large $N$,
\[
 \sum_{\substack{H\ne0,\ p\le BN,\ r,s\\
             p-\min(h_+,h_-)\ge W_N}} |e_H(p,r,s)|
                            \ \le\ \exp(-c_{B,\epsilon}W_N).            \tag{2}
\]
This is total variation after summing the true primitive identities within *each* fully signed period/excess histogram, not one cancellation across histograms.

* At every $1\le m\le BN$, the sum of $|K_H(m)|$ over $M(H)-\min(h_+,h_-)\ge W_N$ is exponentially small, after decreasing $c$. Thus changes of multiplicity at least two and single changes at periods $d\le D_N$ together can occupy only $o(N)$ imbalance time **on each shore** of any surviving macroscopic histogram. This is an assertion about the actual additive signed selection; it does not limit the physical time in common matched repetitions.
* At every $N<m\le BN$ one also has
\[
 \sum_{\substack{H\ne0\\ \min(h_+,h_-)\le\min(m-N,N/2)-W_N}}
                      |K_H(m)|\le \exp(-c_{B,\epsilon}W_N).           \tag{3}
\]
On the **entire** canonical window both shores must therefore contain at least $N/4-W_N$ clock length in long, singly-unmatched primitives; total at least $N/2-2W_N$. Arbitrary bounded joint tests of the reported histogram, including opposite-shore loads, may be inserted in (2)–(3). No choice of primitive identities within a fixed $(j,d)$ cell is permitted. After these complete classes are removed, the unchanged physical statistic is $8/3$ plus the remaining signed high-load triangular contribution and $O(1/N)$. Its value is not determined here.

Earlier TRACE1213/1214/1217 admit short logarithmic imbalance budgets; TRACE1215 removes same-orientation high multiplicities on long periods. Neither cutoff restricts both surviving signed-singleton loads to within $o(N)$ of their renormalized degree, nor does the small-$p$ identity TRACE1212 itself restrict the geometry of the imbalances contributing at high $p$. Our estimate acts on those macroscopic shells and keeps all common repetitions in the physical germ. It uses exact zero modulus pressure TRACE1249, not the earlier $O(N^{-2})$ heavy approximation.

## 1. Independent degree variables and the finite signed histogram

Keep the positive and negative original clock variables $a,b$ independent, so on the center diagonal their equal degree is $p$ and $x=ab$. The positive cutoff polynomial is
\[
 P_{\gamma,k}(T^d)=[\xi^k]\frac{\det(I-T^d\xi T_\gamma)}{\det(I-\xi T_\gamma)},
 \quad P_{\gamma,0}=1,\quad P_{\gamma,k>0}(1)=0.
\]
The bar on a negative-side $P$ only conjugates its coefficients. Mark each nonzero difference $j=k-\ell$ with one independent scalar $u_{j,d}$; the common case has marker 1. In addition attach $v_+^d$ when $j=1,d>D_N$, and $v_-^d$ when $j=-1,d>D_N$. Thus one local factor is exactly the sum over $k,\ell\ge0$ of
\[
 a^{dk}b^{d\ell}P_{\gamma,k}(T^d)\overline P_{\gamma,\ell}(T'^d)
 \ u_{k-\ell,d}\ v_+^{d{\bf1}_{k-\ell=1,\ d>D_N}}
                    v_-^{d{\bf1}_{k-\ell=-1,\ d>D_N}},               \tag{4}
\]
where $u_{0,d}=1$. We can set $u_{j,d}=0$ for $d>BN$ or $|j|d>2BN$ without changing any centered degree $p\le BN$; a difference exceeding these ranges would force one original orientation degree greater than $BN$. At $d>BN$ retain the entire ordinary matched factor $G_\gamma$, not just its constant. The remaining independent histogram variables are finite. The monomial $\prod u_{j,d}^{H_{j,d}}$ then singles out exactly that histogram, with degrees $h_\pm$ in $v_\pm$. Equal powers $a^p b^p$ enforce the *original* center; no assumption of independent phase averaging is made. This bivariate extraction permits different radii in $a,b$ without modifying the physical center.

Let $\mathcal B$ be the full marked product divided as a germ by $R(ab,T,T')$. It admits an analytic representative on the contours below. Indeed TRACE1221's matched factorization and TRACE1249's exact $P_h=0$ give $\prod_\gamma G_\gamma=R L_h$ with $L_h$ uniformly bounded on a fixed tridisk of radius $>1$. For large fixed $d_0$, every larger-period $G_\gamma=1+O(q_\gamma^2)$ is invertible there, on the slightly smaller domains needed below. Remove the finitely many $d<d_0$ factors by omission from the explicit unlogged small product in the construction of $L_h$, never by dividing at a possible small-factor zero. The result is a uniformly analytic bounded $L_h^{(0)}$ for the remaining matched product over $d\ge d_0$. Multiply this by the full finite small marked factors and by the normalized local factors (4) divided by $G_\gamma$ for $d_0\le d\le BN$. At small $d$, the same fixed Fredholm radius from TRACE1217 guarantees uniformly bounded local sums; no log is required. This gives the stated analytic representative without crossing a pole of $R$ numerically or otherwise.

For $H\ne0$ its balanced coefficient in $\mathcal B$ is precisely $e_H(p,r,s)$ with the indicated marker powers. Support obeys $p\ge M(H)\ge \max(h_+,h_-)$ and $p\ge\max(r,s)$. These hold first in the original ratio (each imbalance requires at least its orientation's excess), then after formal multiplication by $R^{-1}$, whose degree support has nonnegative $p\ge\max(r,s)$. Both one-source margins vanish *separately in every balanced nonzero histogram*: specializing either $T$ or $T'$ to 1 forces all positive-degree factors on that orientation to vanish; equal clock degrees force the opposite degree to be zero as well. $R=1$ on either margin. Thus each $p$-shell of $E_H$ has zero row and column sums exactly. Taking the selected physical triangular projection only after the actual histogram extraction is the ordinary TRACE1213 difference selection; it is not applying the marker to the original unreflected ratio after reflection.

## 2. Fixed-radius log bound with phase-sensitive grouping at each period

We prove both estimates obtained by interchanging the sides. In the first take
\[
 |a|\le e^\eta,\quad |b|,|T|,|T'|\le1,\quad |u_{j,d}|\le1,\qquad
 |v_+|\le e^{-\eta-\kappa_N},\quad |v_-|\le e^{-\kappa_N},\qquad
 \kappa_N=K_{\epsilon,B}\frac{\log\log N}{\log N}.                    \tag{5}
\]
Here $\eta>0$ is fixed, sufficiently small depending on $B,\epsilon$ and the already established radii; $K_{\epsilon,B}$ is a sufficiently large fixed constant. The other contour exchanges $a,b$ and $v_+,v_-$. In particular no undamped linear singleton series is claimed to converge on a radius $>1$. We will bound the sup of $\mathcal B$ on each by $\exp(CN/(\log N)^2)$.

Recall $\rho_\gamma=\Lambda_\gamma^{-1/2}\exp(Cd/N^2)$, $\Lambda_\gamma\ge5^d$, $\sum_{\gamma:d} d\Lambda_\gamma^{-1}\le C$ and primitive count $\le C\lambda^d/d$. The fixed small-argument Fredholm log bound in TRACE1217 gives, for $|T|,|T'|\le1$, $|P_{\gamma,k}|\le C(C_1\rho_\gamma)^k$. Thus $q_\gamma=C_2\rho_\gamma e^{\eta d}$ is uniformly small for $d\ge d_0$ on (5), and for $\eta$ sufficiently small
\[
          \sum_{d_0\le d\le BN}\sum_{\gamma:d}q_\gamma^3\le C_B.
\]
Indeed $\sum_{\gamma:d}\rho_\gamma^3\le C_B5^{-d/2}/d$. We may take the log of each large-period marked factor normalized by $G_\gamma$, uniformly in the independent $u$ phases, since it is $1+O(q_\gamma)$. Let $w_\pm$ include $u_{\pm1,d}$ and the corresponding $v_\pm^d$ when $d>D_N$, just $u_{\pm1,d}$ otherwise. To second order this log is
\[
 L_\gamma
 +a^{2d}u_{2,d}P_{\gamma,2}(T^d)+b^{2d}u_{-2,d}\overline P_{\gamma,2}(T'^d)
 -L_\gamma^2/2 +O(q_\gamma^3),\quad
 L_\gamma=w_+a^d(1-T^d)\beta_\gamma
            +w_-b^d(1-T'^d)\overline{\beta_\gamma},\qquad
 \beta_\gamma=\mathrm{Tr}T_\gamma .                                  \tag{6}
\]
The $(k,\ell)=(1,1)$ term is removed exactly to second order by division by $G_\gamma$. The analytic Taylor/Leibniz constants in $O(q_\gamma^3)$ are uniform even when any high marker is omitted as above.

For the linear term at $d\le D_N$, the sum of absolute amplitudes is at most $C_B\lambda^{d/2}/d$ by the stability and count bounds with Cauchy–Schwarz. Therefore its whole log cost on either contour is $O(N^{1-\nu})$ for some $\nu>0$: choose $\eta>0$ so $(2-\epsilon)(1/2+\eta/\log\lambda)<1$. At $d>D_N$, the factors $w_\pm$ are identical across primitive identities at that period. Sum $\beta_\gamma$ **before** taking absolute values. Uniformly $d\le BN$,
\[
                  \left|\sum_{\gamma:d}\beta_\gamma\right|
                         \le (N+C_B)/d.                                 \tag{7}
\]
In fact the exact W6 trace $\mathrm{Tr}U^d$ equals $d\sum_{\gamma:d}\beta_\gamma$ plus proper-period repeats. For $j|d,\ t=d/j\ge2$, $\sum_{\gamma:j}j|\mathrm{Tr}(T_\gamma^t)|\le C_B(.415)^{j(t-2)}$ since $\|T_\gamma\|_1\le C\rho_\gamma$ and $\|T_\gamma\|\le(.415)^j$; use $\|T\|_1^2\|T\|^{t-2}$. The case $t=2$ occurs only once, while $t\ge3$ has $d-2j\ge d/3$ and there are at most $d$ divisors. This proves (7) by physical unitarity, also for the conjugate branch. The $u_{\pm1,d}$ cannot resolve individual $\gamma$, which is precisely why (7) can be used. The remainder of the linear log is then bounded by $C_B N\sum_{d>D_N} e^{-\kappa_N d}/d=O(N/(\log N)^3)$ for sufficiently large $K_{\epsilon,B}$.

In the quadratic log the genuine signed sums of $\mathrm{Tr}(T_\gamma^2)$ and $\beta_\gamma^2$ at a period are essential; the exact polynomial is
\[
 P_{\gamma,2}(Y)=\tfrac12[(1-Y^2)\mathrm{Tr}(T_\gamma^2)+(1-Y)^2\beta_\gamma^2].
\]
The independently established W17 estimates of TRACE1217 §3 give for $C'_B\log N\le d\le BN$ an exponential $C_Be^{-c_1d}$ bound on *both* signed sums. These bounds apply after multiplying by separate $u_{\pm2,d}$ and by $w_\pm^2$, which are constant across primitives at this $d$. Choose $2\eta<c_1$. For $d<C'_B\log N$ the uniform absolute sums of both squares are at most $C_B/d$ by the same trace-norm stability. Their total log after all contour multipliers is at most $C_B N^{2\eta C'_B}(1+\log\log N)$; shrink $\eta$ so $2\eta C'_B<1/2$. The mixed term $\beta_\gamma\bar\beta_\gamma$ in $-L_\gamma^2/2$ does **not** enjoy square phase cancellation: up to $D_N$ use $C_B e^{2\eta d}/d$ (also shrink $\eta$ relative to $D_N/\log N$), and above $D_N$ use the actual dressed coefficient bound $C_B e^{-2\kappa_Nd}/d$. These estimates are symmetric under exchanging the contour sides. Along with summable cubic tails and the bounded analytic prefactors they prove
\[
                 \sup_{(5)}|\mathcal B|\le
                              \exp(C_{B,\epsilon}N/(\log N)^2).         \tag{8}
\]

## 3. Coefficient total variation and the actual unmatched wedges

Extract the whole histogram coefficient on the unit circles in the finite family $(u_{j,d})$: Cauchy's bound has no factor depending on the number of variables. Use other radii in (5) for its $a^pb^pT^rT'^s v_+^{h_+}v_-^{h_-}$ coefficient. This gives
\[
 |e_H(p,r,s)|\le
 \exp\!\left(CN/(\log N)^2-\eta(p-h_+)+\kappa_N(h_++h_-)\right).
\]
The swapped contour replaces $h_+$ in the large negative term by $h_-$. Both $h_\pm\le p\le BN$. The number of possible histograms with $\sum_{j\ne0,d}|j|d H_{j,d}\le 2BN$ is at most $\exp(C_B N^{2/3})$: evaluate the positive generating function $\prod_{j,d\ge1}(1-e^{-tjd})^{-2}$ at $t=N^{-1/3}$ and pay $e^{2BNt}$. The logarithm of the product is $O(t^{-1}(1+\log(1/t)))$, by $\sum_{j,d\ge1}e^{-sjd}=\sum_{j\ge1}(e^{sj}-1)^{-1}=O(s^{-1}(1+|\log s|))$ for $s\le1$ and exponential decay above 1, then the log expansion in multiples of $t$. There are only $O_B(N^3)$ clock/numerator triples. Taking $M_{B,\epsilon}>4BK_{\epsilon,B}/\eta$ with slack absorbs the $\kappa_N$ penalty, histogram entropy, and polynomial costs. This proves (2).

The exact monomial response for $R$ in TRACE1210 §6 is at most $O_B(N^2)$ on $p\le m\le BN$, and zero for $p>m$. Since $p\ge M(H)$, (2) proves the first physical deletion. For the second, for each nonzero balanced histogram use its own exact row and column sums in the TRACE1212 shell cancellation. For $m>N$ the signed shell multiplier is
\[
 (r+s-N)_+ -(N+p-r-s-m)_+
 +rs\big({\bf1}_{r+s=N}+{\bf1}_{p=m,\ r+s<N}\big).
\]
If nonzero then either $p>m-N$, or $r+s\ge N$ (therefore $p\ge N/2$), or $p=m$. Thus all contributing shells have $p\ge\min(m-N,N/2)$. Apply (2), allowing the polynomial response price, to prove (3). In particular all these macroscopic wedge deletions hold for complete actual signed selections independently of cancellations between different histograms. They do not assert absolute smallness before summing the exponentially many primitive identities at a fixed period.

**Residual boundary.** After removing (2), genuinely macroscopic surviving degrees have $p=h_++o(N)=h_-+o(N)$ and these are long, single excesses. The common matched $R$ was handled exactly and may still carry other clock time. At $p\simeq h_\pm$ neither of the fixed-contour gains $e^{-\eta(p-h_\pm)}$ is effective. In particular (7) is a unitary $N/d$ bound and is not the CUE-sized phase-interference estimate on those remaining extensive singletons. No value for the surviving signed pin or for its local spectral law is inferred.

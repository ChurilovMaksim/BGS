# The whole matched positive determinant-ratio hierarchy has a lognormal obstruction: forced negative unmatched compensation for every radial pair

**Literal scope.** Work with the original fixed-strength $\tau=10^{-80}$ zero-character quantum map in its odd native dimensions (in particular the prescribed $41^n$ tower), exact physical W6 monodromies, and the original common uniform origin $X$. All positive probes use the same pair of radii $b>a>0$ from the independently audited fixed-pair interior determinant-ratio criterion. Write $D_N(z)=\det(I-zU_N)$, $e(x)=e^{2\pi ix}$, and
\[
 Z_N(s)=e^{-2a}\left|\frac{D_N(e^{-(b-a)/N}e(-X+s/N))}{D_N(e^{-(b+a)/N}e(-X+s/N))}\right|^2\in(0,1] .     \tag{1}
\]
All moments here are ordinary real bounded positive expectations, without additional marks or averaged primitive phases in the physical observable. For any finite fixed real shifts $s_1,\ldots,s_l$ and positive integer multiplicities $k_1,\ldots,k_l$, put $K=\sum_jk_j$, and
\[
 T_N(k,s)=\mathbb E_X\prod_{j=1}^l Z_N(s_j)^{k_j} .                         \tag{2}
\]
We give an exact complete matched contribution and a rigorous signed bound on the **whole remaining primitive interference** for this full hierarchy. The decomposition is the concrete literal W6 coefficientwise identical-primitive multiplicity projection, not a physical independence assumption or a particular Riemann–Siegel representation.

**Theorem.** The exact native W6 expansion of (2) admits a canonical positive same-primitive matched term $M_N(k,s)$ and an aggregated signed remainder $J_N(k,s)=T_N(k,s)-M_N(k,s)$. The complete remainder here sums the signed interferences **after each true total-degree coefficient has been formed**, not their termwise absolute sum (see §1). There is an exact uniform asymptotic for every fixed set of shifts and multiplicities:
\[
 \begin{split}
 G(k,s)&=\int_0^\infty\frac{(e^{-(b+a)t}-e^{-(b-a)t})^2}{t}\left|\sum_{j=1}^l k_j e(s_jt)\right|^2dt>0,\\
 M_N(k,s)&=\exp[-2aK+G(k,s)]\big(1+O_{a,b,k,s}(1/N)\big).                  \tag{3}
 \end{split}
\]
Equivalently the limiting matched value is the finite rational product $e^{-2aK}\prod_{i,j}R_{ij}^{k_i k_j}$ with
\[
          R_{ij}=\frac{(b-\pi i(s_i-s_j))^2}
                 {(b+a-\pi i(s_i-s_j))(b-a-\pi i(s_i-s_j))}.              \tag{4}
\]
Products over both ordered indices exclude any ambiguity of complex branches, and (3) is the corresponding real positive expression. Meanwhile the entire true observable satisfies the exact finite bounds
\[
                     e^{-2aK}\le T_N(k,s)\le1 .                             \tag{5}
\]
Thus in any fixed observation geometry the matched hierarchy violates the true maximum-modulus bound at sufficiently large **fixed** common multiples of the multiplicities. More precisely, for a positive integer $q$, let $k^{(q)}=(qk_1,\ldots,qk_l)$. Taking $N\to\infty$ at this fixed order gives
\[
 \limsup_N J_N(k^{(q)},s)\le1-e^{-2aqK+q^2G(k,s)},\qquad
 \liminf_N J_N(k^{(q)},s)\ge e^{-2aqK}-e^{-2aqK+q^2G(k,s)} .              \tag{6}
\]
For any $q>2aK/G(k,s)$ the entire unmatched real contribution is eventually **strictly negative** and bounded away from zero (not merely nonzero variation or a finite exceptional clock). In the iterated limit,
\[
 \limsup_N\left|1+\frac{J_N(k^{(q)},s)}{M_N(k^{(q)},s)}\right|
           \le e^{2aqK-q^2G(k,s)}\longrightarrow0\quad(q\to\infty).        \tag{7}
\]
The order $q$ is fixed for the $N$ limit; there is no growing-order W6 accuracy claimed. This is a genuine literal negative compensation result for arbitrary fixed two-radii positive tests. It eliminates a matched-only attempt at the complete weak BGS criterion at **every** fixed radius pair, even when individual first moments do not exhibit the obstruction. For a single repeated shift with $l=1,k_1=1,q\ge1$ it is completely explicit:
\[
                  G(1,s_1)=\log\frac{b^2}{b^2-a^2},\qquad
    M_N(q,s_1)\longrightarrow e^{-2aq}\left(\frac{b^2}{b^2-a^2}\right)^{q^2}.    \tag{8}
\]
In fact the complete limiting matched moment family (3) is the moment family of a positive lognormal field with deterministic logarithmic mean $-2a$ and nonzero Gaussian covariance; the actual field has every value at most one. This structural incompatibility is not a new randomization of the physical map. We have not calculated the true moment (2), its limiting unmatched value in the window required by the Sine₂ law, or $J_2\to-4/3$. The theorem instead gives a direct unavoidable coherent complement in the exact positive full-law test, with no BGS premise. No novelty is claimed for ordinary lognormal moment formulas or the classical identical-orbit principle.

## 1. Complete native coefficientwise matching and definition of the signed remainder

Use the exact original odd-sector W6 primitive Fredholm product and its verified repetition law TRACE-1208 §§1–2:
\[
 D_N(z)=\prod_{\gamma\ \mathrm{primitive}}\det(I-z^{d_\gamma}T_{\gamma,N})      \tag{9}
\]
as an analytic germ near zero; here $T_{\gamma,N}$ is the actual full transverse trace-class monodromy including the genuine winding and metaplectic phases. Its bounds, in the notation of TRACE-1208, are
\[
 \|T_{\gamma,N}\|_1\le C\rho_\gamma,\quad
 |\operatorname{Tr}T_{\gamma,N}^n|\le C\rho_\gamma^n,\quad
 \rho_\gamma=\Lambda_\gamma^{-1/2}e^{Cd_\gamma/N^2},\quad\Lambda_\gamma\ge5^{d_\gamma},\quad
 \|T_{\gamma,N}\|\le .415^{d_\gamma}.                                    \tag{10}
\]
Use a possibly enlarged constant $C$ only in the prefactor and the fixed per-step exponent, not as $C^n$ in the power estimate. The full W6 repeat deletion and diagonal ramp in that source §2 give, uniformly in $d,N$ large,
\[
 \sum_{\gamma:d_\gamma=d}|\operatorname{Tr}T_{\gamma,N}|^2
  =\frac1d+O(\vartheta^d/d+N^{-2}e^{Cd/N^2}+N^{-1}d b_0^d),\quad
 \vartheta,b_0<1,
 \qquad \sum_{\gamma:d_\gamma=d}d\Lambda_\gamma^{-1}\le C.                  \tag{11}
\]
Only these already reviewed literal quantitative inputs are used. In particular (9) is not presumed absolutely convergent at a near-unit physical argument, and we do not make a new stationary-phase assertion at all clocks.

For fixed shifts put $A_j=e^{-(b+a)/N}e(s_j/N)$, $C_j=e^{-(b-a)/N}e(s_j/N)$, and define the analytic function of one center variable
\[
 F_N(z)=\prod_j\left[\frac{D_N(C_j z)}{D_N(A_j z)}\right]^{k_j}=\sum_{h\ge0}f_{N,h} z^h .           \tag{12}
\]
All its poles are outside the unit circle, so its Taylor coefficients have absolutely summable squared moduli, and by Parseval $T_N=e^{-2aK}\sum_h|f_{N,h}|^2$. The factor $z=e(-X)$ represents the **one** common origin, retained in every shifted numerator and denominator. For each primitive of period $d$, introduce the formal marker $\xi$ multiplying its entire monodromy, and
\[
 F_{\gamma,N}(\xi)=\prod_j\left[\frac{\det(I-C_j^d\xi T_{\gamma,N})}
 {\det(I-A_j^d\xi T_{\gamma,N})}\right]^{k_j}
       =\sum_{n\ge0} f_{\gamma,n}\xi^n .                                  \tag{13}
\]
The marker is only a coefficient bookkeeping device. Equation (9), applied to the analytic germ (12), identifies each coefficient $f_{N,h}$ as the **finite** sum $\sum_{\mathbf n:\sum_\gamma d_\gamma n_\gamma=h}\prod_\gamma f_{\gamma,n_\gamma}$. At fixed $h$ only finitely many primitive periods and repetitions occur. The identical-primitive matched term selects exactly equality of the two vectors $\mathbf n$ in the squared modulus of this coefficient, not equality merely of total clock. It is the nonnegative series
\[
 M_N=e^{-2aK}\sum_{h\ge0}\sum_{\mathbf n:\sum d_\gamma n_\gamma=h}
               \prod_\gamma|f_{\gamma,n_\gamma}|^2
     =e^{-2aK}\prod_\gamma\left[\sum_{n\ge0}|f_{\gamma,n}|^2\right].          \tag{14}
\]
The series-product identity uses monotone convergence because all entries are nonnegative; its convergence follows in §2. This also fixes the complete signed remainder without any questionable rearrangement: for each $h$, subtract its exact matched diagonal from the true coefficient square, retaining **all** other ordered pairs at that total degree. After summing within each total degree, the signed series is absolutely convergent in $h$, since the absolute value of each subtotal difference is bounded by the sum of its two nonnegative terms and those series converge. Thus $J_N=T_N-M_N$ is exactly the entire unmatched primitive contribution, in this grouped sense. Individual off-diagonal terms across degrees need not be absolutely summable and are not rearranged. The full determinant in (12) is the physical one, not a Gaussian amplitude or corrected approximation.

## 2. All-source extension of the native matched Cauchy bound

Write $w_d=\sum_j k_j(A_j^d-C_j^d)$ and $v_d=\sum_j k_j|A_j^d-C_j^d|$. Let $c=b-a>0$ and choose constants throughout depending on the fixed multiplicities and radii. Then
\[
 |w_d|\le v_d\le C(d/N)e^{-cd/N} .                                        \tag{15}
\]
Indeed each difference is bounded by the elementary power-difference telescoping, using $|A_j|,|C_j|\le e^{-c/N}$ and $|A_j-C_j|\le C/N$. The possible single extra factor $e^{c/N}$ is harmless. By (13) and the normalized logarithm of each local Fredholm factor, $f_{\gamma,0}=1$, $f_{\gamma,1}=w_d\operatorname{Tr}T_{\gamma,N}$. For the higher marker coefficients the same uniform Cauchy argument as TRACE-1208 applies to the **sum** of the finitely many log ratios, not their product magnitude separately: choose a fixed small radius $R_*/\rho_\gamma$ for $\xi$ such that $|\xi|\|T_{\gamma,N}\|\le1/2$ there. Using (10) and $|X^n-Y^n|\le n|X-Y|$ for $|X|,|Y|\le1$, we obtain $|\log F_{\gamma,N}|\le C v_d$, and hence $|F_{\gamma,N}-1|\le C'v_d$ there, since $v_d$ is bounded independently of $d,N$. Cauchy's bound gives
\[
               |f_{\gamma,n}|\le C v_d (\rho_\gamma/R_*)^n,\quad n\ge1.
\]
For $d$ sufficiently large and $N$ large, $\rho_\gamma/R_*\le1/2$. For the finitely many bounded $d$, use the fixed marker circle $|\xi|=1.5$ and $\|T\|\le .415^d$ from (10); its coefficient tail has the same required bound with an enlarged constant, because $\rho_\gamma$ is bounded below for these finite periods by a uniform upper multiplier bound on the fixed map. Therefore the exact local product factor in (14) is
\[
 \sum_{n\ge0}|f_{\gamma,n}|^2
      =1+|w_d|^2|\operatorname{Tr}T_{\gamma,N}|^2+O(v_d^2\rho_\gamma^4).      \tag{16}
\]
Using (11),(15), the sum of the leading terms in (16) converges absolutely for each sufficiently large $N$. The sum of the errors is $O(N^{-2})$ by the extra factor $\Lambda_\gamma^{-1}$ and $\sum_{\gamma:d}d\Lambda_\gamma^{-1}\le C$. Each local factor's increment is uniformly $O(N^{-2})$ since $\rho_\gamma$ decays exponentially with $d$ at large $N$; the total log-expansion error also sums to $O(N^{-2})$ (its sum of squares is bounded by $C\sum v_d^4\rho_\gamma^4$). This justifies (14) and
\[
 \log M_N=-2aK+\sum_{d\ge1}|w_d|^2\sum_{\gamma:d}|\operatorname{Tr}T_{\gamma,N}|^2+O(N^{-2}).
\]
Now insert (11). The exponentially decaying errors cost $O(N^{-2})$, and the $N^{-2}e^{Cd/N^2}$ error costs at most $C N^{-4}\sum_d d^2 e^{-cd/N}=O(N^{-1})$. Thus
\[
                  \log M_N=-2aK+\sum_{d\ge1}|w_d|^2/d+O(N^{-1}).           \tag{17}
\]
Expanding the latter sum gives exactly $\sum_{i,j} k_i k_j \log R(A_i,\overline A_j,C_i,\overline C_j)$ with the normalized analytic branches obtained from the convergent $-\log(1-z)$ series as in TRACE-1208. The limit of these rational factors is (4), each complex denominator having strictly positive real distance in unfolded variables; the finite factor error is $O(N^{-1})$ for each fixed shift pair. Alternatively $w_d=(e^{-(b+a)d/N}-e^{-(b-a)d/N})\sum_j k_j e(s_j d/N)$, and ordinary Riemann sums in (17) yield exactly $G(k,s)$. Its integrand behaves as $O(t)$ at zero and decays exponentially at infinity. It is strictly positive on a nonempty interval near zero because $a>0$, $K>0$ and $\sum k_j e(s_jt)\to K$. These arguments prove (3)–(4) with the stated error and no cardinality loss for a fixed finite list.

For context the all-degree Gaussian matched interpretation follows without an independence claim: the even positive covariance
\[
 C(s-s')=2\int_0^\infty (e^{-(b+a)t}-e^{-(b-a)t})^2\cos(2\pi(s-s')t)\frac{dt}{t}
\]
is positive definite by its integral of squared Fourier sums. At any finite list let $G_j$ be a centered real Gaussian vector of this covariance (possibly degenerate). Its positive field $e^{-2a+G_j}$ has exactly the moments $e^{-2aK+G(k,s)}$ by the elementary Gaussian exponential identity. This is a representation of the **matched limiting moment numbers** only; it is not the physical law. In particular the Gaussian variance at each single site is strictly positive so that field is not bounded above by one. The proof of (6) does not assume that any distributional convergence to this auxiliary field holds.

## 3. Native positivity produces the full unmatched sign without any Sine assumption

The exact radius-pair periodization of the independently audited positive criterion source `groth-next/reflection/native_single_pair_interior_positive_determinant_ratio_weak_criterion.md` (SHA-256 `847f9c46e4b09a70a8cb385bf2893a7265e89f3f505edf59d00fd611232d50d6`, analytic audit `cc857ca66436cbad426db3378cb0ed49439cde3cf64274db6e5bf51818654d6a`) shows $Z_N(s)=e^{-Q_N(s)}$ with $Q_N(s)\ge0$ and exact $\mathbb E_X Q_N(s)=2a$. The latter uses unit intensity and the Cauchy-mixture integral $\int q_{a,b}=2a$. Hence
\[
 T_N(k,s)=\mathbb E_X\exp(-\textstyle\sum_j k_j Q_N(s_j))\ge e^{-2aK}
\]
by Jensen, and the upper bound one is pointwise. This proves (5) for any fixed shifts and multiplicities, without UI or alleged statistical independence. Since $G(qk,s)=q^2G(k,s)$, (3),(5) give (6); division by the positive $M_N$ gives (7) by the exact $0<T_N\le1$. For the single-shift case (8) follows directly from (4) at $i=j$, or by integrating the difference of three exponentials in (3). All omitted signed terms are necessarily responsible for the complete negative change when the matched value exceeds one. A proof scheme based solely on deleting these terms can therefore never establish convergence of the positive full-law test at any radius pair. This conclusion holds unconditionally for the original physical operator in the domain of the primitive inputs, not merely for an abstract altered spectrum or a generic nonnative model.

The true values of the bounded moments below the cap are still uncomputed. The forced sign is for high common multiplicities of full positive determinant-ratio tests and must not be identified with the signed $J_2$ in the Heisenberg tent. The target $J_2=-4/3$ and full weak Sine₂ remain open. Finite controls and Lean below check the finite geometric/ratio/positive-moment bookkeeping; the all-period exact native transfer rests on the separately reviewed W6 sources.

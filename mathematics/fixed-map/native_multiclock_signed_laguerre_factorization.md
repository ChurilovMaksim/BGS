# Entire logarithmic blocks of genuine Heisenberg clocks: joint signed Laguerre layers with exponential suppression of cross-clock shared orbits

Keep the actual native U_N, odd N, fixed physical coupling, genuine full W6 root amplitudes at all N<m<2N, as in 1543a088 and a7468416. Put P=P_F(-φ/2)>0, and let ℓ=floor(log N/(2P)) as in the actual TRACE632 short-clock bound C4. Let m_1,...,m_k be any distinct clocks in one interval of at most ℓ consecutive integers inside (N,2N). For each geometric orbit γ of least period d_γ, assign
\[
 z_{i\gamma}=d_\gamma\beta_{N,m_i,\gamma}\mathbf1_{d_\gamma\mid m_i},
 \quad S_i=\sum_\gamma z_{i\gamma},\quad A_i=\sum_\gamma|z_{i\gamma}|^2,
 \quad x_i=|S_i|^2/A_i .
\]
Here the finite orbit set is the union over these actual clock period groups; if an orbit is absent its entry is zero. Common phases in S_i cancel in balanced tuples. We use the literal A_i=m_i(1+O(e^{-cN})), max|z_{iγ}|≤C N5^{-N/2}. The choices on different clocks are just ordered factors in the same actual deterministic trace product; no independent phases or extra physical randomness.

Take any integers r_i≥1 and R=Σ r_i, with
\[
                  k\log(2+R)=o(N).                                    \tag{1}
\]
For each clock i, form r_i positive and r_i negative factors. Let a_{iγ},b_{iγ} be their true geometric-orbit multiplicities. Define the same-clock matched count j_i=Σ_γ min(a_{iγ},b_{iγ}) and the **additional cross-clock shared count**
\[
 h=\sum_\gamma\left[\min\left(\sum_i a_{i\gamma},\sum_i b_{i\gamma}\right)
                        -\sum_i\min(a_{i\gamma},b_{i\gamma})\right]\ge0 .
\]
This is a non-witness count: cancellation of same-clock shared copies first leaves exactly h additionally matchable across distinct clocks. Let C_{\mathbf j,h} be the complete signed subtotal of the actual ordered tuples with these counts. It is real by global shore exchange. Put q_i=r_i-j_i, and W=∏_i[r_i! A_i^{r_i} binom(r_i,j_i)].

**Theorem.** A constant c_0>0 exists independent of the choices such that, for every j_i and h and all sufficiently large N along (1),
\[
 \left|\frac{C_{\mathbf j,h}}{W}
  -\mathbf1_{h=0}\prod_{i=1}^k(-1)^{q_i}L_{q_i}(x_i)\right|
                    \le e^{-c_0N}.                                    \tag{2}
\]
Here L_q is the ordinary Laguerre polynomial. Thus even when k is an entire logarithmic block and orders grow faster than every power, subject to (1), the true signed strata with extra cross-clock geometric matching are exponentially small at the product natural Wick/binomial scale; the remaining joint signed multiplicity polynomial has the tensor Laguerre coefficient normal form (2). The bound is **absolute** even at zeros of the product. It does not imply statistical independence or prescribe values of the actual x_i.

## 1. Two actual bounds from the physical clock geometry

Since distinct m_i,m_l in (N,2N) do not divide one another, d|gcd(m_i,m_l)≤min(m_i,m_l)/2. On their common orbit set,
\[
 |A_{i l}|=\left|\sum_\gamma z_{i\gamma}\bar z_{l\gamma}\right|
 \le C N\lambda^{\min(m_i,m_l)/2}5^{-(m_i+m_l)/2}
 \le C N e^{-c_1 N},\qquad c_1=\log5-\tfrac12\log\lambda>1/2,       \tag{3}
\]
using the actual toral determinant count and d² summed over orbits = d summed over roots. This includes every proper repeat. No phase cancellation is even needed in (3).

For the second bound use TRACE632 C4, exactly as the independent signed entropy proof ec732b53: normalized HS Gram of any ≤ℓ consecutive actual powers of U_N has diagonal one, off-diagonal O(N^-1/2). Thus Bessel against the normalized identity gives
\[
 \sum_{i=1}^k \frac{|S_i|^2}{N^2}\le1+O(\ell/\sqrt N),
 \qquad \sum_i x_i\le(1+o(1))N.                                      \tag{4}
\]
The latter uses m_i>N and uniform A_i/m_i→1 exponentially. Uniformity over arbitrary subsets and starting positions follows by taking a principal Gram submatrix; no stochastic clock sampling. Bound (4) is the key that allows every clock in a full short block rather than taking independent worst-case cap at each clock.

## 2. Exact generating function with all shared multiplicities

For the complex coordinate pairs (u_i,v_i), markers t_i and s, put
\[
 f_\gamma=\sum_{\mathbf a,\mathbf b\ge0}
   \prod_i\frac{(z_{i\gamma}u_i)^{a_i}(\bar z_{i\gamma}v_i)^{b_i}}{a_i!b_i!}
   \prod_i t_i^{\min(a_i,b_i)}
   s^{\min(\sum_i a_i,\sum_i b_i)-\sum_i\min(a_i,b_i)},
 \qquad F=\prod_\gamma f_\gamma .
\]
Every exponent is a nonnegative integer. At fixed finite t_i,s,u_i,v_i the series is absolutely convergent (dominate each factor by an exponential series after increasing radii). The exact coefficient
\[
  [s^h\prod_i t_i^{j_i}u_i^{r_i}v_i^{r_i}]F\cdot\prod_i(r_i!)^2
       =C_{\mathbf j,h}                                                \tag{5}
\]
follows by counting the two ordered shores independently at each clock after converting its actual root choices to orbit amplitudes. Define |s|≤1 and, initially if all q_i,j_i>0,
\[
 |u_i|,|v_i|\le \sqrt{q_i/A_i},\qquad |t_i|\le j_i/q_i ,
 \quad \rho_i=\sqrt{q_i/A_i}\sqrt{\max(1,j_i/q_i)}
              \le\sqrt{r_i/A_i}.
\]
If j_i=0 evaluate t_i=0 and extract no t_i coefficient; if q_i=0 use auxiliary real q_i'=ε>0, take these radii with q_i' and t_i=j_i/q_i', then let ε↓0 (the bound is uniform and r_i=j_i). We write q_i'=q_i otherwise. The origin-to-boundary ranges are nonempty, and the limit does not require bounded t_i individually.

For each γ define δ_γ=Σ_i ρ_i|z_{iγ}|. Because min(a_i,b_i)≤(a_i+b_i)/2 and |s|≤1, the absolute contribution of all total degrees ≥3 is bounded by the exponential product series C δ_γ³ if δ_γ≪1. Moreover
\[
 \max_\gamma\delta_\gamma\le C N5^{-N/2}\sqrt{k(R+kε)/N},
 \qquad \sum_\gamma\delta_\gamma^2\le
             \left(\sum_i\rho_i\sqrt{A_i}\right)^2\le k(R+kε).
\]
This uses Minkowski on the finite orbit set, not any independence. Condition (1) ensures that δ_max→0 exponentially and Σ δ³≤exp[-(\tfrac12\log5-o(1))N]. Expanding the normalized logarithm through degree two, the pure same-shore quadratic terms cancel exactly, leaving
\[
 \log F=\sum_i[S_i u_i+\bar S_i v_i+(t_i-1)A_i u_i v_i]
           +(s-1)\sum_{i\ne l} A_{i l} u_i v_l+E,
 \qquad |E|\le C\sum_\gamma\delta_\gamma^3.                           \tag{6}
\]
For same-clock mixed degree the marker is t_i, for distinct-clock mixed degree it is s, precisely by the definition of h. The small-log branch per factor is legitimate since |fγ−1|≤Cδγ. By (3), the cross term in (6) is ≤exp[-(c_1-o(1))N]. Hence F is uniformly within a relative analytic additive-exponent error exp[-(c_*-o(1))N] of the exact **diagonal** exponential
\[
 F_0=\exp\sum_i[S_i u_i+\bar S_i v_i+(t_i-1)A_i u_i v_i],
 \quad c_* =\min(\tfrac12\log5,c_1)>1/2 .
\]
The term "relative" here means F/F_0=e^{small error}, not a relative signed coefficient assertion near a zero.

## 3. Sharp Cauchy normalization using the true block Gram budget

On the extracting tori write q=q_i'>0, u=√(q/A_i)e^{iα}, v=√(q/A_i)e^{iβ}, S_i=√(A_i x_i)e^{iφ}. With θ=(α+β)/2 and ψ=(α−β)/2+φ,
\[
 \Re(S_i u+\bar S_i v-A_iuv)
    =q-2q\cos^2θ+2\sqrt{q x_i}\cosθ\cosψ\le q+x_i/2
\]
by completing the square with |cosψ|≤1. Adding t_i A_iuv costs at most j_i on the Cauchy boundary (zero if t_i=0). Thus |F_0|≤exp[Σ_i(r_i+O(ε))+Σ_i x_i/2]. The error in (6) costs the same factor times exp[-(c_*-o(1))N]. By (5), Cauchy extraction on all these tori and |s|=1, normalized by W, supplies the further product factor
\[
 \prod_i\frac{r_i!}{\binom{r_i}{j_i}(q_i')^{r_i-j_i}j_i^{j_i}}
 \longrightarrow
 \prod_i\frac{q_i!j_i!}{q_i^{q_i}j_i^{j_i}}
       \le \exp[-R+O(k\log(2+R))] .
\]
Use 0^0=1 and 0!=1 throughout; q_i=0 handled by the limit. The inequality is the ordinary two-sided Stirling bound including zero arguments. The apparent huge-order factor e^R therefore cancels exactly, rather than being hidden in an exponential error. Now (1) and (4) give resulting error at most exp[-(c_*-1/2-o(1))N], proving exponential decay uniformly for all indices, even if the natural Wick scale itself is enormous.

Finally F_0 is independent of s and is a product over i. Direct coefficient evaluation as in a7468416 gives, after division by W, exactly ∏ (-1)^{q_i}L_{q_i}(x_i) in h=0 and zero for h>0. This proves (2). It includes a single-clock optimized hierarchy at log r=o(N) as a special case, but the joint mechanism is the real geometric gcd suppression and one common Gram budget, not multiplication of independently assumed clock laws.

**Boundary.** This signed all-order cross-clock statement holds for actual native clock blocks without assuming one-step spectral universality. It is compatible with arbitrary correlation in the physical trace magnitudes x_i; it is not joint CUE, a microscopic form-factor value, or the original BGS limit. The high-order sign and central behavior of individual Laguerre layers may be studied on top of it. Standard finite identities use only factorials and polynomial coefficients; analytic Cauchy and physical inputs are separate scope.

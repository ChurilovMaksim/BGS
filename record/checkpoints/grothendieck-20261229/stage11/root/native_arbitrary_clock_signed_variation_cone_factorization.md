# Arbitrary widely separated physical clock families: relative signed-sector product law by cone-adapted multivariate contours

This extends 04401997 and d7573030 from a single short consecutive clock block to **arbitrary distinct clocks** in the actual all-odd Heisenberg band N<m_i<2N. Keep their exact C_{j,h}, same-clock match counts j_i, additional cross-clock shared count h, actual x_i=|Tr U_N^{m_i}|²/A_i, and q_i=r_i-j_i, R=Σ r_i, k=#clocks. Define the complete signed subtotals D_{q,h} and diagonal ideal P_{q,h} as in d7573030, using the product normalization ∏ r_i! A_i^{r_i}. Assume
\[
              k\log(2+R)+\sum_{i:r_i\le 2N}\sqrt{r_i}=o(N).             \tag{1}
\]
All r_i≥1. No common interval, Gram control of Σ x_i, density restriction or statistical assertion about x_i is assumed. The actual unitarity cap and A_i/m_i→1 imply x_i≤(1+o(1))N uniformly.

**Theorem.** With c>0 independent of the sequences satisfying (1),
\[
                        \frac{\|D-P\|_1}{\|P\|_1}\le e^{-cN}.          \tag{2}
\]
Consequently the full normalized signed-variation law and its sign tag factor in total variation exactly as in d7573030, with h=0 and independent q_i∼π_i(q) proportional to binom(r_i,q)|(-1)^qL_q(x_i)|, even across arbitrary separate portions of the physical Heisenberg band. For instance at any uniformly bounded orders this includes k=o(N/log N); and at orders all larger than 2N it only requires k log(2+R)=o(N). This concerns the *absolute values of complete signed-sector subtotals* rather than path-by-path moduli or statistical independence of original trace magnitudes.

## 1. Cone-adapted exact generating-function coefficients

As in 04401997, distinct actual m_i within (N,2N) have gcd≤min(m_i,m_l)/2. Hence A_{il}=Σ_γ z_{iγ}\bar z_{lγ} for i≠l is at most C N exp[-(log5−(logλ)/2)N]. The exact generating function F with same-clock markers t_i and additional cross marker s has quadratic logarithm (6) in that theorem. The identical expansion is valid with arbitrary radii |u_i|=|v_i|=√(p_i/A_i), |t_i|=j_i/p_i, |s|=1, provided p_i≤q_i and q_i>0; j_i=0 uses t_i=0, q_i=0 handled by p_i↓0. Indeed inflated radii ρ_i=√(p_i/A_i)√max(1,j_i/p_i)≤√(r_i/A_i) (or √((r_i+ε)/A_i) for the limit), so the same cube and cross estimates give uniform exp[-(c_*−o(1))N] error in the exponent, with c_*=min(.5 log5,log5−(logλ)/2)>.5. Only k log(2+R)=o(N) is needed here.

For x≥0 and integer q define the continuous cone envelope b(q,x) with b(0,x)=0, b(q,x)=x/2 if x≤4q and q>0, and otherwise
\[
       b(q,x)=q(1+\rho-\log\rho),\qquad
                  x/q=(1+\rho)^2/\rho,\quad 0<\rho<1.
\]
Use p=q in the oscillatory case and p=qρ in the frozen case. On a given coefficient torus, as in 04401997,
\[
  \Re(Su+\bar S v-Auv)
      ≤p-2p y^2+2\sqrt{px}y,\qquad 0≤y≤1 .
\]
For x≤4q (p=q) this is ≤q+x/2. For x>4q choose p=qρ, so √(px)=p+q; the maximum then occurs at y=1 and equals p+2q. Adding tAuv costs j. Cauchy extraction normalized by the binomial supplies q!j!/(p^q j^j). Stirling cancels e^{-q-j} from that factor. Thus on each clock the remaining exponent is precisely b(q,x), and only a polynomial factor in (1+r_i) is lost. For q=0 and p↓0 the factor is j!/j^j, the linear/cross p terms tend to zero, and b=0 after cancellation. For the diagonal F_0, coefficient exactly gives P. We have proved
\[
 |D_{\mathbf q,h}-P_{\mathbf q,h}|
      ≤e^{-c_0N}\prod_i\binom{r_i}{q_i}e^{b(q_i,x_i)},                 \tag{3}
\]
for some c_0>0, uniformly all q,h with only k log(2+R)=o(N). Cross marker s extraction costs no factor; pure same-clock marks were retained even at very large |t_i|. Unlike the absolute error of the one-short-block theorem, this is **envelope-relative** and can have a large RHS at a large unknown trace.

## 2. Uniform one-clock envelope versus actual Laguerre variation

Let E_r(x)=Σ_q binom(r,q)exp b(q,x), H_r(x)=Σ_q binom(r,q)|V_q(x)|. We claim uniformly in r≥1 and the physical cap 0≤x≤(1+o(1))N,
\[
 \frac{E_r(x)}{H_r(x)}≤
 \begin{cases}
     \exp[C\sqrt r+C\log(2+r)],&r≤2N,\\
     \exp[C\log(2+r)],&r>2N .
 \end{cases}                                                         \tag{4}
\]
The constants are absolute. Here is a proof not requiring pointwise asymptotics uniformly close to an Airy zero.

Set ξ=x/r. The maximization in the signed phase diagram (36f06f92, direct differentiation of its elementary envelope g) gives
\[
 E_r(x)≤(r+1)
 \begin{cases}
    2^r e^{x/2},&x≤2r,\\
    e^r(x/r)^r,&x≥2r .
 \end{cases}
\]
For x≥2r use the exact signed residual x^r/r!≤H_r(x), and Stirling yields a polynomial loss. For (2−r^{-1/4})r≤x≤2r the same residual lower applies; the gap log2+ξ/2−1−logξ≤C(2−ξ)^2 costs at most C√r in the exponent. Bounded r can be included by increasing constants, since within this branch x≤2r and H_r(x)≥1.

For x≤(2−r^{-1/4})r and r large, let n=floor(r/2), choose ε=c r^{-1/4}>0 fixed by the displayed inequality, so x≤(4−ε)n. The Parseval weighted oscillatory floor proof in 36f06f92 admits the following explicit moving-margin bound. Use D=C_1/ε, s=exp[-D log(n+1)/(n+1)], an arc around −s of length c√ε, and η=c'ε in its inequality |1-z|²≥(1+s)²/(1+η). The integral lower is c√ε e^x (n+1)^{-(2-c''ε)D}. The absolute upper tail beyond n is at most C e^x (n+1)^{3-2D}, with C uniform for D≥1: here s≤exp[-log(n+1)/(n+1)] and factor out s^{2(n+1)}, then sum the quadratic geometric moment. Choose C_1 large enough that c'' ε D>5, so the tail divided by the lower tends to zero, including ε^-1/2. The exact Christoffel–Darboux identity in ce000c73 bounds Σ_{q≤n}L_q² above by a polynomial times max(|L_n|,|L_{n+1}|)² when (n+1)x≥1/4; otherwise use L_n≈1 by the defining polynomial. Thus adjacent maximum is at least e^{x/2} exp[-C ε^-1 log(n+1)-C log(n+1)]. Both central binomial coefficients are ≥2^r/[2(r+1)]. It follows H_r≥2^r e^{x/2}exp[-C r^{1/4}log(2+r)], sufficient for (4) because r^{1/4}log(2+r)=O(√r). If r>2N, x/r≤1 eventually, so use fixed ε instead throughout; the loss is polynomial. This proves (4), without asserting a uniform polynomial floor at individual turning zeros.

## 3. Complete variation factorization without a shared clock Gram budget

Sum (3) over q and 0≤h≤R:
\[
  \|D-P\|_1≤(R+1)e^{-c_0N}\prod_i E_{r_i}(x_i),\qquad
  \|P\|_1=\prod_i H_{r_i}(x_i).
\]
By (4) and (1), the product ratio costs only exp(o(N)). Therefore (2) follows. The sign tag is an exact l1 isometry from real arrays to nonnegative measures on signs (as proved in d7573030); normalizing and pushing forward preserves the exponential error. No phase independence was assumed anywhere. The arithmetic cross-clock relation is exponentially small for all distinct clocks in (N,2N), while the scalar cone envelope handles arbitrary x_i without using Σx_i.

**Scope and limitation.** This is a joint relative law for *signed-sector variation* and sign-tagging after genuine cancellation inside each exact shared-multiplicity stratum. It is unconditional about the physical spectral form factors but does not estimate those form factors themselves. In particular it cannot imply the original −4/3 pair value or joint eigenangle statistics. Condition (1) controls the total envelope loss near turning slopes and is sufficient, not claimed optimal for every degree profile.

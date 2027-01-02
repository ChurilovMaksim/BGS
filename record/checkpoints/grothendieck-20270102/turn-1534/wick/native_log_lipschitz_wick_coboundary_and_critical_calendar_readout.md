# Exact Jacobi Green covariance makes the physical Wick phase log-Lipschitz; critical-width calendar readout

**Native scoped theorem, conditional only on previously proved inputs explicitly cited below.** Same F=C_tau L, tau=10^-80, actual fixed odd N, normalized physical calendar a_{N,d}(t), R and first-moment readout Q_d=N Σ_{t=0}^R t a_{N,d}(t), as in cd46f45e. All bounds below use the original phases, not adjustable independent twisted phases. Let L_N=log N/H, H=log λ. For fixed C_0 and 1≤d≤C_0 log N, obtain
\[
 |Q_d-Z_{d,N}| \le C e^{Hd/2} (1+\log N)^C/N, 	ag{1}
\]
provided the scalar GC Taylor remainder in its established uniform real-base O(h²) sense (see 7b8 equation (5) and 806 formal graph) is used. Here Z_{d,N} is exactly the same inverse-oriented classical short trace as cd46. The complex orientation of Q_d has not been replaced by absolute values. In particular for every fixed ε>0, d≤(2−ε)L_N gives power-small unweighted errors; the cutoff may instead be brought to 2L_N−C'loglog N for sufficiently large fixed C'. For d=2L_N+O(loglog N), the error is at most polylogarithmic, not asserted o(1). The corresponding normalized modulus error after division by √N tends to zero, but this is not evaluation of the short weighted trace itself. All central cold J2/Half/Sine2 remain open.

## 1. Actual Green kernel along the literal orbit

Use the positive Jacobi precision B=-Φ'' in 7b8, equation (4), for the physical position-space generator; the chain is bi-infinite. The actual twist derivative never vanishes (uniform small perturbation of L), and both true normalized e_u,e_s of the symplectic frame have q-projections separated from zero. The q-components of the transported tangent variations solve B y=0 by differentiation of the stationary position equation; this is precisely the discrete Jacobi equation of the genuine generating function. For a fixed orbit root x the decaying solutions at the two ends are unstable/stable variations U_j=(DF^j e_u(x))_q and S_j=(DF^j e_s(x))_q, respectively. Their adjacent Wronskian times the off-diagonal precision entry is a nonzero constant: the Jacobi recurrence at j gives equality to the same quantity at j-1, and the generating function twist identifies the adjacent Wronskian as a nonzero factor of the transported independent frame determinant. At any date i it is bounded away from zero relative to U_i S_i; this also follows from the uniform small perturbation of L and the two distinct slopes. Hence the standard discrete Green solution is the multiple of U_i S_j for i≤j, with the jump equation at i fixing the multiplier. It solves the inverse column, decays at both ends, and uniqueness follows from uniform positive invertibility of B (already used in 7b8).

In particular, writing G=B^-1, with r_1 and R_{i,j} the exact positive unstable multiplier of the normalized frame along the orbit, we have
\[
 G_{ij}=G_{ii}\,\frac{q e_s(F^j x)}{q e_s(F^i x)}\,R_{i,j}^{-1},\quad i≤j,\qquad G_{ji}=G_{ij}. \tag{2}
\]
The diagonal G_{ii} is a uniformly bounded positive C^1 function of F^i x, because the exact Wronskian jump is a rational expression in the local twist coefficients and adjacent values of the genuine C^1 stable/unstable slopes, with nonzero denominator. The one-edge Jacobi equations give bounded time-one factors in that expression. All local factors, including inverse q projections, are uniformly C^1. The determinant-one frame is essential: the stable multiplier over the SAME segment is R_{i,j}^{-1}, not a bound with an unrelated rate.

## 2. First Wick potential in the critical regularity class

Take the actual anchored connected Wick sum (4) of 7b8. Its one-edge terms contain only G entries at bounded offset 0; they are C^1. Its genuine two-edge terms, with second edge j, have at least one cross Green entry and at most three lines. The other lines either join the same edges or have bounded offsets, so (2) gives an envelope C/R_{0,j}, with the evident R_{j,0} for negative j and harmless endpoint factor for offsets ±1. The exact cocycle from the log-Lipschitz bundle derivative note (655d7612) gives along each segment
\[
 ||DF^t(x)||\le C R_{0,t},\quad
 \sum_{t=0}^{j+1} ||DF^t(x)||\le C R_{0,j} quad(j≥1),
\]
and the exact inverse-time analogue for j≤-1, with R_{j,0}. Thus the derivative of \log R_{0,j}=Σ_{t=0}^{j-1}log r_1(F^t x) is O(R_{0,j}); similarly for negative indices. Every local scalar factor evaluated at j has derivative O(R_{0,j}). Differentiate each finite Wick product. If the differentiated factor is a cross Green line, (2) gives derivative O(1); remaining lines are bounded. If it is not, its derivative O(R_{0,j}) is canceled by an undifferentiated cross factor O(R_{0,j}^{-1}). This proves each fixed-j anchored contraction has a uniform Lipschitz bound, and its sup ≤C5^{-|j|}. Summing min(C dist,C5^{-|j|}) yields for the exact physical real Wick representative v:
\[
 |v(x)-v(y)|≤C\,s(1+\log(1/s)),\ s=dist(x,y)≤1/2. \tag{3}
\]
This is an actual regularity improvement for the ordinary Wick representative, beyond the Hölder bound in 7b8. No spectral gap of the complex orbit sums and no transfer from averaged Bloch characters to the zero character is used.

## 3. Exact phase replacement before oscillatory integration

Put h=(2πN)^-1 (constant factors in the previous h=1/N bookkeeping are immaterial). Let v_h=Im(logγ_h−logγ_0) of the physical ground scalar, and b=Im(γ_1/γ_0). The established even real-parameter expansion γ_h=γ_0+hγ_1+O(h²) with uniform base bounds gives v_h=hb+R_h, ||R_h||∞≤Ch². 806 gives ||v_h||_{C^θ}≤Ch and actual graph b∈C^θ for fixed θ>0 by the same graph differentiation argument; hence ||R_h||_{C^θ}≤Ch. From 7b8 (2) and fdcc exact period-sum identification, b−2πv is a Hölder coboundary. The actual past/future/finite switch operator D_d annihilates this coboundary by telescoping exactly (806 §4 already uses this property for a real coboundary). Thus
\[
 D_d v_h=2πh D_d v+D_d R_h.
\]
The genuine past and future difference arguments contract as 5^{-i}. Bound the first Clog N terms by Ch², the remaining tail by Ch5^{-θi}; take C large. The finite word costs Cdh², so on the true switch rectangle ||D_d R_h||∞≤C(d+log N)h². This can be integrated absolutely even over the full terminal y-width O(N), with error O((d+log N)/N). No higher derivative bound in a moving parameter is needed.

For the first representative, use (3) and contraction along the actual bounded plaques. The past difference is log-Lipschitz in the u coordinate with uniform modulus C s(1+log(1/s)) times N^-1: sum the factors 5^{-i}s(1+log(1/(5^{-i}s))). Future and finite terms have the same modulus in the b-coordinate, with coefficient C(d+1)/N. The finite expansion of the phase has quadratic uniform remainder O((d+1)^2/N²) as previously. The log-Lipschitz one-dimensional oscillation lemma follows by the same half-wavelength translation as 806: a bounded log-Lip norm g gives an oscillatory integral O((1+log k)/k), including genuine hard endpoints. When frequency k|u| tends to zero use the trivial bound; integration in u adds at most a second log. This yields inverse frequency times polylogarithms for the true first-phase insertion.

## 4. Logarithmic mixed holonomy and dyadic integration

655d7612 proves actual slope derivatives log-Lip with exact cocycle; line-field flows and the normalized chart inherit first derivatives with this same modulus by the integral variational equation and bounded time/coefficient norms (inverse and composition preserve the modulus). In the actual mixed identity of 806 §1, ∂_b B and ∂_u C are therefore log-Lip in the two chart coordinates. Indeed the dual-frame projection of the explicit bracket involves log-Lip bracket DF slopes, bounded log-Lip speeds, and C^1 chart. Defining ω(s)=s(1+log_+(1/s)), each rectangular increment of the density is bounded by C [|Δb| ω(|Δu|)+|Δu| ω(|Δb|)+ω(|Δu|)ω(|Δb|)]. The first two terms follow by integrating the corresponding genuine transverse derivative, the determinant term by its log-Lip derivative and integrating one increment; products contribute the third term. Ordinary increments bounded by Cω. Axis normalization now implies on dyadic b-block y=kb, l=k/N:
\[
 ||ρ(u,lb)−1||_{\mathrm{mix},ω} ≤ C l(1+log(1/l))
\]
where the mixed norm divides rectangular increments by ω(Δu)ω(Δb) and includes both pure increments and the sup. Use ω(l s)≤l(1+log(1/l))ω(s), and ρ(u,0)=1 identically. Positive inverses and finite smooth composition obey the same norm.

Repeat 806 §2 half-wavelength argument in this norm. For k≥2, clamped convolution in u at k^-1 gives residual norm O(log k/k) and derivative norm O(log k). Their b-integrals use min(1,Cω(1/(k|u|))) whose integral over fixed u-width is O(log²k/k). Consequently each dyadic oscillation gains O(log³ k/k²) (including boundary terms). For the amplitude defect D=A−Q/c of cd46 §1 the mix norm has the additional factor O(l(1+log(1/l))). This is also the bound for A−1,Q−c. After Jacobian k each dyadic contribution costs O(log^C N/N); number of dyads O(log N). The Q/c term integrates exactly in u, with its true outer face coordinate z=Φ(u_*,y)/(cu_*). The log-Jacobian density ||z/(yz')−1||_ω on each scaled dyad is O(l(1+log(1/l))), by period invariance and axis normalization as in cd46, and its oscillation contributes O(log^C N/N). Near zero use the same paired faces, with error O(log N/N); the actual outer tails O(N^-1). The W6 insertion of §3 costs O((d+1) log^C N/N) over all dyads, by the one-direction argument above; the quadratic and remainder terms have absolute bound O((d+log N)^2/N). Thus the genuine terminal integral has root-uniform error O(log^C N/N), as opposed to N^-.98.

Finally the actual root count is <λ^d, and pressure-zero positive stability gives Σ_X w_X²≤C uniformly d (7b8 and 4d0ab803). Cauchy-Schwarz gives Σ_X w_X≤Cλ^{d/2} EXACTLY, without the unnecessary fixed η in the exponent. The same applies to the actual prefactors R_d^-1/2. The tilted profile replacement (806 (7)) is against the actual unsigned majorant from its chart formula: per root W_d(t)≤C R_d^-1/2 R_t^-1, so summed with t weight costs Σ_X w_X·Σ_t t 5^-t≤Ce^{Hd/2}, again without rate slack. All truncation tails can be made arbitrary inverse powers using the genuine positive profile. The exact adjacent-shell telescoping for Q_d of cd46 gives (1).

The genuine signed Z_d remains to be evaluated; (1) does not show the actual critical weighted short trace sum tends to zero. In particular it cannot imply the full signed J2 or weak Sine2.

## 5. Genuine unheated spectral modulus and the square cutoff

The fully calibrated exact W6 expansion (7b8 equation (1)) has Γ=O(d), hence on logarithmic clocks its difference from the actual principal classical coefficients is O(d/N) times each w_X. The principal scalar and inverse orientation are those previously compared in cd46/d823; taking absolute values removes their common conjugation/unit phase, not individual phases. By the just-proved half-density bound the quantum-versus-classical modulus error is at most C d e^{Hd/2}/N. Thus (1) implies
\[
 ||Q_d|-|\operatorname{Tr}U_N^d||≤C e^{Hd/2}(1+\log N)^C/N
\]
and the error between squares is ≤ C e^{Hd}(1+log N)^C/N since both moduli are ≤Ce^{Hd/2}. Consequently the *total* unweighted square error summed over d≤L_N−C'loglog N tends to zero for sufficiently large fixed C', and analogously the total unweighted modulus error summed over d≤2L_N−C'loglog N. The earlier exponential weights are admissible with a fixed fractional margin depending on the weight, not with a loglog margin at their original fixed positive rate. No weighted critical trace size conclusion is made.

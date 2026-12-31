# Actual directional squeezed structural aperture below Planck length from HS Egorov and physical marginal flatness

**Actual scoped statement.** The isotropic coherent mark-symbol comparison at fixed or growing winding is limited near the N^-1/2 scale. The full actual mixed winding library and one-leg marginal flatness permit a different, positive directional readout at width N^-11/20 in appropriately squeezed *physical torus* frames. This does not assume the structural conjugacy is symplectic or smooth. It uses normalized HS (rather than operator norm) Egorov, whose cubic sine remainder allows a longer clock on the actual literal map, and controls HS errors on arbitrary highly entangled near vectors using their actual nearly maximally mixed one-leg marginals. The two directions have two different exact normalized frames; no joint classical Husimi law at these widths or product-projection gap is asserted. For bare coupled Weyls the two directional constraints are compatible; a genuine physical mixed angle/FUP is still needed for a global gap.

## 1. Parameters and actual near-mode hypotheses

Write N for odd physical dimension, h=(2πN)^-1. Let H_l be the true scalar-free deformed Weyl holonomies at zero base with the exact clock covariance, and their fixed principal characters chi_l(z)=e(l·H(z)) in the established dual coordinate dictionary (H is the structural conjugacy followed by the fixed linear character coordinate map). Write F for the actual physical Schrödinger state dynamics; exact holonomy covariance gives chi_{B^-j e}(z)=chi_e(F^j z), H_{B^-j e}=U_N^-j H_e U_N^j, in compatible coordinates. The reverse clock relation is analogous. Let v be the mixed signed sum of the four H(z_i) on the structural torus. Thus E_l=Ad H_l tensor Ad H_{-l} has fixed principal tensor character e(l·v) (up to the fixed sign ordering of the actual mixed chord).

Suppose X_N is a unit actual four-endpoint vector with defect O(N^-1/2 polylog(N)) under E_l for every integer l in the polynomial winding library (zero center; affine character phases can be propagated likewise), and each of its four reduced one-physical-leg density matrices has trace-norm distance O(N^-1/2 polylog(N)) from I/N. These are the previous actual log-and-boost near-mode and common Choi frame consequences, with bounded logarithmic losses on a bounded-deficit static half-clock survivor. The statement below also holds with any fixed positive power rates for these two hypotheses. It is not a new inference merely from ordinary P localization.

Fix exponents a=3/5 (narrow physical width N^-a), w=N^{-(1-a)}=N^-2/5 (broad width), L=N^-23/100 (partition cell scale), alpha=11/20 (maximum logarithmic clock), sigma=1/200 (smooth symbol mollification scale). The actual uniform derivative ceiling Lambda for F and F^-1 satisfies log Lambda/log lambda < 1+10^-69 (even a bound <1.01 suffices below). Stable and unstable field orientations are uniformly Lipschitz in the physical torus: this follows directly from their fixed slope graph transform in the adapted bare cones. Indeed the slope transform derivative is bounded by rho<.04, its base Lipschitz constant is bounded by the fixed C² map norm, and rho Lambda<1 (Lambda<6). Iterating the slope difference inequality with the appropriate F or F^-1 base dynamics gives a geometric sum of rho^k Lambda^k, and the residual rho^k times the bounded slope tends to zero. Along the actual leaf the curvature is uniformly bounded (ordinary C² hyperbolic graph transform). No use is made of differentiability of H. In particular a short straight displacement of size w log N in a stable tangent based within O(L) of a point can be compared to a point on its actual stable leaf with transverse error O(w L log N + w² log² N); uniformly the leaf contracts under F^j and the transverse error amplifies by at most Lambda^j. The same holds for unstable leaves in reversed time.

## 2. Positive variable-squeeze physical frame with an actual norm-close normalization

Use a deterministic smooth nonnegative partition f_c of unity on the physical torus, supported in cells of diameter C L, with a bounded overlap even after a fixed enlargement and ||∂^k f_c||_∞<=C_k L^-k. There are O(L^-2) cells. In each cell c choose a plane normalized pure squeezed Gaussian centered at zero with broad axis in the physical stable tangent of that cell center and narrow transverse width proportional to N^-a, such that product of the two squeeze widths is h (fixed constants harmless). A convenient choice in physical position/momentum is a chirped Gaussian

    phi_c(q)=(pi sigma_c²)^-1/4 exp(-q²/(2 sigma_c²)+i b_c q²/(2h)),
    sigma_c asymp w, b_c in a fixed bounded interval,

because the stable direction in the literal cat cone has nonzero position component bounded away from zero. Its plane Wigner probability is a positive Gaussian G_c, with displacement distributed into a broad stable tangent component O(w) and a narrow transverse component O(N^-a). Its centered characteristic function is the ordinary Gaussian Fourier transform hat G_c(k). The analogous family for reverse time has its broad axis along unstable tangents.

For explicit finite-torus realization take the normalized periodized sampling of phi_c on j/N, j mod N, and its exact Weyl translates psi_{c,x}=W_x psi_c on the actual grid x=Jv/N (the same Weyl grid convention of TRACE1293). Each fixed c has exact tight resolution N^-1 sum_x |psi_{c,x}><psi_{c,x}|=I by Schur orthogonality of the actual Weyl basis, regardless of squeeze. Define the positive quantization

    A_N(f)=N^-1 sum_{c,x} f_c(x) f(x) |psi_{c,x}><psi_{c,x}|,
    R_N=A_N(1).                                                  (1)

We record the exact norm control for this varying frame; merely summing cellwise operator errors would be insufficient.

For any centered Weyl label k, the packet characteristic <psi_c,W_k^* psi_c> differs from hat G_c(k) by O(exp(-c N^{2(1-a)})) uniformly c,k, with the fixed ordinary Weyl half-phase convention. Here is a direct Poisson check. Periodized sampling and the position shift/modulation of W_k yield the sum of plane overlaps of phi_c with its Weyl translations by the representative displacement Jk/N plus all integral position/momentum deck shifts, each with a unit ordinary deck phase. This follows by expanding the two periodizations and applying Poisson summation in the common sampled position; all terms are Gaussian. The zero deck term is the exact plane Weyl expectation. The squared Gaussian metric of every nonzero deck displacement is at least c N^{2(1-a)} times its Euclidean squared norm, since the largest Wigner width is O(w); for a centered representative each nonzero shifted displacement has length at least 1/2. Their absolutely summable total is O(exp(-c N^{2(1-a)})), also at k=0 to normalize the sampled packet. The chirp slopes stay uniformly bounded, and the inverse covariance minimum is c w^-2, so the estimate is uniform over the chosen axes. This proof includes the alias signs through ordinary Weyl multiplication, not a modular-continuous phase substitution.

The exact finite Weyl coefficient of the individual summand AW_c(g) is this packet characteristic times the sampled Fourier coefficient of g on the grid (by conjugation phases and the exact tight Weyl expansion). Therefore for a smooth g with ||g||_{C^k}<=C_k N^{theta k}, theta<1 fixed, uniformly for the family, AW_c(g)=Op_N(G_c*g)+O(N^-K) in operator norm for any fixed K, taking enough fixed derivatives of g. Here G_c is periodized on the torus. Indeed the sampled Fourier alias sum at centered k differs from the ordinary coefficient by at most C_m N^{-m(1-theta)} by m integrations by parts and the summable nonzero alias classes. In the symbol Op_N(G_c*g), all noncentered Fourier aliases have Gaussian multiplier O(exp(-c N^{2(1-a)})) since their frequencies are at least N/2. The finite Weyl coefficient errors can then be summed in absolute value over N² centered labels (operator norm <= Fourier ell^1), with arbitrarily chosen powers. This gives the stated operator error including the ordinary deck signs. The plane Gaussian G_c here is the positive Wigner probability of phi_c, periodically extended; its Fourier transform is the characteristic just computed.

Apply this with g=f_c. Summation over O(L^-2) cells only costs a fixed polynomial, absorbed by the available arbitrary K. The resulting R_N differs negligibly in operator norm from Op_N(r_N), r_N=sum_c G_c*f_c. Since sum_c f_c=1, for each fixed j,

    ||∂^j(r_N-1)||_∞<= C_j (w/L)L^-j + O(N^-K).                (2)

Indeed use the mean-value bound on derivatives inside |v|<=C L, where only O(1) cells can contribute for any z and the Gaussian first absolute moment is O(w). For |v|>C L the Gaussian tails are exponentially small since w<<L, even after summing all cells and derivatives. A fixed sufficiently large enlargement of the cells suffices; no disjointness of packets has been assumed. In particular use the ordinary isotropic positive AW operator A_iso, whose operator norm is at most symbol sup norm. Its difference from Weyl Op for a smooth p is bounded by C N^-1 sum_k |k|² |hat p(k)| plus negligible sampling aliases: this is the same Gaussian characteristic argument with isotropic width N^-1/2, using 1-exp(-c |k|²/N)<=C |k|²/N. Cauchy with the H^4 norm in dimension two controls that Fourier sum by C ||p||_{H^4}. With p=r_N-1, (2) gives

    ||R_N-I|| <= C (w/L)(1+N^-1 L^-4)+o(1)=o(1),             (3)

since L=N^-.23, w=N^-.4. Thus no delicate scaled Calderon–Vaillancourt bound is needed. The derivative estimates are true for the global symbol sum, not a sum of all individual errors. The frame R_N is invertible for sufficiently large N. Normalize it by defining

    A_hat_N(f)=R_N^-1/2 A_N(f) R_N^-1/2 .                      (4)

This is exactly positive and unital, a compression of multiplication by f in the normalized analysis frame, hence op norm <=||f||∞. For |f|<=1, (3) and positivity give ||A_hat_N(f)-A_N(f)||=o(1) uniformly in f. The normalized rank-one frame gives the positive one-leg and product squeezed Husimi probabilities used below. Its shape selection is a deterministic actual phase-space construction; no randomness or change in the original operator has been introduced.

## 3. Long logarithmic HS Egorov for the actual fixed mark

For each fixed axis e, let f_N be a standard periodized mollification of the actual fixed principal chi_e at width N^-sigma. The native fixed holonomy symbol theorem gives H_e=A_iso(chi_e)+O(N^{1/2-b_tau}) in operator norm (including its harmless scalar gauge phase where present). Hölder continuity of chi_e gives ||f_N-chi_e||∞=O(N^-sigma b_tau); derivatives satisfy ||f_N||C^k<=C_k N^{sigma k}. The same isotropic AW/Weyl comparison used above implies ||H_e-Op_N(f_N)||=O(N^-c) for some c>0. All errors are uniform on the finite fixed axis list; the negative axis and reflected conjugates have the same rates.

We give the explicit HS clock exponent needed here instead of quoting an unspecified exp(C_k t) rate. If ||DF||,||DF^-1||<=Lambda in the fixed adapted metric, the chain rule by induction gives ||D^k F^{±j}||∞<=C_k Lambda^{k j} for each fixed k. Indeed the highest derivative term has factor Lambda times D^k of the previous iterate; every other product of smaller derivatives is bounded inductively by C_k Lambda^{k j}; solving the geometric recurrence (k>=2) gives the result. Hence ||f_N composed with F^{±j}||_{H^k}<=C_k (N^sigma Lambda^j)^k. The same bound with new constants holds inside one fixed Hamiltonian kick.

Use the exact normalized HS sine-generator remainder of TRACE2484 §1, repeated in `native_full_unmeasured_relative_aperture_return_and_tangent_exchange` §1: the bare ordinary metaplectic relabeling is exact, and during a fixed actual kick the difference between finite Weyl and classical generator on Fourier k costs C N^-2 |k|³ (fixed true symbol support). Normalized HS alias Cauchy gives ||Op_N(v)||_{2,N}<=C_m(||v||_2+N^-m||v||H^m) for fixed m>2. Thus at each chronological step the HS remainder is at most C N^-2(||v||H³+N^-m||v||H^{3+m}). Duhamel and exact finite unitary invariance of normalized HS give the total error through j bounded by

    C (1+j) N^-2 (N^sigma Lambda^j)^3 [1+(N^sigma Lambda^j/N)^m].   (5)

For 0<=j<=J_N=floor(alpha log N/log lambda), N^sigma Lambda^j<=N^{.561}, since alpha=.55, sigma=.005 and even the loose ratio log Lambda/log lambda<1.01 suffices. The exponent in (5) is strictly negative. Consequently uniformly over these dates the actual W_{B^-j e} differs in normalized HS by O(N^-c) from Op_N(f_N∘F^j). This is only an HS approximation; its classical symbol Weyl operator need not have a uniform op norm at these frequencies. The negative clock statement is identical with the inverse F and the opposite squeezed frame. No operator-norm growing-symbol Egorov estimate at this clock is assumed.

## 4. Squeezed AW approximation of the same symbol at the longer clock

Set p_j=f_N∘F^j and chi_j=chi_e∘F^j=chi_{B^-j e}. For x in cell c and a Gaussian displacement in that cell packet with |v_broad|<=C w log N, |v_transverse|<=C N^-a log N, compare x+v to the appropriate point on its actual local stable leaf. Their physical distances after j steps satisfy uniformly

    dist(F^j(x+v),F^j x) <= C[lambda_0^-j w log N
        + Lambda^j (N^-a log N + L w log N + w² log² N)],       (6)

with lambda_0>1 uniform. This uses precisely stable contraction of the leaf point, Lipschitz tangent field/curvature and worst-case expansion of the transverse discrepancy; no differentiability of H is involved. The same estimate applies when the convolution center z is used rather than x, whenever the cell weight contributes and |v|<=C w log N: such z is within O(L) of the cell center and has the same tangent discrepancy bound. For j<=J_N, the final bracket in (6) is O(N^-c) uniformly (narrow exponent .6>.556, Lw=.63>.556, w²=.8>.556). Multiply by ||∇ f_N||∞<=C N^sigma and use the explicit exponents to retain a fixed positive power. Thus |p_j(x+v)-p_j(x)|=O(N^-c) on all those packet displacements, uniformly in j,cell. The Gaussian tails outside this logarithmic displacement cap cost arbitrary polynomial powers.

The Weyl symbol of A_N(p_j) is, up to arbitrary small polynomial operator error, sum_c G_c*(f_c p_j), by the alias check of §2 (the p_j C^k growth exponent stays <1 by §3). Subtract p_j and use

    sum_c ∫ G_c(v) f_c(z-v)(p_j(z-v)-p_j(z))dv + p_j(z)(r_N(z)-1).

By (2), (6), the bounded local overlap of cells, and the negligible Gaussian tails, its sup norm tends to zero at a fixed positive power uniformly j. To convert this small symbol difference into normalized HS, use the same alias Cauchy bound of §3. Its fixed high Sobolev norms grow at most C_m N^{theta m+C} with theta<1: differentiate convolution on the input f_c p_j, sum O(L^-2) cells, and use §3 bounds with theta=.57, for example. Choosing sufficiently high fixed m makes the alias term o(1) at a power, while the L² term is bounded by the small sup norm. Thus ||A_N(p_j)-Op_N(p_j)||_{2,N}=O(N^-c). The normalized frame version differs by O(N^-c) in operator norm by (3), and replacing p_j with chi_j costs <=||f_N-chi_e||∞ in that normalized positive quantization. Together with (5) this proves the actual uniform tensor-useful estimate

    ||H_{B^-j e} - A_hat_N(chi_{B^-j e})||_{2,N}=O(N^-c),
    ||H_{B^-j e}||=1,   ||A_hat_N(chi_{B^-j e})||<=1,
                0<=j<=J_N.                                  (7)

The same squeezed frame works for every fixed e and both signs of that anchor throughout the clock interval. For the inverse clock use the distinct frame broad along unstable leaves (narrow stable direction), with the corresponding H_{B^j e} estimate. This is the actual physical long-clock symbol comparison in HS at an anisotropic rather than isotropic resolution. Both comparison operators have op bounds; an uncontrolled high-frequency Weyl operator was used only as an HS intermediate.

## 5. Exact transfer to arbitrarily high-rank near-mode vectors and directional first exit

For any one-leg operator D with ||D||<=2 and any of the four actual one-leg density matrices rho_i, the basic identity and trace duality give

    ||D^{(i)} X_N||² = Tr(rho_i D*D)
         <= ||D||_{2,N}²+4||rho_i-I/N||_1.                     (8)

Hence (7) can replace H_l by A_hat_N(chi_l) on X_N to o(1) at a positive power, uniformly on the j list. On conjugate legs use the conjugated normalized frame and conjugate operators (positive probabilities unchanged). Tensor telescope with all other operator norms <=1 gives the same controlled error for the full mixed E_l and its tensor of four positive quantizations, since each step can be ordered with the changed factor acting first and commuting with the other legs. The near invariant hypothesis on E_l therefore yields

    ∫ |e(l·v)-1|² dnu_sq,N = O(N^-c')                          (9)

uniformly for l=B^-j e_i, i=1,2, 0<=j<=J_N, where nu_sq,N is the exact product of the normalized one-leg analysis frames' outcome probability on the actual entangled vector (cell labels are marginalized). This is one common positive measure for all those tests, not a separate choice of frame at each clock. Indeed its expectation of e(l·v) is precisely the tensor product of its four normalized positive quantizations; modulus one and the vector norm give (9). The polynomial rate includes the actual one-leg trace-norm errors through (8).

The exact coordinate covariance identifies these characters with the two coordinate characters of L_struct^j v, with L_struct the integral linear structural cat in the consistent dual dictionary. Take a small fixed r0 with (1+||L_struct||)r0<1/2 in the chosen sup norm. Markov's inequality and (9) bound the probability under nu_sq,N that any of the J_N+1 dates is outside the torus r0 box by O(log N N^-c'). On the complementary event, choose centered lifts v_j in this box. Consecutive lifts obey v_{j+1}=L_struct v_j exactly on the plane, because their difference from this relation is integral and has sup norm <1/2 by the choice of r0. Project onto its expanding eigenline and unwind J_N dates. The expanding structural component of v_0 has size <=C lambda^-J_N<=C' N^-alpha. Thus

    nu_sq,N{ |P_u v_0| <= C N^-11/20 } >= 1-O(N^-c''),       (10)

with v_0 in the centered small box (the exceptional outside box is included). The reverse-clock frame analogously gives |P_s v_0|<=C N^-11/20 with probability 1-O(N^-c'') in its *different* normalized squeezed Husimi measure. These are actual below-square-root directional structural apertures with broad physical stable/unstable frame axes respectively. The proof never claims both apertures hold in a single classical positive measure or that the h-coordinates are canonical. In the literal model the structural conjugacy is Hölder nearly one, so even the corresponding conditional physical one-endpoint fiber interval in the appropriate local leaf coordinate can be narrower than N^-1/2 after applying its quantitative Hölder inverse; but the centers depend on the other endpoints. That dependence is exactly the missing mixed canonical-angle/FUP issue, and bare EPR-type correlated constraints show why one-fiber uncertainty alone is insufficient. Neither the full mixed norm gap, signed swap mass o(N), nor J2 is established here.

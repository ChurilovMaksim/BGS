# Actual stationary join/split recentering gives a centered pure action in the full independent-date algebra

**Native analytic phase input.** Combine the exact local stationary join/split magnetic and envelope identities of c700a384 (TRACE766) with the actual relative Green equations and cce2dd8c's localized-date truncation. This proves an identically centered analytic relative action after regrouping to a fixed actual target root (joined or split), with the stationary anchor appearing only as an exact seam difference in external characters. It is not a proof of the complete original signed root regrouping, chronological history reconstruction, literal W6 deck consistency, or canonical pair limit.

Throughout use the actual ordinary physical Fourier covector xi=k/N, v=J xi with integral symplectic J, and the matched phase convention of c700a384. We measure the action in cycles here (exponential e^(2pi i N S)); multiply by 2pi to obtain the radian phase in the conditional stationary calculus. Work on one small chart where all actual relevant seam points share a consistent real lift, with a fixed box margin for the small parameter u below.

## 1. Stationary joined target reference and cyclic relative equations

Take a true joined ordinary M=d+e root Z, with x=Z and y=F^d Z its two cut points. The stationary opposite translation is exactly

    v_*=y-x,       xi_*=J^-1(y-x),

by c700a384. At this parameter the two source segments are the actual paths from x to y and from y to x closed by the opposite physical terminal translations, and the pure critical phase equals the joined ordinary orbit phase by the actual magnetic connector identity.

Continue the two separately translated source segment roots at xi=xi_*+u. Denote their relative displacements from the baseline segment arrays by w^1_j(u), j mod d, and w^2_j(u), j mod e. Their baseline cyclic graphs already include the opposite translations v_*, so subtracting the base equations cancels those translations exactly. The relative equations are

    w^1_(j+1)-L w^1_j = G_j(X_j,w^1_j) - J u 1_(j=d-1),
    w^2_(j+1)-L w^2_j = G_(d+j)(X_(d+j),w^2_j) + J u 1_(j=e-1),

with the genuine local nonlinear increments G_j from cce2dd8c; reversing the common convention reverses the corresponding signs consistently. The equations are exact on the continued ordinary rooted branches. They also define holomorphic formal functions on the independent date variables of the joined reference: the local nonlinear map is formed by subtracting F(X_j+w)-F(X_j), while the fixed translation increment at the terminal edge is only Ju. No attempt is made to analytically extend the affine real lifted anchor xi_* itself across the full torus.

These two independent-date Green contractions have unique solutions on a uniform small parameter box. At u=0 both displacement arrays are **identically zero in the full independent-date algebra**, without requiring the formal independent dates to lie on an orbit. Their A_R0 norm at each marked terminal is O(|u|), their fixed parameter derivatives are uniformly bounded, and the tail truncation of cce2dd8c gives

    ||(1-P_R) w^alpha_(terminal)(u)||_R0 <= C e^(-cR)|u|.

Here P_R refers to the union of the neighborhoods of the actual seam dates 0,d on the joined cyclic clock. The two shorter cyclic segments use their own Green distance to their respective output terminal; a point at short segment-wrap distance from its cut lies near one of the two joined seams, so their finite protected date sets are contained in C_R after increasing the fixed margin by one date. The exponential estimate is uniform over positive lengths in the maintained contraction domain.

## 2. Centered action by envelope integration

For each actual fixed joined reference root, the genuine two-source stationary action (c700a384, equation (1)) has gradient in xi

    grad_xi S_join = x(u)+v-y(u)
                  = w^1_0(u)-w^2_0(u)+J u.

The baseline terms cancel because x+v_*-y=0. Define a scalar function on the independent-date algebra by the radial integral

    S_rel(X,u)= integral_0^1 u·[w^1_0(tu)-w^2_0(tu)+J(tu)]dt.       (1)

On actual real roots this is exactly S_join(xi_*+u)-S_join(xi_*), by the fundamental theorem of calculus and the true envelope gradient; the same equality extends in the small complex u parameter by analyticity. There is no need to assert that the formal vector field w^1_0(u)-w^2_0(u)+Ju is globally a gradient off the actual root support. Formula (1) itself is the chosen scalar analytic lift and agrees with the actual phase along every reference root. In particular its derivative with respect to u is the actual phase derivative after evaluation on these reference roots. The anchor's bare character and critical pure magnetic action have already been included in the baseline joined orbit phase; only the additional relative action occurs in (1).

Because J is antisymmetric, u·Ju=0; this is also consistent with keeping the term inside the envelope formula. The full scalar function satisfies identically before evaluation

    S_rel(X,0)=0, D_u S_rel(X,0)=0,
    ||S_rel(u)||_R0 <= C |u|²,
    ||(1-P_R)S_rel(u)||_R0 <= C e^(-cR)|u|².                       (2)

The last bound follows from the preceding displacement tail and the radial integral. Fixed parameter derivatives have the corresponding analytic estimates by Cauchy, and the bounds with fewer powers of u follow also by Taylor at the identically vanishing degrees. The function is real on real (X,u), since the real Green iterates and the radial integral preserve real values. These are precisely the centered hypotheses needed before implementing the polynomial contact Gaussian in the full algebra.

The bare derivative of the positive-mark terminal displacement at u=0 is (L^d-I)^-1 J, and of the opposite one is -(L^e-I)^-1 J. Thus the bare action Hessian is

    H0=[ I+(L^d-I)^-1+(L^e-I)^-1 ] J.

This is the actual bare symmetric join Hessian of c700a384. It is uniformly bounded and invertible on the positive length corridor (in particular on proportional lengths), by diagonalizing the fixed hyperbolic L; as both lengths tend to infinity it converges to the fixed split-signature matrix (I-2P_s^bare)J. The small actual relative nonlinear derivative gives the uniform A_R0 resolvent perturbation bound O(tau with its maintained fixed constants) on the terminal response derivative, by subtracting the linear bare Green equation and absorbing the same contraction. The symmetric Hessian of the scalar (1) is consequently uniformly close to this bare H0 in A_R0. Higher derivatives on a sufficiently small fixed complex box are bounded; hence D_u S_rel(u) has a near-bare full-rank real linear part. No pure high derivative of the true stable/unstable physical chart is needed.

## 3. Opposite direction: stationary split target reference

Conversely fix two true ordinary d- and e-root references x,y in a common chart. The stationary opposite-mark M graph at v_*=y-x consists of these separately closed paths connected by the baseline translations at the two cuts (c700a384, section 3). Vary xi=xi_*+u and form the single M-clock relative Green equation around this fixed baseline graph. Again the baseline translations cancel upon subtraction, leaving only two impulses ±Ju at the marked edges, and w(0)=0 identically in the formal independent-date algebra.

The true envelope gradient is again x(u)+v-y(u), which equals the difference of the two relative seam displacements plus Ju. Its radial integral defines the centered scalar lift in exactly the same way. The weighted Green estimate with the union of the two distinguished dates, and the nonlinear truncation proof of cce2dd8c, give (2) for this lift as well. The bare Hessian is now the split inverse relation J H0^-1 J of c700a384; it is real symmetric split-signature and uniformly nondegenerate, and the same small relative Green perturbation bounds the actual scalar Hessian in fixed A_R0. The statements concern each actual local branch; they make no global enumeration assertion about the signed root-to-root correspondence.

## 4. Leading centered contact angle and exact discrete correction

For a fixed unit coordinate vector e in the translation Fourier grid, define the principal real contact angle

    phi_0,e(X,u)=2pi e·D_u S_rel(X,u).

It vanishes at u=0 identically, has A_R0 norm O(|u|) and projected tail O(e^-cR |u|), and its vector over all translation coordinates has the uniformly near-bare full-column-rank linearization just proved. The actual pure phase increment in the reconciled reference is

    phi_e(X,u)=2pi N[S_rel(X,u+e/N)-S_rel(X,u)].

Taylor in the fixed holomorphic parameter box gives exact decomposition

    phi_e=phi_0,e + delta_e,       ||delta_e||_R0 <= C/N,

with projected tail O(N^-1 exp(-cR)) from the same analytic derivative/tail estimates. This finite difference is valid whenever both shifted parameters stay in the fixed inner chart. Its correction delta_e does not vanish identically at u=0 in general; it must not be dropped. A finite polynomial contact weight L=N^(1-a') makes the binomial correction parameter L/N=N^-a'; handling that correction in the collective signed expansion requires the separate actual marked-word argument. The present theorem supplies the true centered leading phase and the uniform analytic correction, not its final collective cancellation.

Finally, every Poisson shift or smooth cutoff Fourier character at the anchor is exactly an integral character of the two distinguished actual seam coordinates, since xi_*=J^-1(y-x) and J is integral. Thus the anchor is external in the signed word estimate and never has to be represented by a global holomorphic periodic affine function. A local chart cover and exact ordinary deck convention still have to be maintained if the complete modular sum is assembled.

## 5. Scope

This supplies the pure centered phase and principal contact data assumed in the conditional polynomial-scale stationary alias theorem 8871df48 and the direct complex-centered Gaussian expansion of Half, after an actual valid joined/split reference regrouping. It uses no global irrational-axis modular substitution and no unsigned entropy estimate for the local action discrepancy. It does not construct that global regrouping of the original independently localized scalar histories, disintegrate actual feedback/history marks, or prove the signed cancellation of the zero alias. Both the literal W6 ratio and any chronological shifts still require their genuine operator comparisons. No native scalar J2 or weak Sine2 follows.

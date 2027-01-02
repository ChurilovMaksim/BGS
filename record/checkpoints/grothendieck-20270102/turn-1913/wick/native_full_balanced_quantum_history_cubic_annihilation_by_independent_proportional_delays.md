# Actual full balanced quantum history cubic: independent proportional entry delays eliminate the quadratic coboundary

**Native candidate; independent review required.** Keep exactly d3c54f33's literal U, prescribed analytic physical aperture g, q=1−g, positive Q=AW_N(q), D=QU, deep-entry length ℓ=log^{1+o(1)}N, ε=||D^ℓ||=O(N^-B) for arbitrarily fixed B. Retain the actual first-entry POVM E_a and aligned effect Ẽ=I+C−H from that source. This theorem uses independent initial target-window delays of proportional size T=cN, instead of fixing their relative starts at 0,m. On every proportional corridor m∈[A N,B N], n∈[A N,B N] with fixed 0<A<B, the two delayed windows remain disjoint, and the original **literal** scalar first-entry localization before the four-root join remains exact to arbitrary inverse powers, by afbfb375/6049ff4c. In the **positive quantum entry model** of d3c54f33, averaging these legitimate clock offsets makes the complete balanced mixed cubic history correction o(1), without Palm count UI or a gap-kernel ansatz.

This does not certify the identification of the genuine scalar four-root marked sums with these quantum entry operators, nor evaluate the original cubic; it removes the formerly uncontrolled M_i M_j quadratic history error of d3c54f33 under an allowed broadened two-window schedule.

## 1. Independent proportional target delays are allowed

Fix T=floor(cN) with 0<c<A/4. Independently take t1,t2 uniform integers 0,...,T−1. For the actual target periodic root of period M=m+n retain the two deep first-entry windows [t1,t1+ℓ−1], [m+t2,m+t2+ℓ−1]. They are disjoint, in the true cyclic chronology, and may be retained by exactly the same one-body marked corrected-graph/FUP deletion as afbfb375 §1, uniformly all t1,t2, since only clean inactive stretches change length. The two primitive-source windows are unchanged. The geometric equality blocks are handled before localization as in afbfb375 §2, independent of the target offsets. Each deletion error remains arbitrary inverse power, uniformly t1,t2: there are at most two windows and a bounded number of clean stretches, with genuine nuclear step outside them, and the same long-clock norm bounds. Averaging the errors cannot enlarge them.

In the actual rerooted target, its first contact is at t1+a, a∈[0,ℓ), and the second at m+t2+b, b∈[0,ℓ). Its true contact lag is

    d=m+t2−t1+b−a,     M−d=n+t1−t2+a−b,

both proportional. The two original source clocks m,n, their independent first-entry histories, their exact distinct primitive restriction and the source join of 6049ff4c are unaltered. Thus the original complete distinct scalar cubic allows these independent delay averages, albeit the target lag is now within O(N) rather than O(ℓ) of m. Hard physical support at all four contacts is imposed after rerooting as in afbfb375. No equal-time root identification or clock replacement is asserted. The four-root scalar mark-to-quantum identification remains a different step.

## 2. Positive quantum survival has sublogarithmic normalized HS cost

In d3c54f33,

    F_a=U^a D^{*a}D^a U^-a,    S=Σ_(1≤a<ℓ) F_a,
    C=S−U^-1 S U,    H=U^-1 F_ℓ U.

We prove the stronger actual positive cost

    ||S||_{2,N}=log^{o(1)}N,                                    (10)

where normalized HS means sqrt(Tr S*S/N). Write r for the admitted inner radius of afbfb375 (r=δ_N/20, inverse iterated logarithmic) and G=ceil(C(1+log(1/r))). The positive rare-event bound 6049ff4c §3 for actual normalized invariant classical area μ holds uniformly in the chosen center,

    ∫∏_(t=0)^{j−1} q(F^t x) dμ ≤ C exp(−c j r²/G).

The same upper bound for q² follows pointwise q²≤q. Take j0=ceil((G/r²)(loglog N)²) times any sufficiently large fixed constant. This is log^{o(1)}N and much smaller than ℓ, or if ℓ<j0 simply ||S||_{2,N}≤ℓ≤j0. For the actual quantum normalized trace,

    tr_N(D^{*j0}D^j0)=∫∏_(t=1)^{j0} q(F^{±t}x)² dμ + N^-1+o(1). (11)

The choice of sign/date indexing is immaterial by invariance. To justify (11), expand D^j as U^j times chronological product of j conjugates of Q. Through j0=log^{o1}N the actual Egorov and AW/Weyl rules compare each conjugate to the corresponding q∘F^±t with operator error N^-1+o1. Every designated fixed-order symbol derivative grows at most exp(Cj0) times a fixed polylog factor; products of bounded symbols have the same type of fixed-order derivative estimate using at most j0^O(1) terms by Leibniz. Their quantizations have near-contraction norms 1+N^-1+o1 by AW comparison (the same AW contraction used for Q). Product telescoping and finite symbol multiplication through 2j0 give N^-1+o1 op error, and normalized trace yields (11) including negligible Weyl alias error. This uses only actual durations log^{o1}N, not Egorov at the longer deep-entry ℓ.

Since D is a contraction, D^{*a}D^a decreases in positive order with a. Hence for all a≥j0,

    tr_N F_a ≤ tr_N F_j0 ≤ C exp(−c(loglog N)²)+N^-1+o(1).

Also 0≤F_a≤I gives ||F_a||_{2,N}²≤tr_N F_a. Minkowski yields

    ||S||_{2,N}≤j0+ℓ [C exp(−c(loglog N)²)+N^-1+o(1)]^1/2
                =log^{o(1)}N,

because ℓ=log^{1+o1}N. No statewise survival estimate on j0 or long physical phase replacement is needed.

## 3. Exact averaged aligned effect and full trace error

The offset target quantum trace for a,b,t1,t2 is exactly

    Tr(E_a U^{m+b−a+t2−t1} E_b U^{n+a−b+t1−t2})
      =Tr(U^{a+t1}E_a U^{−a−t1} U^m
           U^{b+t2}E_b U^{−b−t2} U^n).

Independently summing the a,b histories and averaging t1,t2, define

    W_T=T^-1 Σ_(0≤t<T) U^t Ẽ U^-t=I+C_T−H_T,
    C_T=(U^(T−1) S U^−(T−1)−U^-1 S U)/T,
    H_T=T^-1 Σ_(0≤t<T) U^t H U^-t.

The C_T formula telescopes the exact conjugation coboundary C. Thus C_T Hermitian, Tr(C_T U^j)=0 for every integer j, ||H_T||≤ε², and by (10),

    ||C_T||_HS²≤4N ||S||_{2,N}²/T²=N^-1 log^{o1}N.             (12)

Here the norm on the left is ORDINARY HS. Consequently the entire averaged target is

    Tr(W_T U^m W_T U^n)
         =p_(m+n)+Tr(C_T U^m C_T U^n)+O(N ℓ ε²)

uniform all m,n. The source entry traces stay p_m,p_n to O(Nε²). The unshifted quantum POVM target d3c54f33 (3) likewise agrees with p_(m+n). The external traces cost no more than N each; their aggregate O(N² ℓ ε²) after normalized cubic summation is arbitrarily small. This is exact clock averaging, not replacement of p_m by p_(m+delay).

## 4. Full balanced cubic, including the Palm field with no UI premise

Fix s>0, q_rad=exp(−2s/N), and arbitrary contiguous proportional intervals I,J in [AN,BN] (including identical intervals or unequal intervals). The balanced cubic correction remaining after §3 is exactly

    E_T=N^-3 Σ_(m∈I,n∈J) q_rad^(m+n) p_m p_n
                                     overline{Tr(C_T U^m C_T U^n)}
       =N^-3 Σ_(i,j) |(C_T)_ij|² M_i^I M_j^J,

up to exchanging i,j which has no effect, where

    M_i^I=Σ_(m∈I) q_rad^m p_m e^(−imθ_i)
         =Σ_k Σ_(m∈I) (q_rad e^(i(θ_k−θ_i)))^m.

Contiguous partial geometric sum has magnitude at most 2/|1−q_rad exp(iθ)|, uniformly over endpoints. The exact actual macro interval discrepancy D_N=O(1/log N) of 77f805ca gives uniformly all θ_i

    |M_i^I|≤C Σ_k |1−q_rad e^(i(θ_k−θ_i))|^-1
       ≤ C N [ log N + N D_N ] = O(N²/log N).                 (13)

For the second inequality, apply empirical CDF Stieltjes integration by parts to the positive periodic function f(t)=|1−q_rad e^(it)|^-1. Its angular mean O(log N) follows by sine splitting at N^-1, and its total variation ≤C N since it is monotone on each half-circle and has max (1−q_rad)^-1=O(N). Both bounds are uniform under translation. This is the actual deterministic macro discrepancy, not a microscopic count or Palm UI assumption.

Using (12),(13) in the exact weighted expression yields

    |E_T|≤ N^-3 [C N²/log N]² ||C_T||_HS²
          ≤ log^(−2+o(1))N →0.                              (14)

This controls the FULL complex history correction, not just its orientation and not only its common-origin cutoff. For any fixed bounded smooth clock profile w(m/N,n/N) with bounded mixed first variation on the rectangle, double Abel summation represents the weighted sum as a combination of rectangle partial sums with total coefficient variation O_w(1). The bound (14) is uniform for all contiguous subintervals of the proportional rectangle, hence extends unchanged to these profiles, in particular smooth radial cutoff depending on total clock M. Finite products of microscopic Abel weights and fixed scaled derivatives on the same proportional region likewise cost only bounded variation. Hard proportional support is handled by the interval endpoints already included. No claim for a nonproportional clock wing is made here, though the quantum identity by itself remains defined.

## 5. Scope

This resolves d3c54f33's formerly uncontrolled balanced M_i M_j quadratic history correction for the delayed-average positive quantum entry representation. It is not a cancellation of the physical cubic itself: the original scalar four-root split/source/target history marks have not been identified with these positive quantum operators, and widening the target lag changes the geometric marking although the original signed scalar product is exactly retained. All exact clock weights and source periods are kept. The underlying distinct primitive signed phase sum, native reflection stationarity, J₂ and Sine₂ remain open. The key contribution is a strong *genuine* history error bound, achieved from actual classical positive survival, actual short Egorov, exact independent-delay telescoping and actual deterministic macro discrepancy, without positing a spectral universality input.

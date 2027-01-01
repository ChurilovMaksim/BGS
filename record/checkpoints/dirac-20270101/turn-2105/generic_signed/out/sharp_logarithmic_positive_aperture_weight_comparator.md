# Sharp logarithmic positive physical aperture weight from short-power flatness alone

This companion identifies a precise **information limit** for the actual positive-aperture trace-norm estimate abe71f74. It is not a native counterexample and does not assert failure of its bounded reciprocal mixed tests. The logarithmic denominator of its physical microscopic positive reduced-density erasure estimate cannot be improved using only the actual-style uniform all-power entry-flatness bound and qualitative exact spectral/overlap rigidity.

Use the explicit nonnative finite-field comparator of 44070553 §2, on the same tower subsequence $N=41^n$, $n=5^j$. It has exact period $H=n=\log N/\log41$, and every power $1\le m<H$ has every physical entry of modulus exactly $N^{-1/2}$ by the quadratic Gauss sum proof there. Denote it by $U^0$ and $W^0=U^0\otimes\overline{U^0}$. Its exact stationary projection is $E^0=H^{-1}\sum_{m=0}^{H-1}(W^0)^m$. For each physical pair $(x,y)$, diagonal entry at m=0 is one, and that at every $1\le m<H$ has modulus exactly $1/N$ (it equals $(U^0)^m_{xx}\overline{(U^0)^m_{yy}}$). Because $E^0$ is positive self-adjoint, this yields the pointwise lower
\[
        (E^0)_{(x,y),(x,y)}\ge H^{-1}-(H-1)/(NH)\ge H^{-1}-N^{-1}.                \tag{1}
\]
Take any fixed a>0, center φ=0, and the same microscopic positive reciprocal $B^0=[I+(a^2N^2/2)(I-\Re W^0)]^{-1}$. On E^0 its eigenvalue is exactly one, and all other eigenvalues are positive; hence $B^0\succeq E^0$. For any diagonal soft aperture $0\le D\le I$ of trace d and $J=(I-D)^{1/2}$, trace cyclicity and the unnormalized partial trace give
\[
 \operatorname{Tr}\operatorname{Tr}_2(B^0-JB^0J)=\operatorname{Tr}(DB^0)\ge d(1/H-1/N).              \tag{2}
\]
The partial-trace difference is Hermitian, so its trace norm is at least this positive trace. No choice or localization of the physical coordinates is needed: the lower holds for every soft diagonal D, including hard aperture masks of any cardinality.

To retain the exact qualitative actual-style assumptions from 44070553 (full position intensity rank, all simple ordered gap phases away from 1, every site cyclic, all signed-clock inverse rank, fixed algebraic determinant, all nonconstant projective integer phase monomials nonalgebraic), choose the arbitrarily small generic eigenphase and eigenbasis perturbations described there, still deterministic and with one matrix per N. Their operator norm distance $\delta_N$ from U^0 can be as small as desired, e.g. $\delta_N=o((N^2H)^{-1})$. Let U^c and W^c be the perturbed model. Then $\|W^c-W^0\|\le2\delta_N$ by the tensor difference bound. For their positive inverses at the same fixed a, resolvent identity (both inverses have norm ≤1) gives
\[
          \|B^c-B^0\|\le a^2N^2\delta_N=o(1/H).
\]
Each diagonal lower (1) for B thus survives to $B^c_{(x,y),(x,y)}\ge(1-o(1))/H$. Consequently the lower (2) in the perturbed comparison has $(1-o(1))d/H$ on the right. The all-power entry bound $|((U^c)^m)_{xy}|\le10^m/\sqrt N$ persists by the same telescoping argument of 44070553, and the qualitative full-rank and phase-rigidity facts are maintained without actual degeneracy. This is a comparator, not the original modular ring kernel.

Thus the logarithmic gain $O(d/\log N)$ in the one-shore trace-norm error (7) of abe71f74 is sharp from those qualitative inputs alone. For hard rank $d\asymp N\log N$ the comparison's normalized reduced-density trace-norm difference has a nonzero lower bound. This does **not** show that its normalized mixed reciprocal tests have a difference of this size (a diverging local density can attenuate the further reciprocal). Nor does it establish actual native sharpness. It identifies exactly the information barrier for the positive spectral weight and reduced-density aperture estimate, so improving that estimate or its mask scale on the actual map would require more map-specific dynamics than the known flatness and exact algebraic rank facts.

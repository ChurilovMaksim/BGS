# Hard polynomial-strength contact localization and exact joined-target relabeling

**Native geometric and signed reduction (corrected ordinary convention).** Use the exact full relative one-grid coefficient ratio and mixed external lazy-walk algebra of Pair c47b5363 / General d1c7547f, the true near-bare cyclic Green equation of TRACE766/1524/1517, and Half c700a384's stationary geometry. We give (i) a signed hard *compact* Gevrey contact guard at polynomial near-Planck contact strength and (ii) an exact bijective reindexing of the surviving source-pair fibres by ordinary joined M-target roots, with exact stationary anchor and analytic relative branch. This does not evaluate the resulting stationary integral or automatically identify the original exceptional scalar histories. In particular literal W6 deck ratio is not dropped.

## 1. Polynomial contact strength and a true compact guard: signed, not unsigned

Let w=x-y+v on the torus, v=J k/N, for the two actual shifted postmark roots x,y and opposite ordinary Weyl labels. The corrected coefficient ratio has d_j=e(e_j·w)exp(r_j)-1, ||r_j||_{rho0}<=C/N, in the shifted independent-date relative algebra. With D=sum d_j d_j^#, define P=1-D/16=P0+Delta where

    P0(w)=3/4+(e(w_1)+e(-w_1)+e(w_2)+e(-w_2))/16,
    ||Delta||_{mixed}<=C/N.

The mixed norm uses external seam Fourier e(l·w) with weight exp(eta |l|_1), eta=c/√L, and relative full-date Wiener rho=N^-a, where L=N^(1-a') (integer part), 0<a'<a sufficiently small as in c47/d1c. The actual signed shifted trace bound has polynomial prefactor for these mixed marks; eta≫N^-1/2 and each external seam character is paid at its two actual terminal dates. For every fixed J the exact discrete divergence gives R_a (a=0,...,J) with mixed norm O((L/N)^a) up to the allowed fixed derivative/history factors. The exact complete signed twirl is reduced to P^L sum_{a<J} R_a plus O(N^-B) for every fixed B, taking J sufficiently large. We retain all these corrections.

Choose a real periodic Gevrey-s cutoff g_r(w), 0<=g_r<=1, equal 1 on |w|<=r and 0 outside |w|<2r in the chosen contact chart. We use s=6/5, r either a fixed sufficiently small radius or r=log^{-u}N (fixed u>0). Such cutoffs exist from the standard compact Gevrey bump (e^{-1/t^5} for t>0, normalized by overlapping bumps); its derivative estimates C^j(j!)^{6/5} follow by Cauchy at a fixed relative fraction of a complex neighborhood of each t>0 and maximizing t^{-j}exp(-c/t^5), with the rescaling r^{-j}. Periodization on a compact local chart preserves these bounds. Coordinatewise integration by parts and optimizing j give

    |g_hat(l)| <= C exp[-c (r |l|_1)^{1/s}],                              (1)

with harmless fixed powers of r^{-1} allowed. This is a genuine compact cutoff on real w, not a fictional analytic compact support function. Let g^tr be its Fourier truncation |l|_1<=N^K with K=5/4. The real uniform difference is exp[-N^{K/s-o(1)}], K/s=25/24>1, and its mixed external weighted moments of every fixed degree are bounded polylogarithmically: eta N^{K(1-1/s)}=N^{-(1-a')/2+5/24}=o(r^{1/s}). These statements follow directly from the absolute Fourier series and polynomial lattice point count. They also apply to 1-g^tr.

Expand P^L=(P0+Delta)^L through a fixed binomial order B0-1. From ||P0^t||_mixed<=C uniformly t<=L (the positive lazy Fourier law) and ||Delta||_mixed<=C/N, its tail mixed norm is at most

    C sum_{b>=B0} binom(L,b)(C/N)^b
       <= C' (CL/N)^B0 exp(CL/N),                                        (2)

which is arbitrarily algebraically small with fixed large B0. Multiplication by 1-g^tr costs only a subpower. The same applies in the presence of the exact R_a mixed factors by submultiplicativity.

For each b<B0 consider ONLY the finite seam function f_b=(1-g^tr)P0^{L-b}. On the real torus its sup is exp[-c L r²]+exp[-N^{K/s-o(1)}], since P0<=1-c r² wherever 1-g is nonzero and P0 in [1/2,1]. For its weighted external Fourier norm, split |l|_1<=N^sigma and the complement, with

    (1-a')/2 < sigma < 1/2.

The low part is bounded by the real sup times O(N^{2sigma}) exp(eta N^sigma), smaller than every inverse power of N. The inequality sigma-(1-a')/2 < 1-a' ensures Gaussian exterior damping beats the exponential weight. For the high part use any required fixed moment D:

    sum_{|l|>N^sigma} exp(eta|l|)|fhat_b(l)|
       <= N^{-D sigma} sum_l |l|^D exp(eta|l|)|fhat_b(l)|
       <= C_D polylog(N) N^{-D sigma} (1+L)^{D/2}.                        (3)

The last inequality is the exact convolution bound for the truncated Gevrey Fourier series and the lazy positive P0 law, using E |S_t|^D e^{eta|S_t|}<=C_D(1+t)^{D/2} for t<=L (exponential signs/mgf at eta+1/sqrt(1+t), as c47/d1c). Thus choose D so D(sigma-(1-a')/2) is as large as needed. The low and high estimates prove ||f_b||mixed<=N^-B for arbitrary fixed B. The binomial prefactor in the term f_b Delta^b costs at most (CL/N)^b, harmless. Together (2)-(3) prove the true signed removal of 1-g^tr multiplying P^L, and hence all retained correction terms.

Finally replace g^tr by the actual compact real cutoff g. The uniform error exp(-N^{25/24-o(1)}) beats the complete unsigned absolute coefficient bound exp(CN) in the proportional corridor, even after the finitely many label/clock powers and all retained R_a: their real sup is bounded by their mixed norms. This is the ONLY use of unsigned root mass here, paid by a strictly stronger exponential, not by N^-B. We obtain the hard supported corrected signed reduction

    (1/N) sum_{k,X,Y} C(k,X,Y) P^L sum_{a<J} R_a
     = (1/N) sum_{k,X,Y} C(k,X,Y) g_r(w) P^L sum_{a<J} R_a + O_D(N^-D).    (4)

This works at L=N^(1-a'), unlike using a fixed-strip power bound or imposing a hard cutoff directly during discrete divergence. If actual real history marks have been included through their legitimate many-touched finite Taylor expansion, apply the same bound to each finite differentiated word and mixed coefficient; no complex Wiener norm of the full growing history is asserted.

## 2. Source-pair fibre to ordinary joined target, exact branch bijection locally

Write the actual horizontal map on lifts F(X)=L0 X+g_tau(X) with L0 the maintained bare integer hyperbolic linear matrix, g_tau periodic and small fixed Lipschitz/analytic norm. (L0 here is not the contact strength L.) The real and fixed-strip relative cyclic Green equations are unique contractions on every proportional period, with uniformly bounded sup and l1 inverse; the bare kernels decay exponentially from a forced cut. All arguments below use lifts only to specify integer deck continuations; actual points are torus points. Keep every fixed-period root including imprimitive ones.

For a fixed label v and an admitted source branch pair satisfy

    F^m x=x+v,     F^n y=y-v            (on consistent continued lifts),
    w=x+v-y mod Z²,    |w|<2r.

Choose the small representative w. Concatenate the actual chronological m-segment from x and n-segment from y. At the first cut it has exact translation −w, because F of the last first-segment point is x+v=y+w; at the second cut translation +w, because F of the last second-segment point is y-v=x-w. The fixed integer winding data at these edges are the actually continued deck data. Thus this concatenation X is an exact M-root for a word with TWO opposite small translating impulses ±w. Remove these impulses using the actual cyclic relative Green inverse, solving for relative displacement of X in the unmarked M-deck. There is a unique actual ordinary fixed root Z of F^M on that deck, with sup displacement O(|w|) and local exponential tails from the two cuts. Let z0,z_m denote its two seam coordinates. The stationary label is exactly

    v_*(Z)=z_m-z0 mod Z²,
    delta=v-v_*(Z),   |delta|<=C|w|,                                    (5)

choosing the small continuing representative. Equation (5) follows from w=x+v-y and the uniform seam displacement bound.

Conversely, fix an ordinary M-root Z and a label with |delta| sufficiently small. Use the actual first segment (Z_0,...,Z_{m-1}) as reference for an independent m-cycle closed by translation -v*. At delta=0 this is exact. Change the translation by -delta and solve the period-m relative Green contraction; do the opposite +delta in the second, period-n segment. This produces the unique actual opposite-shifted source roots x(v,Z), y(v,Z) with same continued segment decks, depending analytically on delta on a fixed complex neighborhood and on the independent dates of Z in the fixed-strip algebra. Their displacements have sup O(|delta|), l1 O(|delta|), and localized date tails uniformly. There are no additional roots from such a local cyclic equation: uniqueness holds on the supplied winding data. On real Z the two relative solutions are the actual physical shifted branches.

For these reconstructed roots, w=delta+r_0^{(1)}-r_0^{(2)} in representatives and is O(delta). Removing ±w from their concatenation returns Z: the reference Z is precisely a solution of that relative equation, and the graph contraction gives uniqueness. Conversely the source pair originally mapped to Z is recovered by the two independent relative contractions at delta, since it solves exactly their winding/forcing equations with small displacement. This proves an exact two-way branch relabeling on the contact-supported fibres, not a counting equivalence or an approximate shadowing multiplicity. For fixed v, the retained targets are exactly those with the indicated local inverse meeting the original support condition g_r(w); they need not all be primitive. No multiplicity factor occurs. Any original primitive restriction or exact source marker can be pulled back by this inverse, but discontinuous arbitrary masks do not automatically become analytic relative marks.

## 3. Uniform stationary chart and affine anchor

At fixed reference Z, the bare derivative of w(delta) is M0=I+(L0^m-I)^-1+(L0^n-I)^-1, which equals I-2P_s+O(exp(-c min(m,n))) for the fixed bare stable projector. It is uniformly invertible. The relative Green Picard estimates give D_delta w = M0+O(tau) in fixed-strip analytic norm on a fixed smaller delta ball (Cauchy in delta, using the tiny derivative of g_tau; the bare real forced parts were solved exactly). Hence w determines delta locally uniquely with uniform inverse and bilipschitz comparison. This can also be proved directly by the contraction with M0 inverse; no global leaf regularity is needed. It follows that the support g_r(w)!=0 lies in |delta|<=Cr and a fixed centered stationary chart contains it for r sufficiently small. The actual stationary gradient is exactly x+v-y, by the prior exact ordinary envelope law; thus delta=0 is the unique stationary point in this centered chart. Its Hessian and determinant are the exact c700 expressions, not replaced by M0 except for nondegeneracy and analytic smallness.

On the finite torus label grid, v_* is the affine difference of the two actual target seam coordinates modulo the lattice. To use real lift coordinates, take a fixed finite Gevrey partition of unity in the seam torus, with supported local lifts and a uniform chart margin; the delta support fits each local chart. The target mask is pulled back only after reindexing and sums to one for each Z, so no weight or root is changed. The anchor in each chart is the exact affine lift, not a globally periodic real analytic angle. Aliases in the Weyl covector are exact two-seam external integer characters of v_* at quantized multiples, with the original ordinary sign/deck convention. This is compatible with the conditional Gevrey alias theorem8871; using it still requires the analytic centered phase/amplitude data and exact chart/cutoff handling, which are separate.

## 4. Scope of the resulting stationary problem

After (4) and this bijection the signed sum is over ordinary target Z and nearby grid labels v=v_*(Z)+delta, with original product of two corrected coefficients evaluated at the two uniquely split/translated roots and literally pulled-back contact/history marks. The exact ordinary critical pure phase is that of Z by c700, and the determinant ratio at delta=0 is the exact joined-Hessian factor. A relative analytic amplitude comparison including the actual vertical/feedback and deck ratios is still required, not inferred merely from the horizontal bijection. The lengthy corrected/literal W6 factors must not be dropped. The actual center and hard support now have the correct form for the centered Banach-valued stationary expansion43e5, near-bare Morse core, and discrete aliases; this theorem does not evaluate the leading or higher stationary coefficients with the histories. Equating any resulting complete twirl with the exceptional independently marked scalar source/target projection would be a further claim. Native J2=-4/3 and common-origin Sine2 are open.

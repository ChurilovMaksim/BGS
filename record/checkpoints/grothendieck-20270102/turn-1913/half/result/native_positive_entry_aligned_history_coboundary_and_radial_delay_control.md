# Actual positive local-entry alignment: exact history-delay coboundary and a vanishing two-radial-resolvent defect

**Native scope.** Use the original literal physical U_N and actual prescribed moving-ball analytic plateau of 7e21bfee/f0f0c22a. A positive anti-Wick no-hit contraction gives an exact first-entry POVM resolving the identity to arbitrary inverse powers, by genuine damped packet FUP. Aligning entry histories to their exit dates produces an exact one-step conjugation coboundary. The offset two-seam *quantum* target has a quadratic defect whose compact two-radial-resolvent normalized trace tends absolutely to zero. For the balanced mixed cubic with external p_m p_n we identify the exact residual spectral matrix, without claiming its vanishing. This is a genuine positive quantum entry representation, not an assertion that the scalar first-entry mask of the classical four-root split has already been identified with these operators.

## 1. Actual positive entrance maps and uniform hitting

Let g∈[0,1] be the actual analytic moving-ball bump, q=1−g the genuine deep no-hit symbol. Let Q=AW_N(q) be the actual positive anti-Wick contraction (the normalized coherent frame is tight, so 0≤Q≤I). Use the same physical aperture and original U. The actual guiding direct-damped FUP in f0f0c22a §4 gives a length-J_N=O(log N) word contraction for Op_N(q)U of norm ≤N^-β_N, for β_N=(log N)^-o(1), after weakening the exponent by a fixed factor. This is the actual already-damped packet proof. The ordinary Weyl-to-anti-Wick comparison there §3–4 is O(N^-1 polylog^C) in operator norm for the analytic mark class. The Weyl word and Q U word differ at length J_N by at most C J_N N^-1 polylog^C exp(C J_N N^-1 polylog^C), by the finite product telescope and the Weyl near-contraction. This is N^-1+o(1), negligible against N^-β_N (weaken the moving-hole exponent permanently to β_N<1/2). Thus the positive word D=Q U has ||D^J_N||≤N^(-β_N/2) for sufficiently large N after one further fixed exponent weakening. Choose ℓ a sufficiently large fixed multiple of β_N^-1 log N, rounded up. Then

    ||D^ℓ||≤ε_N=O(N^-B),  ℓ=(log N)^(1+o(1)),                 (1)

for any prescribed fixed B, by dividing into J_N blocks and one incomplete contraction. The same choice works uniformly in the moving center; this uses the actual strip estimates and uniform physical moving-hole input. In particular no extra assertion about the anti-Wick symbol's deep hole is needed; the comparison is over the logarithmic block before iteration.

Define

    G=(I−Q²)^(1/2),
    C_a=G U D^a, E_a=C_a* C_a, E=Σ_(0≤a<ℓ)E_a, 0≤E_a≤I.

Then E_a=D^{*a}(I−D*D)D^a and the exact positive telescope gives

    E=I−D^{*ℓ}D^ℓ.                                         (2)

Thus the full set of entry operators observes every vector, missing norm ≤ε_N². For every integer m, by trace norm and unitarity, |Σ_a Tr(C_a U^m C_a*)−p_m|≤N ε_N². Likewise for every m,n with M=m+n,

    Σ_(a,b)Tr[(C_b U^n C_a*)(C_a U^m C_b*)]
      =Tr(E U^m E U^n)=p_M+O(N ε_N²).                      (3)

This is the actual local positive quantum analogue of two separate entry windows; histories are encoded in the real operator C_a, not assumed independent or identified with the scalar orbit factors of afbfb375. The source traces use diagonal history blocks; the target two-date expression genuinely contains cross-history blocks.

## 2. Exact clock-offset alignment and the history coboundary

Fix a,b, let δ=b−a. The target offset m+δ,n−δ preserves total M. No ambiguity if a small clock becomes negative, since U is unitary; in the intended long corridor m,n≫ℓ all periods stay positive. Define aligned effects and survivals

    Ẽ_a=U^a E_a U^(−a), F_a=U^a D^{*a}D^a U^(−a), F_0=I,
    S=Σ_(1≤a<ℓ) F_a, C=S−U^-1 S U, H=U^-1 F_ℓ U.

All F_a are positive contractions, S Hermitian with ||S||≤ℓ−1, C Hermitian with ||C||≤2ℓ, and ||H||≤ε_N². Exact telescope now gives

    Ẽ_a=F_a−U^-1 F_(a+1)U, Ẽ=Σ Ẽ_a=I+C−H.              (4)

The extra C is precisely the translated entry-history mass not captured by treating all first entries as a single identical local mask. It is an actual conjugation coboundary, not assumed small in operator norm. Cyclicity and commutation of U with its powers imply Tr(C U^j)=0 for every integer j; trace alignment leaves the singleton p_j unchanged up to Nε_N².

For the target, exact reordering of actual operator factors gives

    Tr(E_a U^(m+b−a) E_b U^(n+a−b))=Tr(Ẽ_a U^m Ẽ_b U^n).

Summing all a,b yields

    Σ_(a,b)Tr(E_a U^(m+b−a) E_b U^(n+a−b))
       =Tr(Ẽ U^m Ẽ U^n)
       =p_M + Tr(C U^m C U^n) + O(N ℓ ε_N²),              (5)

uniformly all m,n. The two linear C terms separately vanish; all terms involving H are bounded in trace norm by N(2(1+2ℓ)ε_N²+ε_N^4). In comparison, the unshifted (3) has no quadratic defect. Thus the exact quantum offset problem is reduced to one Hermitian commutator-square mark, rather than a silent reindex of original source periods. This is not a proof of equality with the scalar four-root pulled histories of c9b1672b; that separate representation remains to be established.

## 3. Vanishing compact two-radial-resolvent trace of the quadratic defect

Use original eigenphases θ_i of U, any orthonormal basis including repetitions. The exact matrix identity in this basis is

    C_ij=(1−e^{i(θ_j−θ_i)}) S_ij.                            (6)

For z=e^(−s/N+i(Θ+2t/N)), with s>0, write R_z^+=Σ_(m≥1) z^m U^m=(I−zU)^−1−I. For any two probes z,w in fixed compact microscopic (s,t) sets sharing Θ, define

    D_N(z,w)=N^-2 Tr(C R_z^+ C R_w^+).                     (7)

Then E_Θ |D_N(z,w)|≤C_K ℓ² log(2N)/N=o(1), uniformly over those sets and for fixed compact scaled derivatives. Proof: put a_i(z)=|1−z e^{iθ_i}|. Since |z|≥1/2 and |z−w|=O_K(N^-1), while each a_i(z),a_i(w)≥c_K/N, the two denominators with the same i are uniformly comparable. Also |1−e^{i(θ_j−θ_i)}|≤2(a_i(z)+a_j(z)). Thus the product of the gap squared with the two eigenvalues' resolvent magnitudes is bounded by

    C_K (a_i(z)+a_j(z))²/(a_i(z)a_j(z))
       ≤ C'_K [a_i(z)^−1+a_j(z)^−1],

using a≤2 and a^-1≥1/2. Expanding (7) and using (6), the signed trace is absolutely bounded by this expression times |S_ij|². Each row or column squared ℓ²-mass of S is ≤||S||²≤ℓ². Therefore

    |D_N(z,w)|≤C_K ℓ² N^-2 Σ_i a_i(z)^−1.                   (8)

Averaging the one common uniform Θ gives the spectrum-independent translated integral bound ∫ |1−r e^{iθ}|^-1 dθ/(2π)≤C log(2/(1−r))=O_K(log N) for each i (split at |θ|≈1−r and use sine bounds). Each fixed scaled derivative of R_z^+ costs at most a fixed constant times a_i(z)^−1 by the same denominator lower bound and finite quotient derivatives, so the estimate persists. If compact suprema are needed, apply the analytic submean inequality in two microscopic probe variables on a slightly enlarged off-real compact to |D_N| and use Fubini; the pointwise average bound is uniform there. Multiplying by any common-origin cutoff indicator only decreases this absolute estimate. A fixed number of other factors bounded by N^o(1) on the cutoff is harmless. No pair-count UI or spectral-law hypothesis is used.

In particular the complete separate radial summation of the target operator difference (5)−(3), with N^-2 normalization, tends to zero in angular mean, despite having no pointwise small bound for Ẽ−I. The O(Nℓε²) error survives the double geometric sum of O(N²) terms because (1) may choose B arbitrarily large. This is a genuine small-history-delay cancellation at the unweighted target radial pair level.

For comparison an individual clock shift in a freely radial propagator has the exact polynomial identity (zU)^δ R_z−R_z=−Σ_(0≤j<δ)(zU)^j, R_z=(I−zU)^−1, δ≥0 (negative shifts use the corresponding negative short polynomial). If one takes the difference of two microscopic probes z,w, the two polynomials differ in norm by O_K(δ²/N) for |δ|≤ℓ via the elementary power telescope; at a single height their short boundary polynomial must be retained. This explains why a mere physical period relabel is not justified, even though genuine operator delay differences can be controlled.

## 4. Exact remaining defect in the balanced full cubic with external source traces

The extra scalar weights p_m p_n in the first mixed Abel cubic cannot be ignored in (8). Fix q_rad=e^(−2s/N), s>0, and let

    M_j=Σ_(m≥1) q_rad^m p_m exp(−i m θ_j),
    E_cub=N^-3 Σ_(m,n≥1) q_rad^(m+n) p_m p_n overline{Tr(C U^m C U^n)}.

The original physical source traces can either be kept exactly or replaced by their summed first-entry traces using (2); the error on the complete radial sums is negligible by choosing B large in (1). From the exact eigenbasis expansion, with no common-origin cutoff identity invoked,

    E_cub=N^-3 Σ_(i,j) |C_ij|² M_i M_j
         =N^-3 Σ_(i,j) |1−e^{i(θ_j−θ_i)}|² |S_ij|² M_i M_j.       (9)

Indeed Tr(C U^m C U^n)=Σ_(i,j)|C_ij|² e^{im θ_j+in θ_i}. The finite-N radial sums are absolutely convergent since |p_m|≤N. The small error term in (5), multiplied by |p_m p_n|≤N² and summed with radial weight, costs O(N² ℓ ε_N²) after N^-3 normalization, and hence is arbitrarily small. The sign of (9) is for the negative target; conjugating the whole mixed expression reverses its imaginary part.

Equation (9) is the precisely remaining centered history-phase correction in this positive quantum same-total-clock alignment. Note that M_i is a scalar field evaluated at the *original eigenangle* θ_i, involving its whole spectrum: M_i=Σ_k q_rad e^{i(θ_k−θ_i)}/[1−q_rad e^{i(θ_k−θ_i)}]. The estimate (8) used one shared uniform origin Θ and its two denominators at i,j. In (9) the extra independent k,l sums mean that the i−j gap no longer directly cancels those denominators. In particular (8), even with its compact cutoff and all fixed derivatives, does not bound (9). The crude symmetric positive kernel estimate gives only |E_cub|≤4ℓ² N^-3 Σ_i|M_i|², a Palm spectral-field moment not known to be small, and no claim that its imaginary part vanishes. Conditional local probe laws or signed pair transfer would be needed for that extra covariance. Also on a common-origin cutoff one cannot simply apply the full-origin clock-balanced reduction leading to (9); this is an identity of the complete balanced Abel sum. No arbitrary delay shift of true periodic roots, equality of the actual four-root K/histories with the entry operators, native first mixed loop closure, or J₂ conclusion follows.

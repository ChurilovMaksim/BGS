# Native uncorrected polynomial aperture root transfer in joint center-origin mean square

Keep exact 372b4edc small terminal mark comparison and the literal corrected graph root coefficients beta_m(x) (TRACE1496 convention). For positive periodic Gaussian f_c(x)=f_0(x-c), width δ=N^-γ, 0<γ<1/4, scale sup Wiener norm ≤1/2, let g_c=f_c² and C_c=Op(f_c)*Op(f_c), a_c=tr_N C_c~δ². For m in [C0 log N,BN], prove the new **uncorrected positive Gaussian mark** comparison

    ∫_(c∈T²) |Tr(C_c U^m) − Σ_(Fix F^m) beta_m(x) g_c(x)|² dc ≤ C_B.       (1)

Consequently after normalization by a_c N and bounded Fourier clock weights in this corridor, the joint spatial-center and common-origin squared L² error is O(N^-1 δ^-4)=o(1). Unlike higher Taylor compensation, here the geometric observable is the literal ordinary positive density g_c, without added complex history corrections. There is no assertion of relative QE at the polynomial physical width or pointwise-in-center error in (1). The auxiliary center averaging is a readout of the fixed dynamics, not a perturbation of U.

## 1. Improved full rectangular Weyl frame in the small independent-date algebra

Let A_m(k;R)=Σ beta_m(x)e(k·x)R(X) as in TRACE1493, with R∈A′_m at rho=.01. We claim, for some fixed a0>0,

    ||A_m(·;R)||_{ell²(exp(−a0|k|_1/√N))} ≤ C_B N ||R||_rho.              (2)

Here TRACE1493's rectangular Hilbert–Schmidt frame is retained but its penalty for each nonzero historical label is removed by TRACE1521's later chronological marked-word operator bound. For a history of integer labels l_j, peel the variable root mark M_(k+l0) and the immediately following E_N=(I⊗Jδ0)X_N into the fixed positive-radius inclusion of TRACE1493, leaving D=X_N (M_l{m−1}E_N ... M_l1 E_N), from radius zero to δ0. Take the last factor in HS norm O(√N exp(C|l1|/√N)); this follows from E_N's HS bound and M_l real displacement. For the other m−2 factors apply TRACE1521 (1) with exponent rho/2, valid all m≤BN and arbitrary labels. Then ||D||_HS≤C√N exp((rho/2)Σ_{j≠0}|l_j|) for sufficiently large N. Exact normalized guiding Weyl orthogonality and the fixed inclusion give the identical TRACE1493 weighted ℓ² bound CN times this factor and exp(C|l0|/√N), absorbed by exp(rho|l0|). For m≥C0 logN there are enough factors, and omitted vertical graph correction has weighted ℓ² at most O(√N exp(-c m)), uniformly in all historical labels (each real history word has modulus one). Increase C0 if necessary. Minkowski over the absolutely convergent history modes proves (2). All B fixed; the original TRACE1493 band 2N can be enlarged via the explicit conditioned-band telescope, or retain B≤2 for the canonical band.

## 2. Analytic terminal ratio at fixed N and collective remainder

The proof §§1–3 of 372b4edc gives corrected ratio 1+R_N(k) holomorphic in complex k/√N on any fixed sufficiently small polydisc |ζ|∞≤R0 (N fixed). Indeed v=Jζ/√N, so all complex base increments remain in the smaller fixed Banach ball, and the same coefficient sums and contractive periodization used there apply; rate and ribbon sums are O(|v|) and O(|v|²). The exact ratio combines those with e^{iπ k·w0−2πiN ΣC_j}. Thus in this polydisc R_N(√Nζ) is uniformly bounded in A′ and has R_N(0)=0, degree-one coefficients O(N^-1/2) because all phase corrections vanish to order two and relative amplitude is O(|v|). Expand

    R_N(√Nζ)=Σ_(|α|≥1) r_α ζ^α,
    ||r_α||_rho ≤ C R0^{-|α|}, and ||r_α||_rho ≤ C/√N for |α|=1.

A slightly smaller radius can be used to apply the Banach Cauchy estimate uniformly. These are Taylor coefficients in the external displacement, never in the literal quantum parameter h. The coefficient beta is the exact corrected graph feedback convention; no arbitrary-order analyticity of the literal W6 residual in h is assumed. The graph-to-W6 ratio is not used.

On |k|∞≤(R0/2)√N, exact 372b4edc gives Z_m(k)−A_m(k;1)=Σ r_α-marked A_m(k;r_α)(k/√N)^α. Use |ĝ_0(k)|≤C δ² exp(-c δ²|k|²) for the actual square Gaussian (convolution of two Gaussian coefficient families), and take the ℓ² norm after multiplying by ĝ. By (2), a term with degree b≥2 has bound

    C N ||r_α||_rho (R0/2)^{b−2}
       sup_k |ĝ_0(k)| (|k|∞/√N)² exp(a0|k|_1/(2√N))
    ≤ C ||r_α||_rho (R0/2)^{b−2}.

The supremum is O(1/N) by Gaussian optimization since δ√N→∞. Summing all multiindices is finite by Cauchy and geometric 2^-b. Degree-one terms give CN(C/√N)×O(δ/√N)=O(δ), smaller. Thus the collective Gaussian-weighted difference between translated and ordinary roots is O(1) in ℓ². For |k|∞>(R0/2)√N, bound p_m(k)=Tr(W_k U^m) by N, and A_m(k;1) by the full frame (2) rather than the old exp(.01|k|) bound; both Gaussian-weighted ℓ² tails are O(exp(-c N δ²)) up to polynomial factors. No need to bound translated ratio outside its small disk. Inside, actual TRACE1496 global ℓ² quantum versus Z_m(k) discrepancy O(1) on N² residues yields a Gaussian-weighted ℓ² discrepancy O(δ²); alternatively uniform per-mark O(1) costs O(δ). This proves

    Σ_k |ĝ_0(k)|² |Tr(W_k U^m)−A_m(k;1)|² ≤ C_B.

By exact Parseval over continuous spatial centers, this is (1) with Op(g_c) in place of C_c.

## 3. Exact positive physical Weyl aperture and normalization

Write c_k for the Fourier coefficients of f_0, with |c_k|≤Cδ² exp(-cδ²|k|²); f_c real. Exact ordinary integer Weyl multiplication gives C_c=Σ_k λ_k e(-k·c) W_k, λ_k=Σ_l c_l c_(k−l) exp(iπ Ω(l,k−l)/N). Therefore

    |λ_k−ĝ_0(k)| ≤ C N^-1 Σ_l |l||k−l| |c_l c_(k−l)|
                     ≤ C N^-1(1+δ²|k|²)exp(-c' δ²|k|²).

Complete the Gaussian square to obtain the second bound: summing l near k/2 costs O(δ^-2), moments cost O(δ^-2+|k|²), canceling prefactor δ⁴. Uniform upper bound is C/N. After center Parseval the difference trace squared is Σ_k |λ_k−ĝ_0(k)|² |Tr(W_kU^m)|²≤C, because each residue lift sum of squared Gaussian envelope is O(N^-2), and exact full guiding trace-square sum is N². This gives (1) by triangle inequality. Moreover λ_0=∫f_0²=ĝ_0(0)~δ² exactly (zero Weyl cocycle), and other trace contributions only occur on multiples of N, giving a_c−λ_0=O(δ² exp(-cδ²N²)) uniformly. Thus a_c~δ² with no normalization error at the stated scales. The positivity C_c≥0 and C_c≤I/4 holds exactly, independent of symbol approximations.

Finally for fixed B, angular Fourier Parseval and Fubini with centers give squared mean error ≤CN/(δ⁴N²)=C/(Nδ⁴). High tails of the actual positive scalar spectral measure use precisely the screened-cutoff estimate of 372b4edc, uniformly in c, and difference fields have negligible short exact modes. This extends the literal uncorrected positive mark representation to γ<1/4 in joint center/origin mean-square. A higher-order displacement-corrected mark can extend closer to the Planck width but is a different geometric observable. No positivity or variance estimate of the quantum spectral field is obtained from the approximation itself; actual microscopic signed root correlations and J₂ remain open.

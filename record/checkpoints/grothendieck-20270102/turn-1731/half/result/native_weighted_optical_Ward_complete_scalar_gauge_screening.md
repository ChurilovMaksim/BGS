# Complete native scalar gauge screening for a weighted two-height optical Ward test
Companion to f6428b1a (complete native swap screening) and f62ac0f6 (global two-height Ward PDE). This provides an exact positive optical multiplier that eliminates the remaining local mixed scalar Hilbert gauge **without any first-count UI**, at the cost of changing the test multiplier from the original F to a precisely specified local weighted F_C. It is not a proof of stationarity for that weighted test or for the original unweighted Gaussian derivative.

## 1. Statement and native observable
Keep actual C=AW(g) with 0≤C≤I, a=Tr C/N, r=aN and native relative QE as in f6428b1a. For b<c fixed positive, use the same normalized determinant test F=e^(b−c)|D_b/D_c|² and define the weighted positive Poisson, conjugate-Poisson fields
    P_s^C+i Q_s^C = Tr[C(I+2 R_s)]/r,
    P_s+i Q_s = Tr[I+2R_s]/N,
    F_C = exp(−∫_b^c P_s^C ds) ∈ (0,1].
In an eigenbasis of U this is a genuinely positive weighted spectral determinant modulus:
    F_C=e^(b−c) Π_j |(1−e^(−b/N+i(θ+θ_j)))/(1−e^(−c/N+i(θ+θ_j)))|^(2 C_jj/a).
All powers are real nonnegative, so there is no branch ambiguity or hidden sign. F_C is defined by the exact quantum operator C, not by an unsupported classical point mark. It is not claimed to be a literal finite-rank polynomial determinant.

Let W_C(θ)=E_γ [∂_φ² F(e^(iφ ww*)U)|_(φ=0)], w=C^1/2 γ/√r and the derivative is exactly that of 58524398. Then
    E_θ [(F_C/F) W_C] − E_θ W_I →0,                                 (1)
where W_I is the same full raw global Haar-Gaussian kernel (C=I). Thus this native weighted optical test converges to the global no-gauge PDE of f62ac0f6. The ratio F_C/F is not assumed bounded; the definition is the exact multiplied optical kernel with F_C in place of its original F factor, which is finite for every N because b,c>0.

## 2. Scalar fields, original-vs-weighted probe and exact angular cancellation
Write c_j=C_jj/a≥0. Relative QE gives (Σ(c_j−1)²/N)^1/2≤σ→0. By unit-intensity average of each Poisson kernel, and the bound |∂_s P_(s,j)|≤C_s P_(s,j) uniform for s in a fixed compact positive interval,
    E|P_s^C−P_s| + E|∂_s P_s^C−∂_s P_s| ≤ C σ.
This uses only the exact eigenbasis weights and no spacing/moment premise, also valid uniformly in s in such interval. F=e^(−∫ P_s ds), so E|F_C−F|≤C σ by the Lipschitz bound of exp(−x) on x≥0. Further the positive kernels P_(s,j) are pointwise uniformly comparable over s in these compact intervals. Hence
    F_C≤exp(−κ P_b^C), F_C≤exp(−κ P_c^C),
and analogous global bounds. All positive-field polynomials of fixed degree and first height derivatives multiplied by their own F are therefore uniformly bounded.

The exact Gaussian optical formula at C, divided by 2F, has scalar part
    |d_C|² + Re[(1+2r_c^C)d_C],
where r_s^C=Tr(C R_s)/r and d_C=r_b^C−r_c^C. Precisely as f62ac0f6, this equals
    (1/4)[(P_b^C)²−(P_c^C)²+(Q_b^C−Q_c^C)²−2Q_c^C(Q_b^C−Q_c^C)].
Now the **weighted** multiplier was chosen such that the exact identity
    ∂_θF_C=N F_C(Q_b^C−Q_c^C)
holds (differentiate the explicit weighted product, or integrate Cauchy–Riemann). Integrating by parts twice, the angular quadratic term becomes
    E F_C [3∂_θ Q_c^C−∂_θ Q_b^C]/N
      = E F_C [∂_b P_b^C−3∂_c P_c^C].
This has completely removed the local common imaginary field; no estimate on its logarithmic large tail is invoked. Every remaining scalar expression is uniformly bounded by the previous exponential damping. The positive-field L1 approximation and F_C−F→0 in probability now give scalar convergence to the corresponding global expression (continuous dependence on tight field vectors, followed by bounded convergence in probability for the damped products).

## 3. Complete swap and linear term, with changing multiplier
The exact remaining optical terms are
    Tr(C Δ C Δ*)/r² + 2 Re Tr(C R_c C Δ)/r² + Re Tr(C²Δ)/r².
By f6428b1a and 58524398, the first two reduce in root L1 to their global C=I versions; the third tends to zero in L1 for both the actual C and global I. Thus multiplying by F_C≤1 is allowed without changing this estimate.

For replacing F_C by F on global swap terms, the pointwise resolvent bound at positive heights yields
    |Tr(ΔΔ*)|/N² + |Tr(R_c Δ)|/N² + |Tr Δ|/N² ≤ C(P_b+P_c).
Indeed |R_s,j|²/N² ≤ C P_s,j/N and |Δ_j| is bounded by the sum of |R_b,j|,|R_c,j|; apply Cauchy or 2xy≤x²+y² pointwise. It remains to justify E |F_C−F|P_s→0 for s=b,c. On P_s^C<P_s/2, P_s≤2|P_s^C−P_s| has vanishing expectation by §2. On the complement, both F_C and F suppress P_s exponentially, so |F_C−F|P_s is uniformly bounded and tends to zero in probability (P_s is tight by exact mean one). This proves the claimed vanishing expected error without local pair UI. Combining with §2 proves (1).

## 4. Exact scope
The **full weighted optical observable** in (1) is now accurately reducible to the real two-height PDE of f62ac0f6, using native relative QE and the corresponding actual soft outer field readout. The test F_C is canonical for the aperture-weighted spectral linear statistic and requires no local imaginary-gauge uniform moment. In particular any proof that these weighted optical expectations tend to zero in actual dynamics would establish the same global two-height Ward PDE.

There is no established implication E W_C→0, nor E[(F_C/F)W_C]→0, from weak F_C−F equivalence. The unweighted signed local mixed scalar term may have large absolute Hilbert tails, and this result deliberately changes its multiplier to get exact angular cancellation. It is not asserted that the weighted expression is the second derivative of F_C as the underlying spectral weights C_jj change with U; that derivative would have additional terms. Hence this is a genuinely screened finite native target, not a stationarity proof, not a native sign theorem, and not a Sine₂/J₂ evaluation. 

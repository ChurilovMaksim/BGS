# Actual soft-return boundary L² improvement through Schur imaginary diagonal defect

**Native signed bound, not a plateau.** Combine the exact soft-return cusp and dimension-free L1 cap fef07, actual physical native short trace/discrepancy, and a nonnormal Schur comparison that costs only the aperture trace r, not dimension N. For k≈r=Na with the audited slow moving ball a≈δ² and J=O(logN), we obtain genuine complete soft boundary trace bounds

  sup_Θ |Tr S(e^-iΘ)^k| ≤ C N/log N,
  E_Θ |Tr S(e^-iΘ)^k|² ≤ C N√r/√log N.                         (1)

The latter improves the direct trivial sup times fef07 L1 by a logarithmic factor and applies to the actual induced occupation cross Gram's diagonal. It remains much larger than O(r) and is NOT Sine₂, J₂, or a full pair law. This result uses signed trace bounds in a complete contour, not a selected orbital mask or classical recurrence.

## 1. General nonnormal Schur imaginary spectrum comparison
For any C positive contraction on N and any unitary U with ρ((I−C)U)<1, the exact soft Cayley boundary is K=I−C+iH where H Hermitian. Exclude the finite U spectral angles (a uniform-origin null set). Choose a unitary Schur basis of K; write K' upper triangular with diagonal κ_j=x_j+i y_j, retaining algebraic multiplicity, and let C',H' be the corresponding unitary conjugates. For every strict LOWER entry,

  0=K'_{ij}=−C'_{ij}+i H'_{ij}, i>j.

Hermiticity then implies |H'_{ij}|=|C'_{ij}| for both off-diagonal triangles. On diagonal H'_{jj}=y_j, since I−C' has real diagonal. Hence the exact Frobenius defect is

  ||H'−diag(y_j)||²_HS = Σ_{i≠j}|C'_{ij}|² ≤ Tr C² ≤ r=Tr C.      (2)

For Hermitian H' and the real diagonal matrix diag(y), order their real eigenvalue lists h_j and y_j increasingly. Hermitian Hoffman--Wielandt in this case follows directly by diagonalizing H': ||H'−diag(y)||²_HS=Σ h_j²+Σ y_j²−2Σ_{i,j} h_i y_j |V_{ji}|², and the last sum is no larger than Σ h_j y_j in matching sorted order by the elementary rearrangement/Birkhoff inequality for the doubly stochastic weights |V_{ji}|². Therefore

 Σ_j |h_j−y_j|² ≤r.                                              (3)

This controls the imaginary eigenvalue list of the true nonnormal K with multiplicities; mere proximity of individual spectra to normal spectra would not control count multiplicities. Since every κ has 0≤Re κ≤1 (test its eigenvector on Re K), for t≥4, |κ|≥t implies |y|≥√(t²−1)≥.9t. For matched h with |h|<t/2, defect at least .4t follows. Thus

 #\{|κ|≥t\} ≤ #\{|h|≥t/2\}+C r/t².                            (4)

No eigenvector conditioning, density, or QE is needed for this general inequality.

## 2. Bound the Hermitian reciprocal spectrum count by actual original discrepancy
The exact soft induction identity has H=C^{1/2}[Σ_j cot((θ_j−Θ)/2) ψ_j ψ_j^*]C^{1/2}. For t≥4 split original eigenangle list into the near arc d(θ_j,Θ)≤C_0/t and complement (angles radians; choose absolute C_0 sufficiently large). The far cot operator compressed by C^{1/2} has norm ≤t/4 because C≤I; the near part has rank at most original near count n_U(Θ,C_0/t). Inertia/min--max for this Hermitian rank perturbation of a norm≤t/4 matrix gives #\{|h|≥t/2\}≤rank(near part), including both signs: the positive and negative eigenvalue counts outside norm bound are individually bounded by the positive and negative inertia of the near part, whose sum is its rank. If the requested arc covers the circle the count bound below is trivial by enlarging C_0. Thus pointwise

 #\{|κ|≥t\}≤ n_U(Θ,C_0/t)+C r/t².                             (5)

For the actual native U_N, TRACE113 gives |Tr U_N^j|≤Cρ^j for fixed ρ>1 all integers j≥1 in the scoped large-odd dimensions. Choose cutoff K=⌊c logN⌋ with c small; the classical Erdős--Turán angular discrepancy inequality gives uniform unnormalized arc discrepancy Δ_N≤C[N/K+Σ_{j≤K}|Tr U_N^j|/j]=C N/logN. This exact estimate is already applied to the literal same map in `pinned-compatible-surgery.md` § small traceless logarithm; no comparison map is needed here. Consequently n_U(Θ,C_0/t)≤C N/t+Δ_N and

 #\{|κ|≥t\}≤C(N/t+Δ_N+r/t²),             t≥4.                 (6)

In contrast to fef07's expected weak count Cr/t, this is a deterministic actual native cap; both estimates are useful together.

## 3. Combine deterministic count, actual cusp and exact expected baseline
Let ξ be actual boundary soft eigenvalues of S(z), algebraic multiplicity. fef07 gives the proved actual cusp 1−|ξ|≥c sin²(arg ξ/2)/J and weak Cayley count E #\{|κ|≥t\}≤Cr/t. For 0<ε≤c_1/J with c_1 sufficiently small fixed, any |ξ|≥1−ε has |1−ξ|≤C√(J ε); consequently its Cayley eigenvalue |κ|≥c'/√(J ε)≥4 (ξ=1 only at original finite U angles, null set). Thus by (6), deterministically

 N_boundary(ε):=#\{|ξ|≥1−ε\}≤C[N√(J ε)+Δ_N+r J ε].             (7)

The expected weak count instead yields E N_boundary(ε)≤Cr√(J ε). On all larger ε use N. Contractivity and the exact scalar layer-cake identity give for all k≥2

 |Tr S(z)^k|≤Σ |ξ|^k=∫_0^1 k(1−ε)^{k−1} N_boundary(ε) dε.

The integrals of sqrt ε and ε against this beta kernel are O(k^-1/2) and 1/(k+1), respectively. Splitting at c_1/J, (7) gives the full pointwise cap, valid for almost all Θ,

 |Tr S(z)^k|≤ C[N√(J/k)+Δ_N+r J/k]+N e^-c k/J.               (8)

The exact expected fef07 cap is C r√(J/k)+N e^-c k/J. Multiply them to obtain a genuine native integrated complete boundary L² bound for EVERY k≥2:

 E|Tr S(z)^k|²≤ C (r√(J/k)+N e^-c k/J)
                    (N√(J/k)+Δ_N+r J/k+N e^-c k/J).            (9)

For k≈r=N^{1-o(1)}, J=O(logN), Δ_N=O(N/logN), the second factor is O(N/logN) and the first O(√(r logN)). This proves (1), and Parseval transfers the same bound to the exact full quantum soft occupation diagonal cross Gram in f61f5c72. Cauchy--Schwarz also controls cross k,l individually by the geometric mean of (9), but not their signed values.

## 4. Sharpness frontier and exact scope
The companion abstract clustered scalar-soft comparator 66be8fee obeys the weak count, cusp (even with J=1), Gaussian occupation cap and macro discrepancy Δ_N=O(N/b), b chosen comparable to a logarithm. Its induced L²≥c N√r/b. Thus the power-scale L² obstruction persists even with these actual scalar types of bounds, and the logarithmic improvement (1) is near this logical frontier up to logs. No assertion of sharpness for the literal native map; its true signed action interference is extra information. This result is an actual improvement over the trivial |Tr S^k|≤N paired with fef07 L1. It is not a way to infer local second-moment UI, since (1) is still ≫r in the native range, and the soft fixed-target local process requires cross k,l information not merely diagonal form factors.

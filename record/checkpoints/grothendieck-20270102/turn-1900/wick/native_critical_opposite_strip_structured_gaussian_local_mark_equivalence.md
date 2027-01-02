# Critical-width opposite-strip structured Gaussian local mark equivalence

Native candidate; independent review required. Maintain actual hard physical aperture P of rank Na at inverse-iterated-log scale, actual relative QE and macro discrepancy of 77f805ca. Fix nonnegative compact smooth g with c_g=∫g/(2π)>0, and a fixed R>0. Sample J uniformly among actual eigenbasis indices, Θ independently uniformly. Set the **original critical resonance event**

    A_R={dist(θ_J−Θ−π,2πZ)≤ R a}.

Form B_J=P E_{θ_J,g}^{(a)} P and Π_J equal to P minus orthogonal projection q_J q_J* onto normalized Pe_J when nonzero. Draw independent standard complex Gaussian Γ, and form h_J=Π_J B_J^{1/2}Γ/||Π_J B_J^{1/2}Γ|| (arbitrary unit direction fallback at zero). This is root-independent conditional J, uses only actual native eigenvectors in the critical spectral neighborhood of the selected level, and is orthogonal to e_J. Let M_Θ be the sharp actual spectral projection in any fixed microscopic interval at Θ. Conditional on A_R, the local vector sqrt(N) M_Θ h_J can be coupled to a standard isotropic complex Gaussian vector on the actual local eigenspace M_Θ H with Euclidean error tending to zero in probability. The Gaussian may be drawn with standard conditional law given (Θ,J), hence independent marks on the actual local labels. This statement concerns Gaussian sums of projected eigenvectors, **not individual eigenvector Gaussianity**. No entire cot field or generator stationarity conclusion is asserted.

## 1. Conditional angular sampling and total Gaussian normalization

Exact root translation gives Pr(A_R | J)=R a/π for small a; hence J remains uniform given A_R. Macro discrepancy D_N=O(1/logN) also gives uniformly Θ, Pr(A_R|Θ)=R a/π+O(D_N), so the marginal root Θ conditioned on A_R has density 1+o(1) relative to Haar, uniformly.

Relative QE of 62959c7c/758071db supplies the time averaged aperture P_T=T^-1 Σ_{t<T} U^-t P U^t with ||P_T−aI||_{2,N}=aσ_N, σ_N=(logN)^-1/2+o(1). Since E_{θ,g}^{(a)} commutes with U, Tr B(θ)=Tr(P_T E_{θ,g}^{(a)}). Uniform angular discrepancy and integration by parts against the fixed-rescaled spectral profile give

    Tr E_{θ,g}^{(a)} = N a c_g + O(N D_N),     ||E_{θ,g}^{(a)}||_2=O(sqrt(Na)).

Therefore by HS Cauchy, uniformly θ,

    |Tr B(θ)−N a² c_g|≤C N a D_N+C N a σ_N sqrt(a)=o(Na²).

Compression to Π_J removes at most ||g||∞ from trace, so T_J=Tr(Π_J B_J Π_J)∼Na² c_g uniformly. The covariance of X_J=Π_J B_J^{1/2}Γ/sqrt(T_J) is S_J=Π_J B_J Π_J/T_J, trace 1 and op norm O((Na²)^-1). Exact complex Gaussian variance of ||X_J||² is Tr S_J²≤||S_J||=o(1), uniformly J. Thus ||X_J||→1 in probability also conditioned A_R.

## 2. Conditional local covariance at the original resonance scale

The separately frozen actual signed separated-pair flattening 175fbe96 proves

    E_Θ sup_|v|≤R || M_Θ [P E_{Θ+π+av,g}^{(a)} P−a c_g P] M_Θ ||_1 = o(a²).

Multiply the integrand by the conditional fraction of J in A_R (uniform O(a)), and divide by Pr A_R=Ra/π. Consequently

    E[ ||M_Θ(B_J−a c_g P) M_Θ||_1 | A_R ] = o(a²).             (1)

This genuinely samples the actual selected eigenvalue, even at critical width, not an independent continuous center. The relative QE diagonal bound implies the J-exception where ||Pe_J||²<a/2 has probability ≤4σ_N²=o(1), also conditioned A_R. On its complement, writing Q_J=q_J q_J*, we have

    E[1_good ||M_Θ q_J||² | A_R ]
      ≤ (2/a)/Pr(A_R) E_{Θ,J} ||M_Θ P e_J||²
      = O(1/(Na)),

because E_Θ rank M_Θ=O(1) exactly and E_{Θ,J}||M_Θ P e_J||²=E_Θ Tr(M_Θ P)/N=O(a/N) exactly. Thus ||M_Θ q_J||=o_p(a^K) on good indices conditioned A_R for each fixed K. Since B_J=P B_J P with bounded norm, compression difference

    ||M_Θ(Π_J B_J Π_J−B_J)M_Θ||_1
      ≤ 2||M_Θ q_J|| ||B_J q_J|| + ||B_J|| ||M_Θ q_J||²

is o_p(a²) there; bad indices have probability o(1). Combining (1), uniform T_J, and maintained fixed microscopic local relative QE a^-1 M_Θ P M_Θ−M_Θ→0 in trace norm in probability gives

    || N M_Θ S_J M_Θ−M_Θ ||_1 → 0

in conditional probability. The local relative QE statement remains valid after conditioning A_R since the relative marginal root density is 1+o(1).

## 3. Gaussian coupling and normalized vector

Conditional (Θ,J), sqrt(N) M_Θ X_J is an actual centered standard circular complex Gaussian with covariance K=N M_Θ S_J M_Θ. Couple it to the isotropic standard Gaussian Z on M_Θ H through the square root K^{1/2} on the actual local subspace; the expected conditional squared Euclidean difference is Tr(K^{1/2}−I)²≤||K−I||_1. This coupling exists even for singular K, by adding independent isotropic Gaussian in its kernel. Thus local difference goes to zero in conditional probability (truncate the conditional error at any small fixed threshold). Z norm is tight because the rank M_Θ has exact bounded mean, also conditioned A_R. In particular sqrt(N) M_Θ X_J is tight; dividing by ||X_J||→1 changes it by o_p(1). This proves the claimed local Gaussian comparison. The conditional law of Z given Θ,J is exactly standard isotropic, regardless of the covariance or rank.

The local process itself can still have arbitrary limiting configurations. The retained spectral marks in any fixed micro interval now match Gaussian probes even on the rare, actual, critical-width opposite strip. But comparison of the full cot secular field requires control of all exterior coordinates and their escaped mean gauge; and matching that field would still not prove the signed reflection invariance. No assertion of those additional steps or full BGS closure is made.

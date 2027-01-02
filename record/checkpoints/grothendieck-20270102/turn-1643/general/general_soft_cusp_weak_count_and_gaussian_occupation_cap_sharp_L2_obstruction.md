# Sharp obstruction: cusp, natural Gaussian occupation envelope and weak return count do not give boundary L²

**General abstract comparator for fef07 and soft induced occupation contour, not a native BGS counterexample.** There are simple-spectrum unitaries on N=41^n with uniform macro spectrum, vanishing short traces through a growing polylog b, and positive soft aperture C=aI at arbitrary slowly shrinking a, which obey exact soft relative QE, strong open damping, the stronger-than-native cusp and dimension-free weak-count theorem, and the natural occupation Gaussian coefficient cap. Nevertheless the induced full boundary trace L² is ≳N√r/b at k≈r=Na, arbitrarily larger than r. Thus no generic determinant ratio/seam, Hardy-space estimate from these caps, or interpolation of the exact first-intensity baseline can yield even O(r) L² without native signed central information.

Take b=41^k polylog with b→∞, d=N/b. Use the cyclic block comparator with very small distinct closing phases so the eigenangles form b equally spaced clusters, each containing d distinct angles within N^-3 of its center. For example eigenangles (2πl+ε_j)/b, l=0,...,b−1, j=1,...,d, 0<ε_j≤N^-3 distinct. Thus macro law tends Haar, Tr U^m=0 for b∤m, and |Tr U^m|=N(1+o1) for b|m on proportional clocks. Set any a=(logN)^-o(1)→0 with r=aN (or a=N^o(1) inverse-subpower satisfying the estimates below), C=aI. Relative QE of C and B=C(I−C) is identically exact, σ=0. A_o=(1−a)U has norm 1−a, true open gap. The occupation polynomial factorizes exactly

 F_m(w)=Tr([(1−a+aw)U]^m)=(1−a+aw)^m p_m.

For |w|=1, elementary binomial modulus gives |F_m(e^{iφ})|≤N exp(-c m a φ²) on principal angles (a≤1/2), the actual area-scale Gaussian envelope even with zero exceptional-state term. Its coefficients C_{m,j}=p_m binom(m,j)a^j(1−a)^{m−j} obey sup |C_{m,j}|≤C N/√(ma)=C√(N/a) for proportional m by the elementary maximum binomial mass bound; this is precisely the natural square-root induced coefficient cap after multiplying k/m in exact occupation cross Gram. All the finite soft Cayley, determinant and secular reflection identities hold identically; fef07 dimension-free weak count applies since it is an arbitrary C contraction theorem.

## Explicit cusp and L1 bound, with no observation-window penalty
For z=e^{-iΘ}, each soft return eigenvalue is s(t)=a e^{it}/(1−(1−a)e^{it}), t=θ_j−Θ. Write s=ρe^{iψ}. Since |a/s+(1−a)|=1, exact algebra gives

 (1−ρ)[(2−a)ρ+a]= 2(1−a)ρ(1−cosψ).

For ρ≥1/2 and a≤1/2 this implies 1−ρ≥c sin²(ψ/2); for ρ<1/2 the same bound follows trivially. This is stronger than the native J-denominator cusp. Moreover

 |s(t)|²=a²/[a²+2(1−a)(1−cos t)]≤(1+c t²/a²)^−1

on principal |t|≤π, so ∫ |s(t)|^k dt/(2π) ≤ C a/√k for k≥2 (rescale t/a, standard elementary Gaussian/Beta bound). Consequently

 E_Θ |Tr S(e^-iΘ)^k|≤ C N a/√k= C r/√k.

At k≈r this is O(√r), stronger than the native O(√(rJ)) boundary L1 cap.

## Coherent cluster produces large boundary L²
Fix any k≈r tending infinity. Around each of the b equally spaced cluster centers take disjoint origin arcs |Θ−center|≤c a/√k, c fixed sufficiently small. They are disjoint since b a/√k→0. For the d eigenangles in that cluster, |t|≤2c a/√k for all sufficiently large N, hence |s(t)|^k≥c_1>0 (exact denominator formula). Their arguments differ by O(N^-3/a): log derivative of s(t) is bounded by C/a on the real circle (denominator |1−(1−a)e^{it}|≥a), so the k-th powers' argument differences are O(k N^-3/a)=O(N^-2), uniformly. Thus the sum of these d terms has modulus≥c_2 d. All other cluster eigenangles have principal |t|≥c_3/b, so their total modulus ≤N(1+c/(a² b²))^-k/2=o(d), since k min(1,1/(a²b²))≫logN for the chosen slow a,b. The full boundary trace therefore has modulus at least c_4 d throughout every one of these b arcs. Integrating squared gives

 E_Θ |Tr S(e^-iΘ)^k|² ≥ c b (a/√k) d² = c N² a/(b√k) ≍ N√r/b,      (k≈r).

This exceeds r by factor N/(b√r)→∞, although actual analytic Gaussian phase cap, natural Fourier coefficient cap, cusp, dimension-free weak count and full L1 cap all hold with stronger constants than presently known for native. The same coherent cluster gives matching L1 lower order √r, showing first-intensity cap can be sharp simultaneously with excessive L². The fixed-target boundary local soft process also inherits original empty weak process with escaped intensity by the general soft induction theorem (or explicit s(t) local inverse).

The obstruction is not an arbitrary nonnormal perturbation artifact: S(z) here is normal. Nor is it due to a coarse macro-spectral density or early nonzero traces. Thus one cannot upgrade the abstract soft cusp/count framework to a universal pair/Hardy L² theorem without a truly additional signed native central-contour or return-channel interference mechanism. In the actual map the physical overlap observation and phase geometry are nontrivial extra structure, not represented by this scalar aperture; current scalar bounds derived from them do not by themselves exclude the displayed behavior.

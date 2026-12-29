# Ordinary trace-norm stability of full microscopic radial resolvents on all-Weyl ordered paths

Companion to `native_all_weyl_path_microscopic_operator_stability.md` SHA256 465fe678ec81eefba357c42bcecb11a22f1e9f53d23b63d96b3639d955961e8e. Retain the literal tower, all-Weyl path with centered H_N(s), total Wiener length A_N=o(sqrt(log N)), and same common origin X. In addition to its ordinary Hilbert--Schmidt estimate, the **full, not compactly windowed resolvent difference** satisfies
\[
 \int\sup_s\Vert R_s(X,z)-R_0(X,z)\Vert_1\,dX
                   \le C_z A_N/\sqrt{\log N}.                  \tag{1}
\]
Constants are uniform for z in any compact interval 0<z_1<=z<=z_2<infinity. This also applies to the all-odd fixed smooth growing-gauge corridor by its same instantaneous stripe estimate, with A_N replaced by B_N times the fixed symbol bound.

Write A_s(X)=N(e^{-2\pi iX}V_s-I), and define the continuously lifted complex radial log determinant increment
\[
 L_s(X;z_1,z_2)=-\int_{z_1}^{z_2}\operatorname{Tr}R_s(X,z)\,dz.
\]
Its exponential is exactly det(A_s-z_2 I)/det(A_s-z_1 I) since no root lies in the positive real resolvent half-axis. Then
\[
 \int\sup_s\big|L_s(X;z_1,z_2)-L_0(X;z_1,z_2)\big|\,dX
             \le C_{z_1,z_2} A_N/\sqrt{\log N}.                 \tag{2}
\]
Thus actual complex radial log derivative and finite radial-ratio increments are stable in absolute Haar-origin L¹, not just a bounded test of the microscopic point field. This is a relative comparison between the literal pin and its short ordered gauges, not a law or bound on the absolute logarithm of the pin.

**Proof.** At a.e. instantaneous parameter s, put a=a_N(s). The companion's actual normalized HS stripe square for H_N(s) at turn gaps <=c/log N is <=C a²/log N, and the total normalized HS square is <=a². For each X split the instantaneous unfolded phase labels into dyadic annuli P_j(X), j>=0: P_0 has |t|<1, P_j for j>=1 has 2^{j-1}<=|t|<2^j (include any half-open seam endpoint in the final truncated annulus). There are at most O(log N) nonempty annuli. Their origin-average ranks are <=C 2^j exactly by intensity. The actual resolvent commutes with every P_j and ||R_s P_j||op<=C_z 2^{-j} by the dissipative chord estimate.

For a block Z_{jl}=P_j R_s H_N(s) R_s P_l, rank is at most min(rank P_j, rank P_l), hence its expected rank is at most C 2^{min(j,l)}. The matrix expansion of its HS square uses only pairs of instantaneous eigenlabels whose two origin annuli meet. Their overlap measure is bounded by the smaller annulus length, at most C 2^{min(j,l)}/N. If m=max(j,l) with 2^m<=c N/(4 log N), then each such pair has circular turn gap <=2^(m+1)/N<=c/log N, so the normalized total square sum of the H entries available in that block is at most C a²/log N by the native stripe input. The two resolvent weights provide factors C_z 2^{-2j-2l}. Thus
\[
 \int\|Z_{jl}\|_{HS}^2dX\le
     C_z (a²/\log N)2^{\min(j,l)-2j-2l}
\]
in this region. For other dyadic pairs exactly the same bound holds without the 1/log N, using merely total normalized HS square <=a². Apply trace norm <=square-root(rank) times HS norm, then Cauchy in origin:
\[
 \int\|Z_{jl}\|_1dX\le
 C_z a\,2^{-\max(j,l)}
 \begin{cases}(\log N)^{-1/2},&2^{\max(j,l)}\le c N/(4\log N),\\
 1,&\text{otherwise}.
 \end{cases}
\]
There are 2m+1 nonnegative ordered pairs with max=m. Their weighted series sum_m (2m+1)2^-m is finite. The upper tail starting at 2^m≈N/log N costs O((log N)²/N), smaller than (log N)^-1/2. Sum the actual complete finite block decomposition and use the exact derivative R_s'=-i R_s H_N(s) e^{-2pi iX}V_s R_s; its trace norm equals that of R_s H_N(s) R_s. Therefore
\[
 \int\|R_s'\|_1dX\le C_z a_N(s)/\sqrt{\log N}.
\]
All chord constants are uniform on the stated compact positive z interval. Integrate the path variation inequality to prove (1), and integrate (1) in z using |Tr D|<=||D||_1 to get (2). All ranks may grow: only their origin expectations on deterministic annuli were used. This does not grant absolute logarithm bounds, any uniform integrability of count squares, the actual signed Heisenberg complement, or a BGS proof.

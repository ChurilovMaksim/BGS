# Small radial approach to the unit circle under actual all-Weyl ordered gauges

This is a quantitative refinement of `native_all_weyl_trace_resolvent_radial_stability.md` SHA256 3e91402788c3ee3cbad40f22e92108318aa5a111dcb5d905b7c1bd5d4ac5496a. Keep its actual native path, notation and assumptions. Uniformly for every 0<z<=1,
\[
 \int\sup_s\Vert R_s(X,z)-R_0(X,z)\Vert_1\,dX
                   \le C A_N/(z\sqrt{\log N}).
\]
Thus for any deterministic 0<z_N<=1,
\[
 \int\sup_s\left|L_s(X;z_N,1)-L_0(X;z_N,1)\right|\,dX
                   \le C A_N\log(1/z_N)/\sqrt{\log N}.
\]
In particular a genuinely shrinking microscopic radial coordinate is allowed whenever A_N log(1/z_N)=o(sqrt(log N)). The fixed-smooth all-odd version follows analogously, as in the companion. This is stability of a relative complex log-radial increment, not a bound on the absolute logarithm or the extreme exp(-N²) regulator.

**Proof.** At instantaneous parameter u, abbreviate a=a_N(u). Replace the earlier dyadic annular scales 2^j by z2^j: P_0 has unfolded distance <z, P_j for j>=1 has z2^{j-1}<=|t|<z2^j with the last seam truncated. The radius z is strictly positive and may be arbitrarily small. The dissipative chord estimate now gives ||R_u P_j||op<=C/(z2^j) with an absolute constant for 0<z<=1. Expected rank of P_j is at most C z2^j by exact origin intensity, even if this number is below one. For each dyadic block its overlap of origin annuli is at most C z2^{min(j,l)}/N. If z2^{max(j,l)}<=c N/(4 log N), all such pairs belong to the instantaneous log stripe. The preceding HS square calculation has the factor z^{-3} from four inverse resolvent weights and one annulus length. Multiplying its square root by the square root of the expected rank contributes z^{-1} in the trace-norm block estimate, giving C a 2^{-max(j,l)}/(z sqrt(log N)) in the near region and C a 2^{-max(j,l)}/z otherwise.

The near sum uses the convergent full series. For the far tail starting at z2^m≈N/log N, its weighted cost is at most C a log N log(N/z)/N. This is O(a/(z sqrt(log N))) uniformly since z log(N/z)=z log N+z log(1/z)<=log N+1. Therefore the integrated ordinary trace norm of the actual resolvent derivative is bounded by C a/(z sqrt(log N)) at all such positive z. Integrating path length gives the first assertion. Integrate over z in [z_N,1] and use |Tr D|<=||D||_1 to get the second, with no arbitrary phase choice (the ratio is defined by the exact continuous radial integral). No control of the singular endpoint z=0, nor any claim about unmarked canonical or higher moments, follows.

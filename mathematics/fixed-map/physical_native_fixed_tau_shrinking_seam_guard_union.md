# An unmarked high-pressure signed deletion *inside* the shrinking q-seam complement

**BGS-TRACE-839.**
This is a Boolean union of actual geometric orbit segments that hit a shrinking seam \(|q|_{\mathbb T}<N^{-2}\) in the original odd quantizer. The union is not anchored to a chosen time and has no multiplicity weight. It does not use a shrinking quantum coordinate opening. The alternating guard gives separated seam returns with intermediate visits near \(q=1/2\), not a contiguous dwell at the seam.

## 1. Large proper background opening and two exact guard choices

Use the radius-three Green-window coded register of [supporting proof](physical_native_fixed_tau_explicit_Green_window_pressure.md) and its independently certified adjacency lower \(5.813\). It is important to choose the real q lift interval **away from the seam under study**, so the proper *background* opening is fixed and its log gap is the one already proved. The local rule uses centered integer digits \(u_i\in\{-3,\ldots,3\}\) and the radius-three wired inequality of the Green-window note. With a center \(c\) such that \(4c\) is integer, put true winding digit \(d_i=u_i+4c\); exact Green deviation puts each q in \(c+(-1/2,1/2)\) with the published strict margin. The exact chosen phase \(j_{i+1}=d_i-j_i\bmod4\), \(k_i=(j_i-3j_{i+1}-d_i)/4\) is unchanged; all q's retain unique original deck lifts. The exact original folded-register bridge, large real-plane mask, proper trap, and local original-torus FUP therefore apply to each of the following two code choices on all band clocks.

1. **Zero guard:** take \(c=0\), and restrict the guard's letter to \((d_i,j_i)=(0,0)\). It is an exact stationary all-zero history at \((q,p)=(0,0)\), since the physical kick fixes q=0 and the linear map fixes the origin.
2. **Alternating guard:** take \(c=-1/4\), so the background open cut on the torus is q=1/4 and the true window uses \(d=u-1\). The physical kick fixes the two lines q=0 and q=1/2 exactly (both periodic bump factors and their first derivatives vanish there; the cosine derivative also vanishes). Thus the original physical map has the exact two-cycle
\[
             (0,-1/8)\longleftrightarrow(1/2,-3/8).
\]
In the real lift interval \((-3/4,1/4)\) its successive source points are \((0,7/8)\) and \((-1/2,-3/8)\). Its two folded edge types are
\[
             A=(d=-3,j=1,k=1),\qquad B=(d=1,j=0,k=-1).
\]
Indeed translating the first source q by 1 and applying the physical map produces \((-1/2,5/8)\), after which subtract k=1; the second edge needs no q translation and produces \((0,-1/8)\) before subtracting k=-1. The exact state rule forces alternation in any uninterrupted run of A/B letters. Their centered digits \(u=-2,+2\) are allowed by the radius-three rule, also when a sufficiently long zero-centered buffer is placed at either end. For any center \(|u|=2\) in such a run, neither adjacent digit has the same sign and magnitude 2, so upper signed contribution is bounded by \(2+4(r_0^2+r_0^3)<2.14\), \(r_0=3-2\sqrt2\), strictly below the allowed 2.82; centers of modulus at most one are always safe under that bound even with arbitrary permitted surrounding digits. Six centered zeros at a join keep the free prefix's ordinary padded Green rule untouched.

Define a guard as a run of \(r\) consecutive restricted edge types, with \(r\) the next even integer above \(A_*\log(1/h)\), where \(A_*>0\) is a large **fixed** constant chosen below. In the zero guard use the first restriction, and in the alternating guard use the union of types A and B (automatic alternation). Define the hard class to be **all** original rooted periodic points of the corresponding fixed background code with at least one such cyclic run. No condition on their phases is imposed and there is no division by the number of guards.

A guard forces actual shrinking-seam hits. Compare its true nonlinear reconstruction to the exact bi-infinite fixed-point or two-cycle code with the matching phase of the guard. On its central half, the nonlinear Dirichlet bound in the weighted register note gives q error at most \(C(.2)^{r/4-O(1)}\) (all \(d_i,j_i,j_{i+1}\) match in the interior). For sufficiently large fixed \(A_*\) this is \(o(N^{-2})\) uniformly. Thus the zero class occupies the seam throughout that central half. In the alternating class **consecutive** central dates are alternately within \(N^{-2}\) of q=0 and within \(N^{-2}\) of q=1/2. This class lies in the actual shrinking-seam complement and is not a contiguous protected q=0 dwell. The required time is \(A_*\log N+O(1)\), not a scale whose ratio to \(\log N\) tends to infinity.

## 2. Two true open gaps, neither for the shrinking seam

Let \(L_h=b_h E b_h\) be the exact background plane-register operator with the fixed wide analytic plateau. Let \(Z_h\) keep just the guard edges, and put \(Y_h=L_h-Z_h\) for all other edges. All these are fixed finite matrices of plane cut kernels, with \(\|Y_h\|\le C\) and \(\|Z_h\|_{\mathcal S_2}^2\le C h^{-1}\) by the exact one-step kernel magnitude and wide plateau. The entire background has, by its already checked compact-register/torus gap, constants \(c_1,B_1>0\) such that for **all** \(s\ge0\),
\[
             \|L_h^s\|\le C h^{-B_1}e^{-c_1s}.
\]
Indeed divide into complete \(O(\log(1/h))\)-length blocks with norm \(O(h^\gamma)\); the fixed one-step register norm pays only a polynomial leftover.

The *pure guard* register has a gap for the same reason, now with the fixed-phase-space trapped set a single point or a single two-cycle. To see precisely what operator is involved, let J exceed the fixed cylinder-window length. In any run made solely of guard edges, all states at least J dates from both ends are either the all-zero fixed window or one of the two alternating periodic windows. Its exact central operator is the one-state \(b_h V_{\rm pl}b_h\) (with original unit \(\zeta_N\)), or the two-state alternating composition of \(b_h\) and the two exact folded unitary plane branch edges. The contributions of the two ends are at most fixed \(C^{2J}\); this follows by inserting projections on the one/two central window states in the exact multiplication, since all other states are incompatible with the overlapping windows. For that pure plane operator every doubly bounded full path with the prescribed \(d,j\)'s gives the unique bounded solution of the true nonlinear recurrence; the fixed point or exact alternating two-cycle is such a solution. Its lifted components project injectively to the original actual torus, with disjoint small charts for the two phase points. The finite supported-escape and exact \(U_N\) compression arguments therefore give its own log gap (a point/two-point trap is uniformly porous). The large analytic plateau and trace interfaces are the same fixed ones. In particular there are constants independent of h such that
\[
             \|Z_h^s\|\le C h^{-B_0}e^{-c_0s}\qquad(s\ge0).
\]
Neither norm bound masks real q at scale \(N^{-2}\). The microscopic condition arose only from a finite register word plus exact nonlinear locality.

## 3. Cyclic run union: inclusion–exclusion with disjoint starts, complete signed trace

At cyclic start \(i\), mark that the preceding edge \(i-1\) is a non-guard edge, and the next \(r\) edges starting at \(i\) are guard edges. A word with at least one qualifying run has at least one such start, except for an all-guard cyclic word. The latter is handled by \(\operatorname{Tr}Z_h^m\), bounded via \(\|Z_h\|_{\mathcal S_2}^2\,\|Z_h^{m-2}\|\); the all-guard alternating case simply vanishes for odd m.

For the other words use the exact ordinary finite inclusion–exclusion over starts (each mark has an indicator depending only on the register history). A joint event for \(t\) selected starts is zero unless the cyclic spacing between consecutive starts is at least \(r+1\): a nearer start has its required preceding non-guard edge inside the previous prescribed guard. Thus each nonzero term is a genuine cyclic trace product of disjoint \(Y_hZ_h^r\) blocks and intervening unrestricted powers of \(L_h\) of total length \(m-t(r+1)\). This is before any absolute value; there is no per-history triangle. For at least one marked block, take two adjacent guard factors as a trace-class pair, paying \(\|Z_h^2\|_1\le\|Z_h\|_{\mathcal S_2}^2\le C h^{-1}\), and apply the displayed operator norms to the rest, including the shortened \(Z_h^{r-2}\). With \(c=\min(c_0,c_1)>0\), the absolute trace of the joint event is at most
\[
                C h^{-1}\exp[-c m+C't\log(1/h)] .
\]
The constant absorbs the fixed one-step \(Y_h\) norms, the two peeled guard dates, and at most one non-guard date per marked block. Since \(t\le m/(r+1)\), choose \(A_*>4C'/c\) and increasing it further for the seam-width requirement in §1, so the bound is \(O(e^{-c m/2})\) uniformly. The count of all allowed start subsets is at most
\[
 \sum_{t\le m/(r+1)}\binom mt
           \le \exp\big(O(m\log r/r)\big)=e^{o(m)}.
\]
Thus the summed inclusion–exclusion and the all-guard term are exponentially small. Trace cyclicity used here is legitimate on the plane register because every operator product has at least two Hilbert-Schmidt factors.

Finally transfer the analytic trace of this cyclic **union** to its original exact geometric root sum, term by term **once for the union**, using the wide unperiodized plane-plateau bridge. The admissible closed background histories already have unique correct original digits and no wrong-root errors; the union is just a subset. Its count is at most \(4\cdot7^m\), so the conservative \(e^{-10N}\) per-walk error gives total \(e^{-6N}\) on \(m\le7N/4\), independent of how many run occurrences a root has. Thus the genuinely signed original geometric contribution of either guard event satisfies
\[
   \left|\sum_{\substack{x\in\operatorname{Fix}(\Psi^m)\\
              \text{legal background and some cyclic guard}\\
              \text{hence a genuine shrinking-seam hit}}}
              \beta_{N,m}(x)\right|\le C e^{-c' N}
      \quad(5N/4\le m\le7N/4).
\]
This is an unmarked event and holds for every sufficiently large band clock, both parities.

## 4. Absolute-pressure lower in that same near-seam class

Place a qualifying guard at a chosen cut **only for the lower count**. Take an even guard length r. The zero guard keeps j=0; the alternating one starts with A at image j=1 and after an even run returns to j=1. Append six centered-zero digits so the radius-three digit state is the all-zero seed; the even padding preserves the current image whether its actual digit is 0 or −1. Take an arbitrary free prefix in the certified K3 strongly connected component. Return to the seed along a fixed path of length \(\le9\) and pad with more centered zeros so this part is exactly nine steps. Append two middle centered digits from \(\{-1,0,1\}\) to reset the image to the guard's beginning value (the resulting map is \(j\mapsto j+b-a\), covering every residue regardless of the center shift); finish with six centered zeros. This is a bounded overhead outside the guard and the two buffer regions make all edge windows legal as checked in §1. The even final buffer preserves j. Hence any canonical band length m admits at least \(c(5.813)^{m-r-O(1)}\) distinct rooted exact geometric points in its near-seam guard union; no excluding odd m or assuming primitive period only. The true reconstructed q states of each code fix the winding sector and hence its rooted contribution.

The absolute sum of these genuine terms is therefore at least
\[
  \exp\big((\log5.813-\tfrac12\log\lambda-\mathrm{tiny})m-O(\log N)\big),
\]
by the original exact Gaussian-cocycle modulus. The exponent is \(>.87872\) versus total unconstrained absolute pressure \(<.8814\), i.e. >99.6% of the **pressure exponent**. This is not >99.6% of absolute mass. In particular this result gives a large explicit signed exclusion contained in the shrinking-seam complement, but not the complete complement: roots that hit the thin seam via other excursion words may still carry most of its signed or absolute mass. No fixed-time filter or rank-one grid argument was substituted for those geometric coefficients.

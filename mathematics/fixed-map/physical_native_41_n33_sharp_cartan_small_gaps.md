# Sharp Cartan packing for short gaps in the native \(41^{33}\) spectrum

**Claim ID:** `BGS-TRACE-830`.

## Finite statement and scope

Take the original zero-character fixed-strength \(U_N=e^{iN10^{-80}A_N}M_N\) at \(N=41^{33}\) and put \(T=5N/41\). The [native first-return theorem](physical_native_41_n33_full_first_period_two_energy_gauges.md), BGS-TRACE-825, gives \(M_N^T=\omega I\) and
\[
  \delta:=1-\Re\!\left(\overline\omega\,N^{-1}\operatorname{Tr}U_N^T\right)<0.0751 .
\]
This is the only dynamical input. Use unfolded units, so the circle has length \(N\) and mean spacing one. Denote by \(G_N(R)\) the fraction of labelled consecutive cyclic gaps strictly shorter than \(R\); multiplicities are included. Let \(B_R\) be the indicator that there is a start in \([0,R)\) of a gap of length at least \(R\), for the same spectrum translated by a uniform circular origin. Then
\[
\begin{array}{c|c|c|c|c}
 R & G_N(R)\text{ (native)} & \mathbb E_{\rm CUE}G_N(R)
   & \mathbb E_{\rm origin}B_R & \mathbb E_{\rm CUE}B_R,\ \mathbb E_{\rm Sine_2}B_R\\ \hline
 1/2   & >0.42129 & <0.11317 & <0.289355 & >0.443415\\
 7/10  & >0.53297 & <0.26130 & <0.326921 & >0.517090
\end{array}
\]
Thus the discrepancies for the binary test exceed \(0.154060\) on an unfolded unit interval and \(0.190169\) on an interval of length \(1.4\), respectively. These are comparisons with ensemble expectations, not probability bounds on what a CUE sample can exhibit. This strengthens the finite conclusion in [BGS-TRACE-829](physical_native_41_n33_small_gaps_from_first_return.md). No new trace evaluations are used, and no sign of the physical canonical form factor or unconditional infinite-subsequence conclusion is asserted.

## Packing the full spectrum

Choose any \(\mu\) with \(\mu^T=\omega\), and write the eigenvalues after the common rotation \(\mu^{-1}\) as \(e^{2\pi i\theta_a}\). Put \(D=N/T=41/5\) and \(b_a=\arg e^{2\pi iT\theta_a}\in[-\pi,\pi)\). Then \(\delta=N^{-1}\sum_a(1-\cos b_a)\). Assign each point to the corresponding half-open Cartan cell of unfolded width \(D\), centred at \(Dk\) modulo \(N\).

Fix \(R\) from the table and set \(h=2\pi R/D\). Delete every label whose outgoing gap is shorter than \(R\). Exactly \(N(1-G_N(R))\) labels remain. Consecutive retained labels are at least \(R\) apart, because the arc from each retained label to the next includes the original outgoing gap of the first label. This argument also covers repeated eigenphases and the cyclic seam. In each cell, the retained arguments therefore have ordinary spacing at least \(h\) and number at most \(s=\lfloor D/R\rfloor+1\), where \(s=17\) for \(R=1/2\) and \(s=12\) for \(R=7/10\). The discarded labels have nonnegative costs.

For a fixed cell count \(m\ge2\), maximize \(\sum_i\cos b_i\) over the compact closed interval \([-\pi,\pi]\) with gaps at least \(h\). The closed interval suffices for an upper bound on the half-open cell. At a maximizer a slack neighboring gap \(b_{i+1}-b_i>h\) is impossible: if \(b_i<0\), move the whole left block slightly towards zero, otherwise move the whole right block slightly towards zero. Each such move preserves constraints and strictly increases the sum. Thus the extremizer is an arithmetic progression of step \(h\). For a progression centred at \(c\), the cosine sum is
\(\cos c\,\sin(mh/2)/\sin(h/2)\).
For \(1\le m\le s-1\) the amplitude is positive, so the maximum occurs at \(c=0\). The minimum cost per cell is
\[
 F_R(m)=m-\frac{\sin(mh/2)}{\sin(h/2)},\qquad 0\le m\le s-1.
\]
At the last allowed count \(m=s\), the amplitude is negative and \(|c|\le\pi-(s-1)h/2<\pi/2\). The cost is therefore at least \(s\). This handles the last count without extending the convexity argument past its valid interval.

The real function \(F_R\) is convex on \([0,s-1]\). Let \(\ell_{j,R}\) be its secant through the consecutive integer counts \(j,j+1\), using \(j=4\) for \(R=1/2\) and \(j=3\) for \(R=7/10\). For every integer count up to \(s-1\) this line is a lower bound. Its slope is
\[
  1-\frac{\cos((2j+1)h/4)}{\cos(h/4)}\in(0,1).
\]
Since \(F_R(j)<j\), it also lies below the cost at \(s\). Summing over the \(T\) cells gives the whole-spectrum inequality
\[
          \delta\ \ge\ D^{-1}\ell_{j,R}\!\left(D(1-G_N(R))\right).
\]
In these occupancy ranges the inequality is sharp as a geometric bound, without a claim of native attainment. For an integer total strictly between \(jT\) and \((j+1)T\), use centred step-\(R\) progressions with either \(j\) or \(j+1\) points per cell. Their intercell gaps exceed \(R\). Place all remaining labels at a central point of an odd-occupancy cell: each copy adds one zero gap, but no folded cost. This gives equality in the geometric inequality.

For each proposed upper threshold \(G_N(R)\le g\), first evaluate the increasing exact secant at \(D(1-g)\in(j,j+1)\), then bound the two ordinates from below. Their interpolation weights are nonnegative. For the latter bound, use \(3.14159<\pi\), monotonicity of \(1-\cos x\) for \(0\le x\le\pi\), and the lower Taylor polynomial \(x^2/2-x^4/24+x^6/720-x^8/40320\). With \(g=.42129\) and \(g=.53297\), the respective exact rational lower bounds for \(\delta\) exceed \(.07510263\) and \(.07510287\). Both contradict TRACE-825.

## CUE and Sine₂ comparison at the same radii

Use the finite CUE two-point kernel and the Sine₂ reference as in [BGS-TRACE-829](physical_native_41_n33_small_gaps_from_first_return.md). Their forward distinct-pair intensities at unfolded offset \(x\) are bounded above by \(1-(\sin(\pi x)/(\pi x))^2\); the bound is equality for Sine₂. The CUE claim follows from \(|N\sin(\pi x/N)|\le \pi |x|\) in the finite kernel. Each short consecutive gap is one forward distinct-label pair, so the expected CUE short-gap fraction is bounded by the intensity integral over \([0,R)\).

Set
\[
 Q(u)=1-u^2/6+u^4/120-u^6/5040,\qquad \pi_+=3.1416.
\]
On \(0\le u\le\pi_+ (7/10)<\sqrt6\), the alternating sine Taylor inequality yields \(\sin(u)/u\ge Q(u)>0\) (value at zero by continuity). Also \(Q'(u)\le u(-1/3+u^2/30)<0\) for \(u>0\). Thus the forward-pair integral at either radius is at most the rational quantity
\[
 I_R=\int_0^R\bigl(1-Q(\pi_+ x)^2\bigr)\,dx .
\]
Direct rational integration gives \(I_{1/2}<.11317\) and \(I_{7/10}<.26130\).

At most one start of a gap of length at least \(R\) lies in \([0,R)\). Hence \(B_R\) is a binary observable determined by the process on \([0,2R)\), and a uniform origin gives \(\mathbb E B_R=R(1-G_N(R))\). This includes coincident labelled points, of which only the last at a position can start a long gap. For Sine₂, the expected number of points in \([0,R)\) is \(R\). Subtracting the expected count of all forward pairs with distance \(<R\) and first point in \([0,R)\) gives \(\mathbb E_{\rm Sine_2} B_R\ge R(1-I_R)\). These inequalities give the table. As a second statistic, if \(A_N(R)\) counts ordered distinct-label circular pairs of distance \(<R\) divided by \(N\), then \(A_N(R)\ge2G_N(R)\) for \(N\ge3\), since distinct adjacency edges are distinct unordered label pairs. In particular at \(R=1/2\) the native \(A_N>.84258\) and the finite CUE expectation is \(<.22634\), an excess \(>.61624\).

These local comparisons are independent of any asymptotic inference. In particular they do not upgrade [BGS-TRACE-389](optimal_bounded_trace_revival_witness.md) on vanishing normalized linear-clock returns under full weak Sine₂ convergence. The [exact rational companion](../../computations/verification/replay_native_41_n33_sharp_cartan_small_gaps.py) verifies the scalar bounds and does not compute native eigenvalues or repeat TRACE-825.

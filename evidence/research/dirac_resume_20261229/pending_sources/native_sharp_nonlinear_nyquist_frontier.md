# The sharp nonlinear Heisenberg leakage frontier at positive critical defect

Use the unmarked g_m, D_N, squared tents V_N^(k) and chronological frames from the sharp-fold theorem. Unlike its optimal linear slope, the following determines the exact maximum at a whole interval of *positive* defect levels. No eigendata are averaged.

For k≥1 put n=2k+1, h_1=4 sin²(π/(2n)), and, for h in [0,h_1], put
$$
 f_k(h)=4\sin^2\!\left(n\arcsin(\sqrt{h}/2)\right).
$$
Extend this initial increasing branch by the constant 4 for h≥h_1, calling the resulting function Φ_k. There is a unique h_c in (0,h_1) satisfying
$$
 \Phi_k(h_c)-h_c\Phi_k'(h_c)=2, \qquad d_k=h_c/4.
$$
For k=0 use Φ_0(h)=min(h,4); the first-branch conclusions below hold for 0≤d≤1.

**Sharp frontier.** For any sequence of N-point spectra, including the literal odd-dimensional native sequence, with D_N→d finite, one has
$$
 \limsup V_N^{(k)}
 \le 16\max_{0\le t\le d}
   \left[(1/4+t/2)\Phi_k\!\left(\frac d{1/4+t/2}\right)-t\right].     \tag{1}
$$
In even dimension the same inequality holds **finitely** with d=D_N and without limsup. Throughout 0≤d≤d_k the maximum in (1) is at t=0, so that
$$
 \limsup V_N^{(k)}
       \le 16\sin^2\!\left((2k+1)\arcsin\sqrt d\right).                \tag{2}
$$
For each prescribed d in that interval the right side is attained on N=41^j by simple passive spectra preserving **exactly** the native determinant, eigenbasis and every complex short trace in a prescribed complete certified logarithmic prefix. In fact one such family at any 0≤d≤1 attains the displayed trigonometric expression for every fixed k simultaneously, whether or not that expression is the upper frontier for the other k. No sharpness above the stated corridor is claimed.

For the actual canonical reading k=1, put h_c for the unique root in (0,1) of h³−3h²+1=0, so d_1=h_c/4>1/8. Then
$$
 \limsup V_N\le16d(3-4d)^2\qquad (0\le d\le d_1).                    \tag{3}
$$
Consequently V_N→8/3 requires
$$
 \liminf D_N\ge \sin^2\!\left(\tfrac13\arcsin(1/\sqrt6)\right)
       =0.0195215335\ldots .                                         \tag{4}
$$
This strengthens 1/54 from the tangent inequality. It is the optimal lower threshold deducible from just the pair of scalars (D_N,V_N), even with all the protected native short data. It does not evaluate these scalars along the actual tower. At larger d, (1) still holds and in particular implies V_N^(k)≤16(1+d)+o(1) along bounded-defect sequences.

**1. Exact half-frame measure and the odd-clock correction.** Write l=floor(N/2), J=[0,l), I'=[l,N) in integer dates, and W_k=J union (kN+I'). All matrix entries in the following are in the true spectral basis. Let O denote orthogonal removal of the diagonal in Frobenius norm. Set B=O F(J), and let S be conjugation by diag(e^(2πi lθ_a)). With η_ab=e^(2πi l(θ_a−θ_b)), define a positive finite measure on [0,4],
$$
 \Lambda=\frac1N\sum_{a\ne b}|B_{ab}|^2\delta_{|1+\eta_{ab}|^2}.
$$
Put W=Λ([0,4]); write t for the unchanged total within-block chronological energy of J and I', i.e. (1/N) times the sum of |g_(s−j)|² over s≠j within either block. Then 0≤t≤D_N and
$$
 W=(l/N)(1-l/N)+\frac1N\sum_{s\ne j\in J}|g_{s-j}|^2
       \le 1/4+t/2.                                                   \tag{5}
$$
Indeed the whole frame of J has squared Frobenius norm l plus its chronological off-diagonal energy, and its coordinate diagonal is (l/N)Id. The upper block has at least as many occurrences of each within-block lag as the lower block. Equality in (5) holds for even N.

For even N=2l, O F([0,N))=(Id+S)B and O F(W_k)=(Id+S^(2k+1))B. Both complete N-date coordinate diagonals equal Id. Hence
$$
 D_N=\int h\,d\Lambda,\qquad
 t+2\!\sum_{r=1}^{N-1}\min(r/N,1-r/N)|g_{kN+r}|^2
   =\int 4\sin^2\!\left(n\arcsin(\sqrt h/2)\right)d\Lambda(h).       \tag{6}
$$
The second equality is just |1+η^n|² for odd n, expressed in terms of h=|1+η|², and the exact cross multiplicity of the sharp-fold theorem. It does not assume the pairs at the two halves are statistically independent. For k=0 the right integrand in (6) is simply h.

For odd N=2l+1, replace these equations (6) by additive errors bounded individually by C_k(sqrt(D_N/N)+1/N). To verify this without choosing any ambiguous half-angle on the torus, the upper block consists of a full translate of J and one extra last date. If U denotes conjugation by diag(e^(2πiθ_a)), then kN+l=(2k+1)l+k. The two corresponding translates of B have difference of Frobenius norm ≤2k: shifting the l-date interval by k cancels its common part and leaves at most 2k unit-norm rank-one terms, and projection O contracts. The omitted last date has norm ≤1. Thus the normalized sum for the first equality differs at matrix level by at most 1 before squaring and dividing by N; the second differs by ≤2k+1. The actual unnormalized sparse defect norm is at most (2k+1)sqrt(ND_N) by the earlier exact fold, regardless of parity. Difference of squares gives the announced errors. In particular both vanish along each finite-d subsequence. There is no replacement of the physical N by an even spectral dimension.

**2. The least concave majorant, all-defect bound and its sharp branch.** For 0≤θ≤π/(2n), h=4sin²θ, f_k=4sin²(nθ). Its derivative is n sin(2nθ)/sin(2θ), positive and strictly decreasing from n² to zero for n>1. Indeed the sign of its logarithmic derivative is that of (2nθ)cot(2nθ)−(2θ)cot(2θ)<0, since x cot x is strictly decreasing on (0,π). At the end of this branch f_k=4. The full trigonometric function never exceeds 4 and again equals 4 at h=4 since n is odd. The constant continuation therefore gives the least concave majorant on [0,4]; its further constant extension remains concave on the positive half line. For n=1 the original function is h on [0,4].

From the pointwise tent≤32 min(r/N,1−r/N), (6), and this majorant, one obtains V_N^(k)/16≤W Φ_k((∫h dΛ)/W)−t plus the odd errors. If d>0, extract a subsequence realizing the limsup with t and W convergent: W is bounded below asymptotically by d/4 since 0≤h≤4. If d=0 the preceding sharp linear bound is already enough. For a concave nonnegative Φ with Φ(0)=0, its perspective w Φ(d/w) is nondecreasing in w>0; this is also immediate by adjoining mass at zero before Jensen. Thus (5) gives (1), including also the exactly zero finite case. Above the first maximum the constant extension of Φ covers formally infeasible parameters without affecting validity. Since Φ≤4, (1) is ≤16(1+d).

For n>1, Φ(h)−hΦ'(h) strictly increases from zero to 4 on the first branch: its derivative in the interior is −hΦ''(h)>0. This proves existence and uniqueness of h_c. On 0≤t≤d with d≤h_c/4 the ratio x=d/(1/4+t/2) is ≤h_c; the derivative of the expression being maximized is (Φ(x)−xΦ'(x))/2−1≤0. Choose t=0 to get (2). For k=0 and d≤1 the same conclusion follows from Φ_0(x)=x there. At k=1, on 0≤h≤1 one has Φ_1(h)=h(3−h)^2, and the tangent-intercept condition reduces to 3h²−h³=1. The root is larger than 1/2 by monotonicity. For d in this branch 16d(3−4d)^2 is strictly increasing, so (4) follows by contradiction on a subsequence below that threshold (larger d or unbounded d cannot lower a liminf). This is an upper envelope for the real fixed map, not an actual lower bound absent a lower bound on V_N.

**3. Realization on odd native dimensions with exact short constraints.** In an even ideal array of M sites, take the actual angles in radians
$$x_j=2\pi j/M+(s/M)(-1)^j,\qquad 0\le j<M,\qquad d=\sin^2(s/2),\quad 0\le s\le\pi.$$
For d=1 choose s approaching π strictly from below. The phases are distinct for s<π. The normalized power sum vanishes unless m is divisible by M/2, by the M/2-fold rotation symmetry. At m=(2k+1)M/2 its modulus is exactly |sin((2k+1)s/2)|; at m=M it is |cos s|. These are exact scalar calculations including the alternating sign, not an independent-ensemble heuristic.

Fix N=41^j and a whole prescribed certified prefix |g_h^native|≤C N^(−beta) for h≤J0=O(log N), fixed 0<beta≤1/2. Set r0=41^floor((1−beta/2)j), and M=2r0(floor(N/(2r0))−1) for all large N. Then M is even, M/N→1, and r=N−M lies in [2r0,4r0). Install the even M-array and use r further labels on an r-clock as a reservoir. Rotate the whole family by a common angle of magnitude ≤π/N to set the actual determinant. Both the bulk and reservoir have exactly zero low traces up to J0 (eventually J0<min(M/2,r)). The normalized reservoir target for each low trace, after undoing the common phase, is therefore bounded by C N^(1−beta)/r=O(N^(−beta/2)). The sparse reservoir lemma proved in full in the companion sharp-fold theorem applies at this r (no divisibility assumption is needed on r): invert the exact real (mean shift, cos/sin/j) moment map at the r-clock, with derivative diag(1,1/2,…,1/2); displacements of size O(N^(−beta/2)) in the parameter vector have derivative o(1) as functions on that clock. Thus the fitted labels retain spacing ≥c/r, the sum of displacements is exactly zero in radians, and the bulk is unchanged. The full-rank deletion of any one reservoir column lets one avoid its finitely many possible coincidences with bulk sites. Use the actual eigenbasis with this simple spectrum.

On each block of O_k(N) Fourier indices the N-normalized contribution from all fitted reservoir labels has Euclidean norm O_k(sqrt(r/N))=o(1), by the separated sampling inequality in the same source. Thus all bounded-weight energies have the same limits as the M bulk labels alone, with their prefactor (M/N)^2→1. In the critical prefix the only nonvanishing bulk frequencies are M/2 and M for large N: the Fejér weights including both signs tend respectively to 1 and 0, so D_N→d. In the support of the k-th tent the sole possible bulk resonance for large N is (2k+1)M/2, with tent weight tending to 16. This gives V_N^(k)→16 sin²((2k+1)s/2) for *all* fixed k on the same sequence. In particular the defect d in (4) is attained at V_N→8/3 by these comparisons. This does not assert attainment by the actual nonlinear map or by a Sine pair law.

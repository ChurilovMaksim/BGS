# Exact proper-period displacement subgroup readout by cyclic broad difference-monitored native half-block transfers

**Registry:** BGS-TRACE-1972. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Actual raw fold, not a broad-gap theorem.** Literal odd N=41^n, τ=10^-80, actual physical one-copy Weyl adjoint Q=Ad U_N. Let k≥2 be a fixed integer and m=kh on a fixed positive Heisenberg band. The full positive absolute-character average over the proper-period displacement annihilator, equivalently the genuine signed sum of all W6 pair products whose structural displacement has period dividing h, admits the following finite actual operator readout. It is an exact k-block cyclic seam trace, with a simultaneous broad difference aperture on all successive chronological block differences, across at most N² moving centers. For k=2 the compatible twists are anti-periodic at the half clock. The fold retains all relative signed phases and no new randomization is inserted to estimate the designated unmarked pin.

## 1. Exact character and physical cut conventions

Use the integer Weyl cover conventions of TRACE522, TRACE502, TRACE1613 §5 and TRACE1763:
\[
 T=S^{\mathsf T},\quad R=T^{\mathsf T},\quad
 L=JTJ^{-1},\quad J(d_1,d_2)=(-d_2,d_1).
\]
The compatible characteristic group for m is Θ_m=ker(R^m−I:T²→T²), the ordinary dual of the structural root group G_m after the fixed integral symplectic coordinate relabeling J. Explicitly the winding index in the T-coordinate of v∈G_m is (T^m−I)J^{-1}v (for any lift), paired with a twist ξ by e(ξ·(T^m−I)J^{-1}v); an opposite sign convention just conjugates the characters. This is the exact Bloch Fourier readout in the physical W6 formula and TRACE502. Put A=T^h and P_k(A)=I+A+…+A^{k−1}. The annihilator of G_h in Θ_m is precisely
\[
                 \Theta^-_{k,h}=\ker P_k(R^h),
\]
since the windings of v∈G_h are P_k(A)n with n ranging over Z² as lifts of G_h vary. Also P_k(R^h)(R^h−I)=R^m−I, so every such characteristic is compatible at m. In particular k=2 gives (R^h+I)ξ=0. By exact character orthogonality the normalized mean
\[
   E_{k,h}=\mathbb E_{\xi\in\Theta^-_{k,h}}
                    |\operatorname{Tr}U_{N,m,\xi}|^2
       =\sum_{v\in G_h}\sum_{x\in G_m}
                    \beta_{N,m}(x+v)\overline{\beta_{N,m}(x)}
\tag{1}
\]
is the actual signed full-root pair sum, including all geometric repeats. No normalization beyond the uniform probability on Θ^- is present. The v=0 contribution is H_2=1+O(e^-cm) by TRACE1249. Thus E_{k,h}−H_2 is precisely the nonzero proper-period displacement signed mass; it is not the full distinct-orbit interference.

As in TRACE1613/1763 cut the step adjoint exponential at \(s_N=\lceil64\tau N\rceil\) in the finite support commutator generator, with uniform real-base operator error ε_N=2^{-s_N}. Write Q^c(s) for this polynomial at base s, Q^c=Q^c(0). For each nonzero possible cut entry from ordinary residue d to d', there is a unique allowed integer innovation n≡d'−Td mod N, with |n|∞≤9s_N and with each of the two T-adapted coordinates bounded by 16s_N. Uniqueness follows from 18s_N<N; any entry cancellation uses the same n for all surviving monomials. Its exact base phase relative to Q^c(0) is e(n·s) by the total commutator Fourier innovation identity of TRACE1763 §2. On compatible ξ the ordinary matrix return is the chronological product with s_t=R^{m−1−t}ξ; the terminal deck is zero (TRACE1613 §5, TRACE522). Thus every closed ordinary residue history has total scalar twist phase e(ξ·w), where w=Σ_{t=0}^{m−1} T^{m−1−t} n_t. Orthogonality in (1) retains exactly w∈P_k(A)Z², since P_k(A) is an invertible integer toral endomorphism with dual annihilator of ker P_k(R^h). Replacing all true steps by cut steps in this averaged trace costs at most N²mε_N(1+ε_N)^m.

## 2. Exact integer fold: all k cyclic block differences

Write d_{a,j}=d_{ah+j}, n_{a,j}=n_{ah+j}, 0≤a<k, 0≤j<h, and d_{a,h}=d_{a+1,0} with a cyclic. Put w_a=Σ_{j<h}T^{h−1−j}n_{a,j}; then w=Σ_a A^{k−1−a}w_a. The selection w∈P_k(A)Z² is equivalent to the existence of integer vectors K_a (with K_k=K_0) and q∈Z² satisfying
\[
                       K_{a+1}=A K_a+w_a-q .
\tag{2}
\]
Indeed if w=P_k(A)q, choose K_0=0 and iterate to obtain K_k=0, establishing existence in this direction; in the converse arbitrary K_0 gives w-P_k(A)q=(I−A^k)K_0∈P_k(A)Z² because I−A^k=(I−A)P_k(A). No uniqueness of K_a,q in (2) is needed.

Evolve K_{a,j+1}=T K_{a,j}+n_{a,j} from K_a. Then K_{a,h}=K_{a+1}+q. Define integer differences
\[
 r_{a,j}=K_{a+1,j}-K_{a,j},\qquad
 r_{a,j+1}=Tr_{a,j}+n_{a+1,j}-n_{a,j},\qquad
 r_{a,h}=r_{a+1,0}.
\tag{3}
\]
Viewed sequentially across a=0,…,k−1, j=0,…,h−1, these differences solve a single length-m closure recurrence with forcing bounded by 32s_N in both adapted components. This real periodic solution is unique by hyperbolicity; summing the stable geometric series from the past and unstable from the future gives bounds respectively 32s_N/(1−λ^-1), 32s_N/(λ−1). Both lie strictly within the adapted broad symmetric integer aperture
\[
        \mathcal G=\{u\in\mathbb Z^2:
               \max(|u_1+u_2/\sqrt2|,|u_1-u_2/\sqrt2|)
                          \le4096\tau N\}
\tag{4}
\]
for all sufficiently large N (including the ceiling in s_N). Use the equivalent fixed adapted coordinate convention of TRACE1613 for T; the same bounds obtain by the corresponding fixed relabeling. Here the displayed pair of eigen-coordinate linear forms is for T=(3,2;4,3). Each r sum over a is zero for each j by construction.

Let z_{a,j}=d_{a+1,j}−d_{a,j}−r_{a,j} mod N. From (3) and the true cut innovations, z_{a,j}=T^j z_{a,0} and z_{a,h}=z_{a+1,0}. Hence z_{a,j}=T^j A^a z for a single z=z_{0,0}∈(Z/N)² with P_k(A)z=0 mod N. We have proved that each selected cut history obeys all the broad difference constraints
\[
                   d_{a+1,j}-d_{a,j}\in T^j A^a z+\mathcal G\pmod N
              \quad(0\le a<k,\ 0\le j\le h).
\tag{5}
\]

Conversely suppose (5) holds for a z with P_k(A)z=0 and all actual cut entries of a closed seam history. Take the unique integer lifts r_{a,j}∈G of the indicated differences minus their centers. The aperture width is much smaller than N, hence uniqueness. Their congruence recurrence in (3) is an exact integer equality: both sides' difference lies in N Z² and has norm ≤(1+λ)4096τN+32s_N in the adapted coordinate norm, much smaller than the shortest nonzero N-lattice vector. At the seam the same centers and residues require r_{a,h}=r_{a+1,0} exactly. The sum R_j=Σ_a r_{a,j} follows the homogeneous real recurrence R_{j+1}=T R_j and R_h=R_0, so R_j=0. This last fact avoids any loss proportional to k in the aperture radius. Rebuild K_0=0, K_{a+1}=K_a+r_{a,0}, so K_k=0. Propagate each K block with n_{a,j}; differences along blocks follow (3) exactly. Thus q_a=K_{a,h}−K_{a+1,0} satisfies q_{a+1}−q_a=r_{a,h}−r_{a+1,0}=0. The common integer q_a yields (2) and w∈P_k(A)Z². Moreover r_{a,j} was the unique real periodic solution of (3), so z is uniquely determined by the cut history. This proves an exact once-counted fold; broad masks may overlap as sets of individual snapshots, but admissible whole paths do not overlap across centers.

## 3. Exact seam trace and what the physical broad difference issue is

On the ordinary k-copy Weyl coefficient space of dimension N^{2k}, let \(\mathcal P_{z,j}\) be the orthogonal projection implementing all k constraints (5) at step j, and let S be the cyclic leg permutation \(S(d_0,...,d_{k-1})=(d_1,...,d_0)\). Define
\[
 B_z=\mathcal P_{z,h} Q^{\otimes k}\mathcal P_{z,h-1}
                     \cdots Q^{\otimes k}\mathcal P_{z,0}.
\]
The same expression with Q^c is B_z^c. Closing the original one-copy m-trace requires the end tuple to equal S applied to the start tuple. Ordinary finite matrix multiplication and exactly the correspondence in §2 therefore give
\[
 \boxed{\quad
  E_{k,h}=\sum_{\substack{z\bmod N\\P_k(A)z=0}}
                  \operatorname{Tr}(S^{-1}B_z)
       + O_k(N^{2k+2}m\epsilon_N(1+\epsilon_N)^m).
 \quad}
\tag{6}
\]
For the cut product the corresponding identity is exact. To replace its steps, tensor telescoping gives kε_N(1+ε_N)^{k−1} per h-step, product error≤mε_N(1+ε_N)^m, trace penalty at most N^{2k}, and at most N² centers z. The original twist cut error was already bounded in §1. On the Heisenberg band and fixed k the resulting error is exponentially small in N. Formula (6) is a true physical raw signed sum with no exponentially many Fourier terms or independently marked phases. In particular k=2 has just the difference constraint between two Weyl trajectories (and its negative); z must satisfy (T^h+I)z=0 mod N, the seam is the swap involution, and the participating difference r_{0,j} itself is exactly anti-periodic at h. It is a mixed-sign row of the literal Q⊗Q, not a same-sign broad total obtained by illegally conjugating one copy.

At z=0 the scalar all-identity Weyl tuple is an exact surviving invariant of every true compression and the seam, contributing 1. At all z other than zero this scalar may be retained by overlapping snapshot masks, but a full scalar history need not correspond to their actual selected cut paths unless z=0; the once-counted fold proves that for the zero-innovation all-scalar history, r=0 and z=0. Nor may one replace the broad projector by a union of arbitrarily many narrow exact affine schedules and retain the same gap. The broad width is fixed in physical units, of order τN in residue units.

A rigorously controlled subfamily is the following. Choose, at every date, a predetermined exact first-coordinate difference residue for one pair of consecutive block tapes, and then any ordinary further subprojection implementing the remaining coordinate/aperture constraints. Work with the non-scalar complement of those two sign-class tapes tensored with any spectators; equivalently use the invariant projector onto I⊗I on the two selected tapes, tensored with the identity on the others, and restrict to that projector's complement, with all subprojections required to reduce it (ordinary diagonal residue subprojections do). The exact mixed-sign affine theorem TRACE1964 with r_+=r_-=1 has an O(1/log²N) two-edge norm gap on this complement; tensor spectators preserve it. Passing to each further subprojection is valid by loss comparison, not a monotonicity assertion about the norm of an oscillatory matrix product: for a trajectory with squared loss D across two edges, compare it to the larger hard-projected trajectory by the triangle inequality. Each larger-mask error is at most the corresponding small-mask error on the small trajectory plus the prefix norm difference, so its squared loss sum is ≤C D (fixed two edges). The known larger gap forces D≥c/log²N. Iterate disjoint triples to obtain contraction exp(−c'h/log²N) on that complement, for each fixed narrow residue calendar, regardless of the seam. The scalar projector mentioned above commutes with the true product and ordinary residue projections; when selecting a pair for k=2 it is just the total scalar line, and the seam preserves it. A disjoint library of at most exp(o(h/log²N)) such narrow calendared sectors in the exact cut fold has negligible non-scalar subtotal with the stated polynomial trace prefactors (using the true-versus-cut error separately for this selected library). At k>2 an arbitrary pair's spectator scalar space need not have the same seam action; the non-scalar trace bound remains valid whenever it is applied to an explicitly inserted input projector and bounded seam. No claim is made for arbitrary unions whose overlap requires more inclusion-exclusion than the prescribed cost.

The broad condition in (6) includes far more than these narrow calendars: already for k=2 the allowed first-coordinate difference interval has Θ(τN) residues, independently many choices at each date. The exact mixed-sign gap does not bound this operator. The earlier broad nonpair logarithmic trapped-packet obstruction TRACE1286, after permuting physical endpoints to interchange which signed sum is tested, also warns against inferring a fixed short-time gap merely from a broad difference condition: the literal product classical map acts on every physical endpoint by the same F, so its signed parallelogram example can be used in the difference monitor (each tape's endpoints assigned to the corresponding signed positions). This does not refute a polylog or longer genuine mixed-sign broad gap. The exact proper-period subgroup sum (1) is uncontrolled for h≈m/k fixed k; TRACE1901 handles sufficiently high repetition order by support-sensitive positive affinity without this issue. Formula (6) gives a new specifically cyclic difference-seam problem with true physical operators, not a proof of Sine₂, the pinned canonical V, or the full distinct-orbit residual. It identifies exactly where a new broad norm or signed seam cancellation theorem must act.

**Dependencies.** TRACE522/502 exact integer adjoint Bloch dictionary; TRACE1613/1763 quantitative uniform cut, innovation, and actual chronology; TRACE1249 full pressure normalization; TRACE1964 exact narrow affine mixed-sign gap only in the stated further subfamily; TRACE1286 broad short-time trapped packet warning, not a spectral-radius theorem. No external new result. Finite exact controls and narrow Lean kernels below verify the integer fold and algebra, not the native analytic gaps.

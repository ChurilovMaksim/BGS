# Uniform polynomial count of exceptional quantum observations by localized return

**Registry:** BGS-TRACE-2015. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** This gives a power saving in the relative number of exceptional singular values of the actual chronological observation, including all Weyl frequencies. The alphabet and tensor degrees may grow with the dimension. The proof does not estimate a single nonidentity word's separation from the identity. It uses positive localized trace overlaps, classical mixing, and ordinary native Weyl calculus. It does not claim that every exceptional vector is a physical permutation or charge-paired.

## Theorem

Use the actual one-body observation generators \(V_{j,N}\), chronological projections \(Q_{j,N}\), positive average \(T_N\), and true survival product \(S_N=Q_{2,N}Q_{1,N}Q_{0,N}\) from the [fixed-alphabet quantum bulk law](native_fixed_alphabet_quantum_regular_bulk_law.md). Let \(K\mid N\), with \(N\) odd and \(K\ge K_0\) as in the [native stable classical gap](native_finite_alphabet_stable_classical_pair_gap.md). Let \(0<q_*<1\) be a uniform upper bound for the unweighted *one-point* centered classical operator norm, obtained by taking functions of one factor in that pair theorem. All cosets are the actual admissible physical shifts, not replaced by zero. Write \(d_N=N^{p+q}\) for the observation dimension and \(\sigma=\min(1,(p+q)/2)\), \(p+q\ge1\).

There is \(b>0\), depending only on the literal map and \(q_*\), such that for any \(q_*^\sigma<\theta\le1\),
\[
 \frac{\operatorname{rank}\mathbf1_{[\theta,1]}(S_N^*S_N)}{d_N}
 \le \frac{\operatorname{rank}\mathbf1_{[\theta,1]}(T_N)}{d_N}
 \le C_\theta N^{-\kappa},\qquad \kappa=b\log(\theta/q_*^\sigma)>0. \tag{1}
\]
The bound holds for every sufficiently large odd \(N\), simultaneously for all \(K\mid N\), \(K\ge K_0\), all exact cosets and affine labels, and all indicated degrees, including degrees depending on \(N\). There is no nontrivial dimension-independent lower bound on \(\kappa\) as \(\theta\downarrow q_*^\sigma\). For the initial phase space of dimension \(d_N/K\), the relative upper bound is \(C_\theta K N^{-\kappa}\), which is a power saving at any fixed allowed \(K\). The theorem controls an exceptional **fraction**, not the largest nonpermutation singular value.

## 1. Uniform ordinary Weyl estimates up to a short logarithmic time

Write \(\tau_N=N^{-1}\operatorname{Tr}\), \(\|B\|_{2,N}^2=\tau_N(B^*B)\), and let \(A_N(f)\) be ordinary one-body Weyl quantization. For each discrete letter \(\ell=(j,m)\), let \(C_\ell=V_{j,N}^m\) and \(F_\ell\) its actual coset-adjusted classical map with time \(m/K\). The collection of all letters, coset parameters, and inverses has derivatives bounded uniformly at every fixed order: each is a bounded-length composition of the same smooth native kicks, their inverses, and compactly parametrized translations. For a sequence \(w\) of \(t\) independent letters, with uniform law \(1/(3K)\) per letter, let \(C_w,F_w\) be their matching unitary and classical word. Composition and pullback order are paired consistently; changing the convention reverses the order of the independent letters and gives the same averaged estimates.

Only finite smooth seminorms are needed. For some fixed sufficiently large integer \(J\), \(B>1\), and \(C\), uniformly in letters and parameters,
\[
 \|C_w A_N(f)C_w^*-A_N(f\circ F_w)\|_{2,N}
     \le C N^{-2} B^t\|f\|_{C^J},\qquad
 \|f\circ F_w\|_{C^j}\le B_j^t\|f\|_{C^j}\quad(0\le j\le J).
 \tag{2}
\]
Indeed, use the *individual* true finite-shift comparison in [TRACE-1932 §2, (8)–(10)](native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md): the one-step sine/Duhamel error in normalized HS is \(C N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}})\), for instance \(a=3>1\) in one body. The separate continuous-time quadrature is not taken. A fixed number of preceding exact translations simply acts isometrically on each Sobolev norm. The chain rule and compact parameter ranges give the second inequality for each needed order. Telescoping the first one-step estimate over \(t\) letters uses the unitarity of every quantum conjugation and smooth classical derivative bounds; absorb the geometric sum into a larger \(B^t\). No \(K\)- or tensor-degree-dependent constant occurs.

Two elementary fixed-symbol estimates will be used with their seminorms displayed. For a smooth \(f\) put \(A_s(f)=\sum_{k\in\mathbb Z^2}(1+|k|)^s|\widehat f(k)|\). Then \(A_s(f)\le C_s\|f\|_{C^{s+4}}\) for integer \(s\ge0\), by integration by parts. The exact ordinary Weyl product phase for integer lifts and \(|e^{iu}-1|\le |u|\) give
\[
 \|A_N(f)\|_{\rm op}\le A_0(f),\qquad
 \|A_N(f)A_N(g)-A_N(fg)\|_{\rm op}\le C N^{-1}A_1(f)A_1(g).
 \tag{3}
\]
This bound sums all integer Fourier labels absolutely; residue aliases retain unit phases and need not be discarded. Also \(|\tau_N(A_N(f))-\int f|\le C N^{-1} A_1(f)\), since only labels in \(N\mathbb Z^2\) can have nonzero trace. In particular
\[
 |\tau_N(A_N(f)A_N(g))-\textstyle\int fg|
     \le C N^{-1}\|f\|_{C^5}\|g\|_{C^5}.                            \tag{4}
\]
Here \(A_1(fg)\le A_1(f)A_1(g)\) by convolution and an inessential norm constant. These are one-body estimates for arbitrary \(N\)-dependent smooth inputs with the displayed norms retained.

## 2. A cubic partition and the return inequality

Take scale \(\delta=1/L\) for an integer \(L\ge4\). Choose \(O(\delta^{-2})\) nonnegative smooth real functions \(a_i\), supported in sets of diameter \(C\delta\), uniformly bounded with fixed overlap, such that \(\sum_i a_i^3=1\) and \(\|a_i\|_{C^s}\le C_s\delta^{-s}\) for every fixed \(s\). For example translate and periodize a fixed nonnegative smooth cutoff on the mesh, equal to one on the half-size central square, whose supports cover with bounded overlap. Divide each translated cutoff by the cube root of the sum of their cubes; the denominator is bounded above and bounded away from zero and its derivatives have the same scaling. Put \(A_i=A_N(a_i)=A_i^*\), \(b_i=a_i^2\). By finite overlap, \(\sum_i\int a_i^2=O(1)\), \(\sum_i\int b_i^2=O(1)\), and \(\sum_i(\int b_i)^2=O(\delta^2)\).

There are fixed finite \(A,C\) such that, provided \(N^{-1}\delta^{-A}\le1\), every word obeys
\[
 |\tau_N(C_w)|^2
  \le C\sum_i\int b_i(x)b_i(F_w x)\,dx
                + C N^{-1} B^t \delta^{-A}.                          \tag{5}
\]
Here and below constants and the finite exponent \(A\) may be increased independently of \(K,t,N,p,q\). We give the localization mechanism in detail. By (3) and \(\sum a_i^3=1\),
\(\|\sum_i A_i^3-I\|_{\rm op}\le C N^{-1}\delta^{-A}\); by (4), \(\sum_i\|A_i\|_{2,N}^2\le C+C N^{-1}\delta^{-A}\). Insert the first identity in \(\tau_N(C_w)\) and use cyclicity and Hilbert–Schmidt Cauchy–Schwarz:
\[
 |\tau_N(C_w)| \le C N^{-1}\delta^{-A}
   +\left(\sum_i\|A_i\|_{2,N}^2\right)^{1/2}
    \left(\sum_i\|A_i C_w A_i\|_{2,N}^2\right)^{1/2}.                 \tag{6}
\]
The cubic decomposition is essential here: it supplies the first factor of bounded size without losing the number of cells.

The summands in the last square factor are exactly
\(\tau_N(A_i^2 C_w A_i^2 C_w^*)\). Replace each \(A_i^2\) by \(A_N(b_i)\) using (3). The error per cell is bounded by \(C N^{-1}\delta^{-A_1}\) with a fixed exponent: each defect is \(O(N^{-1}\|a_i\|_{C^5}^2)\), the unreplaced factors have operator norms \(\le A_0(a_i)^2+A_0(b_i)\), and \(\|C_w\|=1\). Replace \(C_w A_N(b_i)C_w^*\) by \(A_N(b_i\circ F_w)\) using (2) and normalized HS Cauchy–Schwarz with \(A_N(b_i)\). Finally apply (4) and the uniform smooth composition bound. The total error after summing the \(O(\delta^{-2})\) cells is \(C N^{-1}B^t\delta^{-A}\) for some fixed \(A\). All seminorms used are finite-order; e.g. choose \(J\ge8\), then enlarge \(A\) to exceed the sum of the finitely many derivative exponents and the grid dimension in each bound. Squaring (6), using \((u+v)^2\le2u^2+2v^2\) and \(N^{-1}\delta^{-A}\le1\), proves (5).

## 3. Averaging over the true discrete words

Let \(P_{\rm cl}\) be the actual one-body unweighted classical subgroup average for the chosen \(K,\xi_N\). Independence of the \(t\) letters makes the expected classical overlap in (5) exactly
\(\sum_i\langle b_i,P_{\rm cl}^t b_i\rangle\). Splitting off constants and using the stable classical gap on one factor,
\[
 \sum_i\langle b_i,P_{\rm cl}^t b_i\rangle
   \le \sum_i(\textstyle\int b_i)^2+q_*^t\sum_i\|b_i-\int b_i\|_2^2
   \le C(\delta^2+q_*^t).
\]
In particular
\[
 {\mathbb E}_w|\tau_N(C_w)|^2
     \le C(\delta^2+q_*^t+N^{-1}B^t\delta^{-A}).                    \tag{7}
\]
This directly averages near-identity *volume*, rather than requiring any lower bound on the displacement of each distinct word.

Choose \(0<\epsilon<1/(4(A+1))\), \(L=\lceil N^\epsilon\rceil\), \(\delta=1/L\), and a fixed positive \(b\) so small that \(b\log B<1/4\) and \(b|\log q_*|<\min(\epsilon,1/4)\). With \(t=\lfloor b\log N\rfloor\), both other terms on the right of (7) are \(O(q_*^t)\). For every tensor degree \(p+q\ge2\), the magnitude of the normalized trace word \(\tau_{d_N}(R_{p,q}(C_w))\) is \(|\tau_N C_w|^{p+q}\le|\tau_N C_w|^2\). At degree one apply Cauchy–Schwarz to the expected modulus. Affine word phases have modulus one, so expanding the *actual* positive \(T_N^t\) and taking absolute values gives
\[
       0\le d_N^{-1}\operatorname{Tr}T_N^t\le C q_*^{\sigma t}.
\]
The threshold moment inequality bounds its normalized upper rank by \(C(q_*^\sigma/\theta)^t\), which is (1), absorbing a fixed rounding factor. The chronological-to-average rank comparison is the elementary three-projection inequality of [the quantum bulk law §4](native_fixed_alphabet_quantum_regular_bulk_law.md). This proof uses neither macroscopic equidistribution of individual states nor any limit exchange over the \((3K)^t\) words.

**Boundary.** The constants are nonexplicit because the native classical gap is nonexplicit. The estimate gives no assertion at \(K=41\) without placing \(41\ge K_0\). A power-saving-dimensional exceptional subspace can still contain exact unit survivors; at zero balanced residues it contains the physical permutations. The exponent is not shown to exceed the growth exponent of \(d_N\) or any absolute rank threshold. No full fixed-alphabet quantum norm gap, unmarked spectral limit, or BGS statement follows.

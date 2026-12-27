# A genuine Planck-close unitary obstruction: robust marked designs do not determine the deterministic BGS pin

**Registry:** BGS-TRACE-1946. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an actual finite unitary countermodel to a proposed inference from the robust affine/marked norm theorems, not a counterexample to the literal native map or to the BGS conjecture. The exact native quantization identity and its finer signed phase/action information are not asserted for the rounded model.

Let \(U_N\) be the actual literal odd-dimensional native map and retain its exact coordinate phase \(Z_N=W_{(0,1)}\) and its coordinate/offset projectors. Choose the integer \(d_N=\lfloor 3N/2\rfloor\) and a spectral resolution
\[
 U_N=S_N\operatorname{diag}(e^{i\theta_a})S_N^* .
\]
Round each \(\theta_a\) to a nearest \(2\pi h_a/d_N\) modulo \(2\pi\), breaking ties arbitrarily, and define the genuine unitary
\[
 \widetilde U_N=S_N\operatorname{diag}(e^{2\pi i h_a/d_N})S_N^* .
\]
The following properties hold simultaneously.

1. \(\|\widetilde U_N-U_N\|_{\rm op}\le \pi/d_N=O(N^{-1})\), but \(\widetilde U_N^{d_N}=I_N\) exactly. With the original nonnegative window \(w(t)=16(1-4|t-3/2|)_+^2\),
\[
 \liminf_{N\to\infty,\ N\ {\rm odd}}
  \frac1{N^2}\sum_m w(m/N)|\operatorname{Tr}\widetilde U_N^m|^2
       \ge \lim_N w(d_N/N)=16 .
\]
In particular the same holds along the actual 41-power tower, contradicting the original target value \(8/3\) for the rounded family.

2. Every independently reviewed fixed-order uniform affine triple/calendar gap, balanced permutation-complement logarithmic norm gap, unbalanced constant gap, and their fixed-order conditional phase-marked design/Gaussian consequences continue to hold for \(\widetilde U_N\), with at most smaller positive constants in the norm estimates. This includes arbitrary affine residue calendars, arbitrary surjective linear mark constraints in the proven rank regime, and the sparse/minorized independent mark experiments with the proven accumulated triple-budget hypotheses. No exact native phase formula is needed for this stability.

3. The actual one-copy traceless raw offset block estimate \(\|P_{c'}\operatorname{Ad}(U_N)P_c\|\le\kappa<1\) and the true same-offset two-step endpoint \(N^{-2/3}\) gap continue to hold with weakened fixed constants, as does the entrywise flat upper bound \(C/\sqrt N\) with an enlarged fixed \(C\). In particular all consequences using just these robust norm bounds and exact record algebra survive.

4. Even weak common-origin unfolded Sine\(_2\) cannot hold for the rounded family: its spectrum lies on a randomly translated lattice of unfolded spacing \(N/d_N\to2/3\), regardless of multiplicities.

## Proof of spectral rounding and the canonical obstruction

The principal modular phase deviation is at most \(\pi/d_N\); since \(|e^{ix}-e^{iy}|\le |x-y|\) and the same orthonormal spectral basis is used, the operator-norm bound follows exactly. Every rounded eigenvalue is a \(d_N\)-th root of unity, so its \(d_N\)-th power is one and \(|\operatorname{Tr}\widetilde U_N^{d_N}|^2=N^2\). The canonical weighted sum consists of nonnegative terms, and its single clock \(d_N\) already contributes \(w(d_N/N)\to16\). This is a lower bound, requiring no upper estimate on other clocks and no claims about multiplicities.

## Proof of stability of fixed-order actual norm information

Let \(p,q\) be fixed nonnegative integers, \(p+q\ge1\). With the same coordinate phase \(Z_N\) write
\[
 W=U_N^{\otimes p}\otimes\bar U_N^{\otimes q},
 \qquad
 \widetilde W=\widetilde U_N^{\otimes p}\otimes\overline{\widetilde U_N}^{\otimes q},
 \qquad e_N=\|\widetilde U_N-U_N\|.
\]
Tensor telescoping, all factors unitary, gives
\[
          \|\widetilde W-W\|\le (p+q)e_N.                           \tag{1}
\]
The affine projections \(P_c=N^{-1}\sum_{a=0}^{N-1}e^{-2\pi i ca/N}R_{p,q}(Z_N)^a\) are exactly unchanged. For all affine residues \(c_0,c_1,c_2\), subtracting the two products one W factor at a time gives
\[
 \|P_{c_2}\widetilde W P_{c_1}\widetilde W P_{c_0}
       -P_{c_2}W P_{c_1}W P_{c_0}\|\le 2(p+q)e_N.                   \tag{2}
\]
The balanced permutation span is exactly unchanged and fixed by both representations and their adjoints; all the same reductions hold. In the nonzero affine case one P_c still annihilates it. Since \(e_N=O(N^{-1})=o((\log N)^{-2})\), (2) preserves the balanced uniform triple gap \(1-c_r/\log^2N\) with \(c_r/2\) for all sufficiently large N; it preserves the unbalanced uniform triple bound \(\rho_{p,q}<1\) with \((1+\rho_{p,q})/2\). Here larger thresholds can depend on fixed tensor degrees, exactly as in the actual theorem. The same proof covers all-zero affine calendars on the exact complement. Every chronological product of these projections therefore has the same exponential calendar estimate, with the decreased constants, by factoring actual two-edge triples. Its final-projector rank is unchanged.

All previously reviewed phase-mark calendar algebra, Fourier conditioning on surjective finite linear maps, and sparse/minorized independent mark proofs use these triple norm estimates, exact group-character projections, unitarity, and the unchanged permutation projector. They are consequently valid for the rounded family, without replacing an individual clock by a spectral approximation in a long product. In particular at positive Heisenberg bands the same fixed marked moments tend to the Haar/Gaussian moments, including the earlier permitted growing number of arbitrary exact linear constraints; the ordinary moment-to-weak-Gaussian argument is unchanged. The sparse/minorized proofs apply under the same asymptotic accumulated triple minorization budgets with a smaller gap constant. This conclusion is **not** obtained by approximating the d-clock deterministic product in norm: a naive telescoping error over d=Theta(N) clocks is order one, exactly the scale of the obstruction.

For raw adjoint on traceless operators, which is the fixed p=q=1 representation, its norm perturbation is at most \(2e_N\). Every coordinate-offset projector and traceless space remain unchanged, so the raw one-step bound \(\kappa\) becomes at most \((1+\kappa)/2<1\) eventually. For the actual opposite-sign two-copy equal-offset compression on the same pair-traceless/specified invariant complement sector, \(V=Q\otimes Q\) with \(Q=\operatorname{Ad}(U_N)\) has perturbation at most \(4e_N\); all its offset projections are unchanged, and the squared compression has perturbation at most \(8e_N\). Because \(N^{-1}=o(N^{-2/3})\), the actual endpoint pair gap \(1-cN^{-2/3}\) is retained with \(c/2\), on its same sector. All exact scalar/permutation reductions are independent of U. The actual flat entry upper bound follows for the rounded family from \(|\widetilde U_N(x,y)-U_N(x,y)|\le e_N\) and \(e_N=O(N^{-1})\).

There is also a useful finite-clock robustness check. Put \(D_0=R_{p,q}(Z_N)\), \(D_{-j}^m=W^{-j}D_0^mW^j\), and define its rounded counterpart in the same way. For fixed j and every integer m,
\[
 \|\widetilde D_{-j}^{\,m}-D_{-j}^{\,m}\|
      \le2 j(p+q)e_N,                                               \tag{3}
\]
by telescoping the two conjugators of the *bare exact power*, not its |m| factors. Thus every fixed physical subgroup word, with arbitrary grid-time powers, differs in norm by O_{word,p,q}(N^-1). A quadratic observable of norm O(log N) has an expectation difference O(log N/N), invisible in the fixed-word logarithmic-drift argument. The full-power Egorov comparison likewise gains only a bounded input-norm O(N^-1) residual; the existing low-cube average iteration argument still has vanishing cumulative error. This explains the obstruction at the level of robust semiclassical group tests as well as abstract norm gap statements. It does not preserve the *exact* native quantization or all-order asymptotics of its signed action and phases.

## Direct obstruction to weak common-origin Sine₂

Write an eigenangle in unfolded units as \(N\theta/(2\pi)\) modulo N. Rounded values are all integer multiples of \(a_N=N/d_N\to2/3\), so after any common origin translation and any choice of periodic lift, every difference remains in \(a_N\mathbb Z\). Let \(I=(-1/24,1/24)\) and \(J=(7/24,9/24)\); all differences \(y-x\) with \(x\in I,y\in J\) lie strictly between \(1/4\) and \(5/12\), hence outside \(a_N\mathbb Z\) for every sufficiently large N. It is impossible for both intervals to contain a point simultaneously, even with arbitrary multiplicities and origin. Choose nonnegative continuous nonzero functions \(f,g\) with compact support in I,J, each positive on some open subinterval. Then the bounded continuous functional on locally finite configurations
\[
       \min(1,\langle f,\xi\rangle)\min(1,\langle g,\xi\rangle)
\]
is identically zero for the rounded common-origin configuration. On standard Sine₂ its expectation is strictly positive: on the disjoint chosen intervals its ordinary two-point correlation density is \(1-(\sin(\pi(y-x))/(\pi(y-x)))^2>0\), hence the nonnegative product of the two untruncated integrals has strictly positive expectation, and the event both integrals are positive has positive probability. Weak local point process convergence to Sine₂ would force convergence of the bounded continuous functional, a contradiction. This argument requires neither pair-moment uniform integrability of the rounded process nor the canonical trace criterion.

**Conclusion.** The actual fixed-order affine/marked data, constant raw gap, same-offset Heisenberg-time gap, entrywise flatness and fixed subgroup word stability hold for two families that can differ by only O(1/N) in operator norm, while the rounded family has an exact macroscopic deterministic resonance and fails even weak Sine₂. The native family itself is not asserted to satisfy BGS yet; hence this is a logical non-implication from the stable data, not a contrast between two already solved unmarked limits. Spectral-scale norm information alone, or a method depending only on the above data, cannot finish the literal deterministic problem. A successful deterministic proof must use additional structure distinguishing the exact native map from such Planck-scale rounded spectra (for example finer signed phases/action identities), or demonstrate a genuinely stronger invariant not stable under these perturbations. No claim is made that the rounded family is a literal kick-cat map, satisfies its exact W6/pressure/cat identities, or comes from an allowed change of the original fixed Hamiltonian.

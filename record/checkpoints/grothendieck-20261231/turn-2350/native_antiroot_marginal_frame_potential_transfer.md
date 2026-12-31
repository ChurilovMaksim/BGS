# A marginal second-frame-potential criterion for paired signed anti-root pulse products

**General finite theorem.** Let (X,Y) be an arbitrary joint law of two N-dimensional unitary matrices, with no independence between X and Y, and let (X',Y') be an independent duplicate of that joint law. Regard M=E(Ad X⊗Ad Y) as an operator on the tensor of the two physical Hilbert–Schmidt spaces (dimension N⁴). With ordinary, unnormalized Frobenius norm on this superoperator, define F2(X)=E|Tr X*X'|⁴ and similarly F2(Y). Then the exact identity and Cauchy–Schwarz give

    ||M||F²
      = E [ |Tr X*X'|² |Tr Y*Y'|² ]
      ≤ sqrt(F2(X) F2(Y)).

Proof: integrate the product M*M using independent duplicate draws; for any unitary V the supertrace of Ad V is |Tr V|², by factorization V⊗bar V. The product representation trace factors. All terms are nonnegative. No joint 2-design, paired Lie separation, cross-coordinate independence or individual trace bounds are needed.

Now take two independent chrono blocks with paired operators M1,M2 (and arbitrary deterministic unitary backgrounds at boundaries, absorbed in the block or inserted between). For arbitrary unitary swap S and unitary backgrounds B,C, Hilbert--Schmidt Cauchy gives

    |Tr(S M2 B M1 C)| ≤ ||M1||F ||M2||F
      ≤ [F2(X1)F2(Y1)F2(X2)F2(Y2)]^(1/4).

In particular if marginal second frame potentials of both shores in both blocks are o(N), so is the signed trace. More generally their fourfold product o(N⁴) suffices. For arbitrary varying external conditioning z, integrate the same bound conditionally, using conditional independence of successive draws and Hölder in z. It is enough that each of the four marginal conditional F2 has external mean o(N). Full Haar 2-design gives bounded F2, but the criterion requires only o(N).

**Actual application.** Apply the independently audited antiperiodic independent-pulse factorization in native_antiperiodic_root_independent_pulse_factorization.md: original deterministic positive compatible twist average E_+(h) equals, to o(sqrt N) in RMS, a conditional average over true opposite-base paired homoclinic pulse gates, with independent choices across O(N/log N) disjoint windows and exact native backgrounds. The fixed external variable is the true uniform anti-root x. Split dates into two proportional parts. No artificial independent changes to the two shores are needed: the joint pulse in each block is physically paired (H_b(x_t),H_-b(-x_t)). The two blocks are independent conditional on x. Therefore a genuine marginal one-shore F2=o(N) estimate of the actual independent holonomy walk proves E_+(h)=o(N) (or the weighted canonical version after conditional and weighted Hölder). No need to solve the stronger paired mixed gap anti-root problem. The original signed Half and J₂ remain open because such a marginal estimate has not yet been proved on the physical Heisenberg clock.

**Strict obstruction to replacing F2 by one-design or tiny scalar trace tails.** The group of diagonal independent Haar phases times cyclic permutation shifts on C^N is an exact one-design. For a uniform group element, trace vanishes for nonzero shift, and for zero shift is sum of N independent unit phases. Thus F2=1/N * (2N²−N)=2N−1, at every product length, despite scalar trace moment (normalized) order N^{−r−1} at fixed r (because zero shift probability is 1/N and normalized phase sum has 2r moment O(N^−r)). It is not the native holonomy family. Hence one-design and near-perfect scalar tail do not automatically prove the required o(N); useful new direction is marginal balanced two-copy mixing. Existing TRACE1932 and the clean two-observer gap apply to ordinary Weyl phase marked U products, NOT yet to true holonomy pulse products. Fixed-N SU(N) result TRACE1257 lacks N-uniform rate.

**Audit status.** Elementary finite-superoperator identity and CS argument checked by root; independently review actual conditional placement and RMS comparison. Further analytic proof of one-shore F2 required, not a closed BGS claim.

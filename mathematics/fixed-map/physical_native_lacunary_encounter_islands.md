# Prescribed high-rank encounters across physically distant native time islands

**BGS-TRACE-446 (scoped).**

Use the original odd-dimensional physical U_N at tau=10^-80. The [identified-coordinate contour estimate](physical_native_identified_path_kernel.md) is not limited to tests within a single contiguous short interval. One can connect finitely many short intervals by arbitrary genuine U_N^g gaps, and suppress many independent affine encounters **between those intervals** at exponential precision, without approximating any long power by a classical propagator. This does not impose every possible pair of islands simultaneously.

## General lacunary bound

Choose B≥1 disjoint time islands of r_1,...,r_B native one-step edges, with their r_i+1 sites counted separately, total short edges R=Σ r_i, and endpoints of successive islands joined by any specified native power U_N^{g_i}, g_i≥1. Consecutive islands sharing a time point may first be merged. There are n=R+B site occurrences on which to impose coordinate tests. The external initial and final positions are the matrix indices. Arbitrary unitary prefix or suffix segments, with no tests, can later be restored without changing Frobenius errors.

For chosen pairs of the n participating positions let S_ij be prescribed subsets of Z/N, and test x_j−x_i ∈ S_ij. Tests may be inside any island or even join arbitrarily distant islands. Let E=Σ |S_ij|. For an exact compatible affine encounter pattern Y, let W_Y be the original signed native kernel restricted to that pattern, with intact opaque-gap factors (U_N^{g_i})_{x′,x}. The pattern rank j is the number of independent affine relations on these n positions. Then

    Σ_{rank Y>J} ||W_Y||_F
      ≤ C^R N^((3B−2)/2) exp(β) β^(J+1)/(J+1)!,
                  β=2E/√N.                                  (1)

The norm is unnormalized Frobenius, all constants are independent of all gap lengths and positions of the islands. The bound also controls any uniformly bounded sign or complex weighting of the entire high-rank pattern classes. It makes no claim about separate path magnitudes or coordinate-dependent weights within a class.

## Holding opaque endpoints before analytic cancellation

Let X be a compatible affine flat of rank j. Let e=1 or 2 be the number of distinct affine blocks containing the external endpoints; their support therefore consists of at most N^e external pairs. The n−j blocks have one free coordinate label each. Before any contour deformation, fix the values of all free blocks incident to opaque gap endpoints; denote their number by q≤2(B−1). Their final sum has at most N^q assignments. For each assignment the opaque gap factors are constants of modulus at most one, exactly, regardless of length. There remain d=n−j−e−q free coordinates. Every such free block has positive incidence to at least one of the R short edges, and no opaque edge touches it.

Apply the same discrete lattice lift, Gaussian window/Poisson formula, and incidence-weighted contour bound to the remaining variables in the product of those R actual native short edges. There is no need that the graph of short edges is connected: the negative Hessian bound by the sum of incidence-weighted squares uses only positivity of each incidence. Shifts remain arbitrary, and fixed block variables are simply fixed real arguments of the same one-edge phase. The resulting product of amplitude and d internal sums is at most C^R N^(-R/2+d/2). Sum the previously fixed assignments absolutely, and use the N^e possible outer pairs. Thus

    ||A_X||_F ≤ C^R N^(-R/2+d/2+q+e/2)
               = C^R N^((B+q−j)/2)
               ≤ C^R N^((3B−2−j)/2).                      (2)

When d=0 this is simply the native one-step bound for the short edges. No analyticity or semiclassical estimate of opaque long powers was invoked. Using an operator with norm at most one instead of any opaque unitary also preserves (2), provided tests depend only on the indicated island coordinates.

The [compatible affine forest inversion](physical_native_polynomial_contact_suppression.md) is a statement only about the finite position-label constraints and is unaffected by inserting these factors. Its rank-j absolute Möbius budget is at most 2^j binom(E,j). Multiply by (2), sum j>J, and use binom(E,j)≤E^j/j! to obtain (1). Unrestricted exterior segments can be multiplied on either side at the end, preserving the Frobenius bound. Since the trace costs at most √N times Frobenius norm, the same eventual exponential conclusions hold for the original central trace.

## A concrete consequence at Heisenberg separation

Take B fixed, or B≤C N^κ, each r_i comparable to r=floor(N^γ) with γ>0, and |S_ij|≤C_0 N^δ. If κ+γ+δ<1/2, then for any prescribed exponential rate one can choose a fixed k large enough so that taking J=ceil(kR/log N) makes (1) at most exp(-cR) for large N. Indeed R is comparable to Br, n comparable to R, β=O(R² N^(δ−1/2))=o(R), and B log N=o(R) because r≫log N. The factorial term gives exp[-kR(1/2−κ−γ−δ+o(1))]. This swallows C^R, N^((3B−2)/2), and the factor exp(β). All gap lengths may be of Heisenberg or larger size; their magnitudes never entered.

For two specified length-r windows separated by a gap of order N this permits keeping only actual paths for which cross-window affine encounter rank is O(r/log N), even if all the nearby displacement tests between the two islands are prescribed. One can separately add within-island tests under the same E constraint. The conclusion compares constrained and unconstrained true operators, not a probability that one observed orbit has no recurrences. It neither controls arbitrary overlapping island families nor evaluates the complex phases of the surviving Heisenberg paths.

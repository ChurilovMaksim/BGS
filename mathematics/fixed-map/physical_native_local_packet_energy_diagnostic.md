# A local packet-energy diagnostic for the short-lag physical plateau

**BGS-TRACE-686.** This does not yet bound the whole
packet energy or the remaining signed graph. It fixes the absolute size
of the positive same-orbit baseline at a single quantum packet and
identifies the signed input that would permit much shorter lags.

## A. A uniform displaced return estimate for periodic weight

Use the same physical Anosov map F, conjugacy H, and weights
rho_m(x)=Lambda_m(x)^{-1} as in the [split-line Fejer bridge](physical_native_split_line_fejer_bridge.md). There are
constants C,c>0, depending on the fixed map only, such that for every
m, 1<=r<m, any torus displacement a, and exp(-cm)<=eps<=1,
the rho_m mass of the m-periodic roots with
dist(F^r x - x,a)<eps is at most C eps^2.

First, the image of area under x -> F^r x-x has density bounded by C
for every r>=1. To see the required multiplicity-weighted bound, use
a finite geometric Markov coding of diameter small compared to a
common lift and the one-step derivative bound. For a fixed value a,
there is at most one solution of F^r x-x=a in each r-word. Indeed
two solutions with the same word have nearby lifts at times 0 through
r-1. Their time-r lift differences are also small (by the one-step
derivative bound) and equal the time-zero vector, since a is the same
and the two small lifts agree modulo the lattice. Both forward and
backward broad invariant cones can be chosen to cover all difference
vectors, due to the map's small C^1 perturbation of the linear
hyperbolic matrix. A nonzero vector in either cone expands in the
corresponding time direction as long as paired lifts use the same local
deck increment, which holds at these close successive points. This
contradicts equality of the initial and final vectors.

Also |det(DF^r_x-I)| is comparable to Lambda_r(x), the unstable
product at x. In fixed stable/unstable cone coordinates the expanding
real entry dominates the other diagonal entry and constant 2, uniformly
in r; equivalently diagonalize between the invariant frames at the two
endpoints, whose change of basis is uniformly close to identity.
At the solution x one has Lambda_r(x)^{-1} <= C times the stationary
Gibbs mass of its r-word by the zero-pressure unstable potential.
Summing across disjoint words bounds the coarea density uniformly,
including multiple adjacent codings by choosing one word per solution.

For the periodic root statement, replace r by m-r when necessary,
rotate the m-periodic point and reverse a, so r<=m/2. Keep buffers
of J=ceil(C_1 log(1/eps)) symmetrically around dates 0,r, within
a single m-word. Every extension of that m-word projects within
eps of the selected root on both dates by the coding diameter bound.
Choose c sufficiently small that there is room for both buffers.
Distinct period-m roots can be assigned distinct m-words, by expansivity
and periodicity. The area weight of each assigned word dominates
rho_m by the Gibbs bound; all the words are disjoint in the
two-sided coding. Apply the coarea bound to the area image in the
ball of radius 3eps about a. For eps bounded away from zero the
periodic mass formula gives the same conclusion after increasing C.

## B. The positive same-orbit baseline

Let J_N(t)=int_{T²} K_N(s)K_N(s+t) ds. With the window conventions
of that bridge, J_N is the periodization of
N^(-1)(K*check K)(sqrt(N) t), and J_N(0)=||K||_2²/N+O_A(N^(-A))
for any fixed A>0. For every 1<=r<m and m~N, Part A and dyadic
balls centered at zero show sum_x rho_m(x) J_N(F^r x-x)=O(N^(-2)).
Indeed J_N <= (C_B/N) sum_{p∈Z²}(1+sqrt(N)|t+p|)^(-B);
the rho_m mass at each radius 2^j/sqrt(N) is at most C 4^j/N
until the torus diameter, and B>3 suffices. For middle rotations
C_2 log N<=r<=m-C_2 log N, the uniform two-window estimate W14
improves this to N^(-2)+O(N^(-3)), after integrating the common
center. Hence the complete positive contribution of same primitive
orbits is
  ||K||_2²/N + m/N² + O(log N/N²).
This includes the r=0 weighted mass 1+O(N^(-1)); the remaining
O(log N) seam rotations are each O(N^(-2)), rather than O(N^(-1)).

Let E_m denote the allowed exponentially negligible affine families
and delete both imprimitive shores using the signed repetition theorem.
Then the exact Planck-packet energy has the decomposition
  int |B_m(z)|² dz = ||K||_2²/N + m/N² + S_m^local + O(log N/N²)
where S_m^local is the real sum of beta_m(x) conjugate(beta_m(y))
J_N(x-y) over distinct primitive orbits outside E_m. This is a soft
co-local sum, not a hard geometric condition; one cannot discard the
Schwartz tail using the exponentially large absolute root measure.

## C. Why this may help, and what is missing

The positive baseline summed over a fixed m~N band is O(1). Thus a
uniform upper bound on the total signed co-local S_m^local proves
sum_m int |B_m|²=O(1). In W5 the quantity C_{0,m} is center-independent
by exact quadrature, and W10 bounds center averaged variance by C_{0,m}/H.
Consequently this gain would allow any H/log N -> infinity in the
current bound (the other seam error is log N/H), in place of
H log N/N -> infinity. A uniform bound for the signed co-local subtotal
has not been proved. A separate masking argument would be needed
to turn the weighted co-locality into a clean hard encounter event.

## D. Improved lag threshold using short-rotation geometry

This further improvement uses the geometric Gibbs bounds (3)–(10) of
[the physical Gibbs encounter bound](physical_native_two_encounter_gibbs_bound.md). For equal physical balls
of radius eps around fixed c and d, consider x in the first ball and
F^r x in the second, for short r>0. Choose forward and backward
stopping windows around c and d so their unstable potential sums
to log(c0/eps)+O(1) on each side, as in the first-exit estimate.
If r is greater than the sum of the forward length at c and the
backward length at d, these two Bowen windows are disjoint. The
geometric multi-window Gibbs bound (7) of that note gives area
O(eps^4). It covers boundary codes by taking words realized in
each restriction, whose union stays in the corresponding enlarged
Bowen ball; the cylinder-product bound then sums.

Otherwise the boundary shadows overlap or meet, so any two
trajectories in the event stay uniformly close on all the dates
0..r. Use common short lifts and a branch of the map from the
initial stable coordinate and the final expanding coordinate.
The branch is injective on the event: along a fixed initial stable
coordinate, two different points have vertical difference, which
stays in the expanding cone and increases by at least 5^r, and
its signed final vertical projection is nonzero. Its area
Jacobian is at least 5^r by the same derivative cone bound.
The output rectangle has area O(eps²) by the two ball conditions.
This gives O(eps² 5^(-r)) in the overlapping case.

Periodic Gibbs buffers about the two ball dates, as in Part A,
transfer the inequality to the rho_m root weight at all short
r <= C log N. The reverse side of the period follows by rotation.
Use a dyadic Schwartz decomposition, bounding unequal radii by
their maximum; the weighted sum of the resulting radius powers
yields
  sum_x rho_m(x) K_N(x-c) K_N(F^r x-d)
      <= C (N^(-1) 5^(-|r|_m) + N^(-2)).
Combine this with the existing near-rotation bound O(1/(HN))
after averaging lags (valid also when r=0). Summing the minimum
for the short rotations gives
  O(log(2H)/(HN) + log N/N²)
uniformly over the common center. With the new signed imprimitive
bound, the accumulated error beyond the C0/H term is therefore
O(log(2H)/H + log N/N). If the co-local packet energy bound in
Part C were shown, any H -> infinity would now suffice even for
the all-center one-sided comparison. This is a geometric improvement,
not a bound on the signed packet energy itself.

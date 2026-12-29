# Independent audit: single physical parameter, full polynomial contact

Verdict: analytic PASS on exact frozen MD SHA-256
9696bf15f67a7d385db5c5dd228527bdc2b34402463a6c35eefc90f68ce995df.
Author's proof works for arbitrary fitted real coefficients; no generic
coupling or unproved statistical assumption is being smuggled in.

* Dependency: independently verified consecutive-level two-reading theorem
99df4056… gives algebraic independence of all chosen readings at t=1 over
the algebraic number field closure, including any finite selection by deleting
levels. Thus every finite list of distinct monomials has full coefficient
column rank over that field; rank is unchanged after base extension. Finite
algebraic spectral projections of the fixed kick and forward/inverse traces
give true finite exponential polynomials with algebraic frequencies and
coefficients (unit-modulus normalized phases of metaplectic factors cancel
in a forward/inverse intensity). Collecting equal frequencies is essential.
The frequencies need not be integer multiples of one fundamental frequency.
* Analytic independence over C follows by Vandermonde. At any expansion
point, independent germs admit distinct increasing pivot orders. Falling
factorial leading Wronskian determinant is ordinary Vandermonde; the
Laurent-series factoring is valid even where a differentiated leading
monomial vanishes and individual factored powers are negative. Therefore
a nonzero algebraic-coefficient exponential polynomial results after combining
all equal Wronskian frequencies. Lindemann-Weierstrass linear independence
applies to the distinct algebraic numbers i t0 omega for real algebraic
t0 != 0, not to the underlying scalar observations or arbitrary real fitted
polynomial coefficients by themselves.
* The first M-1 rows of a nonsingular real M by M jet matrix have rank M-1.
Their unique real null line is not annihilated by row M. Its nonzero real
polynomial has vanishing multiplicity exactly M-1. For the individual first
derivatives one must separately apply the same argument to the 1,D and 1,V
subfamilies; curvature is the Wronskian of 1,D,V. Full D,V jet rank alone
would not force both individual first derivatives.
* For M fixed distinct sample nodes, the sampling matrix V diag(1,delta,...)
J has minimum singular value at least sigmaMin(V) sigmaMin(J) delta^(M-1).
Finite dimensional Taylor remainders cost O(delta^M) in spectral norm,
independent of which unit coefficient vector is tested. Converting the sample
Euclidean norm to the supremum costs at most sqrt(M); the extremizing
contact polynomial gives the opposite inequality. No uniformity in physical
level, d, number of levels or pin is asserted. At the excluded t0=0,
1 and cos(t) already illustrate possible singularity. For transcendental
parameters the stated arithmetic argument does not imply nonvanishing.
* Additional independent exact finite rank/counterexample check: the script
independent_contact_controls.py expands every term of Cauchy-Binet Hermite
matrices on deterministic integer frequency/real-positive-node fixtures,
including confluent repeated-node Wronskians, and compares their *grouped*
top coefficient with a greedy-basis block Vandermonde. Output in output.json.
This independently exhibits the stronger all-positive-algebraic-node result
proposed to the author; that stronger result is not attributed to the frozen
single-contact source. No native plateau, interval length, or lower uniform
bound for any actual derivative follows.

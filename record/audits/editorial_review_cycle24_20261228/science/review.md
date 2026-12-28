# TRACE1824 independent radial bulk review

Scoped analytic PASS; actual hard monitor, not unmonitored BGS. The fixed
contracting frame cutoff gives rank at most twice the selected frame trace;
operator approximation error pays sqrt(2d), not the number of frame centers.
The exterior power inequality uses algebraic multiplicities by triangularizing
D and all powers, and explicitly requires -log(e0) >= 2 T log(1/r).
For fixed r the logarithmic T is permitted by global expansion; for r=N^-s
one must fix T, then choose accuracy exponent K>2sT, then take N→infty before
T→infty. No power rate for this latter limiting density is inferred.

Direct actual-source check: TRACE1297 provides the fixed physical Lipschitz
bound Λ=λ^(1+10^-70); TRACE1312 arbitrary fixed moment estimates under only
one-sided cumulative expansion and its finite inverse heat formula provide
the wrong-side cutoff. A fixed sufficiently small a enforces the expansion
margin uniformly through T <= a log_λ N. Choose p first, then ν, fixed order
k and small β so both the propagated tails and inverse-heat remainder are
O(N^-2B), with derivatives of the cutoff polynomially bounded by w^-j.
The hard projector is dominated by the smooth symbol exactly in the commuting
total Weyl calculus. A positive-order union bound on the four packet legs
controls the collar, which includes all grazing dates even after exit.
The volume bound (8) uses exact no-wrap small lifts and TRACE1307 structural
Gibbs collision, not product Haar in the nonlinear coordinates. Uniform
physical area at every fixed date is used only for the ordinary polygon collar.
Escaping centers have small norm by the forward telescoping argument,
surviving centers have both forward and reverse telescopes; trace identities
for every fixed positive moment establish the Bernoulli singular law.
Fixed-time p1>0 by an open neighbor of diagonal coinciding endpoints and
pT→0 by (8). Normal commutator HS bound follows from exactly T(T−1)/2 adjacent
word interchanges, each normalized trace error bounded by d^-1/2||[D,D*]||_HS,
and normal contraction distance by a four-term difference. Removing the
reducing two-dimensional Haar block changes normalized traces by O(N^-4).

Independent exact finite controls (normal and -O identical): 4092 cyclic
survivor/Gram checks, 2761 nonzero trace cases in those fixtures, 160
non-permutation rational rotation contraction word checks, and 24 exact
weighted cyclic-shift counterexamples to a T-free exterior inference.
Incorrect endpoint survival and omission of the word interchange factor fail
closed in both modes. These do not independently establish native packet
calculus or asymptotic law; the direct interfaces above were analytically
reviewed and exact source hashes bound.

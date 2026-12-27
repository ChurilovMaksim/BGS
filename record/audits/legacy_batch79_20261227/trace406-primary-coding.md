# TRACE-406: primary bounded-fibre coding input independently closed

Reviewed R. L. Adler, [*Symbolic Dynamics and Markov Partitions*,
arXiv:math/9607214v1](https://arxiv.org/pdf/math/9607214), Definition 4.6(iv),
Theorem 6.5, Lemmas 6.7–6.9 (printed pp. 24–26), and Theorem 8.4
(p. 41). This is the author's construction and proof, rather than a
secondary attribution to Bowen's unavailable original paper.

Theorem 8.4 constructs a Markov generator for every positive-entry
hyperbolic integer matrix of determinant ±1. The fixed bare matrix
S=[[3,4],[2,3]] meets these assumptions, and S inverse is conjugate
to a positive matrix by diag(1,-1). The directed multigraph has both
cross directions and self loops, so its edge shift is primitive.
Higher-block refinement preserves this property and provides diameter
less than half the expansivity constant. In the proof of Theorem 6.5,
a fibre with more than the square of the alphabet size would contain
two distinct finite blocks with both endpoints identical. Splicing
them into an admissible orbit whose intermediate itinerary lies in
rectangle interiors yields two points staying within the expansivity
constant at every time. They must coincide, contradicting the
different interior labels. The resulting finite uniform bound applies
also at partition boundaries. Structural conjugacy from the linear
torus to the actual F preserves the fibre bound and the edge shift.

Thus for every periodic physical point, the return of the invertible
two-sided shift is a permutation on a finite nonempty fibre of size
at most M. An orbit cycle has length k<=M, and lcm(1,...,M) kills the
cycle factor uniformly. This is precisely the missing premise in the
circle-Livšic descent already audited in batch 20. No new assertion
about the canonical BGS limit follows; the other conditional and
fixed-width restrictions of TRACE-406 stay unchanged.

The source is explicitly admitted into the later-reference epoch set
as EXT-ADLER-1996. Its identity, proof locator and impact closure are
recorded in the dated bibliographic cache. No sealed earlier source or
mandatory validation is removed.

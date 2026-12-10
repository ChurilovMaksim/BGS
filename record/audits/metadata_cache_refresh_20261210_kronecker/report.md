# Milne source and exact finite kick Galois impact review

The observed [author-hosted PDF](https://www.jmilne.org/math/CourseNotes/ANT301.pdf)
is James S. Milne, *Algebraic Number Theory*, version 3.01,
28 September 2008, 163 PDF pages. SHA-256:
`42d4508b4ae534507172b5ea204fab2950f0b0020d6c5a0d6166347c88acdffd`.
Printed p. 138 / PDF page 146, Theorem 8.23, requires a monic
integral polynomial over a number field and squarefree reduction
at the prime; its conclusion is the Frobenius cycle type from
the factor degrees. Printed p. 139 / PDF page 147 discusses
the symmetric-group criteria. The note independently proves the
primitive-plus-transposition step using the graph of transpositions.

In the [kick proof](../../../mathematics/fixed-map/frozen_projective_kronecker.md),
multiplication by 4000 clears all generator denominators
and is a unit at the verification primes, so tested factor degrees
are unchanged. Root order 4N gives a degree-one prime in the stated
cyclotomic field. The independent Newton and modular factorization
test checks squarefreeness and each asserted pattern. The new
EXT-MILNE-2008 leaf is used by TRACE-378 only.
EXT-POPESCU-2023 reaches TRACE-378 through FM-008: its linear
independence theorem is applied separately to each fixed-degree
resultant or discriminant with algebraic frequencies at nonzero
algebraic time. The older source and identity records are unmodified.
This audit makes no claim of external review of the project theorem,
quantitative onset, or a limit as N grows.

EXT-EV-2015 is added only to the conservative transitive impact through
the complete FM-008 prerequisite. The higher-degree resultant step
uses the Popescu linear independence form already used in FM-008;
it does not require a separate newly attributed result from EXT-EV-2015.

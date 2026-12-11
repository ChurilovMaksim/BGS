# Physical one- and two-encounter checks

The replay uses exact cyclotomic integer words for the standard bare matrix
and the actual marked bond nearest to the center 1/7. It applies rational
outward intervals (Machin's formula and the Taylor bounds) and then
encloses the omitted true terms at the literal positive coupling 10^-80.
Write a1 and a2 for [z] and [z²] of Tr V(z)^m. The leading exact formulas
in coupling, AFTER division by tau or tau² respectively, are

    i N m Tr(B M^m)
    −(N² m/2) sum_{h=0}^{m-1} Tr(B M^h B M^{m-h}).

The diagonal h=0 term is the same-kick second derivative; pairing h
and m-h gives the displayed separated-kick weight. At |z|=1 the native
Jacobi formula gives ||A−B+zB||<4 by row and column sums. The total
order-j bound on the m-kick Taylor expansion is N(4mN tau)^j/j!,
including the Cauchy bound for the z coefficient. Thus the scaled
remainders for a1 and a2 are bounded by N(4mN)² tau and
N(4mN)³ tau/3 for the finite cases (exp(4mN tau)<2). Both are below
10^-62. These estimates certify the full small finite literal coefficients,
not just their first nonzero Taylor terms. In particular at N=17,m=18,

    -0.17773805031 < Re(a2/tau²) < -0.17773805030.

The complete outputs for four odd dimensions and 465 exact incident-site
geometries are in cyclotomic.txt. Python 3 standard library only. The
Lean 4.33.1 standalone guard proves the ordered-prefix telescoping
identity with NONCOMMUTING multiplication and the lag pairing using no
axioms. It does NOT formalize the functional analysis, flatness, Bessel
bound, Rellich branch argument, or asymptotic conclusion.

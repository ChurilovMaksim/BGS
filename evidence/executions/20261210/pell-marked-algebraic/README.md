# Algebraic marked-return rigidity: exact finite controls

The [proof](../../../../mathematics/fixed-map/marked_return_intensity_rigidity.md)
extends the exact algebraic-time method to genuine translated marked
words, and proves the unequal ratio statement on an unbounded actual
Pell family. It eliminates the common classical normalization by
cross multiplication. The first- and higher-return signs refer to
the second jet at zero, not the observable's sign at the literal kick.

From repository root, actually ran:

~~~sh
python -O computations/verification/replay_marked_return_intensity_rigidity.py
~~~

The exact replay checks 6,105 lifted shifts against the quadratic field
formula, 110 minimal word denominators, 16 independent sparse native
second jets in actual Pell fibres r=23,25,27,47,73,105, and ten rigorous
positive jumps. It uses no large matrix diagonalization and is not
a quantitative transcendence or fixed-parameter limit calculation.

The pinned Lean 4.33.1/Mathlib module checks the symmetric Hilbert-space
jet, rational shift recurrences and all-index arithmetic tail bound.
See lean.txt; none of those finite algebraic kernels claims the analytic
transcendence transfer is formalized.

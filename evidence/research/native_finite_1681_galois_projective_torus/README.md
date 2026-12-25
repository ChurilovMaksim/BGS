# Independent analytic review: Exact full symmetric Galois group and projective Floquet torus law at N=1681

**Claim:** BGS-TRACE-1368.

Independent exact proof/code/replay PASS of the physical open Jacobi characteristic recurrence, split prime and primitive roots, squarefree distinct factor degrees [3,222,250,444,762], [1,1,3,3,14,17,35,292,1315], [1,3,3,14,15,25,37,1583] and fourth small counts 0,1,0; invariant subset intersection and imprimitive order, Jordan and odd cycle guard. Prior general finite algebraic torus transfer hypotheses all hold at 1681.

At the actual fixed dimension 41^2=1681, four exact split-prime Frobenius witnesses establish transitivity, primitivity, a prime 1583-cycle with at least three fixed points and an odd element. Jordan theorem gives full S_N over the cyclotomic coefficient field. Therefore only the total trace linear relation remains, all equal-size occupation sums differ, and the previous finite Galois criterion yields the literal Floquet infinite-time determinant-one Haar orbit at this dimension. No uniformity, unbounded tower or effective Heisenberg-time onset follows.

Analytic internal proof checks, not external refereeing, not a proof of BGS.

Exact C++ modular verifier: `g++ -O3 -std=c++17 verify_n1681_galois.cpp -lgmpxx -lgmp -o verify && ./verify`; output matches `verified_receipt.txt` after stripping trailing spaces on the independently replayed run. GMP is required.

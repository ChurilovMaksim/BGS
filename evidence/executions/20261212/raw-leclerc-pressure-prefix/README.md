# Full pinned trace beyond the absolute-pressure clock

BGS-TRACE-651. Two independent mathematical checks reviewed the physical
action, pure-phase uniformity, cylinder comparison and the Gram argument.
The imported and checked theorem is Leclerc v2; its proof is not re-proved.

The exact replay uses integers and rational arithmetic to check the bare
shift, derivative envelopes, weighted translation-square reindexing and
translated clock-Gram rules. It does not estimate the exponents or effective
onset. The proof on the fixed physical map remains analytic and has not been
formalized in Lean.

Lean 4.33.1 independently verifies the integer winding carry and the finite
geometric derivative domination behind the last-pulse bound. It does not
verify the use of these envelopes in the actual analytic pulse dynamics.

# TRACE-852: literal pointwise rotations and resonant diagonal calibration

[Marked comparison](../../../mathematics/fixed-map/physical_native_marked_rotation_resonant_difference.md) ·
[Pointwise return diagonal](../../../mathematics/fixed-map/physical_native_pointwise_rotation_diagonal.md) ·
[Spectral same-index part](../../../mathematics/fixed-map/physical_native_resonant_stationary_constant.md).

Independent internal checks covered the two-time circle gap, the simple
pole and exact rotation multiplicity, stationary echo projection by
TRACE-804, finite-group Parseval, valuation tails, marked determinant
differentiation and its rank-one double pole. No individual signed
remainder or external publication claim is implied.

Local exact commands, repeated with '-OO' and identical output:

~~~sh
python -B computations/verification/replay_bgs_native_pointwise_rotation_exact.py
python -B computations/verification/replay_bgs_native_resonant_stationary_exact.py
python -B computations/verification/replay_bgs_native_marked_rotation_exact.py
~~~

These controls test rational delay lines, character algebra, and
integer shell arithmetic, not the physical eigenvalue limit.

SHA-256:
0907f018574a57c6978264529c7a9bf4db80e47e615246684693ef99ced87d6c  mathematics/fixed-map/physical_native_marked_rotation_resonant_difference.md
837d61116ae4a79d31640eb57b2553726b2f639a3889d5c658323a4362b701c8  mathematics/fixed-map/physical_native_pointwise_rotation_diagonal.md
f2f82b469f791429147f1151462107a03be4f7e04359f22d75576961c80e5038  mathematics/fixed-map/physical_native_resonant_stationary_constant.md
8081fa740c24a7d4063c366d3992a57e218070996a2f7f5e9f9a05d4f1e23100  computations/verification/replay_bgs_native_marked_rotation_exact.py
24d5f363b51cfb878f2926aab5f322041068123b0de080d22aec36c6684aac7c  computations/verification/replay_bgs_native_pointwise_rotation_exact.py
6fae5de02acaed88c9ea9fbd18a1c53e6597dc6198fa5565b09d943ca2474bcc  computations/verification/replay_bgs_native_resonant_stationary_exact.py

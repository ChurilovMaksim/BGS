# Exact arithmetic replays for the finite level-34 Taylor estimates

- [Third chronological coefficient](../../../mathematics/fixed-map/physical_native_41_n34_all_raw_cubic.md)
  and its [Cartan interval estimate](../../../mathematics/fixed-map/physical_native_41_n34_all_raw_cubic_cartan_schur.md).
- [Three- and four-date sectors of the unweighted sixth coefficient](../../../mathematics/fixed-map/native_n34_sixth_date_sectors.md).

- [Five-date bound and the combined sign](../../../mathematics/fixed-map/native_n34_sixth_five_date_annex.md).
- [Sharp initial rank-zero geometry and exact physical witness](../../../mathematics/fixed-map/native_n34_sixth_J0_affine_rank.md).
- [Alternating pure-pair contribution](../../../mathematics/fixed-map/native_n34_sixth_parallel_alternating_equal7.md) and
  [closure of the pure-pair word sum](../../../mathematics/fixed-map/native_n34_sixth_parallel_pure7_all_words.md).

From the repository root, using Node.js:

```sh
node computations/verification/replay_native_n34_all_raw_cubic.mjs | cmp evidence/research/native_n34_taylor_sectors/cubic_expected.txt -
node --no-opt computations/verification/replay_native_n34_all_raw_cubic.mjs | cmp evidence/research/native_n34_taylor_sectors/cubic_expected.txt -
node computations/verification/replay_native_n34_sixth_date_sectors.cjs | cmp evidence/research/native_n34_taylor_sectors/sixth_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_date_sectors.cjs | cmp evidence/research/native_n34_taylor_sectors/sixth_expected.txt -
node computations/verification/replay_native_n34_sixth_five_date_annex.cjs | cmp evidence/research/native_n34_taylor_sectors/five_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_five_date_annex.cjs | cmp evidence/research/native_n34_taylor_sectors/five_expected.txt -
node computations/verification/replay_native_n34_sixth_J0_affine_rank.cjs | cmp evidence/research/native_n34_taylor_sectors/J0_affine_rank_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_J0_affine_rank.cjs | cmp evidence/research/native_n34_taylor_sectors/J0_affine_rank_expected.txt -
node computations/verification/replay_native_n34_sixth_parallel_alternating_equal7.cjs | cmp evidence/research/native_n34_taylor_sectors/parallel_alternating_equal7_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_parallel_alternating_equal7.cjs | cmp evidence/research/native_n34_taylor_sectors/parallel_alternating_equal7_expected.txt -
node computations/verification/replay_native_n34_sixth_parallel_pure7_all_words.cjs | cmp evidence/research/native_n34_taylor_sectors/parallel_pure7_all_words_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_parallel_pure7_all_words.cjs | cmp evidence/research/native_n34_taylor_sectors/parallel_pure7_all_words_expected.txt -
```

These programs check finite word counts and directed integer or rational
inequalities. Printed decimal bounds are diagnostics; the strict tests
operate before conversion. The analytic proofs are the maintained notes
above. The third-coefficient bound does not justify discarding physical
higher orders. The sixth-order replay includes only the named date-count
sectors in the mathematical claim, not a sign assertion about the full
coefficient or a result on the infinite fixed-coupling tower.

The rank-zero geometry replay checks the finite physical witness, including
strict dates, stationarity, the two zero Hessian reductions, and the sharp
affine rank. The universal rank bound is proved analytically in the linked
annex; neither result determines a signed subtotal.

The two pure-pair replays check complementary finite arithmetic, not two
independent implementations of one certificate. The analytic proofs retain
the original chronological cells and sum all words on this one pair at four
exact depths. They do not determine the full coefficient.

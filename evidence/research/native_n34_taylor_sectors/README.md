# Exact arithmetic replays for the finite level-34 Taylor estimates

- [Third chronological coefficient](../../../mathematics/fixed-map/physical_native_41_n34_all_raw_cubic.md)
  and its [Cartan interval estimate](../../../mathematics/fixed-map/physical_native_41_n34_all_raw_cubic_cartan_schur.md).
- [Three- and four-date sectors of the unweighted sixth coefficient](../../../mathematics/fixed-map/native_n34_sixth_date_sectors.md).

- [Five-date bound and the combined sign](../../../mathematics/fixed-map/native_n34_sixth_five_date_annex.md).

From the repository root, using Node.js:

```sh
node computations/verification/replay_native_n34_all_raw_cubic.mjs | cmp evidence/research/native_n34_taylor_sectors/cubic_expected.txt -
node --no-opt computations/verification/replay_native_n34_all_raw_cubic.mjs | cmp evidence/research/native_n34_taylor_sectors/cubic_expected.txt -
node computations/verification/replay_native_n34_sixth_date_sectors.cjs | cmp evidence/research/native_n34_taylor_sectors/sixth_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_date_sectors.cjs | cmp evidence/research/native_n34_taylor_sectors/sixth_expected.txt -
node computations/verification/replay_native_n34_sixth_five_date_annex.cjs | cmp evidence/research/native_n34_taylor_sectors/five_expected.txt -
node --no-opt computations/verification/replay_native_n34_sixth_five_date_annex.cjs | cmp evidence/research/native_n34_taylor_sectors/five_expected.txt -
```

These programs check finite word counts and directed integer or rational
inequalities. Printed decimal bounds are diagnostics; the strict tests
operate before conversion. The analytic proofs are the maintained notes
above. The third-coefficient bound does not justify discarding physical
higher orders. The sixth-order replay includes only the named date-count
sectors in the mathematical claim, not a sign assertion about the full
coefficient or a result on the infinite fixed-coupling tower.

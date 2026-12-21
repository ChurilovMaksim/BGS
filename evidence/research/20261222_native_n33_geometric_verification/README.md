# Independent geometric verification at N=41^33

This package accompanies the [geometric proof](../../../mathematics/fixed-map/native_n33_independent_geometric_sign.md). It verifies the arithmetic for the weaker, independently routed bound V_N>2.6715>8/3, using the original zero-character fixed-coupling operator. It does not verify the stronger four-clock constant by this route, any new dimension, or an asymptotic result.

Run from the repository root with Node.js. These scripts use directed BigInt rational arithmetic and do not allocate or diagonalize the physical matrix. Ordinary Node and Node --no-opt produce byte-identical outputs. The accompanying proof specifies the mathematical dependencies of these scalar checks.

From the repository root:

```sh
node computations/verification/replay_native_n33_geometric_matcher.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/matcher.json -
node --no-opt computations/verification/replay_native_n33_geometric_matcher.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/matcher.json -
node computations/verification/replay_native_n33_geometric_matched_ports.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/matched_ports.json -
node --no-opt computations/verification/replay_native_n33_geometric_matched_ports.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/matched_ports.json -
node computations/verification/replay_native_n33_geometric_dual.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/dual.json -
node --no-opt computations/verification/replay_native_n33_geometric_dual.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/dual.json -
node computations/verification/replay_native_n33_geometric_scalar.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/scalar.json -
node --no-opt computations/verification/replay_native_n33_geometric_scalar.cjs | cmp evidence/research/20261222_native_n33_geometric_verification/scalar.json -
```

SHA-256 of the executed source and retained standard output:

```text
862ac75565344190fe7805adf0a1a763175a247e12d0e3bcb4002d04a07724ba  computations/verification/replay_native_n33_geometric_matcher.cjs
2e21f5471b2288e01183e5bc43efc957eea94146a13559c0efaa65b6480859da  evidence/research/20261222_native_n33_geometric_verification/matcher.json
21d5d462242558e40e3b533917a7f7d5ae921e52516c6b1ac3511811f6955771  computations/verification/replay_native_n33_geometric_matched_ports.cjs
ca26ca1200f5d0fa9a6b5ebb49aecd3b94889e4900bf67af9f79f94060b8cc95  evidence/research/20261222_native_n33_geometric_verification/matched_ports.json
c3f0eba815b179609e3efc4f0aa1962bae6b5cbdb2029d75e8b6e6672573a36f  computations/verification/replay_native_n33_geometric_dual.cjs
b3ce59d2ba5f34e1bfcca2bb440e5ebc842c7848e9ac67a558f256a9ba329d48  evidence/research/20261222_native_n33_geometric_verification/dual.json
e48bda3aaad27436cf65bfea978d54db9cb71c47c57d0eb892bf3b7b825214c0  computations/verification/replay_native_n33_geometric_scalar.cjs
54be579bd7f967126cc6120022aedd1e3cc78196ca6483f21c5be647bcd86d12  evidence/research/20261222_native_n33_geometric_verification/scalar.json
```

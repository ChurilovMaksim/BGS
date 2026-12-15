# Matched bare spectral blocks in the original primitive complement

TRACE-748. See the [maintained analytic proof](../../../mathematics/fixed-map/physical_native_bare_complement_transport.md).
The positive spectral measure, matching domination, normalizations,
and original bilinear primitive mask were rederived and independently
checked. The finite Python replay and Lean guard check finite arithmetic
only; they do not prove the analytic limits or a full plateau law.

Local final manuscript Tectonic build PASS, 430 pages, PDF SHA-256
`da346a9b0cd3bcacee4b151ee348359d45bfab23260eaee587915b2b781d97ac`.
The separate GitHub pdfLaTeX build is not inferred from this local result.

Exact replay passed under normal Python and `-OO` with byte-identical
output SHA-256 `bb443d93ed114b6fa659f0e1e13d0caafa55b1791690bb7fbf1fafcb0c543702`.
It covers 960,799 actual bare dilation sites, 411,771 bare phase labels,
924 coarse group elements and all 44 finite canonical inequalities.
A separate Gaussian-rational normalization fixture covers 208 matchings,
3,744 coalesced atom inequalities, 880 signed-lag powers, 64 centered
bilinear tests, and 16 outside-clock signed masks. The fixture is not the
literal kicked operator. Six in-memory negative controls were independently
rejected with assertions stripped. The standalone finite Lean guard
compiled successfully with the pinned Lean 4.33.1.

The exact computations do not certify the analytic weak limit, signed
primitive complement asymptotics, or a full Lean/Lake build.

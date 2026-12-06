"use strict";
const assert = require("node:assert/strict");
// This checks the exact cyclic coverage and capped successor-count interface.
// It does not check the WKB norm estimate.
let masks = 0, cycles = 0, singleSeams = 0, endpointSeams = 0;
let edgeIncidences = 0, tripletIncidences = 0;
for (let m = 6; m <= 14; m++) {
  for (let r = 3; r <= Math.floor(m / 2); r++) {
    for (let mask = 1; mask < (1 << m); mask++) {
      const starts = Array.from({length: m}, (_, j) => j).filter(j => mask >> j & 1);
      const gaps = starts.map((j, i) => (starts[(i + 1) % starts.length] - j + m) % m || m);
      const cuts = gaps.flatMap((d, i) => d >= r - 1 ? [i] : []);
      const edges = new Set(), triples = new Set();
      for (const j of starts) {
        for (let d = 0; d < r - 1; d++) edges.add((j + d) % m);
        for (let d = 0; d < r - 2; d++) triples.add((j + d) % m);
      }
      const taken = new Set();
      if (!cuts.length) {
        assert.equal(edges.size, m); assert.equal(triples.size, m);
        cycles++;
      }
      for (const i of cuts) {
        const first = (i + 1) % starts.length;
        let j = first, span = r;
        while (gaps[j] < r - 1) {
          span += gaps[j];
          j = (j + 1) % starts.length;
        }
        assert.ok(span <= m + 1);
        if (span === m + 1) singleSeams++;
        if (gaps[j] === r - 1) endpointSeams++;
        for (let d = 0; d < span - 1; d++) {
          const a = (starts[first] + d) % m;
          assert.ok(edges.has(a) && !taken.has(a));
          taken.add(a); edgeIncidences++;
          if (d < span - 2) {
            assert.ok(triples.has(a)); tripletIncidences++;
          }
        }
      }
      if (cuts.length) assert.equal(taken.size, edges.size);
      masks++;
    }
  }
}
assert.deepEqual([masks, cycles, singleSeams, endpointSeams, edgeIncidences, tripletIncidences],
  [141991, 43085, 18825, 100608, 1101219, 900003]);
console.log({masks, cycles, singleSeams, endpointSeams, edgeIncidences, tripletIncidences});

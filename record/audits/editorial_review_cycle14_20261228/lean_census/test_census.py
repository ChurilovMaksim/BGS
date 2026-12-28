"""Real hosted log negative controls; mutations are not actual Lean failures."""
from pathlib import Path
import gzip
import re
import sys
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
from parse_census import parse, reconcile

COMMIT = "d6d34a4e57c311d5c9509fe6bd56be735fce5906"


class ExactHostedLogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = gzip.decompress((HERE / "hosted_job_161590971903.log.gz").read_bytes()).decode("utf-8")
        cls.first = next(l for l in cls.raw.splitlines() if "depends on axioms: [" in l and l.endswith("]"))

    def test_unknown_axiom(self):
        changed = self.raw.replace(self.first, self.first.replace("propext", "sorryAx"), 1)
        with self.assertRaisesRegex(ValueError, "unexpected axiom print"):
            parse(changed, ROOT)

    def test_bad_declaration(self):
        changed_line = re.sub(r": '(.+)' depends on axioms:", ": 'Invented.declaration' depends on axioms:", self.first)
        with self.assertRaisesRegex(ValueError, "does not match source directive"):
            parse(self.raw.replace(self.first, changed_line, 1), ROOT)

    def test_missing_print(self):
        changed = self.raw.replace(self.first + "\n", "", 1)
        with self.assertRaisesRegex(ValueError, "source/hosted print roster mismatch"):
            reconcile(parse(changed, ROOT), ROOT, COMMIT)

    def test_unclosed_multiline(self):
        lines = self.raw.splitlines()
        i = next(i for i, line in enumerate(lines) if "depends on axioms: [" in line and not line.endswith("]"))
        j = i + 1
        while not lines[j].endswith("]"):
            j += 1
        lines[j] = lines[j][:-1]
        with self.assertRaisesRegex(ValueError, "unexpected continuation|truncated"):
            parse("\n".join(lines), ROOT)


if __name__ == "__main__":
    unittest.main()

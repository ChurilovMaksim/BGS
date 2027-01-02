"""Concordance of the two immutable mathematical originals and the one unified manuscript.

No external converters are needed here. This checks exact ordered mathematical tokens
at presentation level and the author-to-maintained locator adapters, not theorem truth.
"""
from pathlib import Path
import hashlib
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]
EVIDENCE = ROOT / "evidence/research/neumann_20270102_genuine_powers"
MANIFEST = json.loads((EVIDENCE / "MANIFEST.json").read_text())
SOURCE_MAP = json.loads((EVIDENCE / "manuscript_source_map.json").read_text())
EXPECTED = {
    "BGS-TRACE-2771": ("142217ddbabf8bc1a123ae90e48db7c5c27e3ef6d4423aabe9be52cebfdc607e", 130),
    "BGS-TRACE-2772": ("7c6432e46d2f87e9f2bca9f3ab00753848c71a20aa3b1e7b9228b1aafaf310ac", 107),
}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def braces(text, start):
    if text[start:start + 1] != "{":
        raise ValueError("missing display argument")
    depth = 1
    for end in range(start + 1, len(text)):
        if text[end-1] != "\\":
            depth += int(text[end] == "{") - int(text[end] == "}")
        if depth == 0:
            return text[start+1:end], end + 1
    raise ValueError("unclosed display")

def originals(text):
    return [("inline", a) if a else ("display", b) for a, b in
            re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", text, re.S)]

def rendered(text):
    entries = []
    for match in re.finditer(r"\\\((.*?)\\\)|\\PowerFitDisplay(?=\{)", text, re.S):
        if match[1] is not None:
            entries.append(("inline", match[1]))
        else:
            body, pos = braces(text, match.end())
            tag, _ = braces(text, pos)
            if tag:
                if not re.fullmatch(r"\(\d+\)", tag):
                    raise ValueError("unexpected equation tag")
                body += r"\tag{" + tag[1:-1] + "}"
            entries.append(("display", body))
    return entries

def tokens(entries):
    # TeX's presentation-only inter-atom whitespace can differ. The exact
    # source and fragment bytes are pinned separately. Retain every command,
    # explicit math-space token, sign, delimiter, order, and equation tag.
    return [(kind, re.sub(r"\s+", "", body)) for kind, body in entries]

class GenuinePowerConcordance(unittest.TestCase):
    def test_exact_frozen_sources_mapped_once_in_the_one_manuscript(self):
        path = ROOT / SOURCE_MAP["section"]
        self.assertEqual(digest(path.read_bytes()), SOURCE_MAP["sha256"])
        rel = path.relative_to(ROOT / "manuscript").as_posix()
        self.assertEqual((ROOT/"manuscript/BGS_unified.tex").read_text().count(r"\input{"+rel+"}"), 1)
        fragments = path.read_text().split("% Full exact Markdown source SHA256 ")[1:]
        rows = MANIFEST["raw_source_and_adaptations"]
        self.assertEqual(len(fragments), len(EXPECTED))
        self.assertEqual(set(EXPECTED), {r["id"] for r in rows})
        for row, fragment in zip(rows, fragments, strict=True):
            raw = (ROOT / row["source"]).read_bytes()
            sha, count = EXPECTED[row["id"]]
            self.assertEqual(digest(raw), sha)
            self.assertEqual(fragment.splitlines()[0], sha)
            original = originals(raw.decode())
            self.assertEqual(len(original), count)
            self.assertEqual(tokens(original), tokens(rendered(fragment)))
            # The frozen input and maintained numerical change only locator.
            author = (ROOT / row["raw_verifier"]).read_text()
            old, new = (row["only_path_adapter"][k] for k in ("old", "new"))
            self.assertEqual(author.count(old), 1)
            self.assertEqual(author.replace(old, new), (ROOT / row["canonical_verifier"]).read_text())

    def test_wrong_sign_or_equation_number_is_not_a_presentation_equivalence(self):
        a = tokens(originals(r"\[a-b\tag{1}\] and \(c\)"))
        self.assertEqual(a, tokens(rendered(r"\PowerFitDisplay{a-b}{(1)} and \(c\)")))
        self.assertNotEqual(a, tokens(rendered(r"\PowerFitDisplay{a+b}{(1)} and \(c\)")))
        self.assertNotEqual(a, tokens(rendered(r"\PowerFitDisplay{a-b}{(2)} and \(c\)")))

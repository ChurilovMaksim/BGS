"""Exact phase-chain source, scoped proof and rendering checks; not analytic formalization."""
from pathlib import Path
import hashlib,json,unittest,re

ROOT=Path(__file__).resolve().parents[3]
E=ROOT/'evidence/research/neumann_20270102_phase_2775_2779'
MAN=json.loads((E/'MANIFEST.json').read_text())
CH='manuscript/unified_sections/neumann_20270102_phase_2775_2779.tex'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def tokens(src):
 return [re.sub(r'\s+','',a if a else b) for a,b in re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',src,re.S)]
class NativePhaseExactSource(unittest.TestCase):
 def test_manifest_and_frozen_source_hashes(self):
  for rel,h in MAN['assets'].items():self.assertEqual(sha(ROOT/rel),h,rel)
  self.assertEqual([x['raw_sha256'] for x in MAN['claims']],[
   'd8239f9c676b3ffba6af4d3960541d3f3bafd6e5d56874b0654bb527ee673661',
   '054ee9fe46846bd19b67a4bfc0e515bc945dc3920b8496816a5b5b2da92297d6',
   'f063852943464747e545cfba7399463af5eaa8cea896f01b11debc57f6f68be6',
   '7b8de371f9bc15597076c6e1b522d8148953997b9293dd176e033112d6fa0982',
   'fdcc63169707f149312672bf39733e0a731e10061db5a21a7b991d0015220893'])
 def test_scoped_raw_excerpt_and_formula_counts(self):
  x=MAN['claims'][0];raw=(ROOT/x['raw_full_source']).read_text().splitlines(keepends=True)
  kept=raw[:17]+raw[27:72]
  edit=json.loads((E/'2775/scope_edit_receipt.json').read_text())
  self.assertEqual(kept[2].count(edit['removed_line3_sentence']),1)
  kept[2]=kept[2].replace(edit['removed_line3_sentence'],'')
  self.assertEqual(''.join(kept),(ROOT/x['exact_source']).read_text())
  self.assertEqual(x['sha256'],'781b5491b1fb358192cc0daa5b661a0d74c1bb42940060899945c665fef6e907')
  for x in MAN['claims']:
   text=(ROOT/x['exact_source']).read_text()
   self.assertEqual(len(tokens(text)),x['ordered_original_formula_tokens'])
   self.assertEqual(len(re.findall(r'\\\[.*?\\\]',text,re.S)),x['display_count'])
 def test_exact_render_order_and_registry(self):
  text=(ROOT/CH).read_text();offset=-1
  rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for x in MAN['claims']:
   rendered=(ROOT/x['rendered_source']).read_text()
   next_offset=text.find(rendered);self.assertGreater(next_offset,offset);offset=next_offset
   self.assertEqual(rows[x['id']]['dependencies'],x['dependencies'])
   self.assertEqual(rows[x['id']]['boundary'],x['scope'])
   self.assertEqual(rows[x['id']]['proof_dependencies'],[x['exact_source']])
  self.assertEqual((ROOT/'manuscript/BGS_unified.tex').read_text().count(r'\input{unified_sections/neumann_20270102_phase_2775_2779.tex}'),1)
  self.assertIn('inverse calendar',rows['BGS-TRACE-2775']['boundary'])
  self.assertIn('no transfer to a single selected zero character',rows['BGS-TRACE-2778']['boundary'])
  self.assertIn('Full Wick interference not evaluated',rows['BGS-TRACE-2779']['boundary'])
 def test_adverse_math_token_mutation(self):
  s=r'\(d/N^2\) and \[e^{i\Gamma/N}\]'
  self.assertNotEqual(tokens(s),tokens(s.replace('i\\Gamma','-i\\Gamma')))
  self.assertNotEqual(tokens(s),tokens(s.replace('d/N^2','d/N')))

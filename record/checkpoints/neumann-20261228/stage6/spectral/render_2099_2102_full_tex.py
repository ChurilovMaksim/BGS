#!/usr/bin/env python3
"""Lossless math-preserving full rendering of three frozen manuscripts. Figures, excerpts and paraphrase are not substituted."""
from pathlib import Path
import hashlib,re
P=Path(__file__).parent
files=[
('native_full_record_logarithmic_position_resolution_ward','52f08a86b6252ba3969c079774d5dc080079a2fa8d16eddf0c415ee6bebde8b7'),
('odd_unweighted_peak_inverse_and_two_crystal_instability','3a7c58584986be9650c4ca8bc80b62d8d6c5012ec8fbf4f053795041714070a6'),
('exact_trace_packet_cubic_phase_ambiguity','7c3ab9040e29c17f24e0e7bcbebf5fb6af36cc5195dfab933436bec58e488670')]
pat=r'\\\[.*?\\\]|\\\(.*?\\\)|\$[^$]*\$'
for stem,sha in files:
 src=(P/(stem+'.md')).read_bytes()
 if hashlib.sha256(src).hexdigest()!=sha:raise RuntimeError('source SHA mismatch')
 s=src.decode();buf=[]
 def put(s):
  buf.append(s);return '\x01'+str(len(buf)-1)+'\x02'
 before=re.findall(pat,s,flags=re.S);s=re.sub(pat,lambda m:put(m[0]),s,flags=re.S)
 def path(m):return put(r'\texttt{'+m[0].replace('_',r'\_\allowbreak{}')+'}')
 s=re.sub(r'[a-z_]+\.md',path,s)
 s=re.sub(r'\b[0-9a-f]{64}\b',lambda m:put(r'\texttt{'+r'\allowbreak{}'.join(m[0][j:j+8] for j in range(0,64,8))+'}'),s)
 s=re.sub(r'\*\*(.*?)\*\*',lambda m:r'\textbf{'+m[1]+'}',s)
 s=re.sub(r'\*([^*]+)\*',lambda m:r'\emph{'+m[1]+'}',s)
 s=s.replace('–','--').replace('—','---').replace('’',"'").replace('§',r'\S{}')
 s=re.sub(r'(?m)^## (.+)$',lambda m:r'\subsubsection*{'+m[1]+'}',s);s=re.sub(r'(?m)^# (.+)$',lambda m:r'\subsection*{'+m[1]+'}',s)
 # Keep source's numbers and paragraph order while using ordinary LaTeX enumeration, rather than Markdown soft-line concatenation.
 s=re.sub(r'(?m)^(\d+)\. (.*)$',lambda m:r'\par\noindent '+m[1]+'. '+m[2],s)
 for i in reversed(range(len(buf))):s=s.replace('\x01'+str(i)+'\x02',buf[i])
 for eq in before:
  if eq.startswith(r'\[') and 'h_i(u)=U_' in eq: s=s.replace(eq,r'{\small '+eq+r'}')
 if re.findall(pat,s,flags=re.S)!=before:raise RuntimeError('mathematical expressions altered')
 out='% Full mathematical source '+stem+'.md; SHA-256 '+sha+'\n'+r'\begingroup\raggedright'+'\n'+s+r'\par\endgroup'+'\n'
 f=P/(stem+'_full.tex');f.write_text(out);print(f.name,hashlib.sha256(f.read_bytes()).hexdigest(),len(before),'exact math spans')

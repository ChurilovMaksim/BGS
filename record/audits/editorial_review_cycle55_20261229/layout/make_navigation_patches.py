from pathlib import Path
import difflib,hashlib,re
root=Path('/workspace/shared/bgs-cycle54-integration')
def one(text,old,new):
 if text.count(old)!=1:raise ValueError((old,text.count(old)))
 return text.replace(old,new)
def diff(path,old,new):
 return ''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+path,tofile='b/'+path,n=3))
p='manuscript/BGS_unified.tex'
old=(root/p).read_text()
new=one(old,r'\input{appendix_a_claim_index.tex}'+'\n',r'\clearpage'+'\n'+r'\phantomsection\addcontentsline{toc}{section}{Appendix A: Claim index}'+'\n'+r'\input{appendix_a_claim_index.tex}'+'\n')
new=one(new,r'\input{appendix_c_scope_concordance.tex}'+'\n',r'\clearpage'+'\n'+r'\input{appendix_c_scope_concordance.tex}'+'\n')
new=one(new,r'\input{supplement_verbatim.tex}'+'\n',r'\clearpage'+'\n'+r'\phantomsection\addcontentsline{toc}{section}{Supplement: verbatim listings}'+'\n'+r'\input{supplement_verbatim.tex}'+'\n')
new=one(new,r'\input{unified_bibliography.tex}'+'\n',r'\clearpage'+'\n'+r'\phantomsection\addcontentsline{toc}{section}{References}'+'\n'+r'\input{unified_bibliography.tex}'+'\n')
inputs=lambda t:re.findall(r'^\\input\{([^{}]+)\}',t,re.M)
if inputs(old)!=inputs(new):raise ValueError('input order changed')
Path('master-navigation-only.patch').write_text(diff(p,old,new))
Path('master-candidate.tex').write_text(new)
# Separate because the source file that embeds a divider also embeds mathematics;
# this changes only an omitted TOC line, not a single preexisting byte.
p='manuscript/unified_sections/ch07_floquet_coboundary_resonance.tex';old=(root/p).read_text()
anchor=r'\part*{Chapter 7 --- Floquet, coboundary and smooth resonance fields (continued)}'+'\n'
line=r'\addcontentsline{toc}{part}{Chapter 7 --- Floquet, coboundary and smooth resonance fields (continued after weighted echoes)}'+'\n'
new=one(old,anchor,anchor+line)
if new.replace(line,'')!=old:raise ValueError('original bytes not preserved')
Path('nested-divider-navigation-only.patch').write_text(diff(p,old,new))
print('two navigation-only patches: input order stable; nested original proof bytes retained by single exact-line insertion')

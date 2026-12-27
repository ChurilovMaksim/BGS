#!/usr/bin/env python3
"""Supply a local aligned layout for exactly one submitted multi-column split without changing its formula bytes."""
from pathlib import Path
import argparse,hashlib,subprocess
if not __debug__:raise RuntimeError('Assertions required')
C='d30dcf1d64f6f26e3d2e87d1921d939e1c65a347';T='fc157d61774e609d0c898d3c14b007c2d1350314';F='manuscript/unified_sections/fixed_map_frontier.tex';H=lambda b:hashlib.sha256(b).hexdigest();bslash=chr(92);prefix=bslash+'begingroup'+bslash+'let'+bslash+'split'+bslash+'aligned'+bslash+'let'+bslash+'endsplit'+bslash+'endaligned ';suffix=bslash+'endgroup{}'
def correct(s):
 phrase='Here is a matching finite lower mechanism.';start=s.index(phrase);i=s.index(r'\[\begin{split}',start);j=s.index(r'\tag{4}\]',i)+len(r'\tag{4}\]');part=s[i:j];assert H(part.encode())=='ae4350ab8a3f16458d119d0a70bac353ee5a9ee5312447faa7daf267676bc5c9' and part.count('&&')==2 and part.count(r'\begin{split}')==part.count(r'\end{split}')==1;assert len(replacement:=prefix+part+suffix)>len(part);return s[:i]+replacement+s[j:]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--apply',action='store_true');a=p.parse_args();g=lambda *x:subprocess.check_output(['git','-C',str(a.repo),*x]);assert (g('rev-parse','HEAD').decode().strip(),g('rev-parse','HEAD^{tree}').decode().strip())==(C,T) and not g('status','--porcelain');f=a.repo/F;old=f.read_text();new=correct(old);assert new.replace(prefix,'',1).replace(suffix,'',1)==old if suffix not in old else new==correct(old);print('Scoped layout correction, original and after:',H(old.encode()),H(new.encode()))
 if a.apply:f.write_text(new)
if __name__=='__main__':main()

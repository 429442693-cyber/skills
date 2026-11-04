#!/usr/bin/env python3
"""Check portability, token coverage and theme-only structural invariants; no third-party packages."""
import hashlib,json,pathlib,re,subprocess,sys,tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validate():
 with tempfile.TemporaryDirectory(prefix='huixin-ui-') as temp:
  tmp=pathlib.Path(temp)
  for name,color in [('default',None),('purple','#6F42C1'),('pale','#CCEEFF')]:
   cmd=[sys.executable,str(ROOT/'scripts/export_ui.py'),'--output',str(tmp/name)]
   if color:cmd+=['--primary',color]
   subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL)
  for f in ['framework.css','components.css','framework.tokens.css','framework.tokens.json']:
   assert len({digest(tmp/m/f) for m in ['default','purple','pale']})==1,('Theme changed structural layer',f)
  assert len({digest(tmp/m/'theme.css') for m in ['default','purple','pale']})==3,'Themes did not change'
  base=tmp/'default';defs=set();refs=set()
  for f in ['theme.css','framework.tokens.css']:
   defs.update(re.findall(r'--ui-([\w-]+)\s*:',(base/f).read_text()))
  for f in ['framework.css','components.css','framework.tokens.css']:
   s=(base/f).read_text();refs.update(re.findall(r'var\(--ui-([\w-]+)',s));assert not re.search(r'#[a-fA-F0-9]{3,8}\b|rgba?\(',s),('Color leaked to structural layer',f)
  assert not refs-defs,('Undefined design tokens',refs-defs)
 for p in [ROOT/'SKILL.md',*ROOT.glob('references/0*.md')]:
  for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
   if not target.startswith(('http','#')):assert (p.parent/target).exists(),('Broken skill link',p.name,target)
 print(json.dumps({'valid':True,'themes':3,'structuralLayersUnchanged':True,'undefinedTokens':0,'colorIsolation':True,'referenceLinks':True,'note':'Browser QA remains necessary for actual target pages and interactions.'},ensure_ascii=False))
if __name__=='__main__':validate()

#!/usr/bin/env python3
"""Export three independent Huixin UI layers. Python standard library only."""
import argparse,colorsys,json,pathlib,re,shutil
ROOT=pathlib.Path(__file__).resolve().parents[1]
def rgb(s):
 if not re.fullmatch(r'#[0-9a-fA-F]{6}',s):raise ValueError('Primary must be a six-digit hex color, e.g. #00617D')
 return tuple(int(s[i:i+2],16)/255 for i in (1,3,5))
def hx(c):return '#'+''.join(f'{max(0,min(255,round(x*255))):02X}' for x in c)
def mix(a,b,t):return tuple(x*(1-t)+y*t for x,y in zip(a,b))
def lum(c):return sum(x*w for x,w in zip([x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c],(.2126,.7152,.0722)))
def ratio(a,b):a,b=sorted((lum(a),lum(b)));return (b+.05)/(a+.05)
def darken_for_white(c):
 while ratio(c,(1,1,1))<4.5:c=mix(c,(0,0,0),.04)
 return c

def export(out,primary=None,custom=None):
 out=pathlib.Path(out).resolve();out.mkdir(parents=True,exist_ok=True)
 v=ROOT/'assets/v2';theme=json.loads((v/'theme.tokens.json').read_text());framework=json.loads((v/'framework.tokens.json').read_text())
 if primary:
  original=rgb(primary);c=darken_for_white(original);white=(1,1,1);black=(0,0,0)
  for mode,t in theme['modes'].items():
   dark=mode=='dark';start=darken_for_white(mix(c,white,.06)) if dark else c
   end=darken_for_white(mix(original,white,.10));text=mix(original,white,.65) if dark else c
   replacements={'brand':hx(text),'action-solid':hx(start),'action-solid-hover':hx(mix(start,black,.18)),'action-end':hx(end),'action-text':hx(text),'action-text-hover':hx(mix(text,white,.2) if dark else mix(text,black,.18)),'selected-bg':hx(mix(c,white,.91) if not dark else mix(c,black,.64)),'hx-nav-start':hx(mix(c,black,.38)),'hx-nav-end':hx(mix(c,black,.68)),'hx-nav-accent':hx(mix(original,white,.65)),'hx-brand-start':hx(start),'hx-brand-end':hx(end),'hx-nav-active-surface':f'linear-gradient(100deg, {hx(original)}44, {hx(original)}1C)','hx-nav-selected-border':hx(mix(original,white,.6))+'55','hx-chart-accent':hx(text),'data-series-1':hx(mix(original,white,.45) if dark else original),'chart-bar-highlight':hx(mix(original,white,.75)),'hx-chart-gradient-highlight':hx(mix(original,white,.82)),'on-action':'#FFFFFF'}
   if dark:
    glass_start=hx(mix(c,black,.73));glass_end=hx(mix(c,black,.86));glass_border=hx(mix(c,white,.35))
    replacements.update({'dialog-glass-surface':f'linear-gradient(135deg, {glass_start}F5, {glass_end}F0)','dialog-glass-border':glass_border+'A3','dialog-panel-surface':glass_start+'B8','dialog-section-surface':hx(mix(c,black,.6))+'A8','dialog-control-surface':glass_end+'E6','dialog-overlay':hx(mix(c,black,.9))+'7A'})
   else:
    glass_start=hx(mix(original,white,.98));glass_end=hx(mix(original,white,.92));glass_border=hx(mix(original,white,.72))
    replacements.update({'dialog-glass-surface':f'linear-gradient(135deg, {glass_start}EB, {glass_end}E6)','dialog-glass-border':glass_border+'C7','dialog-panel-surface':'rgba(255,255,255,0.64)','dialog-section-surface':hx(mix(original,white,.88))+'9E','dialog-control-surface':'rgba(255,255,255,0.84)','dialog-overlay':hx(mix(c,black,.4))+'33'})
   t.update(replacements)
  theme['name']='custom-'+primary[1:].lower();theme['requestedPrimary']=primary;theme['accessibleActionPrimary']=hx(c)
 if custom:
  patch=json.loads(pathlib.Path(custom).read_text())
  unknown=set(patch)-{'light','dark'}
  if unknown:raise ValueError('Theme JSON must contain only light/dark objects')
  for mode,values in patch.items():
   if not isinstance(values,dict):raise ValueError('Theme mode must be an object')
   bad=set(values)-set(theme['modes'][mode])
   if bad:raise ValueError('Unknown theme roles: '+str(sorted(bad)))
   for value in values.values():
    if not isinstance(value,str) or any(x in value for x in [';','{','}','url(','@import']):raise ValueError('Invalid theme value')
   theme['modes'][mode].update(values)
 for mode,t in theme['modes'].items():
  if ratio(rgb(t['on-action']),rgb(t['action-solid']))<4.5:raise ValueError(f'{mode}: primary text contrast must be >= 4.5')
 selectors={ 'light':':root, [data-hx-theme="light"]', 'dark':'[data-hx-theme="dark"]'}
 css='/* COLOR ONLY. Generated from theme.tokens.json; framework and components are unchanged. */\n'
 for mode,values in theme['modes'].items():css+=selectors[mode]+' {\n'+''.join(f'  --ui-{k}: {val};\n' for k,val in values.items())+'}\n'
 (out/'theme.css').write_text(css)
 common=framework['common'];(out/'framework.tokens.css').write_text(':root, [data-hx-theme] {\n'+''.join(f'  --ui-{k}: {val};\n' for k,val in common.items())+'}\n')
 for f in ['framework.css','components.css','icons.svg','regression-fixture.html']:shutil.copyfile(v/f,out/f)
 (out/'ui-kit.css').write_text('@import "theme.css";\n@import "framework.tokens.css";\n@import "framework.css";\n@import "components.css";\n')
 (out/'theme.tokens.json').write_text(json.dumps(theme,ensure_ascii=False,indent=2))
 shutil.copyfile(v/'framework.tokens.json',out/'framework.tokens.json')
 (out/'gallery.html').write_text((ROOT/'assets/gallery.html').read_text().replace('v2/',''))
 print(json.dumps({'output':str(out),'theme':theme['name'],'layers':['framework.css','components.css','theme.css'],'primary':theme.get('accessibleActionPrimary',theme['modes']['light']['action-solid'])},ensure_ascii=False))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);p.add_argument('--primary');p.add_argument('--theme-json');a=p.parse_args()
 try:export(a.output,a.primary,a.theme_json)
 except (ValueError,KeyError,json.JSONDecodeError) as e:p.error(str(e))

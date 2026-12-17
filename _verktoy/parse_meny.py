import re,html,json,sys,pathlib
sys.stdout.reconfigure(encoding='utf-8')
src=pathlib.Path(sys.argv[1]); out=[]
def t(x): return html.unescape(re.sub(r'<[^>]+>','',x)).strip()
for p in sorted((src/'meny').glob('*.html')):
    s=p.read_text(encoding='utf-8')
    m=re.search(r'<h1 class="h2-small is-menu-item">(.*?)</h1>\s*<p class="menu_item_description[^"]*">(.*?)</p>',s,re.S)
    if not m: print('SKIP',p.name); continue
    d={'slug':p.stem,'name':t(m.group(1)),'desc':t(m.group(2))}
    rt=re.search(r'class="rich-text is-menu-item(?![^"]*w-condition-invisible)[^"]*">(.*?)</div>',s,re.S)
    d['long']=t(rt.group(1)) if rt else ''
    for k,v in re.findall(r'<div class="menu_item_details-row"><div>(.*?)</div><div>(.*?)</div></div>',s): d[t(k)]=t(v)
    def tags(h):
        i=s.find('>'+h+'</h1>');
        if i<0: return []
        j=s.find('menu_item_container',i); seg=s[i:j if j>0 else i+8000]
        if 'w-dyn-empty' in seg and 'tag_item' not in seg: return []
        return [t(x) for x in re.findall(r'<div class="tag_emoji">.*?</div><div>(.*?)</div>',seg)]
    d['ingredienser']=tags('Ingredienser'); d['allergener']=tags('Allergi')
    imgs=re.findall(r'<img[^>]*class="image relative"[^>]*>',s)
    img=None
    for i in imgs:
        a=re.search(r'src="([^"]+)"',i).group(1)
        if 'bilde-kommer' not in a: img=a.replace('../','',1)
    d['img']=img
    out.append(d)
json.dump(out,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out),'retter;',sum(1 for d in out if d['img']),'med bilde')
print(Counter(d.get('Type') for d in out))
print(json.dumps(out[0],ensure_ascii=False))

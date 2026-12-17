import re,json,sys,shutil,pathlib
sys.stdout.reconfigure(encoding='utf-8')
src=pathlib.Path(sys.argv[1]); dst=pathlib.Path(sys.argv[2]); dst.mkdir(parents=True,exist_ok=True)
meny=json.load(open(sys.argv[3],encoding='utf-8'))
for d in meny:
    if d['img']:
        f=src/d['img']; ext=f.suffix.lower().replace('jpeg','jpg')
        name=f"rett-{d['slug']}{ext}"; shutil.copy2(f,dst/name); d['bilde']='images/'+name
    else: d['bilde']=None
json.dump(meny,open(sys.argv[3],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
s=(src/'index.html').read_text(encoding='utf-8')
home=sorted(set(re.findall(r'<img[^>]+src="([^"]+\.(?:webp|jpg|jpeg|png))"',s)))
used={d['img'] for d in meny}
for h in home:
    if any(x in h for x in ['bilde-kommer','placeholder','webclip','favicon']) or h in used: continue
    n=re.sub(r'^[0-9a-f]{24}_','',pathlib.Path(h).name).lower()
    shutil.copy2(src/h,dst/('foto-'+n)); print('home',n)
for k in ['654950ee0bc77e3430922e3c_logo.svg','653062d7800afd45b3309bf9_favicon.png','653062cee54f8a4e9c6a4208_webclip.png']:
    shutil.copy2(src/'cdn.prod.website-files.com/652b471987d36e6c66504bbe'/k,dst/re.sub(r'^[0-9a-f]{24}_','',k))
shutil.copy2(src/'assets-global.website-files.com/652b471987d36e6c66504bbe/6568f485667dc66d07fb7d65_delivery_v2-transcode.mp4',dst/'levering.mp4')
print(len(list(dst.iterdir())),'filer')

import re,html,sys
sys.stdout.reconfigure(encoding='utf-8')
def txt(f):
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S)
    s=re.sub(r'<[^>]+>','\n',s); s=html.unescape(s)
    return '\n'.join(l.strip() for l in s.split('\n') if l.strip())
for f in sys.argv[1:]:
    print('=====',f); print(txt(f)[:7000])

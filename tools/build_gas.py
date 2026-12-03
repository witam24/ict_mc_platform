# 把 index.html、questions-c.js、app.js 合併成 Apps Script 用的單一檔案 gas/Index.html
import sys,os
d=sys.argv[1] if len(sys.argv)>1 else '.'
html=open(os.path.join(d,'index.html'),encoding='utf-8').read()
for f in ['questions-c.js','questions-d.js','app.js']:
    js=open(os.path.join(d,f),encoding='utf-8').read()
    assert '</script' not in js.lower(), f
    tag=f'<script src="{f}"></script>'
    assert tag in html
    html=html.replace(tag,'<script>\n'+js+'\n</script>')
html=html.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n','')
html=html.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
open(os.path.join(d,'gas','Index.html'),'w',encoding='utf-8').write(html)
print('Index.html',len(html.encode()),'bytes')

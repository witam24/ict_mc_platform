# 把 index.html、questions-c.js、app.js 合併成 Apps Script 用的單一檔案 gas/Index.html
import sys,os,re
d=sys.argv[1] if len(sys.argv)>1 else '.'
html=open(os.path.join(d,'index.html'),encoding='utf-8').read()
for f in ['questions-a.js','questions-b.js','questions-c.js','questions-d.js','questions-e.js','questions-dse.js','app.js']:
    js=open(os.path.join(d,f),encoding='utf-8').read()
    assert '</script' not in js.lower(), f
    m=re.search(r'<script src="'+re.escape(f)+r'(\?[^"]*)?"></script>',html)
    assert m,f
    html=html[:m.start()]+'<script>\n'+js+'\n</script>'+html[m.end():]
html=re.sub(r'<script src="(https://www\.gstatic\.com/firebasejs/[^"]+|firebase-config\.js[^"]*)"></script>\n?','',html)
html=html.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n','')
html=html.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
open(os.path.join(d,'gas','Index.html'),'w',encoding='utf-8').write(html)
print('Index.html',len(html.encode()),'bytes')

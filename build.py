import json
t=open('src/page_tpl.html').read()
kb=open('src/kb.txt').read().replace('\\','\\\\').replace('`','\\`').replace('${','\\${')
faq=json.dumps(json.load(open('src/faq.json')),ensure_ascii=False).replace('<','\\u003c')
out=t.replace('__LOGOBLUE__',open('src/logo_blue.b64').read().strip()).replace('__LOGO__',open('src/logo.b64').read().strip()).replace('__KB__',kb).replace('__FAQ__',faq)
open('index.html','w').write(out)

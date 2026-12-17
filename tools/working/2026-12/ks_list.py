import re,sys,html
for path in sys.argv[1:]:
    s=open(path,encoding='utf-8',errors='replace').read()
    print('==',path.split('/')[-1],len(s))
    # anchors to pdf with nearby text
    for m in re.finditer(r'<a[^>]+href="([^"]+\.pdf[^"]*)"[^>]*>(.*?)</a>',s,flags=re.S|re.I):
        href=html.unescape(m.group(1)); txt=re.sub(r'<[^>]+>',' ',m.group(2)); txt=re.sub(r'\s+',' ',html.unescape(txt)).strip()
        if re.search(r'ollektiv|-024-|-025-|Nr\. 24|Nr\. 25|anlagefonds',href+' '+txt,flags=re.I):
            print(' ',txt[:200],'|',href)

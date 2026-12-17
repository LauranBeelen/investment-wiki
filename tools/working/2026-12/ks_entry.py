import re,sys,html
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
for key in sys.argv[2:]:
    i=s.find(key)
    seg=s[max(0,i-1800):i+700]
    t=re.sub(r'<[^>]+>',' ',seg); t=re.sub(r'\s+',' ',html.unescape(t)).strip()
    print('--',key,'\n',t[-1500:])

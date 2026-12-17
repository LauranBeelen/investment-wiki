"""Compare letters and digits of a Fedlex HTML with its capture body. Usage: python3 -I fedlex_check.py file.html body.md"""
import re, sys
from bs4 import BeautifulSoup
s=BeautifulSoup(open(sys.argv[1],encoding='utf-8').read(),'lxml')
r=s.find(id='lawcontent')
for sp in r.find_all('span',attrs={'data-message':True}): sp.extract()
src=r.get_text()
cap=open(sys.argv[2],encoding='utf-8').read()
cap=re.sub(r'Fussnote (\S+): ', r'\1', cap)
cap=re.sub(r'\[Capture note:[^\]]*\]','',cap)
cap=re.sub(r'^\[\d+\] ','',cap,flags=re.M)
cap=cap.translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹","0123456789"))
ok=True
for name,pat in (('letters',r'[^A-Za-zÄÖÜäöüßéèàçâêîôûëïÉÈÀ]'),('digits',r'[^0-9]')):
    a,b=re.sub(pat,'',src),re.sub(pat,'',cap)
    print(name,len(a),len(b),a==b)
    if a!=b:
        ok=False
        i=next((k for k in range(min(len(a),len(b))) if a[k]!=b[k]),min(len(a),len(b)))
        print('  first difference at',i); print('  src:',a[max(0,i-60):i+100]); print('  cap:',b[max(0,i-60):i+100])
tags={}
for t in r.find_all(True): tags[t.name]=tags.get(t.name,0)+1


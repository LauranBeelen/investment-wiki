import sys, json, subprocess, urllib.parse
def q(sr):
    query = '''
PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT DISTINCT ?act ?date ?file WHERE {
  ?act jolux:classifiedByTaxonomyEntry ?te . ?te skos:notation ?n . FILTER(str(?n) = "%s")
  ?cons jolux:isMemberOf ?act ; jolux:dateApplicability ?date ; jolux:isRealizedBy ?expr .
  ?expr jolux:language <http://publications.europa.eu/resource/authority/language/DEU> ; jolux:isEmbodiedBy ?manif .
  ?manif jolux:isExemplifiedBy ?file .
} ORDER BY DESC(?date) LIMIT 60''' % sr
    r = subprocess.run(["curl","-sS","-m","60","-H","Accept: application/sparql-results+json","--data-urlencode","query="+query,"https://fedlex.data.admin.ch/sparqlendpoint"],capture_output=True,text=True)
    try: d=json.loads(r.stdout)
    except Exception as e: print(sr,'ERR',r.stdout[:300],r.stderr[:200]); return
    rows=[(b['date']['value'],b['act']['value'],b['file']['value']) for b in d['results']['bindings']]
    print('==',sr,len(rows))
    seen=set()
    for dte,act,f in rows:
        if dte in seen and not f.endswith('.html'): continue
        if f.endswith('.html') or f.endswith('.pdf'):
            print('  ',dte,f)
        seen.add(dte)
        if len(seen)>4: break
for sr in sys.argv[1:]: q(sr)

from pathlib import Path
import json
base=Path(__file__).resolve().parent
m=json.loads((base/'data/capas.json').read_text(encoding='utf-8'));d={}
for item in m:
    obj=json.loads((base/'data'/item['filename']).read_text(encoding='utf-8'))
    if obj.get('type')!='FeatureCollection': raise ValueError(item['filename']+' no es FeatureCollection')
    d[item['id']]=obj;item['count']=len(obj['features'])
(base/'data/capas.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
(base/'datasets.js').write_text('window.LUX_DATA = '+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';\nwindow.LUX_MANIFEST = '+json.dumps(m,ensure_ascii=False)+';',encoding='utf-8')

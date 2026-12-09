import urllib.request,json
base='http://127.0.0.1:8765/api/'
try:
    with urllib.request.urlopen(base+'environment',timeout=10) as r:token=json.load(r)['token']
    req=urllib.request.Request(base+'shutdown',data=b'{}',headers={'Content-Type':'application/json','X-PU-Token':token});urllib.request.urlopen(req,timeout=10).close();print('Server stopped.')
except Exception as e:print('Server unavailable:',e)

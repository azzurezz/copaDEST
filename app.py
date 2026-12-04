from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json, secrets, socket, threading, os, sys
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent
DATA=json.loads((ROOT/'dados.json').read_text(encoding='utf-8'))
STATE=ROOT/'resultados.json'
KEY=secrets.token_urlsafe(16)
lock=threading.Lock()
def fresh(): return {'scores':{},'draws':{},'rev':0}
try: state=json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else fresh()
except Exception: sys.exit('resultados.json inválido. Faça uma cópia antes de reparar ou remover o arquivo.')
class Handler(BaseHTTPRequestHandler):
 def send(self,code,data,typ='application/json; charset=utf-8'):
  if not isinstance(data,bytes): data=json.dumps(data,ensure_ascii=False).encode()
  self.send_response(code);self.send_header('Content-Type',typ);self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def do_GET(self):
  path=urlparse(self.path).path
  if path=='/': self.send(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
  elif path=='/api/data': self.send(200,DATA)
  elif path=='/api/state':
   with lock:self.send(200,state)
  else:self.send(404,{'error':'Não encontrado'})
 def do_POST(self):
  global state
  if self.path!='/api/state' or self.headers.get('X-Admin-Key')!=KEY: return self.send(403,{'error':'Acesso de edição não autorizado. Abra o link de controle no terminal.'})
  try:
   size=int(self.headers.get('Content-Length','0'))
   if size>100000:raise ValueError('Dados muito grandes')
   new=json.loads(self.rfile.read(size));scores=new['scores'];draws=new['draws']
   if not isinstance(scores,dict) or not isinstance(draws,dict):raise ValueError('Dados inválidos')
   for gid,s in scores.items():
    if gid not in DATA['games'] or s['status'] not in ['live','done'] or any(type(s[x]) is not int or not 0<=s[x]<=999 for x in ['a','b']) or (s['status']=='done' and s['a']==s['b']):raise ValueError('Placar inválido')
   with lock:
    if new['rev']!=state['rev']:return self.send(409,{'error':'Dados atualizados em outra tela. Tente novamente.'})
    new={'scores':scores,'draws':draws,'rev':state['rev']+1};tmp=STATE.with_suffix('.tmp');tmp.write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(tmp,STATE);state=new;self.send(200,state)
  except (ValueError,KeyError,TypeError) as e:self.send(400,{'error':str(e)})
 def log_message(self,*args):pass
if __name__=='__main__':
 port=int(sys.argv[1]) if len(sys.argv)>1 else 8765
 try:
  with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:s.connect(('192.0.2.1',80));ip=s.getsockname()[0]
 except OSError:ip='127.0.0.1'
 server=ThreadingHTTPServer(('0.0.0.0',port),Handler)
 print(f'CONTROLE: http://localhost:{port}/?controle={KEY}\nTV (mesmo computador): http://localhost:{port}/?tv=1\nTV (outro aparelho na rede): http://{ip}:{port}/?tv=1\nMantenha este terminal aberto. Ctrl+C encerra.\n',flush=True)
 try:server.serve_forever()
 except KeyboardInterrupt:server.server_close()

import http.server,json,os,selectors,subprocess,threading,time
from pathlib import Path
scenario=os.environ['PROBE_SCENARIO'];home=Path(os.environ['HOME']);captured=[];events=[]
class Fake(http.server.BaseHTTPRequestHandler):
 def do_POST(self):
  body=self.rfile.read(int(self.headers['Content-Length']));captured.append(dict(path=self.path,payload=json.loads(body)))
  self.send_response(400);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(b'{"error":{"message":"Deliberate local capture; no inference","type":"invalid_request_error"}}')
 def log_message(self,*args):pass
server=http.server.HTTPServer(('127.0.0.1',0),Fake);threading.Thread(target=server.serve_forever,daemon=True).start();port=server.server_port
command=['/usr/local/bin/codex','-c','model="native-probe-no-inference"','-c','model_provider="capture"','-c','model_providers.capture.name="Local capture only"','-c',f'model_providers.capture.base_url="http://127.0.0.1:{port}/v1"','-c','model_providers.capture.requires_openai_auth=false','-c','model_providers.capture.wire_api="responses"','-c','model_providers.capture.request_max_retries=0','-c','model_providers.capture.stream_max_retries=0','-c','model_providers.capture.supports_websockets=false','-c','web_search="disabled"','app-server']
p=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True);sel=selectors.DefaultSelector();sel.register(p.stdout,selectors.EVENT_READ)
def send(x):events.append(dict(direction='request',message=x));p.stdin.write(json.dumps(x)+'\n');p.stdin.flush()
def until(ident):
 end=time.monotonic()+12
 while time.monotonic()<end:
  if not sel.select(.2):continue
  line=p.stdout.readline()
  if not line:raise RuntimeError('server exited')
  x=json.loads(line);events.append(dict(direction='response',message=x))
  if x.get('id')==ident:
   if 'error' in x:raise RuntimeError(str(x['error']))
   return x
 raise TimeoutError('protocol response deadline')
result=dict(scenario=scenario,model_inferences=0,local_capture=True)
try:
 send(dict(id=0,method='initialize',params=dict(clientInfo=dict(name='skills-native-capture',version='0.1.0'),capabilities=dict(experimentalApi=True))));until(0);send(dict(method='initialized',params={}))
 send(dict(id=1,method='skills/list',params=dict(cwds=['/project'],forceReload=True)));discovery=until(1)
 send(dict(id=2,method='thread/start',params=dict(cwd='/project',model='native-probe-no-inference',modelProvider='capture',approvalPolicy='never',sandbox='read-only',ephemeral=True,baseInstructions='Local native loading probe. No model is connected.',developerInstructions='Use only public synthetic probe data.')));thread=until(2)['result']['thread']['id']
 selected=('/project/.agents/skills/native-loading-probe/SKILL.md' if scenario in ['project','collision-project'] else str(home/'.agents/skills/native-loading-probe/SKILL.md'))
 send(dict(id=3,method='turn/start',params=dict(threadId=thread,input=[dict(type='text',text='$native-loading-probe Report its marker.'),dict(type='skill',name='native-loading-probe',path=selected)])));turn=until(3)
 end=time.monotonic()+10
 while time.monotonic()<end and not captured:time.sleep(.05)
 result.update(status='captured' if captured else 'no-capture',selected_path=selected,discovery=discovery,captured=captured)
 text=json.dumps(captured,ensure_ascii=False);expected='PROJECT_BODY_61206' if scenario in ['project','collision-project'] else 'PERSONAL_BODY_61206';other='PERSONAL_BODY_61206' if expected=='PROJECT_BODY_61206' else 'PROJECT_BODY_61206'
 result.update(expected_body_present=expected in text,other_body_present=other in text)
except Exception as error:result.update(status='failed',error=str(error),captured=captured)
finally:
 p.terminate()
 try:_,stderr=p.communicate(timeout=2)
 except subprocess.TimeoutExpired:p.kill();_,stderr=p.communicate()
 result['stderr']=stderr;result['events']=events;server.shutdown()
Path('/probe/result.json').write_text(json.dumps(result,indent=2)+'\n')

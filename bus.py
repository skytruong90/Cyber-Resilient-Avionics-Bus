from __future__ import annotations
import argparse,hashlib,hmac,json
from pathlib import Path
KEY=b'demo-public-portfolio-key'
ALLOWED={'air_data':{'airspeed','altitude'},'power':{'voltage','temperature'}}

def sign(frame):
    canonical=json.dumps(frame,sort_keys=True,separators=(',',':')).encode(); return hmac.new(KEY,canonical,hashlib.sha256).hexdigest()
def packet(source,seq,kind,value,t):
    frame={'source':source,'seq':seq,'kind':kind,'value':value,'t':t}; return {'frame':frame,'tag':sign(frame)}
class Validator:
    def __init__(self): self.last={}; self.stats={'accepted':0,'bad_tag':0,'replay':0,'schema':0}
    def validate(self,p):
        f=p['frame']
        if not hmac.compare_digest(sign(f),p.get('tag','')): self.stats['bad_tag']+=1; return False
        if f['kind'] not in ALLOWED.get(f['source'],set()): self.stats['schema']+=1; return False
        if f['seq']<=self.last.get(f['source'],-1): self.stats['replay']+=1; return False
        self.last[f['source']]=f['seq']; self.stats['accepted']+=1; return True

def demo():
    packets=[packet('air_data',0,'airspeed',120,0),packet('power',0,'voltage',28.1,0),packet('air_data',1,'altitude',1500,1)]
    replay=packets[0]; bad=packet('power',1,'temperature',65,1); bad['tag']='0'*64
    v=Validator(); accepted=[p for p in packets+[replay,bad] if v.validate(p)]; return accepted,v.stats

def main():
    p=argparse.ArgumentParser(); p.add_argument('--output',type=Path,default=Path('artifacts')); a=p.parse_args(); accepted,stats=demo(); a.output.mkdir(parents=True,exist_ok=True); (a.output/'accepted.jsonl').write_text('\n'.join(json.dumps(x) for x in accepted)+'\n'); (a.output/'audit.json').write_text(json.dumps(stats,indent=2)); print(json.dumps(stats,indent=2))
if __name__=='__main__': main()

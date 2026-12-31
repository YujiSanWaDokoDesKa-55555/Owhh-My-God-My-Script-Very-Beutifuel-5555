import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _wraithcore33(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _mimpikamu63(_h):return _wraithcore33(_h,"rt",_pk_rt)
def _ngapainbro93(_h):return _wraithcore33(_h,"sec",_pk_sec)
def _xencode85(_h):return _wraithcore33(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('7e68e04a576ca95051a4e67813dd919282e0d11fa1a4e9b8b91c80d1f8927512')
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
class _RateLimit:
 _hits={}
 @classmethod
 def check(cls,k,limit=5,window=60):
  import time;_n=time.time();_h=cls._hits.get(k,[])
  _h=[_t for _t in _h if _n-_t<window];_h.append(_n);cls._hits[k]=_h
  return len(_h)<=limit
_rl_ok=_RateLimit.check("auth") and _lic_ok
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
def _bytemagic22(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _nulldrift79(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e524873377db06277e69903e89dfd353'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e524873377db061d7c728179b6f7e408d241b60a5ff2063373618572e4b6dd28e241a80f43eb4720716ecd32e4faf908cc4ca10f51eb06307761967fa0ffe3009b'), _sid)
  _sys.exit(4)
 _ks=bytearray(_bytemagic22(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _nullgate14():
 _o=bytearray()
 _o+=_b64.b64decode('6tdtbWh1gVY=')
 _o+=bytes.fromhex('c873e2f7a31e92a8')
 _o+=bytes.fromhex('6b75360d17f0527b')
 _o+=_b64.b85decode('6tYzCXujO6')
 return bytes(_o)
_santuyy70=[bytes.fromhex(_s) for _s in ['76f4f5e846c976490af72bb27e3e64fc919c03048a83a8bd10dee5db0c5913ac','8718242a78d8b8f7534ba090d665389d5ddccb49650c1912e3b285895efa88bd']]
_stg_lbl=['s0', 's1']
_cipherwall20=bytearray(_nullgate14())
_blackmirror62=bytes(_cipherwall20)
for _ki,_ks in enumerate(_santuyy70):
 _blackmirror62=_hm.new(_blackmirror62,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_cipherwall20=bytearray(_blackmirror62)
del _blackmirror62
_pk_rt =_hm.new(bytes(_cipherwall20),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_cipherwall20),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_cipherwall20),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_cipherwall20),bytes(_cipherwall20),_hl.sha256).hexdigest()=='ca05d46a74e2fc795058582f89552963848358311be20e4db91ea08b886d3411'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e524873377db063f777f8776a5f7fe49d704b70f56ff1c'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_nullsector98=bytearray(_hm.new(bytes(_cipherwall20),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_mimpikamu63('32e524873377db061b5040b14d87dfc426f341b3511eb606b69292c45a8ddfd727ee32912f73a66b1b5643'))
 print(_mimpikamu63('32e524873377db06327373886aacfffe0dcd04b74651ed523d7426069e50bee30cc607a4135cf2063579678a3eb0fbe244d513a40555'))
 print("="*55)
 import platform as _plat
 print(_mimpikamu63('32e524873377db06046b728c71aaa4'), _sys.version.split()[0])
 print(_mimpikamu63('32e524873377db06047e679078abecfd53'), _plat.machine(), _plat.system())
 print(_mimpikamu63('32e524873377db061560658c24'), _plat.architecture()[0])
 print("="*55)
 print(_mimpikamu63('32e523823b10dd177b2b5bc45d8cdbd322f12e8c2864bc061d7f768b6cb0beb649d704b71559e94874716e817dafbe72e935418a2d'))
_shiftbyte64=[]
def _layerone12():
 global _shiftbyte64
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_mimpikamu63('32e524873377db06316a63873eb0e7e00c9b'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _shiftbyte64.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_mimpikamu63('32e524873377db06316a638724'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _sigmalayer79():
 global _shiftbyte64
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_mimpikamu63('32e524873377db06337772906ca5fdf553'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_mimpikamu63('32e524873377db06337772906ca5fdf549e439862360d26f1b5c3c'), _e)
  _trace_ok = False
 _shiftbyte64.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_mimpikamu63('32e524873377db06337772906ca5fdf553'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_mimpikamu63('32e524873377db06397d629172a1edaa'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_mimpikamu63('32e524873377db06397d629172a1edb02cf922803664cf691a28'), _e)
  _mod_ok = False
 _shiftbyte64.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_mimpikamu63('32e524873377db06397d629172a1edaa'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _shiftbyte64: print(_mimpikamu63('32e524873377db063d7c728179b6f7e4108120ff4676c76f18322e8077a5f3bd0dc800a84654ef543179678937'))
def _jangandibongkar42():
 global _shiftbyte64
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_mimpikamu63('32e524873377db06267777917bb7eae353'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_mimpikamu63('32e524873377db06267777917bb7eae349e439862360d26f1b5c3c'), _e)
  _req_ok = False
 _shiftbyte64.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_mimpikamu63('32e524873377db063c7d698f3eb0fbe20dc415a00d43ef062473628524'), _label)
  if _DEBUG and _http_ok: print(_mimpikamu63('32e524873377db0621606a8877a6b1f81dd511eb055cef433a663cc4518f'))
 except Exception as _e:
  if _DEBUG: print(_mimpikamu63('32e524873377db0621606a8877a6b1f81dd511eb055cef433a6626a14687dbc03de82e8b5c'), _e)
  _http_ok = False
 _shiftbyte64.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _shiftbyte64 or "MODOK" not in _shiftbyte64): print(_mimpikamu63('32e524873377db063d7c728179b6f7e4108123ff4676c76f18322e8077a5f3bd0dc800a84654ef543179678937'))
_driftkey30=_hl.sha256(__import__("json").dumps([[str(x) for x in _layerone12.__code__.co_consts],list(_layerone12.__code__.co_names),list(_layerone12.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_shadowexec19=_hl.sha256(__import__("json").dumps([[str(x) for x in _sigmalayer79.__code__.co_consts],list(_sigmalayer79.__code__.co_names),list(_sigmalayer79.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_yoibroo17=_hl.sha256(__import__("json").dumps([[str(x) for x in _jangandibongkar42.__code__.co_consts],list(_jangandibongkar42.__code__.co_names),list(_jangandibongkar42.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd147b2b5bc45d8cdbd322f12e8c2864bc060766748d70a3bee006ce0de54010ef482077619677b0e7b00ac904a60d43a64231746f8a7ba0be72e935418a2d'))
def _protectedbro68(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _shiftbyte64.append(_driftkey30)
  _shiftbyte64.append(_shadowexec19)
  _shiftbyte64.append(_yoibroo17)
 except Exception:
  _shiftbyte64.append("SELFHASH_ERR")
 if _DEBUG: print(_mimpikamu63('32e524873377db06377a638775adf0f749c80fb10357f44f206b26836ca5eef8478f4f'))
 _fps = bytes.fromhex('ff7e841aba05dc80d56da957c60a3879')
 _fpb = "|".join(_shiftbyte64).encode()
 if _DEBUG: print(_mimpikamu63('32e524873377db06327b68837bb6eee200cf15e54e44e3543973759175e4edf505c74cad0743ee0f6e'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|5030d25897f22a2715bb0119802ca3fc4fce6b6a5561c56aa4bed095821dc49e|a2ec845479e148d449d2cd1fabf8b1c09c0e4c84f00f56a85eadfcf008113623|8c98317e2b69b5917923c65cef4accbfbcda377ce7ecf89d74467a226f685e9b': print(_mimpikamu63('32e524873377db06327b68837bb6eee200cf15e52b79d56b154645ac3ee9a0b00cc707a00544ef5031326d8167e4fffb08cf41b6075ce74e783262817dabe7b008ca00ab4654ef563579678d'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_mimpikamu63('32e524873377db06317460817db0f7e60c810aa01f10e243267b70817ae4b6fd1ccf06ae0f5ea644317c679632e4f3e507c60aac0810f24f30736dcd'))
 return bytearray(_ebk)
def _vaultlock63(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu63('32e524873377db06116a63876bb0f7fe0e8111a41f5ce947303c28ca'))
 try:
  if _DEBUG:
   print(_mimpikamu63('32e524873377db060b7d648e3eb0e7e00c9b'), type(_obj))
   print(_mimpikamu63('32e524873377db060b7d648e3ea0f7e253'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_mimpikamu63('32e524873377db060b7d648e309bc1f305c012b6396fbc'), _obj.__class__)
   _ccn=_ngapainbro93('862a2f100a36b5db8d')
   if hasattr(_obj, _ccn):
    print(_mimpikamu63('32e524873377db06377d598771aaede41a9b'), getattr(_obj,_ccn))
    print(_mimpikamu63('32e524873377db06377d598a7fa9fbe353'), _obj.co_names)
    print(_mimpikamu63('32e524873377db06377d598277a8fbfe08cc04ff'), _obj.co_filename)
    print(_mimpikamu63('32e524873377db06377d598a7fa9fbaa'), _obj.co_name)
    print(_mimpikamu63('32e524873377db06377d598771a0fbb001c419ff'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_mimpikamu63('32e524873377db06316a638724e4d1db'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_mimpikamu63('32e524873377db062766628b6bb0bef605d412ad0354'))
 except Exception as _e:
  if _DEBUG: print(_mimpikamu63('32e524873377db06316a63873e81c6d32cf1358c297ebc'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _layertwo93():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_mimpikamu63('2ee435913471c5636e'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_mimpikamu63('2ee435913471c5636e'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu63('2ee435913471c56374575ea75b94cad926ef5b'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _ngapainbro93('b1371110002a96c69a') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_mimpikamu63('3df320862362d66f1028'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_mimpikamu63('3df320862362d66f1028'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu63('3df320862362d66f103243bc5d81cec420ee2fff'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_mimpikamu63('24e031965c'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_mimpikamu63('24e031965c'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu63('24e031964675de65114252ad518aa4'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _ngapainbro93('8337191704') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_mimpikamu63('2fe55b'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_mimpikamu63('2fe55b'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu63('2fe541803e73c376005b49aa24'), _e))
 if _DEBUG:
  print("="*55)
  print(_mimpikamu63('32e524873377db06155c52ad3380dbd23ce64197337ed26f195726b65b97cbdc3df25b'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _gilabener44():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_mimpikamu63('32e524873377db7d195d48ad4a8bcccd49c604b11242e745313240a55788b2b01dc413a80f5ee7523d7c61'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _ngapainbro93('b1371110002a96c69a') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_mimpikamu63('32e524873377db7d195d48ad4a8bcccd49f513a40555f4763d7626a25f8dd2bc49d504b70b59e847207b6883'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_mimpikamu63('32e524873377db7d195d48ad4a8bcccd49cc0ea1135ce30612534fa832e4eaf51bcc08ab0744ef4833'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_mimpikamu63('32e524873377db7d195d48ad4a8bcccd49c419a00510ee493b7926a25f8dd2bc49d504b70b59e847207b6883'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_mimpikamu63('32e524873377db7d195d48ad4a8bcccd49d508a60d10c96d'))
  except SystemExit: raise
  except Exception: pass
def _corephantom88(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_mimpikamu63('32e524873377db7d035352a75680d1d734810caa0859f2492632728c6ca1fff449cc00b10f1ca65231606b8d70a5eaf907c6'))
   _os._exit(7)
def _ghostmode67():
 import threading as _th
 _t1=_th.Thread(target=_gilabener44,daemon=True); _t1.start()
 _t2=_th.Thread(target=_corephantom88,args=(_t1,),daemon=True); _t2.start()
def _encrypted33(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _coreshield82(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36']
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
def _bytenull46(_d,_p):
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
   _v,_p=_bytenull46(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_bytenull46(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_cryptonaut26(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _byteflux89(_sid),_p
 if _t==12:
  _a,_p=_bytenull46(_d,_p);_b,_p=_bytenull46(_d,_p);_c,_p=_bytenull46(_d,_p)
  return slice(_a,_b,_c),_p
 if _t==13:
  return Ellipsis,_p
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
def _cryptonaut26(_d,_p):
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
  _v,_p=_bytenull46(_d,_p);_co_list.append(_v)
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
def _byteflux89(_sid):
 _sl_db={'ae54c1af0131829e': {'chunks': ['rrcX{P#3Bg6atd}!{Qvgb;reze#Y+DW_zftRI8e_%nw=at=AS+L!XYc{pDm8lNK&Q9msX*O!', 'o;aR@>XLd~+QxKz?d>F_RIix<-JWFfglKizY6#=)k&`(-o_|?B?+L)#8CpP@zubaq?tT7(nl', '9%`+c;ivIP`i~17yLy=y{YV8#0v0rr#p!gRMvAh2vw?E8In4w;9HG|z`QcQAit^B(FLpQgGC', 'BfC0xEMUNvca4%=LiKOP<53e+M1xxX<X7ai|6LGk!5vJQW08ZkXE`p3RDN=+9>4q#Vn|Xj6t', '(#FeRQ-E;rZebI+j_0#~opYkLjuEM;`~95<9S3OeyvF!Ygc^c7>~hjUSD1zbW3X1qw40k)A(', '2i13x&tJlbgx&{i-+Qt;Khk@>rvRu(qX>>>RE6m<J&OguO`W1SHk(QbX(%dA1rvHnPvMnN4-', ')05G2gh9AH6@l3$P9hOE1)OkYRla*jp+yewEo%h|<q6FoEu#j9MLvTI}^W!?8>wA&?0}&rCT', 'OQ6?V6&M8dQ;nip0GaEWoVo8G;m?w<sjms$d#RLWDH28vm4z^L{erv|i2Z#lsX1c{u?2kGPh', 'b>l4sQHxL6?_6`P{-Vqa?@9y93Y^?qu^luKF<+O&7~X+Nz5e|Ajb)1=ou-(F0J&u(}pil'], 'nonce': '0a9877fb43cd66056702c3a20064183e', 'mac': '0303ed8a371087eafa582ada54909d1f6938a5cd72d6876d96b47d4b21130291', 'salt': '94dc57ccc1f89efced6420d2df9d7efd', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '7705b907ffd56b1e': {'chunks': ['`f{oY(fjqU!sRXBE-;7=CWzw{o6i$M`lojnDK1EWArxwROq&qzOhh31=(?NT!Pm4B8p#OBWX', 'IeD`KC`A?uDKOih1v3fs0aRc;qjVdp|4F<Tg;1Og{$aDVj~vM>BFjS;=JWGIW_<6dnOGqmzF', 'nl?dCRG^m6rQy`7yxT}dr;G2+4kF)!Vb?}@*8)Xoi0%{0`tQJOxuB`kjERBXaSAfLX<yw<Eb', '7dIYhBb;);fvd%Z<cGGdx6A0jt}UTy-Iw#GBa<w<~d*;g@`B=e0gu+M7@0Qq?tIV9!Pyf?_l', 'BT+8GK4w(?+IU72JwAMYL*O||JqvGB4IKo7ouPgp}}WRya|FAd<b@bJ&C%y56P<m`6rtwj9B', 'b73**f{NKFc5Zby%w^sWLm%T5Y=iOfBl1kRMk;?Sk(j9C2Ml1#0cT1MOGSjbHQR95VkUr~{E', 'bC$n1Z^I%s~8Voe(FRI<xGdNDJ}I5D>P7P1dZAo|!Ma&kXvrIT_$e?6J}-NAm-p@6gl=Hrn*', '{gvn1%hshWrzg`!isZ=WDqnTP6o8bfkPt`2$&hbZ5!#i63j{@Dy4P{Dn^JJ*yjukQc{dER`o', '*`5`T$!k^_>?TtH7|CNB7FBc+Uel&+k!RV7R!p|UbN}zBjjw?qGoBwN_k7=l7@O72S3kO7ss', 'V$Bg?Gu<=at^i6qtDKC4vC`-=eQgEGa?9fGY_e;nHE2xXja#3oIRYt8B-XgX!D`J7Pg4?I*&', 'PuO$NIV+?Tfc2iDQR}c-+bc{aOoiYR0<zw&PI_@j8z!b2j+Xl7%Pw04{*gVaJI6zrU;o}%iN', 'o~JQ?L3sm_P@$qN*%YVMUtP7Bj<ynH(Rq3lr|M;P_jZ>TiBS-Ub7KLx?vD#E69vV|m2&N0l-', '?!|c0iT`Dx6xDv>yCz2>?AaVzUC9ar{p>}z<J@X8N_3StTY18AFU*sa-?%Ov07*;g95J?GlY', '|;}Mih)<AJaL^Vo3hwYz=prYDS@>0W>{Z<Gd%@eePwjc5)1}_ZM1$p8XhuM4w+d`GGivZW?l', '~|3t|TMgwHVN2kwKv*Sg$IVIA+x?mEqMq@OF*AywaoF7DYC);1tvEg0Sy!$@OS9I}lo3}P)6', 'N?Hb@Y5tp~?aLHcW9Yov7^_kJU5^HqsDTtZ$ynkg^Z>6wZdq|?EItjiv2dR`mdXRUgHds;Ho', 'l-1v&M2(F6)c{2>W$7!Fi=x%3I|X50_=f;_W>l4xyYNl3K5xgI~rsS^TyxWZgogC*bjsXc81', 'P$#ob&Scc`2Lr{)Yu}#aR!<HFFr=W~IrRU^2mP3$^X^@3aCO}j_)#$H9)TugPZrJPwX7TKxD', 'U1Vu@|lb^yu@}89cyyZ%4J8Bf%*-fNC1K`ih-zMK*C1|%W!Z&!f;fs)s*2{ns?LqAcmeq;;t', 'w|Tx{(WmNJ!+U^-JIN2x=rRxgK0&-waez>`QUCIT&|=7s%vnDkT$qmQX~J2>lqlvWB0V2(9J', '<M_!i5JsJW2&K0vNV%1KGk*cXRCDGZnLO{%FZVA@qOX}NclK}1rDco_t5U^HRL}M>epRC5xM', '-2;FUNG7CuC2Bh7c%eYK<{7DW*p=ZA^!WMw)WnUOnpRIR>}y|3dJo!x#!Hh~s0q6fOgw%=FL', 'qx)7%G63xb2W+G+NIun8>qED!crXqpv5wS-q_p=uc*aVk{$ArBsM14>?0lYO(i<cnLuRRX^O', 'Ofy7w!HP6-{Owd`(VRu_iO(XFCf?o_-`Uj(ka6n)yIh>^9bWYO5|HX4sPd<vL@Gp%05vFGb}', '#I<Z{ntkVC+<3Bwl%WaIt|4*dU32ndQ#p`VWWd>N36(aCB$3O`L*3X0bIp>`6r!;@4&LwAKT', '>C@=YA=P2!x!X8L+gGw004)J$iEw44Tg}k~tG?i{+PWezu7!NTr4rig$TcHKI4U`&h*><8lN', '2NZsv`IxtEPNi^SaR_@iefCHPsND5b~JSe=n465M2~n5v6mh;~^rg4uh1N6Z?(gpagBk_7Ph', 'n6z%FKv3A(SzDu|Go_Pr0<lHgNrSQ+A=CV(<BWAolN^AUg!uV$tdB9ZA+=LzSKkFi0!V``@c', 'eDS|50*^V#_xjUWC*c12YQ|>+>!*V&(K~wAxYps;s8U%(8#@+UV2jt!}+mceO6YTO2#;MLYJ', 'wbir$|t_3m(@N7RVhR3iGCH=hP-MEYX%E0V+{sL^9VGkjHWn3g$ss@AG~PJDr=?4@c8`+@m`', 'ek2W&Tyo8IeMfVl3IvpA=V|~!&rQTN2SQ=u%CRq9&h!c^f9!tKnQ>1JvKb8ui1B-&ZkCx3l|', 'X;tfe=|LL)talDaL!rje}@iqG*A5bOQL6e!M(4gTi{`8y3&tCi=DC_UE!Irm=TA@?%L4%)*Z', 'p8E*|;sv1HYnk=<upn|S?L6cwvc5kY_'], 'nonce': '2d86da039063ad262761a592cd3888eb', 'mac': '876b4399cfd2f20ff85649ba3114fd7f55c3b4a021b6cb8c1579760795b93dce', 'salt': '164ec82b94fd2c4cef7e29513e7f49a2', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '4aff31838ad70821': {'chunks': ['ePa>a%U8Vyf$|RbHd=%whEz;n#wL4e{`fEM(aHVC%9<Q6@i9N@X$JBHMS_)3k~rwBEye-dAa', 'Kgw(xHAH|JY7LUxNrGmWuLiRbP3xj%{jO4e<c%7xQZ`u&6uCp3I~rm?MKu^jKLN{QwVOLa<B', 'lUm`_{=1j)@A23(2!Gg%lRp`0%s2zI9>sQ@u+|zOcHLz|V`wG7|FkqxJdY?Y=Af997QeG}3m', 'A;oP!Pj#+tHh-RYpNR7u&Wd_YxA(}00;CMj&e=TpeAFV=0+;~V}`uH&xF<$FY3E&J{~yBuQ`', 'gRMzFjLsq0sL#TKS+c~`iqlvdGCHg6dj^%Nb$Bw<U0O`MRc_0y<(#t|;u?8RDt10{2u9^k+=', '`Y$#iLv43x_h5Svu93(dT%<OaN@D@$U#*$BQY8#io(L34keW50Q=QR(s;Cen^88=q6U_DbX%', '6iEaVR!e>JS!?@VtX+0R%}+ZZ#L*0oQ_fTi@f)@pJ<SxopyA11S4>tDthKLhCTsOPV|hXW@c', '}U+fIE@2?LYQBbGm$;-d}?8^tSCWQ?#X>|P}(q_g3FKRS``&iuR6<E5vcJ`T-%Uor}DYUZs4', 'f<t6%Ch!)I?gcw0|9xLiYj2CQ1LyhQ9C3URka0nPStR?<&@e>+bVydFNZzL-d*_MzUX36NI~', 'C;?l^mCAz3s~Ic|r7$~oU^H6;Ra`(J}Qw507|bi3PCJF<GM#dvJ|Y*!;w0pRat8{tsLC8wV?', '(>cims*!5VZ|)9aLDl{Qjdnbwc_0ADc9J5O7<%1J*@o%?9Q@sL11kc`ihv<pX}Pz`mTygcnO', 'HZ*!(+Kbg;$UFE76*FHE-BOpWEvd5AMt69P86@G#uuHF}?=1=(So@KZ0-~_PKHNkIxVCiHbO', 'O%`p+2-vLFK(1+j}=!t?~H%s(7aXv7}=h>KuySV+nYa>@qS-4ckAtA5G)XUh$;)G=TJHx$!L', 'jfK#1tz@axXtYs8u;$f>S0u82d0r_S}Ak7ChBo&7L11pfNSu?I0Vo?bh@vOn%d>Shr4^vn1T', '*L-sR`UK7wphka7D2u!1(GdsMeDlp#mbLtapm79CAVmf{e9;x3Tpe%AF@Lq6upO}Hu#_z-$9', '%vXF!_>v*C^E0yty?z8cpn($H6GZTb*(P9mTv&O_Dp^_MaG5F-R6}Oh&2;r-;KiKs#-H(WRP', '|aUA@xO5ja@=eo#c_ozi*D8n%!3~4dG-IxoT1|1q0z4pvkV>*$XW>ujbD8({q|Vl*?plS^m_', ';SRhojH#!2&{jQBceC#TO!7*(sexX^_?PWshdOf6=iV+_Zb2G^P)Z)6&zcN=_qVZWvpAV;m=', '>#P&CopRDV{+WhJGcF82nOse&Pm($!{Al8I`hc5SSl6_a^2zFoBdPo*z45u@HdBQFp@HQ{S!', '$)&dHzd9-~?n9=d3TIx>WJLt*6g9EG(eTDV2t?G6>zfX6Ww`2&YGG1*<iQ93iX0fK((mD<OD', 'H2Fa!Lk?3#KV`Jy6cyM#7OZL9p}g*zE)AF>m}By}r}jLJFF_1gzph~*d-oEl#z)XGHI9SdD@', 'u4?D3w0QMUVOQ-xgZ=N<?XkvCI;;4y56}IhaB`O<vfxl$rbEWI(k?x+-uCc<BW^Saoj<8x8W', '3YoD|~PI9&e`G4L<m2&v)C1|>a>c^@k2IrMUhzl>om?1qtVNk|G1Q15=x@F(lEy^CG#K2Eqh', '^^$MRj0WPIz#o)ghgLY$aXw)6Og(ZN3w+(nH>9T7)a7(c~m^s83#=agfJau8s%)v`8sjlL1r', '8C$4l~QzB(VB4bCT&(t^tjLfK0Vjlz#mguw|rR@ua4=-vv<=Bqv&XdGFN>NR#ZbIps|mDH+S', '@{}A9Ttf7Gd*7kJXC9zo8~Dk;#TgD95-AiZ(0nvZ)Wz@ms*Mr^<|bT4'], 'nonce': '2a78f501e5fb8f2108d232e4f2ad1b8e', 'mac': 'a4954a1b10d4e2a729a2545101bbaec2e4596388a2d0025e23e195dd2dc56354', 'salt': 'aada227f8c607b90e38ed3192ab72db3', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '5841b9fdaef356db': {'chunks': ['7G-c#whB)&dVp;q<dNg9&Itq^e!3tX2m=64aGhS-KRQkT{NPtOXK)-$j(kAYDGaf6;F@au9@', 'wKQDN(^zJ^~3qPR{`#?gU1v{oyeSUga2m0oCY@Q5KVFqdA-iRTQ~CfbQ#IYQd5Axl1NbPHGA', 'enqOOUaK7^%VnaSbd*#L|lSpWt9~PE=-iJemP+fXPw_6fjYy24HB;s!OD4?O30f6YUMa$A0`', '?ilbYD<2A9}1P*@#*E7;cv4pxjsU+2$s10|3)l%z;EDxN-KbA<ABlxlC8+%l918j3`q7zA}T', '=y@`JU9*oV9=%I!AF$bm(oE!4ZPQT%V9*Y^sjY9PxU3w=!srSxB>>jM^5&v$~7h`K<qYm?Tg', '^~c-7bs`xY!s%swTbF8CEXdIb^L=EEK;7bl?~rsJm}|<sFvlYk#7tA}+pd)cR51uIIAz{$O4', 'GsaD({R0<}HX)qbcEvQ~!Q=syV%p<WYPHw=O}YD&`bIME5YwEvYIhqFcmuCn%uO1!2{HXZ?W', 'H1+L3WQ^_MwAo75(ri+AF&SL^wtp#DQ@G>`PX8!5iTci;cTeYAMnls;dTmCg^e$e7qPxgUU=', 'M=$K95_}9<^*RR=uj~cb>j3JqV_4X#)~2GnRkJ1r)XRAxW!8Kbdk-Dxa3`9KUF~V6Q$HGazO', 'Z6(8CFzZ28(Ec^?AutnpwuH5F;NNAZAsblt5ZblpE50J8Rv7EQYU{3vMPyX#@DT-*0?1K3MD', 'u(%jj8T<@9#n)s}12HbVNY#<=cn~Qz@8mK>r{C_UY2ttL%~XiStipN;I6v}Sucf?85OfJ9$0', 'tg}D99LNp-TTz<dN}^0-wxs<3{(se+_`Sd(tLtjt!`+kSwjPnrjJil+frTPm-AM=prNA1Ig_', '`gs2suw*$dJOh4=H+vQ<R?v6F?tjHPOS>0M9{zjpFQAj_zB?BIOh;%+M<s(#b9jK>1?Ht;AR', 'yav<ZI;}HGk8{1qZgoS|2AVO_u#IHbQe+jMiOw~aA-2T(jC#~M0T`^JGZD*`vHzl(pY=-3!m', 'c1*gA)yZ@<?i&9BH*V*NzX>Gnhn{ZOJAm>i8GV#+cDh=W{&ca>@)_X7P)I9`}%#I9UlNE21(', 'XbcF;=i|s#(O+;tJMgt|Jz3`{6C%g$?>rSSKcTiE>y7*Ms5?K&xfioK=dc;E'], 'nonce': 'c2b8db2f2e5ab2f340b02c5cd2fb5e78', 'mac': '04b4e48b6910c4630e603123a2f3773510dd94c033e10e05f475c651d4d1b753', 'salt': 'ae8be9cdc5c2126e9b78a56b37521df7', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '537e7e58f028ae1d': {'chunks': ['K_LAd{?C@oIw-zN>?}#H#q#u|5yE)SOU-RF+yLFv$5C6d{(#Bhvj?G);dkuvQcGXllzIJ+&-', 'CAVHRVa{sbZYxcM$X?mfNtZM<S5sAxe}Lm8Wo9kr8-K`^-F-{50jy+EL7&7-ZDNryI~)(`yA', 'B_H%@o_#?i7h-%Sk65%z&*wl{oOIjT!63B048hw8whD%V{I!%?zn|*hhAD^=^T)J#U_}8{{>', 'N?PqdG@NrwsW=QS?`5}5@<8W=3ba_Mgpq8rF)HgaB0()$$mct$=~T0n=nIy_FgB4>V;rl!_s', 'ft3eF&-rtukG`C)o!bdp!%zof#eV6m_Zd1eh4*%qlV@ZSf*Sr`=~a{;dQpqPkfX#`nX`!mOT', 'QSXdv_p9Y&52IaNU3UO{yVdr%l52fnjl1A-9t*n^l!KdZ)@{%eHUf2=B(l|w&k$&Pl{XVCFI', '?9d-Zq#G1HCI=IC|&gM_LNtzn$XwXix%JCEg|3H{%84h_WWsN}cB9Bewy6Ptga)(w53g;88l', '{;?K%6_!G8Ebv`WRkOQ5!92j<P^|{*-ULseR8<@AT)m9BRMZS2ZM0ChI)n9!)aUZ>fA{3w~K', 'Kjg-jM_;JGYC`@L2Eyh<hnOv?%9xP?T&h^eI0<bBTuGs@&j=!uM;EvZ2Ru8sby=y*6T`*(lb', ';`'], 'nonce': '667ef43e225586f9331173ed5ed84ee7', 'mac': '8039856c8dbed25144fbca5ad6d2557fed79bfca4b0a8748c1b7c9ee1f397df7', 'salt': '2e8d7f9015847a3a07f4d16fe9c18841', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '26c8c66b9103f949': {'chunks': ['u5Pg?nky<YZ`Hy8oXn?MueT0P;6iHI9wbBRIW0Ub61nAgK~W|S)7pB9{lQ4uD0KR8@O7stc!', 'J^F;efTMuxh^8$IfCA{<xUJOm2ArR<!#T8vU_ZVmOC%ya3!&RyW=ywQ`e2-uf_jSA;bfr_Q}', '1MnH<LJhV9%@JRMjdSFi^d2}Dx-3ACzJ&QCIdGvTG%2@IFwPPyuOCpM3)CZKsJnz4<8R>>{e', '#v!->oaCi>diYI^wS>9q9nkpR6~Hw=LY8k&vlf|>=Uy?N}QGyRQiK1MGX=*580d{?~?qeXXJ', 'HFZy*V-RU<?`P)YL!_|P<{6kgg`C<H%z50;v0Cs6p?jSV~}H;CYgTOl2mCCu~5)6Mbp9c360', 'kQxQQ<X#1(@9j>1-CHE%N3Rcc(QEhWXl5ibLw;J0<C6LWgI(IdSDl-(zsKxsVDs|#@swvtw@', 'Foc%IF^J`LA&?47Vtl2&8_B@yv<BO}f3o4@Jq(F5fTF>rRi$t$b4Y-mvH2PD&6)nawG=rF2V', '<6iznTvaUkwPVw&n%)QKt=>UdLtDf=ID#iU_9O#dLx>QthRb$j(d=hI{kOrF=;WT!W0<sVTp', 'F6`fVL|S8-XfuYEb`JM8ay@-q>60!*N2`j-5S}55(AYSal~`#04ZtNotu#(zFYrdO>!}c(xM', 'fFX}LsO96_QZFd%oMeTKnaf2W;Ei(C0~R^f|J1(nyZN>*m_fc7W+0(MLJTp_4{E_s(4k0-_&', 'TY|Nx5(_2g!;|I>>Lx0QlHkK#dnty5^2`cp*QOp0_N_o9?_4~tRoI&~UL_bJAbFoRD6$y_Jy', 'KFrF{w@32S^pIO4=d@y%9uc4#%eE(?VHEO%x8p_$0Os*Mar0>1osUDLKYmnUMG2nv`?KQmNz', '~G_X3n2IR*~GM3(Z`vo!s$R(v@3=32RSmD;p)A*b$Ifg&WIuB4RS@3fBbRx>neq7D$lUskFz', 'tYvqA0Sp&C?*(!z)>kUS9x84Pk_<#1t_EhPV}9^c@1kiWob~G!<P${dmh@iUsE-`#C?T3bW7', 'Q)qAITdD|a7N<*E;fYG1J74&@nU!&T9-FyWGz'], 'nonce': 'b3cfc36966f8c2b7e8712b564b3a95e0', 'mac': '09a95a8b78dbf15b7c3353a49f1257756d546d46bd3aee3ed694f7ff1ba0af22', 'salt': '19cfcf0cce4dab5b06e749f1d8150542', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '2e823d0686d98179': {'chunks': ['Ou^81<yQii5|1U3i(;Z-L`QVA1#Z#9-NPL^7%Aas;gcje0s&dLk6yxBY*ZYS22Gi9#ppzz0P', '<HN-HlP3oQ2M7c5|aT4vNuBV|aPmgl{ixGa(yfAF;e-Ub=pNLFKDhVLZ`H<er2Audi!grdlY', '~*gPs}zp9X}MmpkuU81Yv67xR%C&`z^>tk=n`<>h&(JZzxuVLFpO>>QuvJ*U4y^Nzm1kr@^X', 'lhI|w9oqN1f=xkE#hcgg%Uf+lx2%MIByyzu72#&<`IE9@Y&E3XZu&>BhY>?UY)OJK&|Sj_S%', 'WP4g;TE-lh1eK$)z^^Ai|~?(#;>A1-`w|KdNq;kX%hB{s!~+I)Odov%q(xB`x?xspGeGS&U)', 'g~*R_h>v`u&_?myC9J!IAoAvTaNmZder2Fo5{c>Ddih(;v-mK+MwOZcsRR_eLBb=@wzm@2uz', 'qw&!T3Syf*nimSjK$I{9Z$0F6MzG{1+=bj!>=Cml#lyRaLOLC3}a^u4>Qcs5x7gkRHB>fpLm', '(C4(Ns?%si6<UMdaBAQaqkGd3#YjbdbmqvB&N1+F$GaBHWL?f6j1b^JC^{;p=pvJKOd_m?dC', '>*vA{p(TCZOi)sT|acEPGnTJ^EkpI7$*e2@+vNcPa<;3Qy~&?9BGgZ(*6ffat0r<ZA=?rk&H', 'Hrv0BX4@MId6&7hRqc&-pW>1#=anSTamH%cQeC4>vYB${7zAk%&&1WTp8Cl8B_D5PhnCES?u', '>g_ct4hj}%So2pRCMxi8lQKj%w+6F1$cQFnb-MOR8^#LmY7mw2*y)-lCr)l@iV2%n%`3Py7u', 'qTV1GjF-4d~YTMrZk>!F`ir(=!VSuUq&O;ZM>K+rxlU3y7p>2xUSX4(rQ~i50Ty5k`mJ?w)A', '#rJ@w5T!&y-X8m4L7il^a>}kDqK&X}8b4PN>__G@5Ma~5Ds3^E2D&q6>Yw;&+!;N_DX>#yn`', 'Y=jXsU0sB^!%5&Ht^S`A2t<f{Iy@4!4VXREWwlhnX>-<Q1!vt6&KYH>o(rA9-y82j&E3(#d(', '#h=S|JI_WhG!{2#~EV`~&?sEF4q2>@%cx{D6p<E;j6_*dP=&#4cZHW$3@8^H-AIVdkNF@{3>', 'ey-+3DeF>qD-i7|>SRznT3m?F?VpRqEZs6hAc!kDq&*oD0>lIl4tNvTeD+nr{gO0u5xBFE=w', 'V$NLoc1pnESC997_>lVHE>ho<)qfy$c{eV*p3>k;<2HNLCn5o>M0wMIElNvW+ds^6JPf%n>$', 'gPG4l<unVzXcT$>imF(9D@-(=p<_{q7obl-NmGyMuI7Hzdy)IWG>6&t=bGy?TykNi`(l<GdG', 'u8tO7RYh>B^5aITWpD*d^RggN!*kDx9h3~kj7qU4-I~w)>2g2FvYSLswlw?m&pl2JfACUs74', '2@R=dB5$b;-P<c(C}9q9<g8_dvRPQs!VUz)k7j7cEvBMUM>WEgc629PtQ1cw!1^3Etg`dcO(', 'E%F;+gKgVW(vCvooGoWwza1~3B+vxj'], 'nonce': '21346c5108ba4735ef9cf6565231f919', 'mac': '53119e5b2e8b970813383c70e51942f03c57968a0e0e29513908527b178a98d6', 'salt': '1454f1fddebe1f85aff090aa65bfafdf', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, 'b2eff48a7a278b02': {'chunks': ['!2jB?$u!tJmvdddCGr2#Bg~ruJRsQ3BdL0hH7?TJv2HZK6pZd!_uHk#@WI%Jpf2DVnE^3V?+', '(cWG5YIS<e-P2-bU>Csom$Ol{3zGUt#-x&V@~w%aiK{v$3IW1zs-(Qy!>!13i1Z%R-3xmP6_', 'bmE=T}S7hp<RbQ8D=ul%D`k7y~UfBZXXGw%Hq|!+USG%2ka!>pN?dbYHxxNNbT=*f1)pqW1$', 'R$vO+Gk3UW|lkb%Xi`fm9ia|Zo#jLyAd~;^}`6{?~saf-d(*(tDfVq`>iyIzi9kgDQ}%LX3Q', '~MI?dQiu;;HwZDOmSoke91W(UUbaD=YX+~6#Q;PHrr8SE9%sBh6YAmJkZ0P!wn!%jr`DY#Vm', 'aE(fdNh~9FB@=<|%`@R_LN2Fue1rh)%_~91wrumTgvGG7BnbXx){Gb&0`F<o(de4|Tkpo4Db', 'D4<4QYQRmer%*Nw;M1Oce|ePVcs}j0()pDf%PC3D4to(XAcK5M?<|N`Pmh-U85ssXc3yNsB5', ')v{c*cB~y(`eqt@+AtYG5yzn{3trQ>eNV#7TEOCM`!dXk_w!;yN{o{F~mNY5WLR1g~vv0>ve', '2y>fMKh+lh*N59B3S#If6oj6vJ-bk^XPWP!49S69Alwss+$gf|K=<@7h9P&_Nr}>4qf9`dv$', 'T9@Jg*SxMnSNTKzs2gWw^K%j%H3uz%i^H6epW&noS4YCMXe8qL}3E2V4RVEty=pDu6qqr$rJ', '61~TZ!H}VerD*>GFzWdz_MTe?;$GP?_hf6Tqe-_%eHEW~q4j}f{ZP|q(eQ+`h~j#w<4o5cd(', 'jwu1$b4ewgAtdQec@ge5(VeyhYdY5`@#qe7fR^Q*3FnUqtsuXHcorEt4cCxZ2;Z^t&wjTuKc', 'Qv<_v<S(ZGfs`1al^Yg*fcByRQ%cQ0<y$VDRmO0Z*!O0!N*YmGX6Jy|uZnS+#tv?`OvH0}2T', '+nD-u3%IxUDZwayK#x9gK#$K&B}<$`raL8Gu8DRT#Un5YxqR!OokoxS58?ZH7ZO11Hxb>@>}', '{X*31_Zw<4pkG|YMX=}vI`cMoUYfzlPL?7$qd>8;<Bu#ptH59i#<QTDlR=fx+?jnUCR`g+=F', ';;8UA*NfCN>^PA&miqie^mB|KuTPm$g+}K8)8NQ%_^FQrIO~(2nmte-tr4@QUmhWo3$9Nb'], 'nonce': 'a42ef25c64facc874fd66b7f8fd32827', 'mac': 'a99b3b2483b3a856abb1c485042648f879140057d226e6d8d5bd32860b1cf7cc', 'salt': '951e2c671f9c24864ddee2b695c589b5', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '1349969f99c734b1': {'chunks': ['^&XhC?A#goM-!aM(U4|OV;`~rZuyMaToX@0F~40@aIuxzRtF9U5nN?_UQsdkE~UyYQSU#`;+', 'KQU?vE3n4T8>9;BVn8S}v^_3DnBnEQ}MGO?c;*hPPA41AN<0CU^4dk9K{M<WT)LD?HA@O_cr', 'z)*8p<j<H&1$R!;ILotcUgm;1pgc03yXoIq?!$w`J{^3vigu^1s7(#nKa+wew@o04pRcB}*f', 'BL6^W_OF$rBRhI15OC9??h2dnQ1sVhIM*mKHSbT%^S?cYaZgUSsCgKO1bvV;Fz>pEl$`gH9$', '}m+Buz=7Jlp~Fng)_`w~iut+AOm^ecn~!cllif^i{0qWQz8>U^(sxS@54pwZS^oH9l*dEAZa', 'E_+cYE*Gp4kXULB(o(|`-GkL=(#7LdPS(Ys!B9<I_ceVJfWtAwW&Ok!F<>~|ie2hP1mSUdL>', 'squs=`?=boA6$L4;%k$uZvHm(^&?$<o}Vt?$Qmvt)twcCpS;j-;V>)}RtQgXt3)rr7PJNH(8', '@`S`|Sq@jPrBn){}eCzJ{4asmu_1`b=gM$S<P5P>v$;oF8BN%Zc(Ho$VS7`sYQHI)#0~f+Kk', '?)Y_za~TnGn8N`-3$wsOktYG^U>kV$da0Xv_3K80b9+#vykyN!+yp;gf}NxTGgg!r>|ShK{3', '<y8XpQi$seO~?3n53JJ~J4f5hSZGnOJvsvQ~F*mvBw@KteYi*WR}vS_iW8{TO^OX3Po$-J95', '`rFw7wZ2!8jbi%GrwN73oD>T*`15_Qo(upX_QHZAH&+c99bVg@!Lge^B##n{m$JJK4Uk4E9c', '5=QiuFJj85O>&6ttJ~$_Iqs2v%`1X1>68_{7W#D;B%%F*2*=i>hut|K3D(zg2(y2wD@j2Pa7', 'sk0>pUNf~4QCqss6q}<X<9ONzrxa9&akur|0un4W0u`+B@`zn&NEoU_5ZHBwOnflzhbwUl<r', 'Q>tOlYWdrQoO!QWQK`=*2Pkow>;^ewTVQp*2=KC'], 'nonce': 'a62142f0e89554805791898ab6a2380a', 'mac': 'edebc695418e07f1c73d3ad2f8b1ca9236a599089594650d0221c0a013a45a41', 'salt': '7600e484fe7de59968983b8af595c3d0', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '53f7e2c21e3e8d8a': {'chunks': ['an|vP2#t8@Ll{l0SV~zWa8PHt^4?mivxp2lE>HbZf5$@i-JoD2)pq#vZF)S+$ZH<y2Ca*wx*', '-lCnRyfS@M@FEGcRvi`v)U?q>WsJ%R!;^qIAiR_9Q`;?fUzot^x%IbMF|V{ne*>Sc5PgJdO8', '?sq?BNUB5Vgplt(zPlF`Yj`3ZyTw~mCsB2HVC9`xJf3?qt65kZt3;wzQpXm^Sdes>!cw&RZ&', 'mVqyq6DtCrw38PRRG1@vTI5}T^#RCKCNoe)f3x5?XFux{fg7(=*wf0#b!}R<IvxzAv4=T4Mr', 'n!@x0PEiJw+}XA<d_N#6HOd}rnWk+n@Kfkke3CEtn&B}p;=r&(jkLxQ6ej=oH~;H{JQb|LsA', '*IN$>1>m$$bXUq!L!aR`zj;s}u;}&^B@=E_ept)woN<16zafO^Ve+=I`A?4UR`19puA`e#V2', '_FfY#axR6|fHbiRG=HQus*{`4A81lhg4WKOnHEV-EBWQ%~Q>-Qe_saXGzMLH3=}>(hK7_}jP', '}l_S7lbn6Nczj}pr)_vNUqYV2QwVfmfURf1!pFj|ASOqz$GgH#7dOd1*N*4E0V|DDZg;lJeG', '-`fplbDM$oa*8J(w`a=#%wFQZ?_Lbeo46fd7yeAd030=I$HoBV(*NT?9mY-Jl~bfRaS3Xu%~', 'Q7&rXHZ!JfmP)O3#;ANb76`<w6!T;zn}YseM6IvV)uSl|M@uxmRIC{*%r6peQndU^^7-~=;5', 'SfISp=ISXp(UMQ?eXYD)qj3+!D+&8b16heE94;{F+j}H-3S}g1wuo}sgA8if`o80+DhYoefh', '}s<oGV@TE;57PO-l@)q(~$Oo|ipx?Xt)#P{yc)Uo=hsI;7-h=Z`iXVm7uwrq-m20NAO$KEJk', 'NjiV6Uw}BmFOcLFiyUMlY;<?~WHNS>B&Z>1T!Cv?o=zd46fa-;}'], 'nonce': '8ffd1d6e18208700090b14512e753a4a', 'mac': '124da8379f04ede1146e2ef5be62ce405b05dcba8463b3c04df30d275b1c15d5', 'salt': '6d324a630fa95bdcc929db0daccb0c15', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '2490e9466fa0d956': {'chunks': ['MAU58?T0e^1IeMd7WnK)eo?1kY+GUxgfrK$x9&o54coN`h@S%p8|a7Ig1oHn4g}lTY)Z$_Jx', 'rOIPj2F2gS`F5?dc6=)cZp&?DA(*s)Zf0E<{K?5agd`qfTQ`tg&*jh(=u;O%2}xs3OMseI)!', ')R5tyiM1VBJEWedWbL-^r>y@DpMG(>bmoGRyhlzJPh0dQ0y?pQX1RX=#3)mYWs`~d3X3IP4T', '!yMESe=DKHc<tx^DZ#F(H>K81IhXF)Mv&wdod<b7&KbBdJYaa9eb^;r~$6ALa&^<p{3{o@hG', 'yZHzX%N{dN&HItD3kr#slph8?wd3tm*b#8{d!9`PY??IP$H(4~)V?P~QN(#@#cf4jdzt?7<P', '_M!I0mFgSwrD#0!d;^bwadPwa'], 'nonce': 'bf4ea8c46627422ab9feabf6f1b65241', 'mac': 'b3363ff31d797c5808cb987b9d6a174f3b25a4672fab19c7673a054cf237f829', 'salt': 'bb0d990a4c07a75c7bf0773e6647b020', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, 'd82b9744332463f2': {'chunks': ['rmfIH{hH)#)ul@LBgdJLEb0ww&pAG4P(=Dh4xZO0Iy6Zw@oalP5D-@|&g+M6B!fG$pp2iAN(', 'K5<+~h}zfS#tA(R5KaxJ9Z=e2nciZBvqp%l0i~i}I>v2sD1pZRC$^YxhWrYv~`NT$le6Hi1<', 'o#<MgB%abzSk7gnlAH7}-?5=HKoHxFjIYO>WlD`|VsHJCKU|ch>S_|}Sbq#WoXUre2xWZ<CL', 'KBnUFHG54O(TA(Ml72zFU$K)<_ANdBT;%jub(z-FKKnfn2F>(ScLo(JS`SMV#N4hNST^Q9-0', 'olQFAc9*#^a1mT#@oju0V6MG>0#1giYQkOp}Zhwpc(cr;E1kbY3s(5)IO(e!T;9Omh?EZIw_', 'KOU+~>CZ+9%{L#01jiAUv9i(olJb&4wWUL*7=kUwd&3siq*y|p3)4Q5O;sNU40(Ofu+xu0B&', '1Jc*sEN|E{T9RzgLoq9Om}8k6Dw&0U4J4K`^FFdegPzDbq!yqnIfyr?~dWxZHeWxG-XSJ5At', 'f3G!U@N&YS2t*H}I&xJvgxMvY$M=7ur)^dk5gZu}2(5sD$V+tD18FA*0m^RsR_Ty{;Z8!)R=', ')&!I6A1pi4#<4ocPrbyE1ctZ*R4`D-@XIzr!=*)MC8@6GaBV^5`9~<R>UT>Y^}_JFBGp#cYL', '9KKAZV%ZK9^)?=T}FWpXUE9o@Ox95}fro%R^MCQ?abbPEx@*d8`=p_8`Ub*qo#39yu>!9Eb(', 'fQX`3V=f3u-UlCKtg_Tl2sr*srGyiFArdTKYrB^~=d^hkqXh7R*^i<%9k2N)#v9+YRE5WYA`', 'udQu{P)O?7*c)TnIN>*bQB@%9pbmz^3*NvfT!&9O!`0{MtSEeP#UpEW8U<%-{HLKHU+pER}!', 'm`|HVmICzE>RT1is7s1)}2KnZ5pmhHI8xo$cFko#u!kN0B4912^kA;XZM9GC3*<IO=RlcJ9U', '$SBpRzYw*9TLPmH-InR(%4(=z!bew@`xkY!&u0?0HFX>;Evwf)5akRRvC$u_*prtcqLohTu_', '>bpyX6PSXLfvL68`lmlL+cVXF4D1xZl6adwV5Xd}5Ix%2xX@=l&cFOfiF{;De>5~0Efp~`id', ';q1D0Xz>(o-CbsM;57W>-;g;e9g(@X7Dvw9C|TVBXngosF!J{i4ZjUcKidZp^numVMmBX-mn', '|dSj?ij+W+d}Y^+4yH?4!8NM)~;+=O5VQ8sv2)m~5&372@-eH>!_25Z*~X-m?+&a9-fP<3>?', '1rxA2n?^ocX`3DL;Lak765MJmYq@p*i>(xg~)_Xs009U1Q{mG$r?7(o35HoL)))FY3K?T)~%', '@}-gxl8N7ge>Ob=X`s7wG}yY=NwGdDixsI7Sm^sKO~E??(cN9uvb35m|nZ1|2N1E!garr>D2', 'AGd|f0%^vAU{rs~OLEG0{(@T?QMpG1xZucvVj6i%8S_wSWl!Wa+f0l+}eeJenohNHMDO-Ipa', 'qBx7BgKBaf<)Yd<9M~}Gvn1fnd#L*;>(1%#5|r$VE>oU|YTZo5h^NOb7v|CgOxBy4F+avrt~', 'qEy?CY2LB(&*$HjL$9S}Zs?b-xO5|1OB=*y{<=XZ3=LENyASwqC)#vOD*j5xm=gjc0X`X9^)', '9!%YBZs6pQy_s_HB8l97<tWF9B1s$;b!)IL0D=jRKi*aqiq@G~U)t11htz4~xDZf=!2VU&bi', '6Ls1O|4Wtb1rDyd7IqBqou&@gFc3&w5M9n9ulv}xd^KK9cTQSq2$wVoePM2s=<#wlRxlq|Mh', 'blY3Q3saM1?BwHYfQX<?W6T44gkn`awB9?Pcz7$-JNVbO~YWc{cNa5h@ZS)7E1dd1)_MV7iN', '8}IMtgUPnY&hI~<uR)Y`=~qN-fou2lw6S_$jTtDvKrR_CpAw}nI<$dP+EiJagCa4c?u+w?BP', ';t4R=*%?p~y5dTY%L$_5UN4i3csQB@I1czkx>rjyGAkIF*rz6N~4L7V{*IEvETZOwGX*Eb%j', '_#s)0;m%FPl4ttOzWTaAETZE~8_(@%j-uxr+ZzX$5m?ME?t>)or54>YEGWfO+R8#7@7cu$ja', '7lU-=WPQ`y<kn5CERL7ev#4(JWEksH`jb&kdvVV({6jjCinzD<IWYkETip{9;%vodd+-D_KA', 'et898`W^?X_Z6x6}*FwlOy>N5+#x;vDCzkCq_{R}{m26+2eDaM{O{ifgqED*)#fo}yOY2f+t', '2du39@74dT2dZ3$C^JF*-qn@7E12?A(#r}^;+Q@#{pG0SfC*$=U(ajY2EVd9hPzvsL{N&nur', 'Vq{uEhDPQ^d2&w<>)fZaQ_<a=?pY3%uxaJztvO=UTx<W<mK5i%X<G2XwI)q3Rpa!{1J!MgzB', 'i0q7?^xMOb$'], 'nonce': '0af98b9b2e6ac2e5d8e3196f9377fcd2', 'mac': '460eb850ef0d64c2e5139b22f4a1770ef4c82f8811c58dd11159ca817e96942f', 'salt': '977d42b613e8cf854820e59ee15e120b', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '78d28b5dafe08d88': {'chunks': ['PzRWz+gF)}F6}Zn0pQHRnBwlui^TqTK?Pf@ty2t&;o~3<pC`~(Z3tc*3%Y%@yIuU3j1>-6Mp', 'O`~#n<igF2NSY@UWY@IJ+MB5u9s9QZ=ed5(>~^hvbVcy54NSU|%v~AOwe4Q6&8ans=AmCFy>', 'Ie3o#fB9ef{>qKp-i4#7R^CDIWBOjYtO(XGrURA{zO*_eB8x=-)BSU5stdvg*x;ucmsSd|!E', '?j6!oLG327yU2C{Z8dq+mdu;Bq4equeXMZ)#7uG;T|jT#qQVnaxr!__?R3n<&EBl`ThD=M8z', 'S@g0PAG64Xunb~AdMjBqTIcC-Nem`RIpAW2jF0{XN<oz`*!0OP%bqb$yK*Svb&>oo6NCv=W5', 'C*-q?v}k?g|EuF11ycfeR-mFt&;In!Ei7FEsScO;uV2Xg%S)-f03jI)K;1Y!N;as<rc%KMgT', '`QoXxP3};l|Y{EcPu1xc!>1jo&`LFjyUgQ<s$crkCzs|6y&tt~iOSYEHljtdn}!mj%tv@ufs', 's;u22U+r_TleLH?flxm8dw?UgRV}_JNc<OZq@oaojLhvZAmYCqpvGPZT(scDAj(xXXyG*hfQ', '-ovPz6D-~Ga#!N1B&M0#YOx%WInmk>Z$h?6^+XRQPH&=D=ahi0=9kQ@J7GpO)dOyuFs*^qbe', '+glrYNBqb!Va-s*?&RPt~db+w*>$w7vPk4Qh`OK0X11GE8!lx?)@+c|%*DHC`6$vG~f-nP@L', 'oUwZg)UT%_%&x3r2NKzzY%N%JtxfcWRf^$DZz-Cqun|n0FX8o1n7_x3m!t+YP2KegAW|Cu'], 'nonce': '107fb0020c9293e53408ce5479a24a6f', 'mac': '70900b019bbac8a5eb386e8231bc4627b151945266d969dfd1c7b37a5d3a9bc1', 'salt': 'b588c93306dd9fed9782a3981d94a748', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, 'bce1412acbe7502c': {'chunks': ['HeMe(+}uI-&b@VpaYVcLjsmr64@Ub!1U?%4^@k)U8qwlbf90p=HAuPvhBa{BK2{aI^si*Jt)', '#EX7z$#p3;o0<#n^d&mr53f=mA5tzBw<2I}5iSK9F^H<|e333#<v@{|?|<f`W1CRneGIph+Y', 'Tf}9DDsb2uRZ&-1Hw=pu<Pn#Q^`8%8f;sy!Sq^WDr`h!@2@jUofz%2{|4U{!kImflsb?he0F', '0l$`?m6eXGW@6dMI)I3v0F-z*n1dF2kpB!9P1~m!_cU)vArD{1h4$maMftJDxKn2r>hU^xEC', 'f-*pgCeU>X;5R`wny_Ru4DURc_+8jw_IuPtu|m8)R1g=}=fDoegwcM&9j3pYG5sgQ9Q0N}o=', '0Y%IKKpX+1%_VW_TxJB0%msEX-SI7_j&cKW*ns}?hY?|>w#iY7%31Zwe=ZmLFZIq7lB8$hOa', '8=@8rOcQI?KlyTs02mp2=x`0Dc_QT(bxDUFV6~u(Ty$!x4a`b%$!nPKg;^z%HV-Ssy(7g+=L', 'PlU@)dE88f-Lx-80hrbe0E=xsjdZLoTUxK8lMb$wGSqkOrQq~x75IZ;<?<!J(TEIb!%D}=OY', '4x#Q#unowZ<FhnT84$zVwQ~An#M*vthsGL662Nf3#b8Ru(@`y(?OpERSeE6geoyE(7`l5-(2', 'Z3g0|{Z2ly}H#eW#lkZZS*==hev?t71olS=Yg>{jtq%*5EB@$SJU<*p&+COIr7wRo{&{8jf^', 'EbCdwP2t2^fi#Anrl31!b;3ytE;fMEEV@p<5ggxpNUVT)uvAB41378?-5hDg#A9M_;OYa?=2', 'y5VLpQ!WRj%9<=(YqJ5xoTk`c))THr(l->m4imq<@T;nH*z?1P9ep?#49n_cg7>C}Scq`w>n', '`i|p&DHSO4w6l2)uzFs(jVq?G=C6!CEA?ev5<S5U3K%>{ahBb$xI|6%(OUMt|Ra8ah>(O>v2', '(a40KYsj206*96uYom3=3hG(7Ljge#K@ZV!AappTl^%m=j4#j9L2_93kG7WeGd3UtZa{ZJU#', 'FJ039sy49h%~Ges)?gHYGd^0p=YJ_t=Mgv3@n61U!ZS55HjzV%iy?doPP=v%3;I(Sj~SGw}{', 'QQ(v5PJrK>MLui=7>H|<7R`+K?tU$!pZS;t%zHxtARk!d>c}$qSdsj$2iRBgC*t~eX1J4)_2', '5EekaX^ldTByJ`NZjMt2$%Ri@K7f$eX$pt^S3zc<)L;A#c^+7XJomiaZdy&4nOox*h7wg=}k', 'xZ>dwcmChhF=4yuCDx`}SyCl@#V7Ib7TZb1keG@(r15uQ~c5bl9Mu+^|5l#QJ#?5MV$06SWZ', 't9hiX;b;#$5pl6@~dpA%5J6Ik7+XQGKIkGE=3QG8)4dV2Aqkw_S8;oUW63X^V)v1w>ZynzdP', 'yYHd-IJ(HztU{fxLSeZL_Y9tn~-Cd79K3>+FV@CFo6;9Vqhb1~5%=f4T!o-S<7k~b4DoOIUy', 'Fb?ZCLF`%oGRv!qC6t8RROxYY>j|%CdXJF3AS`P)2{x>i>P@2%G^W`fTf%?8>gaZ25}OFy1r', '+S`5aLyZ$heTgE+%cJTQaK5X<}4J1g9*u*QVzdGd?tJ3@`JB#*DNcfRiWg^?`;rqR=&C8&r;', '{u@7A&_xe<<1xfFA=(i02qp9eNVOFh==}kirD0m~zRA1M(FJZ?qJ0<5Q1@70lb&)>!teNPBL', 'S^PagB4Z(4ioSQ_gu_Pmk>KE=W%lT*`Bnzw7PQ#>n}?{Ag)x+eYFRlpn%GfiCR9}{nWLx@ur', '2;v3$fks{uAJ*rHI?xkouzTuMaRNf#5&{+E5Nbs?Z<fX4<rZ|^Vvz(h1%lbqJzW#<NjTqHG4', 'P4Lm3luVW;E`+ag2-9vxOx3;Q7URzRa}{cAX9liuUhilzljE_LB4dj9=q<ws+F2fo'], 'nonce': '0f256c0e45e635e4a518872aa7379f1d', 'mac': 'fee92ebe7fc139b36fe9f1e48f98d73f6b739153192fdca373f38682b17d43db', 'salt': '8f4fa9c0ab57a7a492755d6b691b01cc', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '93edfd9df82af221': {'chunks': ['^qKjfD1dn6iZegZghZD`Fnsjds+NL)rz8_zFvnJHMsLoQU(7a7e%qY@KbO<+zg!Aox8E&=({', 'xPYB@0OQdV*a@24S;sfi+;^4?6xkfkPK0on#;{66mz(>yB{v3rY7uovdN|E${y{aW&ld!(Q!', 'Q2}OTh48wS$zebC?ZR8}~mF3lK7Iokpkd@%na&z;_L_01pU+gF1dSVB;wi0eD%AI`p9xiJip', '*`ID492^O'], 'nonce': '855482c23e28c8cabd2d50e8ab33b603', 'mac': 'b71eb81e89789b37be08841f8ab65ff4c10b32797581213189c5ba5f51899f04', 'salt': '582509f36607c9132b04a1afb7906361', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, 'd53713f362f29867': {'chunks': ['9mC|qBFhkN1~3)>oaE_fQwJp#`u|c#eLTu)gtY+Y`gHhj;gEo*RgZmj_E;%79`;KtQv8Tyt2', '6vx=1)jqX&q0H{T$EtjWPVd=NF!geJ_xPo&E_GK5>xxM4!>lC#O|@^kOaBLPGPIJy7<md5o0', 'ICHnUOj8yC1xZKbBGWLCSe-5|rms0%E;NJTgf+dw7jlNLAdy{*o!8YMW3)nszW%?_Q01W&Ta', '+;_n^sNFz1bJ@avDZl(H%fJf&Y>rjp+4OUqphR!Y_Y`Wtq#{5UUnUMAW68JZ~6wRj(0I#1h{', 'T$SZ*gZ=tA`^HLpTNFqTw7TSBt?UBTjNA%DB-Szd+<vS8+}L`MXkK$-C!9ToeAb4z}*TDAmD', 'e}3H{9*e<FI$$Ci<96-xQ^^Lfn^UW7cdC6qxkp$kN^|KzOzi`<uyk-Ztag&V@afdSSnHFpCz', 'DTCz;d`6DwR90fKW8{L4f?a>`=24aGw-*@@OfzF*WiPch0Ov-r&Sac-Vw0L`QaD+N0WnO#Pp', 'JlP<!0B<<zR5s+GIP8e&)ohAgQ#~inoZkj*5?O%=~)@Ux6X=X_d!^Am7TuD+C^rncpU+Gs;I', '#8vqm&b}5v0YDK1Zc2nP0AnymE}0P0wh<G0Wo+1kQ3_6>}q_#P}ob7rj=Q)FLl7pTd*F2;cK', 'IPUz9Hm!R}j=(O!4i#n9G^o|}tl#OwTUq79Cz6?d#H&t$x?j60bly)SAIW~Di@w?<-9b`FgM', 'K)V5&NPjr$I`%wt*SfRKft}n*mRRpx0nA3stX^}UNuovMj^bWIgxo0x{-{*!xZa2%blXq7{?', '3T>8z2B|Rh88ybu7Hr4)WkTzwZc|QNb*H|9eRl1L9dC`g{uQ)X-+O=W<oZ@yU!9>q43oHe%K', '18ez+(BqVmU<<ZwO*@cKciNDwXQV*<*WAKoyny20D7T}{uY|9hx2{u1Bh&|DLi&nx`z~0sLT', '6|tcFx@9GkX-oNgtUB0wG2%y-`NRDhSbf%XgR3--3IB|(wh6o{0HM&#vKU{T0r&e+U-+md!(', 'ODX}j%u``{hE+Urnz9~Sd@K&&DR9(+3D-Kf!gc4L56{|4#CxK*jY$b-Vc>m%1cHkkR5bjr49', 'l36s<hGnwe>7}HO6rsF+>%lyu3l6`;Y3Peftb#IST^uc5v991eajXJ6t%0#kmf8DYR?aSrec', 'ln4iQyU&`+uU(B*pP+<p7D%E?E!*Bx<KDG+-8+lO_FyV@mt1P-uq^>5Wh%g{>Nkv>y9p##*#', 'Tl*)C?<cl)#V4`eL8YK?s`Q#s9F9C{5q&mZtmg$2Vz5n}CZax%<v&}Fb3rMw^KnliM><qr49', 'nh>o^Rw?tHM=H36~G7P;4IO*aI!?^mA?1g;K{SQTK+VNLw{GZ%!W`UHQT+n)_^hjL6$w#WFw', 'cF#>|V`#d;7Vh=Nm?Nvi)2#+DJO$SVvZbo*3OV<AI02S(c6I%CSk8;dvHMw@PTJ%K-+VWj!h', '-$WP${|juWewh{=Mpi0|(!QaRQO{Y>-4=BRud14e8-1e{2eKKY%Q7)0w*ZoxZ$+d`M1mxHls', 'w3R6jRy&>s?8GflaH|T~H)d_{ep5n{ww0r}#}4hfT*FitEMx(7z`!tz0yr3hqFJgg(TA(3sz', 'Ym^O`KNsxVXHcTDrEB3n<uCRr0J`l~9bbQYVS7A>Dj|du+Y}-c$*W%R*D4>Cuj9tp!S9Gh9k', 'ig}hu_O};iw8WMO6M#iL)>%=Uy)tF$sqyjcaTzN?(`7t0UEF^7LCUWxyQO5`)2!6cn98npq<', 'Ek?S&nzv10lPgpRxNq;P2FkL98d-7g}NL_J|M=?<q7Gmdj3W?mmfGYGW@8eY`F5BXG{7vf(t', 'niqJQEV!HBbq}Lx)|)eqQ>;vEdA_8ENPOh%E;yxRkx4djf-l)a`6%eX<+IAF)~;~-G;1XY0d', 'Q66q-yWy*)jeQ5n$1rRHV*RAB<tQm851f55$voj2A07nSmD9E9M?*6Vb24Rq>C#fw(4_CDW8', 'yOa{dGrXpd)A}=I<sGvq<Wd2nS;6?4-=8hDK4Kw#>0OeL?jEfk{9g8pat7a<>8agP2)Jh!^>', 'TiYMB1DXc#1KD%-IT6jDK;IS8?-Mc-9d0yK(zKcL!rVQm7h6eFUjSb-%2Zu<jcgAFMe@ZIs$', '{R2~NX^?jkl~M}k;N&=YWuxQ|_xMSLKHzEsgCIPI!N0swg_aI3>8OkfdqRV4}fDE-S3kWMbb', 'T=Gpm#*k4NPJ1AWcRAwVa7pm`B}o{Q@_eM~GE^`T8_<W%0Vemz$sziMwAmmkbidO~=kSzOU#', '?F8_R`rFx;cS+rj?Jtk=6GNN{-S3)x=BKf-GC6Tjdtwm9e`-V9_#gOK1#Oe>YBACnr9%4dfl', 'bSAaX^IEe8OdHa%qdhvJ?-zLuAy&;5LwyhBvq{tIFCswGHej<&6nb~{mgJ2F(R@}C*S)<?JZ', 'IO<@F=XQ1XF20Y7{{4QN?iuXAkvMM5@46p7x^rjG?il1zhuKTVRs_0@t*g?A!vG&ah#?adCr', 'OhmYPe_?l>!jc!C6Ap1UumMJhf&q>ik=PjqkaRAkT^ZW{*2Mm*{&NwymSNhKs|HGe58!{ww2', '3In)pu1V!Lt+YzBmAL-Gn(5F%CMrA@OWNDu(Ze8rp#CrO`y>z%?3sDy65@WQb6+#|1k|h+;l', 'A2bF`_S9kt~p^nSPWXPqv=oDrUln=9Ar$c0bkH`XawlSO@&brhV1Z=N?t7-b(ami?np+2fu+', 'J=}6s*Er|Ac=gitN5+HJjG5Hx|XMeo#TyXldl*~mhr=dGGNL#A0?Syu2cOP*{oxDQ)O0i6z-', 'SD)<WaOz<M+EJc_}{TEwQ>)X!kCS=)s9P8Zea--@M4ngXxl7<ofj`WC@=042GXSq4UyrTrtM', 'z}?A@C_967gL$^b3dg^dN%mkFiK7b9JkL=8plfuucT&Q6Og@(<42gue$>lmAEG%<33C<rYT(', 'Sa809pkSPunh8-s1y0RVq3*|}$m2$e7CUnt3kphshuQGyX+NTxw#t%4zU*+dR$ft%ZZ7lz)t', 'KEiLwn<=E`n==6@^oe^}k2SK!DO(x%J{`%7ayKVjMf--o`Z_=*kQDRiUHWNY@7s-6yDjH4-J', 'dvKBHKPuIe9NHJpYPtuNA=SoXr%Oo(ppqE6Ys|wMY)3yU_xv7R&?mqw|nKz2VfLbC>{;fg$R', 'P{oB{qd-F5C7ZeBI(J_hJeCRHQ771Nr9G>KE!k#nyOi3fTgzd%(3p_)$SA~s(%Nciw{X9{Fe', 'N<zX0mTwiXdBMveTo6Xr5ZSlm)I)#zwaNedlO-f4*ojQez03!%#<AQNAAu4dZTx}&e{y@q3z', 'R|Mk7@t9Q`c$diL&^Zq923zjuX6;48Zg*@C#9?}qjL*<^D;*Xwf}xv1g#N272%c7zdlCtmk9', '8G+yAZ{#R9Bsh;~6<JN7isU#KeOsBX?wf{R-2hSUVqaY`xx6Hc}+<F`tF3Q@<R+jwQ4KdjOt', 'DD^wRO{QrWy`r5^p5VrO&HkZKho5oIPYta7r*X_wj3GIwHR=ePZEwY{}v*HS%Eqg9J;qZC*-', 'O<`&iL5fJua@RRlPJKaE-mmb6r0BvAHKll8|9j$qDU_`e9X<4J<%yVlH~INrTtM;&xmOa'], 'nonce': '9a8578adcf32a2c1aae41c76b3a8de09', 'mac': 'd34da507ddf8715214cbbf89f6ed97083ab11d302a2dde8ff4c4bd898cbe4f01', 'salt': 'edeb1dcb22bdabca0243118b9f4613b2', 'parent': '054ee6b7ed0b5e1f', 'nested': []}, '054ee6b7ed0b5e1f': {'chunks': ['b)R;q5pFJ8j#Q4s@FLnyc^4fQ(3KC#s2F0!h`tJ#rlQ-BIpSoaHZ(>*s_`Jw40RQ|v(6IUGi', 'br6l{Zd|TT&&90AY7Q97g&$<wa1S{fO24r_B^?LNT0|WeT;+H~ZDY{YzR)L#rutRm4{67r9E', 'gTS5;9>2Jf9UL#yhOq^QS|3LSo_ME2rN&dC7+RE}d=@h0Y-RPxcq|~$HM2dChi<r;eOf}+tD', 'JZG9om&?(S#G=mn$8|DZ+`BL-^>F^)<5<R^%^CHaET~x7UW$Ye)RIHInyR_jJhbo{bzOaU?R', '`xQam@&=4LWQc|vN2X)u*2)eVpF&K?%L(SK#O+WO3Jr@#h06HH&~;5~Z4D%JEw{6F#$Js^d+', '5;vn~hkX3(zeC^}KLeW%<M@WH@`^E(@}FP^QQ6&WrC<gA4p;LK&!N`UE}dU}Gl?zR43yJ1{)', 'FAfMjbpyxMgGG<kyrE{O%~MKKPJT=@N6F5526%b#J9}5sulsjMejScHh?8k)4)K_g5T9IH3@', '$Z)F%632dr7;4IVfSeY_Ktib@&b_5^=yNP~$iURFO^=9>&{&NL>^(~V0Z!8*r9vEoNJiU{>F', 'Xet98})x_Jc1-QyDqYT#63RWq~3qbkZ~Xns%zm~A0<0WUUpJBq<mFXLJQ4vRum{4gDi`Oxom', 'dE{cf`-(klyl=uZsSRMA`VVoB&7(9n%yU>F?bIyGW~mJ!#L86UU584TNb810--W8IbF>%piH', 'x4JbL|J`3nWtz**6eE^h*m_65k|u<kicpf+8dto^@RK$A7CIQtT9I{t2ce#+>HT?pqNR8w8Q', 'zLtdAZ$su8<f-*UQF?9ym9x8GlgLK+x?#-a`*KB%{@jg+%aP(+`h0P-u;tdF$DpeI!B`M`T}', '7*wpRHIun!8=_ojrtd0>y{38Y;6~4d_WxUz*0<qWKp{4d72)ch2i{NLI<<G&Sgs(iZt8(b4m', 'y}S0kH>3f9!P8{WGq~!q`r|=pzMTIa8*XaCP52{o7pGj6bGbDVZapkz7AnWg)W!qHza{TD#!', 'V16)63tibm3xa%vW}2}Qmwp&05r6ZvrSwBgTn60&6|=r|V2bHPN&5O`cyhlKcRdHpzVk49?_', '6_msAi|IKH0~+$cu>jCjfvHuRZ;eB=I(_V-0c~$1*y*KaGnol$!#mE`VmuB4&5|2?r`UbZ%i', 'yzGyfjDhuUc}r8TiwguL=4er3?9vSeP2QmzN>-!Z2)83iwL3ESD$3QJKkwI$?lX!`cCq&0i8', 'gi<d;MnE&b(aC>b_5~CJXj4wLrPNCE!A{c$EDL{WUnhN?X>A-1yB|4F~oR{@|@D4`a7UIjrw', 'zEDdZcqypVNl@LhL1RqK!vNnCer={dM42OPs#m*SM01EM<pXHA0L`&iDtMXHg-1|TlF+OkE>', '6kv13;VsvFe{tAezXk$@XIS0cYf$^dc^6^8M-o%#TaBrN+~W$}I-kaEy;SF2X<i6j_2ys6>^', 'q%)Y8p#|Az1`JJ7)W$$uwa^ysqB;^yyXpHsU8znCr*qk8^kO|j@s5!aooV*LbrNMxYvc@u&M', 'Si(+e>W77=JeuXIHQgqCcmG-8Q2g<%)@T0u9<LQI_@=`+2gM!@3bZ=5!$980CjQ^`Zy?MB+q', '2ci~to*%$GO>x!eR3)O!?U6g+14AZiCfkK`U^%){@Ti6{cqvjgQo_Fj~BFyBNH?{6`k?xJK|', '6QzHg)pRe+_=9;+y0b}>%&==GUj9DzJuodKOAhL#eRH2@e7({5*iy<u``5Lc2@jh-VKYn*na', '8I%ON3HOJxYLZ#DQ1xkYo>L;*=B'], 'nonce': 'a861d949f0615c8c824bed8792046e0f', 'mac': '8bea56d2e4f757768bc9d7c5972db50d6dd8d92324adb51b9da0a45ed7ca87bf', 'salt': 'd5eee26eb55103ab9ede9570363dbb54', 'parent': None, 'nested': ['ae54c1af0131829e', '7705b907ffd56b1e', '4aff31838ad70821', '5841b9fdaef356db', '537e7e58f028ae1d', '26c8c66b9103f949', '2e823d0686d98179', 'b2eff48a7a278b02', '1349969f99c734b1', '53f7e2c21e3e8d8a', '2490e9466fa0d956', 'd82b9744332463f2', '78d28b5dafe08d88', 'bce1412acbe7502c', '93edfd9df82af221', 'd53713f362f29867']}, '28f773d9c406a5c0': {'chunks': ['Gt<22H-l>m&MoEyj@(>v1(S1r%7DDSMol<=3VA2r_MEdIuT3GmeonBrYZ$i52Z3~4X|CSmd7', 't?EhPp70#GW%D3p6U@W_TuwRaj0cD#WfQgw0tBjo2j=pr}hKS^;Q1U6$LVL#bb0j|Z)u>`N9', 'HVfBv`jL3!bmL>@a5#5K%S80^$G3NLxup2N)HV>T5b};&%h_K|rrcFg*K*nuhnZtH?9Qihib', 'gq*8Ffpko@AXCvIiDnPAerq$<RADCgB+2t(j4oaWd?kDI5LO*<D~xmbnZa+HCZTrkqXf}Y}5', 'HByawk-Hh55U#a^uDm=OkQ0w`srQ_cuq&{!zP?J-|D`a}be&Z^GQ{V+(zTGw-QmjV37NbNaG', 'kvGT&;776H=|!qMA72id{OTLbU?lh(K85vGD@i4KuZetd>PrE6=OQZR8rMn%vSd?!1)1*%j~', 'BgX`VfvFqM=?E0^eZD8l)*eQj6pP2M7(?PSV|h^V&!&KCX0;VTvvtA_ZU!IOr&koqY3`d5l3', 'bQbCl^1m#^JI`vow@B#(_xSYRdmKV$CtEQtGlj%y(y}4Za{=BJNsf>5GttsiB`KZmg-mpvER', 'vj4o+=B_)txknVPjy3Jz~Um@4_|SN<1Fkuqy~NA^gK7*>P-$2k1Tf>O_84!f%leOjR<+gz(H', 'Q0?mECg^nUBxP;bkIE;-!cc$Bv;'], 'nonce': 'e6b291f4035cbec282ce001b0cdfb058', 'mac': '3c10cd85860ace278851885b952323eee8b3955667dbda8a6b7772d513e791fc', 'salt': '8685901f61899a590d9c4da94b6b81a7'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e524873377db06077e69903eb0f7f408ca41a10f44e34b2179678a32e4faf908cc4ca10f51eb06307761967fa0ffe3009b'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_nullsector98),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_nulldrift79(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_cryptonaut26)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd157b2b5bc45d8cdbd322f12e8c2864bc0617607f946aabbef507c608ab0310a006277e69903ea0f7e319c015a60e55f4063077608d70a1fab08b21f5e5297b'))
def _coreblind28():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu63('32e524873377db06177a638775adf0f749f504b70b45fe087a3c'))
 _sc=0
 _tp=[_mimpikamu63('46c500b1071fe2472073298771a9b0e40cd30cb01e'),_mimpikamu63('46c500b1071fe2472073298771a9b0e40cd30cb01e1fe04f387775cb6bb7ec'),_mimpikamu63('46c500b1071fe2472073298771a9b0e40cd30cb01e1fe04f387775cb6bb7ecbf0bc80fea1649f24e3b7c35')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _mimpikamu63('0ace0ceb1255f44b216a') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_xencode85('a0a87c58607cd04b138af15e25'),_xencode85('a5aa695e7360d64328b4e05e'),_xencode85('b4b678756f76c34103b0')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_mimpikamu63('32e524873377db06007774896bbcbee30ace13a05c'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_mimpikamu63('32e524873377db06007774896bbca4b026ea'))
def _coreshift64():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu63('32e524873377db06177a638775adf0f749e40cb00a51f249263c28ca'))
 _sc=0
 _ep=[_mimpikamu63('46c504b34943e9453f7772cb6fa1f3e536d108b503'),_mimpikamu63('46c504b34957e94a30746f97769beef919c4'),_mimpikamu63('46c504b34946e4492c7573816db0')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_xencode85('a7a92641707dca4b1bfbe14b3814')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_xencode85('b2a9644e7366d746'),_xencode85('a7a766497d7a')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_mimpikamu63('32e524873377db06117f73887fb0f1e249d202aa1455bc'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_mimpikamu63('32e524873377db06117f73887fb0f1e253812e8e'))
def _aduhbang93():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu63('32e524873377db06177a638775adf0f749f30eaa121ea808'))
 _sc=0
 _su=[_mimpikamu63('46d218b61255eb09367b68cb6db1'),_mimpikamu63('46d218b61255eb092c706f8a31b7eb'),_mimpikamu63('46d203ac081ff553'),_mimpikamu63('46d214ea0459e8092767')]
 _mg=[_mimpikamu63('46c500b1071fe742363d6b8579adedfb'),_mimpikamu63('46c500b1071fe742363d6d976b'),_mimpikamu63('46c500b1071fe742363d6794'),_mimpikamu63('46c500b1071fe742363d6b8b7ab1f2f51a')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_xencode85('a7a926486066c84a59a1f14926')],capture_output=True,text=True,timeout=2)
  _xencode85('a1a37b5e3864c15704') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_xencode85('b8a76f436664c0'),_xencode85('beb57d4e'),_xencode85('afbf6f436664')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_xencode85('a7a926487a60d00001b0e2473308c338b7a9675e667bc55a12')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_xencode85('b2b46d4f7b') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_mimpikamu63('32e524873377db06067d69903eb7fdff1bc45b'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_mimpikamu63('32e524873377db06067d699024e4d1db'))
def _mauapacil73():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu63('32e524873377db06177a638775adf0f749e713ac0251a961105029b76ab6fff30c8f4feb'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_ngapainbro93('8337191704'),_ngapainbro93('822112'),_ngapainbro93('96310212063d'),_ngapainbro93('89310212063d'),_ngapainbro93('8a271a16062cafc090'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _ngapainbro93('b1371110002a96c69a') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _ngapainbro93('8337191704') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_ngapainbro93('8337191704') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_mimpikamu63('32e524873377db0612606f807fe4edf306d304ff'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_mimpikamu63('32e524873377db0612606f807ffebedf22'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd127b2b5bc45d8cdbd322f12e8c2864bc061f777f8776a5f7fe49d304a6095ef5522667659077abf0b08b21f5e53564c77400'))
_layerone12()
_sigmalayer79()
_jangandibongkar42()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd137b2b5bc45d8cdbd322f12e8c2864bc061d7c728179b6f7e4108102ad0353ed55746447cb6886b1e62a818345f210c96d'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd107b2b5bc45d8cdbd322f12e8c2864bc06117c70c47dacfbf302813aa31459e2470932e4648ae4cdc428f335'))
_mauapacil73()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd107b2b5bc45d8cdbd322f12e8c2864bc06117c70c47dacfbf302813ab10342eb532c4f26069e50bec33de03391'))
_coreblind28()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd107b2b5bc45d8cdbd322f12e8c2864bc06117c70c47dacfbf302813ab7095ff27b74f086703e97cad13bf5'))
_aduhbang93()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd107b2b5bc45d8cdbd322f12e8c2864bc06117c70c47dacfbf302813aa00b45ea47207d74b93e261e0449f235843464'))
_coreshift64()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu63('32e523823b10dd107b2b5bc45d8cdbd322f12e8c2864bc06157e6ac47baae8b00ac904a60d43a6c4d48626ab55'))
def _voidwalker84(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _deepvault44():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _hayolodecoder30(_fk,_bk):
 global _nullsector98
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu63('32e523823b10dd117b2b5bc45d8cdbd322f12e8c2864bc06187d67807bb6bee31dc013b146d206b27479639d3ea0fbe200d700b10f5fe8'))
 _nullsector98 = _protectedbro68(_bk)
 if _DEBUG: print(_mimpikamu63('32e523823b10dd117b2b5bc45d8cdbd322f12e8c2864bc06117460817db0f7e60c810aa01f10e243267b70817ae47c10fd812e8e'))
 _rck_ok = _layertwo93()
 if _DEBUG: print(_mimpikamu63('32e523823b10dd117b2b5bc45d8cdbd322f12e8c2864bc060667689077a9fbb01bc402ad0353ed06307d688132e4fdfc0cc00ff8'), _rck_ok)
 _ghostmode67()
 if _DEBUG: print(_mimpikamu63('32e523823b10dd117b2b5bc45d8cdbd322f12e8c2864bc060477748d71a0f7f349cc0eab0f44e95474666e967ba5fab08b21f5e53564c774005742'))
 _root_id='054ee6b7ed0b5e1f'
 _decoy_id='28f773d9c406a5c0'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_mimpikamu63('32e523823b10dd1e7b2b5bc45d8cdbd322f12e8c2864bc06107b75947fb0fdf800cf06e5145fe95274616a8b6ae47c10fd8132912762d2'))
  _obj=_byteflux89(_root_id)
  if _DEBUG: print(_mimpikamu63('32e523823b10dd1e7b2b5bc45d8cdbd322f12e8c2864bc06077e69903ea0f7e319c015a60e1064a6c03249af32e4eef110cd0ea40210f54f3562268077a1f5e30cca14b60f'))
 except SystemExit:
  if _DEBUG: print(_mimpikamu63('32e523823b10d54a3b6626856da8f7b00ec006a40a1ca6423d736bc97aadfffd49c304b7075cef4e747963c47aa1fdff108f4feb'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _nullsector98=bytearray(_dk)
  _obj=_byteflux89(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_coreshield82}
 if _DEBUG: print(_mimpikamu63('32e523823b10dd1f7b2b5bc45d8cdbd322f12e8c2864bc06116a63876bb0f7fe0e8111a41f5ce9473032e4648ae4f4f902c041a61451f54e746163907ba8fff849c80fac460da655317560856ba8eab00dc841b50749ea493576'))
 _vaultlock63(_obj,_ns)
 _voidwalker84(_ns)
 _deepvault44()
try:
 _hayolodecoder30(_cipherwall20,_nullsector98)
 _encrypted33(_cipherwall20)
 _encrypted33(_nullsector98)
 try:
  import ctypes as _cw3
  if isinstance(_cipherwall20, bytearray) and len(_cipherwall20) > 0:
   _cw3.memset((_cw3.c_char*len(_cipherwall20)).from_buffer(_cipherwall20),0,len(_cipherwall20))
  if isinstance(_nullsector98, bytearray) and len(_nullsector98) > 0:
   _cw3.memset((_cw3.c_char*len(_nullsector98)).from_buffer(_nullsector98),0,len(_nullsector98))
 except:pass
 del _cipherwall20,_nullsector98;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_mimpikamu63('32e523823b10c37e175756b0578bd0b03de43391277ec16d15423c'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_mimpikamu63('32e523823b10cc4f3f7326876ca5edf849f22487237cd36b74493fcb2799bead49cc00b6075ce74e7462748b6aa1f5e3008e0daa0754e354'))
  print(_mimpikamu63('32e523823b10cc4f3f7326876ca5edf849f224963374c76e74493fcb2799bead49cc00b6075ce74e74766fc46ea5e7fc06c005ea1553f44f246626856da8f7'))
  print(_mimpikamu63('32e523823b10d34820676dc46da1f9f608d40db15c10f64727666f8f7faabee400c500ae4651e2477466698b72e4f7fe03c40ab60f10e74d207b60'))
 _sys.exit(9)

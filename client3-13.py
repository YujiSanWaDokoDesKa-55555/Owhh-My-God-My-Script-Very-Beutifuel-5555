import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _cantberecode43(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _siapasih88(_h):return _cantberecode43(_h,"rt",_pk_rt)
def _shiftbyte22(_h):return _cantberecode43(_h,"sec",_pk_sec)
def _nulldrift17(_h):return _cantberecode43(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('ab6b61e1a56a02d5a3e8cb405b8ef6b8dcade3b4a7103223cb307517be431d3c')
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
class _RateLimit:
 _hits={}
 @classmethod
 def check(cls,k,limit=5,window=60):
  import time;_n=time.time();_h=cls._hits.get(k,[])
  _h=[_t for _t in _h if _n-_t<window];_h.append(_n);cls._hits[k]=_h
  return len(_h)<=limit
_rl_ok=_RateLimit.check("auth") and _lic_ok
def _naonbang36(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _layerone91(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb6fdba8f5e1372b9715aa9ab33cd26'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb6fdba8f5e1348bb6a4bee941bfa7ddcd3cc83a7771366b4794fe5c65ac35decd3d286bb6e5275b67607a5c616e77dc2dedb86a96e1365b0795ce88213fd7595'), _sid)
  _sys.exit(4)
 _ks=bytearray(_naonbang36(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _ghostmode70():
 _o=bytearray()
 _o+=bytes.fromhex('e17f7ab0c83577b7')
 _o+=_b64.b64decode('mfxbejy0gXc=')
 _o+=_b64.b85decode('?c#I89mVM%')
 _o+=bytes.fromhex('6f8d1802968dc5a6')
 return bytes(_o)
_mimpikamu77=[bytes.fromhex(_s) for _s in ['8cfb0b020abbe0cb06138ba5f2687b8e3afca656e2d4ab3d3eb0be09616e59f5','803b75a2d87332b2eed1df7470756089f841a5f7d4ed2df72704812530db824e']]
_stg_lbl=['s1', 's0']
_bytenull96=bytearray(_ghostmode70())
_nullweave70=bytes(_bytenull96)
for _ki,_ks in enumerate(_mimpikamu77):
 _nullweave70=_hm.new(_nullweave70,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_bytenull96=bytearray(_nullweave70)
del _nullweave70
_pk_rt =_hm.new(bytes(_bytenull96),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_bytenull96),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_bytenull96),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_bytenull96),bytes(_bytenull96),_hl.sha256).hexdigest()=='7495626573be86eeb4d14b2667d67d6cf7d482c088bcccf1e9a43a4e6d26dec5'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb6fdba8f5e136ab0674de1871be03cd996cd86ae7a09'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_vaultshift73=bytearray(_hm.new(bytes(_bytenull96),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_siapasih88('47ebb6fdba8f5e134e97587bdaa533da53fdd3c9d8e63313e3558a0ecdaf33c952e0a0eba68b237e4e915b'))
 print(_siapasih88('47ebb6fdba8f5e1367b46b42fd8e13e078c396cdcfa9684768b33ecc097252fd79c895de9aa4771360be7f40a99217fc31db81de8cad'))
 print("="*55)
 import platform as _plat
 print(_siapasih88('47ebb6fdba8f5e1351ac6a46e68848'), _sys.version.split()[0])
 print(_siapasih88('47ebb6fdba8f5e1351b97f5aef8900e326'), _plat.machine(), _plat.system())
 print(_siapasih88('47ebb6fdba8f5e1340a77d46b3'), _plat.architecture()[0])
 print("="*55)
 print(_siapasih88('47ebb1f8b2e858022eec430ecaae37cd57ffbcf6a19c391348b86e41fb9252a83cd996cd9ca16c5d21b6764bea8d526c9c3bd3f0a4'))
_goodjobs79=[]
def _ngocuyen45():
 global _goodjobs79
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1364ad7b4da9920bfe7995'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _goodjobs79.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1364ad7b4db3'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _wraithcore72():
 global _goodjobs79
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1366b06a5afb8711eb26'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1366b06a5afb8711eb3ceaabfcaa98577a4e9b24'), _e)
  _trace_ok = False
 _goodjobs79.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1366b06a5afb8711eb26'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e136cba7a5be58301b4'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e136cba7a5be58301ae59f7b0fabf9c4a7c4fef'), _e)
  _mod_ok = False
 _goodjobs79.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e136cba7a5be58301b4'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _goodjobs79: print(_siapasih88('47ebb6fdba8f5e1368bb6a4bee941bfa658fb285cf8e427a4df5364ae0871fa378c692d2cfac6a4164be7f43a0'))
def _driftkey44():
 global _goodjobs79
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1373b06f5bec9506fd26'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1373b06f5bec9506fd3ceaabfcaa98577a4e9b24'), _e)
  _req_ok = False
 _goodjobs79.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1369ba7145a99217fc78ca87da84bb6a1371b47a4fb3'), _label)
  if _DEBUG and _http_ok: print(_siapasih88('47ebb6fdba8f5e1374a77242e0845de668db83918ca46a566fa1240ec6ad'))
 except Exception as _e:
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1374a77242e0845de668db83918ca46a566fa13e6bd1a537de48e6bcf1d5'), _e)
  _http_ok = False
 _goodjobs79.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _goodjobs79 or "MODOK" not in _goodjobs79): print(_siapasih88('47ebb6fdba8f5e1368bb6a4bee941bfa658fb185cf8e427a4df5364ae0871fa378c692d2cfac6a4164be7f43a0'))
_rawpayload29=_hl.sha256(__import__("json").dumps([[str(x) for x in _ngocuyen45.__code__.co_consts],list(_ngocuyen45.__code__.co_names),list(_ngocuyen45.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_coreshift90=_hl.sha256(__import__("json").dumps([[str(x) for x in _wraithcore72.__code__.co_consts],list(_wraithcore72.__code__.co_names),list(_wraithcore72.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_shadowexec69=_hl.sha256(__import__("json").dumps([[str(x) for x in _driftkey44.__code__.co_consts],list(_driftkey44.__code__.co_names),list(_driftkey44.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858012eec430ecaae37cd57ffbcf6a19c391352a16c47e78152fe73c09f9fc9e86a5d75b0795ce0920bae7fc796dc84bb235764b37740ec82526c9c3bd3f0a4'))
def _nullgate91(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _goodjobs79.append(_rawpayload29)
  _goodjobs79.append(_coreshift90)
  _goodjobs79.append(_shadowexec69)
 except Exception:
  _goodjobs79.append("SELFHASH_ERR")
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1362bd7b4de28f1ce93cc69dcb8aaf715a75ac3e49fb8702e63281dd'))
 _fps = bytes.fromhex('b1d9c9cb2b1bf27df78aa251d72b67ea')
 _fpb = "|".join(_goodjobs79).encode()
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1367bc7049ec9402fc75c1879fc7bc66416cb46d5be2c601eb70c9ded78ebb6b1a3b'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|76b35e4b4a300e2e0805d208fcb99156b5cd8fb3708432e5d8789584cb01b0cb|098f09e1cf1feb845239d98f79231dab7ee492ea0403ff14f7a8d2dff77759ee|c6acbf116655ca67bb27c7af3e2870b30d926cc082cbfa00d7fa2f018db4368e': print(_siapasih88('47ebb6fdba8f5e1367bc7049ec9402fc75c1879fa281507e40815d66a9cb4cae79c995da8cbc6a4564f5754bf0c613e57dc1d3cc8ea4625b2df57a4bea890bae7dc492d1cfac6a4360be7f47'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1364b3784bea921bf8798f98da96e8675673bc684bedc65ae369c194d486a6235164bb7f5ca5c61ffb72c898d681e8775a65b47507'))
 return bytearray(_ebk)
def _bytemagic40(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1344ad7b4dfc921be07b8f83de96a46c5265fb3000'))
 try:
  if _DEBUG:
   print(_siapasih88('47ebb6fdba8f5e135eba7c44a9920bfe7995'), type(_obj))
   print(_siapasih88('47ebb6fdba8f5e135eba7c44a9821bfc26'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_siapasih88('47ebb6fdba8f5e135eba7c44a7b92ded70ce80ccb09739'), _obj.__class__)
   _ccn=_shiftbyte22('37b1586cd22ebabea6')
   if hasattr(_obj, _ccn):
    print(_siapasih88('47ebb6fdba8f5e1362ba414de68801fa6f95'), getattr(_obj,_ccn))
    print(_siapasih88('47ebb6fdba8f5e1362ba4140e88b17fd26'), _obj.co_names)
    print(_siapasih88('47ebb6fdba8f5e1362ba4148e08a17e07dc29685'), _obj.co_filename)
    print(_siapasih88('47ebb6fdba8f5e1362ba4140e88b17b4'), _obj.co_name)
    print(_siapasih88('47ebb6fdba8f5e1362ba414de68217ae74ca8b85'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1364ad7b4db3c63dc5'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1372a17a41fc9252e870da80d78aac'))
 except Exception as _e:
  if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1364ad7b4da9a32acd59ffa7f6a08639'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _coreshield16():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_siapasih88('5beaa7ebbd8940763b'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_siapasih88('5beaa7ebbd8940763b'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_siapasih88('5beaa7ebbd8940762190466dccb626c753e1c9'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _shiftbyte22('00ac666cd83299a3b1') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_siapasih88('48fdb2fcaa9a537a45ef'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_siapasih88('48fdb2fcaa9a537a45ef'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_siapasih88('48fdb2fcaa9a537a45f55b76caa322da55e0bd85'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_siapasih88('51eea3ecd5'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_siapasih88('51eea3ecd5'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_siapasih88('51eea3eccf8d5b7044854a67c6a848'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _shiftbyte22('32ac6e6bdc') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_siapasih88('5aebc9'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_siapasih88('5aebc9'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_siapasih88('5aebd3fab78b4663559c5160b3'), _e))
 if _DEBUG:
  print("="*55)
  print(_siapasih88('47ebb6fdba8f5e13409b4a67a4a237cc49e8d3edba86577a4c903e7cccb527c248fcc9'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _nullsector73():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_siapasih88('47ebb6fdba8f5e684c9a5067dda920d33cc896cb9bba625064f5586fc0aa5eae68ca81d286a6624768bb79'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _shiftbyte22('00ac666cd83299a3b1') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_siapasih88('47ebb6fdba8f5e684c9a5067dda920d33cfb81de8cad716368b13e68c8af3ea23cdb96cd82a16d5275bc7049'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_siapasih88('47ebb6fdba8f5e684c9a5067dda920d33cc29cdb9aa4661347945762a5c606eb6ec29ad18ebc6a5d66'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_siapasih88('47ebb6fdba8f5e684c9a5067dda920d33cca8bda8ce86b5c6ebe3e68c8af3ea23cdb96cd82a16d5275bc7049'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_siapasih88('47ebb6fdba8f5e684c9a5067dda920d33cdb9adc84e84c78'))
  except SystemExit: raise
  except Exception: pass
def _layertwo18(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_siapasih88('47ebb6fdba8f5e6856944a6dc1a23dc9418f9ed081a1775c73f56a46fb8313ea3cc292cb86e4234764a77347e78706e772c8'))
   _os._exit(7)
def _layerthree66():
 import threading as _th
 _t1=_th.Thread(target=_nullsector73,daemon=True); _t1.start()
 _t2=_th.Thread(target=_layertwo18,args=(_t1,),daemon=True); _t2.start()
def _phantomvault85(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _ngapainbro47(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36']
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
def _protectedbro91(_d,_p):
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
   _v,_p=_protectedbro91(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_protectedbro91(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_hexdrifter60(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _kagakbisa49(_sid),_p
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
def _hexdrifter60(_d,_p):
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
  _v,_p=_protectedbro91(_d,_p);_co_list.append(_v)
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
def _kagakbisa49(_sid):
 _sl_db={'b6dc1188d9effe79': {'chunks': ['^0!TDg%U-Xg!jAx94B|4VT`Ir#icEE&t;<J4KJ4HhLj@YO`Rh5PpdNFI3KbPQp4E`()H+?%T', 'Qzi5kRNu{I8urcmYbh@r!t`jMgu1eCrSIZ>%D)rk@=ejjFe))}u5o%%=LcdpbOyjY1;j>>-B', '_fo?^M^g{RE{&=PfQou0B^L0ls`4IJT@O56_$878dsawH)Sghe3_+V9{-GBqnVISK*t?JJ8?', 'V(i0X}SN^??tRpm=-da=+!90Qf^zGyHr&cyA7qmDYHwz!afB#zRqe2WW2r4^nNKO=@m-n(X8', 'S!;G+nh=;MEJMoHp!^}Yn`$x5C|euZ4W|7<wCLW$*nRncJ|_436Aki%IeyN{HK%@gC&i8$?(', '=YvDG{s5o3Y~a9ZHd!DC!S%~ISS)~zf*{^rPNLDv0Z1UP&nz2@0aY95v;?l@T&N!?ei1awlx', 'U#*UCVjqQyXVU5<ed=HvE@fJ}ZR)@=Spc(#T7;-fbr__HoVFDu>8D4kd8`niXmjy$aXD@UWl', 'SOKL)pRkzWZ-gAUko~eWpp|KN@y?9#iE!cI+D9i4ALl2IX@K2`*OB?<N22k}*q+#z9Mu;5TA', '12s6O=Uoiar#o2JH@szAxXMjo0ZyTHCx!C^EezP*lxUhRSB`q?Ppsy1#i;v=xEI2'], 'nonce': '269a656af2b97d53455abef3346b30df', 'mac': '10c044012c25d7fa8437c3ce62bb5bd87153f1d3234e890097ee44f4d87854ef', 'salt': 'd652a2cfa975c4a16323804a0ba8c1ff', 'parent': 'e8b29ada05f2310b', 'nested': []}, 'c3b834804023bc75': {'chunks': ['Ra?T0{i6DkWsDHxh%J{7Wc>(EbQ&lX+z!~4{+iR7>OI|i(OPqGfwxY}Z0*@~{?-^!U^mM!2t', 'PPquo&Dl0!LJ3P56ef&K6o4{ou@E82(e5_T-#&0w1N>zf6UsbSb6D+_z)x7(@sQR0y5%JHrR', '%u&Wu%AOOnI2Ag+q!gJPVl~@*i3uf|xOx-o#Txm>Wsz9|SXdCRPPRRPhm?kWUO;F!AZ|V2Iv', 'S|ZC!tu4t3lj-K(U`pjT1$d79iXC+VR)qeQjVpVf*1q7Ts;zhdw+%3xC`n^yOK<)*l7Vi_Qb', '*P9myFc7?uN=W67^5;yX)4Fu>oe2`ixHiX$GKFISGl`dwm|uO8^!5hG~h*&Oz+j1ikG3gX~8', '><W)YO9zu~Yr1`h+NeG?_C}xzC<^o*r~5{-I~RuSuJW;Wy~BFscWEh50G0#Wu~?p^1lZCz==', '|IjPJjhOSgyUlI%Z}k1Gu#sNV%7b)~ONXIdc!2DZvC2{tF)CU=)cCc|C0ymI5)eq*|OKD`FS', '%X})cr5Qw<2%*-tmQ7eE=UCt!{g;-nH?CL?iLZyv~rb|*SwqooMDoTdVsNXeu-Gi7cipg~Qh', ';Kn`mQF3G8l<_Kn!%|rJYETr|5{yDiv${lnQnP-%Ot3BwM8<}&WjL<H&SQkJ{H=lL~8xQGhY', 'LTVVk~}3lvhO4U^J^M%ktT@XR!lRdQVk!A3Ef0f<rNwY_UiO8hL2Rmv7}v&6Xwrq1MpX^1VV', 'i3*k#V9-laE!ozq%~x$n9qSBR31V$D7P(>gR^%C?5Q$VJ+Xf%N!5I}r3uyse!8CTU<$a%E#?', 'w#R<`*>xn<#@n5vFVTJKkQqgH*_?A=a`!!YcDjQq8a7o{QG%Ui_oomL0@RbOOm?jkZ$tnGKg', '`JR|}xZDK-|<ivP$vlLnQ!@vC78s(zWuPajYo)a8tn>^cnGZ2;&I8R=wpRy^(1jRXzFah7=P', 'Zb+A$?-IQ4qK@86GeKWhkReuAi~;GC>+|dTCpOfXTXI)0nSa>!>~fyqP*@Dcsh-BviE)4*1k', ')jG5`+!C;2nj2_K(^-pm`snl)u+gC2cjG64s2mH|>jQb0Ntur4pJdm9FWkh{6wpFGi$6d!65', 'cN^;V_?h(c8O+BZB>7W7U%5V2z);br4pTLJcdtSNbX2FACcOD}*1;{tE4D3;Vdb|C)MeH>hQ', '}(r8t(H4y}xjM3L(_PY-%pRPgRULD*!2IrbxdeF6W19I(_689Hr4(vg&viNhxZjI3Rw@0=P4', 'wifusc?|^fc4fRdIW^=Y`G+0EUZzAH<V!5KSfsTs9S^IPCR5ojG4z&_O4beAgFZ28W$CCiM7', 'E1B6;#>^dVsBMin7_u|kXG39ia~3^FjYevfkXPssPKfW5$;Q7rPypurDWpL3(m;Xj$Mg<!YO', ';=Tq4t=cq6V81<VUgM4d(S`C>YIMCwdH8NyM5%zNh)9L77YFtfzk@ub1T#HuIxzNUEwZq|I*', 'wP*e1DyzqKhtZ%rc>hKV!d7Gp8keYm)6*ep+!>1HE*>&?xSO3$dK(~}MCG?|!zJ=IWUJw<Pq', 'D#Tt^G(Qmntn;-sdQ^hQ$;25N!f^0i#EkNppahfo9)V(ONmRg|@)-79|lOaF4tj|MU#VM(xx', '?@5kf?hSag>{R@t#YIyDSrL0g0Tw#pS3h$5(fpyO~8}cMxKhPw*ADC$Sq0I#&w2R0ebi9?3!', 'GLkLS}T8(5-f6Pn^wAE22+}(Sinoy7jyOV2<rk(>zSn|fR3{Nvjt=Wz7F@o$)Beob*VA9Rec', 'Wc-o&=$iAN?mYMjpMR>uvI@toTMvutcX>9?HH@?@wHUuP8@$D78}tru&BtON~-k-^YUY>oyT', '5`WW%Pu~081(|lKvRbcu^G#*YL_DclM6O{>'], 'nonce': '24c3c23bb63fda9db0aa5e6f029f045d', 'mac': '55cda0aa367ac84c7dd07636e8c7963421ad5c7852a3e3f1a4bb96da88fdd06f', 'salt': '724bdd30742504edfe7810b0638b819d', 'parent': 'e8b29ada05f2310b', 'nested': []}, '94ea1d7d56ae2801': {'chunks': ['sp7qf_>54=Cq?Wh8|5R~D6*4a0f<P&MqKU7;J+4>amx`pXbNa$E?Uq^uBuUJHzAB3fqCfPVu', 'KR|SQN+2-Q}L0joM-jkz>xcTK6tgUd#k)D`u26uAxA|urdTB(QQBAO$m8JSHZ*C$%b)EXzt|', 'hvzR*VzsQH$xZ!h?q<KBfOSbv*XGregAmFT?`Yb|P%Q?1}-T3}^ETLQSZhDD1x@IlMDs;eAS', '+YVlxYW)xD9gZ3dk}ju?@bWu-v|@lcpzv%_ay>n$b(5eOyzJ)ZlM98<%HOqfCv~h*8pHkGG2', 'eA>rQtZkv6EvsHLwKAO@1|W9#laiYgv<y9nGg?IQuPHF{-c2|Bz<{mo=$@Jr9$b0k};^I0R1', '9!pC}{<aMyf_EBNJAzx*_&&h47n8xJ&Nx(&Rj#{Lxi@4Tc6*cKv_Z%|Eg(y*GVjX~H(ALF&>', 'eHJMkjggy(qSa{x_v2tXUsT<8ox$(t4t@<9@&mV`ZwqM{GQ4DcL}nyl(>&)uy*aYBausO~9s', '_RyPqp2Xb8a@0q<kDe@AT5;{zi9l#O9{)l90Wf(DYO#^d=h`3`zVmn_2o!2Aix4EJ60@Iuo(', '8&lw)5pZu4f<*glZAY!mu;x&{W3!6D=Xs&(6f_g9pqc)T}}~_cmOCW(2~g#0;gKz1-ukKlz6', 'IcgW=hp#tEt#>w=XT<`Zt|!+Nd1(~t@m_Ys){OL;jLB;(4K`iMT}$9bA_ILR|Dt)}6<9r87k', '79NN6hZ2cMnN+26)zl8`Y;ESlCHY`KR3XyU-VV7Z6kw|E1WrhHn%)j}hid~lfUa_-K?%AA(>', '+i?-;waHjAEKYxN3I(e&*5pKjj<YOevvdv*Pd03o?{KY(2U;dOAFJ!NBD+K2iUiTgC<>j)sT', '<4eb0>nPHIT#WC3vOzxbR@}OQfRcp`jzRg*x$!uMT%jdAmAr!<k3H<-C@Klw+_tFBtS1jp^K', 'qFLdiz`nI_?&IMRKCN&F2dvbNON79TD^$(zG-J2(VL%ZYl`(U?i6xi^pqY5I9rgsk}tTD*<+', 'NpDWd>P0bnXPd(ck(olvS^6ruozS=6((52<Et105e>L5p~jcb@T_VD;0}((dw5<67b`xR1>v', 'gQ@eW?lU}9=#J`o{hae{06!zA'], 'nonce': '05d2485842acf6b45799eb3ddc2809c7', 'mac': '8421a8503e5c5d599fb77fcc30f9c274e83b92c44c7979bd677c7788ca28a691', 'salt': 'd27f2ceaaaa82ded1611131c883ec6ec', 'parent': 'e8b29ada05f2310b', 'nested': []}, 'dc5d8b696a190099': {'chunks': ['FSHd_ROZ?XE$s5IO|r=nCiRX9sW{nO5Z`BsZ{BZ5e}ggRh(G)ltMKtIN}4o~sd{(Iev*?x>k', '7~TaI@^3S_gYE1)d<?{Na*pZct>kak7**gj8y2$_@1I^<drqjxcbputIZaJ1bdo4Q}AVv_LU', 'lRBjY^M%R0c`RT{KYlq!AEKkkThCd7c|CEg8L146sL%``Lsfxfka_w3FywfpBV-OU`<9#VAr', '?)|fx%Yfkr(}aFb*G%aV%6xuKfxpnk##)kaf><(deYw(rT*etV-=AuH8L&TFg1xhxD7#m-{b', '8DorxKOaS*s(Z8r<^M-(nQW}CYkbHOLXz@Hgykio!Iy#V0BJKh;qS$?474%}Xe7KOcV%KHFt', 'pW1Jy=KFo;-sjYGtd#wEqnr1k{MmZ}wV)AmL!Qm_WoNkh!~pgV5GfipZtCJde`@-9%o&5H>h', '#dUOd0#h|H@dI_<?^)PbvYmZxJsh67Kxc&gJN$E)9pFEXz#p2Y5iRU=9C(BJb-6w;2^ZN}E>', 'u)m@2d*_mfc-?Fhbe2;<OW3<KKYmVIAdu<?ZUH+g$lTNQIw=V<9T|pS_^kvKn=(!yn=y?WY6', '~{L0!T2xX=6$d0^Ln45HUtW7j`-in10HmJ8U|wvt99X$4~d+c`)^zxX=BbbJp&8}Ia*7$V+Y', '4j'], 'nonce': 'd8deb32e75db0202a1b0f07645984858', 'mac': 'd6f18d639584f357fe875f5ab73cccf153e4d003ecab640ebd5c16ee75fd1a33', 'salt': '101c4554de2ab7dd4ade545d0385685a', 'parent': 'e8b29ada05f2310b', 'nested': []}, '10d82e8a5ebe54e4': {'chunks': ['J#O~-pS2{kOD=E`rx$N;9*Uz*D8iUB9$D4>vs<cjA!<sO3)aM{e`(GE8!iXxu!T%m0vAUAki', '}ldfCkObF8>Uv)LEZ+JhkzOcK12-T5CG`w$y9L(HZFq-nX`LJysOTEwE3vsX5A}jtqRL?o&6', 'pRK6(nC29<`5=8<NG}ZH7WXLF5zZSpRZ%Sz!*bpwh%7IZDOw)JBjzvO{#*Bmd90Rjx+^_p9D', 'd9W#jC&aa3{y|=)&5-YD_+z(z@-W2SsYHbKZu$DfNjI*ZOlS)a+!?xD!K`T_bhdhaDw^`j*{', 'rs)>G;-QvW=n`2;(f`*bCfWX^aqdj&BMhs>)0y&|vk(E}XS8@F_d7^&(5^^N-7IAR7+!=Ou^', 'J{XrP$sYWA1IY8a)LvhU90SQl6LgiPoeV7lGjzQZzur9)5Y^nQbDRUcv5`7!q(;0=gHTaA-4', 'A~X@Hd<0=KXvyGK3K{Qds2W1Ao~P#a(v0v;v^;nxN0L^qc#bxdQ6efsA*i^yn;2I<H?-J+4(', 'X*U!t7NI{mjEoqUq)|+ZS>sXwb|GwX8(G6x$36oc(v&m^9I!d;2&!4nlAZ|3sxVZ6_#G0Dc8', 'kiWH2A)If=`f~#0g;!dKEdegylaU8P<bpj5<N*i>7T*71+*blSRBv%tQ0*qG@Br#(5(Wg`Na', '7U%SeLe%BzkPXZvWuuyu#Tl-LQu`;AR&XDqR+hWttL38wkVpOon)o%F(=$ieV(>J@7E9>T=l', '%xo+NNyPU31=)-LGo#%i7M}6*=F}jO0&a=^Ofg5A#EI*n?xt#Ia=EN=fKDYhSe>;Pr6L;t?G', 'g78dCJ*$t91u5(X)a3IZpVFmzAC+qiGc^P8iL?vY1sM+x1a*ML>;mPO`G~uCGIAW|G{?q@M-', 'L`*%LZHvB)Ktp9Qy)OT$~MemI-2zRq_{-hq)RRV&BfL=rnr3g?Xo()p`e{=^n^qk<sRP>63p', 'O;N-@d-10_73=RQG!sL=(-*d7VDebAkPVaBzX;44Eri7*g_LZPjYL!_4%{AoUkvzDE)ln0{x', 'D&sgCly'], 'nonce': 'dfb499f984d35cb46b0d1e19def6fe6d', 'mac': '5753be835970deae9d270809103d895312b452d6c17d8f0b2d3ff3d89068e11b', 'salt': '31ee598d300df441857456c33397c5b8', 'parent': 'e8b29ada05f2310b', 'nested': []}, '32dc0dcdf8430bf5': {'chunks': ['_*O^*q>&e7vP0&<*_~}7(QkH&-5eGh`B2M4gEQZwB58=XCr7MV^ysNI7$t!!eW`dX7cnppV-', '%l!$8FVL#<EKIBU{EUct;Hc?3rVN%|z3clY0vaZJjVNsn1w*;b?=GGC3)EI#*zO0IP}q_j%r', 'uf?D56c0oHddHi^3hcfH?6T;j5e|7fWOsIvfyiJCvd~x09EGxmmmX*Saxr7AlRmD$tZVNB}Z', '-Z|>p+hZd&}BJKc(}vI{P4x#NwMXlIQb(IzmLSx^nV9hBbx{xmOZDFIMDUlL-*3<{e_zk|2$', 'LYYw^U|Cp?(~7W3e;2!~SY0oDc5vV(*7g+T~aHML9eW}4TZGW9VDz8W#$U(+jZi>9*y_4-0Z', 'GNljckUo}s(@5R6Ojmg6=onFb-THmS*ydZ3<<<>|IlVPnA3r;wickktWAoJe!y2(doe%LTbK', '31QaR~?M2ur}!RIcfjIfy8#5rh%1(cWr@k}z=dg};Tz<7<Mjg(25*L6PGPx1f6N0=Z@!EwUr', 'mlXmuxT2zAyM{_=I*ncdf*(Utz&B~;Ou;Se77@5tdg5pm7LXIbvdNS|QW$v!0#v<{8zz|h}j', 'x0YKX#&#xGp(NBGl1~{Pm8OdPN~avGVh?n%F%89^;5n}h|Q03UOXmO+pe3Cr_149uCQu;m>f', 'keNJdfeh~_e?n@N~W4wlhixm^sWNL!84$4b#o6#nAQ+gS1==$HojvU!<1kr*z4-~F*Y?1njo', 'tmdl=*OY_ZOhJPI6LPQYvnjbY-(=+Vcwif6gJf|Q5{~0Dd%?}umBpBB%_Ej3GQShCpS-w0Kt', '&wo4#iJfpRYzVA(9wT{o|9o9)ag=;p2lg$kUPYGfj3t5W!Q6DtVNdJ!H~F+vaW@e_Kq3)2mG', '#0@#!j&yB#ciHmIu$TTiC!1F13ht{O~5RQ8QPt2HuiqKaI@4l$hz#Xm6G_{zMRX&*`C<(LKO', '>-dXR)@N!jaSa(3kAS^QdHiOV?DETfiTJ31r}`BXR?IrkcJ#G@H#_Nz}?>QFW<n`f>*vss~l', 'wvU3<v@)(|NEhE9b1KGV(@JRb{A85oY-e*{E>s>ENRM#ER;%%@E~6G?V}v7+3<t*IZyNM_Zb', '-9xgiyOckBcdAp3;?z1g;O4l(an_cIFM|G;#MGM$3dcw?3W4)GS_7ToT%zpE*X)l|FJF!<9-', 'sXH_3^(3sYzBZ+xc@2Mydo;Ul-JsTK)*fOf`s-j>#kgnJ%RW@)o&AGvS04Ju{+lg<8Re=UqT', 'wzPmy_<GzDllt}en;En|`W#a=qYCN8m>wQN&q`;=3b8$!QAiKWF8`+^2XJd28@2!>(UQ5&LY', 'v9(orr=}8^awQ}=HT<{kS0U_6j!5K0z0%{u9T6vxPhzm*RKt;r={jV6GEi6=}h-HWA^q>{r}', 'NXl4DOLBn56cy57BqIs#$DvU53A)dkFDI1o|2#e?<c3uT67o@m@f'], 'nonce': 'de809ce8c49501e53c78c155d8fb862b', 'mac': '542e1599ac2db51d43254569f050f056127a534b4e81c60d440f417514b97f0f', 'salt': 'e5b7d4741bdbbaa05b8341148acf01dc', 'parent': 'e8b29ada05f2310b', 'nested': []}, '042551f222ec8eb9': {'chunks': ['?{1cgsNlJH=bzg*Ql8JcbN(ZB{|0K<x{DlI{{n8+5kWQihNbTZN-fG&-8*uce`OMJfzt7>^m', 'qr4U13SWTNL)%WxpmOx7iA&1(r63oHhtm!ows(m6{;s*N;-t_IAZyx~2(uMsv4TG5Uu@PTZR', 'Mu>-@bTUHf8x#IS6z^l>L(P#D$>ybHBxAct)OipBN#%^u4t>zF9*T%Sz?r;w1OEyrk-~p1*A', '9G*#mgcv{=~zLB8~L^H#3B8@<iSzF{N%3?ygYLWiNpiCROWoAD#O|LYr&^)C*b_c$xgO9dkp', 'eJves<^)sSHGDGXcm@zH^lwj|p0zuw(^WW#9@(1Q)~we;Xn(vzV3zYR3&7Uj~b2gn!7HC~NA', 'rD1}M(~JZjIa(fq<}sjRhTPkYZPv}(&bd*S4E+~f5D&2UN_MPboW<58-<m%on}r`31`ZhD1~', 'ckmA>ay4#qa@u3>oiM@_ef5w~VGf!I^GGWi`d8nqHGo;}PW^%eyZ5O}MsQmxndHB0jSfdg+2', 'UV|7*kXmI+|kZ0RZHyNS0BsiF1;>?m>T@-MPg0w6ez#&eP<_W^r3;&>NIlW=H3p|{{cY<j4h', 'k7LQ+ulqSAyBEkb~n~Ix^4>qlDum+X8c8)oj((8o}9n{ez^hJ61~}8DB@$Xdt<{K_34C`zHr', 'AcwDz2Fg_t&Q$(`B?6`HnmA2j0Ex`L@$gemBubo)K3G#KZw!3;XR65WR;o(OSIl6U}il6(|>', '_HlMC$E)r{$pZ?z?BRbk;$29rMVYci(9o1zjqPnjdg=i`av?-_JyIZ^I#;!f3YPcaLg{9ymv', '@uSlfqgwEo%UBoJ#cVyccH67O)#vd{)w$A$VUaFRd%e??#G?9p@F4iLj8wa3AhDZw(DyaI=r', 'mCO4y!X!53I_Kgs=2i%5d@OIr31qj}p9||wXf;jkC>j_?WfWw4hAaV^0sVPd4skJAV)!WW~c', 'uxixL3rrKwAdw9c^YW4SB?Anr~CQ({t*B>hFKfl?m*x_npv=rAP@(h%`JrM=tqL0o^=r<)rn', 'hc(!H4*H+5F8xQmctE<1uot>tb|#oP9B$TEMefO|8M%x!sf4}@481x8EbTU=8^Zbo9yVz)L?', 'J^S2$sn6!='], 'nonce': 'ac2379e1cb9e63fa4489cfec77fb2500', 'mac': 'ad1ce8a472174e5b31156875c4ebb3e362eeea4f9fc649bd89a7844ecf7ffb66', 'salt': '01c4ed9848cee63c00ea1b057e6a06f1', 'parent': 'e8b29ada05f2310b', 'nested': []}, '90a17fb9b9c06345': {'chunks': ['u(-+33;#jVr+5zFo*)nfPB&<oGzx<cSuc>|>oV?newJ1Wx$|zxb?_iPk`XJs>Rz49o`fvIH(', 'iohp0<NYLoV{E%F2PHps!Xsn>DS(xN`Fy^~X9X!#aoA;$n450#vQp>OwIzZmtXQ_=QMBnGnm', '0GRG%}rqzlb=^TUxO}<Q_<3D7{$~<i%07EXXdOeZ`>)yd?avAa{`yw8kvz-CCvKi1UM*n2&A', '0NcI%>E5eQ3^754Mb`(;>F3f6P=#5u5a2P#&_>irc3R#hjK4r3Q!ZTN;j0~(TFV+{GS;5UhQ', ')x0HL}gYkF(ycbF@}TRzd3vrS>}s6H(auol1onAYjQKS%aqe4fKvjgjm>lMq$xCv6-r7Ob^8', '6{Cq{?V1S)6(8ii@fd9gDV*3Bwwenm>o!L_hI^Q=+%5Z4N7Rs^i>=FK9U@axHPDx+djOTo?n', '?FyQ2Tu}u0|LPFffjX4oDcIN7F<CWC|TuNNUwN+hB*l*4lB9DY8XFm$)&b32eLZ*3(=8+oa9', 'QVM#O}Vr&Tn><bd}y{L${@6c9<k-{sx%DRY#pNhl-!EW>~C?YIaRowC!iXl!vr0i!;!Rp7^Q', 'Wwlaaj@();u&szAQ`)%wI$M>%Eva{3aq>VBbjVb?)BM67{U!=-Yi#e)M1{3pVZWLzoXn68D~', '^&U8zqSs-N`65*DFzj~d&Ptu8fq8H6Bwx%UPL-=wcunP@%8ovGjQ<|^70)pO;)c?x!7vwJL8', '{~SOvubdRd^HBeX3Bp?A?yUHhobdb{ZRTdOp@2?-U?B<nK6d-gC-Q?aXjpcE_Dln<d}T)#yw', 'XbKA;uROf5w>No{kS4>?Vmy35whGLia=>><UkrTnBoaO|YW86O|*+G|0)nE>`nm!p<PqHIBE', 'D7kL)0<9CC0CD#({kSm=d$_LxyRIg+)Yv4j@>xEuZ^i%g%{me`!RHzY|ob(~~'], 'nonce': 'ef4f21da8a3d8885acdd19e228939e7b', 'mac': '1d8d2ce3b3879ab7d34e5cc1859757b3fd775a47427e368bbad800e75d87495b', 'salt': '096def4e04bd925fc692f152e78f49af', 'parent': 'e8b29ada05f2310b', 'nested': []}, '83f6ddcc584eaf7f': {'chunks': ['!vR<XVE$C9B46YK6NYb;t^Mf-EUyW&BW$9j4dqA_NnV$NAQBpTW6)B((t&0{YE{l?O&Y$Xta', 'Urbf_c@?m+#oza0SL*j{>N#4k}%Ty3UMx=7+>3tRQsVR#23bcYoB+0=(>t*{QdqXP(5KtZ#0', '@n<^E{4-2TN(~;QVq)gLwMnOQTmK=;ebj0T!y>SnOz%@y1`X|YhlUmd>8{8P7JVodTcAu-s4', 'X;(Mut^Bm>lz#!qSSgU$=OiH;iyw+))k6&{||l5a)bDQQ6PnAFl96Q{x|bTsFEkajo1LsF}P', 'OTL&Y!BJu6C)Fy{eM5C!HIqTU*)qW(fBsgLF2E0G=^<T-TE`@T_(IY8Qmr^sT-_Nq=uv~^@*', '^Nq~b?$M(^G!e=tzpJx9%~)$*1xHTuW2cEn6}8AAw`|AezYA{5IqhaCTBFDP1E(za#9m_mv!', 'aj>2jz)mTIkXK#enW)+RQ1-y-P&M3Es>PXCYJN+ozT(Vbi|Eex7*BVJ#0V;_ofCB!l!#13$6', 'v)y?G>R*D}GZffl06*xqXaRth`7^Hpkf67Joioe$BgCjZZRkcM-4HR|pZ4K!iR4g#E%Q~TEl', 'Y?a;hP9L5Z5YbQBeQ%Da}HYuB0tt>U#JBL1ox9a$%)`yihqG2mpWGn>&lHF&vBedpa_AK^xs', 'V}`1t9I-7#qQM$Ht^c^fH3dfN7r2Hb8Q2lI=B&AAUm#BV8)ovau_+gvX=!Xc6T5nhEgbCY5f', '=SA2J;3<HVk#cosA@x@AkiE!sx?I`@`}hKP`?!vut+&+K93fnw9IQ27`ad#yqvLRE;PdT<y)', '&S9WGZj{dB)HfXunBD)wt@@!wis3KQgkW`G)>Ov-OO2k-SZw-h}aaw$h6q5euDA3Pd>$gkx?', 'a@SbE@i|w6*OY9pgcy)Pi#9MXK8!SJE51M{ZC3@CmV*O*kz1o;blDj`7M!_YdO0xs$WUzSM'], 'nonce': '408f1e4878a4ce5af55551133d17e323', 'mac': 'e2d7653970a93943d0b9c77c155d6f2c938236372bb2644a1b1336920fd74397', 'salt': '798c772a952ad6122c20c12ad435622c', 'parent': 'e8b29ada05f2310b', 'nested': []}, 'f2126c24f14e2973': {'chunks': ['W=VNU74-r;ejK#Jan)S~qhCEIn?v0tbjsR!yb<E<kc@LF<x=*|&M^vfBe>6H_YoP^pBjlp%W', 'v;4-7#pGL?ZhE-gqhnReekBx|w#ves%d&mxmS^44S@D@Essi7`Q8_*hLh<Qw0Dku3=X{)cdI', 'coe}QajEgL^N)^=e=z;+CHBcKgMCpFYa_#*a>%S(z3=RdWLE9|qN30!4B~`54sCcLM33#<jI', '9j(Mu-njih^f-MS{*NyN?BJQxUk;#_rz-7t~D_|K%lO@nq4WdPYH;muY-8BQhnsr2Ld1&?#h', '|4{{}Q2yMZJ1yE$_oAbXZrJcZliF(BX{FiSP<c|SNBtG|exvZQT7D79~b'], 'nonce': 'dff41b60ad18ee5c388d2ca68523124d', 'mac': 'db525c7ba7a3c5870f02caeeb925ef8d97db152f1b6878ea290361a4ca60d37d', 'salt': '753f9031405e3e02ca64144c548ba7a0', 'parent': 'e8b29ada05f2310b', 'nested': []}, '19746e752850b440': {'chunks': ['x@0%iNX%xxHwnuAT{%<1ak*~8@6P~MaKRP7FGR#6j0)Uzo8-TBR*~gGi90|jQq`;tbsobKF=', 'OzPYWMlD)cE2twnlMR%~v(E_Y+|-ZT~bllAsa0NP!XiEwO&;-h(3vUXW^3PG`S+L6~P{kGX$', '7y&bt{TBl9U>_Z0rj-vwF(q+ZP2@exXbg~R+(=BEJo{|_CF>1BKTjP7g?|28iGnnF#NCE@mj', 'I^X!3kI?SYPIFq5kMK4^Wl5SV)-u_W)v)P)zi&+;}Zwvt)SUqxAKj^aodRx8}&>sntFUmMgR', ')|yV~bpNP$ZAX9eI~yAf+I#Tp2m-gBTfs~L|DKRX92t+;yPDUr}>TtxEF1_0wtVcmA)%L8^b', 'W27<G9=s;_0C3`}l;(_ZnSyz=a0{+^IT=}d!+NcH_H=+@yB;FjC}}#<sH<A(*>zRn*TM+tHV', 'm>$Q8NarKKGdXmpz(?dIhT62|e^6SjG(!4(WO=G^%rSGMXT<)wV}}vp!5Aa*WF&-zoe183S@', 'CrgPxNuIcqe*dT$VE?cnc&az^S+_?%iHZLe8h-rc32(C<Gi#JL(jcA*hw%o$>3a}{<21&Atn', 'DeX-93i6WI-+@#`_Se%Pb0~;8TQE0$}+QC2?f{SW_8rOF7>s}gIB6Ofx;e5oa>9FU>H0zuxS', '8AV2g=FkPZ`Y8Z-i1b(Ui#$}X>r^g&0jWODnv-NvVW;9GKapDrl3MnOU>Uj@O(da{?mmxjp`', '>2-$-c$Tb!W*#uGRw=Vqzv0M3F2@79g@^>PKlmQvqUeJE*}WwhYyPswB{J$PYg;S|g0jWmL{', '}L>3uy5!Cl=Y>Nv1Ka=JhN*RpZknO{UqQL54v%Y`qyhn3jD#aHk6yu1X`$P0cJVwEUpRiiCv', 'o<Ar6%=F*06K@9(wR=tMU`BzO>C2m7$f3t@^lz1d4ih9*k-5gdi`h!J9i7L6;^LbD44l@$tW', 'R3cyWxWh^)53da0s3gYE6@(8gI`oEkd{I`^E^OAIr&q@>uCBR{EOes5niUgIw+l@#waJYiKi', 'P9HC8>n4C<E_%L@;>iHC0QL{iOk#g3S<B(tH_YrKmHAp=;|ozL+`%t_v}sI<|1?y_>WS}p@>', 'b2Pbqm1XU(dmY#(?TsYK=(CI!*L~!}w>QStaj!<tTVF}a;&0^r%W?xye!nDEa7nLZF0B-})c', '4B+gHWbs>j31t50+WQ+3Y6W5xwqN|2SODL_MquxpCX#UxCgq3N6c%XH1Z3OkF{>?D&#H=jC^', 'gntBw}S7H?QX?_DE-2GGqJ|2y_A`>5}EyILnz)V6TE%SVla&~@iZ8<(9aeA{FUlOI<l1wh)g', '^=QXEX2Po`#DPCcDEB+y8Y4#Inx4pCo1+Z+g7Kd_yEeHW=etnhB>zI<o&*M<>BnfPi<TT%&K', 'Zv6k-Ob#^ulmI;hbt0{@43paweNFhy|9k&BTLbI*)e8R!_ncH)UFbJ>w-OdMkr391xkFj~k2', 'eyl{)i^kC17uOp-u=FvKI|vWiCq0)pw$K!}%(tuKT>+ek8+`Nb8c37WtK`<XJ~d3upv>a4kr', 'E4c(uzEx`qJoOAK%M_R48LNi!^HN+1Ij~nkqIw>42Wg(MSN;*ZAnh#sGUzsdIQLs>k{yC^Zi', '`aGSR)5<dE-rZ)t;GnpVc8XjT=m?$&~mN$u*ZoOnD8kytF^`m(uy+Vq4?C=v>=-Ewm#p}?;A', '<A;sxT6NTG-zc1Xb45t#tz{lNaL=vSLWOt3&@%*Xm*TY@MFua_)ZR07x2Qta^smv?#T9MVGU', '$?iv7B`%m0pHOVYzqX35`FhYC_ug>VO9n<RX5fFTH)R<oB+YQZMAUL6vtZ+w~%AhI@|#IK77', 'BLq;cow(9lC^)@3k-7)c=?wp~v$&0GvJU5-xjC`LgWle^UDeoVD~kEnhr2x<wf}^yrS+Yo;P', '2N4n7)e_t#N<_BP_%^4A>!>AndvkbPmDDvj?9r8-#72SCt6=wmgj7bO9uoJ$xVfPvFzSMqxv', 'VPQ~9|nHi;qt~3<XGfP|bo!E3TOJ!!_-T%?{V=g}qybrl+j#=iCrst8KeOA{Ut)VW5u1ZMNY', 'Xe@#zz<;A^#S*`R9s{Nr#@%0GT&L<!(*y4$fP}Eue@|cK4pdRSR~tX?jDfUzx0L5<SZd2if_', '!^dfAR%rKQ$tOj*zyJ(hlsuFz@dC6bP;m*DqV1X#AyI__X_raB~Z_9(1%A9ZNX7lqJpIXK%!', 'Ywc7ON`I7@*RtgA)FTCprx%b|wC&WS=Un=mlxQ;;^N73OiVw=yj%aCf#MZrH&IGPE+ljdGXF', 'KN;w#>`$rZP0NbBimDa?0;?N07Cb6Gm33<J~&8TOGS|59|^isUkoLz^PfSjV>vDH+QG`2D6p', 'T2S&qFXS+5E'], 'nonce': '1b22e98cf2a100f8980cd2f05afd618c', 'mac': '1d41b80761ad25eb7fdacd1dd8d0dfece2e430b4e2feafa8d050f5fb90db996d', 'salt': '89e7f71807f167fd487f0a913ec17600', 'parent': 'e8b29ada05f2310b', 'nested': []}, 'cb3db3a105568662': {'chunks': ['ZdxyM1@(x$Gr<=m%H`JSwjsPJAgCV#>0&1C6LzA!!7rE|jhY@N-`w&<o@j;7awioqJV5*wy$', '#E0$0Yjn%BGVCnab6-QN9Fun^#x`<J{&v^WbHyt64;zwt+z2ikJ$Q_uTS?`JURacXnx3I5;e', '{=WW8w`^yOa7%5Tznc3IZ=(rZ0z#ZzalYo3c90d&b$*<hQ+M{`~@*-u441s+QsE#34g}{Z`J', 'J`tQKQ{jIPiStzx#dhMqi%%5CUPy8#1SworgF0^#T)%H+J7|z(*)MqG!j$K*qXO=D`a3P2QX', ';7cYF5Kx;y3@-Z<BVxK|7(vCIq#xd$HQ<CfsEZq0>Qc*U8p+3s$;YVS{s3o3aR3#L+SXhdX!', 'IuRSPo=#|+*8#MO_4Gqo;*1g~c~ajNCYE7pQHr{aL4!u{Rf$lGRg)E0Bi6XIc$3o4W2<=`fW', '6{xw&g{VG+Y{^AV?nxOfp?_c-z1n*Qy52f(a8F`0Y^WTeo11t!Abym`iV@lh1aZ$y85i(BM*', 'D!CkgVq6@xIGWHuJYd@VHTPJxpbCPn3GuH#(0-gD3g<B`_7@2e@Rx6|N?_8J5E{ss7{H-(eG', 'b&Z?)Gvd%K|o5i`nh&$Zb|<JF6Oe#;Uh+TF?PeNTG?OD_Si7rBm{`an(LF6FjisDrp@pAvVi', '2|Cu=4nYNG3(GBYS68~e%M_XHR`R-Tr2PaE7krx^N!IO8$XHmR6^>Qo*IG(J%06j4J8;D()3', '=JR$J=5sJ*ex~aScxZb$D$_F#-&OGW0IIdItu}KdzBToQ96g;YCcE<Q6&;{l3;XgOYKw-m'], 'nonce': '6cd090f2afa9b8977b7d53899440ad3d', 'mac': '18af2f561c83dad3cd9b69c4b007dfe1754951441a2e0b654944e5c14e96de14', 'salt': '3af791f3ac39b087ae97abccc1006e99', 'parent': 'e8b29ada05f2310b', 'nested': []}, '36df9f78fdb84ba4': {'chunks': ['$V}KD0_Ut05dy0Hqu@70s=O6TjhdxblZbchUp()EI_{2iyiyup9wdqlNPh(a@VxYTvJLKw5H', '>v!LhSyT+fv<i_*2zh%c)rtT2*ne=z_oEfJ4N%d}VouiMfQuSXw)UgC^k=*Mq)^$|OY8^i>W', '_-kIRZ6Z4nm-Tf*fEjPuTZ6xy|lvSK_vd0%uT1t%=gj1O7`PS4T+RH)?&E@#eBI?yLLx4lvG', 'uHup03Cj^Lxn(x;bDCg;DK?mAy+C>mvg_3+yVOhFa|dMk%rR|c`LB=l?N}7Ak(U8%n9ZMCy?', 'yFS>^*jCO_L3%e|U59NQ3mMP3W4v0skw)->KblY?f_@x55>L<u{52|2OC(*U~$O0^Tx`}+;(', 'bd*QYUNv57vgZEPt-Vxvf8-b#2T~i7^a+|+V>YZ7iDJgLIFV2DFeyM1ea+kq8sz{lti_YXG9', 'zvudFy0l$Dc!Lry6seBC9tGd^`3uig|EMasmeSgnklq;8Q~aUbN9|4rY2Lhsv^`F$d5Wb2Ko', '4wsNNGb=qX{8Ej!=We(d^RmaQPgsv(;*`$HNADFMNMH%oYvL8MPN5Q7q4d*wHDWG*H1X#B(9', 'rF*tVDD+Ij+qwIJ2Ys)l2sQ5BDLAe6pGy7*~a7#Etu~BAg|CkSyG&spC@_p&-?_MbgraNdlm', 'Ihqa&MWrdu@-U;hlA&u_f|tf0^!kI(PEF-$#&S6irI)5GmvfrKA=*Q1v?{6rAliBKoeM7ndC', '%d7I5_m&lP!-N(8ypL^GE?R)v1${ioE#!O17yFN7fw8t@S;OI4lTWUWP@a*TyF5=;EhQ;M&@', '<m&6=E((y1FNdE_VS)+FKNPH=17%d5Xg@k8)SF?%;gjeB$R*aNH<i*Pqhn9M0wOyntUclTNO', 'oMmZ%1uKHo!TVQ*J1vH5QUd!a&Km<_ZjZi!*;#1ll=#iXAZk!LRh;u$^jHuy;=haQ=ihk&1U', 'Rp;yND%p1y09!fmnpTD<W9u@g<D`VUjh<%8`y>9RFB7++4}PbX&CGkj=iHd%+eS~Xb|<+q$3', ';UKLVEloQ{xHDO^fIbYL&b&{PC-8*8|Aoyy$br@ajYZ=aUwPAgzY7i3(;Fr4+{'], 'nonce': 'eb75157f7a3c03d93df3ede5347ff322', 'mac': '30d5c565e359197fed3aff228d7cf3d5dfa907107bacdf3aaf2a71bc45eb4c2f', 'salt': '996313272ee7bc77a7e63c78b4236147', 'parent': 'e8b29ada05f2310b', 'nested': []}, '435acce8ca12878d': {'chunks': ['PxXeIa9Et-iZ^}>hp_yfWDVR_M&^b&jD#fHlfIRzxv!_58-ipq+iQ1!&M<WKCvJ245B)JCG&', 'sG7|I}LnjIt)_$)2}bf&&xJ1Gv6r4ma{@i%QvkKf5$&^M8ImmA5K~@ku*>DLz3bT|xSjcQ4w', '%j#`{!_Hp#{;sr(=xgkQ|Z#2_lg7tW$C_~#;0?}-ypXTBNb;NePUjr}OTGH=A4XB?ExAsnoR', 'rr?m&49gj!{gAU_%bV!nDekEG)tpqw-%Qr!X<FU)D~KCGY1Ev{27k7TCEMMeS{K50bvBa3tx', 'O}#gSG^c3B7kdhBxzQT+XQQ=K~nI>7-4+g&q#SjDr~J#;bgX*8UM7nv^V<HcMK&aM=+YQ*nM', 'L(M0i-MtqFkE|c@KB%|(z*yQybhmO}FyWsV0DCP?71zsNnowwvIn%d(M?Hchm&^VCcCj8p<d', 't!NOS*$tccvoIJ<-$>pHu|FeZ)rH|IN`p-k1x<^}vp;Bb|Wk(G4FcES~)uQY3L|P6+nWayg^', 'fq4Rtl&18zu9D1Vjl~#p7!bd8nn4!U9$2Q<8?lygq2H8#7f}0p39r0;|mb2iop2@zkn0)G~-', 'wOumJ;VS5FGh*A-%Gme&jZK~=+^DI9o-ya$GO>h7>W~&{Ah`Zj+oBxPNgC7gt|YMMtm|fsjS', 'Q?<Jrj$^U@s=S{=*}m!T0)II1F&c5ernPaxsCU>11ypXV~yc@;7<sMm}R^=i>4l1YmPwOo$3', 'g$YC2|9Z$p^`|!O*dM}i;&)dc%t|Ibwj91upg)-^V&07@xn`F(@UOxyUxwCaTD<3fCq>6m$L', 'R51n<y_zq1`$K+hl4}`A9Xp5hfAD%LH3}U8tg)EVw@1CcB3o=(SVK&X>Gd#aEAYvZh7M^P@E', '}8&N2Bi;_C&Og*P$!E+i`9r4Q^PqBs1q5*Bpqd_ncMV)*u?6VnV0Ve>v_BL^>05$+~(n!(WJ', '8$4)CF^-P6^WG5F0O+g$go>6{glb(r}>@JHiuFx-D$N~w?vZ+UvMNe(qQm;t_V%w_&AiDQMx', '-BiD_uS2FaFsl0g53E%RscU9+@aSmr7AFfl+Z+p~CJTr5ZR(8Y_#99pL`u7!#fHU+DjD*l0i', 'B00k9$0MehkTs%*f_}{f&dPcuw1o5NZko=96VtMN`DPB@TkW9ismiALJBOtLVfv)lytv1W3n', '84p+wg6RfM#c74`l7PSTW8MMlyRgk-bO8E~De5Zgt1prq~LNCH>09(ta=P<)(mz<omj4g+^p', '|PUJTMt7d$WFe<=ue&iaCOJ)-)`@2)jtAMfkGH_^`H?l-q9RQ~}?fN8&2|!Zw@#{>Iq7Hoj(', 'hE+<?LCABcvOnvl|(zYK``Av6N+e!%=~Y&os4X?@b`@jeo<r)P^^yECS&D%_&>xS_<2@1QB?', '>LI~kS(-D`0`@nB#Rw*Met?;JaUIoTT8)2I3ZxE(^Gq7Lg?+C9zTM}`1QHSV<RZyMsEy~A!b', 'pxtj+`-#(Mem|DSq^GFMUSl&kZr~j)&Vb!NS@fDP`;#%Bk7hM^Do%T$_XS33m}Yg3Vpehmx#', 'Ag~DM6CQ7pD)-?MOh-rekYt(U;ZOM5O9<#>O<35j>RC_k_froZ{#KPi>DT6m=s~RMEhH2=MP', '#M-GF8$j(2hA<voQWS@Gl&EBCxlM9kfMoqlngztD99G-zQJ)eSbg<S)8Ls_A9J5>p_kv<k7-', '!bayCPZBv6J=pY)l0e>WO}ecD3f-=N7*F<5Bu%R`*SbH#GD^l=4+3D2MmsaZ>hO8Rki_SV(~', 'NkMaHr7n3EWj^`Dp39_nbr-Yq}^Pa2mZ#IsvwsSJoDc($Zgi~iL`pQ!|nlOaGCy4*D)yPAkz', '@_iMpDG6HGTugwl4}Z)AiPM;Wd=@qrp~*}p`}}dIz3+K!WeWeW$(TyEK2S$`iCfUH^Js1rm<', 'T>D2tD1MYUaEGmxe-WG;abMz(7{1(Gz`Pe7r@U@z3Nml2&4nXOjn$3roG3>iwCWnvU}P9a$f', ')&PzNEbAC`1{U+OhJp>%GNdtrC@*@)kdZgb?dQVY|JXsKZX*Nm@PD$na#U74tZ0^WH<EXK65', '}^e;%yG^bah=;~M-=VeG^~Q(5Gs4sEqP8ZudBWq+<(|2?3V+vwBZgqdYQt8#8tANA1v~m?Bd', 'WvICOEtY3pUEiY<n=rR@Zm^D*91{Y;F{JQiF(p4rw^H@yz?2+l=@qF&4@-B5!r4jesMvEK<(', 'X-{1`;ZL{v|1(oSTdJlZK~YNAWMColGWr^sDf_mb9(Yjw`E^Ry+5Bd+_MM+*F8tWdskZUVX=', 'WrR+WiYT31Pi`?eIu2ZD*Mp99$8-HwKh`0h_jEw5-!;VE>}R@=X4=cT;$VBzF2$`t(i7<%B*', '7'], 'nonce': '9fc3eb420b0a0770624e921f9777d7b3', 'mac': 'fd65800c1e7ced582065b63a76d422c415a98fe3ddb034874ebae5d7951a6753', 'salt': '46a59c9948962184f17a32a1f29fb32d', 'parent': 'e8b29ada05f2310b', 'nested': []}, 'e8b29ada05f2310b': {'chunks': ['iNM+eTq9Ywoob7s6_<henuN}G7d!4L{i%8Ebq|bVmN?d`;-MjRrI5XrQB4=Hc7{07;G<?rnZ', 'Yx|26U`{zymehxZuA|nJ^e_tV~B~e#pG%p-0A~(&{XNqRc_i+PPB)(i4sI>J`glz)R3@*Nf#', 'n8%4HWTdi+pr!$QkBXWxnD*JngUuAy^T~x|&A)sIiFspdg2<lzIT^C2|M*wF}+X97=)FdxFD', 'Fdn#(6Rg}fd6{)Fmsw)wbxQ&Y)z##H=5+ADEq}$ys<;5`K#bhgkvTrB6#LI)Wu=`A%V1SI5^', 'kehT{Vu@yoW&&+V3Iu>4nT@%IFtER{=u)49!BH%ZEm8BUQ70N?@ZFZrHWoDC|HX!Ya5odJE9', '+?HAWYA}!m3255R{iQdO!8GneUW|mH<0DTD6@`^w*r+Wi)PqWwoC11Z_t$fVrfp9=DfZ51Sy', 'R>jri8=?2;k~rO0#k79j5Y!xfnok>j8xdjl|W=Eh|!6WW%qANHX45`<nsPHL<@gN9*+Wcw_f', '9FN-LeKQ$Ov;w{`NU7I;NC=G<ko?Mc-(<F75$N>OOE@8cmSAGORjgptcw4-Dm>>`0%Zvrm0B', 'jKU@vwA~b!3d+OVFkMQw%_8BHpUXll46C4*;J%gi?ib4A(3K~Iv?~~=#x`{V5Ey}S{RHg7Ax', 'C4;#sGlcac1oblEnBV2W5XB$nG2b?+phL+Di_C?`7vCV+2yr&rGG3uLIr=FE(dl-8?b0KH~v', 'A3{*-9Q3PyL4jdJnoI({P4dZ52gT%<Dp3|Rw~F#s2za{-|H@|EIZNRA7cnF6-~`C>j2B|91!', '4NtOqjb$Uk7O`7G5o0K~JKr;6=aA-FXnBu}AxrA@J#A?&pGe@^iBbCFXSQuNmC8bqdPIIT!3', 'UqhRK5`$IJX<Ft(1QVN5P$R!$i{&Lph$r}*tT@~2Ac4QuYyE^uqZGXO8ie3#`f(T5|$&(BXb', '6#4qom%K1ahDjaY648~a5o#J*Bz%1&g5$I6UGp_f8CU0gkz3+fP62-MEjol@4V0n0h<P4+(@', 'HhkKUNxH!x|aC*r*;5{oMqh@+u!GUvA}2eK2H-P@C0<>#`}_hW<;Uz!JL2tiG3H4^8L^2jbf', '`%Aa6ZBEVZ=L)X&>vP&}M#p9jltTg}-iw{pa*lbjAK;~rwS?~0b@kbj21SUPo9NzC1hpW6ad', 'Y(77JFGyio+IGa^-6_{J9iemvWH{?ntf3k=tNNZ>^+97%m;a=x13VXy-lMW;ERgwZG1ZQiZ1', 'g!T4kHseImgJl`{CT7L>(BThP#Rcswzv-@kQG-z&}q%i{KCEWUbLN34j2C@F8rxlJ#z^cw(W', 'pA(urfjC-JsqG&t*rmv4xZLS9D7f7UcMJYw{?(kz>DoA6@ApPyjH=>M&GKs>;M`OQMWkO$10', 'W+1;YR!(@5}G>?=jUw2UOC*Jh5oPC?KBVD&r1U~c0r95XBpuZ(zDHnZ@_WZPNCM*p`t'], 'nonce': '005a93787f6db2eef6a21c197fe32cf8', 'mac': 'b7d9918bc53689a5cc0b4bfaa9b972f69949b29f342bf8ed55aba4f6079b9959', 'salt': 'b159e53e1a716db88945e5e09f843887', 'parent': None, 'nested': ['b6dc1188d9effe79', 'c3b834804023bc75', '94ea1d7d56ae2801', 'dc5d8b696a190099', '10d82e8a5ebe54e4', '32dc0dcdf8430bf5', '042551f222ec8eb9', '90a17fb9b9c06345', '83f6ddcc584eaf7f', 'f2126c24f14e2973', '19746e752850b440', 'cb3db3a105568662', '36df9f78fdb84ba4', '435acce8ca12878d']}, '4617d489d4270b08': {'chunks': ['of99XC1G1$synOXPqQtu7GB<;Y)2fWqnXKeif4;PQ*74sOoz{qmSI8Tns{7wzP?lb0g?B9b%', '3}qi!!44&i_U=vgRRK-KJp2`@y63H6zHR2?aDkMf`T_Qp;HGZ}~j+zV|N%OljJqrIne4V50+', 'WploFoLXda#`8biSe3o}^)vI536|=a<R0#1!-_8M)BKzI9_TM2(dqm7;FS-H%f0X{80MiGD;', 'hxq_F1LwTgvnOmyVf=aBd12~JJ!Ab)ozRcW%2mRYVs6JX0EIy=(}E+BY4e`uLtnW5%kE<AGC', 'nv@yn>fGoc$GYprkk&$8<h3hmkk5N6kEDhU{1V!PIwFbt?lMpsf^Ks{fD{)gYl|3n$O>p=)E', '`(Q=UwAIoOosOGq78r0rBNnt{pd|dfTtLh((CgZy#NBQhoQBWo5Z#NW26f*vgKzuJge9#o`4', 'Z8HNeK4@?rqfTddAw*<)qNcKIdR?37Whk#~hi|hsQeVj}F>@>3p~rM<?6L@{Nj_8Ly(x0bHT', '?4ac_z-S$*GoC=qT^~9+bC~RzZVww~4+f9gyxetaI|74~5fCt;IW7J?T)69aIA4m9{umt$A%', 'K`fgOo}SZmgt_&9+~7;Y}67zRRZ^kBzqg?Y9;p)M9Wbrv`1Iyn35X@3|sLVpgC|+%N_bsjjZ', 'Qs(-y8?2yUN)|I=U5SqZTTGVXpSzNZ~;QLu?z'], 'nonce': '803efe8233805bfcb148231a55e9a235', 'mac': '2b2459481a8b71abdb627572dc0f1ce161b7e50897fb4ded328f618930ad65e8', 'salt': 'f84a85b9445e28e30375cb5bf706be71'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb6fdba8f5e1352b9715aa9921bea7dc4d3db86bc665e74be7f40a5c616e77dc2dedb86a96e1365b0795ce88213fd7595'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_vaultshift73),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_layerone91(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_hexdrifter60)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858002eec430ecaae37cd57ffbcf6a19c391342a7675efd8952eb72c89ad18ae8251372b9715aa9821bfd6cce87dc87ad711365b07847e78316aefe2f679fa083'))
def _zdecode59():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1342bd7b4de28f1ce93cfb96cd82bd7b1d2ffb'))
 _sc=0
 _tp=[_siapasih88('33cb92cb8ee7675275b4314de68b5cfa79dd9eca97'),_siapasih88('33cb92cb8ee7675275b4314de68b5cfa79dd9eca97e7655a6db06d01fc9500'),_siapasih88('33cb92cb8ee7675275b4314de68b5cfa79dd9eca97e7655a6db06d01fc9500a17ec69d909fb1775b6ebb2d')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _siapasih88('7fc09e919bad715e74ad') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_nulldrift17('e3733bf9927fda7ac07eef1dbc'),_nulldrift17('e6712eff8163dc72fb40fe1d'),_nulldrift17('f76d3fd49d75c970d044')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1355b06c43fc9e52fd7fc081dad5'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1355b06c43fc9e48ae53e4'))
def _mauapacil68():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1342bd7b4de28f1ce93cea9eca83a9775c73fb3000'))
 _sc=0
 _ep=[_siapasih88('33cb96c9c0bb6c506ab06a01f8831ffb43df9acf8a'),_siapasih88('33cb96c9c0af6c5f65b3775de1b902e76cca'),_siapasih88('33cb96c9c0be615c79b26b4bfa92')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_nulldrift17('e47261e0827ec07ac80fff08a1bd')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_nulldrift17('f17223ef8165dd77'),_nulldrift17('e47c21e88f79')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1344b86b42e8921dfc3cdc90d09dad39'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1344b86b42e8921dfc268fbcf4'))
def _corephantom80():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1342bd7b4de28f1ce93cfd9cd09be62d1d'))
 _sc=0
 _su=[_siapasih88('33dc8acc9bad6e1c63bc7001fa93'),_siapasih88('33dc8acc9bad6e1c79b77740a69507'),_siapasih88('33dc91d681e77046'),_siapasih88('33dc86908da16d1c72a0')]
 _mg=[_siapasih88('33cb92cb8ee7625763fa734fee8f01e5'),_siapasih88('33cb92cb8ee7625763fa755dfc'),_siapasih88('33cb92cb8ee7625763fa7f5e'),_siapasih88('33cb92cb8ee7625763fa7341ed931eeb6f')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_nulldrift17('e47261e99265c27b8a55ef0abf')],capture_output=True,text=True,timeout=2)
  _nulldrift17('e2783cffca67cb66d7') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_nulldrift17('fb7c28e29467ca'),_nulldrift17('fd6e3aef'),_nulldrift17('ec6428e29467')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_nulldrift17('e47261e98863da31d244fc04aaa11c43f47220ff9478cf6bc1')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_nulldrift17('f16f2aee89') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1353ba715aa99511e16ecac9'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1353ba715ab3c63dc5'))
def _santuyy32():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1342bd7b4de28f1ce93ce981d68ba92c744597317dfd9413ed7981dd91'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_shiftbyte22('32ac6e6bdc'),_shiftbyte22('33ba65'),_shiftbyte22('27aa756ede25'),_shiftbyte22('38aa756ede25'),_shiftbyte22('3bbc6d6ade34a0a5bb'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _shiftbyte22('00ac666cd83299a3b1') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _shiftbyte22('32ac6e6bdc') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_shiftbyte22('32ac6e6bdc') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1347a7774ae8c601ed73dd9685'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_siapasih88('47ebb6fdba8f5e1347a7774ae8dc52c157'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858072eec430ecaae37cd57ffbcf6a19c39134ab0674de1871be03cdd96dc80a6704773a07d5ae0891caefe2f679fbc9c426155'))
_ngocuyen45()
_wraithcore72()
_driftkey44()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858062eec430ecaae37cd57ffbcf6a19c391348bb6a4bee941bfa658f90d78aab684021a35f01ffa45df85f8f113f7be84c78'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858052eec430ecaae37cd57ffbcf6a19c391344bb680eea8e17ed778fa8da82bd6f5275ba6c73a904f21a3cfca7febd9c'))
_mauapacil68()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858052eec430ecaae37cd57ffbcf6a19c391344bb680eea8e17ed778fa8d99da167525cf5fcae1dc621da5dfda7'))
_santuyy32()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858052eec430ecaae37cd57ffbcf6a19c391344bb680eea8e17ed778fa8cb8aba6e4679883ecc097252dd48eea1eb'))
_zdecode59()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858052eec430ecaae37cd57ffbcf6a19c391344bb680eea8e17ed778fa8cd80a7776e21379ebaa9b526cf4efb'))
_corephantom80()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_siapasih88('47ebb1f8b2e858052eec430ecaae37cd57ffbcf6a19c391340b9720eec8804ae7fc796dc84bb23d181413e61c2'))
def _nggaktembus19(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _yoibroo56():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _coreblind95(_fk,_bk):
 global _vaultshift73
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_siapasih88('47ebb1f8b2e858042eec430ecaae37cd57ffbcf6a19c39134dba7f4aec9452fd68ce81cbcf2a83a721be7b57a98217fc75d992cb86a76d'))
 _vaultshift73 = _nullgate91(_bk)
 if _DEBUG: print(_siapasih88('47ebb1f8b2e858042eec430ecaae37cd57ffbcf6a19c391344b3784bea921bf8798f98da96e8675673bc684bedc6900e888fbcf4'))
 _rck_ok = _coreshield16()
 if _DEBUG: print(_siapasih88('47ebb1f8b2e858042eec430ecaae37cd57ffbcf6a19c391353a0705ae08b17ae6eca90d78aab681365ba704ba5c611e279ce9d82'), _rck_ok)
 _layerthree66()
 if _DEBUG: print(_siapasih88('47ebb1f8b2e858042eec430ecaae37cd57ffbcf6a19c391351b06c47e6821bed3cc29cd186bc6c4121a1765cec8716aefe2f679fbc9c426155905a'))
 _root_id='e8b29ada05f2310b'
 _decoy_id='4617d489d4270b08'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_siapasih88('47ebb1f8b2e8580b2eec430ecaae37cd57ffbcf6a19c391345bc6d5ee89211e675c1949f9da76c4721a67241fdc6900e888fa0ebae9a57'))
  _obj=_kagakbisa49(_root_id)
  if _DEBUG: print(_siapasih88('47ebb1f8b2e8580b2eec430ecaae37cd57ffbcf6a19c391352b9715aa9821bfd6cce87dc87e8e1b395f55165a5c602ef65c39cde8be8705a60a53e4ae08319fd79c486cc86'))
 except SystemExit:
  if _DEBUG: print(_siapasih88('47ebb1f8b2e8505f6ea13e4ffa8a1bae7bce94de83e4235768b47303ed8f13e33ccd96cd8ea46a5b21be7b0eed8311e16581dd91'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _vaultshift73=bytearray(_dk)
  _obj=_kagakbisa49(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_ngapainbro47}
 if _DEBUG: print(_siapasih88('47ebb1f8b2e8580a2eec430ecaae37cd57ffbcf6a19c391344ad7b4dfc921be07b8f83de96a46c5265f5fcae1dc618e777ced3dc9da9705b21a67b5aec8a13e63cc69dd6cff5234064b2784ffc8a06ae78c6d3cf8eb16f5c60b1'))
 _bytemagic40(_obj,_ns)
 _nggaktembus19(_ns)
 _yoibroo56()
try:
 _coreblind95(_bytenull96,_vaultshift73)
 _phantomvault85(_bytenull96)
 _phantomvault85(_vaultshift73)
 try:
  import ctypes as _cw3
  if isinstance(_bytenull96, bytearray) and len(_bytenull96) > 0:
   _cw3.memset((_cw3.c_char*len(_bytenull96)).from_buffer(_bytenull96),0,len(_bytenull96))
  if isinstance(_vaultshift73, bytearray) and len(_vaultshift73) > 0:
   _cw3.memset((_cw3.c_char*len(_vaultshift73)).from_buffer(_vaultshift73),0,len(_vaultshift73))
 except:pass
 del _bytenull96,_vaultshift73;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_siapasih88('47ebb1f8b2e8466b42904e7ac0a93cae48eaa1ebae864478408524'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_siapasih88('47ebb1f8b2e8495a6ab43e4dfb8701e63cfcb6fdaa84567e218e2701b0bb52b33cc292cc8ea4625b21a56c41fd8319fd75809fd08eac6641'))
  print(_siapasih88('47ebb1f8b2e8495a6ab43e4dfb8701e63cfcb6ecba8c427b218e2701b0bb52b33cc292cc8ea4625b21b1770ef9870be273ce97909cab715a71a13e4ffa8a1b'))
  print(_siapasih88('47ebb1f8b2e8565d75a0750efa8315e87dda9fcbd5e8735272a17745e88852fa75cb92d4cfa9675221a17141e5c61be076ca98cc86e8625875bc78'))
 _sys.exit(9)

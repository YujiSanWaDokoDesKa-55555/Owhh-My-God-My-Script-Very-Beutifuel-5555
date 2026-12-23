import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _layerthree41(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _bitreaper65(_h):return _layerthree41(_h,"rt",_pk_rt)
def _mauapacil45(_h):return _layerthree41(_h,"sec",_pk_sec)
def _cobaajadulu33(_h):return _layerthree41(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('f1954ce2f703744bc374efe3d019c5686a896452f6e64e373612d99c3caf28a4')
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
class _RateLimit:
 _hits={}
 @classmethod
 def check(cls,k,limit=5,window=60):
  import time;_n=time.time();_h=cls._hits.get(k,[])
  _h=[_t for _t in _h if _n-_t<window];_h.append(_n);cls._hits[k]=_h
  return len(_h)<=limit
_rl_ok=_RateLimit.check("auth") and _lic_ok
def _goodjobs50(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _santuyy98(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010a94860dc294f7e23fc141dc52c3151'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010a94860dc294f4421e7055afa04060a27cc7959f4004f6a2ef40151a8453f2a17cc675ce8190e792cfb4911a8091b0a39c16e5cfa194f692af4125cec0c01026e'), _sid)
  _sys.exit(4)
 _ks=bytearray(_goodjobs50(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _mimpikamu71():
 _o=bytearray()
 _o+=bytes.fromhex('ddbbb8fb9111f981')
 _o+=bytes.fromhex('d69915b699e36436')
 _o+=_b64.b85decode('e-iciKweW<')
 _o+=_b64.b64decode('//ttPnFQ5oU=')
 return bytes(_o)
_sigmalayer13=[bytes.fromhex(_s) for _s in ['51815d6f1c960cc30807b99602167931e4eb80fd416e5262c05c2a07e396ec46','2049919398e6dcdb3a5f291ba32c77a90692a243a17c597cf43da87e123e9bd1']]
_stg_lbl=['s0', 's1']
_hayolodecoder39=bytearray(_mimpikamu71())
_cryptonaut58=bytes(_hayolodecoder39)
for _ki,_ks in enumerate(_sigmalayer13):
 _cryptonaut58=_hm.new(_cryptonaut58,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_hayolodecoder39=bytearray(_cryptonaut58)
del _cryptonaut58
_pk_rt =_hm.new(bytes(_hayolodecoder39),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_hayolodecoder39),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_hayolodecoder39),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_hayolodecoder39),bytes(_hayolodecoder39),_hl.sha256).hexdigest()=='c81cd374eca89cec51d67c9b499171cdbc65ea810429495f64b08e98ead0ecc2'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010a94860dc294f662aea0355e9041c4b2289785cfd0d55'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_voidwalker24=bytearray(_hm.new(bytes(_hayolodecoder39),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_bitreaper65('3010a94860dc294f420dd5356ecb2c262406cc7c02b5444fefcf074079c12c35251bbf5e7cd85422420bd6'))
 print(_bitreaper65('3010a94860dc294f6b2ee60c49e00c1c0f38897815fa1f1b6429b382bd1c4d010e338a6b40f7004f6c24f20e1dfc080046209e6b56fe'))
 print("="*55)
 import platform as _plat
 print(_bitreaper65('3010a94860dc294f5d36e70852e657'), _sys.version.split()[0])
 print(_bitreaper65('3010a94860dc294f5d23f2145be71f1f51'), _plat.machine(), _plat.system())
 print(_bitreaper65('3010a94860dc294f4c3df00807'), _plat.architecture()[0])
 print("="*55)
 print(_bitreaper65('3010ae4d68bb2f5e2276ce407ec028312004a3437bcf4e4f4422e30f4ffc4d544b22897846f21b012d2cfb055ee34d90ebc0cc457e'))
_nggaktembus98=[]
def _rawpayload81():
 global _nggaktembus98
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6837f6031dfc14020e6e'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _nggaktembus98.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6837f60307'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _ngocuyen85():
 global _nggaktembus98
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_bitreaper65('3010a94860dc294f6a2ae7144fe90e1751'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_bitreaper65('3010a94860dc294f6a2ae7144fe90e174b11b44970cb20264201a9'), _e)
  _trace_ok = False
 _nggaktembus98.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6a2ae7144fe90e1751'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_bitreaper65('3010a94860dc294f6020f71551ed1e48'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_bitreaper65('3010a94860dc294f6020f71551ed1e522e0caf4f65cf3d204375'), _e)
  _mod_ok = False
 _nggaktembus98.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6020f71551ed1e48'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _nggaktembus98: print(_bitreaper65('3010a94860dc294f6421e7055afa04061274ad3015dd3526416fbb0454e9005f0f3d8d6715ff1d1d6824f20d14'))
def _nulldrift35():
 global _nggaktembus98
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_bitreaper65('3010a94860dc294f7f2ae21558fb190151'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_bitreaper65('3010a94860dc294f7f2ae21558fb19014b11b44970cb20264201a9'), _e)
  _req_ok = False
 _nggaktembus98.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_bitreaper65('3010a94860dc294f6520fc0b1dfc08000f31986f5ee81d4f7d2ef70107'), _label)
  if _DEBUG and _http_ok: print(_bitreaper65('3010a94860dc294f783dff0c54ea421a1f209c2456f71d0a633ba94072c3'))
 except Exception as _e:
  if _DEBUG: print(_bitreaper65('3010a94860dc294f783dff0c54ea421a1f209c2456f71d0a633bb32565cb28223f1da3440f'), _e)
  _http_ok = False
 _nggaktembus98.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _nggaktembus98 or "MODOK" not in _nggaktembus98): print(_bitreaper65('3010a94860dc294f6421e7055afa04061274ae3015dd3526416fbb0454e9005f0f3d8d6715ff1d1d6824f20d14'))
_cipherwall98=_hl.sha256(__import__("json").dumps([[str(x) for x in _rawpayload81.__code__.co_consts],list(_rawpayload81.__code__.co_names),list(_rawpayload81.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_coreshield99=_hl.sha256(__import__("json").dumps([[str(x) for x in _ngocuyen85.__code__.co_consts],list(_ngocuyen85.__code__.co_names),list(_ngocuyen85.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_siapasih80=_hl.sha256(__import__("json").dumps([[str(x) for x in _nulldrift35.__code__.co_consts],list(_nulldrift35.__code__.co_names),list(_nulldrift35.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f5d2276ce407ec028312004a3437bcf4e4f5e3be10953ef4d02043b802a13bb1d01792af41254fc1452083c89695ee8540b6829fa0e58ec4d90ebc0cc457e'))
def _layerone88(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _nggaktembus98.append(_cipherwall98)
  _nggaktembus98.append(_coreshield99)
  _nggaktembus98.append(_siapasih80)
 except Exception:
  _nggaktembus98.append("SELFHASH_ERR")
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6e27f60356e103154b3d827e50fc06067936b3074fe91d1a457ac2'))
 _fps = bytes.fromhex('4895acc980d2961b1fc731a4857ca451')
 _fpb = "|".join(_nggaktembus98).encode()
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6b26fd0758fa1d00023a982a1def111d602ee01556a81e170732c16254e81c4637'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|47dca2a1df88e8a4f46963ea8a2615d498652d9eef18e76c6166aa41b14df3d4|78838da891266a57e0714f76e465b8473a903896e95fd46d3e0a0fae3fc4637a|c1b9a00bc4fec396ad234502a254215a00c2a55c0c8026e9246586f7ee78a578': print(_bitreaper65('3010a94860dc294f6b26fd0758fa1d00023a982a78d227224c1bd0281da553520e328a6f56ef1d19686ff80544a80c190a3acc7954f71507216ff7055ee714520a3f8d6415ff1d1f6c24f209'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_bitreaper65('3010a94860dc294f6829f5055efc04040e74876f4cbb100a7f26e50559a8451f1e3a8b615cf5540d6821f21211a80007053387635bbb0006692ef849'))
 return bytearray(_ebk)
def _xencode19(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4837f60348fc041c0c749c6b4cf71b0e6961bd4e'))
 try:
  if _DEBUG:
   print(_bitreaper65('3010a94860dc294f5220f10a1dfc14020e6e'), type(_obj))
   print(_bitreaper65('3010a94860dc294f5220f10a1dec040051'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_bitreaper65('3010a94860dc294f5220f10a13d7321107359f796ac44e'), _obj.__class__)
   _ccn=_mauapacil45('fae4f55dc848b3fe51')
   if hasattr(_obj, _ccn):
    print(_bitreaper65('3010a94860dc294f6e20cc0352e61e06186e'), getattr(_obj,_ccn))
    print(_bitreaper65('3010a94860dc294f6e20cc0e5ce5080151'), _obj.co_names)
    print(_bitreaper65('3010a94860dc294f6e20cc0654e4081c0a398930'), _obj.co_filename)
    print(_bitreaper65('3010a94860dc294f6e20cc0e5ce50848'), _obj.co_name)
    print(_bitreaper65('3010a94860dc294f6e20cc0352ec085203319430'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_bitreaper65('3010a94860dc294f6837f60307a82239'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_bitreaper65('3010a94860dc294f7e3bf70f48fc4d1407219f6250ff'))
 except Exception as _e:
  if _DEBUG: print(_bitreaper65('3010a94860dc294f6837f6031dcd35312e04b8437ad54e'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _coreshift15():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_bitreaper65('2c11b85e67da372a37'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_bitreaper65('2c11b85e67da372a37'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper65('2c11b85e67da372a2d0acb2378d8393b241ad6'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _mauapacil45('cdf9cb5dc25490e346') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_bitreaper65('3f06ad4970c924264975'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_bitreaper65('3f06ad4970c924264975'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper65('3f06ad4970c92426496fd6387ecd3d26221ba230'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_bitreaper65('2615bc590f'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_bitreaper65('2615bc590f'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper65('2615bc5915de2c2c481fc72972c657'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _mauapacil45('fff9c35ac6') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_bitreaper65('2d10d6'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_bitreaper65('2d10d6'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper65('2d10cc4f6dd8313f5906dc2e07'), _e))
 if _DEBUG:
  print("="*55)
  print(_bitreaper65('3010a94860dc294f4c01c72910cc28303e13cc5860d52026400ab33278db383e3f07d6'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _naonbang76():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_bitreaper65('3010a94860dc29344000dd2969c73f2f4b33897e41e9150c686fd52174c441521f319e675cf5151b6421f4'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _mauapacil45('cdf9cb5dc25490e346') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_bitreaper65('3010a94860dc29344000dd2969c73f2f4b009e6b56fe063f642bb3267cc1215e4b20897858f21a0e7926fd07'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_bitreaper65('3010a94860dc29344000dd2969c73f2f4b39836e40f7114f4b0eda2c11a819171939856454ef1d016a'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_bitreaper65('3010a94860dc29344000dd2969c73f2f4b31946f56bb1c006224b3267cc1215e4b20897858f21a0e7926fd07'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_bitreaper65('3010a94860dc29344000dd2969c73f2f4b2085695ebb3b24'))
  except SystemExit: raise
  except Exception: pass
def _protectedbro94(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_bitreaper65('3010a94860dc29345a0ec72375cc2235367481655bf200007f6fe7084fed0c164b398d7e5cb7541b683dfe0953e9191b0533'))
   _os._exit(7)
def _deepvault92():
 import threading as _th
 _t1=_th.Thread(target=_naonbang76,daemon=True); _t1.start()
 _t2=_th.Thread(target=_protectedbro94,args=(_t1,),daemon=True); _t2.start()
def _byteflux62(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _nullweave61(_url):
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
def _layertwo21(_d,_p):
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
   _v,_p=_layertwo21(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_layertwo21(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_shiftbyte97(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _coreblind98(_sid),_p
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
def _shiftbyte97(_d,_p):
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
  _v,_p=_layertwo21(_d,_p);_co_list.append(_v)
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
def _coreblind98(_sid):
 _sl_db={'a53b5a4b7dd98aa5': {'chunks': ['ub43VlNUMa6xVyUcJ#3kVR?32*v!}BITyy>foPWn6Xjd!A<Z+$<X{5fQ<j0<Hl`a?^+YX+tN', '-KV9~Ip^5ULEAs<Z^w;UQk_svd|hXkuU%95Z)kT>_s;#eHUjx3Sk1C-8C~u-DFNlG9}p@eR$', '|*-q1liyO*#BSJ!q%<45L1JgrTRfAF{bTvszTvmsbIFLNFwm+uy)B6rX5?n?wo(4s(Q;CM?(', '^q7MdypLa7g1Pk;rqcCtLOoaY3n3%A>-+F$k_D`gosOdHbTAVx>hzy67}Y-%J!d4RGGMt0ph', 'R!gW%w72I_b(rZ^Xpi8{eM-t9s`LL$gUJ}+&|?r;qNP9*<T;eedtGjs7b$b5LK%nauj(xNJW', '9F8$xB<*d#h{^&KYXNa_g{+0|Yh>0R&B-h>tcwr)N{Kg<iTGsxl3EU1ayGp30-j=oN8RJ5Y5', 'VBGQ$DGl>_p%!J0%s<sb7`MY@v~MHG1v@tyJaaJ)#miJlCPd1&w%OQ33&`&HF9jEPfjpCh!?', '639Lo39`A5VlP}f4lOb%mo2K!b5SHT)-PDB1`+M`|>H_8yka+67Xyq<$gmsJ~EFCP38UTB})', 'KjYDcYQ$y4TOBjyYL@|C15?%FfYO%n&`a(SuEhHqgWaZDtd%z)nDqsn&J}IMGeON'], 'nonce': '89285dae7c9cc1b2a7c77f46a6805789', 'mac': '705e300dd8c085700caedaae78427a554f972ebbea6f61ebf4ab5369ecdf6ead', 'salt': 'e93f52d0a7a7248e87805a1c99bd33b3', 'parent': '624b8436978b3808', 'nested': []}, '14f8e94efe0a5498': {'chunks': ['{vqkBF@+lt_n@(iH1*wEQTaqgJ>_4YeQ6@wfI*6|M+Pw2>b>C9@Kbhfri5^*!-K!?A!F=9J^', 'rJ=%?2iw@0uav4Id}#8<9VJD<>plT4cFs$y9Ged)mXTzyx$XAd}TRU(*E^m;$GaW_njt)*AU', 'iM@cuGTQi|L|0w9m`XhF7%(&CThB4I0RuOGfiaNEh`z?0@^5UXmH0|U;<|frCb$=h0r5cxuI', 'N-1~NA5Hoj8vy`+YiR?k;kkhd$xIF&b#7(@@JQX-KmKgGI?(fgffE13`Gg_L6N>80cs&pJVL', 'T?Uu*2;#&HQWo)&3QXVRwKiz+NV7Ib+vp$MDAGKK8v2XFBDBrz+6=I+`N&F34Oq;9>u$W5-c', 'h>XpUov1(!_2tD_pqnLK5+?b3@e|Mu&IDdxA~!KzsM$%|K~%eV(t&Xxs_7xj#}`uFRwgkGg`', 'K$n(JxGs309gCgD56x>a-mTQQNm6^T^r|sB2^k7Ytm$4ZQeIhegH6t|Ls=+m6QccvI?7APwJ', 'bj{tC$yhR_gsMRz&vr?tWTP_ybp1^jbepn-k5iB@U?JmOkm>228fi*|2UfH#SSi&-G;I-)j`', 'wB$6kKGA@tYloNvL0tz)}jy{R0V|cOX{cAi{G~49b=Y(K`2z)+Um66Gyr^IyzpcBk9G2XBkR', '1Dm22f$9oIt<&Cm{SjgLXSus%;RO*P-6wU_a7m>W(??E0JVi9OKMsElo+(0$ij{bin%;#tF4', 'V^yFrRLx75w_e?Weyj>UweNb-IYk=WZ(;I6;6&jVWzLbz*>(5HW<Og$db&BQZRRipcSzRrys', 'sRSQKn_t!}AH{wc_-Zf)cAp_zr*(eT<M!A*!Vy({ZHabY1x(_Gla*qUL1SbhA=m10Eq<lDou', '-HS0g0Lxb)^CkiSc3q05od21(^uM8b8MM1Ke<%K~wm7cz3c2}~}+*B{r+d!YL<V!pnT|@hSl', 'SU9E%Cc!c+*0GYrHyoQm1$RE=hg2DF$$@lBC%a_6QhTu$|<SY`cvLyL77Z`L=3I&0fPD~Be6', '0N67S>lbp{O2b&lWGof@GRX|)I*Wv}#6#Y0CSf_>=o07AKzU(jL7j7ILNbtHHVtRt{cj;OUC', 'C8l`9)g4J@vBuNh1(NsHbfO9h0|CK!vH-H&HvVJ>dq%gkkgk-T$^c*${X><B<C-&*UB+4ci+', 'o=T-E{C|JRaWnw)O(Pcr#fYQI}eHZOH;R2AqD|s;uOocVPGXm-X+<K1ZsWQOPGsS)k;Zmrb`', 'vYl_}bfxT3JY28hzRy|915Zo{*?{TLaGc!kCj7&Nr%a(BksnVd+0pBF60Z<TUfba~lS}4x>b', '#d)&jy?TFkdy|ZyaDO1pbgw^H*#C|%0{y+9j_ri_(Y@kzRoazcInEj!3JQDCcBZN_&4IQc+N', '`DFwYdzX8SJ>ycJ%8g-bZb)Dzw6kg5XG>d^b+pqZVdQMO~~jDw{4RNGL+WGm=Qr6@n!qDpTT', 'Fj0C6j`7r=ZBi^Ne+9Cg)tOEF|C1f9b3<|ariB#Bf%-!nXm92jb+gQ}aCA$C;;bI4T#7y8mM', 'TnTq-AqEv>C-iWr3)NUIAf!q#xyO^2mO*-L#qlcVFIwNb4a5wTl+GSnU<5zQRpR8USpP3@WT', 'x_(kgthZojJCmBD^s*SkZri5(AD2e5OPFX(mVQ<FuCgg%Kzcxr|0JvaM5U7*)y1<m82gl6};', '#u#{{1nNa@zgt~y7Q%sOyepe;kBVs?5a`1;gIphts|-pJ-tVK+YR_oT4<zrAj0xAS{xQ5DTN', 'zA;mN)aFH()_OcT$qfY<u?AQy-yj}1F)h*G3jAC@-nDeFZyjWnx|7!dmW<@qk2HNsjSe*CDr', 'Qnh1eWwn;N!;`Os`63#J_GX#dsx2F~iA$M-'], 'nonce': 'ac284de8fde0d29dc335f0f1ddb2820f', 'mac': '7c0d2f4eabe9c09994e032eaff56357872bb4a4e323ef9fb2ee00e98c0ac505e', 'salt': '3eb9139eea15ddde4c2c80c5ac796c78', 'parent': '624b8436978b3808', 'nested': []}, 'f65a169c2c129082': {'chunks': ['z!|~@-<2QlKtf>GUTPqL2EeiBAHkVP$X0n013lU)q!m-|5gVHJO?}60V+@U5S`D-wSKj}8ig', '4Qp7y;y}<cE4H{^Eh~8iJdiR9dSR-HVG_YtS@6J6$2?jMH{MF>(ES<>lOsvbafAM+^vyV1cB', 'Fa3kzr+d~gw=E)k-@4fr@7=Jgnhq$ACtO(T{0spz_d%aaGi!UZQyva|U<hE*sTMBBHzZc`Nu', 'Aw43oV&Z(fIV5~;|+(2pp{p$uN|%Tg5iSELPaGaHMNxM|1mE4oL8EJ3CE^>Qb-0T{^weT(Q<', 'xqq9zm$0|WHQvsiU8hR1~HoV0GmvQnA_kP8I2dwALajT$ly&ww>LeE|ULl$`=)?ZhjOO^13d', '(WP65LlKM>rl@~}FPmj;+LBR;W`qm144x#ekX6b>3}T*&I#%()HH=N?OKv6np?!YR)5n7~lc', 'digNQ#Y2Z()nm$(hxSYFfZOtmD9bbisOCirGMI0Y9kc;n;g#QSumVuKW~I09{-3JlaGQbZyn', 'Kdkhl9Wg(apRM4fdi9k-SL>{cZmB6#LD`Qtuf)Gu^V9#ZP^!iiA(rXbc<kDt|Aj@TfRLrM6f', 'Aik_kBaK=O28HqHf`4SWP2of$QyeR*e3Ul3+Q?C$kfRBd!o_lV+s9Jj1llJpG;ccKP1&6g6Y', 'RJV8@$^hV6y;%}0<BUi2IadDt`Y4lm~VP%K!diol<ErtoY*(85*G+gM85Pj#LI;cL}BeP-#0', 'TZo?v<7KmR+NbG26@31oq-G!d_7-S3PaN)#BoF5#?U20UTyuD#1`>r=@}knY!S&NE4w~fhGX', 'e%?NTVP#(L$aTzB<x|?!QCXzE$vnucEw@GJ_w~nYtG$G_WN?c~2f=rjkX-<y<be^;-YHtXoM', 'oMZebo)||NO3~2_QB+hH}ia^Z?^}@B`-lY_<b@$;;g%habY+xH9i@vOpi-SlbDJSyB)J{_7{', 'E}jsvaOcmmjdmZE_S}h4}i*tY?UNXJYxUS+c89>oy(GBCKv{u`%$o=w2$WqirjN-m_2#ym~*', 'sV_R7O@qluy67U1zxcV5h1KbH&`k187yqi<)aV3HO+*a94+>g(PjD@<mm0QKP0-s8HB<Z5|2', 'k+{o@(}bH7CoAJyi|1epDpquD'], 'nonce': 'a942f55475c1b3aeb9070838c9c7a172', 'mac': 'c89b4642952383cdd048cf049a44e11133b4356425d955195500d2aa7f2980fb', 'salt': 'da070b0911dd53acbd440ab61702c331', 'parent': '624b8436978b3808', 'nested': []}, '71b469454ae74c90': {'chunks': ['4!|6aTHwBIGtGhgjAAW6^+4g=prSSLRI^j*LEti!(Z@3^H(G1~<yO#AWH4L>b?fmX-N}w<sH', 'VY<rfbSnwwNHC+@UEautQ{$O<D<0k^}c%1PC!qtZn}L$OM|_oHM-!Fl@>dj8%|VAPnw!Ny?F', 'atNL(KK*hPnPlD)Zkp)sEB>1Wyq4%ysi#Ak=7kDB|1Cy~6K<k#1z;ZA_7esnU_t_OOz+*chR', 'i2Y}0R$1gI;%i46|?4mz7@iN#L9Wq-RCFeVeUXn{W9ehm)JO#!E`a66#mQ!+(jha%4=j{0$(', '5ec?H!J1KUb+;sxAfp>TA!+V;0uN8zwg-#;p%GF;cYAEP~j_=z5`9D_&qOqk@$9VUaMR{D2i', 'xJQ<xdx!@*B}14K)*sSW;8lyP>)*mSAD)^QHl{|RUTrdT9Wp|V;8z~q#ok2^$1V5Z{cI+RgS', '56Ti)$K)<+!FD4Scd}^QV<`QM9O-%F~583Xd`(>ndOKtyz0i<5#<0uB>~>;bE(3M5k?2hiOZ', 'Z%oiDvYuHUzQ}^5pBzI3L4O_iBN>KCsF4=7z64qdy4px@`qK;;u=;#kl$Oz5G!PR>6&_pnvZ', 'l(XrDV%OU#`@|*0H!hUfv-M{`06(a0>f3r5fhZ^19{Y<ZvBi8R%+9bE|)vm@hf>+#YSK1c^u', '<t'], 'nonce': 'd0d8a80c527afc7b25784fd80f9979bb', 'mac': 'c3dcd9cbf64d722b92daf733b7e0a735ae3d9e6f5ec4d47ff01b5c23c9600e3c', 'salt': 'c58b2fa1dd28ee19c71a0fe0cc16687a', 'parent': '624b8436978b3808', 'nested': []}, 'df178c39bd9a3144': {'chunks': ['o2nfSj8NKUD<s_RCuXYQ!!Nsjg3-$G;&Od?fG<YKy%k?nsYTL{wUw-rRynP5-i#N@+O}U*l(', 'QxJ->kKI#q-2e3m=Y_^y@|5DW^c0fUDqEkOwF<S63d@`pL>;%paF-j;5oT#R65bDBM~)k`~%', 'YX2)8^43;|BXX*~1U!!}3gn8rAz3cp0Ws|)1=n!mbPS5On5@NOQ-bR8Ao0a+W!Xz<{Dl?E)y', '0`*CB}~EYPNi4j)jN}UpU+tQ?$~{yr$7(FBKv^r&EN-0yY>Zbw95S5ua86=E2uOFRZEGZ88$', 'DOYB7yTOdIAd2uMAJVXre((fw$+qK5idNO;mDffxQG#@hyaO%Y=IH6S{xA{cz^krDVEAePed', 'M_#G09zqf*787K~t*@oZ{&=x9LPu4uD*kM`hQoB~?>5kXAOn6T6Nhr?I+%V^<8-Sm*o-t0Nr', 'xpw^~18noC|4U!v4naU1bYDcBpy<ipD`6h3n<CfYtVaO5qz{RsZ1j39aHb=`(HmJM!bmU@l1', '=20*KhH4opyW^1-)AqS>DWM@7QF<Ae6Y&^ogXkF8qwZ|7S<`I&2dJef5QD&1byBU4W8_oyPy', '{=wVd4uSr3u|+((YG_5Odb4`ukAvoq6Xo%MQ#@3iK6G##ik9rE(9*&B;Qo&@KtLr(v4}2yD$', '4$m6fp>%}I5Rn@|8n`MMmM-1!)j56CqVXT8aVEdGz9zY)|&$H)YxU*d14_B25EvxpNbH*%hX', 'tXmbgx>f;KVP;3B`+<f#-;ql5@+M>xh3snoST&g(Tj%pIG5|H@H<K~2e-g^%-CG~!pr6dyqW', 'o6&Gf;|$-wo#*f0qAHj*$rh=D8I`v3uE05lT@cs{xliJdXTbhd4L<Vr?c}Vp4zksozBWD|)1', 'nz~}@787z%@Vgbgz|EyMeKdgYPdp60SWT`^B|Ih(RXB12>q*cyNaATzjzhdYo<i5bx)h7n+z', 'AFPx$vju)uCX(c!cBTj!12^^dtVc=F%(+7^+XCQ6hOAGKdb|chb}x@=U3&4Pr&zNrV4bf#<{', 'zk{#C+R'], 'nonce': '49f2737a93aaa43b0a67da9c8e4e71e3', 'mac': '37724cc9c8fa0cb50f41239d99d46401cfbd33712c6ce6e8ce974b15e2905b56', 'salt': '865e8d2d527104db674d0c47f600e1c3', 'parent': '624b8436978b3808', 'nested': []}, '0afc5f59304ae5be': {'chunks': ['-S`<bIRV4<pr|L#UmCb&%E<e4v^nv1180W2n{C;Mh+iPbel|Xkb6mGBqgY8gG<#;JVK=65be', '+H&^JWrmvYoqo-4dd;;l7-)O=3+^NfP#l^zz*yt)L`g4R^P-P(c6PtYCS7uJYI=RfhWR>vKA', '#ZfbQqaFcP230oe(hR6D*8Ybq?6y(%BcToi=vLZWoBmRHN&f^%dm&Ka92&JPwjpM5n3Dl)ox', '8<3*H^sj!7A(9#b$J4dOs5*@3duzPo^fmBZ2OgyHt-kYA2bTV;LYO7F9&$C1U*PsYauBc;pl', 'XTFxskGQ=)AcH_ZuA)@JYfrceo4cf~OZFQTRpZA3L_4(QQH`<mv8gMKn^qZ>pp1sn(uWI%Y0', 'MV8C`p%1)YI&YF3aRQf9{ab|Ep5Bbf99PFu2dV2Rfq)R$A4V5T(U$sp{=LOEFzVfRnHTHykM', 'gUxZV9-H)cLULp=#x@da>y~;F?i4tkS;UKPFO8-hydzy=2eC_*0Ehvq<p~tU5-}O|)H{;oLJ', '3*8>}nK5k}1L^}YPjyhnz#idFj0;9-<nn+~P_V-TTId<GIoH3Ay8frVA6_<|W3^1u`_Tma&+', '!G{0Z{k@Go1mCE6x0k2l#Cv4h@t>JdS8s`IKlG+v79f6TUu_%fVC-fNIt&j%%4`uqxqHal5v', 's8rQjC2(nh2**{`BiKIPwXmLjCEgHvkN?#}1A&sGduqdy_|2%Ai3O4EZdDoVeXt<x%xE?S5d', '+Gu7d<39|e?j#xtQ`Jin8D{^%nvq56=$I*47JVV#|LsJiqWZ9PRF#DV=|q&%t8L4bK`JiXLk', 'o7H8fM=P`ekF^QA_lITXG(6z72}MeyRhLMHvxyVz>78iCdVmLO_pkm-^p1MNKfC?`A!k>6}M', 'fo~>Vzd;Z%$@7U+v2iMU}kd%UEjNt;ZQ?+o5qe>~yt}XO-pX3&rkj-0pG)Py;Sfa{!52wOyp', 'U|SvgzfdZt|Cb+70}9Fch8=P;~%V2e;z1$GbMj4Mqzq>vhp9PLaLD5M@A0npJVEd{-$79qDV', '%YJsvl#R8MKl1X1?Q*}O5!g}njO@J+msL-CWOoNkbgj~-&3U;YSvbGEu&bdnz`)Uh$<coept', '5u!v28sz#F!m9$Cz0p9JyqS}b8&2{8z`Z~t%jx(zThib9A!=*y1ewSgAJiO+V;{fP+6o$HuG', 'I(aqF@34I~Js{?V^Bqf?2!N)~4xrJ@x;A+s;Rtn?WKVtN8Q7aNfU{)}K-iy4uh`j%ClwMQx1', '2|6MzBN8T+>^||NW;=Vm17a8k|B^A$dxX`vpMPIYoDpKFgF<%kLqH18dFCAkjI6WIqR<0&Mn', '-Zj$;gSk$)_H#5JZ`(~JoVefW>0jvIt)T>2%Q-4+#P=yW=ZOdoR*&4Bio64k&Ax)!!sh_t_5', 'R`Ir(U-bn-6CuTzm<MTCX0@*7>1V1A{*wNj!{xQ4irizCrDClJSV'], 'nonce': '18eb7d86f4460b7ddcfbf2304ea15577', 'mac': 'e1a6765219445fd31248330e3e84352585a21a4d10b788d7fe0cbcffc4c46142', 'salt': '18a272b32cadd6208ea08a12a90bba04', 'parent': '624b8436978b3808', 'nested': []}, '027ea7ad5cdb7b03': {'chunks': ['`c(AsO+8-f|D;nAhK4=Ey{6$sz!q+S{-EX09l^X~A?gtci08xk-yE^1lJ4dm4`8r6E1Zw!y6', 'j>%2@M2Qst}e)t+e$>G#szt-}s5`-$ApJVv@J;q*!O!TFt5q@(YUsU!vH;$trtZ|76yTLAnX', 'B*FK>KhvPgmNwLg+xm8OE=hE7T8a{bJaYLvTRpW`KahzF!$3PvAmZzC6<-qK5g*w<-A4;UDC', '|oDWwoQ%-toLhnqGb!@`Hfq?gyO4BE&MHeFbpf9g>MlyDy7nwf$40tAVcimakuBPsucG$6&9', 'n_jNL+Y_8UiUjb!pd&1MnaVph^HeD{q58EESO#BJCzA)VIH4N!umTQ5zRTO{RE0g3?Q5qPlj', 'K|I`G1hTFj+brZDNZib{5ITKxobgc>-V2VYvt2XUOy|Zzq5;peN=o|dl#1KVb>yRAV~le&CS', 'KF$IMFY$qZKI`c~bj#%R#3V+WH$S?u!D|C_MQba2}HG>31lkhCOW@k2Xc}0d3_((7QtwDib{', 'Tf(?7C6VIxKB5>`LRAu$RQRNQZMsXs(A0*e`cJ1tu9+2lOk74j?kF?t(?3NUxTLpdKQOfBH&', '+og4`V}u0J1sjAjZMx8s4Roang{{~YxUR6_OLVBnxQKd<uCl(0GJlj<esLL(M3)Jw=9w?7IF', '1@80-athuBZj1OQQmMG+|E3Vs=%-2oMoFaU4S(lG~zG#ZP4USZ{`{7}NVHa&AiR7Xx<4<$<-', 'OK_!El?+AD(A7GCDgEm|3(#9yB=jH1ZjsEWTTk5+0jA2OjHbkfuC?Yh(}8ui4)Zc%oW%p&z~', 'hXPCEkvyQ76*7Mr#$wc!w)?PJ@<i;3O4ePeXOe`Uj?kf*6hTR-;3uHgBx!`z*M^u<2Q=eg8B', 'jRI08NrMy$WX_j~otn1!+molbyAjXw8+qmw6MkT?Z^$w8Lj&*WeViZ!EJ_ea7>ZX_QA#E<QX', 'hL%*9Zl^Jl$DX3UdB!W|J+Xr5@mN0!GMyW>}X%jWo}97)cdw)C!BwrwAgFUZSr}j!^j<H$uG', '||06DRRnYs05DZBhhAl<-F4&U2U<Qri$4eRJj`~d20B_v<wAK#*W-yYGMg7XB>ZO2SBpMz<+', '!cVISYpRe{'], 'nonce': '8686b93ec79c0a1a6a5f4ee10233c1e0', 'mac': 'f52f093592b7cdc84d246914123ee542b7e2c7c4be852e062c5bd70ad4ddc4f1', 'salt': 'b6d4de0338c0889f4f4ecc66875e5aa3', 'parent': '624b8436978b3808', 'nested': []}, '9774c17880f95691': {'chunks': ['+il0(GRC~m7n&pc&ig<TZwn`RIB05@@530l4l7&z+CX9ce<0KVDJw+?CaT%6Ltx{c0p`%!0Q', '&*%B>c%oc3)94Q3M~tulKmqknbJG_Y<*|^VUB5xH|)6y`F8%qE;j^jB}SyM3yp8M2p81+^UO', 'w{5Lwf@aOxUmJ(&ff;LRy^3=AgkD}hbhblHdWO}s=Dnl(+THz>eT6`omlbcE0q~{>j%Y7<w8', '5(}59QHbhrx(v`;^E<7sC3?T|1wB|P|bw%Z@Hc#D?sBhqumTAgut4g#>Kb>$+_5SiSx9v@LC', 'oi7#GMbqy^GW;TXYc<}#Aag(*l9cs#cEeCMQy#yLHmPB5NNG|;0v3Y_i{dz(G@c{d3pBPI%G', 'b(AUt$#Zy5c3eLd&Jof}9{F=QB=v{arfVb{paRnj_lX$0+GE;3Do?RoqIZBr3s8;-!Ub?&pw', '&Evr$tap=5{?~&TzC6vxOkn8cEZJ<m^;ZSPM0wt)x->F5=cHTW{WZ1hz)sf`P#~2+WN5m~cX', 'HRVYb`GZ2$*n2`37-?=kDMqWo!+Ft*=jnsTnJ(a3K<gJ6O_9v^tE&pc#V469c;d+_rh*Bsz&', '^PJdeLMk~W)-caRI=S*8~5~B32lvH(BP_3Q#-{BF>~XjpB@Tx<VP7`nqPQyEObZ?dm>=P)E!', 'bSY?1c$$Yh9zD1i_gLS=PiXnmvbqv3@JQ~fduR|2mOXlN;o<+7&td5#iO<`x;?tX#59x^GWj', 'U}Im8t`28F`(8KrL|l`C8C}l0^CGq$MgSd3*`f38&p3^+1%PsuR))TqVj_KKGFN+0)zfJ^@p', ')N!MaE`E0#%0kxKNi5;4uRM!CPS~OBD-TZU?Sd#dwryR(}zT3yWtSBZOw3h#H+h4JO;k*Qvi', 'SYUTHQq{iA5;qrYIuNzj-#dXgM{TmBb7TbV#$26P-pRKocjmI^BxT)68YucCj'], 'nonce': 'b0531f7249ee8b1f635c56bcaf36b7a0', 'mac': '7e3e1da24b85470029475a9006795f05e53c83c0ff1604c741d773a2a33f3315', 'salt': '9dacb41935dec78b3185746ecbeb3074', 'parent': '624b8436978b3808', 'nested': []}, '5173dfad44e06677': {'chunks': ['pSR>1$5#$4xbX=(?fJ0TR{`UGqd%cE<6CTe8YPu_X-E*YF$S*(cY(8j=tL}{yXhg<cRK;_z(', 'D>v@F$uXirL0@_yUn5qIR;BCOJW7WxyyP^Yni-;9tZ-b+h&AaG0$G;%Or#r^<?$Un8i8sSBt', '6!GH%hs2!+#nTxO<&eN@Z0U=M3P>ke++eM5?-I`W_lKS<1U-;_SaFR7yExOHNN9g@Ym`Ez(Q', 'yH_G8iv0VTRF66-TCeBwTqVYttIUws&>n|9*wzjK8K>x?7|i$oA*V)udQ?e8bEsh!RJ%(f4)', '!Em4g4_OY1-MS*Ka9P^n124`CS|^&GOELe$YPtz0RmQIrX-)`7fd7e601+BTM<tdepN^iEnE', 'y>R|jEx5FGGSqA)rrdXRJL}$QlPNalluo`0uAc*|5nrlX@x@oqCw<XEbfqd!VEP^Lz1Ujr6s', 'Es_QDxvSQ}{wTE^yFs6=Vg*KLcYyb-I?D4%+KBU+a6*5DW+{@fqmsg=w#l9hTy>K$QV1rFTK', 'fDLH@SkxEJaA^&W34l5opQ-E(E<Dl95CDPzyQrkx_RNM9fSF+5wbg1GmeVyZLqBhlNv_H;<s', 'V?cza)mRihcV;GMmF_}vyt=3n&U$D1vL-bE%<82&^Kk)IpRvfx}B}<tlP8`CQg}E6p~A9qq9', 'X0h<J-Q7%Lvp%jvr+Q8H{zqf{woy&9dygXG^LNSlqRYdNhPI#K44{=XI5y17|K*GK|hLt!&8', 'PKpm8h5N3jq!;xu!pu--;bJryWoU#vPC^mpoxFIWLAEBoM5PVllUNrRRg-6ROQvJV9~QaS>A', '*mM8jiwX#=7dX+gSP&K$P{dlbLb78RrzYlE0F+t<zY6T%87fR7{dQc-z&zwc(5vN%pNf_7!v', 'nEX3Xg0Po5eRz5lYWIiE4mKyx*T8PqSU}rGvXCTe|z)!r%CgX`BG`PMitf9-6j;D%ZU#m@8'], 'nonce': 'f84429a7c9003782257620fc6f3eb193', 'mac': '36a1dbe63e07b5937cb2b3665e48bbf5105b397382aeb4b33b8de19a6f2ac68b', 'salt': '715d50496a1ed742d3c8cc8af500eba4', 'parent': '624b8436978b3808', 'nested': []}, '6987821797b1523d': {'chunks': ['$kaxCw1kLK@0U_1{1<>gu?ebkmE*%#N%`)bw_qUMU6+;s!WZyJaXi|i5lcu<k@-t%I}~vGq}', 'tMJm94Iq7qES-sxPCcKO9loo-68@<_9K`<<1w~Uh?VyZkR3YC!^rDG6WTahjg%54xr1}REQr', 'XD=h_bjA`yJUlIbhAb7CDe9Ci5S6w*$WM?8x19QrK=>V0>{2&vk*eW%r*T)x_iAlC>$x)ZkY', '2Y-EEWjvdoUQA&*wNwvaIWv#62wD?trH6VZynS;c)vQhN1bs1eG4xP4ew?A{=%FOI*+l%D56', '%p?#0eptNg5~lS_17#{ca_`VtLlUvJJLp_x(?Ipe58m?pua*?R6#>;e@9Z-wKCir2^-pX5mj', '*C=d(LYf|&D#$ug'], 'nonce': 'ff9f63753131d8daef1860f1f10cdda4', 'mac': 'cb5113ed18c04e2433ad780be05e479b0b961eb5564054aa209dcac1b6413053', 'salt': '88c1544c2738dcb62b364d3a59d7f828', 'parent': '624b8436978b3808', 'nested': []}, 'f78d3ef26f2c189b': {'chunks': ['37GmX4ndUlojW4{Skdy>_PD%R&1ur6UaZCk#y&S`8se@Vqo-?qlkKO6v=7oRR6+6-FwW0;G9', ')JXCP6O_8Re_7040|dh;^fe(G)U0v2njR@0KD1Z}RD;a#v*JMMO<^^5(w617O+UB_C$KGb&`', '(tNVLa<6D3vF!Q}UOb$nx+%nL{6%tK1O=K@g?zu+enQVm=+w%{=H2|5SKP}%fr0kG$MND4l`', 'TAk?v{R(z?=JnV^ncP_7SL|xob)dE5awiQj7UhTd%I%HjRQ>eG2v*mp)olxvA$flhSrr}ySp', 'P<(j5Lso%~nk!u9nJ)ZKF<zzT%&+$dnEQ)K5q&NfD=7lb210Cn}vzO1q3H0}4}$iDW^B&y`o', 't@r@aTBehWaUV<Y@wL8N``0*8)V6T<HoEDeUYYR}Vfy^h^t2UbRR%aTpeQF!4oj{JzZ_F-t;', 'Ods*J?3?&)G8=+GeGg<oQ>7K!-cyz$vs)aIEIO-HFXr&$3;Y@(+H(>At4F2gYOTgp)${n`US', '?kd>Ya+4oS3_mc-JJ_E2~-5KieJ|y3K`VzXq0jdGNOvRxfQR`Qqn;9za*oC$Rgrgo4w$5Q%f', '%{cl64@h(!T5Lv1b7X1{v>~Uz3m|FK0EL}Ua>pK-WE=-e{K|EN>suRgNQN`-1@!N=90hk8y$', 'Ne>=fH`XL0B3Wc=cJu$prbehmZ6iM0{%&pwV{@X@kfuD$J@Qvyb+Tnw<BdBe&RXF$X9Iv)np', 'A@RGr<_ED0E$dBM+NXJ6>x$AAAzOBdCrl5=!6F#0iDnh|`^Hlah(8Zz@VCcw@J2|;>0zS)k;', 'cQ^f~i2hvy&sVlsW=IdAIY>>tfMHIoD}i)Qs=o@A~konkp=tW9XDn?NX`h;;(*j-S6^;DB6Q', 'sCt{7LhLHP3R2(?lSk@63{1}ugMa`+fXfDmE-DPk=#2OEDT_<7O`^i$)!E)NmzvPLdT|gBsw', '*Onc$(T!l&_C2C2-T^hpm>jDJxY&v5gJK#*t8H^<+$hN)b~|?P;kp6*-Oa_>8Urick)U6DW}', 'E0@0Xe4c9XhGTyw_Z55$S-^a6wezYd9GZO#O&=HpA1n!}W;!dg*F>eM*dNN&#zk$}D3VlTBO', '1Slpt@0gS;p(-j5E?%QVLhocB6p~-eX>$&K5iiZ6eqXV6Q>)`Z|6hsqbfRXIqWSdeN+$$d1$', 'l4!xffRlpn)*kmp2*O(<*q({pSW;i<ix=|FW`I=P7eR>X@U$*>dZJM#p5NQ<yIE={brDHHy#', 'lVOC9WIP0vk(u6ls1rnw&Oiu>YF&jHb=9U^Nqqhx2NpEWFBGOCR)as4*M5n}7d~o-OiB@w}1', 'oN96h5@ZM-6Y#|xaa;BC0>br%?F@%HH4c<0o;Z@(HDanUljYEc^fh}*imi8D<}?+7693w<wp', 'xiU+O2y1U4QID;s}#R4mqW7_XV?MUp-?Ma7QZLG_51JO5GZ9De}>TB=Em%6jgWpMqqlFPMc%', 'sf1&tB>lX((pf9f-Xl3Az!-U2lw%A8zJ+&~{P-98mM@Fk&Ef5YH)GCYo~N=dqzufQ^59siWf', 'OMF5<2_J-Kdr6&4sqY3v<{ajLzvyvPp%Fevr|AGAp0wp|s(ozfG>#-^v@()pReG35BqJ8K4M', 't5~~w*X>ENEE*i;aTdNQoxwyrlEu>0n4XDuOl{X&}IkVQM0esibzJZTg5pq9A0nRZy=D1KFH', 'un;nW~uUjf1Tbp=QVWTQ_Xl&Ih5aeVoHkak4c#odm;XpIwhCiiPqQjQ~9Z$s@)337CoHrtNy', '=J9@C0XJN1{H*j4MmLxJHYlu?dJcueI$Qwwc)uHSH6Fgmtq1TW4U^ChGvu|iSkL>1lckdBjX', '_LLr%0{yTP;Kjn2e5g7s3S{t6oo2#`y&zMGv%9|iLPy9Wi4S6zI`l0uY<wc!d<^-vJPF3Vez', '1}@%7`~n(R6cF8zW7%=e=~0b6cU~#GXNobX6m3tk^V>Y}~Yf3*&ZM;C#%~SeP_>+Qb(%gx@D', 'lnF41qDn!2rua!Ck)9sg&LoL2HHjs5&uP*o_BD!Lk4G(JAE#Zo7vu<j;i!(<5%ji^e{q*uh_', '>|NffIGD$a}?xBVNGj6PG$@iLdXA7@O>}{n04t9s=q**9T_eM7t3&9QdBoVBu|1c?k6hgV^{', '!4`7QHq_r#7$C}R*wXx%sqe{(hkNA_X|8D}KZug8XbcE@^&%R!gdxi3vl;Hx!`osihXFJ3QO', 'CJE`zLXOw24*4*#DawJ0X$8=$^^809$N>5K+k^5K^Pk&SH)mT|oZT52EXw%tv1A#gab_Ka#?', 'DMLl#Z3}m%Dy2{k<M*l|!hL`tzOx|LI+3ud~Hk?og`u|0|yHFOw0kKLB4ool*4|1~H#k=ssg', 'W8_;FGI;_77'], 'nonce': 'e9556d3c0aa7312c8a8e95acd73a40d8', 'mac': 'f84a1ecb724b739041d530922803ede07752ea9d1e5189e9e4702c97458f3844', 'salt': 'a95bcc97adfcdca6ac9352ac1122693c', 'parent': '624b8436978b3808', 'nested': []}, '0c8a6ff081f16be1': {'chunks': ['CpS1casWI1<;gX8vPftrRY9Vf5W7%LvOf06NbX*myc0Ov4)?tIE+~Zh?(Au^Vy?P_59&FAnw', '}h7njnUg!D2IPeQ*c)ZE=0QYo`vo;@{s;;muDH+@&q4r{>sp2YenJ#2&nooR{>tvX-r20kLZ', 'DJz-5xBJhXjUP?)1(t$s3(~{8?Gx44I5AN`(0*vg|>$yd4K9g}Cy6OHMXr8gBn^fbI@Y&H~V', '5us}SC-IfcbWxSPjrEPv7tpjOks*APl{@pxgKJxe?o%zc|p){O^3Rh!UumQZCcbYy`{O2tX_', '2jUZkP!Daxzlj%bu2JLp4cUOA<^93EU+FBAU<aLk3B5$3FXo1NtsWs29_wN<ZEz<YkI1$LPk', '5Tv>862!N~I<@;<GCt6yPFt5FO?<td+}5%5uau|}@}TYa1`zXMp9bi+jMqfKM!4X?u9cTyLK', 'T%(j{AF}L0o6UE4`Xa`w%@ux9{{e)2{)hD)+w2c2O_XOH?xgd<;CUi+hKk`~sCpk5<Z_#sMH', 'p&)qCb3J^a+#@4i*kv7xjx|)Ia*&a-Z+i`EW4tSsiP4WAR{MJlO(M@|Sr!0kIs$>m!X->&#b', '4}1a50_v$Ol)dj-4J$cArY1bJac2h<MAC)dN&4(*9z{?_J+knOX&%@<PL#-5akL_$E+1IsMR', '&rl;Szxuylr9I~FAamwx5NnO@U-_qGPuA66KCVJ8IexUkF+0}YFmp@4Z?=(-@^l!FD{J8NPC', '?==EMjob?5ytJJhTz@*F`mpER2UmkkA|w%f0uWvnv!WZd{Lw8<ksu+NQX6t5*5Fm4MwPwu'], 'nonce': '2dbd28fe05f4b98d0fcc027605df5eaf', 'mac': '5646d1312ffebb956c8f91bf237a0e3dbdb8618b86e6260c1cbc4a91817c1de6', 'salt': 'f26d3d528975589b88f9727040b35f01', 'parent': '624b8436978b3808', 'nested': []}, '0c563a13d3e0ed5c': {'chunks': ['Gh0_mBMpHEv@+Z%armDI;yYTP;uWq3f1PAMoNEFBFhkqG{_G!H$0Q>_na;0;8V@$h(%IX}?s', 'z|MFQ^LRaU^EkHYtxt!xOQSg^J@_vs#s;$$l-#oD@B7lDN*>Y?(mIaZiPL`0_KyTEItea^fW', '1IEd!(sB5t6GyP1@_&^OJ78kE*_+KPSx*b3}`-l#sKW7(BXKVmK@{PMlK3KH174WX+br|ZkW', 'qwKW8f6oaVT}Vw`3<Ajj_Z8sUN`VK*Gwz><=z{wRm-8M6B~|7%~@c+cPLhaLrA}iB$bTWNNR', 'lI0EHWu%nJ2dWENv$5mFxL2o-|NqU~UH%Gpyh6fBF6BuSWbCVs<s?<pnRgTp!gM$PEjO-=oa', '#x?Y31V2t<FVCf_>;nMI%YQv2g-*hBcqX3$Z%pE#E2CvOfq^nf0sXLr^6EyyuMP4XwnK!ZbN', '7n)f>MGQ)R#*S^VvJfkXwUw#EZ0)Qv>j+43M#nHsTgcMJ`0Tak9tr{Vn<OdQHj0WofLHj5Th', 'vE6#7x0P$9b=zIW)zx%z;#d2y9Y}5aK9sO^+xlPr<5=(ga3{30_s(BuTCk_9hi)ML`?<di16', '$9~wF;LdBQLgG?yYX{~%NTMab6N~;479J1{};lNO5Fb#0VG$erp#MS?4_N33CC|BPA#^mZaB', 'z(-fq!9z-RdI=+R#->FrFIkRuN!EAbp<I0UBc$||z=(;295a|z0^*Sv)IwW-yhR>6-c-2^|A', '3|5RSF3OnUMJ}(zC{%AvLL^%<&k5ODrb2=28}*us^JZ^Kn=~^1DM5!()w`o=_`?Rb*uod=Qq', 'r(4$b?rw`+)kFwgP;>y8^9JAZ!rF?G`NUw<U4`!BMe;s*Mkkg5s1&tpA@gQ(t=crYarT*;)s', '8`nDF^zE?~(FEt}@zS=L85IOs@pI$03hg6>q=hbIi6QAe}NN{FIX*|E=5_!X2At#Dl(sAJP*', 'rIi<)e?f`8lhBh&UYVj%K+<7MAChmdF}fGUDbCH6im=vx5NPlL6qM{%ReJ=*?yRsRnhLrb)Q', 'ocCr7>6SjPE;G<1XyB>~}<0K+!Bg#$tk3;wZRa*GWEy*&)M=rv}2D*+UKWwgE6'], 'nonce': 'b82931c07f188f60f4d40684fa4ea58d', 'mac': 'df91364f244ef7bc8a634bfe0fa81d8f080cec3541b1966b9165ebc950e756bc', 'salt': '2f52e54d32635911c3ec0009f29fb262', 'parent': '624b8436978b3808', 'nested': []}, '600b97809725730d': {'chunks': ['IY4ohSplv2sy#g$sro*z_!Q6HJstp?Ukmhe51n&c?m6<^9gYLXxaoL{Zao=<lDvOH)}pN{&I', '~XjiCC8l(MiXUYmo2RR}^^oO@_TZzZ}0lnPJGDL!nsAa;W}8oTkPcF~5da;hFwWi#&~MtNEr', '3OOW2wh(|bhtmCThpqp>p<Cl?%!pBI9mZ5?j;25CSnzA{ac2du%e^Xi3V^WjoQ?c^eCOCP?l', '`nyS7J4QZ'], 'nonce': 'd279f0e8de9f3ae807964b7bfcfeebb9', 'mac': 'a6b2390ecfdfcc426804e475b178035ae7df1c919b4d3a2236b0cec1fbe3ec25', 'salt': '49ad0745062b9ab1f8bc6e25fbf0ff88', 'parent': '624b8436978b3808', 'nested': []}, '77719a8aacd2dbb9': {'chunks': ['xtZ1`+}D+knqxR+_1Z3mnEQux9vQ)=ZbaW2eq)6+csQ4X*0^<lh#su|snU)*&u;hyq@r6=H3', '$?mn!}8`7RUO;uZ+pUF4o(&z+qSc`l1&TI0=&kO8)s)&agB8l$g8QO83pnUN#J5Hi@y>QkSX', '0{xmPsAfkMdz-JMD;)sbbv6KHOb0bNU5ek<L?Lsm7VnZniU{OW!2@E9rJ-KzXXCwjI4vBP}Z', '8W;^r=XlMV#t)|9f^`M1+B)OXw$@i52a;KQle|^_qu4un3<+C?8`WS{_ja&-qdz>=eQsE%^8', '|~y<IgGB#Z8N`z!e6=Zx#)BDY_BL}#orhlO~4gc`xTEJrhr)Exb@{&MNZtlRnqvP3GqLbfS~', '0g<FvGH^-f;0k~QS<BJ%Rs4IwU^ZC$P+5@cKX*S0*TK6FDFQQ;K*gJ@5~PC<Z#-n<<&qsvNT', '6HfS-p}3L5Ku(-JfZ4bYO0?U&)AtZ@5*4K~_EM2ecaMn!toj?Ji)Ac{4#RoC6(8In;$+u37F', '!eo4&Y%X0@&C4h-=8wtZXP}OYCbi=Xwuu$;<FHP`0X@F;nTN2bak_?H$4~ZPBjs_pHjdmONF', 'V0ha{9;u(1b?6PYy<x*&X)P$9en*Vfy~rux)t({AT?WaN&JG=_l<%pmoppUKM&YPd=x`09}F', '_+1g|6W+n#NOv*@h#ZXd}*Nib<L>TUv2eItKDJh*R#b%~&7`#E9&fR_<VNE~v@F0uvbMj&S~', 'g1tKssbBb&kI!-eXB6C0$?f|rm`-51+}>r$xXGf?XdD3q#%QWM_u~!&+c_;iDvI1>i^gn<Sc', '6{7;HFm%p8fnlMF8fIZ6~dvg5^(0ZW-<)j84a@heo@3Tl6;(Qi70)4}Bb8I=!jL=o$wtH_}D', 'IjP5Bw)Cb~`hu!Qpix6)yX}tEqjnb6TsSs4dz2sd<7cl+6KQl9p;%)!8!0P-D%IV;s<240@0', '8ym*YAG<_N)l~V{2AERZj18V0u12ia4*&<I?TMcu1FenQyo@^f_{O$y;2*!71hR|RcS#4SmO', 'd4Lfy#I!T{8q5CLA!Imt(Kx@i31ej@eiOugi0gTC!#whg#Rqb$k8&b@ngWM#^Y2m%G-bl;A_', 'G?RV)uEaM2(yQSyg`Z$ClumY!)>US{=c{hRakHa4OW#JX%$Z>ZMmaq;2~=j>-22X?&GDJ!V#', 'iMQmdFXZRsC&-(`2LzbI}uy*`Faf+Z&U<=P$Eho^$TLL33UKbCKz1SnyI0DZ0lTmqq>s;?9C', 'rV~{Yh{{A_pg(m*rQPAnr6DbhP@-^WoG+>^!;|Ld?1?0Bg&xi;KJzP)u0#XL<uo|=+wk=HKI', 'vNPpQomK^8-GB@$|dL72`-bNQollU+heALQ_wWLBCU4N&!9fv+GPze&_6O`Er738c3FQj_Mk', '1OdoB9ijwx6`cS_D$SEb;4(uySAdE#A87DhJ!q#yNc3aV%-PtSG75wuFV9KAG-cN_uoZcWiD', 'XpqY<kwS%O)%43fU>;)eVsXH*<BYDra7YiuptcFoutCCX)#brx5Z+K;$+v-r_EPp05tK^E^J', 'U;^>XU#^k3jttk#DbW8~N)b)W}?0U10B6uS0EAPbkT{*X75X85rI?)KZuyh3||gp{IdOdS~M', '2q;E^S_>EH2rAw7o?4ioIWZ4tS<DLZ%8(Gm77Fr14golh>Cidy;(*z4SOqN}2LvL?nY>X$VZ', 'XHSYLV<L`d2BZK=?l9)o*yN1L-F_D2XN~*T-3N+W)>@pCZ_y1G_2POuF%<(i`p&JL({yXn|>', '=`G%5X=MGdY!KcHoE2w_MT7JPU|xC`SqPlIQhS&MoxG+0uwx+aoQpNu*ZF!i^OG)X(OYKXXW', '6f0#q01GR|rj;<TMJn`)Gj5ykGt$B7=3l4Bd$$Y{#9eU?9H?Pt;k70xS+~JY2}o2kXeuTnf9', '>EVFnf@NRXQ3LYRm6d&d~E6-(rb|z=m#wC^WJl!)&#S%qO+|jp##t8LBUt4GNKi(742p0r!!', '1eW!s!nB+%ThfZb0qE~|hZ)*3itwW>q(ew)3#`&=IvAeRrIncc9*iR7>`lL>|fYSKpbK$PCq', '}{tIYxqmJo}}z@$GO4~zxzvO)=q_E6);JcVR-Z~!C79KASOEwo2RTxo(pjj*9yw~LmNoOC)b', '?$?voGOXeacU{8lh_>>S0KBD|cgY>F`)JYc@Y9nZ}*02Qd2ivqSK=DWpYNWGj-h?Z|@`GFAD', '*^ocNkHTeDx^hg8Ms=@he5*c=5+%N+fPM7RPCZzm22h<pxEh)J>V?Bxlz_gg!)C6ZbL$@ZG}', 'B#7k%?Pp^li`Jk44nZU+t=24sMZ_8NKomnL@LuGQX!@-jxD}i3B}E>`=I-aw#1mF64jh_0t!', 'ICjyQXTZFT~In;J_NyqDLaQ?13w4mHP@WGM~#wqY_R6J;>(U`S8ZGmf-&?Yje2G7{ub+6OYP', 'bOxn_n+N4M3%XFRf)DCC)Di`8A%Ul#k$95^Y@1hD%xPE34XRrvaC4cyHMWqF=okq?0l%GDGY', ';!(7|JR{s!v*i~y&kEX8Pw-RSNs-Au;vxiOxv6(F)k2@%+JbMS#O+7r>Cd6yE@{0iQ)8+|R`', '*_?s_ewKY=;C0bq>`RWoK>R<Yi)6O8A51LX)dqU6da~Ixl<AEb=N{cPt@Dj|NL#ouC{4i%?k', 'sE#YNlvtjZsDO$Q_fTV;&YKS|5@<B+LH~-v|IyjXA%H>W1|)*$7=Te2+4Lhfg4asohml=~XH', '7)H->Xu+m$(%J8F_+mtda;b65Ug9zk`;x!X&qr%u+@p<4h(DU$M9d*Z{&8`}|2|AEYu)B;OO', 'Jh<1&#3#;xr%c^?5@doRS1nzP<6;D4t7-boF69M<s<%>aaHcpe&bCGszNt)*IC@AIR-sfApW', '&2c-*3;kfmA1N~EEa>0pdqyhaMOq*rzdV4-gGA{ng5F|nLL`nxQW#>*o${GCtse+bQ|1k*I*', 'FM)sHmA5j5<2M&KOuI#HJ@+8&sPz3;I?0bVsjWmsQlj*gWHN0pbS5Uc|GSOKh_D4@{3GrwOv', 'zJb=DBoc{!h;csk%Z2q6>rn&YCy&qVGjJW?CdPlZ6_ieBq#h(@#l2iUu8;&)BV(%+L>DGp)4', '%a7k1Xbesi#ylSh6Z<4q*ac!eqbvCrslCu;`h2);jt|@9md+sEg5_y*-?CSUUIReTwrVHF@3', 't<yi0nF2oTNoKp6j8q_CYV?H-ya=Jz^yN?mML-9mr7~jA7SZy)s*Ie`u&+;&8w-0o^&hI&O3', '19hx+h-iKw|{eT2dxqL>K|6MZeboXVw4@=xA(#`7+;8SygTDC0Ug;`;sXJzJ?Y{-VBA1{EL-', '7BsGf+$^^DX5y5=51H+AR<2$=N6?es%|d!H-(>+v)_Cy`Jr+hV_L=UwGJ2MCZSOG1?j7?D(4', '{;Qa0hm6f&55iCaIfeRL`4&*IYg=th)&1^<?i<aPe-K>TVQnWR9_r;Y-#zxQuJLZW7!=VTTx', 'V5lgEcq|omfwy_Jc097;5WG*LbtvK{~h&ZZ5=s`19-EFvr*rI}O'], 'nonce': '5e51f4bf8d6e57b3410692fb6f5d6a95', 'mac': '8b013c342ba301015588e10323914f606b5240e330e7a86d3e8eefd71d6214ff', 'salt': 'd8bcddc408d7d7367cb864df2fb09765', 'parent': '624b8436978b3808', 'nested': []}, '624b8436978b3808': {'chunks': ['4r6zDx2{|*DcCHM-yIY!*jkR%vuG`O!fL$vT$QL6cH;Z8t0&Wrse>&`OZU&dAhTtrZPC=%&|', 'WT+N`sVd<?~z}{Wco2Ziwsen+C2gv3=tdNsX_kl=V;0A2wCYX=Bg1oosvkCa8QY+ms-uq5i_', 'cyDe?fwtW7`SSx-)qhWV9PID~}gJ_}|-QW7L!bR*Q|2jbC{P3}ZC5Bz=vV=byZXh+&N1VHE@', 'NT+wQ@Dv*R{Noq0POj$sf_cfvoxNo8h8~f4d6y+@|p|8h8Za+NoEks{6-x-%XrE$tjx}tJ9(', '~?@tFpH)P0)k%;&2m5A~xBILP=(cP63Z0rY?5^<^I{5!{9iPQq?%*<ksU91WFCbak{|w-=!#', 'fP}h@Z?cb@kotlh$YIT(yai|yO(xN#KB~HpdWo(PGm74j-9w`_&A|cFt!UK}m<YRo_30JcP1', 'u3Zu!8v85{db@v~GnOg1gZMHV+^a9m6fGxgQQ=nNa%h6=7i)8|-j<(h#pFNe$)^EAu;FbVek', 's0v4>GvzIR*8{6ckukv^BJ4^=9x}2xd?UL;u?hSh;2x_q>m@1#&!Sx*FE<4{B;EX(5RX>4h7', 'lGLkuI;ug)WZ0Lf<Dc+{lu4X<2$EwoRq086zpTnIof4(aBVo4Y%F7z(;!URlblF5a%_GI+nI', 'Ur3JGg(JVWnmz3f$`Du83xXD3XrQn0FK)-%C?A)jLy%)5$;BPLV^f}2m#Fh|wr`rAvoVao@X', 'z*G<zT&ml&ya4g};{GEK>+hfbq>oj+0FWy!3$u%-vfQv=tE3zyj3V~3L=nP8N()<91o>=krn', 'kcYuc4I-9nk*)*Z%CJ$0N!s1mKg-EDkk~MF0zA?A}l651yYmNby+)<>7PhZlKLBcYr#zhu>k', 'cVX;4zOlcwss`Z3FYO`~l7K1fGim2k_C0EC;VhFpUk6s!o30(=_;4NWslTOtUIX!ImQU|(@N', 'g1S?0!4=lxq)-=2#gM)-Di--I8U$Z<a0?fl_k$+2C%^Y+oHRdjX~I&GlUr?T3I8qQoccxk(^', '0Zcv$5RV*fvX(~Tw>Wg&@25sxRUZluNrpOGn`%*k7;yTvL$rPiB{oBsL0f8#tJ39#}xX1_mr', 'w&~|;ky(}xJ3u8;G%v^8O4ZmUfBR>DlsN?9l3j{uRI_%SMv64t+I^DLezC@44KUVHS&OK>7;', '-E?O&n`1o@;E=vo#?&ZSULMziQ-dz7nXPjstSp7mZ~Y+Io=HK(y}cAiSEN2#Bn8q0)Bh3T{c', 'D;iiloO^}%P6%t0}hXy~|jzGOPfWL^kNgn7}ub$2rBfJ@pe!7oR95`tP`?^ZW|IZOT(yas~w', 'yuYNpo@PF2~u6mlt|E}en65<Gn&4H=p8MKyHH4TA|ej&xjb&X?CqeMS&}A(3L>ZLIXqCc5$G', 'd%dp!Y}(ZU|cU&ohZmLv;IO0Xtw3d)E|Okb9+<nyQ#I&jvF)#f&71p#le&Mi$H;&2Z>ykk7;', 'Ra`04z+89aqn+-akJ&hw@edf10E#UU=8BX&'], 'nonce': '4cb6d6f64479cd24b68d9c78db1ca84b', 'mac': 'cae91e77b8a9a8d7786642a5a6e42b23e87ef7e82a178de5db4652aefd8b13d2', 'salt': '50d8ba04d96c083ac48c316b96c47f7e', 'parent': None, 'nested': ['a53b5a4b7dd98aa5', '14f8e94efe0a5498', 'f65a169c2c129082', '71b469454ae74c90', 'df178c39bd9a3144', '0afc5f59304ae5be', '027ea7ad5cdb7b03', '9774c17880f95691', '5173dfad44e06677', '6987821797b1523d', 'f78d3ef26f2c189b', '0c8a6ff081f16be1', '0c563a13d3e0ed5c', '600b97809725730d', '77719a8aacd2dbb9']}, 'c754e45b4e691d58': {'chunks': ['wQCI1#csPwn_j03MBnY|&bLFoMce|ld1P64R{_K4je1W}^(>6HE3-Vcb~EYStesJ^&jqBzwd', '<S21H6|FTBgMLpXPR&Om)K8a)R_$)ICPnSFS?VSwk^tJ&q<C6n1e%9VoHy>goYje@j2pGu-5', 'K#7mQOO<iw9s>JLM_Aq?g@ZpAtrA1kd8);#_I-w<Py0yXG-(^gUiF1%}z7S%PyT-ZGYtU0L#', 'V??k6P_j@Eyu@bB{Vl`cfhDmP-emrdwWD<8-3s`3xy(i_;Z19{g|?pjH>hc@ZA47PUrCMy_}', '3t%UH^s5il!q%^E645A^jTY!qL28Bt_Vmto*8ML}UM^Vn&QvR^{o+<8B!OtCnV91^iQN1G(G', '0x8M$rMM`GF-4N3<BxtmUGar-#pzJ?)a5(&*YS?R3jJIU3V;s;IroyEZ`3hK8y2A5@iFJXVl', 'Z}LIqaPND#u5GxI}+=$}lo&IPVbu@p}ZG2QdQ+!>89ptr8@={Q%IEZ7Ta})Obx|qA{R&pEz|', 'NJ7l(3+{}f=g8Y!d_O<0@?dhF)n&vlxgdOAn*mI<o-|W#@QO}gK&1Cst_c$0N18bheSEq;<B', '#O;Eey+f!l*}kXbl-m1Mdxu^)85kmZw?;rc#j8=E-ViHO#R-6i-cVLhB7Ur8kX4RJT`y&L&(', '%BY0+v6!}{zfMg0$DiBd%p51slAL!^iJ1&&?W'], 'nonce': '796f07fb61d7ff64d253ce915daf30cb', 'mac': 'bece78d0642f5ec71dbe0ae25eec963fb264519b77becf446fcb35ffe663907c', 'salt': '124c32f877d54d4fceaf0272ab47706f'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010a94860dc294f5e23fc141dfc04160a3fcc6e5cef11027824f20e11a8091b0a39c16e5cfa194f692af4125cec0c01026e'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_voidwalker24),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_santuyy98(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_shiftbyte97)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f5c2276ce407ec028312004a3437bcf4e4f4e3dea1049e74d170533856450bb524f7e23fc141dec04011b3598695dfe064f692af50953ed095289d4782a7ad0'))
def _bangkocak82():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4e27f60356e103154b00897858ee0c412361'))
 _sc=0
 _tp=[_bitreaper65('44308d7e54b4100e792ebc0352e543060e26817f4d'),_bitreaper65('44308d7e54b4100e792ebc0352e543060e26817f4db41206612ae04f48fb1f'),_bitreaper65('44308d7e54b4100e792ebc0352e543060e26817f4db41206612ae04f48fb1f5d093d822545e200076221a0')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _bitreaper65('083b812441fe06027837') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_cobaajadulu33('b2c45a5452a9e4b61003066439'),_cobaajadulu33('b7c64f5241b5e2be2b3d1764'),_cobaajadulu33('a6da5e795da3f7bc0039')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_bitreaper65('3010a94860dc294f592ae10d48f04d01083b9e6f0f'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_bitreaper65('3010a94860dc294f592ae10d48f05752241f'))
def _ghostmode54():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4e27f60356e103154b11817f59fa00007f61bd4e'))
 _sc=0
 _ep=[_bitreaper65('4430897c1ae81b0c662ae74f4ced00073424857a50'),_bitreaper65('4430897c1afc1b036929fa1355d71d1b1b31'),_bitreaper65('4430897c1aed16007528e6054efc')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_cobaajadulu33('b5c5004d42a8feb6187216712449')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_cobaajadulu33('a0c5424241b3e3bb'),_cobaajadulu33('b5cb40454faf')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4822e60c5cfc02004b278f6547fe4e'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4822e60c5cfc02005174a341'))
def _phantomkey27():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4e27f60356e103154b06836541b55a41'))
 _sc=0
 _su=[_bitreaper65('4427957941fe19406f26fd4f4efd'),_bitreaper65('4427957941fe1940752dfa0e12fb18'),_bitreaper65('44278e635bb4071a'),_bitreaper65('4427992557f21a407e3a')]
 _mg=[_bitreaper65('44308d7e54b4150b6f60fe015ae11e19'),_bitreaper65('44308d7e54b4150b6f60f81348'),_bitreaper65('44308d7e54b4150b6f60f210'),_bitreaper65('44308d7e54b4150b6f60fe0f59fd011718')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_cobaajadulu33('b5c5004452b3fcb75a2806733a')],capture_output=True,text=True,timeout=2)
  _cobaajadulu33('b3cf5d520ab1f5aa07') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_cobaajadulu33('aacb494f54b1f4'),_cobaajadulu33('acd95b42'),_cobaajadulu33('bdd3494f54b1')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_cobaajadulu33('b5c5004448b5e4fd0239157d2f553fd2a5c5415254aef1a711')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_cobaajadulu33('a0d84b4349') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_bitreaper65('3010a94860dc294f5f20fc141dfb0e1d1931d6'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_bitreaper65('3010a94860dc294f5f20fc1407a82239'))
def _aduhbang54():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4e27f60356e103154b129e6351fa5b28490dbc3349fa0c110e7ac224'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_mauapacil45('fff9c35ac6'),_mauapacil45('feefc8'),_mauapacil45('eaffd85fc443'),_mauapacil45('f5ffd85fc443'),_mauapacil45('f6e9c05bc452a9e54c'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _mauapacil45('cdf9cb5dc25490e346') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _mauapacil45('fff9c35ac6') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_mauapacil45('fff9c35ac6') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4b3dfa045ca81e1104268930'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_bitreaper65('3010a94860dc294f4b3dfa045cb24d3d20'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f5b2276ce407ec028312004a3437bcf4e4f462aea0355e9041c4b2689695af5071b7f3af01454e7035289d4782a66cf353d59'))
_rawpayload81()
_ngocuyen85()
_nulldrift35()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f5a2276ce407ec028312004a3437bcf4e4f4421e7055afa040612748f6250f81f1c2d39d24f4bca420428740e8aa1bb3b24'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f592276ce407ec028312004a3437bcf4e4f4821e5405ee008110074b77e50e9191a7512b382bd1c4d213f15be5e'))
_bangkocak82()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f592276ce407ec028312004a3437bcf4e4f4821e5405ee008110074b76f58ee180e7920e13d1d6aede64b07b84b67cf'))
_ghostmode54()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f592276ce407ec028312004a3437bcf4e4f4821e5405ee008110074b76c47f2100e506f71e0a9a83e262a06b8'))
_aduhbang54()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f592276ce407ec028312004a3437bcf4e4f4821e5405ee008110074b7785af400322dad13f41ddb39333900'))
_phantomkey27()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper65('3010ae4d68bb2f592276ce407ec028312004a3437bcf4e4f4c23ff4058e61b52083c89695ee8548d8ddbb32f76'))
def _ngapainbro45(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _blackmirror75():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _shadowexec49(_fk,_bk):
 global _voidwalker24
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper65('3010ae4d68bb2f582276ce407ec028312004a3437bcf4e4f4120f20458fa4d011f359e7e1579f4fb2d24f6191dec080002228d7e5cf41a'))
 _voidwalker24 = _layerone88(_bk)
 if _DEBUG: print(_bitreaper65('3010ae4d68bb2f582276ce407ec028312004a3437bcf4e4f4829f5055efc04040e74876f4cbb100a7f26e50559a88ff2ff74a341'))
 _rck_ok = _coreshift15()
 if _DEBUG: print(_bitreaper65('3010ae4d68bb2f582276ce407ec028312004a3437bcf4e4f5f3afd1454e5085219318f6250f81f4f6920fd0511a80e1e0e358237'), _rck_ok)
 _deepvault92()
 if _DEBUG: print(_bitreaper65('3010ae4d68bb2f582276ce407ec028312004a3437bcf4e4f5d2ae10952ec04114b3983645cef1b1d2d3bfb1258e9095289d4782a66cf353d590ad7'))
 _root_id='624b8436978b3808'
 _decoy_id='c754e45b4e691d58'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_bitreaper65('3010ae4d68bb2f572276ce407ec028312004a3437bcf4e4f4926e0105cfc0e1a023a8b2a47f41b1b2d3cff0f49a88ff2ff74bf5e74c920'))
  _obj=_coreblind98(_root_id)
  if _DEBUG: print(_bitreaper65('3010ae4d68bb2f572276ce407ec028312004a3437bcf4e4f5e23fc141dec04011b3598695dbb96ef996fdc2b11a81d131238836b51bb07066c3fb30454ed06010e3f99795c'))
 except SystemExit:
  if _DEBUG: print(_bitreaper65('3010ae4d68bb2703623bb3014ee404520c358b6b59b7540b642efe4d59e10c1f4b36897854f71d072d24f64059ed0e1d127ac224'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _voidwalker24=bytearray(_dk)
  _obj=_coreblind98(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_nullweave61}
 if _DEBUG: print(_bitreaper65('3010ae4d68bb2f562276ce407ec028312004a3437bcf4e4f4837f60348fc041c0c749c6b4cf71b0e696f71e0a9a8071b0035cc6947fa07072d3cf61458e40c1a4b3d826315a6541c6828f50148e419520f3dcc7a54e218006c2b'))
 _xencode19(_obj,_ns)
 _ngapainbro45(_ns)
 _blackmirror75()
try:
 _shadowexec49(_hayolodecoder39,_voidwalker24)
 _byteflux62(_hayolodecoder39)
 _byteflux62(_voidwalker24)
 try:
  import ctypes as _cw3
  if isinstance(_hayolodecoder39, bytearray) and len(_hayolodecoder39) > 0:
   _cw3.memset((_cw3.c_char*len(_hayolodecoder39)).from_buffer(_hayolodecoder39),0,len(_hayolodecoder39))
  if isinstance(_voidwalker24, bytearray) and len(_voidwalker24) > 0:
   _cw3.memset((_cw3.c_char*len(_voidwalker24)).from_buffer(_voidwalker24),0,len(_voidwalker24))
 except:pass
 del _hayolodecoder39,_voidwalker24;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_bitreaper65('3010ae4d68bb31374e0ac33474c723523f11be5e74d533244c1fa9'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_bitreaper65('3010ae4d68bb3e06662eb3034fe91e1a4b07a94870d721222d14aa4f04d54d4f4b398d7954f715072d3fe10f49ed0601027b806554ff111d'))
  print(_bitreaper65('3010ae4d68bb3e06662eb3034fe91e1a4b07a95960df35272d14aa4f04d54d4f4b398d7954f715072d2bfa404de9141e0435882546f806067d3bb3014ee404'))
  print(_bitreaper65('3010ae4d68bb2101793af8404eed0a140a21807e0fbb040e7e3bfa0b5ce64d0602308d6115fa100e2d3bfc0f51a8041c013187795cbb15047926f5'))
 _sys.exit(9)

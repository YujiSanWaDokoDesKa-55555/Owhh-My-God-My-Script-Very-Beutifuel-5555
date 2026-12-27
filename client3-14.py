import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _byteflux45(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _jangandibongkar64(_h):return _byteflux45(_h,"rt",_pk_rt)
def _kagakbisa22(_h):return _byteflux45(_h,"sec",_pk_sec)
def _cobaajadulu12(_h):return _byteflux45(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('e005109750e7d72f5188224e414116cbd1e2806fcb2525e4962e27eb5d6b2dec')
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
def _nggaktembus11(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _xencode22(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741515c877c9fdb89a5fbad857e9254515'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741515c877c9fdb8a05da1c910d60d724e2270f94ee1d4b88e52b2cd1b844c4b6e1270e74bfdcdf99d50bd855b84006f4e3c7dee4befcdb88d56b2de16c00575466b'), _sid)
  _sys.exit(4)
 _ks=bytearray(_nggaktembus11(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _mauapacil77():
 _o=bytearray()
 _o+=bytes.fromhex('0bc54aed8fcb50ee')
 _o+=_b64.b64decode('ENxgCAe2G+w=')
 _o+=_b64.b85decode('Th*<fzbU#E')
 _o+=bytes.fromhex('4d3d93a317c25d17')
 return bytes(_o)
_santuyy50=[bytes.fromhex(_s) for _s in ['b39e5694c617ffb561a36fe3c057229deb794a60b8dc2f4cccb186bd349853d4','9fb9a3244c4e1d289671dbd57f978aa05102d959386a809981da223cbc5cd48e']]
_stg_lbl=['s0', 's1']
_mimpikamu58=bytearray(_mauapacil77())
_vaultlock54=bytes(_mimpikamu58)
for _ki,_ks in enumerate(_santuyy50):
 _vaultlock54=_hm.new(_vaultlock54,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_mimpikamu58=bytearray(_vaultlock54)
del _vaultlock54
_pk_rt =_hm.new(bytes(_mimpikamu58),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_mimpikamu58),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_mimpikamu58),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_mimpikamu58),bytes(_mimpikamu58),_hl.sha256).hexdigest()=='66ceb25a88f0605d053be11c5be133dd3bb5819340c397384e7307d003e2771b'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741515c877c9fdb88256accf1fc50d680f2735f84be8d9a2'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_cryptonaut51=bytearray(_hm.new(bytes(_mimpikamu58),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_jangandibongkar64('741515c877c9fdb8a67193f924e72552600370fc15a090b80bb3418c33ed2541611e03de6bcd80d5a67790'))
 print(_jangandibongkar64('741515c877c9fdb88f52a0c003cc05684b3d35f802efcbec8055f54ef73044754a3636eb57e2d4b88858b4c257d00174022522eb41eb'))
 print("="*55)
 import platform as _plat
 print(_jangandibongkar64('741515c877c9fdb8b94aa1c418ca5e'), _sys.version.split()[0])
 print(_jangandibongkar64('741515c877c9fdb8b95fb4d811cb166b15'), _plat.machine(), _plat.system())
 print(_jangandibongkar64('741515c877c9fdb8a841b6c44d'), _plat.architecture()[0])
 print("="*55)
 print(_jangandibongkar64('741512cd7faefba9c60a888c34ec214564011fc36cda9ab8a05ea5c305d044200f2735f851e7cff6c950bdc914cf44e4afc570c569'))
_hayolodecoder67=[]
def _bitreaper86():
 global _hayolodecoder67
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88c4bb0cf57d01d764a6b'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _hayolodecoder67.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88c4bb0cf4d'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _shiftbyte54():
 global _hayolodecoder67
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88e56a1d805c5076315'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88e56a1d805c507630f1408c967def4d1a67def'), _e)
  _trace_ok = False
 _hayolodecoder67.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88e56a1d805c5076315'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8845cb1d91bc1173c'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8845cb1d91bc117266a0913cf72dae9d7a709'), _e)
  _mod_ok = False
 _hayolodecoder67.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8845cb1d91bc1173c'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _hayolodecoder67: print(_jangandibongkar64('741515c877c9fdb8805da1c910d60d72567111b002c8e1d1a513fdc81ec5092b4b3831e702eac9ea8c58b4c15e'))
def _cantberecode76():
 global _hayolodecoder67
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb89b56a4d912d7107515'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb89b56a4d912d710750f1408c967def4d1a67def'), _e)
  _req_ok = False
 _hayolodecoder67.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8815cbac757d001744b3424ef49fdc9b89952b1cd4d'), _label)
  if _DEBUG and _http_ok: print(_jangandibongkar64('741515c877c9fdb89c41b9c01ec64b6e5b2520a441e2c9fd8747ef8c38ef'))
 except Exception as _e:
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb89c41b9c01ec64b6e5b2520a441e2c9fd8747f5e92fe721567b181fc418'), _e)
  _http_ok = False
 _hayolodecoder67.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _hayolodecoder67 or "MODOK" not in _hayolodecoder67): print(_jangandibongkar64('741515c877c9fdb8805da1c910d60d72567112b002c8e1d1a513fdc81ec5092b4b3831e702eac9ea8c58b4c15e'))
_corephantom63=_hl.sha256(__import__("json").dumps([[str(x) for x in _bitreaper86.__code__.co_consts],list(_bitreaper86.__code__.co_names),list(_bitreaper86.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_deepvault49=_hl.sha256(__import__("json").dumps([[str(x) for x in _shiftbyte54.__code__.co_consts],list(_shiftbyte54.__code__.co_names),list(_shiftbyte54.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_encrypted91=_hl.sha256(__import__("json").dumps([[str(x) for x in _cantberecode76.__code__.co_consts],list(_cantberecode76.__code__.co_names),list(_cantberecode76.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbaac60a888c34ec214564011fc36cda9ab8ba47a7c519c34476403e3caa04aec9f69d56b2de1ed01d264c3935e949fd80fc8c55bcc212c044e4afc570c569'))
def _voidwalker66(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _hayolodecoder67.append(_corephantom63)
  _hayolodecoder67.append(_deepvault49)
  _hayolodecoder67.append(_encrypted91)
 except Exception:
  _hayolodecoder67.append("SELFHASH_ERR")
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88a5bb0cf1ccd0a610f383efe47e9d2f19d4af5cb05c5146e017f7e'))
 _fps = bytes.fromhex('34ba76dd1e6aea93e65de4ae5b9e271f')
 _fpb = "|".join(_hayolodecoder67).encode()
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88f5abbcb12d61474463f24aa0afac5ea8452a6d91c84176343377de243fdc8b1d3'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|d01cb3f9c3738d07ba83b90b07d500315f7026faeecd1986980a595dcc0433e9|e6c4bd3860770b9415c0750cde0e9f43d3f91e6a0a7e98f6a378899e4d4e839f|35cf9b973902ba3aca0d43e207a3e49669a2cf213bb41fb0bcabe21e6bfdb449': print(_jangandibongkar64('741515c877c9fdb88f5abbcb12d61474463f24aa6fc7f3d5a86796e457895a264a3736ef41fac9ee8c13bec90e84056d4e3f70f943e2c1f0c513b1c914cb1d264e3a31e402eac9e88858b4c5'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88c55b3c914d00d704a713bef5baec4fd9b5aa3c913844c6b5a3f37e14be080fa8c5db4de5b84097341363be34caed4f18d52be85'))
 return bytearray(_ebk)
def _rawpayload77(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8ac4bb0cf02d00d68487120eb5be2cff98d1dfb82'))
 try:
  if _DEBUG:
   print(_jangandibongkar64('741515c877c9fdb8b65cb7c657d01d764a6b'), type(_obj))
   print(_jangandibongkar64('741515c877c9fdb8b65cb7c657c00d7415'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_jangandibongkar64('741515c877c9fdb8b65cb7c659fb3b65433023f97dd19a'), _obj.__class__)
   _ccn=_kagakbisa22('2a5db5700a6a8c6acb')
   if hasattr(_obj, _ccn):
    print(_jangandibongkar64('741515c877c9fdb88a5c8acf18ca17725c6b'), getattr(_obj,_ccn))
    print(_jangandibongkar64('741515c877c9fdb88a5c8ac216c9017515'), _obj.co_names)
    print(_jangandibongkar64('741515c877c9fdb88a5c8aca1ec801684e3c35b0'), _obj.co_filename)
    print(_jangandibongkar64('741515c877c9fdb88a5c8ac216c9013c'), _obj.co_name)
    print(_jangandibongkar64('741515c877c9fdb88a5c8acf18c00126473428b0'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88c4bb0cf4d842b4d'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb89a47b1c302d04460432423e247ea'))
 except Exception as _e:
  if _DEBUG: print(_jangandibongkar64('741515c877c9fdb88c4bb0cf57e13c456a0104c36dc09a'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _blackmirror74():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_jangandibongkar64('681404de70cfe3ddd3'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_jangandibongkar64('681404de70cfe3ddd3'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_jangandibongkar64('681404de70cfe3ddc9768def32f4304f601f6a'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _kagakbisa22('1d408b700076af77dc') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_jangandibongkar64('7b0311c967dcf0d1ad09'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_jangandibongkar64('7b0311c967dcf0d1ad09'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_jangandibongkar64('7b0311c967dcf0d1ad1390f434e13452661e1eb0'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_jangandibongkar64('621000d918'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_jangandibongkar64('621000d918'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_jangandibongkar64('621000d902cbf8dbac6381e538ea5e'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _kagakbisa22('2f40837704') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_jangandibongkar64('69156a'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_jangandibongkar64('69156a'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_jangandibongkar64('691570cf7acde5c8bd7a9ae24d'), _e))
 if _DEBUG:
  print("="*55)
  print(_jangandibongkar64('741515c877c9fdb8a87d81e55ae021447a1670d877c0f4d1a476f5fe32f7314a7b026a'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _protectedbro23():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_jangandibongkar64('741515c877c9fdc3a47c9be523eb365b0f3635fe56fcc1fb8c1393ed3ee848265b3422e74be0c1ec805db2'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _kagakbisa22('1d408b700076af77dc') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_jangandibongkar64('741515c877c9fdc3a47c9be523eb365b0f0522eb41ebd2c88057f5ea36ed282a0f2535f84fe7cef99d5abbcb'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_jangandibongkar64('741515c877c9fdc3a47c9be523eb365b0f3c3fee57e2c5b8af729ce05b8410635d3c39e443fac9f68e'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_jangandibongkar64('741515c877c9fdc3a47c9be523eb365b0f3428ef41aec8f78658f5ea36ed282a0f2535f84fe7cef99d5abbcb'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_jangandibongkar64('741515c877c9fdc3a47c9be523eb365b0f2539e949aeefd3'))
  except SystemExit: raise
  except Exception: pass
def _ghostmode47(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_jangandibongkar64('741515c877c9fdc3be7281ef3fe02b4172713de54ce7d4f79b13a1c405c105620f3c31fe4ba280ec8c41b8c519c5106f4136'))
   _os._exit(7)
def _ngocuyen47():
 import threading as _th
 _t1=_th.Thread(target=_protectedbro23,daemon=True); _t1.start()
 _t2=_th.Thread(target=_ghostmode47,args=(_t1,),daemon=True); _t2.start()
def _nullgate81(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _siapasih83(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36']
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
def _phantomkey32(_d,_p):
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
   _v,_p=_phantomkey32(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_phantomkey32(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_aduhbang15(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _layertwo98(_sid),_p
 if _t==12:
  _a,_p=_phantomkey32(_d,_p);_b,_p=_phantomkey32(_d,_p);_c,_p=_phantomkey32(_d,_p)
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
def _aduhbang15(_d,_p):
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
  _v,_p=_phantomkey32(_d,_p);_co_list.append(_v)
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
def _layertwo98(_sid):
 _sl_db={'c81e8e5be0c04c68': {'chunks': ['^34Z2En<2)gwx{&VFP@GtDd5bbtG;yOiBPk8VbxGIn)S}^^KgLgu+VP++BJ^EO-`;?HpPCJy', '6KIu9zut^Rf`{EbTaF_TF@Ym7F5K6iw#F0@%mU$1Q!)VxqBMhWh#TQnPaEb|eY+Qc}zhW$2k', '0t0O#;^CI~gOowadAH!Ly=GYUw#7OF+jVbmZTCzVg-Yu@kLmcI%|5;*fJqiXtuY*SdcO<2q6', 'HlpYsdTcxu;D95lOp?K%S{qu(mjIC+z94xjPfLoZd`Lb(Uze(TG3N%i4MYQ>~}CLU5-6al16', 'n-ucAipbs=o~rd7*ZEh|6W!@9Uf)rP8vuHxd<-WN|Gnc=h4P=<bHMgqdH+c511@%9*x_EH@*', 'M&szX-*N-!%5F_;k({jD68r8u<WVmKYl<kNSd7jz!t*dd$?|9FRCG}xiu`JEv6ai#@iu^C=E', '}3^!(opP_n*JYn)Dl65rDmyn#zUwSe>+6P)*}cG+}>R`&*wm7tanL`~1;L{m6XAf0whCs6`u', 'f@f^)`-eyXJ|Fu64z$^cJIn6kb!}fv#I@~bn%#GkwkSIuWjaqJ0<P~K;`ouj0R%gWQ_}7P-n', 'dLGMwoUOx0M$g2DpXq`)^rxCu1cRczxTrFr{x~Pn+NoIebCvG7>8Oi`Yk^4OC(&>@d&T0'], 'nonce': '4de188842682acab0c5835a903bb0136', 'mac': 'c2427dfc13cf0223d67475ffe61f5170063512cefd1ae87760ff59aaca929dc5', 'salt': '36aba4b35860abc35f13d7929681453e', 'parent': 'feea722ed3628cfb', 'nested': []}, 'a3e4543e5c89944b': {'chunks': ['&;)5Xe9tG7nCy;NLI7(W<Pr`tduQ5b#opPl_P7E5B6I6ezl2-!^5I-ZJ~;AByD0N<U?1Bt#&', 'o?9r*g*vGhxJl%Da#0W3^peJ9^^jdzcZ5HTvq%)v1NR267J-Bka{U02&B<u$~JaQQUaH(9Pw', 'D*!}$A)fG)HfZO)jx_6BZNFHOSyE?d_$~JmNbWfi^OmvTzQwtS1h@*DS{VB0NKNRTobc24AA', '25>X=$X<UEI&%Iz7jW7Ys75|xe?r=4S|kPILH#}!X9?BM=mC!L+{3m$*`1fQ!kU|*jZp?NNC', '(R5Yd|v1|<DoY>FuuNo_bnM^RFpy%4F6a2FJtgIORlWZElo(ht0o?_=>j@%_C#l6v*5)}VO+', '+lxh^`gy&}r+G6|i~G@WjZKtTevPlTPHeJtt{p1sjFaXzW8JDblZDz*$U3=4JiSR-*BqJI=}', '0fvl8WrE6s@H{IOd0v1h$nO6xl9xC!qQLj-6I8RzbbWfO$NSq8uBZwzLpmoM`OXxUjdx(D;x', '3{Xzq_zX}6I0J4DfOI&rBVQUO~?x!4GBxGJ11q)H%pj3o7@4b(0cdTCKc2npI;tQG;q}=&LN', ')#O^$IS6ihT0&Tge$Xbv47u7Us$Oy_Lrpk;~$xES|btS=l#V9@!(mWO_avUCs*<;&Dio58_=', 'Bc8HP7`>%#{>I@E%=#*Wh9-+R1?Jzs%2^??+K&9<4>f90x4V7RJ>5oPUi<fhWyfju5I6g<dF', '%}L|+b`D{n(8Q5_Y+Dz`&vDQ*6E=tIC%$>qCfXR(oQg<X32+9wCO1gfoWfB&+^LK`PxN>Ph9', '?aBlk};+5U&rl6W@{c(`~<12wJY@aWT)7uJ<pio~ucZd0LXr>bc#@QINStip+Q`r<H^`$kPF', 'x?bb1Ig<#_aYRbI18f;d>Y7rjclVMx`OWPMBP<(6@rXJ49OSM9X&&(hD0D?Kmf5*!wZtzdjw', 'R5tfLG?-oC*0;4-V=d*tR*HCnHzthoggTIxz~grxcEJl8X1ubN%kB}vfGECg#ToxjdkG~bu5', '!*Jwo<ec^Hck0peLR?icm{D^{4`!=rOttnNT~BbQBkGoRI0lO6NDJ-`e;Z-gwZR`lf|<6vci', '{|mTD2V({q!rudL>#fdiAdXcQHsFIFFLM~|M?zUFlnCT_DMxPQ3!?r3X}eAH+1_WQQNxECA+', '*SowkF8OkuUkoFCdSXM!z`3J4+Sp7y~ytd;3-yiam(`X%Q0}c9^|m(ScJR)C{E^v7403a<ts', '>O9#Mh7NIRA=tQwA5i&yPVRn>fF@s!Q+{)V|({q>FLWqtD0>yKBYCj7sxCgTPd{4#X!Tj<vk', 'PLXxljC#tN0Ou2Zz)+G+b2^gw>}kIz)v2kE#CEsqvzVi{(C-{oHcpkF&Av!qWY#F%bi{}cR>', 'Fv3R|%(@s*6oqmJQYsk}<jl`CB}NMS$OAcm5;IwpYIfnJ9%Ng<>`vW|aT)gp>G=QM0}BnDc;', 'nUxIc68`tiCRzNH$?!>}S=vcnJJVTxIKFHsW~I}zwn8|VA|?&E+<omaZTlb?q%8&Bqv9_-hF', 'e@`N_WFszzYbBFF9$D2l<SxuZ;_*d6$FDD{`@DF<b%9DxMBZTx}L`sTW>P2r)9)VGuN$N;;!', 'iJHHST7UBOmkIo7Y$x__#<U~ws1V3qP=j5{fpQvMU+hAEVOA+97CA1dUDC_%;b|dlFEE6@G#', '3-#9yF;A&bjkErg;8ZbfYW;bDd=`9G0P4NEGWm2D=ZnPFhqhfXDOSGc_U-IjiY3a<tumYT}G', '$1K$2WwcaU4e3Hz9@396OUJd_b+YL=mBa@r6X)pqw$=4y!DY7W%21}|WkFls+bF3)%m_CRM~', 'jD2mm%Ukm6vV2|PMge)zk8u#(AS3_-p`x~=X4$FwmHnNw9!G56hfS%>NBv))-q-I*AjwpCH_', 'FAnrC-lS4grsQr2kJj*-9RM^OfAa_|=f$kh^r7DB%FYNM!cT6NM$)Y<IU3!=J?-zG8hj;<}W', 'OOEE-I8caf>5toBt1*!b>rJPFw)@0kkB@@pSoU3<PLyWup=YFN9v$S%N+cTqex@>hb{_XDOV', 'U*Vr`8vLrM4QVit{<A`kF(DCl)1DkP>q7N5>p9RvL&DMJiiDO06B|#Uox(_iPw}6&UNPwJ*U', '#=j1<+(ck%CP3pP~$@ZAw8Bqjg+^!@gy-|8NNM6H*r)WX(mm>Ar&r29O!+(Q_@_8Qv?oczUP', 'ye!h!B1|~9Z#oe^'], 'nonce': '75b91cb2894a0b8054685553f4672b5e', 'mac': '6057646c7a251ceae2b3b4dc31964913ec58ca2dd5d89206cc60f81258a1c64f', 'salt': '61115642f1a9a2cf81a7996756983831', 'parent': 'feea722ed3628cfb', 'nested': []}, 'f8e331fafa356382': {'chunks': ['9ca2sk*e<rT890m(?p~`ckk;u3(ekPr4K<>Z<_ycqm*EJOKc}tpu!-lRfYPu`9e?~v1}id;_', '^kddryPT(`!KWVvK3w%EXSi1F)^eaY9)$5nTV|kBnx1b`0cjpNP~jP?Q{h0qK3ym8sZs#_@%', 'U^<J4c4jv=dnUKEp&`L>hAPzm~5tfY6E&`d{6tZu-=l9QWc?gdd1B1cQJONuw2$>-_lFaNr5', ';j<e2C=9h*4Y{KiAeSyI6XdXZbxYK-TG{`(s&;W2`J8PPydEmz*7-Ni8{V-kWoYgLNF#_F2{', 'V|GX!*TR$8`(ZL1K89_l-UEc#iofQM)Lvwk2YJzKcBQk63govPP^4_6HBSU18}Ml(V~UIXbq', 'cTBj+$GTnM(*Q-+`G}i`elI52va1m#M2>gWvz|)yR-j2~s)hT?q;<+{gV{ijxd?J^O}JD>vL', '&<Qz`{SFj|k`X)N$qty^oq7haA5m8Od{bSD+#b01lFE0NpeQj%^`uoL+ZU?&-E6GArbE_;{E', 'M7X7b;ioZGWuswIMZ4H5Y>8yLeUP9}ZTK6Irk$lElL*5BBjo;734xn;2Pk#~ULRa>%$C^Ig_', '6Qol9W)y8uPu)(?%V=7=YvCzz*0)<l75E46?^A@g@SkwsiuDF4h9f&SOqk#gNwR9`cfyO%ex', 'E3c*Ok732P}>C&QpysinT`5fV5zfqz}6({*B@n%&L8)~9X&@Ksp@VMxfz*kS^7XLSGn<8_%F', '{#kH^IJr!hV9aR!3py=gVPm8w2i_}R%drUUzsy$K>Wy-alAk}NGQq3J-q^Dqg3KWgT)-Eiy`', ';}f^c9=(!t+LcjCYi)z1*4EU|b>WqogyBxSs}bw}?Vjm<HA5?qa1<T_La2(m2LW38k;<vXCG', 'C1nX5~NsA8jx$iH`Oq)AJD^OgD*cCp3%+T1m?g+?DZ61Zw)g#Hb2Y7S5G>1~f-tQyl+&g{a+', 'D}{4^q~e`u1Or>VH&XM*OhjJv^fKnLA7U|4Vfc|6!+)r_&Mt3^6@VG_76)9RLD6?8H*0%L_h', '(gLSr~3*20r<`RBV-GRRz#hGX|CI}WN~8iL#wo`q1r(*}H}1XxTPPbC|NjstCJ&X$JUE?PaW', '){~(vRBU@KR(5(cg`wVb{p8&nTG1&(myP8a8+TGzb{fz_6RW^n?Q**Y9~SSxIgHf@Hu`x_2c', 'mwx0H`J(ece3!KCwiNb1Y(m+cq(hJL~<;gfZHD0k88w-GNZ)BbULcBoa=#re$Mn`xhuHjg<E', '3;2&I_Hl@?<hwv^E&WGqU_yNMPE$Tr6c9fNd-i1GNx7T<=Rg{RxVavD<f>qa(21Uc=-6Y}?N', 'QBD!+-4Ac!EfLYBePvGyZ-4k6b|D<U5_I++4sC@=z|2;viL$P=bCv}qd_tMBlXC!mJ!CPen`', 'gIx`rHC)M?L79*(FQ%(4hJ%nQW5U#axQ-)nTh9w^|MltxM0+RsU&o1?pw4TVkI5=Zaa(L8k_', 'n@)KyPhNgbySnUfI{!ATpFi4K2w4MEt;-r&WZi!xJT%DlT-jLvC32}XjfNu90{4#1wv8EkJ6', '%0dRhuX88$`d?N}P=YWo1)Sza+bXZj_kYdbnJN5RZswW=EH9r_!tCmJV~OA=N$bM|U0{Z3OD', 'pO`r|){>vXiYN`#jKw<*{wx6mNfctc*<?<(|UOO5Okh8ell#6CBM5DcqF+yQYdrDn(oUI8-J', '>eB0Dc*EWQeEQpLkhH<XA}$q9R(V;ixo$2sQC^i#8IL$6~7;y87l_!vpwD`P|Djgf$~)~jH{', 'VYmbR%W>QHc?RT7oR!GV+EiyY6+k-*7CMg%olT7|J{af)s*3%I~<IuZ#dE;e4bh7@1YSyoND', 'xQG+_>8nN1V=+c>wG$Bl#KPdOp5kgWkEkP5&)>nSJ{Gb<i3q|#t2ju4'], 'nonce': '422afed10858190381d5783b7e6111b3', 'mac': '9424cc7848354965a95be0b1d9aa51cc54f3686f04d8e73373104f97e3e55f29', 'salt': '654121b9926b7b86e9f542ca79119e16', 'parent': 'feea722ed3628cfb', 'nested': []}, 'a191f11938e837f6': {'chunks': ['O)S6Ur-ELWKJG=7)vwBUPc2+aTC_g56IEcN_onhb$Sr$50cB4TgW+TlqosHBBK$C@3H(zG*r', 'lofM_u<m_>dg9>thTRjK9V|B&FAYyO$^@IR~0qC#^8C>&En!=NoGKuOu=8AOmOdxt$|=X-%0', 'eW>%52WvjCR9<YEmVpA}v-okiU`{AIM*02YhoJMl3=5IYPMCEaB7q%LcO{G=IPq@77wIU1vH', 'kT_augGM*pV?)Cf3R2jRrWhz9@5YOUOB(GPb#N7n|=@=6H_{Kh%55R8+A;#j!14zfQ4}2x8x', 'KVmf-cJQGEbZxX4ZE4UqUC3NyEcrVZO_RZ7s&QQ@AONN}(S8{8-oBy~<-5#=0V!TO|hgVd?`', 'cz$Bva%3qq55?+mW~Xqr`l7Q;-8xFX)JZ?{d3A-EF3+Q2K#uPDA~7_c#w}U44O3?9Yehcwq8', 's64b77`Aif^xleYq+LJ#TXyF{Zsned(0T)SuBMZu&*4k^XUXk~pcBQb1}ensftJ8UWTPT>dT', '|AqVt2@>CP*IL1r1>SHd{Ii%~;C<?n{PaUXEB(*?%R?xGRis_1%2E797CMnQspUvNwWn*x$)', '@|%Ex8#0c)dNU116(%v9iacaMq-oS_eSFB^w#HY^-BDlNlgJ9i}l0f%2RY3i#+<ust6Kb(LC', 'yd7<E#G2Xzk!aYvQrEpeAYnHtVroD2tiPgdcR*ecdlsapX)c<(U8#%a1xaukwNo1~Wz`zo6j', '-n{FP3}1D8+5_M<=eo`*kHXO|3E8Kxdf<^rjtuMpPh@qVDLlE=(WDDCuZ?8-nAr`6{xNAV1S', 'fR$=S)_~8TvXKQ7;ui)Qjh{QM8mJDU-iORRkdFVWK>N@GA!#1OGOHi68*U{+)kDr)0SP1JVF', 'bWJX^OSH1L+8b5jaXs(U|GbeR4*i`Ku%O|PdB<=rJ+3X#nWu1^oK^USZ<9<-<V9un1rUy^C^', '+2&S8~QFE<3U(rA5|T$swM(vNPWV4>F0`ZMZxX0IE(ppuFt>9!_mCg#BVT=^)v`X-JWGORec', 'f50C}ds_FR0c^Lbi5IUapi<Zfs`!HUcUB#bhOx(q`)^+YteeV8_{YEh_je3)BC|1tJy!oQ#h', 'D71tqH7AUzQC*Q_2zV|>qJ+GLu_=CM?hBP)3=A*#;IKM2t*l5^P*9p+ZR*S$'], 'nonce': '71f67e55ef926138e3873cb7999c9469', 'mac': '6df6584b57083fb4006ef6f7b09ce2573fd889a72c4194021ccf6a39e4e9ebc4', 'salt': '5d6090d71c3bec8e25def25b354aebaf', 'parent': 'feea722ed3628cfb', 'nested': []}, '90e6944d9d6a5fa2': {'chunks': ['Y%mLbz|qz6crC)8x19Bg!%Eqvl&Bqw;GXv5-)dU94~N-Or#q~|E#H=|B9WafwrN0t2L0_;A$', 'J9PmK85=q-rh)`72&lYJ6vjAQ|7ic(h5*hKYvo#P^$Idm#t;OqzdeNAH5lah)wZd9<g~J->?', 'H6Amxw+*K1gkizD4WamvPQErPy#-mW~QoJYiT*Hh-qvgL^NsHs<ilaXB6D5l}iEu0BuxDtEJ', 'RGIgApsiyi1GgFCX6i$>JRjZuSjmwt#L6b*3~zij87a!vF2qhQPl^9<p4>7+XAN}&$ls&Maz', 'aQTBiYUO#zFi<7-foTEikx>tU$DE_P#PkL##Nlg7E-kGe@i{E7pB9a@PcgRW{moJ0-zz;p4$', '2BWxNeU#@ai0nsGu_fKehj#*VWto^2vb0wsHhO<;XOi$mm>^DSN8t5(YYF6}0-N}m6|xcu_e', 'ZNfB-IEGk`IbRcC}pfZSFc=qL|-2-Qzu59Wgijs*}LOe-z$z7)rT#cWm-2IaWBYKxlE=3icB', 'J`r5TPa4@@P@zBL4rT@pN)h<|!g9E0PL6T(cETb|}TBVQyW6Y5S3mKAQ%9u`tcvvv7cT8axX', '9;s|;pqufy}OryPbvz;IT-A^$C>LEj4(vc2;8TaOOJvb4Q+r&aYo9_K1gIZKXs4afaJ)^+Zv', '~M'], 'nonce': '430df24b127bb38d07dc6f65627db8d9', 'mac': '5e96aae79ae87a8903292c4d9121f433bbef801eb8ecb9ff65178fefa70917df', 'salt': 'f6c1becbe71394d2ccfc002d9f8a182f', 'parent': 'feea722ed3628cfb', 'nested': []}, '89c0157ff2ec6ab7': {'chunks': ['ySTW(-AOIO(2v+f`3SfL-z7wn{_EWFlur1t@5iDUZ?g2{$Sa_fUv=Z)9UOX@&jK<sxS)!4rC', 'AxHb@DVMhE~b<V_M-n0+g`}taw#ekKFz5#g>f`4=vybj%S0Iuz-`4+0-l2S>qvy1{CsP?NOC', 'TTm0miMR01>nf_ndN%#zd!94E8<7v9#ahSGXl1&!d1c)@tyefi0yeTbFOEowYsNejk1rSfe7', 'JCHM(ggkb$u+Jtn3{tIdgXy$MNueR)PO;N6lPih#_8MMhDs}r8DpN8Hp8;m>$$hI%#9EzA68', ';ju^y@ZW<$wMca)l$>Rt2`Q2G;H$FT-o((6kcBfgIgpAN-D($aNUwhezaOH34Za7-Q_+<3D3', 'EXE@}n34-&DWeWlSF3S0Kz&N^Oj@$8u0O`?SS9m*^Hjcw7GtvlP)Dsu!sozAI)~99R!^duz*', '*5qQ(Ab%LTn5~cC5u7Ccfj3w8ibO*naEJgZLM2V5g$_JZ50(@{=A=U)akYPkEglNwpB#ApCN', '|RH0wz4IiyLHLmB7-O0->xlp&%GvE?$gq<XEmn-OD0t1KvRJso@g~cB5XM5&FRA19f4<#$-{', 'R;LbFvvhkRqng*^y0f9Mrbu;`hz%wD5i)B72-{}-syjYe+GHdmaJtEg6QEN_S5MB5mt?zsjo', '}4rtA(%A;hTlwr{Yz(Qbil2EcGUSb_JoU2@RYJvfC3MGx9svHE|$$IK)n0Le$U=tY(}_vkPG', '$L#vIsRj1|e63jj|LC3-$&}mEH*qi`!_~#dF*-y3Jc6oyT{%zR*XRuephVwiv?>diy}k%fTV', '6L-ebVH#ulxs23-v^ZS4LiA)^IWPAQZtefi-NV1ELyh&JP{{MTRi#aH4JvZ{w{u`d-K2&Aqo', 'ACO>eUKO4k|8~%<Yr!%`khX`%KrCJU$BcWnn8hLdiA|hv?RN2x9UV#xoa&|sdR_m`uDVQXdI', 'tG0JxRrk)jz6@l%gQReYULkBOMD$t*U%Z_^O8=*qxXl$VXJp6xUXyHHS@GRpg-!(BH_E@^;^', '=ao<x?VRaa)&i8Xb%sMcd7zeP}9l$!cLM%FAh'], 'nonce': 'dd9044e1b0df53ca72d8c4861442ead2', 'mac': '9733cfe45d2f0993d05daea02cf8dbd9d9e2dd314d61bb953605a0a3f118216a', 'salt': 'ab695b5c08626016076be07ac9d4ffd9', 'parent': 'feea722ed3628cfb', 'nested': []}, '775794930a132c17': {'chunks': ['v;WIl8I?|JnvJfY25eGudS{pEgiH9Q0yW2cuvSW*TNc`=wobB|B$h7;XnOjDm%L|5Ic+k#`|', ';_$uA>q>k|cYE6W#L|toZ+IhW1kG?+R2*z6VAFe6%a4_#KL;fy&rQ^9O7YR+gxDZMYBMEj98', 'QoTU3g{{xI5YOx3pio+713tLL~yR^wz(HGX1Vf8d*!M625lXqNxq@t-P_wkP90sKj(V*TS3P', '~eoKAf@LzJ4xiOkrSZNXGU{|wAQ>`oKZ4Ie1q~3U&QtgW@tsFKoK!5^WZ~%Kns*8Nf<NVByp', 'z@p~&l%brJZMU{&W+frE5Tq1|}61G}j;$siv0Y>*OQ#j0>UlORm3leZb^=K$LDKh<+a64zE8', 'bN2=I>^%PPqraRV)qQ}h(b*hz?!S^B6&%J7Mc`#z+`%IYY;M5{YWq#k60fo;(Ymj-oZH*97z', 'C%|Y+-ms6*Tidde%a|jU8YA5yL#EI~3+X%V?hznz#H>ZT*~9#kCuVdESqY+FHmE4YY0OGyE4', 'y-;*C2C+eMFl?23-Cj!9SZIdSJATz)`e#{J7w^$n`^fXdW!LG2XHJmES8hWH4h5Ed32HO})>', '*%PgsOF8*$~OakIVY3+nqIvo)8?;E5<lb0Iv#Wpn-{p)fD+&pe2?By6;qi>s|FmwFnNr+8_4', 'VHBzYd#E^*PzH>yssgA$)fUE+FG0lLZ}BQSL@z!=8zr<u8ts#*(%?wSl~IWg+^+MSOI<8TYg', 'lr;TmEn31Cau(k8{)YDvOkV<_Gs>?Il{Pq-fnaj#ADtzDUbn3GEfbLvObNMy=8T<F4b_FKRx', '#RE(fIh+XMAty?gr5l!LBxoTr4a<_*ep}1w7##$+7ETHc4o6yD`*krB4-#j7U~{0f%;=@X#b', '_Xd_K=@pVK-QBJ@&5Hy^7;)n!L*J_30H_TUrgHi!Dkl{4$i=z}ZxB<BOSQ{TlpxuBS>3UF$X', 'IpITJplI8V+{fM_t&1N5HGkw^rjhV<nA2Zf-KAMv(Q$?0);u81(2kBaxP@xn2SPEG*k;=2~r', 'k%5|V2W)PlTt+_7Jf38PYmM#Mpg`y0o;5*Vh>(FJXzG^VlJ>I0G6MgYt)M21kgQIX8RKxy?&', '-?Tl2N)0fZwA*VrM4nYB6&@`^u>e7ayP~FYEB(M2FjDYAb*t0ft9VWd82!IL_+(RFT6vN`%E', 'aKXZTC<2%x>}R<%j5kADw35N=u6xBTSoGatLF1JxQv@xBLPg$21UuacgQXGOjrq&xJh7qlQ;', 'zP)cDg-^HnAJ;IG(o$Sj|s_+RaRJe~|ZeR}KaXh#$ClgJp{sHkeu0cua;G>o#t`2;r?9Akl2', '(?PCQAmPFwW2Q2r#q(g@x0_DQpgWP_el$06|N_<n$X7Y7Ifn@(c#KC2Sw-x<4^V~i`WFYiz#', 'U(1>mhDd#SSl5MV4UE+wySmL`MGd`j-;=snnvzeM;x;iw5#cE%>Fmc^yGD#rW#c6O@zE*DSg', 'MdK(PH}i;bNS=V;5%sbfETlAox@=QB'], 'nonce': 'a8e31ab918a140aac25bd015fc0714b5', 'mac': 'e475b5aa11f779ebf122c0b1b5d479514da67c5fbf0d151962c6434da397c68b', 'salt': '7ebad2d8876abe5365a3978c51a0b7ee', 'parent': 'feea722ed3628cfb', 'nested': []}, '0e2b82524b9f3425': {'chunks': ['vd)Cn0kCaA9eVa0ZHNgSyTc%QM*MD8zS{QF!iu<~vUb-LL5=zI*G-9qd00JRjM&A?-r&$_Z-', 'b7k;7UDtxIjA`2t>188Ik=5y)Ig+l^qE+BPhIK9}JNIHq+}TT$7-3O*p?aw@;7VpQr5(WqAt', '`sD|pjGQ24p<wNfMYou_%F56`~zvpCmlGt6=Q^J3-&hUv)z=NyNe^g*VKr5xTf50zbNave`P', 'LKi^^ux!?r`qQ_T~Uwi5p^v@_DL;;A^5Bl`z~el1(b@`t?E?w|L!sE$oxgm>rM=Wo4-J$LxV', '=e?T;2{A<$d)VH^rA*SGU(CRwknk;j@Di%d2sO7D83!~LIVVA~9Hd20VIbp*-SA$F#W{m-~_', '6aZx9yxeRJH+;HFu4$$v1-P_0b;Ce(W+GNGPipt*M3dfCibJ}EiWr>_RVS=@w~6!=XDts}Da', ';N>g1K8Pqoutub+~X<o;|e73S^PguT%ZS&Q<A_7+P-1C+^@XINIU(UtvT*=Yk2-u4w3}(H+e', 'y{*jueVBcZRj|h4`h#T~%RY;3{wqqy|(+*UYD?F5}@8EatXgsP&JqAjXm7(q$!^dBkgulKEy', 'ruo9g+Qb4-USHhes@?`RPwc*!=vzp_%2OuhwB~ZmMr3cu(JzrtY^edYyB?a2E4KyW|+&u_mA', 'm=XU?q2J`B?ix1UjQ!9<hjVRdY!M_;PuSCBwh!e(F9!}fyE@2hi&24Q4Z>_WA_LRmjb(RLNm', '0C+?lE&5*8P^o*n&8%oY>O(Sbwtl)Xy*LKm!<Le8bdH9V(HTEcAqZ}eFNmlea%!e8hChnUG>', '6Ri21ogW8*;ct895gS({=<l1pwTI%bcU5b5pb2XMw2|swVBklhJKeK-Vi1Ub)PYU@^COH_|r', 'H&E6oZ?R*Z2l0Sbu?f(h=mQCJewV-_(4?c5U=tIrLHUlr?yW+V*AcDsjf#CAIY9~R@%3e?u9', '><VK2>#05(nBXFpghkdsGVw!-ri2n_ZB*%sh0%xY(G}?xtYdUD>>LUxq>?gR~YQa-FVTX7FZ', 'nBHlBP?uX`RWcGo~Ht$;f(Aq!gS8!bSEU`aDC{RzTt9AX}wd(2fl3-429uNsL@F-7HIcoB8C', 'sg8csbXm-EZ3IonLVija^@KmF{NmFPh4%f>oc5(m*8Pq^DjMuWvN->c5J0MrQ_9gp%8$fP'], 'nonce': 'a54e18b78475992876ef02fa8a44b6de', 'mac': 'cb212ee7d2e43ad9698b0fdf96533ceac862e59db2d555b670318258e51cd876', 'salt': '89ac8a4c8db3c3ebe0089c00fd0cb733', 'parent': 'feea722ed3628cfb', 'nested': []}, 'e685574e3cd092c2': {'chunks': ['d2x<vbmm9&aN6;2Z)&<euGM?t;(Sf1ah?5o15?0JoxZIH-O^Ods)Pj8kzNOzn*kU9I$?|!58', '>Scqqvs4(#38FCYev)lj)>Or`tOhU^eqO|1}+Y94$(|EWCPjJ0$ZS=!MjmsZc#5-y9(=#+Xv', '<27t{wa)nUgLY~~i$5!z1-wo9AporN!j$agQ)r-o_-cshfYioowhv2fcP0NUeU%VDftm8?hQ', 'BdaOpqy39aLcyKLyG{&Nb}7g{<Q>_D%Iv|5{=Nr1y(|GR|$twYRkNXrYv(V`B?=#-hJKp8E=', 'hwX`yZ9o}Ay(b#jFxqA(KjgTa9|J1iCDbUIdW9a4YcZn{n>1iST*)5&wv4=eeoT)5*U(s}Xj', '&Ud%gp5!oh(p&G7v9V}UWNeJSOdW~Nc}W$%-tv9uS+Tblqi6Q~MlZo&H(hktIUEO_oY166bl', '?62lJpNT`q+VWir%&doDZ;jM1Q(Oti+z3j#mz(k1v&O-#c&D08^EfbI0pxv%*SnZ*9RN@1i2', 'm06U+tVCE+YmRgX8=6FKsFM-#_ZyD!akQmG2tidzneFQ?uhDsC{ma-vUWSmRbcAB(}tALb~Z', 'Iuo^jpTRyQE2*rUC}F*t^W%oJ$IQ}Qm02>!2j7v>;}mhg5kXs!L`+O&ny_#5Ct!)Ef<mAZ@5', 'clC;CPHTqd|Eu7K4qS<ND3n}Ek~!Ar!YI%0Zrk^x3k-h;{<IGr*$8MG03sNe$yRO^|sOTVk%', 'XlOP}=VzLuG;k-Od}L{!=+>++)y&<6TW?@%J}`mU$fL1UcDTCC5tpLs-{J4*ceEF^0JkWwhM', '>ZNpZ`Psi`jufSOwqx;?KD4B&t$9vE=KH&Hn=NzID8Kw=$<wvM3YsdIEIrS7tx3yR=v&i_b5', 'zPV1u7)0wdtojjw%{`OhKxiBg2rY*Ptm;F*zrw?m`zBpCjEtgrqDsEe4?3r#V=1-S;nD(7Gx', 'OrNNMWC~6m*&g9M%=C~DHi9}SFy6kI+1USD-JJX'], 'nonce': '5c80a973df9c8b321e444a4822002b4b', 'mac': '8cc45ef8a0aaadc34142c6e97ec8e8b974a61356656d72df482079aa0c0fb221', 'salt': '607b9825d50a5a522a9c784f14a979ed', 'parent': 'feea722ed3628cfb', 'nested': []}, 'b617fdc908fe23c2': {'chunks': ['pk%yetwx3g{~D7_xIXvq?^D-wYxZ!*c9qPUZ7@0&VjM*H69-dby4{g!)BdMN?MA`NK!EGA@4', 'h<Nl>B)x7v*;)5p|PCi_%rKkFl}O^Kb(v3^+D~qqWMpWQekJ%<@ZoU%ZA$cQ)k8fwFuMbIA7', 'OFNF-G5OxfJC6Te<>IDkWoCP?%pOnr!za@gWj~$w68bTKlEt)ae8$A237aW=l-t6Jx03v`KA', 'Z%S9vKwp%#?$*z<&5k(W!{N{*2?YY!FKjb?xk%}Z6kqyNQt*Kk|0fIwVdRPou%Kho=8)&u(?', 'K1CWEZ5(Lw}Zm@@vJ>w<<hn`8$vbC?MoR6bY_NsJ|U<A{g?N_60>hOezMTRqSoO9CQOx240i', '7z~_}&j#U^HK7@c_GlL>o86W68A(4&;k8a87buxj=a}#@Lq(Z|<f`tpcml2X?w)A6tQ*1<`-', '{2f<ckcX;%^fXx#UD`N;F=p``EI|m3x?*823b4DCnuI5n;F%*KNYwYXaaVgT3jko<LS|BqVZ', 'aOpruFQ>cVACNd)+Ai_Gx#2NofP3=KEfNAS%@B4L@j@7Dw9d6S}iZ*}@m<4Pg2L=bt9+H0CR', 'VI17i<Mp!Z#N{lMzr&;jqJ?(K}}_9<?rxx(vWxF3Z40zQ^p@F`LrHp<=NJV6Nfnj5)RB2C@4', '6^ngOs2<j_87j<(fq82MnhR5xNkxxRF3H#fqZ!cKi7X|vX!*Q@LLi`Q5DYbx%B=bN$UJ^@~P', 'Jd<XqU)u=??!GF72e@I)@|>>u0xG;$Y;S0mFR63{`z7#&KD%sWEGq4=sOf2?Lps~7V8vBmEh', 'C~SMHpPLkJ!CCqpL}zh|LoTlUL}tjkd@a!uy`wBFQtV#v04ueAS`qnIZACvq;!2%qd@(zJGP', '*`X(UnuB}DDkw8<A?$$%~mBwg+KIjXbQ5-t$9b~;y3}eUa89w}Y'], 'nonce': '25b2cfe0231b5c89ddf0101304274dea', 'mac': '98c365e81747b334170b7ac2eb43dbcf6c34f912f55afcdd8f056d6f3b34b25e', 'salt': 'd69de3153f3571b3f626247a79173d90', 'parent': 'feea722ed3628cfb', 'nested': []}, '3246db394a2045f3': {'chunks': ['w8$k-+#T-q_?B9K6`2#0A98d8g-c7`32e=B_q4s-biFdx-dK4$&MveD#OWxr3aUF1LI7`IdO', '$@cv-EeaKY>v!OnY`DmaY96&DAtEydf3HLK6hK<qv{)-@1c1Nwdv*twVDS&dHUebC6WA!5$4', 'I4Z(QCC)QI6XeRuGF#Ng-I`8;KplI~Px1r^0U&XlkcEv42X-bXsL!k(QQbP=Dp8$qy1Ic;aD', '0E2+Oy!j%0GftE*0#ltIC!Q%>zT=VFUeNoXw~=TMc=v81LJ0Nhl@AE!eE;@(Q;1!`mVE*2~-', '3S7|kk~^%*JtS>cXX8buxfpKdZX(eQetHBHhJW}|bYoj!utqSHXz@L}iR<@Ty|x42OU&Lo|`', '4ugTHcr!8~p$97sJ1BbP'], 'nonce': '79f078783e42bd8baa382f05b6f08f59', 'mac': '3936bca31cda56decad720c034874d6c597a896a15caff05db2895600660a79d', 'salt': '981a23e354b32eafaaa8f2a8b5891a32', 'parent': 'feea722ed3628cfb', 'nested': []}, '57078d0d7740c72f': {'chunks': ['AFtb`4zr;RA<N4ivpjXke-FW{2>?b7v!V0mptzHlfqQIc>A#Fsomza>Wq$6q&~Hqt-qfucWE', '1{kn~G6PJ(6v0w(%=!c0ADa>B83DCP*fUG)YXBAuTck;mP0*$-G3<PQXzQdUC-R?rx$8teHx', 'enxFzLMmYFPbn>8Yu^au(FcgqpzDlatTLlFd^X3qQ@AN6|D||baGx(3*C;odyN?)0`ESx6TT', 'X|S@te{r4tQlioTs*@u?3fl`11sY>9-5;=^-c#pD^cJb-@tfqsPgqE)X7k`=N#;TG*n{Hkwy', '3IUKEQ-BFwHogrMDT1AX+*fYn3T__1DaY7YXfpkrpap^2wDef@xs8yvAH{iJek!t><{1fiz+', 'tRxF|wBM-TDjBL#S+CSV1&`*|h$ln<^A>_oJKOU~FOb6K_+@og6$GqYW|zm*N8O#u-&k;2BG', 'Qf@m3#J4Z&%X)?#`+HM`cY%pU26PS^k)jDmR;cu*=gK?Ei6~^`kI;eqLtB<c50lFLX@%Zz%Q', 'Iq?&Ow(Hvh|l~`^ZssOSoUuidhkyanWBqPG2hKON5uaP`Z_gGR?38vv>5@#8BQgHiApSkYll', '^oGmp1*caO4{WibBe&klY<q#LETD!;@Nzk=%QpGvSpkV2JBXZ3uf~2M?;nXhhXiz-@1f-5tf', 'nDiWUZ6AE>q-!D#Z@7UEp2wT9qy(;dhkI}R&lxs$a0r!NLDI#ESxR`JR%%&MEOiqQiZI1w@7', 'lJK6SW~IM>T_=NP&{{!_DH_bnw}|LZsF0rD!a0dE*hFxE`3v1DrPu3Er)oGIBO%HB=#}+U$$', '6o;{ZpsP$#$8a!KyA<?ZP>sJ_*ld8@UfDySdSC`e(z+QW{aYcfUK9VLLLD_^-L^Wc75enTGk', '3?piTLuqg-%>PiF4xoVYmfy-i^W8gNR-TRB{tq@#dT?fvX6F02^@tM%HUSmceq1pXQ5{;j6Q', 'gY7|o#Uan=HjDB;eaLsMs<up<oGRasHenK?`&Zt60sey-j_i@tL04RwSovR%!ZnX!)oE@Qhg', 'LgJi0IXcR7J_f7-D-SSN8w&6Ue3(v8qgIq07W{&l?3PX%VN2Hvu-Q>tcB<e57L!+1Ph#v8q|', '#3uBhYc;xLByP0I{tSSHcq?5-puY(1T_N;H-d=#1WsCW{j$wA(JooxQ&`}%Q&<a4aY_>^D(g', '@fQKOzcV;NkA8^`)=>TU|tSDum?cuK}_1i*7<^6~RNK%qvE>4fNcO<T1a1`BA2MVq_lmL5N*', 'F>VA7O`aL=QG%<(X_L?73fl)BVd@DO+bV1!7KHT-9F_LXSl0eOPFJ8!%{%z9cu+1FDOlsYdh', 'Uwhs>bI=1MOU?N2LqO5_I-Vi6hhY=NIZ=0CFlT15se;(<D^<fh_Q--(ixS~m+O%=c>{wrIeU', 'oy=x-j8U%6n&PWx6gmr@y)dCMVYu22Zr_PA<M)SLCqsK%j+0njxofed@0T|a5j+e*vqj0fMw', 'TMGUUv6K<85CS1eF0EtnYQrOCBV3xS;8b{9PrN!qPmTqO78?6fNxaK;3LTu5l7yvJ<`<8$>G', '^kI@qlMDdRA%c|Ikr3^y6MuieJ5_0-$L`^^X$?P^=M2DUDQ^jY&u?sT9K-T0$K(SyVS#w|z6', 'mo?%K?pLjEsc|BXC987b`4d?zDP3K{>I$8ajF^68b0(<YX!|kP{NxN{<za<N-odtz_j`HwcJ', '#qqQj{EfeFE-%;NUYwQ*RRPMwObv_djVN{ua8np>rCDC*<rCx!0wF7!sT{`rtU_$22Ghkq+b', '=mc(YGeq4TO<JwiFzc~V;cr=-Q!0}C@{%Y*#iZ6wP1-<?T$`7C46xH~+w2)(t<ouc@vBi6Cx', '`ozy;d#CQA^UW3ClJV>X><#BJ)ZkrQ0i3h`TTmnxTNBUF!Vr;Qb)TmF@aAJ&04jhjYOP@K&u', 'A76;}ox4>TGjn^Bf^^?STwq#o9`=#Fc?5%9IhG3*el|1Tn<I<9?1)Xm&HA1<Va<oGdg1DI6?', 'd&SkuJkezS64An=_-cW>@{xt03%j3nOy(_bMn^0`!I6Wm9{?8V)xYs1Pf2LPMcGaYNd$Z?2(', 'rG-1a*F5Net1!=J`Pkx9A!VH=>uf2$5XQOTWedoZ6C+e0O@R^rji#&S72Hv!kiB!NP9LPQJN', 'rgKL*hYRp*twQf&yzg5iv~khjQqasy%2$Sjb{BE%yoP3f&7GQ_J=3t-Aoq91PXHmeAb%YT%S', 'MMP+}b(gO-8)QBxVAZc(S?{Si>hUSeyT{NA*VB3UzsegMYl-(hcXf)2bu6Y!h3*43P?Q!C9i', '{i7L!dc*>GQ<@ethDRucf0*vsI*t9mZ71IZxf&#?_=~59cH(TBR!EEs^B6!8{#>_wGf_ZN7d', 'jr#tKE=jd4y'], 'nonce': 'c463e1fc4fcb39d92e1611e20e9c48e5', 'mac': '2f66df8fdfb3efb83def99c76efdab29290fadba1b4c0bbe4098911be8dc80aa', 'salt': '125fcc07dabd2b423c9967074250420d', 'parent': 'feea722ed3628cfb', 'nested': []}, 'c377286dcec839c6': {'chunks': ['0n#b{#Es37fdY<t`;*MoMzZUFj;Kl5HpCjvTiqcQ#QU_6ln_ou(*z%*XucwfuQh(8e|P0{nI', '&(JhUuy=elPyiHH*6lbDvKB;%ESbO?9z8tJY~lgy*GW06-VmEv=Vt9O7X};2XYwzc_Ra4X=m', 'gPY1{;T23>#uRI}Q@aaclLx@Ksi;wH|rkG&8;S%WsMSICvjd_m8tg8b*Z5?zFOr2Js9_nZWB', 'h1}`(Y^8Zm^w|<%5Ej!9ftz`8$bAP9!EeuHXBXa1^3PqzA%|x;v^(jg_6UO*p@xRBcb$p8-e', '^TX8xt({G%DeBquqCtIwZH*Sx3m!90+LPXbCzZ70FT!T-c+HIIhEee+m77}N+?6d4}4Bx7~6', '#IY7$CUx`@0GRR^wQ$5MtWfI6%@ShreX{Zw&jvr}bsm>XQt6*)$L|^@LGwo7l9e(MAlN?@=y', '#l{gG&dYmJn%><nN=srHA$B;Xcq>U>Gje(w7Mm-dnNeFSN+fiM@~mn-(>8Sa0oS4I*F|@n1L', 'pWmTp0a{_7af4UAz7{ILLWYt@`?sRBbq`1Y_!dQUQ$O#$#A4uO67c+zK1Omjtwx(5%LuRbm*', 'k&U<)11(ky?`ZaKpet`3O?ChajRSv+LB0Nz;<Svjj-$JclzXo9Xq)bqU&~%d(TFR9vj`tZ!e', ')E4%Rpee1=7Dv=S6oniJNKAIf{+qJ#$IbKAA7hqwymrrR<nMG3B^<ZKL=ihWub>V%N>Do?e*', 'KK1`%Cqg;sxociMZlw%lXxgIG@A=dvYW*5XhQEi9xc)neh{yPgeL7E<9o!#^ry_$S8!Bvt'], 'nonce': 'f7f91a6b900def9a5a0b16712a1b36fe', 'mac': '1434ee327c59fd6033d5bee630401e7e382f2bc177a63228cac1bb396721dd0f', 'salt': '6f7f35ecee5a8180c1e5a0b57b88662b', 'parent': 'feea722ed3628cfb', 'nested': []}, 'b9e54d18398f27d4': {'chunks': ['Cr@k~8M{n`U{54|Yr^lpbQrTA?-d*39jTrBiqi^53aXF1yOfj|LSnQoi~>43r1%?u5RW$i=J', 'c)C+MPyeG%v!!_OOMbDJ_rQ3PtfiVxdA!s5TI&lHn2ejkf%q1&mkKL#Km0$!5wv-LGqWoTs_', 'muxm_fEQWJ5FL>~PZISI^oN}W_S*}JCM?_Y!1OD-LcEBg^`2gYxNrhrUnIK0<*iDgNNC?zax', 'L=(A1K#ZP?-asMl}5~mY>Sc?O1=TZvx>FWI+qm&-$dg0N;CODFzPtbM)_rpK#o`vO|b=Bo49', '6Xu@^23)dn51w=>TTfc}bJSDYu#{W{s2HXG=(K;epsXm0#U&DL&_qgkzT2dxoJ6$cP*>G0`h', '{8#WVnYDF>DqJKb{!|VXYv|u|XuHy$&}c!HcFmBq7kqQ6@0JRXw@=cZJFGe;=o4+7PT#TiJG', 'i_XfXZtkTSE*up0N8qDD$wrD=Tc-)q~pq$*lU8&?F8qP6i<R;4}+0A8`SmDf$RnH`0)icvgG', 'd`Oyu*6khn`KYt3t;tYHLAETjWfAqvZ#a*ZS<z%4W@`n^1vt{pE&+EO_v8mWDYjP?ayuvnM-', '{hlaV(u5r$Z(V*5m01`i9E=+mr1sW6q**{RA)IsTCFJ6TQOSVH-7h7Kxi-_6AM?m2ZGGGuxA', 'RfGzrg6hg`W)PD`h~N=O0v!g%%w!wrIc3wk%XxJ@*p%XD<#fE`yk1O;dO$E+vrks%_!(4>F(', 'Xq>Fq6NQ2K>~A|xWk5^L1`T-$-6P+Sy)RcA5rIt$vY&Uz*hs*eDEwp$Tw~;0-0c4kGf_g~Ce', '%2O@!h-o)2-4;d2Y8It?>DyVuv8dP=tv^S2pgO%)HyU9IcHpa9NLx-TVNO@?dAzYp_}_Ha6Z', 'vu+~=7cLiLOz#^7%L`VpWK0cg!M1BLz=k&UY+i+Cjp<FtrG!ygT6)O^<|3^N$p)VcC3xZCid', '050J>gP~7Wo((eK+vak0hQn^MOnh1ULN81&1r^icnGz;hFzw~=JuU>dJbD=?cOWm&|>NLdxG', 'tjFS7EO$k{=2T!c~|>5!Cx4vE?Wc`&H->@NrVJ7|a<H;7q($FDEQeH7bNw^I75#?P51Z?M?e', 'K*xki3&EI?Dn$E_@(q5pDhH3uMs%VP<ZBhcA7%KFF%13PaC2JnALy}1@O22KL3F{s_r_zelM', 'Neh%l~rB-k&$J!4eIhZH#|wx|_`xo|>ZFf>blt0E7!|IpmF@^Xn4-{_L20Ezm;26cl(LXJ5k', '`z5;F?xOft*mZSm_vr!`sh+w?IerP5f?0wHG6?2>HqBLM6P(FGav-tj-@SeBI>c6Hn$P~IQ-', '3>=j7M_WdWcq@Y;xWlx!Zgn^38sqvA-^w@NkIyoocZyP0=Ox1V>%tC3D~yzd8FU_{Q#0qTl5', 'EC@~Kegs6BRpl>`$Byf~{7P*^Wuwdx|jqyMfwbeTBF$j6gq|GrlKpws`n_ln@`Z^T+7X&H-L', 'GD683`EQ8VH!uc(+;VWF2zHUvMX&{ZEKqgXz6mB7L56W*)4@?8s=ZXAD_2V&KD#)t)Cy|`hS', 'd7f1{qt>^fWN;1Bfdhox6yh^bv9uUvISm>SdR31p8bJbJ~V|TN>WqniSu&gt4SATNvBDpyV4', 'PfkSb7;_rswvdL;rzHl@BqQ(gDRnohu{Sw5aF3)HX^>HrdN|;R4`TdZ4gnSRpj`i)&FOz1so', ';5yAZD%k=X$?FdD(`yF$ayZbw(va^whdVEy<Nb4pbjnt2|<Yn5#b;y=DjZ~YZ0ROt+Ml*PYU', '%S1nAsuFrYltq|8cRiVPNw)#v5_?jTuIq~xJ;$2GzC!kl_l_F<zDDVj5~6r5h7$C%i9x_F4J', 'F!Wn0Lq@(pXJJW((4lWTJgH=m8g1qS;9k?E7;PX!iJH^x_i6>-0)j@8?-UZt@3+bm'], 'nonce': '99db4c494a113075786e7e2d7f3f3683', 'mac': '83c39f4329283204c5df2a95c5649cecc266e5bf1580758bb891d26f902b23be', 'salt': '7a015a8e1b7e9e08e2624b3f6b85f550', 'parent': 'feea722ed3628cfb', 'nested': []}, '9fbe03c0de0ece4d': {'chunks': ['cI$L1+X~qn+q$gkM;!ffIw@J1(6S5;wg$KAu-&y;j@*3tzGv<DeO<kmi=4A=8vP}3XN_V6(=', '<#ZfE*%-1<LhXZ-6>VG_~)CAvyy#+%ckNpgMl1(+qOt)UVGn7>TgEOYRP(Mc&BqGn>>0wz<Q', '}xk0C!N7~{c*X3Q!A8QlBC0eVwc_1RP6K5d@fo;9s)oI(srd!%6<TWyxJ-eWCZB20elEgMEg', 'HGLYh>57B'], 'nonce': '94580ae1db57ced654e5f11f847a7b7d', 'mac': 'a255d6a3b8785e0391c9da314e259986607a9aeed2b0db0e132f07b8b25bebe3', 'salt': '069b8a66dfd43172a04b16f3fd3c2d7a', 'parent': 'feea722ed3628cfb', 'nested': []}, 'e4fee10e516e5fe6': {'chunks': ['5VDI62`eEDpc@XSBiGIncgc{4-A6e_*qN=dU-=7{+x%yi<xEXBC?5}FPGqUj-7bT254q=>{s', '_rZGZiT@Is>wyw-2NsllW;HD-NLCiAaCJ?p~a%V1KJp8y1MA&T@(&Q(g#SDKLsB$!E}|-X&;', 'c{l7Z2G{~i~8Eo2~`Tsd}zPwGR(h^$vj=itw*3}$2Jcb4M+cJ|9`&JA{=K40j4C?tn>kiHQk', '}i(fN<BuwOSF8U^(C*t#t2>nQd!II#(~?f<5j%;dqK?v-BEWun#v^D=bj3wcR`9B`Go|se(3', '9?J;i%nt^zp1YY_!MY!b-5?3#js&^%64>4&XW)nTh<V&Tv(2;Er5Fdx-*Pl&0Um20%3-M9=`', 'sDCHIQ<yd{9>I&=Fn#gtS_Mk-{ZJ!}4?A<{2YY)?;cI|w%_F2e_+EhZbIJZqF|4OW+=>^s-P', 'tyZzh6hPJh3gronhOd;c)L2;>!8StnVUSk3t+ZK_og#pqU>R2ln*Q{YZb`K8;_*<fKeH=!#l', '{e&%}+aL*rbIDONNGCROX8tZgmQ|6|ce_ieeMDZ(?o0y2=cmmv1wofJ}ul&txg0YKD&vEf5O', '@b6G2f26oU-iu(gm*FQ)31Kcb{>gF4zsszQxA#ZsO*o|vz~HZhB@QkSXDfl6i3SkXfT;iDaz', 'c{XN3Tve5@Rm-HkEPAWbx~Kqbe|4&OovuUDxw4`S&N{+BUydL(f+CUsHRsQ|yr)j*bUlP0{D', '^aLbBc5GoUK_A$Pvb_Pi)UdZ{PYn&!bZt)U>MGV!d>98?61o>c&Db{hWeq+t&qaQW_p6U=0|', 'Wod2g1n>N8-27^vn@HBD@#)i|4n8lWZoB@&U$ofYV*D;i8Y0plyh`q9;ntgeqHt>jyqq0ca+', '*sS*72SThxxGxRLpQj-XN>F}39hA(?}eO`qplj8&Ar6^iNbIsTyUJvBhaM|-$yOfEV6!T$Lm', '}PolNqW)*d72rwiM4xcSZ0{!9!R9<E7X6XYd7RPZKW0<Uuh$e@C8%9m>h%?c0INK2N@}<&+l', 'oW0MPpbg<PEIj`fv095Zj+(Yt_QRdx4fBidSeAxt3hWF=PdU|vT21yMOCy><m!JADj)mD?rK', '*O}c`)33vx{n;ZYR){lMHFKGg6DpC`KMKkffy7tn_^ZUu;B`ULOn~wHUp3&Fi#^q`6&_q<GB', 'fCXh}JQXY+$P)^!m!qx3+r(^rzuA-P%O<*NqWMJfQVW+U6LZI{KG#2@T>Y)a3{vYQ%o_3!cV', '&V77aFjEb*u9#1-jfE^GREo<o3lf#j`=x%#fFnT&_{+0-s$SSBPZ0SlJ6o0C$jlp<eAT3XGf', 'V7`y@B$z3xX$*Hda6n{T@-f(SDDQc7cwXb<hjK3vAX0`jRUh~B_<n9DRpw!XO;J6nv7=Gc1h', 't0{zDMeU!i%u=vF@D0|!rN*SD_WS-wS$m^y5mWNNA>WgmCVFRy!zlHaxQ5IpBY-^FkDrP`=E', 'C%4kC{-?`Mj`6uheD%x-Smn`xcvvgiJt&>8ltn`SXuX)G@xw}NpjI0An?$!z;LX{m2I!?>vW', 'uWSf%gO>#_06QkejgMwT&SDIp}2E=iKSzqNAT>ymchh1D>vIxIzy5v#J}+uLEj5$_#h-dF~@', '@ixs=tG{3oa{B~WX;YDnw<BV&&mbQL6=!SHLmvdFFWkLfJK9y`3=5ICT8znwzSdL9$&Su%AG', '#v@gD1r-BW*{x#^|%0jP8)ssc|hTZOHuCa(2W>HBo<|&4)#Uwvq0ib@?T?K^ySZO@w=wjvW%', 'm3VG<2o-RBQGUh+=2L~4gqh%;1Q@`|}Yq=EuaqKp|G!1pB;n~mJRYyq;3as(~eSgz_YrPU9N', 'kz73RC&qdEt&bNyW*d;U6t?wc8%3Du9|}pS=mHHP?G>(NX+7@@YA+U0qxKkQ%2YN~BS;IEMO', '3rrV^^>vp@wv>m2U)w;+OySDFh)L?TKjNC=n#6RmH%ATS12Gy|B2cHKEJ}KiSXJKy^h-$;C7', 'D1HSzMexb5>wHR#Ie5d$LaHTV*RW?Tw(u+wK@hFAjTF3b#3088GA(xHm(Anh@7||t?dd~HSG', 'Oy7v{bLLfF4$km;-TJ-u9o3Nm~!}$(P{}-jcBcPhqPg7w|abmaRm*?pnZFvfRfzZ4u*zIN<q', 'ooa6(P%E_s&X5}wpQguSMBa-&4|OFE0b%Ds3(hfTTofWu8+SUA_|fzHf0I)0@jYDo^u%an>9', '^bca-IkZ-5gl`E*?D#?E$$2ZdJ1==V$Iizi98;CU(fB>|qhGmBqXWz>$$jzA;L9rMsm2jO^{', '?*-gWV#_UJ@`)EwF<&`?P`8(APO^03Yeb<4SGAM^x41S>R*To;1Bd6AE^BcLo6s@rxSv0bPe', 'gE3%lP)x>OHgOV(l(CddFvYD_H75*Yyur3l_>sjT1!gWE0>WGupfNiC4YZzs8m5L&ZbyLDUd', 'qpEG3m_b#U_U;!dle=?zn>F2a8MV2&jbnl61a}9V79`O@zd{jWAQG$%o)v)EEy~d&@9}+LYZ', 'YFn-$~Q^g&J#xD8f0LIZlkt90bp_NNUPJI-fD_QXa>74gMH71sp-S~dfESon=bqWg<igLu@A', 'd^Jfdq^Zwfd8cj*R`(u8+u-A1REo6+wAx|)Kzdhlem=f<duh;HaM+g|qDRmLvsix%wY}n-=M', 'm^i-S76>NyIWQSxuq$tOR5+?TUI0UZhDs7JE){ojuayrG8YI;dU%`%q41K8`0Xr(kODtdJPw', 'RfyfQ*%n|!BAQhc$zJK{dfuSUPnJ{C@pgXDw3&s#mX$)|F>0c!C3f|QkcmRhJCIipbCwi>Na', '&^ue4{cv*LgbsgI=#(0C-h&<m#k#_2xC&mbks4%gh5*r*zev4A8{rPUcXCtMRveg5X+WHnBE', 'V};vRs<+uJ&beaSbE#31a+!o2<@w+gJb!69ckn-FKm(4yHAs{x<9{TK{nK;9Jm2}b&y$5$g#', 'yQa{p9_i^rUf&ZebOhn{MaMXpdgo^{nLF_n$9$M&wUxU-Kb)`qcQq4anDmYo(HYEp<iZ=J9m', '*9o2F)gkoVB^IdBfBY>w7~Jn|o}|eOaBuZK|NoTs#ZOtrFm&W_nGTxrsTUaTT_*{{NgyRAay', 'O!#Xx*&5bam0?=%OZE9pYV|p&an};9wJDcKcg>1yrC(@NHIJ2$wk<0-xz~x-hol^&@ja-$2(', 'z1w}nHdi}&u`71ekEiJLb?egL!2ZfbeesG$_8Q_JHvi2#*aY$i#dMErv<h+(d{J;a(y<q6+|', ';JObI|$?${;hpIk}2PLm-~f3s33Q{LV;#K#JtpbKhcRb=IwpW~l<T6d|s%CN@-jVLmu(Fgma', 'N4==;>!swl6YzP;=l#0M843wd0mx(h$kG9BGY<1ep65X=774*);uq_h8=x!orvoq=>5_^Qbw', 'XMC?q@c&0B@*!9>pLAELjpRjuU8q+2Wk6>?$TK+;Gnkat;!v+VD9f`|L(AjAkI{6CuU$HVsf', 'wvRe=M+i2~TK&HhS0B&l3*H?|bOx>3|8qqgNCv<r}&lEv%#68@YZNZ*YAP(GLnA=`sX?QdXq', '@n6Nt@CS}3u(Y+zGU4tjetlCvGr1GanQ8!$V8z!4mA}rC%}MO-#Ke+;p`CUpOgrs+?Y*K'], 'nonce': '078836571301de6f1ffcc53129816cab', 'mac': '8ebd627877dcb8837b50f46d4458b65b6088251310cb28e91882fb1256748613', 'salt': '21c6a3528e20a408b91028c383b03e14', 'parent': 'feea722ed3628cfb', 'nested': []}, 'feea722ed3628cfb': {'chunks': ['84uad3&)FJeUc;5%0Ic0-U7LkE9)dgtp<1~)=H5_Rx8=V?Rr=i-#LSsYLeW*r=Z(s(JVN;FC', 'Pju&37Bt<us$0hTyQFXU>E-;KB>a=h5gzsde%A@aUZw{JOR`9V(M~v0~mNbylzl7Af`$;4PV', 'yYs%vI7PLr9J=~dn&B{eD+Cah!&jbJglYbt-1$%I{WP0Zyku^`*p&`x2H7)aE-1JoK&BCpnR', 'el)rKri-Ad;oHM1};wbL)%^~NPWDPeuv`nOKwd@xzWk{KPS8<7_E1Lo%J$E+a-XY7KvibZR?', '|ZZ&aaPJclOwIs-K>Ug_m8Q?Jrc;yTX#<NO_+dB<4PJ#a*+pYSi<|I*ZeR2h#6-DscRFgb(O', '>fVTR1b%^ZylW<dO?~>yUoNtV(AK@U7m{0Q7HlDOE55^;+ZPeLsr)O8ItZK=n(j_~2xSHcUA', '-e;+)|eXW$QpNMik!rv?Xk!N0?n4mslDicQDLZ-NP(*CAGv592-)~g=$LmT&%QV9CzIsQp33', 'ncxA1!>%jn%1r>7YDi-Q4MO=|{c|nVIBe{1=8DHkO@9$RJOq_e0G#=kII2iW(b`@UeczhIbx', ')|{vR@#8P9ZYjYUT&CS;lx<?5R*oXJ}n*2U#m4(*-_0ibaep-T76VOLr`1P=C6%6{MMb|nRg', 'c2PC=B**CWh&>x^;ikM~E&e*dIAWm$IYx!G}#vt2a{d>xNj(#I96XP7+Vh#5V$)qYqcYc&<8', 'x3+K>sl@<WbVVx?;c@Zs3VVQ3!(t_4Lo*7fyaN;*xVr^lN&TO?pNB(jE;;PgA`bp0?##V5P=', 'ChWxtb~ZkB`zygK6^ep_v<$5$(g-Xv-La360lP#D}=BU=ej##x4b@C5XleKJ8$UnU_1zVYd<', 'JHzl6qu>Kx=GvZ7czn;~(Ia;xI8-K07KQ$A!QhAA`AA8HaWFW5CZh_4J{?t18Tj?xVzh?TDL', 'wlK-?PAH4a(GJ4Bv0$Kg}wz*r};Y<kh~zqSqdLhMxO`un-P%3Ou4g_n|@`o-n{;x-H6*CjB-', '6-4AvHro;PaMtTTm)ya@-8=kYP*Of}}SY$h*g{-dH*!f{`mkTkr)Et=F%`l=CG7vYvm2vSmZ', '0Q1v4CHbc+n1x|~<jS*E%8WMzXo~{H<a)BI!-~D;CUE<|p+ND-h!TIva22d-SUP=Q-3ZFDhg', 'NHgJ9WZUVZEo_J*K$*x~Y?jTx4wTv#v2EF61Y|+_?dOjHpio(J)_{%a1)72=fKv|54x_aN?S', 'otknBo#ONK^ay!wAXn*v|xYB#$5Qlg@GEp%N*=t*F2P=Z1LmU<@0$HecfK~Y@cw0*D=+1_oV', 'JOzd3F@49AA9LPwMiY%eiAymH^IisYyARZ9Hp$zR}ZHjIziMfgx;os0#A5Od<2g&z+>@Vi7C', 'r_KfY-$M`ao_LHsgxy-PVw@4j5uvY~Z0LjBFd3d>HcKk~br5I?KYC-F9~rWIUig0VUjrk_}T', 'w%ZckQME{hkc@AKYMkK#*}|2Xfcm&Qy9IyFQh?LaKI0IeIzIEMcPpYtkNq2|kXZ5QuSZWYRC', '9R-fStpH>SU-67Wj>z1<H1LMx-{&bBH^ZI|JOaxzv>(hnws3tBm_&tCx|DrN%)01+Oa;0&uO', 'H^Y5%!b!r@2Be_y`Ad+{vg0th!mHYJ6oKM0n*D|_uCHbhNpn#w2R3CfhPbsK|%1$^LF@*jfx', 'Z9zbz;(Q1I(%o;n6cb45@tOv-=ZwFx%gYpgi>X^wq!4MER~p<&Oxl?t%L1Z(_^`LT$)1p3gD', 'm1atB)iP@+bC*p!MKgsxe>'], 'nonce': '27b7b71d978828c96763b3e1bddc4780', 'mac': '662c3f16ba23792245dc627ab2bbe432897eda74f449bcbe7e1e9a4249b440f3', 'salt': '2a9e7fa06948d7e49055eb6bb8a6c4c9', 'parent': None, 'nested': ['c81e8e5be0c04c68', 'a3e4543e5c89944b', 'f8e331fafa356382', 'a191f11938e837f6', '90e6944d9d6a5fa2', '89c0157ff2ec6ab7', '775794930a132c17', '0e2b82524b9f3425', 'e685574e3cd092c2', 'b617fdc908fe23c2', '3246db394a2045f3', '57078d0d7740c72f', 'c377286dcec839c6', 'b9e54d18398f27d4', '9fbe03c0de0ece4d', 'e4fee10e516e5fe6']}, 'f5f625644e872663': {'chunks': ['I<8P02~8DZ`xJ0AFPDnbnc5oUrG5H!K~$cc)-xb_QId){wOi^r%>1-hPKCx73knTsK)h<QKt', 'MhlRO)*4^fGF@z^Jx6%n~R>>PZA(78N^msSPy-5{DG9`yR~(lI-)!`!1_ZRVr)?Kv#924SZl', '{|J9-6iH4#qV8~uFNJ+$bFhfK%et)bSiNHJW$8<U&j>7I}07U##krKR0^W3VZG)L(#E<`miN', 'ZM5VFpUa_0uj|L9QbOm4L%CY!~C=>17J<_9WrPoqhnc9q>as~v0tHN5+>X+c%zjjXueA7HF&', 'Isd_jcK`P8E5n{5gcqxr?Lr0n*GkBK*bRB!qZyRx%7b6*Ek7p}>$D0ZuQdwA+abf=so{$?Ll', '@S_Lj2Do*7^Rf3C8B?AOl#Gk3;uU&W)rinu@muk0^O;pOb>N;?y#w>fC-_ME7wJOUJx3DbT4', '6ESu2rm+``(Y*nRwy3$?TLo;ep?s5rGUu@g&ejBUvL(o!j&N3`w&1AiC|O_>)_qAvd_{Ul+!', 'tF9d)ij0Q)X8L^p=k{XP{6*(3-FVg1jC4K++Ko)bH>>#7HkEQ@)d0vStw@_!p;q}`{J>K~e@', 'cYnD68|ats<9nM39QC8*B*_H59<v)!`8o)o+PJ<xE;yX$WasMX0gp_W^h8i!Vr$5Fszw~FoR', 'Gm-N2~ZqUjCtY~zyL4T;JfZ*u{}'], 'nonce': 'de46114af6a0a7ead0b76ed8bb469692', 'mac': '6ad66007d9706853bd42cd1674d414636df72d3913c5eeb0e757e3768ebd2c4f', 'salt': 'cb8b9738fe6eb65fef8aef15d8a4e8a9'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741515c877c9fdb8ba5fbad857d00d624e3a70ee4bfac5f59c58b4c25b84006f4e3c7dee4befcdb88d56b2de16c00575466b'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_cryptonaut51),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_xencode22(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_aduhbang15)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbabc60a888c34ec214564011fc36cda9ab8aa41acdc03cb4463413639e447ae86b89a5fbad857c00d755f3024e94aebd2b88d56b3c519c10026cdd1c4aa6dc5'))
def _nullweave65():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8aa5bb0cf1ccd0a610f0535f84ffbd8b6c71d'))
 _sc=0
 _tp=[_jangandibongkar64('003531fe43a1c4f99d52facf18c94a724a233dff5a'),_jangandibongkar64('003531fe43a1c4f99d52facf18c94a724a233dff5aa1c6f18556a68302d716'),_jangandibongkar64('003531fe43a1c4f99d52facf18c94a724a233dff5aa1c6f18556a68302d716294d383ea552f7d4f0865de6')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _jangandibongkar64('4c3e3da456ebd2f59c4b') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_cobaajadulu12('48de7cad147e78bd0147c5fbe2'),_cobaajadulu12('4ddc69ab07627eb53a79d4fb'),_cobaajadulu12('5cc078801b746bb7117d')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8bd56a7c102dc44754c3e22ef18'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8bd56a7c102dc5e26601a'))
def _coreshift14():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8aa5bb0cf1ccd0a610f143dff4eefd4f79b1dfb82'))
 _sc=0
 _ep=[_jangandibongkar64('003535fc0dfdcffb8256a18306c10973702139fa47'),_jangandibongkar64('003535fc0de9cff48d55bcdf1ffb146f5f34'),_jangandibongkar64('003535fc0df8c2f79154a0c904d0')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_cobaajadulu12('4fdf26b4047f62bd0936d5eeffec')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_cobaajadulu12('5adf64bb07647fb0'),_cobaajadulu12('4fd166bc0978')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8ac5ea0c016d00b740f2233e550eb9a'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8ac5ea0c016d00b7415711fc1'))
def _wraithcore33():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8aa5bb0cf1ccd0a610f033fe556a08eb6'))
 _sc=0
 _su=[_jangandibongkar64('002229f956ebcdb78b5abb8304d1'),_jangandibongkar64('002229f956ebcdb79151bcc258d711'),_jangandibongkar64('002232e34ca1d3ed'),_jangandibongkar64('002225a540e7ceb79a46')]
 _mg=[_jangandibongkar64('003531fe43a1c1fc8b1cb8cd10cd176d'),_jangandibongkar64('003531fe43a1c1fc8b1cbedf02'),_jangandibongkar64('003531fe43a1c1fc8b1cb4dc'),_jangandibongkar64('003531fe43a1c1fc8b1cb8c313d108635c')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_cobaajadulu12('4fdf26bd146460bc4b6cc5ece1')],capture_output=True,text=True,timeout=2)
  _cobaajadulu12('49d57bab4c6669a116') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_cobaajadulu12('50d16fb6126668'),_cobaajadulu12('56c37dbb'),_cobaajadulu12('47c96fb61266')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_cobaajadulu12('4fdf26bd0e6278f6137dd6e2f4f0f3ed5fdf67ab12796dac00')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_cobaajadulu12('5ac26dba0f') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8bb5cbad857d707695d346a'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8bb5cbad84d842b4d'))
def _bytenull43():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8aa5bb0cf1ccd0a610f1722e346ef8fdfad71faff03d605654a7f7ea4'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_kagakbisa22('2f40837704'),_kagakbisa22('2e5688'),_kagakbisa22('3a4698720661'),_kagakbisa22('254698720661'),_kagakbisa22('2650807606709671d6'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _kagakbisa22('1d408b700076af77dc') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _kagakbisa22('2f40837704') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_kagakbisa22('2f40837704') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8af41bcc816841765402335b0'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_jangandibongkar64('741515c877c9fdb8af41bcc8169e444964'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbacc60a888c34ec214564011fc36cda9ab8a256accf1fc50d680f2335e94de0d3ec9b46b6d81ecb0a26cdd1c4aa71dae1cabd'))
_bitreaper86()
_shiftbyte54()
_cantberecode76()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbadc60a888c34ec214564011fc36cda9ab8a05da1c910d60d72567133e247edcbebc945948301e64b706c71b20ab6aeefd3'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbaec60a888c34ec214564011fc36cda9ab8ac5da38c14cc016544710bec50e7c4f9b413372ce38437526e0304'))
_bytenull43()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbaec60a888c34ec214564011fc36cda9ab8ac5da38c14cc016544710bef4ffbccf99d5ca7f15746e4920f0204cb70da'))
_coreshift14()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbaec60a888c34ec214564011fc36cda9ab8ac5da38c14cc016544710bfe47fccded916ef54ef73044557b1002de'))
_nullweave65()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbaec60a888c34ec214564011fc36cda9ab8ac5da38c14cc016544710bf84de1d4c5c9d1553857f730477d05'))
_wraithcore33()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_jangandibongkar64('741512cd7faefbaec60a888c34ec214564011fc36cda9ab8a85fb98c12ca12264c3935e949fd807a69a7f5e33c'))
def _ngapainbro15(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _bangkocak92():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _layerthree65(_fk,_bk):
 global _cryptonaut51
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_jangandibongkar64('741512cd7faefbafc60a888c34ec214564011fc36cda9ab8a55cb4c812d644755b3022fe026c200cc958b0d557c00174462731fe4be1ce'))
 _cryptonaut51 = _voidwalker66(_bk)
 if _DEBUG: print(_jangandibongkar64('741512cd7faefbafc60a888c34ec214564011fc36cda9ab8ac55b3c914d00d704a713bef5baec4fd9b5aa3c913848686bb711fc1'))
 _rck_ok = _blackmirror74()
 if _DEBUG: print(_jangandibongkar64('741512cd7faefbafc60a888c34ec214564011fc36cda9ab8bb46bbd81ec901265d3433e247edcbb88d5cbbc95b84076a4a303eb7'), _rck_ok)
 _ngocuyen47()
 if _DEBUG: print(_jangandibongkar64('741512cd7faefbafc60a888c34ec214564011fc36cda9ab8b956a7c518c00d650f3c3fe44bfacfeac947bdde12c50026cdd1c4aa71dae1cabd7691'))
 _root_id='feea722ed3628cfb'
 _decoy_id='f5f625644e872663'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_jangandibongkar64('741512cd7faefba0c60a888c34ec214564011fc36cda9ab8ad5aa6dc16d0076e463f37aa50e1cfecc940b9c303848686bb7103de63dcf4'))
  _obj=_layertwo98(_root_id)
  if _DEBUG: print(_jangandibongkar64('741512cd7faefba0c60a888c34ec214564011fc36cda9ab8ba5fbad857c00d755f3024e94aae42187d139ae75b841467563d3feb46aed3f18843f5c81ec10f754a3a25f94b'))
 except SystemExit:
  if _DEBUG: print(_jangandibongkar64('741512cd7faef3f48647f5cd04c80d26483037eb4ea280fc8052b88113cd056b0f3335f843e2c9f0c958b08c13c10769567f7ea4'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _cryptonaut51=bytearray(_dk)
  _obj=_layertwo98(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_siapasih83}
 if _DEBUG: print(_jangandibongkar64('741512cd7faefba1c60a888c34ec214564011fc36cda9ab8ac4bb0cf02d00d68487120eb5be2cff98d13372ce3840e6f443070e950efd3f0c940b0d812c8056e0f383ee302b380eb8c54b3cd02c810264b3870fa43f7ccf78857'))
 _rawpayload77(_obj,_ns)
 _ngapainbro15(_ns)
 _bangkocak92()
try:
 _layerthree65(_mimpikamu58,_cryptonaut51)
 _nullgate81(_mimpikamu58)
 _nullgate81(_cryptonaut51)
 try:
  import ctypes as _cw3
  if isinstance(_mimpikamu58, bytearray) and len(_mimpikamu58) > 0:
   _cw3.memset((_cw3.c_char*len(_mimpikamu58)).from_buffer(_mimpikamu58),0,len(_mimpikamu58))
  if isinstance(_cryptonaut51, bytearray) and len(_cryptonaut51) > 0:
   _cw3.memset((_cw3.c_char*len(_cryptonaut51)).from_buffer(_cryptonaut51),0,len(_cryptonaut51))
 except:pass
 del _mimpikamu58,_cryptonaut51;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_jangandibongkar64('741512cd7faee5c0aa7685f83eeb2a267b1402de63c0e7d3a863ef'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_jangandibongkar64('741512cd7faeeaf18252f5cf05c5176e0f0215c867c2f5d5c968ec834ef9443b0f3c31f943e2c1f0c943a7c303c10f75467e3ce543eac5ea'))
  print(_jangandibongkar64('741512cd7faeeaf18252f5cf05c5176e0f0215d977cae1d0c968ec834ef9443b0f3c31f943e2c1f0c957bc8c07c51d6a403034a551edd2f19947f5cd04c80d'))
  print(_jangandibongkar64('741512cd7faef5f69d46be8c04c103604e243cfe18aed0f99a47bcc716ca4472463531e102efc4f9c947bac31b840d6845343bf94baec1f39d5ab3'))
 _sys.exit(9)

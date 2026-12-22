import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _nullsector95(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _deepvault43(_h):return _nullsector95(_h,"rt",_pk_rt)
def _aduhbang47(_h):return _nullsector95(_h,"sec",_pk_sec)
def _santuyy98(_h):return _nullsector95(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('0ff511cf3d4eb9e30474ac259dc5485dbef25b6e07a8d8742880de18a94debd0')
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
def _driftkey72(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _protectedbro95(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277dd9755e224073eb1601768bfb517f3'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277dd9755e2240704b37b062f809d20a840b8a66cca0d072abc680224d2dc198870b8b869d6144639be674a64d2903da85eb5b169c4140729b8681129969527a009'), _sid)
  _sys.exit(4)
 _ks=bytearray(_driftkey72(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _shiftbyte10():
 _o=bytearray()
 _o+=bytes.fromhex('9b263baa071e07f4')
 _o+=_b64.b85decode('KJu++n*5EZ')
 _o+=bytes.fromhex('1b316fb5d43199e2')
 _o+=_b64.b64decode('+dV+aZ6eXS0=')
 return bytes(_o)
_phantomkey93=[bytes.fromhex(_s) for _s in ['36d46331b4af7023cb5551995213a2c8ed31dcb5da59af2c962ab910c11a0c7d','798db267fc576f1a98cd8e871a5e211ec2be4d2756f3bc6139fb3e6b9c9850ba']]
_stg_lbl=['s1', 's0']
_ngapainbro39=bytearray(_shiftbyte10())
_nggaktembus28=bytes(_ngapainbro39)
for _ki,_ks in enumerate(_phantomkey93):
 _nggaktembus28=_hm.new(_nggaktembus28,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_ngapainbro39=bytearray(_nggaktembus28)
del _nggaktembus28
_pk_rt =_hm.new(bytes(_ngapainbro39),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_ngapainbro39),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_ngapainbro39),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_ngapainbro39),bytes(_ngapainbro39),_hl.sha256).hexdigest()=='912d914b532dfb0c9e0b076a27ab637ff6759f955cea4358d220c22cb9f4acf8'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277dd9755e2240726b8760020939d3ae945fda769c3001d'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_layertwo31=bytearray(_hm.new(bytes(_ngapainbro39),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_deepvault43('9277dd9755e22407029f49361bb1b5008661b8a3378b4907af5d9b430cbbb513877ccb8149e6596a02994a'))
 print(_deepvault43('9277dd9755e224072bbc7a0f3c9a953aad5ffda720c4125324bb2f81c866d427ac54feb475c90d072cb66e0d68869126e447eab463c0'))
 print("="*55)
 import platform as _plat
 print(_deepvault43('9277dd9755e224071da47b0b279cce'), _sys.version.split()[0])
 print(_deepvault43('9277dd9755e224071db16e172e9d8639f3'), _plat.machine(), _plat.system())
 print(_deepvault43('9277dd9755e224070caf6c0b72'), _plat.architecture()[0])
 print("="*55)
 print(_deepvault43('9277da925d85221662e452430bbab1178263d79c4ef1430704b07f0c3a86d472e945fda773cc16496dbe67062b99d4b649a7b89a4b'))
_cipherwall72=[]
def _byteflux69():
 global _cipherwall72
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_deepvault43('9277dd9755e2240728a56a0068868d24ac09'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _cipherwall72.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_deepvault43('9277dd9755e2240728a56a0072'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _cobaajadulu93():
 global _cipherwall72
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_deepvault43('9277dd9755e224072ab87b173a939731f3'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_deepvault43('9277dd9755e224072ab87b173a939731e976c09645f52d6e029335'), _e)
  _trace_ok = False
 _cipherwall72.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_deepvault43('9277dd9755e224072ab87b173a939731f3'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_deepvault43('9277dd9755e2240720b26b162497876e'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_deepvault43('9277dd9755e2240720b26b16249787748c6bdb9050f1306803e7'), _e)
  _mod_ok = False
 _cipherwall72.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_deepvault43('9277dd9755e2240720b26b162497876e'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _cipherwall72: print(_deepvault43('9277dd9755e2240724b37b062f809d20b013d9ef20e3386e01fd270721939979ad5af9b820c1105528b66e0e61'))
def _wraithcore41():
 global _cipherwall72
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_deepvault43('9277dd9755e224073fb87e162d818027f3'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_deepvault43('9277dd9755e224073fb87e162d818027e976c09645f52d6e029335'), _e)
  _req_ok = False
 _cipherwall72.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_deepvault43('9277dd9755e2240725b2600868869126ad56ecb06bd610073dbc6b0272'), _label)
  if _DEBUG and _http_ok: print(_deepvault43('9277dd9755e2240738af630f2190db3cbd47e8fb63c9104223a9354307b9'))
 except Exception as _e:
  if _DEBUG: print(_deepvault43('9277dd9755e2240738af630f2190db3cbd47e8fb63c9104223a92f2610b1b1049d7ad79b3a'), _e)
  _http_ok = False
 _cipherwall72.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _cipherwall72 or "MODOK" not in _cipherwall72): print(_deepvault43('9277dd9755e2240724b37b062f809d20b013daef20e3386e01fd270721939979ad5af9b820c1105528b66e0e61'))
_bytemagic50=_hl.sha256(__import__("json").dumps([[str(x) for x in _byteflux69.__code__.co_consts],list(_byteflux69.__code__.co_names),list(_byteflux69.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_bytenull95=_hl.sha256(__import__("json").dumps([[str(x) for x in _cobaajadulu93.__code__.co_consts],list(_cobaajadulu93.__code__.co_names),list(_cobaajadulu93.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_coreshift62=_hl.sha256(__import__("json").dumps([[str(x) for x in _wraithcore41.__code__.co_consts],list(_wraithcore41.__code__.co_names),list(_wraithcore41.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221562e452430bbab1178263d79c4ef143071ea97d0a2695d424a65cf4f52685104939b8681121868d74aa5bfdb66bd6594328bb660d2d96d4b649a7b89a4b'))
def _zdecode71(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _cipherwall72.append(_bytemagic50)
  _cipherwall72.append(_bytenull95)
  _cipherwall72.append(_coreshift62)
 except Exception:
  _cipherwall72.append("SELFHASH_ERR")
 if _DEBUG: print(_deepvault43('9277dd9755e224072eb56a00239b9a33e95af6a165c20b4e39a42f043a93843ce71db6'))
 _fps = bytes.fromhex('e08b841e3966a78f41602fdee6bc3ff7')
 _fpb = "|".join(_cipherwall72).encode()
 if _DEBUG: print(_deepvault43('9277dd9755e224072bb461042d808426a05decf528d11c5520bc7c1623d28731a555b5bd61d6110e77'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|7bc16e0c662fbd21ff0e7b9ec9b800dff686479ab90163a8023aa07cfd84a738|383907ff3e333c0ffb94094b9e9c13111323d93be16652c57a011b72083a00c4|507b0cd7ab6cc95c16cfeec9f22fabf83972dff1dbeb49e6607696b2574b3d9a': print(_deepvault43('9277dd9755e224072bb461042d808426a05decf54dec2a6a0c894c2b68dfca74ac55feb063d1105128fd640631d2953fa85db8a661c9184f61fd6b062b9d8d74a858f9bb20c110572cb66e0a'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_deepvault43('9277dd9755e2240728bb69062b869d22ac13f3b079851d423fb479062cd2dc39bc5dffbe69cb594528b36e1164d29921a754f3bc6e850d4e29bc644a'))
 return bytearray(_ebk)
def _cryptonaut36(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_deepvault43('9277dd9755e2240708a56a003d869d3aae13e8b479c9164629f3214d'))
 try:
  if _DEBUG:
   print(_deepvault43('9277dd9755e2240712b26d0968868d24ac09'), type(_obj))
   print(_deepvault43('9277dd9755e2240712b26d0968969d26f3'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_deepvault43('9277dd9755e2240712b26d0966adab37a552eba65ffa43'), _obj.__class__)
   _ccn=_aduhbang47('5cf82da61ebd7d6916')
   if hasattr(_obj, _ccn):
    print(_deepvault43('9277dd9755e224072eb25000279c8720ba09'), getattr(_obj,_ccn))
    print(_deepvault43('9277dd9755e224072eb2500d299f9127f3'), _obj.co_names)
    print(_deepvault43('9277dd9755e224072eb25005219e913aa85efdef'), _obj.co_filename)
    print(_deepvault43('9277dd9755e224072eb2500d299f916e'), _obj.co_name)
    print(_deepvault43('9277dd9755e224072eb2500027969174a156e0ef'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_deepvault43('9277dd9755e2240728a56a0072d2bb1f'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_deepvault43('9277dd9755e224073ea96b0c3d86d432a546ebbd65c1'))
 except Exception as _e:
  if _DEBUG: print(_deepvault43('9277dd9755e2240728a56a0068b7ac178c63cc9c4feb43'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _blackmirror68():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_deepvault43('8e76cc8152e43a6277'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_deepvault43('8e76cc8152e43a6277'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_deepvault43('8e76cc8152e43a626d9857200da2a01d867da2'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _aduhbang47('6be513a614a15e7401') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_deepvault43('9d61d99645f7296e09e7'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_deepvault43('9d61d99645f7296e09e7'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_deepvault43('9d61d99645f7296e09fd4a3b0bb7a400807cd6ef'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_deepvault43('8472c8863a'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_deepvault43('8472c8863a'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_deepvault43('8472c88620e02164088d5b2a07bcce'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _aduhbang47('59e51ba110') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_deepvault43('8f77a2'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_deepvault43('8f77a2'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_deepvault43('8f77b89058e63c771994402d72'), _e))
 if _DEBUG:
  print("="*55)
  print(_deepvault43('9277dd9755e224070c935b2a65b6b1169c74b88755eb2d6e00982f310da1a1189d60a2'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _ghostmode67():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_deepvault43('9277dd9755e2247c0092412a1cbda609e954fda174d7184428fd492201bed874bd56eab869cb185324b368'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _aduhbang47('6be513a614a15e7401') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_deepvault43('9277dd9755e2247c0092412a1cbda609e967eab463c00b7724b92f2509bbb878e947fda76dcc174639b46104'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_deepvault43('9277dd9755e2247c0092412a1cbda609e95ef7b175c91c070b9c462f64d28031bb5ef1bb61d110492a'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_deepvault43('9277dd9755e2247c0092412a1cbda609e956e0b06385114822b62f2509bbb878e947fda76dcc174639b46104'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_deepvault43('9277dd9755e2247c0092412a1cbda609e947f1b66b85366c'))
  except SystemExit: raise
  except Exception: pass
def _gilabener43(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_deepvault43('9277dd9755e2247c1a9c5b2000b6bb139413f5ba6ecc0d483ffd7b0b3a979530e95ef9a16989595328af620a2693803da754'))
   _os._exit(7)
def _vaultlock70():
 import threading as _th
 _t1=_th.Thread(target=_ghostmode67,daemon=True); _t1.start()
 _t2=_th.Thread(target=_gilabener43,args=(_t1,),daemon=True); _t2.start()
def _nulldrift48(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _xencode83(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36']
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
def _coreshield37(_d,_p):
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
   _v,_p=_coreshield37(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_coreshield37(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_bangkocak49(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _layerone75(_sid),_p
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
def _bangkocak49(_d,_p):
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
  _v,_p=_coreshield37(_d,_p);_co_list.append(_v)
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
def _layerone75(_sid):
 _sl_db={'402a4b430960423c': {'chunks': ['+yUeMsn>{H;U6#)RlmG+PQ|joxoYk60>`Spe@auVVdskTu6cNMF$~Jr&$WX!1^HtBI3hn*F~', '%8^_*9VTgTaQ6-};Bm^7hMt4=2eN#GPvl!p(c#0PCNR7PRMOrNM$LW7DDsDevN*-sym<&uO-', 'Ggby@xmnm>1dZ0mtAhvq(VY9nXaA|BiWHn=?tmQe?h%3Dmbbs!HnUCEUmgD*X^4oW$CLAE!X', 'r1*KLQLXvvicW-N;+V>>yXd9PX9@UC+*?DoD3tE-U*30Ok0bsG=KlsJiN0<bS79X&p{#0iqG', '?@YJIZ9*Yp1P#ph!4EBrb*{5YXm75%;On=-}atEdRTO47oQRvrY}|JIcnrbH0?fgFkBhZ{S2', 'E2NWyP)noIu0!w?e)ra03OEnjbG+H}q8pN}T!SD<tp;2N*wCcfcyWcy5++M5-TONuf^@!Z#=', 'f0z0reUD<Ljv=T7$A!3ZrPhd6Tq)qVzFWf??v5cL`KdiF7CraGnpQo^e1p32<&kjbX~<zyv1', 'HBkzD;IziHVi5UQ|Wv{`s^GtymZx8AUyFOrXO-PT?B#zkQ>#D)wCKMOI<xom}7dqNutT04lG', '>6fbb9{9eZFQCxBRE*Ou-WdpV5_h!^Fbj0PfsEj<sVOKm%uvZ>zG5kQg>~8$45ev'], 'nonce': '68e20be6fae0b9ebe5196af0df8043f3', 'mac': 'eb8cf825b999032cd5ae1c02f5339c2958d508b70706f58d631544b910284301', 'salt': 'c8c52eb364010680125d48668e38c087', 'parent': 'c8990b747d9bfd16', 'nested': []}, '61c0e37d6c949d53': {'chunks': ['3{a;w6#O}zqzfF1m=Mk#&IP%xMe{5F#pzSc_`9)JYPRgNqlSuqQ%;d$7xA<G&4GMM(Eq1PQ`', '@_5H|^Oe0%|uRDL{fTg$xDESbF(JLCZB9wBjB0&T0nE(5PQbVo+20+D979ZG>|vIe@F7kbgP', 'yg@UX&fuIs_;6gd~gUT7NZ#M(9jJ7H5cGX`;>)V`k56zfx^#y?v$dFHuJ%sih-@@!z>72U~d', 'HlnHHs^rzGS*ingnv<8ezmgbIWrkk7NWTzAs9R5R#Md_u$LTEd}5!q<h7Jh8MwQk1cA8{!^G', '0w?>bx7iC!1xY3C$MXWURx1a43*-G@i)$RoZ%7_e>0htkoeyuo<EoSV>on)@Adn(Vv<t4FT7', '{eOdoH}jtgQuz8oQy%kKx%XE;0P#%LaeU`Kve?sficO<}FnEV%?HILFgFg0%RFp<rvERMZ2~', 'Yrj+}3@qu!<O3-_fVyL=iFhTgj0$Y;~=n0QCptTM!}2{2H!)IV>UA9?X(q?XFggI|T$gSD?~', 'fC1|ruv%H8{R)MR{vMQSj*a8Ew#6Na)_$Q0as{_bHn@yt}Eb?rdzJS%$H;oy0POX$fcJxv~a', 'KlQtRMVE6-U;6ZrPZGqVp*~tY<csS+hIVddCIk@M++m_OzNWp`fYIlD!nF}Nd6<dJo`1@fFu', 't>1_=y)nTWvCrJcU&%~0p0@9JucaA1K7Q>H7IPGxW3!YVo#>k7;*A^P<FNuZARk~<izQNYo8', 'IU5c#9mCjI_AKIkDq#NKrFs(06_FCrG@_zHt^&2LxVwnI7S&9)O~Jk>v%Fg(;WTkEEkm)~>z', 'aI1Fu$J>H8+t(lkh17D-Wb5HUTwAHxsFWdM_R$j!#(QBUFKPBKOX<Oav$F5AbjTWfj8JmW$?', '6mJQvSeUv>Nn_UJDhoiUhVI&0%o-?g2EFfO^jqhcq;5B|BFKYqOwawPy&_fi?fvHVVAu>Q2E', 'qq$1L!Y|@7LxL_NvNwiIy6rDx1A*P<`D#D;?)X-mrQ20KaTxnlDZgz1!BEk?CGby&Bn45_eN', '23CW+keUSWFsX(ObEWgjh!wUNCH?Om)dWB9_%AgL7us{jlCme)i49;#h(pI^NcWp(I|ILh<_', 'FunrlM{q(k3h@Zo+)5Dmk8{vbfI8?iu^Xj8Rig;jaJiQZph%E5+xmK{XU{KUtczq2B=x_872', 'L}9p!K@u*6gL0jUH1*5=~^<J9h$C7lh6;4Boq?q+bn|KkbXggpppb3Q;V8x*EdVGerv-1OR0', '<QpuZ3{QxfrI44;%Cdo%^3s6?u<X_Hm3b6(me1}#lscv8#&SD=}f`@-=y&sJew?6aAk1_26v', 'R(DWcAn$)RS!k;QSb4tNbVmt9LG3Mlr0pKB#H$6yzMWf;sHCUerP)AIW?77^R*Ww_O`2xbGI', 'K>=0r|TAAKc)g~$W~%bouiZddP9H|Io@rkJzrYue*Lt(L^;dCco>Ra`rhv=2IK#%<FnXYEqs', '`I{oTC&i!Snq}yGt?N_AXRidI61WcIL&>UMfZsa3s7I4kEB`gn{pgf5?XT6Y&kZdfS*Ea<9T', '~HoNNxZD8Rjk_k;_a4!|n2e^j-i`9Wtw2okcR_M#e-PuD3!V9yghh=uD>*Z7}=MakVk@RsY;', 'E6PMBzGTGtrm%vr{4=DMr)g8#h3?p&mfR7|;wzC+{ixEi4evAG}^J#RbTPCW(7=-q)Lpx5f0', '<az0lXMY`3`h)`%5YeGtbe=0hdfra3#tF_8^{1pe!n~b&n0x04ZQ+7ko#9J?ALG*{eC;}ivL', 'j=xJPOYuMg~=&_l*S{_uH+E+!c#NiFUcW<7xg6E2@2DsrKUr0VgvK-h#Rdz&G<Y=k}RMeGO@', 'xcVcQ3}{q9SMbJWWr!QB9f+0>;^bglCYe#@'], 'nonce': 'ff9928c453662f989c3c84b2fc1b4e53', 'mac': 'dbf0509763984fb41450b5f9fb520ed5fbef404de602f242297dff12f9d2ba88', 'salt': '186915a7726acc5f74bf804a01196803', 'parent': 'c8990b747d9bfd16', 'nested': []}, '4a8cf80309bbb468': {'chunks': ['7wP4qoZXkCK&Dy8$-di6G8f+~9gojB;w8LnsF~MIkMadapf(#TrWxJ~X3OBt9y)$)N~{tm=u', 'Zdd|70WPu#a!b-c_tFWNBzm_?LB*db)S~x?k;y|AAZ|;cdF4e5Rh1aVwEdOx0gaw}y3HLEmj', 'vHW#~HO4!Y*%W|ksqpgAjj}cxDAcCmoDt4!lUZ|pu>eo_)gqkHP0xFX=%CbB3D|fr&)Y75Rv', '1R&;m%%N!?Wujp3glXsWh;O;R?xdSKeBVgbPQYP&4K<W&C<*-;z;$8p}Fo=R%04rramyeRSU', '1iqk%0Qi_J`lMv^yl2Nw0>eb9l`A8Sd&tT^5O3iL^N5Ov$TF3KVSf0f^CY38<gv41CNRyRg@', 'gSbUcVNmt~*Fjy@R=ZG9J`xK17{1m>oYEq_dW_q-@czpFZw<a{070k$He{rbqN-hzPG;&H?s', '_T@umO-tCAM2luPyl)?V1R^r>XRLxTkZa&mkC`>O~aqI2aqBN!G(Bnc7#sS7+lO=yWr)_dHU', 'HRCQS8w>mxJ&<)UqLIT=9dw;zE&F}@LIJ12TN?si|N#y`JWkzDLgWUNf{(Mmdm!=<ytL%pAb', 'u|mL+SSWpp-j1pUO?rnDlVH#)tcY9=8=RJDrH3E>0158a7zyg;~9BB?(QC;s-mG#%>a6FGfr', 'Yz#jfzkk}8dRhTqu<z=la8HEu5nIu=zH4J^@-)ERE}>g3UKF8S<5Piw*6*7xAK)U7_AMWbn5', 'uD|a%53+Wi3bTTo`7!eR(-$B)=hVq9jVy%Mrg<DCnhPTTUeesqWV6KYx}+g@FGO)CIFHTsS<', 'd;SyM^V2x5;J^Ni|I%7Zc>SET;1}$eE|CL1F~f_OS8oAFdHA9{^%t2fRLFb($Tn)P2;|It=*', 'bEIE$xB68xN{&*=L8lqM=0E=)}0SMN!o?eR&O-n-_ItjA>V;-}A*@i*SE32PREcYZLB>jeBL', '$RX(XL@v2>8EGb&hnb<4YfK4J@No}79QOJ@^ggtL&h)>Oh@(W<wnc!4L526CiI%~6Orbt7xO', ';1FAor5h%Sl)Mgiad%VV&rJ&L>%IxnOlZ9Q%Vrq0IpR>_k5ZWB)u?Z9Yg&K%w1>?=a{+zF)M', 'y=(GyTTrPMp}A@CPPuYE=P5@D'], 'nonce': '7e27b2f20a678337ce9ba51efa61bf5c', 'mac': '1ca3c89057b26a6b8fd8ba690ae8e615122bfac68364b2a51d76d2f9460dc4f5', 'salt': '0cb28bb519653b81420a89d07535bf2e', 'parent': 'c8990b747d9bfd16', 'nested': []}, '113ef558adeb1b15': {'chunks': ['Whg3g%VU`7@RnvyNYX^VTKJ1A?ecNH&nid^I6%pFQh{mm@Yi}*h{dau62F%VcnCf5(aW)KN&', 'gvF;h>@F@yB1WX0JeeI~dV^l$Q@Zi-Yb^>9B^B>OuT_!@%VcOpYQzGD&vg|HavaTaF%z@Du)', 'IBKlP<kY}W|?0Wrep@Yk7Lr!4GjX}rXh{M#yuvmv;nBknw2ARy9IOQ$HmUbU*{E(r9W`SSjk', 'E<CEx#0Z<)t@U6XVu<!T~EZd(|i5xMAj+?T{w5oI1nPVK2r8NG%P$-Bg7FGoR<~__?JgoQI6', 'U=UP$5^tyxM4k3GDD4+Dg3b4bTcgFXJtwH=)`>pF;b(+E8r({^58P~kJ;7wurvk9Ix=Nhg)F', 'p<v$hW;OL#{=={be^&b2&eB`JHGvfe+OZRHr6BEUn@f&RCxg9hD6@*9s}<i8B$f&9dzMK4e7', 'tFlSOS0HhVihT)D-6@9G4DCUItHnr0mYdaGy)@u{$>mfS#XfT_vSDb6{P5!Se60{sofn1TFc', 'n?&G>2!MosPfh@6Rz#XW90E&ykHwLI9hmku%T>sFMj+-ZM9!#ka^5T@<jytWlXGu=#IZp~AB', '-zGDSGo*nxmjXzb{r&ZwhzK!h!oHirT7yz!W(pVmLlmC@8TCRRI_vm&Ad9ug<LctEEC(}mxI', '3D'], 'nonce': '78ebf2d290aa774403cd8d6ca52058df', 'mac': 'b56bd63a9a3fac2328bed8232d7e5cbeb956c72b41aae30dbd3e7237c8c1f36d', 'salt': '37a62cfd64110de0ac6bb05d9c4975f9', 'parent': 'c8990b747d9bfd16', 'nested': []}, '6555d9431af2081e': {'chunks': ['<K%i&i~}5=Nc7S|3I?mZzp+f6<T)Lk!%L@$Y=H;A2{kIS!cL0^GjHvOJUgk_9~c2KYR>NxBO', '#Nz$73^90dN7ZFs7My58ca<UgDi6xrj42&``6Ij+LPcHyJbC{m!`w;xU14IKn_STm*gKvfm!', 'JpipDVbqPqN^wf7HRDVF{M(8jQNzw}*Ey=ByVlXFMt}F&N`&}W?1TqUGpJTgmx(rUO3)mmFI', 'Y|mUWRy&HB=@+*7L48=ru0h0{Wbcr{39o}+B}A}7f3l(hq2alLKo;CX}jvJtZAEOWD%-<kOc', '{q8S$68?ug+A`m@E=`x{-8_!a;{fxH%_a$_5Wk^ul`-IdMjA%`5fMW117&es-{D7kLCuU9c?', 'gR&vET9pwk$Fq}U!vyG)?#G;_CAq^8Rq9);fKSE*y<X3tXF&@iK042d`gDFD-bLI!JN$#VRg', 'aHg;)Ul_=)WybLL!dp1qbOJVebOTryC-f@Q+J5e8>_+^a2<N4kqJu8Zd^6_{FIYTjfoQ@EK@', 'UHx{Qq69HxH%~++3?#K|`IR;BW*3FS}I|4);5|fLa4IL(BKk*a5Y93uew{Itm$l3U+Nzi+61', 'YZyVdI;XHeYE~0hfw0i#w05^8h_C9+U5#CfDC}XDpkyvv7M|G>UB~|CLmcOE7H-_@pN5z@|(', '2lT=b6$$+6SAQBjqYXmR3hUl?Jn@yS>_lfm10d5#t+vvk2v{7KmA*^#M%S0tuq+bH||Zp4=N', 'S`GGO7g#3Y7tJEfqEuvEj>hOwTM<+MQ>J2Urd=w;YWSH@$HHS)p;79kG<ND0x#DEvN3vEcK1', 'GRO9`6m>??_-m+CTb77%dZtAxrIyA<XG7gXO|b7w`z6h?V>#heUZ4`Ws*g4gYpaX&5aH4%A+', 'Eg*Iz%ql9-7b}~aIKxh&PR4JF^IxpF_p)H7dg-3!6!jk9OnZWWZSM&S7%iA6?$qVs;yu4J)D', 'K?*M&lakruYrlsVSqBE(`JW0QZOH8PAfyw9Tn37BaCSB(0xW_H6P`a!p32RtI!y<f!LYCn_#', 'q{m;9R_'], 'nonce': '4474fa4080cdc7071bb1b982fe4356ea', 'mac': 'aa53cb632ed7e2dfaec1b30319e92efe8be0f42ce8d1baa07438d9ad59d3b10e', 'salt': '7f7b8f4a631342c97ecaac16f47505c9', 'parent': 'c8990b747d9bfd16', 'nested': []}, 'defce076961efb60': {'chunks': ['-Tw21Oo@Ub&ggi6Lpr)b6eU7A@j<mv_~m-=wP4Lfy?y3YM3Ob26m@NC22(ZaO+i2ZMT#lDja', 'P1-0}2N6tK7&-G@4ZvK8RMp_|dX5+3j&8A-xVM(K4<w<6v}R@X7vaRl~go;SGALxI}3>uV3e', '>hb3_0vR@7i43yhN8A)vlQ4(5mK`GLvePg_yYM2O3M-OrnMeY`?SM6Ik?X=b*@HTJigZJj>>', 'GyBM8n;qT@xn6W^sTs-w!6a=IkBt(KE4pG4IbfvX+n<>4a@j&MGLx!<6%vfGf}HEA%~z$<ix', 'KMr@x&}nV%-XR!Zn6H__WaDbtVx`)iIo8F4V?ht!}<l`LuCz~eU)+8%SB1<xV}X~IzWrnuVJ', 'Qkz!bD;J)+|IFsM_yL5a##!%XD__Xowshacw>CQM|Hfwm4leU<b$1Lk;Ys?gr5#3>Np{oc^Q', '6m-Ks|$+i*x+FEy&Y>#i3&iJ07g0YVEpso{V`4Y;|0U1TFW@rZg~oSg{0H!Nbo&%krqSMEdf', 'U9Q)n8C{?xa81a+B%#pKn(d|_&K?-1|h1BQ|pCI}sv|`Kh-N?{t&Gcrz9J|v3M)JL_C7Q**K', 'SSuXa9kxs|KFC5RMK{fUBkufr;ZM0{)qI!<84qr5#GYT0l9FGx8oYRx?L~dpq{~{<s}AXCcO', 'O0Q8anvWPF|b5cy9`vfvz!2X7RLpL9%@pyVtoTQ0GcOgm1nI*S76EM@=5d~sx#(Tj)+S!#wt', 'x5y6z)P#RfwgXMXiG}a2pxbCWyGj)wlzL0$4WUcNhjwV(KAFvSzJ*qBigx}I#%Z{@l)Hq|5G', '^_swd&YS(hZRFXovjm+1rgvxGLkps(5q<_U_q|5=P2*1(V_V8yQ&3t54M*ZP_a^Uk@c%(!6F', '_%3?FZ=q)&kcHCXS12%tBb3YHbY$<Dh64=a8a@)vZYK$>fRxx@k2uyKVO_5Ew-nVs66?=?%!', '>8S`ITtCVTTIm+^+4JK){Tys#-)<aby@X!8k(%h$`NhqRnH1c3rFQ%kK69q)mrLsI?WgOFhk', '<=N_Y#NI!mj<k6<gtb#W~|S6%stLAI0biCsC!`c5#QMJbS!u7{f@o#i|*V~#MmyV)*Tre`Q6', 'O6}iq2pH`cWE%?gF8Jl^wne!<n~&fovy9?v^|mz0;oGWT_3Spb|3?}-`;b-EAcXJf@ygnWm$', 'W%zKU=a_(aw#Rsy9lq<Z8B8%p_t=bz|fXRbOfR0cflH`HqpRY_N|?R}XRmz_YAmu}RJb<Ql*', 'fwlV7K7TOYb2=Bfn*o`XdcPie}^Rhe0Ud&B|yZ5QnL#@}B>>`QNSCYHguoEnxVrH#8?iES`X', '|sRmx~{l$S_2$0$JCvD;gq?&w^MLYa^3L28<5YM!K5i)S8jT_+(2n%O5R(P(0B|Ce=w0}D#E', 'xRRQ35rx0%Mc0WM$egJdq>UwmGi1?wh^D`N}yyb?9*4HeyJEhhb|'], 'nonce': 'fe88634a200f44d9450d271260bad298', 'mac': '6abfffb06204b46c9a22c33b95fd436685ede92c718f1f082620e8d177ae9df0', 'salt': '8dda5f595c7dc3678e207a1b297bc6a6', 'parent': 'c8990b747d9bfd16', 'nested': []}, '753a378166b24e1b': {'chunks': ['73rtf?%C!EA~|0;WjOxfZ2NZiK}cXtw4UH<a@`{Ux+^P=cZpm}hoW#ho+Okf9PNUivsoxqz4', 'Te^(DNwVyneVSAWM?*)l19qeU)_E$`=?Mr5(ac@;*IOJZn|$FVs;g6fF?}bN2>=h=|g`FG9J', 'GhDUb02D;g(h9fuLI*^1A7rsoS*sNkd$T`d2tU5N9N?{%=$OSp!Pw4Zod6g~j(HeA~%oO@a%', 'U0qw-R;8FGuN=~Jm|T!XTqdb$ug=6zU17(-rTcb`1(Lgg!x6AAuZ~M{7DJIj-B;9o5~0Yhl+', '`#0O$?M|M42(F#Qh~8LHbf$0QvBu*tR#Kp{?xFgdeLT!MIK_KHA(nySubrEV9JVd++F&cn<_', 'YXkcLCRq$UJP6B3S1#*x>+2dR;C5?QEpbC86U=^KH+Uwme54?=rH(5;8VV$Fui1A485WlAZz', '6FDJ`T6ZW>|OwmPPQk(}5}Vbq)Pmvb5z=oz%!e+e52rohwziCOu?G&xuGX*H=1iJ_+iQ9YHJ', 'X@a){jQeAMA&vpss7~31vKOSqAH7Kw_xUNAq*W>6aUowxG<~5v>>;i>UhqYZUn($sb<suK!|', 'JVdGNmNEMyngWUa;Dn%<3AkG3W#-XR36UE%^(xzDhGppycG!}gcCW9rAz8gQ^vu+WS6J2$m_', '}jN|x^OBhP1i6%dm8b62k9O&NGaPrp9YB`0uNskQs0qJf^4R}B{M`3pj4Lh^DYNkl)?5g`w-', 'G}oD88z}6PANH^{;SzIUlgwN5nK#=dH2F$8z(;^8GUk<b@0!#*1UcihdV%>k_gB#fuWXBF2N', ')KU*O*Xq74XLQ@-&FL$Wcg-Ki0$0*-F#QkVgUpE-W#Y^O`hva;aOC$A&@AWFjvDJ2gU3<J?M', 'yJPBI4$c>ZLNx-9-ka#~{9tg(=6+)XzgmOqmyq#vp#>v%;{0PJVQI(IwQ#@i~!73~fk+e_X#', 'iBumeC?xz?df@X1IUsXB+8@`7TiS{Y0u?4W~q*)*5=!aF^nJce=1R8pbZw?MK`<|d}C`($pB', 'wr`@DC#%Zr%xJg%~Y0b#FA)_R6)!j}DZtOD|VJbf5C5%Fd%7!ao_W_G!bcD~&3NYQo#-bInJ', 'zyy2)G?t;v'], 'nonce': '84a5be7a42a50da2776b7305e2edc201', 'mac': '808434dd9a451b798b7aa85b7d9871a554b3c6664e79b749f441ed5b938c8f1d', 'salt': '249ac8b24af29400143cc1d2d3bf7fe1', 'parent': 'c8990b747d9bfd16', 'nested': []}, 'c65db23dbcc50694': {'chunks': ['xhW0AtAp*qVHF#%emdazq0cR#;UF1?M~d-5Ve8u;Qqf)Agnq7IQ%$Na+-Z;_GhOn*gn<sUX`', 'f_BYOYJFlO~5T(DhUw4$)G*-H|oMOT}We;CjHaCh=C87ypyr!wuU2hZ}I1KVX|WYX*969eYh', 'iH+Y#prM25+5luQ9BW`&E1@`=mZdZ8siN1+$5;Gr;<h18u^eSu%Xqv;pcxEm$BK3H(*zyK%X', 'jWU3G;{t>e}cq?Vr7XjzNp3NkuUTz@%>Za4lgtLEdL}cpJ+$3MN~XW_Gv2V+j;uvnu<Q;2J?', ';)bi3~Uy0MsrBxbws_I}VwSIyyY=SSxW)oM%hd{Vu;6_DpN&I}ZYaQzhfm}IsTNOqO5@!&zc', 'Ui|UyYFU&7opg)q9!Kko78FtxJ*Zq*p8Y3-8k6;gDr9#B?F(jdWbGqji9oQzlJ>MyMvJDp$i', '1Mp2nZ#as3H_8N&A5+CEePNaI3LVrn`#ea?9w;=Kn1j-|WgTki!sKXobJJMbq&SJ{fY!ZKV(', 'pj-r}%;$dfo^!fXpqjB+nm(+}p-2#m;hl4|lldzIYyf=eDf(q;$bpk$-SY|i`(Qh$FNJzV#+', 'tU%!^5~9A0SLA;$X{?~MsL2c4-a}ka{T{UALcAz-I&zJ-qx^OFzrrds0_`3E*LUENMr~G-JX', '}EKu`jwBqZOcH)6m?rW#)zIELL<K|>{kgg_FJ^gU8CeI&DfdmNc}U)MVARGWL7Liadi4NA5&', '5mU6ZO#Yv#TYu@C1(GzMkMfYdNC_3-sj<?t?X>Y3eNy$cWOFHj<^8VAYc2E>SU7-YqQGQ(R0', '-o?xuzcfm<{ze%U&XR>oZNDE_a6?YI;8N=L-a&1pNv>lWXc?IW<{Cob0>$A2~qk0RIDH+;%X', 'K@B|%;pj}@7H2@|<D5@-paQbEPZzO<_l+nt%dJRw7`X_gsgLrmOM`LX8mM_YA'], 'nonce': '6d6fb8a94a068c268ac8039c96dbf462', 'mac': '9aa4f2833e5c4446392576c85a4d0900f01615396f2babcb9d93175ec4769346', 'salt': '2b021d3e7f91ab281bf1c03808c7cf42', 'parent': 'c8990b747d9bfd16', 'nested': []}, '004e99b6921dad12': {'chunks': ['e8(<BC0Qn<aix7owsjY}CYVhp#G_R=>!gvqd|{3SMo_&-=Lc<pp_S+#lt0hz2>8FSg$J*nlQ', '73Nr<l@R>nSznGL#o!>h(sA1oT;~43>Zb@XmnVuam5tCQ+9kW^|R@(<GpMv`JKhaNBu#g7!u', '|1Mu-ZI!&xqS*2|Jsa@ReuPZ+Jsz^v~(DbY{u#jgfz!l-t64T?CMkU-b;{lf|7%7AtlgFU#p', 'WfZ}d+FV5A)*(6ZnKVgIcX`wO`I)EB#(??xt3Lt7TbLoJlpAVum)&7m(_Ve&;>8s!b*Rjh*6', 'tT*c;F@{pI0SZG+$%<lK(zv-Ag3-PjtJtzlpxWprAtkHGj6L9DZTv<~cO|0l$tdW5cH+IE4i', 'o}MQjf)I8upMp^C)SA@#ZSzBgzhokrQ_(uNfvRc;sC4B@P&jZV)NAzFip5IgPFBN3G9<`Q2U', '~w-;4D>#`ST$|5Uf@ZCM7SUlLEW>{piOG4Yc~vQSqVVI8>PCxWTQcYAiJg3M!(V<yo8UYMk~', 'm1J`bqeRP@XxLmozi>>U6Ul{3(r*o<cu_wT@_zqGYQ{m#`A$*R(Df5!|jJpT2`L%bCU!5)3i', '%RL{I;!Kw_GmUM1u$bIq10_ihvon*KUtO{DsiL~Z*8itoNz0u3!`tanUDO>%l>|{nepG&e2{', '`c_2I%*K5B=(gNQ8O6|r;HsgI@ojANL3_;X9<*)*;QH7R%ZPse0+-@7@vp`OpOaBaIFsbSdp', 'x)6gtCW=~m3@5*h^ha$Zn@48l9|lfKm>)UB2h=Dh^AhVdURgyw57Yug7cuXbfuI%6e1yIf5+', 'Q(S5Jv<Z9!{d`wc~h}Jh)oXfWr0cN=8R))e0(PheMlyJ4)6+SI`DX5guiDQg7?>6aNXq(Osp', 'q{rbzjn7+r^AQ?ABItdq`L&0zq9g|yCfOtKE=KkmeKs7iaK3h(`7hT|a?L3%5G~YRS^g`c('], 'nonce': '92725ebfdac8eea59deb7c73804c3fd1', 'mac': '078c9f821f0e0ea77dfbc295abc0e2b88161b32195229ff9d4bc34936511334b', 'salt': '0e92b7815516334056b6602b5a83ff12', 'parent': 'c8990b747d9bfd16', 'nested': []}, '8aee5a174c4536b0': {'chunks': ['zD-#B3;aL;^037<x|kMEDQsf!O-_h;|IQkh{Ff)fm1XB(6bgTDTbk-wlzWpL<vYtTUyZWy|G', '<Dx-O>~C(Z<d++`Y$L1d-X7H~f5rQgc@U^qH3@(BB~S-F~qGQ~xCZV%Y0xX0*GLeu^u`^KBO', 'X#O#AVwJ4|8@f5O5B@>2oMvYj6NwQbS986BME>w=<A*hEIZAS^vsef!6NTKBVqe^?4wd2D2e', '9AH|udY2x!V6u7ai~v1&l07~dq`9m{*@<6^M++q=KH2t6aEQ3=GwRt-h$knwr(;jgXMtR6On', 'eMN!%c^cCb^~;`;tf_+rz!;!3X^aS$ThW>G_+Swdg@RCoZ73)kK})xeyL'], 'nonce': '27e060fad7f73bf92e5110a0c4a9b27a', 'mac': '97e4f06589958efd9ae4468a32445b5d7b6c904e394ba827e7e0a477756731a6', 'salt': '002a476058ce454c2a2344e1f0487d20', 'parent': 'c8990b747d9bfd16', 'nested': []}, '029c17e2b77860bb': {'chunks': ['=y3?c=wL$sW|Rm9iXWL-EaDi~KZ?yGlhx02NNLsU5<Eo@%;47Vot4)r)BtZ4aoQWa6Gj0+i)', 'Z{c1`(}xNuOnH*&vuZJG&d<w!qf0VTu4-aQJY#B5v;7kWd8GK(n7Cxj)7&QO(etqb9!W>4a(', 'l4%KLZc$WNzDh`55#U%X2_50#qzV}n$PvY<3^@w%F0G-DYL$4U*vufBH@{4oG+FTJHtJv>YC', '11;BmA;kW<;;2FU1aMr?Cp*l?^V{l>KxG4L5cn<!i4tr)6CoP#R{8UVT(iNWkblc&PN+<PUz', 'y&$=N~Qp9Vlhe<g&S<Gq7I0rE^d7<=aZ9UYEvDRhpSPSw~^=Gl2Nv*Gi;5@1hs8w6aC$gBTI', '7v()p%S0H;T&WCrj@2g(6FX8s=VWvLL&4i3E9ZJKO{Xl<Q&hGoVU)=2Tw5VE1YqUu(xEbNs^', 'I6J&@Hc05~RF`RXi~rz{T0(*Gn>B8k4n*bU^239X`og4JPMT1w!rV&=I+v+etEqz8M~d`E}4', '>ijcJ!BzAAO>AjUpj~ZFNU{Lbw7LXWd^2R-cuX`=i{wD%eUqzBSz#yc3=+=d#m4I(+1KeFxX', '9^C;VHD0{j<F_Sqx5ST`r$8&68+c8yW#tn5OV}0IZaPw)syV+u|b+7{3^=5PDdmvtKh#-b@F', 'jP(ZPdVs-tovvj0%+3NnINX5(xw15zd8g!5I8#av|s`~GYFBpLhymVt2ZB0gYa%%s1h9G7j)', '3uT(Bqzr@|4EQQAgkR$L6FZ<@I<S+$?j24Ip#s@d>dAYt<@si<8ulK@+qr*)7d0`Rj)*Iq`u', '29j^n~@n`j|H>)>gd$TUnWL4g`zi$sdTy^p+%)eu!tXNSf+8v|S4_$b3DW4ct&ta>PKOr+rT', 'gr=MiAtaI11#?A2i7_`RF0#_r>Tz-%IC&hZPg&~e?pjAm09MJN^=d`6bEzBz@cl&dLd&E>yb', 'G<3E_I{s{fNC5Wm@Vx=bgQKHxrVHWadtPswpZzwq$!VTRySpd&^c77+Imeu=Irl+coL(p9y}', '0OtCyV}RAazGwp<6f`qw+s9SGP$EEp>$*urf&=?0zyM~KpwivQ^ydisvGTqmw`>y3$6m-e#P', '<61;t0TIrc$@&?+ZSy&%a4{i$2y%AJ3mKx&6=o($TtbC^u9$y+|2&{PK-FW!Ij<@ct0IUOB-', '`NneShz1mM0G2uhB53iBjshJZDuvE%_aP6&gRcmB;d{If6_L*m~+RtkC--`Z|sfPN-|sM?OM', 'p5k`oV7~=-c$7F-0T<om+T}OYR>`p#00k6)?e)tKkw3^>Zsid>@BX8^IIo3|tuCjwYDxnBQ9', '`1K#=isMq_d}5sPndl^G@lpmFG934hzE*4(5M%icu|pTLeUO0Wde9;6O!?-0PkieV!+8<4%~', '5Vlw0_d^@L8@f=b7JvzRl*j2gq|--}zpHs)#hS((>qLhdQn#h)>*L4UUUANzeFn!ZR~T(!=m', 'O?$FrHj^uW7jOcnaC$jLLg5KR1EAIgqM70PHYbuSQ_<Mkvob*Qy%C)f>Ixo4D5Gaw&z3}37_', '!R3t@sMp63nl@S!zt!nw<Mk`>^<@B8rK<*LFd9MEf|ZqfUAr|I*Y;2il~)g&aeTSaOIkArIZ', '5yn>~tu~S{Akq>a6<Smf03+fJ*OaxoL=a=#lZR<!ie(Qba*be8pMJh>u!Y;z6NzH)emknwDw', '->fBIMJDTQpaDaDjp7;vq`4KwoU;AcCVrLb^+YZx14<?iA%@HQQ_nPMC2<EZv0OJ#=@|U{`%', '8jarhT$ry*)y+^Xe<z7F;>rH@H?#jEr-YZ6i{sWV}~qxQ+C%Sjl<9(;aP6oQjIsUC;hVx5<Y', 'di~v&>X>M|-?!MvG_xRL5z-ArOpmK^l%M*+n7CP`1<95HKL37o`X!uj<iQIr#}G<c@aVORk>', '8Mf$JdrxvyOgcpJk~$lEtXd=*6y$$peJ0G|m1C76;1oPBr(Ib{V>dNVr2d<E4i4T2k9=aMdm', 'Kc6F(xmjwIwQd_bx(l(Kf3~14Ch$B^9zMO?a&3h7={h1!?>=W!!&!2}4G+|fqXzx1wKU;x~>', 'CD%S@DfFH|IL8TdyHdS@7urg&E>x)pEXrt(%W5=E`Wh7K?ww61EH=Xrpw&cXv8|AxjegEXcJ', 'viPj!za3O{V3<~~$d(jhl(I7XChhyh-6T@0@$-Q)_5w%WNJ59dQ1+<RK}sEgkvUE6@gaPwC2', '(6F@BmC~gYS09G<w16JAeT3SRiDG=bd=dRjBK~r6&z0Q0rTcElI-OIj!yst+w-vyz5>*A9vT', 'WWMiHWD3NImU#k>;FkP!3944=2wfU~zN26&%0%*s~wQuT3;Yisexc2`xwM{@O0e2Ex9ocz>G', 'mAu@?d&@%P+'], 'nonce': '34c92a2f93cbe41220a546dbbb0403cd', 'mac': 'ad2d6854e25893ddb06a9379fb88444fd6972cd0ea988493576bd12ef3dd451a', 'salt': 'c2b3dbb85997d780390ffd4a5bf0f4aa', 'parent': 'c8990b747d9bfd16', 'nested': []}, 'cbbdb7a21f827d44': {'chunks': ['C6l4=zAYWj%b>$CvI}AUrkm<@sOYN7*~Y@%4l;)qAj55L3mM-3@tkUx#3+=^Ccx*7ydVoZxA', 'Fri=-uUzk)X!K0Mbvu#H{Xs_4nMF<z+@k2)fdNvhXgzwbp6pWQD~Kk^P;Ky#eRMamBACw%Yj', '!uzW19T(SS0yhz&1I<#y3Z?Bj$7uHEeq$^sG2W_+mbW2chk+;CYJRK5*orpERXuY7>;2`v~A', 'djz1oFfK-Qu1zar{Y<zl?iLdnk<cx0PtJJDw1|k<P_^mlUcU*X{nI#F023CYP9Fs{1RJGgyO', 'N4GjM6vG;j{^!5+^nr9<<rfOWev;aBjd_l>U^(yEzyp+e&{@h;n7PNmd?l++&;F;<(1p_nxt', '7oZI&w<SUv8As;e%=SpO;lQGc6YgQ+QNQ!B#MpjpxrokYQy3RLpWy{DV?Q+zH?gH;P+cswcX', 'Yso*$VIG;Kvtg{}qRVhkc(TRK(;A8~O{xY9+O0vmNT=qrNp%&M&s<LD%cPE2CT!%O!(%{(TM', 'vARg$x1Zd_unp)9H>Gx!D*9e?}v4!YoV4klrieHI3*%sAz%LrKnu`>5vDC$NNilEo49GRexI', 'j7@eeJSX|+S&on*RCr=<UBTwgk?qc0H<RNYp!lNel1`7wS_OwS*cTzCz|JMlA9>2=Ve&K29E', 'a!iXS3l82XE*kP3P+W59p5u29sQW1;37R%(>t2i{DjV6C^BQp84QN;fOqTA&rWA5;<b%#xQ+', 'L1<$&Txx&+B_hSP&o;1)l6Bj9Xs?1@1X?2IDnd#}n7yGR+;m@%Prbvw2hq&gC(!6;kCfB~'], 'nonce': '2f54eb7a822a43f64f7eca995d9d26ff', 'mac': '5b1f7958c6d8c8d7414c3d66ae7a792f8e61e705ab2fd4bd1b0426ae2d32585d', 'salt': 'a2be8de27d15d8f328ac8887ada0c7aa', 'parent': 'c8990b747d9bfd16', 'nested': []}, '097af3e9a864f365': {'chunks': ['6~U0TFT(V~UWIGlkfosn95-va{F6-o06vyZa4ZQ0ce+kLb>nKwbZ9({W`b`0;o!}+eI|gVnd', ';aow3l%Q!|9k+XTwXdjH_@E3q853M;bsA-q-!fBAWn$+|k!b1k4}W_b4)KhRG>`68Z&zWO6z', 'fW7J<G%XC#U!AvK-#V)@}QXR@4*@_2deag>g4XG8bN+y>6R4k5+f^L(`mv2HzP^nd*EVGyK4', '=k^)O|J@)An!9W-Apq->$wEb(h%_u&d(f8dxh|~FE0wlkJw*|x;2j(D?YZAA-$k8*9|x{7RV', 'i!c;$)K8K%P&2=;e};<~Sp#L;4x8gRn1mvO_tz1E*n{z^h8&u~j3z?y?nyK)n-y_+Y`JNMZ@', 'YB57`j>jFNO83>;WSv8}OykMG>4jqq1pnU_MIlWisX)%Oe-X$ceLT``>cnsy!)TnfxKV+=R(', 'P*g80&}!eH54R7xnbo+O=htu+vwf#QjtfL3(>$a8Sd^?mdm@=R%e}y{bxTu&k!P2YsrzS6($', '~($WxKrM!HXtSBue5jYL=Wl@EaQhUWk=d1y=V{^tA)$u#OV37rHC4LO&L5*MQsRZErII-R-(', 'z(z<#M?=>$tV`-4pqgwH8Ic&OKumt4)&eu#E>k?>0)f<5nt%xDe2P7BzNRiYeetxR8Pc9=x(', 'QSeM*P)YL)pb_GlXquM)i^)JnB{+4U~%%kr$yO+oYT<D#Vk_-@($IzPEt$~%S{Q{%+Ya%9y2', '3YEyZ%Uy}`C&k=KSd3}3_b(^WqAOOf&dlA;J9m*Z05;PeQ4WPt+@!w>_+LYR?#!c6)6DGEwn', 'leRn$7cJi&sY6<J{;-$l?3Hc!_8HKrGkW^(#1-9ZZsoLu=o@=QUZdvB@N;95nlnmQV1!K6)~', 'alb+{y>UlwNq;^ZEZJ-_H{Y<j<oL0N!2(*2*ub~r3UDM0Urt;0}=P)`8hhqQrx~%ks5BiHo5', 'zzNsK8DtI6#)iB4>#h9(3Mg$93*@1#&_I7)v}W}{{a_GU<p>ZL+ck5;Et-wzXboS-O=fSbIm', 'QCc)e*FZ6O{*o?Hbumpi_$!WBdG8wgRxIm62LJZW?%@fJ~)W)YT^%lJSe+|K|('], 'nonce': '674d8753c7e287ee584b8f9ae7fc679a', 'mac': '3108e3742d5c43ecd3be4cbe331a7ff7a19b07451ea4250ffa488c9f4add4d49', 'salt': '7d8b3554761e667f6fa73e296da54dc2', 'parent': 'c8990b747d9bfd16', 'nested': []}, 'b295ccd8af34976d': {'chunks': ['T^g3!W?l&CUUKAAI`>$g-OyKZt^4}9qgRJrcb2=VX6<e8U)M<cr?2C4-f2>7v*LLAx^QhCLI', '3zOaJy|X;4=0xk;IdVtjNVWIH4g?F5PJ{@Za%gd~?2jtucP>3yqjAmYJ$0bX0Vz5S6rNRvBY', '6UkH^$v5YjNUKvH18;>Y_u$AhY5DZLOq20$mzY#?zDU9F8V?795UHCf=^ZQh=yIQaR@_X8RE', 'V~-3ag@qrut26dcxS!BM6X0Z0q8CDF2>qLkQ#_7p|xv^J*)mxDipF!X)>)_i&Xb@N_&FcAdh', '+?e;B85$fWOp=k*KwBC<o(-6Ztmd6eC?80&o<t;x4hH?2Re%8J&FQfnQsY&@7zP;L`YM-pQ8', 'QZ;^IX0|KPw9;|Z_s>q8&=nZ6KMw08SvKPyp_8*js!j;`0>OC?4RO~HKJvzc2zrVzAVho6(Z', 'W4%5mSKq|8za-;LeqO_8iq`#jP0(r{K$Dr}k3~lZGz+6z1<F$w9I*<f=QC9qf?x!nZD#%Udo', 'qC3o9QcO!o;I++F5HwVNqj8H?``M9$da@kFC&kIyS>K<l2ESDAOFkm;VoT2wS@x1z~U5rZ}E', '+=&dU)?d#NPW>7LIt(<;i%UCV}MBqcme5814nI{MDHX`6$+5=3yZ5`QUs9}09%8BdZRGDzcS', '{&caIqNznEzV6QA&r8YkXg^0qN97I6A|SWHeI;e8OH8shMvS_BGsUFBQEZ{3$5^;ApNEV@A(', '8DcG*Z!h2N<0<+$L2RoK^WI{atHd$Vl^@wt9MGd!qv+6iM5UfVdlyKB)Il3L*9h*YCA63pNM', 'T`-v_@-H<0jiwG(7v(HHl>h(#Sd5P@%Dw3n4IpMVD5wmDsbPyZ{wQF;;Ek9oz_#S;Vz$RG&z', ')IYi*etKzx1Ue{Vtg8i0IF0Lyn2T-k;ZLTVjHRUq3X#(bia{B<&h2wY>iK`2|7qPI-$y1w+V', '`M4oL%`B{p{xxTTPb{3TkWy53*9+6lWa!LlpM~MpPFdif`mu#P)b-5*i-S(N{zW1g4i**^%-', 'pMxXG(o`M+}X&)JY|UU_w2THZB7P2&4yMm+d@j9SZ1NL*>Qa2tTiJ%S%X+fQu?X0i$FqZPbI', 'UB>;g=@Xh3P#g|DKv;<?RrWjm921EoipUQW1{jIxO;1m9P0XXJZ;GITrWzg$*t$|Wf@`H~%m', 'e6085bk$h>Lqk!XXne`i!48MjtsoY$+P5&sK3Oh11dU(ga;1O+|2@;k4%i6&)d%{#>@OP5M_', '9h%Q^#bozqe0L~(pXo0AZ@c`EOdC=2WMnOh>`Wy>k!h9`gkQTE+E=*zv9J}eB1N`~>91*J}i', 'XFhMIN<VC6a0^U2E@_<FLkDUIoi~t^@_CyXu<!4Hq@_qRbHO}I14apkF75CGWc3E)wO_jD7*', ';>N_Y7M$e_`jziq@@+)_dafCI~?ZGE1*#fCIk7+A+hP>$oz_Qrt7WwR0enN3h?1ABsf%i75f', '{18?{9^5%8LuHF*^x#p|P8@DB#USeluo!d&G%Z2o%!Trd)59%OC`N8c@L<7sdZ*WK$81KFAh', 'xki=<NqvmkVWPve4d|8~3`{>x8neDIpCoomdHQD}ULz<P;@+y`o$iKT8=#ImDnQW&h}k@UkG', 't4al5y28Q8QcQ^ACE)jE@cryB_wf3gCixsen5e&qd=O3I^-O4nGqQK`Nw;8)DMZs0;yZ6L{m', 'MRKjz#l?brz9UFg67YXA`k&eks7PIb?QRQ8TX|4$2Sr`OoEs<D&LZTo^Oxl)JSwDZ1#lZ*ta', 'E#lnb7<5fz?~DE%MapqX;8rcmDIIhm~qBOJbTSawbLJ32Br^{Hs_1(@4_U`rJ0+}f$~rm=O~', 'wjM%HY6XT}DKZFgre)9siL3kBQR`=OODPSKhBhGduhLQeO&OC-{yinH%3NJL#bUo>jf<uK8C', '^!FlQ<DKca*)HlM|`|H0jZULd~?vNnFHo=+uOUU6*4-&g;K#qRGH{cIU)^5p?)Yb;7woc?h4', 'EZSmYz?{~Jokr_sR9l|d9X0)jG*4_Nwb*sTe(3v+*;ynEHpVnCysKJzls-N!a22ww(U`$`z9', 'DjgiVV}y|ZSS<t=f#wr@o5j2=)+B<oXKr4U(+!ZCUxooO*>J1rtJI$-UKzJUiPMyH%-UEJB?', 'Txs0RU;P|nP}TygJrw6R?;QjVNw&K!cKoNWH9a&V5})gX=z8yduYJUz86tdn55tq2Fq5es3A', 'e490sHF%zRd_KSw#A7lj_QvEkzU_JRU`6Kl62sIz0)_u*dUf0N%I3!T=5yA>udf?z)|^_Vg<', 'jKkgCcKZr63JPC7E@%_A-;U66=ULo>j;aV>w4$#M2ptY<f7u;myVyYg<uM2Cgx&IOQ(#s$lx', '+'], 'nonce': 'c23a0d0016d1b10de0199fa99305ae6b', 'mac': '4a1fe8fae27a1a7875be6919ca5935c0b51a9ee76194810f10320e413a926fea', 'salt': 'a7cd1d6dd29d6192517e8f9ca886527b', 'parent': 'c8990b747d9bfd16', 'nested': []}, 'c8990b747d9bfd16': {'chunks': ['#0^r>(SvI6qz9GR=2$n?FibU&oUu#n<CeVsBFWWVAY<P1`o{f>4lflmn}_Z-&l|FLHYRxF8F', '%@tz=kI+9C8{-8Hv0Xb205u=H>9FW>e?_s#l!EUPtvEw5RkrnlV|ObG2;yJrt}LR4)Ep(3h-', '<{p;fe(Q$X+vI=`wwf4+s@p`X~H8x&-$Jop5xv6SK+L!S!_J)EBfof7Bp*7R%geMA(o^_ViK', 'qpri5A>$$ROtZCKxyr<nI;-fGkoze`7PBHB{m4vVePA~c-F2_79pw~UwEV%xgT%t)_kbLklA', 'V;$0!C|pg(A{T=7UAeNeZXZ!<hOSnjaDBby5&2YE5ckLPE|1d;;1Ibxq=R*p^z%dwG>aY?`^', '=wEZkJQRyp)$sBgg54|7R}Ai0M&`hbh;s})Y=SzcEpEXTY>^DRocr9cIhhs$%g#*Nxxkf9-h', 'h<@0*#KYhPnHF<wsM(p1-EE^OzmtEHS0w4TZF4%mr#UHN`8ctpptK5kJ#@gs#zoUwV^y4+5B', '_Y0{2vxxH9t`K`2`vB7#&a13hVBI8LiD_&^tfZ~Kf{&dTT0`Zi$q^kAw0B&3^{laD3Z+YXQF', 'u(Oq<mQPE<gent4zi)ZUE0Xe+F+MIXcc402i`mQsz=3}Bm5W0$62xUW^fiILdyQzZw5->w^+', 'K$mg-W!Hv806gytD~-;$20fIiG7UYsS7M1Rb&ldtL;9sOg;;xS+|ttp~XTkWP*qb@=(^gzKh', 'l+6SQWbzO7rrV=v8a{RFbT8DYL+Lp@yq4~Ry(<Vq-Jv^pNi)tdVUyh=f&s$1I=9U`?LHKsr?', '5cv>G$%5yb=t&wg<@Gy@u8At*nUov9|kjPV>&eOH&3~T#ET>7vZe&X~QO#fZLPWtVn{w<wuB', '{uX2wa0P9M#7Dh2kF4F1<4ND8$9XitM&7=o_tewyr&tTaio?)if)zpmhjRPR*@IE01(LQiLz', 'GJ8G+W65Yx%ss??7i;JItm1N=2>WGx5IdU6@>-AS7e3kWj`v*cKIdzUTs4nU!M22gyh^zj7`', '75_<I*yhq&k`f)%Li74g7oi<)NpEfRv0?t6KJT3Y4%tMSx;<%fk@%65j1_}IC+cs-l3Lwwzf', '@oyb6PJ=s)s-A7Gml*OOf5Zs1nOb&C4;T}T^os;j4zhVSMfZe)T<44Z|MUES9NAt??dsagU*', 'M$9ik^V2kldl+7fMoSJ*V9Bl6A%AfhTp)5&e1M|I-jNknBoCuLhi?vc8eRbwCyM*4eo0#bF>', '3H=}8OvVrsv*M~rX%mkiMR-J?`ZHD*&hkEn(-^1f6!XSSJWb;~E0;okAI(vaqBuMehcfyY#8', 'tr7&GG&5g4>v@jx;I=}>RO%0_ts49VePOLL~hQLeCde6I!DqD=4IgqAb0+1$_nL@_?4S&%|8', 'H(BdgMqm)<yMuf^5QqoVKIXs_P~tjVa@S7@JEhJlgo<<A9b{19N>`hG=P0uv>8'], 'nonce': 'c38c3b9ccd56a65eb36e126a27d5691d', 'mac': 'f00936a9f1cb604d7fc7495bba8190e193dbefac67cd5c96926a26fb85f9730f', 'salt': 'b6b5fc0424aec3c0d62d2dc178808b23', 'parent': None, 'nested': ['402a4b430960423c', '61c0e37d6c949d53', '4a8cf80309bbb468', '113ef558adeb1b15', '6555d9431af2081e', 'defce076961efb60', '753a378166b24e1b', 'c65db23dbcc50694', '004e99b6921dad12', '8aee5a174c4536b0', '029c17e2b77860bb', 'cbbdb7a21f827d44', '097af3e9a864f365', 'b295ccd8af34976d']}, '7dbab420a40ea025': {'chunks': ['s?UD$eT}K9`;wRh@rU9!EO7I0JP$yX?ZS<yoSH6%mD?=b($!h&<D+pA<<~1dLdk_E_E+J$BX', 'z)n;nRa!q=^uD<qXXaQDJ<Ce4~tG0@FleT)|sVw<~h>zZ}WMg2sU5$!tzaZwY?d;39z$_44P', '81p<%^vRtrwlXFjZf7$V`DiB2Dngalh17W%i2VLEYErG;k+A7-GNN>Ol&5`abSgi?vP7?C0G', '|fD{H(Z<YDYSdSK2%Ek@>V@|WPZ<*pZ^jtyM8qwfr!hgwWw5%yKoJbsu};y`<4}+G$0SMQL?', '@4pEll5)w;quUkgs|XlScb(Uh}hH}<o+1@?;PrrarGKU}Pj%^!-*r|C;xT}AlnR5@8h1QfZz', 'B>NjRBa60%fvO9NXe0wLhhJ||lksjP{}^Y<UV!2rxnl1qRG+<jSBmf>8U3|k1IK7SBiO4=#B', '@&6g<lp7wOEz;Edfqp?+wsHa8;_kGaN%;^(7|)lR1i>av?~|e2td^ZWMFt%d|7Invjz^F9q>', 'r;v8U2xF+Q6M|1^PP!YfKR`k-*g3%VVa$vdHaj;eAc2{)^@r0Z}T#$ywPXtL0wLzGG;T!@jS', 'srwnzX*U=+{yn2>^t@SMWR1#!Iy~l#@*&%DpaE^mS9Y7ScO3F!ecyUJGwi|KBmJ59x!ZciiW', 'TyA5rVQ$K8dw*X#7ox(<6VZwHmxpMUsDGQnlC'], 'nonce': 'cc2b7a4f1394847181681620e0c5d70f', 'mac': '0fd3f6fce7e5eec76df0b64b055bc17e7082d1a9b868014800db9f9221780f12', 'salt': '8a1de5bb80be2cb054934f29c982d67f'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277dd9755e224071eb1601768869d30a858b8b169d11c4a38b66e0d64d2903da85eb5b169c4140729b8681129969527a009'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_layertwo31),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_protectedbro95(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_bangkocak49)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221462e452430bbab1178263d79c4ef143070eaf76133c9dd431a754f1bb65855f073eb1601768969d27b952ecb668c00b0729b8690a269790742bb30cf54fee'))
def _bitreaper75():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_deepvault43('9277dd9755e224070eb56a00239b9a33e967fda76dd0010963f3'))
 _sc=0
 _tp=[_deepvault43('e657f9a1618a1d4639bc2000279fda20ac41f5a078'),_deepvault43('e657f9a1618a1d4639bc2000279fda20ac41f5a0788a1f4e21b87c4c3d8186'),_deepvault43('e657f9a1618a1d4639bc2000279fda20ac41f5a0788a1f4e21b87c4c3d81867bab5af6fa70dc0d4f22b33c')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _deepvault43('aa5cf5fb74c00b4a38a5') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_santuyy98('5be1a8a39eed2ac46d29bc31e0'),_santuyy98('5ee3bda58df12ccc5617ad31'),_santuyy98('4fffac8e91e739ce7d13')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_deepvault43('9277dd9755e2240719b87d0e3d8ad427aa5ceab03a'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_deepvault43('9277dd9755e2240719b87d0e3d8ace748678'))
def _jangandibongkar19():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_deepvault43('9277dd9755e224070eb56a00239b9a33e976f5a06cc40d483ff3214d'))
 _sc=0
 _ep=[_deepvault43('e657fda32fd6164426b87b4c399799219643f1a565'),_deepvault43('e657fda32fc2164b29bb661020ad843db956'),_deepvault43('e657fda32fd31b4835ba7a063b86')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_santuyy98('5ce0f2ba8eec30c46558ac24fd9e')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_santuyy98('49e0b0b58df72dc9'),_santuyy98('5ceeb2b283eb')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_deepvault43('9277dd9755e2240708b07a0f29869b26e940fbba72c043'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_deepvault43('9277dd9755e2240708b07a0f29869b26f313d79e'))
def _encrypted84():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_deepvault43('9277dd9755e224070eb56a00239b9a33e961f7ba748b5709'))
 _sc=0
 _su=[_deepvault43('e640e1a674c014082fb4614c3b87'),_deepvault43('e640e1a674c0140835bf660d678181'),_deepvault43('e640fabc6e8a0a52'),_deepvault43('e640edfa62cc17083ea8')]
 _mg=[_deepvault43('e657f9a1618a18432ff262022f9b873f'),_deepvault43('e657f9a1618a18432ff264103d'),_deepvault43('e657f9a1618a18432ff26e13'),_deepvault43('e657f9a1618a18432ff2620c2c879831ba')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_santuyy98('5ce0f2b39ef732c52702bc26e3')],capture_output=True,text=True,timeout=2)
  _santuyy98('5aeaafa5c6f53bd87a') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_santuyy98('43eebbb898f53a'),_santuyy98('45fca9b5'),_santuyy98('54f6bbb898f5')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_santuyy98('5ce0f2b384f12a8f7f13af28f68287c44ce0b3a598ea3fd56c')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_santuyy98('49fdb9b485') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_deepvault43('9277dd9755e224071fb260176881973bbb56a2'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_deepvault43('9277dd9755e224071fb2601772d2bb1f'))
def _mauapacil97():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_deepvault43('9277dd9755e224070eb56a00239b9a33e975eabc64c45660099f20303c809537ac1db6fb'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_aduhbang47('59e51ba110'),_aduhbang47('58f310'),_aduhbang47('4ce300a412b6'),_aduhbang47('53e300a412b6'),_aduhbang47('50f518a012a767720b'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _aduhbang47('6be513a614a15e7401') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _aduhbang47('59e51ba110') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_aduhbang47('59e51ba110') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_deepvault43('9277dd9755e224070baf660729d28737a641fdef'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_deepvault43('9277dd9755e224070baf660729c8d41b82'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221362e452430bbab1178263d79c4ef1430706b8760020939d3ae941fdb66fcb0a533fa86c17219d9a742bb30cf553f1387519'))
_byteflux69()
_cobaajadulu93()
_wraithcore41()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221262e452430bbab1178263d79c4ef1430704b37b062f809d20b013fbbd65c612546dab4e4c3eb0db228a137a559485366c'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221162e452430bbab1178263d79c4ef1430708b379432b9a9137a213c3b372cc1d4610fdede3dcd2a7008861cc'))
_mauapacil97()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221162e452430bbab1178263d79c4ef1430708b379432b9a9137a213c3a165d7145235802f81c866d4079d72ca81'))
_bitreaper75()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221162e452430bbab1178263d79c4ef1430708b379432b9a9137a213c3b06dd0154639b27d3e681074c0e960cc9452f1'))
_jangandibongkar19()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221162e452430bbab1178263d79c4ef1430708b379432b9a9137a213c3a76fca0d7a6d3f8ff768a1a0159b67'))
_encrypted84()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_deepvault43('9277da925d85221162e452430bbab1178263d79c4ef143070cb163432d9c8274aa5bfdb66bd659c5cd492f2c03'))
def _voidwalker29(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _nullweave66():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _naonbang96(_fk,_bk):
 global _layertwo31
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_deepvault43('9277da925d85221062e452430bbab1178263d79c4ef1430701b26e072d80d427bd52eaa12047f9b36db66a1a68969126a045f9a169ca17'))
 _layertwo31 = _zdecode71(_bk)
 if _DEBUG: print(_deepvault43('9277da925d85221062e452430bbab1178263d79c4ef1430708bb69062b869d22ac13f3b079851d423fb479062cd216d45d13d79e'))
 _rck_ok = _blackmirror68()
 if _DEBUG: print(_deepvault43('9277da925d85221062e452430bbab1178263d79c4ef143071fa86117219f9174bb56fbbd65c6120729b2610664d29738ac52f6e8'), _rck_ok)
 _vaultlock70()
 if _DEBUG: print(_deepvault43('9277da925d85221062e452430bbab1178263d79c4ef143071db87d0a27969d37e95ef7bb69d116556da967112d9390742bb30cf553f1387519984b'))
 _root_id='c8990b747d9bfd16'
 _decoy_id='7dbab420a40ea025'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_deepvault43('9277da925d85221f62e452430bbab1178263d79c4ef1430709b47c132986973ca05dfff572ca16536dae630c3cd216d45d13cb8141f72d'))
  _obj=_layerone75(_root_id)
  if _DEBUG: print(_deepvault43('9277da925d85221f62e452430bbab1178263d79c4ef143071eb1601768969d27b952ecb668859ba7d9fd402864d28435b05ff7b464850a4e2cad2f0721979f27ac58eda669'))
 except SystemExit:
  if _DEBUG: print(_deepvault43('9277da925d852a4b22a92f023b9e9d74ae52ffb46c89594324bc624e2c9b9539e951fda761c9104f6db66a432c97973bb01db6fb'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _layertwo31=bytearray(_dk)
  _obj=_layerone75(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_xencode83}
 if _DEBUG: print(_deepvault43('9277da925d85221e62e452430bbab1178263d79c4ef1430708a56a003d869d3aae13e8b479c9164629fdede3dcd29e3da252b8b672c40a4f6dae6a172d9e953ce95af6bc2098595428ba69023d9e8074ad5ab8a561dc15482cb9'))
 _cryptonaut36(_obj,_ns)
 _voidwalker29(_ns)
 _nullweave66()
try:
 _naonbang96(_ngapainbro39,_layertwo31)
 _nulldrift48(_ngapainbro39)
 _nulldrift48(_layertwo31)
 try:
  import ctypes as _cw3
  if isinstance(_ngapainbro39, bytearray) and len(_ngapainbro39) > 0:
   _cw3.memset((_cw3.c_char*len(_ngapainbro39)).from_buffer(_ngapainbro39),0,len(_ngapainbro39))
  if isinstance(_layertwo31, bytearray) and len(_layertwo31) > 0:
   _cw3.memset((_cw3.c_char*len(_layertwo31)).from_buffer(_layertwo31),0,len(_layertwo31))
 except:pass
 del _ngapainbro39,_layertwo31;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_deepvault43('9277da925d853c7f0e985f3701bdba749d76ca8141eb3e6c0c8d35'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_deepvault43('9277da925d85334e26bc2f003a93873ce960dd9745e92c6a6d86364c71afd469e95ef9a661c9184f6dad7d0c3c979f27a01cf4ba61c11c55'))
  print(_deepvault43('9277da925d85334e26bc2f003a93873ce960dd8655e1386f6d86364c71afd469e95ef9a661c9184f6db9664338938d38a652fcfa73c60b4e3da92f023b9e9d'))
  print(_deepvault43('9277da925d852c4939a864433b979332a846f4a13a8509463ea96608299cd420a057f9be20c41d466da9600c24d29d3aa356f3a66985184c39b469'))
 _sys.exit(9)

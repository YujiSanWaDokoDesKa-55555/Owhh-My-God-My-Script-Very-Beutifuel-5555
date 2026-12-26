import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _layertwo78(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _bitreaper53(_h):return _layertwo78(_h,"rt",_pk_rt)
def _shadowexec52(_h):return _layertwo78(_h,"sec",_pk_sec)
def _vaultlock86(_h):return _layertwo78(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('14a1364238b58f6e661a486420d03f6dacdff2927d4075bd6677f31d96c99644')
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
def _ngapainbro24(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _goodjobs38(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063deafaa687b9302a82f8244a47f7a767'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063deafaa687b9301080e3350d78df903c0a8fcb9faf90303e8ff031062a9ea91c3a8fd59ab389712d8dff79462ad28d3c1482dc9aa189303d8bf0220b6ed7973443'), _sid)
  _sys.exit(4)
 _ks=bytearray(_ngapainbro24(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _udahsabar66():
 _o=bytearray()
 _o+=bytes.fromhex('bafa8f646ad2d1e2')
 _o+=_b64.b64decode('XoEVj7+Cz3U=')
 _o+=_b64.b85decode('=nY}asLO-5')
 _o+=bytes.fromhex('943252a23e787f24')
 return bytes(_o)
_cantberecode43=[bytes.fromhex(_s) for _s in ['4d47c8fe8650b3f0c83e90984f50f10403028b602459e55d762b3e7679ef3ea9','b78bc602b93f503ad968e9aa224cec9a995fd0d7b2d09734254d1782b1fb222e']]
_stg_lbl=['s0', 's1']
_layerthree56=bytearray(_udahsabar66())
_nullgate88=bytes(_layerthree56)
for _ki,_ks in enumerate(_cantberecode43):
 _nullgate88=_hm.new(_nullgate88,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_layerthree56=bytearray(_nullgate88)
del _nullgate88
_pk_rt =_hm.new(bytes(_layerthree56),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_layerthree56),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_layerthree56),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_layerthree56),bytes(_layerthree56),_hl.sha256).hexdigest()=='d13d5bd03cab39c774603f32d6572961ec16d84a456bf5b2eab4d40589a03f99'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063deafaa687b930328bee33026bdf8a7d0fcaca9aa69d2a'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_bangkocak31=bytearray(_hm.new(bytes(_layerthree56),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_bitreaper53('063deafaa687b93016acd1053949f7b0122b8fcec4eed430bb6e03702e43f7a31336fcecba83c45d16aad2'))
 print(_bitreaper53('063deafaa687b9303f8fe23c1e62d78a3915cacad3a18f643088b7b2ea9e9697381ec9d986ac90303885f63e4a7ed396700dddd990a5'))
 print("="*55)
 import platform as _plat
 print(_bitreaper53('063deafaa687b9300997e33805648c'), _sys.version.split()[0])
 print(_bitreaper53('063deafaa687b9300982f6240c65c48967'), _plat.machine(), _plat.system())
 print(_bitreaper53('063deafaa687b930189cf43850'), _plat.architecture()[0])
 print("="*55)
 print(_bitreaper53('063dedffaee0bf2176d7ca702942f3a71629e0f1bd94de301083e73f187e96c27d0fcaca80a98b7e798dff3509619606dded8ff7b8'))
_phantomvault99=[]
def _aduhbang19():
 global _phantomvault99
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_bitreaper53('063deafaa687b9303c96f2334a7ecf943843'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _phantomvault99.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_bitreaper53('063deafaa687b9303c96f23350'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _nggaktembus23():
 global _phantomvault99
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_bitreaper53('063deafaa687b9303e8be324186bd58167'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_bitreaper53('063deafaa687b9303e8be324186bd5817d3cf7fbb690b05916a0ad'), _e)
  _trace_ok = False
 _phantomvault99.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_bitreaper53('063deafaa687b9303e8be324186bd58167'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_bitreaper53('063deafaa687b9303481f325066fc5de'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_bitreaper53('063deafaa687b9303481f325066fc5c41821ecfda394ad5f17d4'), _e)
  _mod_ok = False
 _phantomvault99.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_bitreaper53('063deafaa687b9303481f325066fc5de'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _phantomvault99: print(_bitreaper53('063deafaa687b9303080e3350d78df902459ee82d386a55915cebf34036bdbc93910ced5d3a48d623c85f63d43'))
def _zdecode14():
 global _phantomvault99
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_bitreaper53('063deafaa687b9302b8be6250f79c29767'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_bitreaper53('063deafaa687b9302b8be6250f79c2977d3cf7fbb690b05916a0ad'), _e)
  _req_ok = False
 _phantomvault99.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_bitreaper53('063deafaa687b9303181f83b4a7ed396391cdbdd98b38d30298ff33150'), _label)
  if _DEBUG and _http_ok: print(_bitreaper53('063deafaa687b9302c9cfb3c0368998c290ddf9690ac8d75379aad702541'))
 except Exception as _e:
  if _DEBUG: print(_bitreaper53('063deafaa687b9302c9cfb3c0368998c290ddf9690ac8d75379ab7153249f3b40930e0f6c9'), _e)
  _http_ok = False
 _phantomvault99.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _phantomvault99 or "MODOK" not in _phantomvault99): print(_bitreaper53('063deafaa687b9303080e3350d78df902459ed82d386a55915cebf34036bdbc93910ced5d3a48d623c85f63d43'))
_bytenull50=_hl.sha256(__import__("json").dumps([[str(x) for x in _aduhbang19.__code__.co_consts],list(_aduhbang19.__code__.co_names),list(_aduhbang19.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_layerone99=_hl.sha256(__import__("json").dumps([[str(x) for x in _nggaktembus23.__code__.co_consts],list(_nggaktembus23.__code__.co_names),list(_nggaktembus23.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_hayolodecoder96=_hl.sha256(__import__("json").dumps([[str(x) for x in _zdecode14.__code__.co_consts],list(_zdecode14.__code__.co_names),list(_zdecode14.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2276d7ca702942f3a71629e0f1bd94de300a9ae539046d96943216c398d5e08d7e2d8bf022037ecfc43e11cadb98b3c4743c88fe3e0f6e9606dded8ff7b8'))
def _wraithcore63(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _phantomvault99.append(_bytenull50)
  _phantomvault99.append(_layerone99)
  _phantomvault99.append(_hayolodecoder96)
 except Exception:
  _phantomvault99.append("SELFHASH_ERR")
 if _DEBUG: print(_bitreaper53('063deafaa687b9303a86f2330163d8837d10c1cc96a796792d97b737186bc68c735781'))
 _fps = bytes.fromhex('0279cf39206ca01c4b577c0b9469a49b')
 _fpb = "|".join(_phantomvault99).encode()
 if _DEBUG: print(_bitreaper53('063deafaa687b9303f87f9370f78c6963417db98dbb48162348fe425012ac581311f82d092b38c3963'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|ec6adf8d63ebde167d7ffe1b8e9b5f877790e610dc76b8c98df3d714c29b2b8b|b66a239156befbd9456413222d443d575d536eef1484908d5e8218cef98c67a0|2af8871ca8322b2c709df6cf8c271549094de348a672a80766ce4da5b2bc1ca8': print(_bitreaper53('063deafaa687b9303f87f9370f78c6963417db98be89b75d18bad4184a2788c4381fc9dd90b48d663ccefc35132ad78f3c178fcb92ac857875cef3350965cfc43c12ced6d3a48d603885f639'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_bitreaper53('063deafaa687b9303c88f135097edf923859c4dd8ae080752b87e1350e2a9e892817c8d39aaec4723c80f622462adb91331ec4d19de090793d8ffc79'))
 return bytearray(_ebk)
def _vaultshift37(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper53('063deafaa687b9301c96f2331f7edf8a3a59dfd98aac8b713dc0b97e'))
 try:
  if _DEBUG:
   print(_bitreaper53('063deafaa687b9300681f53a4a7ecf943843'), type(_obj))
   print(_bitreaper53('063deafaa687b9300681f53a4a6edf9667'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_bitreaper53('063deafaa687b9300681f53a4455e9873118dccbac9fde'), _obj.__class__)
   _ccn=_shadowexec52('9ae43533ee068b5e3a')
   if hasattr(_obj, _ccn):
    print(_bitreaper53('063deafaa687b9303a81c8330564c5902e43'), getattr(_obj,_ccn))
    print(_bitreaper53('063deafaa687b9303a81c83e0b67d39767'), _obj.co_names)
    print(_bitreaper53('063deafaa687b9303a81c8360366d38a3c14ca82'), _obj.co_filename)
    print(_bitreaper53('063deafaa687b9303a81c83e0b67d3de'), _obj.co_name)
    print(_bitreaper53('063deafaa687b9303a81c833056ed3c4351cd782'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_bitreaper53('063deafaa687b9303c96f233502af9af'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_bitreaper53('063deafaa687b9302a9af33f1f7e9682310cdcd096a4'))
 except Exception as _e:
  if _DEBUG: print(_bitreaper53('063deafaa687b9303c96f2334a4feea71829fbf1bc8ede'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _coreblind71():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_bitreaper53('1a3cfbeca181a75563'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_bitreaper53('1a3cfbeca181a75563'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper53('1a3cfbeca181a75579abcf132f5ae2ad123795'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _shadowexec52('adf90b33e41aa8432d') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_bitreaper53('092beefbb692b4591dd4'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_bitreaper53('092beefbb692b4591dd4'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper53('092beefbb692b4591dced208294fe6b01436e182'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_bitreaper53('1038ffebc9'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_bitreaper53('1038ffebc9'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper53('1038ffebd385bc531cbec31925448c'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _shadowexec52('9ff90334e0') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_bitreaper53('1b3d95'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_bitreaper53('1b3d95'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bitreaper53('1b3d8ffdab83a1400da7d81e50'), _e))
 if _DEBUG:
  print("="*55)
  print(_bitreaper53('063deafaa687b93018a0c319474ef3a6083e8feaa68eb05914abb7022f59e3a8092a95'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _nullsector86():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_bitreaper53('063deafaa687b94b14a1d9193e45e4b97d1ecacc87b285733cced11123469ac4291cddd59aae85643080f0'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _shadowexec52('adf90b33e41aa8432d') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_bitreaper53('063deafaa687b94b14a1d9193e45e4b97d2dddd990a59640308ab7162b43fac87d0dcaca9ea98a712d87f937'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_bitreaper53('063deafaa687b94b14a1d9193e45e4b97d14c0dc86ac81301fafde1c462ac2812f14c6d692b48d7e3e'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_bitreaper53('063deafaa687b94b14a1d9193e45e4b97d1cd7dd90e08c7f3685b7162b43fac87d0dcaca9ea98a712d87f937'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_bitreaper53('063deafaa687b94b14a1d9193e45e4b97d0dc6db98e0ab5b'))
  except SystemExit: raise
  except Exception: pass
def _deepvault64(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_bitreaper53('063deafaa687b94b0eafc313224ef9a30059c2d79da9907f2bcee338186fd7807d14cecc9aecc4643c9cfa39046bc28d331e'))
   _os._exit(7)
def _hexdrifter38():
 import threading as _th
 _t1=_th.Thread(target=_nullsector86,daemon=True); _t1.start()
 _t2=_th.Thread(target=_deepvault64,args=(_t1,),daemon=True); _t2.start()
def _nullweave13(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _ngocuyen17(_url):
 import urllib.request as _ur,ssl as _sl,random as _rr,time as _tm
 _ctx=_sl.create_default_context()
 _ctx.verify_mode=_sl.CERT_REQUIRED
 _ctx.check_hostname=True
 try:_ctx.minimum_version=_sl.TLSVersion.TLSv1_2
 except:pass
 try:_ctx.set_ciphers("ECDH+AESGCM:ECDH+CHACHA20:DHE+AESGCM:!aNULL:!eNULL:!MD5:!RC4")
 except:pass
 _uas=['Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 Chrome/122.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; Redmi Note 13) AppleWebKit/537.36 Chrome/123.0.0.0 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; POCOPHONE F1) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36']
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
def _voidwalker11(_d,_p):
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
   _v,_p=_voidwalker11(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_voidwalker11(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_ghostmode43(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _byteflux54(_sid),_p
 if _t==12:
  _a,_p=_voidwalker11(_d,_p);_b,_p=_voidwalker11(_d,_p);_c,_p=_voidwalker11(_d,_p)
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
def _ghostmode43(_d,_p):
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
  _v,_p=_voidwalker11(_d,_p);_co_list.append(_v)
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
def _byteflux54(_sid):
 _sl_db={'a2e2bec6a3c9cbf5': {'chunks': ['oZ(0(wCHZLCBY1`1T~iR6gOXZ%3@<-#%CPy!Rg}P6x$d-4##|l)^9jH-RU(@NC<I>)ECU{&Z', '9*vMo`5WC?nBY&-QZF{66C2cG#BcS7DJ2mEnnIm~pHlt+u+KB`f^?@%@~@lR}5lOJdBd=d5v', '>cjuQIC*p=f&ka!XB~`Rt<u9lH$YPrxp=m(0e-jyO&Oyih>x=PXo^o>jKi2R`1@M|7l;sF*{', '^ED1FXdI$Ui}R5t_fOIPZMx>*7!6RICf?Snzx>>YW7Z=9g$7qiA+!H`_h7K(ESNACHE5UWUn', 'Z(hT<8xd{pXP;d)+A5IV?+^%|w+l8eM>O;($W3BY&ZNFZU1W>Yz@9Fz(uWpX!A3flXYY|5U2', '02QS%3r*@~ouhRCa&}W0+i!-)-aqHC%z!PtA<reG)@O-IKEzt@^Py>~!H5hKPSR#x@MZG()u', 'Idt8O|(*6nRzu+TbTxJjGK1vpS%f3xJZj3!PnYmZ;jEYd@2E0?4&bqT9vv!l6>qO+>!?=X93', 'z^_tY}I`Om`3a^=~05k67^&su^(@(^LUdz777hPrD9k9o5*@QYf=Xg>%(JY{1gNp{f7e_2Bi', '_Sw^LQhLD`+_Q&&*`9`ud)7|;R?%|lQaW|3pzm50Sh*VlZNAObjrAYN1$4vCl?kdJ_=^V'], 'nonce': '2d5d478f562d55f8de996a2e0ffe9323', 'mac': 'fdcd46bc4974be9f67120ddedcafaae249d7c1339fe721aad04635b347ae0df4', 'salt': 'c62b7ed493d9734b22eacc12ade1f123', 'parent': '351e69a5fafb87ee', 'nested': []}, 'c65cc898ec5485b6': {'chunks': ['fJ~eHMNgvWO5;sRx>M#Zyf&_uLz)qs0Hm(Rw0ROJ&G=vh4ITiiQY2o|15E>x8U!*_k`_G4*_', 'P9y3NABJUCX#$hh&5qdHTbY(763`vkx+TU~D2JRfN_1&FaZ$nJZupsfqJ-Vqk&RNi!WBy-MQ', 'Oqa0Nrg5Rc!XKz#e9SmOKSLrh6cOZ)GJpTVp)!CP$hB@9zccY8tx4;ITwC02T^m@O26JzCYg', 'd_1wmJHfS)qB+0Z%GiUXa5rXx&~_ckQ;{%Iz6-P*;&vSbrHGslH~QMRt4;bkmW%#QRoK4pb5', ')mD#J$z9x6a8d7HtSN%>r{l^T#>-MW07>I}@s8$U)`w2N~N_kZ(-l%O1NrS*B^e$$D}?LWJ=', '#A<zvCWW+R0dKpn45g{NSi@6A9!2(8EIldgZ&E2fIlOM<G!qzto|(R_-s82K%O%8zWDG^}_a', 'Y%0&i8D6{m17TbQp>uzIO2fd9zx>vqjUP8JZe`6YT`j$_^sGGLEu=#R3Hsu?QLWTqEAFfv9o', '12t&BsU~IbD|KSO%17yHhge`-#&9P?s4C@^;w1mh^?$pknoG#ivqZS$@F=(NMB;5CcTrQ6Q`', 'ba~qu$+;rMBeox_+IM}UX8GCrfu~={&|WIY_U~k`Njv_9ud=y@b)0_4Fav3VJKsqtfA0xCM$', 'KQ=t!@aYQ9|BX7-lyX{LEI2}w-df^bz2)@j1MMfLe<-J$b&eDi+<osHqGpDGRk@R3)m8Jm_O', ';<ZHNzvL|9C4<+P%zD0nlo203O)VUt7cB%<xD26jGh|v*f$wS<0@8vHg4#(HOlZcfL0RO2R?', 'JIgP>B<Y?UYDK8pe7w)0h0$Q_GV#D{+lRSo-49mF6I*4^x@%kNYR0Zh#&f>TMUd90(c)v>Y*', 'r$gi5~?aF<-ycCNh5qO=H<sR0-!Gh4Q$mPM>xVmwqMbqL(>>SRLaaegb$)7Z)hM8=dmb!`Ph', 'RPoq(fM7<ai8jeT_wz-8BHYu48^4@WvAy7GT?<A*HW29hV*yeF;)tOb{3up`e!c`@g86h6u}', 'DS^U!?AM|Wj6TV#3PLm|sgLqFt(?4LU`8QkNAR3NnH%is6N65u6T&Rs-jPnU>}Cgt(>=z(Lz', '(Q*TxuCZpSIZyKp!tmNq!Qwh?P1|k_{R=n(jwuQlY~LjSM)t-o+Cl-Ec)DlWf*||yDT4e=Vd', 'QVbM`X|5*qRVKtb3AtxPIR@TlQk~9_GW7l6*>AmkLbMhI!t^;Iy}8w=&v!%)^OiQ{+z;&RiN', 'rB5si2z=`NC#5unY(9DEz(LMMtJRq6UUi1QpG98S`eK2`Ey%8#cW<bzxya=yGVso7J70SeiV', '=nH3m#7QZNi(GA>iDkY`1Rmgb&roiv&i^S#AK|)D?_AI>TuF+a#?Yk4O_r4O)8tP3^{=)@Ch', 'io8``Wt-+O`O8QS@-CI)G|RBVjebv7aMv?UHDs^dUCErhVR!!p!TlqrI2jqf#3Ec@jYX+#sM', 'F&(VCnIf;Wmd89EVMc(E-DExEN=gFI3Tv<q(<~Fo!W}q(0#HN4pRz|h@#TFS4pHMN|E$_DfQ', '6!My&PxrAzu*96#_1q&oLWJ?Z8r=!-0jm?#%|fH{9h{;3Vv}ag~PJ`$0Vw?ojV1In`-1a_o#', 'l`nRjKw}j7Iok9&a8lkVFH90>)r!ixX6y+&MwoGK-<gRQ3k@EE-b~Rutu%jK#8*}GqoN054v', 'Ydt%&Gmfq!ss{Rx@IzK<E*=4QT|j>NQ&#5(`l}C<a(WQ@rpIeE;=XIbA`b-a9&=26375MSR<', 'Y1?S3_Zd|6d^Jh~9Mn0+5Uuux*1y{%e5zClCY-?Xa$Ya@R!!e`qE{51LtEwosWHP+0e_9ulH', 'hGX>PS-D0m^)*1A%qdLfUsTwlG3`3cTCcbRZv5Npx;3*>A)wJlJ2kdkRf4c7Ob4W0uC^3ecU', '8mrv#+uftn{OV>OI?KEHsdkeSCJ0EKC5VRokf3MZZZ;+CU#>oXMfcRBMZYbZd!99hp+o7ih`', '_jVTTT;;UH1oHT#URoT#*rJ2MOe*R<|5fE9Y{Ljmj3!+u}zBb&6EmVGB3O;3qW46RPgp)yFZ', 'JKQAqFOp6N>He#E4UAJoECYTV%=s<vSfV8vFw02+LeO`4}KR<jxcyBm=TQT8B1;$'], 'nonce': 'e12816774cf1234365b944a5ab2eeea0', 'mac': '248863edf70413860fcc9ca665cff66cb776e797c4ac5e3ac430443bcc6cb714', 'salt': '7d346adb15ae9e13ba09ac6db5d4a2b4', 'parent': '351e69a5fafb87ee', 'nested': []}, '84e32915a4563797': {'chunks': ['(9qP09TlG6cl0cAor+6Z@u1oBcNlo8HnEcSf67h(rZE;I!gIV+UMN+yNk8bMdf0Ipsz8<tHH', 'N5*qTBX#8WyRuc6UP>+%<?tyr9SBv8qb5$u?c51#GHaf#9<BQ#&g|$L{VDekssHsbRD%3vOm', 'QqUmDR4ocak?O1v8Qr@AoImLmGu#6x;nSPNwV}iSF?o<VB`6k?jalo{+sbJ&OE+TeksD)|x;', '|Y%3G|%Vs&dp4GXxenf!VgwIDE_7eCYGu5#<KcwgtJ`87yMXp|A7LEac}*9Da#V;csjARnqM', 'Nib<^vkatJ(s%ocrsz5SSX)%}WU`-9yZA`gPf!C4u?fiYTW7qYQe+jj0sbZ6orHA9-N#y+BS', '`wEAzrYGbMy6Y&OJU+9PGmh`^f+)KrtOttuYnsi6D!+YF^_TP0dh6ru&;VAH6R<9HyIXx8L?', 'QV;dQ6$SO<qSFAu`on;()42P;Awb50;mJ-k2vy=vxhY3bHWb772c^KR#jdx?i_tp7%tBcV3d', '^Oz;__&}87EFOTM5Q1mp}nUWyii*yN>ByNSyGAhowx^*Xj>Lqq;d(v&C)+4K#;WYy5=T4K-Z', ';)-pjj7@vAk0}3iSJQWvmoz2SZZ%UJ_7zCLP8!405f)`Vf#A7gp|b@{^|Cw3=SXFx99)XZBF', 's_Y1#g7H5rxT$2=#DFumZ}5mI@CurUPMI2Z;=onUnoq9@`g{WPvu%^j+=j81?pqrFN>6v4b8', 'vQ+O~q`t^tu^naygq`l)A}*s?BnT^<-0qda$nLq?z+-Nn`;@<Bf`#pu>1^0r_|{Yl^wTLL=E', 'Qi9Y{nTV<t-xul7<1o57F7@I%(Nb2k7wi_0l*+ir&EHe8LkuZ4NE%TizBdB>Uqw_W93Je6=6', '17gkj>3=QVF+kFCKA3IfY*LqVd2lk=xDZ4x?A~LAn=#No@%p+tV!}#H274cJkW^4^kgnka*O', 'eo>glO;ta3HWMQFD_X>(aCS06l|`qc?(5S1Bz-T6hORLrmIK2lbuv;!$VCO^dQ;-T~h{_qP2', 'CnvNjzxjQ5DQvq$hpQKRc3<w2o>k`22plqUKYR==iL8}-@88rA>dv;ZIzclT8M@RWkA%FaPM', ';rS@#h(Y67vLULp-UX66(S$I}mXvNVHRUj)Xrc;)z)%7SdzMD$&?RKo!Ga_lH}iAJFKiZh{S', 'DAsGusU%2r1}spR6f3I0LVOE_2U?(&v7Gpx1xnDucE>-lPakq84(R6nUlDIKygo@4HVZ)0O_', '{T@w?zc6r_61JAU*T~fIAj1r5Nn&>A53->-}T}Tu5u;eZhGhkUC-k*1C5ad`}&HdAhoZ?L81', '>DG;fv3By-0#MbXQkqQ1eu8HznfFZ$r1LKk*_g%p#v^z^wim#3qN8x4IW{5^oG}Rk;AoxIva', ')n;ebR^{w?9+w|C!!ct`MOA={q>2Op{{h!baDSOlX{68M!tobmZz7x#zwMF_ECoD$d;^|ty}', '1E26(=*<hX-yTod?n$LIdg}V3MQt({P?^os3z+9#Pas^Z7A}(K)s`VYS(U)ZST8AMbYr(b9X', 'c50D3%+H9MN%f6JoDWOdIwpR@=U^?=chjc~rpiGqG%y%@qcy0jrjzO{hMukIzg!<gJLjtwA_', 'N&+h^irILy`lN*Pj|M%IOEdG)sMWc1WLXkq%NH8lvvi{w3X2HaR%M{jTPovUiLvd8h`fdHJK', 'ict=KTD!30)YS7%tJc2IgEtjPkomoc&J#y&;%u^7=4VK%i51Blvxnd#<cU6Za~U4?twg8Pd8', '&M4qhy+3rO8<L_b8vWRG};O23H^^jTe=lbw=r1ZH52r^HCFVuuu>wOCC`(tltr&)pzh<617W', 'u12?=&~T^aho-&Xu_fF9(b0Kv8^Uv^?DLnx%UOMi271eyTm$8hkrrWi'], 'nonce': '053a169ed635fb8cd437af46fc51a433', 'mac': '37c45160e833d9b48eefe4ab51ff5e29097d9f3fa700b2ac28d7654623637d99', 'salt': '3d76f4978b403fc0eb964688d2f17275', 'parent': '351e69a5fafb87ee', 'nested': []}, '231178281f717976': {'chunks': ['xEEerZq}{KLf8Q}uX(W)67ejoP1*JKQJ_hoES13TxZ3O{HxQ=BdxUFX7QFd^XsvM;XbZ?Li?', '(io$3@zb1SN-!OEO4j5mPe)4MYi3?BabhD#0<aT;Y#MnEr-AlPUr_Ml}J6k2H6eD2lR<3nGi', 'R2{=<H4_S;P>O2a<+`0E9GCwhT90F^n@@!)E9T51Jj&>VKm<G`-+B|D$fw8%<>>KT8nylxJ*', 'J44qIeQnXc^E8WPl5nc{>;1?zx2scr=o)D7?ibfH=Kf#gX95pEC%DCh8UA;4VPpdY8L~7(r8', 'klb4bA^MZWY}`o4~og4!0|uv)@1B;B#44PS8Jb$!qRwuP*vbLT1C={8j+#4cLJSBJ^vlKH9q', '!%vuIZQghbhU{GE@<ae$$~5c0G)IHlcP<5dvPon<e9npcX7pNbrP3pp{}Q=War!4Ss%wvH`S', 'HvIUz$>=r5hep^1PI7U_1`891X9mr0i5$z%#z1C4*S^FggN#k>=gq!uI`wknHUJ)htuFD=_V', '42qMkwuhF83J3_44XQnh#=ObI%PAaN-eN(@-WbV(upS%1mP=UTC?P|P$TLmP_oyr+sUy=^mJ', 'rGgw#b{8nw`Vy?E#n=sg)^E+Z!AViu!(iI^+6V5u**$%`zNfu17N#&mHga<;}6sG4D06f-E^', 'Nb{I_BgH%RAeHBP4|`zv<AZP29S`0v=_Wj8a5A8qGn9tGx0Zv8#6n{S&RFs<x61um}i4+=jC', 'o0?U77Pe%KKtmKgvs|2Z>^>d*&tupzW-%=xQ{Ii=r!|0U$69>P=4V95n>(YccjpN^56)6u>a', '=8^uS}|jqDA+3N~d&QH~C2DoRuNs{zbR}6pMGr$NMZ#4#ou)J!>Eqq{J=B-3#AP?_HN+SF7(', '}<xT=9D*x(P5VT;-X+Rm8dfdo;J+@!Vw21CIDxANh9k50j?U}f(=MmxMfGu6;nNYnj9~Rtme', '6odjR}hC#XOLujA!^AIs31;_YIry;?iGP--kgIuEk7MRLF;p!-UPJCo|vOxUcI;8{q00B1dj', '}1(NCiuBbL7JGZDWfyNnr`m3b%n5A&<WAlU$?Wsdvbs*3C#z7f=?U^Y1WEj(as))-MOkfapx', 'u}14e*<FLkw6dW~#B+9&9gOml#8n}hjO#VPZH7e6M{VH2HO|-w`={T^Yrj7f'], 'nonce': '149c7080d128889690281bb949f29090', 'mac': '89a74e2833162aeb99b559e5e380b4a93ee11cdabc8ebaa55e1209d0b5a51b3d', 'salt': 'bde30c4af34b03eb3cfa8ac81da700e8', 'parent': '351e69a5fafb87ee', 'nested': []}, 'b0fae26fd9bb05d2': {'chunks': ['k+@$<MDPpp6O@W5k|_kZS-k@#9ZXT5h#E&}xdLbFu?J?R8$*@>Dz>E;uXc}xf1o<ETrJP--&', '$K@SRE37MI>2hgjqOb4BSM3d-)#MwerZbMUklFZQt}KlwM5L9q9}(r9)5G)DDW)yx|K1Le@2', '&8H$VJ)5Wk`7S?iuk`Z+<DYH3AhUj-ZB0W=r5ibU{Tp`@-kNq-u<cl*jVrWhC39>R`X1mY$6', 'DmqYBb}!2VbK%Fh+ywh3e$L(StKP;rFs`QnJLNDOb2~k6w(_o69!B4Y<X&o_Yn#m4=0G44ll', '%c^(fV$ir0|<SUAHba?H|7X<gxuRiNZSYzUZd;!Rlf=ZPFZ!Ri{9>ejYh3t1}%JOd=%%a_fA', '?<t^K^1Ha#4(Vc<xyBlysK}mK+s*5R0d{y+5O*el-h!w;fn6DbKTCh&H>e|K*yAg67wUwyTE', 'f{ruJvzp+oa|vIt$$V;;$2Kj=4PbP)Nm*9JUH9s_=M95Zd8wFRBQhLY+|lle_8+7p3s`!WJI', '*>UwF`d^K>b8z)q;PMQ|~1Y0-zqxq}v=nvfI$ZV`=zFsLXW@x^SHd~L--+%mk%f`R>4gs6L6', '@1lz;on6qsJ6p{5nF>gI>3fyvSEzB#5Eb^D&n!D&<lUmJ<9>j8T&i|xZ{Q4gJ$|e>+otMr{f', 'HE'], 'nonce': 'cf5edbda672c939715a00b35c16ee1d6', 'mac': 'f8e36783510c4ebd31ded918d6314bd5683935d16e52eb4239154c6acb4111e2', 'salt': 'df761ec47efd99c782a50b5fc0aa7656', 'parent': '351e69a5fafb87ee', 'nested': []}, '4a3aa1186f0b8132': {'chunks': ['&9>Y6mk`NgIg#oXoU%AAR#}DLig4?j-vn7QQ^)SJbV5=Yq|)XHE(KQ_AzxTL3^IKmSxJ>`7R', 'nHC>>x`?$3@zbCizr~rB_bR9TvEJRI$n*(&K-hKlkF0`tGnoo;cfSpC>?g9cd|m!(7~w5JE~', '~t!N|KESlLz-GYcAjJTSV|M)xy=XhaRUBf2{0eMANHE7<VPwQ&dBgr+o`U<7Ro`=%#>9VKW`', 'IJtsxr#O@guV060X6l1VU_fj9#-C~tWN9rBH6Z@e@#hs!0r4%#!P^~R4Z(_g*^H{_J*YfSB)', 'REBsB=$M?z#`(OGZYENB#f0#cIc1lULe7Sba@<(Z%A44C-6+2ha`AUugM+Rb2=2XniRqnF9t', 'KiRE)doyN3XTne_?_77VVDE}!i~5c(^a!87X}BwTdtw@EJ}hitjgN*#zzoJV3c+ZYdGMY@K8', '+{NTQLd8YN|Gnj0Eshye1%Ff;Xu}*#;9ze4uwQ4he~1e*A|~aPHqP+1GvLtdrV^c;#;Ll=W_', 'RgJlk(2*4bq_RN~9Jj{w$NgHJYetv43yJjA{#s88SL*nt8Hsw}HHF{Gg8Hb0vX2!2a&-63R`', 'LuE_*7(r&;hVV*av%aa?Jk5$CfSmOgGD_zRW}#f5X|MFguT?Nkh2&@RAv7J?g^tYWt_neoKK', 'W0)}o1MjpPoo3Z5oilyKW6TRNk%DnBDIe`6)IcS~7K@kuAl-E<NLr$1>Sy<aVI&0=!41`Q})', '&K^Q2ltorTjft14u{PT%^t)5~IN(${t`+7P#ak_GbF@_7(e$Zb&?YWuC?#*dGG^b$#AYSnZ#', 'ydZLSno^O0mt(fK+Hz+8&o$RhRx1w^OfOT|*trW~*D1rBkEzo^-E^ubKsaK!}(z(gD5&?&&N', '*94ZU&C?OERPhyK<QuwY*3+F>{GB0A`aBnMqHkSlaU`Z{BVSVxbpB6ruGGIyQk$P}PM{%%z(', '+iXu7S8}1BJw3kYHz6e<kvBpAe_xwNVmGven#<1+9Un+9dCY-3mKBhr;#g3ztpYSLv6MD9YO', 'HQ$FeJhsqXOQQiP1sjG|8jy_#R6HZ%aCR4r@O'], 'nonce': 'd8ce8ca2d87c325b53a41617d68fdabd', 'mac': '8aabf1a0697e5635001d2f17e3b6b50099aab7a78887d7d824f64a3eb736a83f', 'salt': 'd352f4a69e021bd8108fdefe20690465', 'parent': '351e69a5fafb87ee', 'nested': []}, 'c63fefd157e2c981': {'chunks': ['MTkfD5=owaEzrh(*Kr4elncZYSMhjk9$j}OkTY7`jG=hVjl(ETq=AGPaZO2kEyOq+@fL1Qtj', 'I%6|42P17zBglysyR0<TG!lR(1W*JO<OXj3x<PS+rlcIE;8GpiRvy3!lz<)qm5dyM_$PBWP|', 'h;xfzd)!&<=pz+jqOoC;%R#y#TIInSUO?)=A9+FNr<$0t%Hxgn2;$jZ!YHkp2#U>c~)L^FVl', 'Au<L2Yg(kZb+<j_XHqsOGJ+T^vs*mmFE5}ArA;3o@@3el*HRMYh<zZ&?!B~Zs`|63-->segf', '{WK`U0hQun4lxV+-)1FN0Ed%xMyg*LYA?MdsKsQTlq9%?tb`}GyEzP<psb1~-Ti5{X;F%Ys0', 'PO7cVL&$*o@y;&kT$mImh0uW6l<a;oLim$sSSxelZ*}$~^F)Yer%A>~xl)pRUAI>5$53YbYN', 't%iwx5`B#>Sg?cghIQ1~8)J{RKoP-O5+}nwsfZ6&d+eO8|T|;X)2Pft*f8tnBCLnH^fbSV7v', '=PlMqQ6w+v3=-^~lY=AJWW{st}LD*M>d*$ZMsn3$5yK7V+UpLz`&xSiGm%JrT0w0Q{{uKGxK', '+VMDXn&Q^FB<MIb%QKWm;;*lgf$lTd`W7^06XJ*pD~F3{S3IgdiMsu(w1xyY3vDjfAhGv*Gq', 'OS4VKt!r`!Bau!k3?3C?gROTp-|dCBPE$3vF(Le0cR+i>D;eA-W|>i}v^t@{<yBn-UAzrcUA', '07Z5WLaa%ZP$7mkM!vH+TtpVlt6&D>qK~X=6(b+z=hfrqcU2$(SW~WL46YUXEL<?}Q=%p5?s', '<3FP`s=5)Y$XAplQ3BRO0TLm-%gMG23@WcDC<(5&1{N>)XG9#Kra&7KfLjcnJ~t=hC#W|Al(', 'U`7}k9+0K#Z4|39RRv;?~p6<k9d9^=&{1JyXtSHGZ0a(lE)S+nVYpqc!TjxL(Zz4Xm&9(@};', '6SPAazBO6PS2*DEgLKErK_&e<1J3Q(4-2xz5ita>O;IXe1nP1Q`65)ypf+<PL6~iHm+@{S*|', 'ny2DAx+!#iKlZ?yXmkGw5911eCE5<xD)@XJj|c%=PYHK4`2HQuqlC(aNnx@^kHZSS$<+vU&0', '(tz<ntCcgvtXzMxvT#vHO-}Tk(BhDs(2hVWR#w}8#R9BVboo`94_XNjv5AW{=%#4?UemmkEF', 'V4y^QDagL#eq&j79I9)S_AolEHlx^ow!$Pp09L%|DS?K58BK2DOgEabat!yepqoJKNrL6l#b', '2e{=b6l`P9+IULAh!c(PPbXWg;Q&-qFXxBMiY_vw0a{7Tr!d#vdI>OnfRkX1QgjZUnk^{C}0', 'UyWERt+3xY0#x5bjNQw@i2a|R}B|iZgRa1v0&q3aS?`NHq{0cSrn6}BWs6+&6U3Zz4?Kxy2}', 'Q8YCAC(j&htv*^)3xdJ-lNAHF%9ns1=;m<8;A1EgRtJyNVxDe{B$Y-WKv)N-dk5Qc+83|z(8', 'm8i|duI0ND4dPk{7M|9m>`HiDaf68L'], 'nonce': '9f0edd081f173551542e91360f5d7d8f', 'mac': '337c1532feafb46c7fed4d10cc8bdec5506d64081356c0f2f10521d14091e2fb', 'salt': '2034ad78e2a85fe42be1f1abf1044f84', 'parent': '351e69a5fafb87ee', 'nested': []}, '90158190410c0717': {'chunks': ['FKj@}DrMO)zdfRwu~GqqBUb~oe4dn$EpEC@V@k>dY+mPx$_N;CyqJByIr$}=6Sx#b83D*K0w', 'EZDnQXSztkt=k+X(LZl~M?nvsN>(llbfnbO2UZgPBjPcoNA;&k40DMsdT45u}jiGRc<wj4~F', 'ABB{vvWn9lv1{#U-q!8}Ri@-)`j39s}Vrx){pK_=sI~!(|tA2!!%oa?#O7wz#AIJ=wTXB@XH', '3e5kYu51;_STp>-+#a|l`ep@)_P@<!6<B?nh{@C`*T9C7m)WD%qG?Pri@|s4{Px=&94>&Qp~', 'Asu+!r>AyX#0iz69Xr8K~rE;SXG#tL?Je1HxJ%!wDU#AkdgFe8n9f9%G?TRxtbZS`O2%=Xzi', '{|_kZyd>K+th^T^93g_?8a6&d_EPK9uzFY_qe3K<iFvn30zlv%?^mSHIFcswzq8@r?;PVq=%', 'O()IdYtnn+$FkT_Wogb@}{O-g>kfxwfb%%`p`(%%*kfTQ079JL@cp<IcAjfr1Y~EP!s0A0nF', '~*t__Vjk!Bi2F6QTd8qrCQymTuA+#{($fcHAx8!R_mPGtxu*nfW4_l$ECx@lQhZNd(R4~luK', 'aIOo{yTY+TnKpe*-X%$=hwJDI+~U%aZ)6B)>ap+oj1tSNw$`rk+oQ?MmC1vBWL~gWjX{25yz', 'PS;mpAk+Rg*oLvDOwSd%OXuW6Ykj8(OT*ryp3={?AkjxDDLs+{Gm0DNz3zBVGX+}9%BRS;Ut', 'Lv^aZojivZ^yc=D3$Esl*sz0@M8PIqDN1Bp_8|SP@igu}&+gLq4D&Lk=9f4jsD4S!{|?AT#J', 'oenUr{ark?xCDFBfl5==c-YbQS@ZtwXo(E&7A_q3SmUfOoTQ=`~oRY-XFUdBJFdqDS~3dl$?', '|mcT0fxZFpTL(xWb$c@P`i48?rYe8fpBt;dGg=iCu!s1=&f{?G8xO5wsN@+Fm&1<}Ag{^k!P', 'MwOrcXyQFL(;rj9KlxLYe(H_&PCw$#+EiFq)rOsJR%XVK&P!W!MS5bFN`KU1)$M((q3BK=j8', 'OH-I755LxFSOFwv~{2B$16%TlS-Q5!DG^T07S&XEjp*T}=Zq|+tqLu)GZ&`si^3*IQK0}MK}', 'ZvV1wa)HrEUqd~R^C*1j;k4R$0>4;UR{wqFe<d<wrvO-X+`?Ct06cp+go!J|jC926s3;6('], 'nonce': 'c3f49591c976511679875fbae8b0ef65', 'mac': 'bd782ddae9d9a1c9aca311c09b96e1bc1a58f472ef4ed1a4f0f303da8d3ed4e2', 'salt': '623feb36c9c8694196de364668419678', 'parent': '351e69a5fafb87ee', 'nested': []}, 'ec4405a4c83c618c': {'chunks': ['<S@pEgqNY$oRB1d^ey4J$NhfA8mjXDRO$55u%y{IuFqg3ENO}s2AIVz5g_DfBpQmup%gI#(7', '5XmD7PYJa?YBsBx3^aj+(DCFA@ffcoXxP(pqp!!ixv9AZULfZHM5=(dS|p7L!xXAor2}q+zP', '7J@eA5{Do&Rb6r=0>$(-x!qJxBfer*~9D;)lI5;t68yiwy(R?m&nngiI@-G}g143zU1C-2B^', '3J~(>e>)#>VpZ|X2f1leqE<2QdTn|D2!0~F_<YCl8gCR8JsB*geu+x(M(cCd_@3pdCXqqI8w', 'xo$*`dhfc$+#zvrld!66C$Ffr|@c7U`>HzyVu5>{L&=OO8(td!;w5|+fajR4gW#sy8kge8h6', '^cYum2gd)yIi2>Fe*lbR>r<S(*uUs_pm%|$*r9)5pb1>Eeahl>0*x`XRU^>4ZuNy^HbK)f=$', '}yL!}o|Abg8al8>WX00(`xfWL&REtQgpb7tmCE!&SffiK4wwjtx9bXg!+5^%PPH5JseeeB_H', '(4$PYb-D$bm4r0!-j8KX&=l;V*gvrVy+d5sS=eQrAE9{AwR$~=@PW8R+?l>a8XxUy)+uwmW;', 'EO}`3HsP--YdL7b${%FP#H}40(lG+lp#TmXWD3Cd?^07ag_BLr~@wO6@>V4sU*g@1_B`ZN>g', 'P5`&(O6*u4=vJL*FiL}iHHlqI3FBX-^o`E)ksAo2FfOjko~p6L`@pIfxBkUZ6*cYFR@d0~oX', '^ISDJO2d-zw&Ln0ImJb<%lp(E9|3;+;mrj)o(V?2b-Y3eZJ4E49zGNRC^^@35TnicG&s(|_i', 'jjz<#O<M^y3iuH&63cI5#HeRoO-|pB!@?6d(hV-2V!i(s<RK!QtKeDK5%>^R~p3H}?`zLpuh', 'yYDfVpIfwao(D|iBj<5?dW3A6FPGzC7=bF5ODhv8Sk8c^K@)Zjt#+1zo;m%G`%*BWh1JmyB_', '$00e{bK+Mh40Am_>+R@Mt*4D^}h}E<uyo;>9AgJ'], 'nonce': 'ff8d47811ae131ee8ae5518d3bee43a1', 'mac': 'b4d7cfb836d120d3b2313fbcda97b9bf32bcb4dfea49a7704965fc9a6e78c092', 'salt': '845f3b4f0f5cf8dc48da72ad0a2ce1de', 'parent': '351e69a5fafb87ee', 'nested': []}, 'c617090bd03c70c3': {'chunks': ['-#N9jiEo#nptY16u$_KNU>K-b`M*^<esgAMl&zJESm+{Qo-2eba50Z)B|L`BP|%p!Q;GN5`5', '(LPk1$a+H(WT9mq&`fSxz*JUX_mJ0xr1DTCgk9^6Ni^N~sw@y2*VXRAirG)a3MH`h?KpCXNi', 'dy&9?G+sHu07BcU1AVa*aI+CpV4pf27ud`^*L9j2Q9)re&=gRChW#*8WtmFTEr1)m8N@Oh>N', '3*iazm7#}=~-JMh#?D3?LP#Tsony48i=W$VyJi3mfJ(`45ch6f%?rC{mG(}ozHS3T_a#87+<', 'Eq>jfe=`dwu53W;D1Swf7e6~v5M+d=L8+$AezoA%m_st;HtqQkwBL>xJmqZ-n$m+Y7mExXk0', 'v4T#oG~^b-2ZGLGyc3HRG<vPS;_q<pbK+2JXnGTVc2Q(S_jrK{zyGvR;=*Ci699znSIn7s9(', '=F{oA9EZX~`*!n4yi9KoHy-xx5%iYymC?^FdY){A6b{IEhXjw4EV>f7(8MoepXKyasvqfo3&', 'wK`pf?&-l1Y(~;e6>4A~g09QGW(FQYwLH$|2f<JB!9KmXAxQr1hrE=i@i!b}yCk*R$^Do0Eq', '59Wh*lyl(tm5hW+!4}x9O^?OBb@c+SdVzODkFD@%^CH1Xqc(bO;=F=rZCc`tC+)K%(vkJl2!', '7L;Bzfl^fACph?A0Pj&~ZEh-{@!@Bj@ZHs9h9kORPY6B^6d%PYKMAJ1g|)DrhZ*>8wx#6^}X', '<{JZHS@zm6bE7Be@h239T2!VE?0@6c<J<k*#UJs5C4&d%GFu5`D8Nbxa~zUqSrxJCgpb9ye5', 't`(x7Ys67tH)EEVBD$l&^o#<HKjNrA$IVgM!Kp4s^2^^yN>kKW14|UARceK~<kz1u-#Bg-`P', 'n`9Hy~3_<uLtNK)GTIP7fgg|>G!pfgrr{{2#4Y*CCo|lsIntB!}'], 'nonce': '9e91cd98cb5995d1caa9e5e54c3fe9a0', 'mac': '7d3ff65eb7c5e01f6b2953c91cc4d63bcfa35f6a6d7e9467e3fec7c792f161e9', 'salt': '53a9aa57f5bffa38fc376308429db4da', 'parent': '351e69a5fafb87ee', 'nested': []}, 'e9c309bc0d595251': {'chunks': ['o{y`jX--((=Q$MeliOC2<4PM29$wd+^>c9d7+8XeFnG=;i3sxi`4bsA+Avhb+Tp#IqFRm+3Z', 'K+|<6ooZ5+T@R@~yBjQK#qlK0#fo)BtQT@rB4P$w?+I`@Mg&c6O06rzOeaMhdd_V%S_t|1}-', '|s-P%!Fm3{kMBk(HlgZq6X$EAj^Mxx(>Am8vFjA1ca}{l5c3HCIEivaU$7iEui+J~z(9>@I@', '}l)EYecJQNY{N1VPKnw{e8@BB^1?7o%5DKW#46MuKhW-uP3(q)`oy@1(m2OU4U6hrcj_(I@G', '9}r90!H6n^hx(t9qP8s^-r{El>+-3?Q`LMgJlR0GblYao+g8kx#b-zY0wCq;<%NiuN|3SplM', '!G`K82Or?&v-NIt7SXqp'], 'nonce': 'be046c126d4b80708f06d0fcc9a3bc9f', 'mac': '658eda83945efb2de1698caf0d172b3728c07ead10bbd5e87403f761ae9b0d68', 'salt': '739de8b995d3205fc6c7245a68d9d250', 'parent': '351e69a5fafb87ee', 'nested': []}, 'b5e2339eaf28dff4': {'chunks': ['1^qL6I%!HDkSR4{R=<P>8U*|Z?Nku)MTW)g_LpdH_Wy`M&%=}tyLa<$7TJ<dxQl0s#p<(`iU', 'tI&g$Y)k@WYt#$GBNlzW5>s>VbBcns}gj3O#;}UNU=)qS{|KAfJ?xIt==(Qrk3#>E=ckYPB}', '(;F?ee%(BI@%X?0l{d*>5YnI=}SX~HHHRJtrN5I!|ZApIlCjE6<)wVu7Odw6w*y1WVCrVGMT', 'LoE~c9e`zZ8nPX%gSDUh`g(SK=?UK`20X(UlEm(BhJ_Q%adH-L)l!C?sDebblEc2zz$cReR?', 'nO0wIbKIR`<$`LF4ff#d<;YcN=t5P2yu+MxqQ)5rA7P#z-^vJp~)0GhYmq&}Ugxy>RKFTcPz', 'Z-HbbS4v$O%Us7cn&}zb>`e5g&3+rE-Pj?#H89EkQ7rY*eCLSw!4U~%tP~bs7pn?rmIaFd^!', '$Ef;L>nBB_Ef6feN{IIGTZN#U+cIztjHrV*?}Q&pXrcN?oywC7wV=^{=2#dN<T|QG5Ty-^-g', 'w>rNOBEQ@5O2Gyx>*1e)oM>E$>%<ELNZfSgNieK>lg^YWk&JiB2HfZdMux0cbJT|+9ANp&=)', '_E*zzj?9T4SJu854}K2Nx{9P<PVZTejfQ{@*H4e#$FKxg$~Y%&{F%8Il@Hkdw%LG7mIUT@!T', 'Px6-@%I-e5M{YCo0O8C~kL6T5;T^;HYKuwMXKxSl>wMoURr7*Z|{e_dlZO%d3?i5r)l!Wj}t', 'qdcB-cniQ!Eg0wg(y3u{BGKRA79^A!<TzO}W2Cyf(v7l8GW-0Su95f9LWyU#S@lPyGcGR&^Z', '<^1fcd48^=TJ$mbK^Ly6Tf2Dpb)9!6{9x=g*`gY<O=PZDKAZf5d#KqLI^0<z_P(3!1Jv!e~_', 'v3J}g+xzRsN73GDv6^Zx1&#Cfv)4hFl?G<L%(VrPzl^MltS|i|-$(u{0?q4Je#ZTfxj%=~%3', 'rD)a+s3(?%1gDvEG#MzNhYolC;}3CmlI2OS$ywb<K-&dp|`REG((F2F^M5pQt7x~VMKrmI#E', 'k0w*+qMVbLPK#uxss0uytYWfVs^$|4!OhM{|a%VMB8UsZJ)<iUF@;{lx6mJZ)~N8XUAAI3^s', 'CCK;xIiv`xuAS;<T?0qetxKEK%`?<~LfYSbnBAx}*{b1c?|;EAyZE<qn!7nc-WB)hIs^KyPT', 'bRy@gXM+!iE#v1e0Zb+CwxW#J8Sjj|Ab)XTu0-nYRwi#)xjr?7kTvnPi+XJt_r@@3gjlDFo@', 'e)v>QT(WT|i2l}mjP?*FM{Vuet2{1s3%*%2~JAGd$U=9aA@$gc=fFX(^#njR!$;^%~?dhxQF', '0s^EgEX=4zoZnRxn?fV(bgm5k&qRK`)eTO;@beOek5Gey6%$&b_K*RWr;)R#D%q#FJ3re#pi', 'TC66ZLy#G;}<3B+cFI!)d&98`i{ksED(7C%UUA9su4{6t|!be_8J&~Vnx(<g4q`A^H$(;S#P', '3ZcMkH7Q<%6!7j^%AbEWz^+uRgitu~LtW_C+e-o~$Fj|>qElI>J9o?Pa*?zQjw>2r`S5Qb_L', '35hjO23AeGAo7)aYnA>hIpIi1e7%W1yd;<!`?x6Yv{axx%_GDs(%~hCX;mg8`p@1jtGi+67X', 'X%M=tDsIVD`e9@u@g^jwr1*Go!9EVE<Nc@Aj9WCMN?XQ_XK&=Hmte@vW<!~9bG7E5K&rO)H4', '}Y33gTFgfHafgv+_Ouxi#UUOO4}?1|D=_5>m1a@9-N6azgDT`MOB+9!{%6iZOL$31rgLssii', 'RjLGx8ZfqU&4dV~amdr;VM=c{{Xh;}GG&C?gP{1tyrP%33&!(vQshtn&kF~_~FP_odOE^vvL', 'd!SUfpU`TTTGOwdeGvoqIaL&XP$fi%|5`{ST-aO>`4w-w?QF|`ggefs6KFbQ&oXQnZwhvL$_', '2W)d>k90NxfYm>CaL~WuH&9`{I#yLO*NFqbkITS?;N2k8>N3H^L9$V2f4<Zmiwdlh5D96xrv', '9zmtLAgl2esfcH<M`frzQ(8Pe%*&-Gx{4u_D^L@kUl^Grnvb27$!vh&Ws{a<<q4Q~t>`0Pp?', '@ZXfEjCd1A)`pqNZ>z;9^j>0aJm;~)ps_wn)dqABL+rxjHnfjU|1$%;iR)$_{6$+t~Mx|=$8', '_6ElMo*e%N4BDyUDyXkPsow3zm|)?gnwTnMqyU)KiZN!|WOZWD0a=3Tu(+k^}6X&Qk3tvn)E', ')r-j9y5g(>K0D$ct}F64a@M35g*~HvJ{-_Uw{FLf{uW@hL6sz9i-(*E5_ah+JaAcqZGtTh=q', 'dXDzN>X7(>PQ;8kwH(Md`U0IP{4f(+7+PyC^d>CU@0@>EdHK%gp-98KQD8L*ne;H!>fY>d#z', 'K{^vlw#G_9;'], 'nonce': '546bafc7fb4c08e4c8926482904dea2a', 'mac': '9262c51fb6ce9f4b2fde8e65d9cdcebcd4d4ffe4c0597f8065866f1c71c2154a', 'salt': '2716f83e1460d89271dabbb529dd51f4', 'parent': '351e69a5fafb87ee', 'nested': []}, '22635c61e56543df': {'chunks': ['F+>jk>_r*F@>M*bV%ap9YL#V<o#^6(UTC1JCK5-#@O0qiz}t-Qa#pz5%!cmW>9FDVRX#$+pr', 'L=W8@Ks;O?p4+*4%n>6!KjxsdaF`eB`zm=;*285wIFl#{a_L=yZTyT;dtmrrq$A<7q8&fju6', '+cX(;;bYLaPc$%n(jk>i(6+OY3u%aR3jg=3M)@K~>0iFAIvSG`|i}5_~l68{>mBVCWYx-VXd', 'VJt}9Tp^Yi4>E9aexrRdH#IEjQ+r|JFrAI)34*0IBA@nGUHzRvg=2WYs)<8ls_N4PMa24n`R', 'D))Bd$s75M}b@wn1Hat_@9_T3JBS<k(3np9hOT7Nm{6I`iSs@au4+71YEUP+gjYXnGw>?nz?', 'h)B7n;<hD8oHh)nFEq8}fSt)lNCf?Dixg$S=vbITMd>*_TZLE{<<(>B<;aeZgPN_bv6X2O!7', '^Zn**Dq|SK_NfKVW-)Oinp#|Iys92Zm;y`m2pro|qH?W{Os!yL1C52K{h#*Xx~0m~|`q_i$F', '%j-8&u`O8<AR^r|naT?Gg<JWPJZei2%M(jk;K_Bd20ej)_q5j***<b^J=O?zI&$rMC@Qv-%4', '6z02@51c3(mJgqduB|~gG#O@*~fsHoz`f%uP4-hsz`$eQHn#T8)=^?=GTNjlFX96uF{4aO@%', 'l^)C0*lmM0?TZ!w*ooMnX`f9i;1otUrw#ulFmOgygDP^|0dpS=^&o?ZguVTmPGm@NE8y~Fus', 'j;YyYlx-+I4@A^`U!!|zJ~T$RM=0e?A=gw=oaA(j_!n0X_(piQLkil>0HOAsz0mw_Dh6NQ'], 'nonce': 'f3962de025f3e2223290c5989d2ae267', 'mac': '7d81c329464615bf1426372d81a845474b917f37c03937ec5e4730350e921ac0', 'salt': '48169b7846e08c50d0c5a13705caee1f', 'parent': '351e69a5fafb87ee', 'nested': []}, '71ea025fb56d939f': {'chunks': ['BH7+*lp!ULgIk5C`b;$8B2+L!$iCd+{0kUHNaE;(MGX)-ll&`RAA|GXwul7w?MxdoA}`eU*-', 'GpgHyiL%C3V#p-5O83Iw_W!>pCr_z(qc^*G7b%eiZ^Wb7E8<*fQhwi9{+m3spa3>7lc>3okj', 'y*?|(Y#cu5dM>$(K>LV7$2#(!~s)9Ja0l6KR90I0{966VjB7Zcsc1MRYz-F*7|A8!jJ+91=d', '9^D?v4t7AyzX9V5IkDa#DIFj%K;Stg?QA#=3&o_i-N0GALcuhTM(d`VS0g|YWKl+iV2eW_!G', 'J>=iO4@vTi@Zh@~O%K=DCcu@GnGOr@MV8-0!S;Btz7jx~g31K=!$W@1EjdE`Y)Yu2Y;ryJ+1', 'gV6v??OBJbXWIW&jLfD2Lz_Vt8Lj(*WCv`K!Ko{S?kigjs&LS;$8cs8=Cae7#~De`kof)wg!', 'REFdN6XbI)=onNhZ63_h*3?b??2Zxt?xVC7}@eY&!)Fed5xfX~$ri!%zswA*2`7wCA=b4dcB', 'q!UG3)(o^&NnpM&VhUmDTuOer@0DP6&0jy+I5O!O$;5w<1z$g*fN-C+t9%%N)H^nAz>kYOwh', 'ix$WqLXM@JR)K?F1QpOT*9;sP=@^!C6XD-3O@Ef4cR-OXZC064h1^;hY`?i9877Tf84og!U`', 'z<n=Wm9`5n#X>^y;SGRK8Cb9Ggelg&lnOPNs*SF3b!_g-V!FR*LSpo36%FvDgh9mDk_-xLaN', '3At<6NJ-|64}3^tLEgZTU&>)1bO+*^Awt#(*ec{8hX~gwdYo|x3I7m7o{v~4R%|ld8T_Nc7$', '10}1(NQCF*l5~Y*#w%5KsiwC!Ahw;EwD$h@u?gSd#Fn3~+Gw#xS}=fE4agxUJ=##A=WT8`rA', 'Mgl06{6HR0R>(4X7-o&<d#2@i5^@G8LM6S^N20U3Eq6>c4uFVI_1|=n<@i0e`WnA!#QW=OUs', 'A}#IR{=GFYgyfKJ1?4=B(WW~O@k!kd`_-$VZ8(K(RrnvY@%2RcTXm++-PA)tz4K>WT9gG8NX', 'n8{heu-T!l8Uvc>}$JYuxb!~+8^_CIt)%GAR`sU<b@10k1ufmgwT(GY|_nua)W'], 'nonce': '50e33aaf4628c0cee5cd60a39d7fcad2', 'mac': '96543cbc3843de7f399f0c2bf5bf0dfbecf5406d8060c0893d97ccc9d03293a7', 'salt': '558a7613fcb472c2e32850bad32b60cb', 'parent': '351e69a5fafb87ee', 'nested': []}, '326e153d4576fcbe': {'chunks': ['_yWLjo*aEt`o|_O%n^adQMBI$>BtbEF=55F3WvF(>W5c%cuHi_;8!v7T!l^!`=O)aX^TQN#0', ';<&2WuorncdS+!IyilWG>UWYNfDYBvhF4v?}~f9rP^m9d2<rNPXSNDE`F&gHOe^+mFQ}kJYE', '4jdx5(`yB<l*3YUH0%jk_AG{jaMHLozF;b$`-fn|KnUg3&Xt0PwA97S79r&{<3<}GM0Hy@0X', 'vwrS%Av1?'], 'nonce': '4ad5772e7540fe319ad863712334f6f7', 'mac': 'd2d49b24daff7ec196cc3460ec1024a5e22ea343ec083547687f3c61eddfdf0f', 'salt': 'd557c19cb88346ee6776bd0d4eaa4e4d', 'parent': '351e69a5fafb87ee', 'nested': []}, 'b8e572c9d3b7ae64': {'chunks': ['N)@cIw5J~+^+_H07H;F`<OQr_mPd#H<?dTtVsNm2Q28Yr?I1}EswMD|SE^PT@crEd=zSJXjW', ';oO`B;3$$dfMpr5F!DFL?>9x<JziGu02Qk-XI%D#^Y(C&W$eL&ikcK<0YII~5uboP}2WKjQy', 'Wb*+=`3tMVGV%f?UVZ|x6n%HPQt)Ir6)~}bF6c94zv!tn(prPwoL|&@YmI4+mh}GfVv~;;9Q', 'Nnb4>pK@R6lOo4M{xwj``?Xyb#vj2pcWm->A7xUeVnYaDFnMixQ{v^U`JtBfsB+*1DlHn*ma', 'AdsM_|`W+oH_?0|RQ8%ntIP&bf(wImgn?NuA_8ox9G=Wobpk**voisvSgkk*a#E%?1h*tI!9', 'JTWhuJo*i&?vVWlFsgs0Ou=U9_viSH^09N)fKQPk7IG;ff}($6PJU3Xxu~e1f+vSK22+ZHq1', '>LV_3e#@{kDer1(tX2RBHDIPymt!iDUo*0aRCf=7p0>&gX=~qf}bD(y-Zc3%;Y0xx>b7PD{_', 'E2F4-G_KFnKc-|rMoezg6%0%p%dw5>k7oPlH#6lBlc9jpPwa&;Fb7x*buvgS$_;QZAk+uTE<', 'm2TmPw2;5{EG^FSA>(>Ubc>v_(tU?MWwSMm>sFLy<Y?x&z(qxu9Idvl}3Gopfj<au2?Ne!$D', 'A353Ck!1NF}&a!3?t4`6~xU$pSMNdd2$CRp^~#Bq?~@i5>};y0W|r|zqn^SnNdD;>bZl7i@j', '6#lNhIhRckZ};;f?4W-@1}pbK3&EfBu*z1Wg5YgB2adK+<09sy>F+rjJ@sYVw^TiZdeGu$m1', 'Q=jon#s_kxOwE-MXL0M-o9CMa@D43bSE~RbBFnW7$b42U^l~QVkVw_`Fi9OC&$k77A5)*mdq', 'SUqYi~GW9xNRsBpymZhW69m6vC%8-S=GuEgk(vaZs33mj-3qQ?~%M^6MqY>d2G3BLAF}xZgD', '=~Mn8R}4%9!O#2mqDK%!3qB7*kpgq_;WkwKx^EvA&XfO_96B>F+1N{Dl&2V8kN{E?&2f!$v(', 'wendU|HZ1xJ2LBHy};EysM{G0w~)E3MJkj@+)J(!))hFHX($AdUkfBf5R3lg-#?kr9JY0r6y', '4MZ_$EWm?lT=fXLK@;6L1qrUWCd|CW{vP$2tQvVeKr;Yl`{RW`7p^1;^P$y@o+O8&F0Cxwr7', '%8!Qd20j2O3YLw^$3U@pFFB*2a6jk(K%Z=Ig8dWRK=7{6yF&1rmDtEsEnb?qOpmZ$w1>_aGR', 'mMhJ^DAiuSBtwjN|>BYKUmFMw~*TuYq^hEEL+!Vm`0Z2_bXuKA9htSaZzn<&PB&iqZ`$*6|a', '>s&MfV5(wDQUgL^kgBuSF@fIXqm@SeW>)g>VW#|I6^Us>{<Vn6Qy`Q=W6U@a;{T#uLflqKHe', 'fl7a&Yo&T-G)M`N40P)aVPoMIFS*%h^wEL*@l4qag8ihLx3u`*Rtd#INEOb<R?XQb%KaS!L@', 'c~cNA#VkKsIwuTtR6DwV{eN6i5fP?3(@bt~-6S!w9Ke@|Df-A9fU*?NL3>dY466|-R$+Ir;(', 'Ro7Rh61|E?YD%h#kt=Lt@kTu+~4QnFTQtXh|Q+=~qB}^cfqhbPRA7Of=_rIc0(XaiMB;Es~d', 'DaiwiXQvKK%?NmY|VJbT>&PQ%D9qR(?$fAiW%?+|K`*dCkV#j~I0Hr9eZAZu1j!*XQxgN+L`', 'H!el7IhSOPpZqyY`O5#^BJB-WD%c9Lk_~M))bZYRQM}1q&1;e6%m()a@Q!Legn;T!G8nP*Ik', 'CV7l&U)yu+TZ9&UX3Ks%1qnFoi&{I0(XZBX1qLk$gW99z>^WP(1GaUo&F-7VLgoWt6o0zbFd', 'Ko6#~#c|Ez%uwN~&8}d1X<-U}-b%#?3W?J6Cz8<h=^p~czxRw&gJog+g{3qQWr@Iw8?mi45D', 'iNA9H#Mj7n(Z8A=JfShl}uD2MoEY)De$r0t(q*pAtK$=w#L2G>Q3CSZW0Cbcopxrh4LObSo|', 'H6cxO%cE*c1UdeKB`tIR#Tf)auG*SQxJb7LC?ROt5-<|9qAM&-u_g%=U^uESI$6?X&qo;t4q', '_#W;LdOs9wd{_xL;Cd(vFj#Y-ou56c)eMj)<VeopTwMDJjaH<1n!8o1U5^?ye!^(H;yd^#If', 'g?wVlQmu+mfxu*8Yg=lk)oy&Q&ce>t=clYI=1ug`+@5-SxM;8r|Z#v>0K`U}j~!|`U8%j>+U', '{>PTb=Irumj2BC4<gsiCwok=t{|=v45)yAK9xb!z6vOEQBpH7l#Uzf7WJh_;D^q)|SgqW3D0', 'kE*OPu~VzxFsaoapv&I6-bL$RfFYt}F4vb$4qPUB>~K=jWayR-ZHF-Ge=Yp%%D~g-O;VTta=', 'WC}N&|v_@@pyf8dsfSF@6z%Z#Vfwhw8g)^y|j$7UtFT9hULr=>xU&c0m&*ptlF857jU~>=}^', 'Yehq{lB5fnh75UeOeiCrhf;$<sa3R(OHw|OML(C86={UB4xHv&c@^|^$dWE$5LEo?6F`@^1}', '6d@6Lq9urAro#K~W%a%v_(S@f}e-ue_o10oz=T{*jr!OJz?#v<kYF`eFe;{e(?b^0)z#P-}F', '>5;0eOZV%rV*C&USBxt6;g80T(VOh^u_JGb@v?X9c0XRHqt+o8PI0!k5k><1K*akNK}ptM^}', 'imJOYwQyzebcqhG9YHtZ*RSgGlb~UV0%vTOvOX(Lz0!MwQ-d)DsPQV2%f^^BQg%3vuBlUZh%', 'A#Gm~nsc}n#IJMhD#~w%nui_YFmiRFs{Zro8HS|a#$b_#-BAcAcDdn$jOlNJ<S!;u0<ip=Iu', '|}Y0J61nhuUMtdF)Bt<1o1|{<&W`6=tJQTKu8^Z)JeBO*<0h|)yU!59Hj;%u9N_e`#1yz-e|', 'xA-2cCKfpz2%II!qf_0;evN4&@Qh2dHE8aLF5GM8!MFG)_l<K3oHZY|`W@3z~heR<R=qBpQ@', 'i;h-TOtU?j<Ri@93NN<KCm#*YxxCPmtN~QQy&qr9M_|Zp;)Pt|l+mCd57vyz7aR@KW6)_LT$', 'MXfx!ep>4~+IQ68=<~2yUYy7uZer$9RJJBJl{ow}^ln_|113Ae)@A(hJk6?3*{}@m#y)BVx6', ')`UKt7Zf_3(&AH*C=|O+34Y@(KWn^t~*t5Eac26YMFEPv+l=P!K!FO$R4o;Q=f31DV9hFAdQ', '_1_BP!n#r8)lI8c9vhsiYQ)NHV)4;b2&%ppKZ;oAAuh#R>m2M@1+JYqo8OtvwpxCo}D!wg79', '3^`xoi};8|bQ5}47m;rVrXT*LbSrrVh^vzjHfv7{lYV<cxs8daWI`>^HhDARF*D93t{x-xIE', 'hJfn5iL6S7BWoF4+kg*NHP{$q1^_I&LzQi6&Nd+;8bw71B{5l|wphB2s$O9`c(+2mU`!D`)S', '&1b<|IfliW4x;O#%pBG<23eMhZ53CRRp4P8cbJd6@{?0#Cs46d5Arc7it(`x=^=6!Z`{Yrml', '!?W&M6$9%aO;y9fF*6O#Z!JUW!?zDZHq5xvOJRgYl$k$~w*JejM2)SdQD#|D&8g(IsKae$xT', 'dW@7E<0Xp3XW=gUQV1nbURX=e~-&rLY>VG1{cKOttGLhWoEn}1guV@W-N*7xzy%@Rt;gv'], 'nonce': 'ba4c39cc72b7ddc4aa97f39066faf4f4', 'mac': 'a6a07b98476ff8f21a368c54661258b04ecad35a369ed132bb523e9999d3c1a7', 'salt': 'e0de5bdc6edd9dabb615da4b46666c0f', 'parent': '351e69a5fafb87ee', 'nested': []}, '351e69a5fafb87ee': {'chunks': ['M6?=NI2oyv0ZHpT+|I~gQN|waP$qkqJdt$1BZwj*{VMfyNGhb0jwewXaAILVp$a=H*UDHW)^', 'GfA8$u7>!lB1#<VA(T!A9b}J}Xyk>DLjHu^>#;&Runm4P7ru!S!Zj+15(B_k%q=dJG^EIaN*', '6EeQW#53<1!v;7qTTB4l^c#JFf3yChqX&IYG>SavO-s_~owwf|LG%gy#jb{Q|{Qr`lfjdor1', '$+fN3XTXYV!zgt%P%69Lccdg6|ud=v@(%iWt2Nrgfo0Dl`};f7E@X-efn}p-mOlTwQ=%%g-D', 'P(UereQ>=SWBXzW59IO6rxylUZ9Puy)5?D=q^u5Vh%DKdl+KZcBq)|QsNhsb-*P$%_fx{d75', 'AujUZB%#$$$meZ~cpB!&p(v>E1mf#?=7_x-Gy7P$T1OD1Nw^)`+*|_7U|00(L-#}~fpx?MPK', 'BFE2VJmezBk=_KeduSOR2l<!?B8u8_k_nj>Y6y6eL_+-5&wgxIA@D-LYZ2V^k71B3a|wr9#D', 'XYJ8Xr18l<o=;cJJ7iPP<S!U)Zpf&Jw*t;qc+{tC(M<N6+z^GYzs2gX`DLkI;sXTTbp9Dk^b', '!JVQ+#LJFPk%sEwnxWlGi;CR1RHnuY$Xc{F3DFP+PrVqyME*3iTk~9`s$+XLstISTY7J(W01', '_9=!ae_lURzaJgri4{c{~9e9d3ywt|%T(n~rmjfxsg&B9YTL&rLLud-j&Nzf!HFq*r);7~<D', '1gTpo$|hDjfhfk}IN_0!eg@1fX!>iuP+t4uhHK|*u^*H4e+tf&qc&q;J1S}7x3&e>4&&792Y', 'KRyv`0BDbDMI@9HCB5pb^EY0M6*aFk_l?UFnxczMOO1`iIn^{BqsEts=#49P8o$)bcY>$=Zf', 'Cg58Uee*CVYXoI7-3J>;o20t2$n5q>H;%vBC%Or&S!9ta4K3sxiRt0l|(nNjLj)a?mTO>2Wh', 'MO)o7os)S<b4<RJM>8zB*P><2ZwgDhVylCy!QhmRT(DR4ej!Ny&#sIxh8H(;9LLtXndQhW-f', 'Y>Xa0?hf!_mIj&Wx1pyajXI_uzde8ZO6?qX^u8q)kT`XP7D75SGt`I4y0m}@};G~PmQrI^w<', 'wIgb?RA8Y3#XlNaOm$a}$wpY}p=L!--Ud&evCdD`${6;Xkh<4qiWK}Be}C<Rq5Af%04ka!EM', '0K>7FJckN$vI`C79KQhzv;TF_@)uuD}_oUwmV5kN;gID&QWt6AC_swi+;G*BDx>0&jqdTw=<', 'Qb7FeVAV4~_eHkE2r&?5p&w`_mmOAG$$L!OU*3Tt)k*<-DuMy>t744?HH5{i0@ou^^rYcOhy', 'z!5`Dp&aW9EMe?X5?Nx$Sb8sHM`|_(GL%7Hr?{y2m=u(YQ^q`81?oJloWdL;;<F;PUj<8rv4', ';j<ECQ9snya*p#%-|H^#%9!ZKW18go{G5M!Gf%D23O9%nvB-c}qyPiVWEv~{QgV~z=M>-2<C', '|5hlz$XP+tzkeEp0d|@-GsfIq4g%jnVYCZ@c!3g?FH2zs#?1&lxchQjoRGpY_P))q+(bhH^H', 'Q+X5$@@gozngaJ+5nkZA}TJGqiiT;9za=JOi+$E^wrhfuWC8m%*Ppd{TXQ+e|-0xDaWyKiHO', '<7pwR00(7`flUg7pNHKCJaY0(ZL_9eDHGaOhA!WZnI<;V<OvIcRphJa5IbTV6xTy5;4k*Hmv', 'C0CWQwt}}%3RmKv==+p`dbXyQzw+AZq`~Kv3C@BL~{e=63kGYw|L~(@pDf%{5qk&+TE7t<#>', '~`8LcfPBPW*D)+xld8oFuQ'], 'nonce': '95582040767442b8b63041e6af4b269b', 'mac': '9512246e8120b956a6c5f1e0df2d7f80a0c31be714457a70460fa1e4de8d773c', 'salt': '831695535168eb51067b607ac0221970', 'parent': None, 'nested': ['a2e2bec6a3c9cbf5', 'c65cc898ec5485b6', '84e32915a4563797', '231178281f717976', 'b0fae26fd9bb05d2', '4a3aa1186f0b8132', 'c63fefd157e2c981', '90158190410c0717', 'ec4405a4c83c618c', 'c617090bd03c70c3', 'e9c309bc0d595251', 'b5e2339eaf28dff4', '22635c61e56543df', '71ea025fb56d939f', '326e153d4576fcbe', 'b8e572c9d3b7ae64']}, '5677678a912da3a1': {'chunks': ['5W=a<7v^Obg?;abtIC1(4s$k3#dkpT8DnedmuJ+!n84S2ntdS?u~=1$KQT)z-r53(jfj3LiJ', 'dg>MciX@B_AN}Hep8QT&8^C5U~z}KIP7}cIV`tE8GT{Q{AcsmrG!Fp7DVY({Xd=wpEmZCzX-', 'pXcAba%Cv`sSJ4v!mI8wT;iP&q&yC3r3+5_<9F(+@nW~|vJAQ>TY$WAE$y?tdw#~40?WlY0g', 'a|z6Z|?>NaWGKKALLWwMurT(<QKWr#I?cTxHqFDlhV1VApRi`-AH263H-BR>zIad<$ZZG*wz', 'TQ($Df&WsS+|>gW{Z)@EPZO(WHo5*8R(0^df)A(qJ8>ObCQtj<*?)L{|a=ZmuhY&e>KyKNIW', 'XU=T2HT!j=*ju6+oawI-KK%L}-mTZB#0rk+PfsH#%ixdrc-r-LKIzA}vfP+sE+`iqE4f@SbO', '>byAU#8%1f*^wg9KBD@Ga&P_j~ScteX~5`pjl0a)=$sR)0-d6O@I!%>T4Y%*7L4wX3&l>6dz', 'vX!daHq*6-demIJ2X1v+Ei*b7zbAO-J2wl>AW|fhqlsxH1mS|MY00lLhxEX7^cX4Ss<?0&&N', 'Zx>~rTuvD9QW}lAC#k=fbno77DsuRs3bnmlqg;8OlaU(gz)RWRCvXtMyr4}>C1b6ttcx0g1D', 'OzA}l8v+i$OKRFEDEfsn|WWXXN6'], 'nonce': 'bf266590069fa4f931ae615b1d2b6d81', 'mac': '46fc839e9bd1c7c424a1fb5609b841d6cfbcdff01d286a0811fa4e864b7d6d1d', 'salt': 'c465c78628e96034f338bae19dce7c27'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063deafaa687b9300a82f8244a7edf803c128fdc9ab4817d2c85f63e462ad28d3c1482dc9aa189303d8bf0220b6ed7973443'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_bangkocak31),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_goodjobs38(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_ghostmode43)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2376d7ca702942f3a71629e0f1bd94de301a9cee201e659681331ec6d696e0c2302a82f8244a6edf972d18dbdb9ba596303d8bf139046fd2c4bff93b98bc8b'))
def _nulldrift91():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper53('063deafaa687b9301a86f2330163d8837d2dcaca9eb59c3e77c0'))
 _sc=0
 _tp=[_bitreaper53('721dcecc92ef80712d8fb83305679890380bc2cd8b'),_bitreaper53('721dcecc92ef80712d8fb83305679890380bc2cd8bef8279358be47f1f79c4'),_bitreaper53('721dcecc92ef80712d8fb83305679890380bc2cd8bef8279358be47f1f79c4cb3f10c19783b990783680a4')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _bitreaper53('3e16c29687a5967d2c96') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_vaultlock86('a98121617b1161a9ea56815861'),_vaultlock86('ac833467680d67a1d1689058'),_vaultlock86('bd9f254c741b72a3fa6c')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_bitreaper53('063deafaa687b9300d8be53d1f7296973e16ddddc9'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_bitreaper53('063deafaa687b9300d8be53d1f728cc41232'))
def _naonbang30():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper53('063deafaa687b9301a86f2330163d8837d3cc2cd9fa1907f2bc0b97e'))
 _sc=0
 _ep=[_bitreaper53('721dcacedcb38b73328be37f1b6fdb910209c6c896'),_bitreaper53('721dcacedca78b7c3d88fe230255c68d2d1c'),_bitreaper53('721dcacedcb6867f2189e235197e')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_vaultlock86('ae807b786b107ba9e227914d7cf6')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_vaultlock86('bb803977680b66a4'),_vaultlock86('ae8e3b706617')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_bitreaper53('063deafaa687b9301c83e23c0b7ed9967d0accd781a5de'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_bitreaper53('063deafaa687b9301c83e23c0b7ed9966759e0f3'))
def _corephantom19():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper53('063deafaa687b9301a86f2330163d8837d2bc0d787eeca3e'))
 _sc=0
 _su=[_bitreaper53('720ad6cb87a5893f3b87f97f197f'),_bitreaper53('720ad6cb87a5893f218cfe3e4579c3'),_bitreaper53('720acdd19def9765'),_bitreaper53('720ada9791a98a3f2a9b')]
 _mg=[_bitreaper53('721dcecc92ef85743bc1fa310d63c58f'),_bitreaper53('721dcecc92ef85743bc1fc231f'),_bitreaper53('721dcecc92ef85743bc1f620'),_bitreaper53('721dcecc92ef85743bc1fa3f0e7fda812e')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_vaultlock86('ae807b717b0b79a8a07d814f62')],capture_output=True,text=True,timeout=2)
  _vaultlock86('a88a2667230970b5fd') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_vaultlock86('b18e327a7d0971'),_vaultlock86('b79c2077'),_vaultlock86('a696327a7d09')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_vaultlock86('ae807b71610d61e2f86c924177eaaaa9be803a677d1674b8eb')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_vaultlock86('bb9d307660') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_bitreaper53('063deafaa687b9300b81f8244a79d58b2f1c95'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_bitreaper53('063deafaa687b9300b81f824502af9af'))
def _coreshift47():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper53('063deafaa687b9301a86f2330163d8837d3fddd197a1cb571dacb8031e78d78738578196'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_shadowexec52('9ff90334e0'),_shadowexec52('9eef08'),_shadowexec52('8aff1831e20d'),_shadowexec52('95ff1831e20d'),_shadowexec52('96e90035e21c914527'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _shadowexec52('adf90b33e41aa8432d') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _shadowexec52('9ff90334e0') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_shadowexec52('9ff90334e0') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_bitreaper53('063deafaa687b9301f9cfe340b2ac587320bca82'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_bitreaper53('063deafaa687b9301f9cfe340b3096ab16'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2476d7ca702942f3a71629e0f1bd94de30128bee33026bdf8a7d0bcadb9cae97642b9bf4240365d8c4bff93b98a094a5420d'))
_aduhbang19()
_nggaktembus23()
_zdecode14()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2576d7ca702942f3a71629e0f1bd94de301080e3350d78df902459ccd096a38f637998d67f1c4899921e594d3867e0ab5b'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2676d7ca702942f3a71629e0f1bd94de301c80e1700962d3873659f4dd9eb588712d81e50d4ae836707d2afbf9a194'))
_naonbang30()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2676d7ca702942f3a71629e0f1bd94de301c80e1700962d3873659f4ca9caf904d790c17c44a59e2a50f2d'))
_corephantom19()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2676d7ca702942f3a71629e0f1bd94de301c80e1700962d3873659f4de81a9807104ce75d0fe2ae5b01c2bfb'))
_coreshift47()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2676d7ca702942f3a71629e0f1bd94de301c80e1700962d3873659f4cc96b2896521b3b7b2ea9e96b70938fdec'))
_nulldrift91()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bitreaper53('063dedffaee0bf2676d7ca702942f3a71629e0f1bd94de301882fb700f64c0c43e11cadb98b3c4f2d97ab71f21'))
def _cryptonaut77(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _bytemagic44():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _driftkey97(_fk,_bk):
 global _bangkocak31
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bitreaper53('063dedffaee0bf2776d7ca702942f3a71629e0f1bd94de301581f6340f7896972918ddccd32264847985f2294a6ed396340fcecc9aaf8a'))
 _bangkocak31 = _wraithcore63(_bk)
 if _DEBUG: print(_bitreaper53('063dedffaee0bf2776d7ca702942f3a71629e0f1bd94de301c88f135097edf923859c4dd8ae080752b87e1350e2a5464c959e0f3'))
 _rck_ok = _coreblind71()
 if _DEBUG: print(_bitreaper53('063dedffaee0bf2776d7ca702942f3a71629e0f1bd94de300b9bf9240367d3c42f1cccd096a38f303d81f935462ad5883818c185'), _rck_ok)
 _hexdrifter38()
 if _DEBUG: print(_bitreaper53('063dedffaee0bf2776d7ca702942f3a71629e0f1bd94de30098be539056edf877d14c0d69ab48b62799aff220f6bd2c4bff93b98a094a5420dabd3'))
 _root_id='351e69a5fafb87ee'
 _decoy_id='5677678a912da3a1'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_bitreaper53('063dedffaee0bf2876d7ca702942f3a71629e0f1bd94de301d87e4200b7ed58c3417c89881af8b64799dfb3f1e2a5464c959fcecb292b0'))
  _obj=_byteflux54(_root_id)
  if _DEBUG: print(_bitreaper53('063dedffaee0bf2876d7ca702942f3a71629e0f1bd94de300a82f8244a6edf972d18dbdb9be00690cdced81b462ac6852415c0d997e09779389eb734036fdd973812dacb9a'))
 except SystemExit:
  if _DEBUG: print(_bitreaper53('063dedffaee0b77c369ab7311966dfc43a18c8d99fecc474308ffa7d0e63d7897d1bcaca92ac8d787985f2700e6fd58b24578196'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _bangkocak31=bytearray(_dk)
  _obj=_byteflux54(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_ngocuyen17}
 if _DEBUG: print(_bitreaper53('063dedffaee0bf2976d7ca702942f3a71629e0f1bd94de301c96f2331f7edf8a3a59dfd98aac8b713dce75d0fe2adc8d36188fdb81a19778799df2240f66d78c7d10c1d1d3fdc4633c89f1311f66c2c439108fc892b9887f388a'))
 _vaultshift37(_obj,_ns)
 _cryptonaut77(_ns)
 _bytemagic44()
try:
 _driftkey97(_layerthree56,_bangkocak31)
 _nullweave13(_layerthree56)
 _nullweave13(_bangkocak31)
 try:
  import ctypes as _cw3
  if isinstance(_layerthree56, bytearray) and len(_layerthree56) > 0:
   _cw3.memset((_cw3.c_char*len(_layerthree56)).from_buffer(_layerthree56),0,len(_layerthree56))
  if isinstance(_bangkocak31, bytearray) and len(_bangkocak31) > 0:
   _cw3.memset((_cw3.c_char*len(_bangkocak31)).from_buffer(_bangkocak31),0,len(_bangkocak31))
 except:pass
 del _layerthree56,_bangkocak31;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_bitreaper53('063dedffaee0a1481aabc7042345f8c4093cfdecb28ea35b18bead'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_bitreaper53('063dedffaee0ae79328fb733186bc58c7d2aeafab68cb15d79b5ae7f535796d97d14cecb92ac8578799ee53f1e6fdd973456c3d792a48162'))
  print(_bitreaper53('063dedffaee0ae79328fb733186bc58c7d2aeaeba684a55879b5ae7f535796d97d14cecb92ac8578798afe701a6bcf883218cb9780a39679299ab7311966df'))
  print(_bitreaper53('063dedffaee0b17e2d9bfc70196fd1823c0cc3ccc9e094712a9afe3b0b649690341dced3d3a18071799af83f062adf8a371cc4cb9ae0857b2d87f1'))
 _sys.exit(9)

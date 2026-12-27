import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _coreblind93(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _udahsabar17(_h):return _coreblind93(_h,"rt",_pk_rt)
def _corephantom86(_h):return _coreblind93(_h,"sec",_pk_sec)
def _byteflux92(_h):return _coreblind93(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('53364fe48daeecc49299000e518108cbbfe67a1b4d3b5d532a99968134a20897')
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
def _deepvault17(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _bytenull89(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be504c157a680a4a9061e254c574557'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be504c157a6809eab1d0f62737f720c7c8035f87f8f80b0a40e0b69213e4b2c4c802bfd6396c1a3a601432921726f0c628d22fd719680b3a00e18646577750435'), _sid)
  _sys.exit(4)
 _ks=bytearray(_deepvault17(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _cobaajadulu72():
 _o=bytearray()
 _o+=_b64.b85decode('c4smbr=^Ig')
 _o+=_b64.b64decode('77DApSSs8ws=')
 _o+=bytes.fromhex('ed21fed1a12113b5')
 _o+=bytes.fromhex('daae5b27b6a4aa69')
 return bytes(_o)
_xencode31=[bytes.fromhex(_s) for _s in ['71f717b4bbf0ccc8bf8a229476618399803e87d2f4912602718e4d6298252d02','dcdd213c860eac507bc9fdb9dfc564ee2b81d2e24d175a2a50062711775b273c']]
_stg_lbl=['s0', 's1']
_shiftbyte92=bytearray(_cobaajadulu72())
_nggaktembus83=bytes(_shiftbyte92)
for _ki,_ks in enumerate(_xencode31):
 _nggaktembus83=_hm.new(_nggaktembus83,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_shiftbyte92=bytearray(_nggaktembus83)
del _nggaktembus83
_pk_rt =_hm.new(bytes(_shiftbyte92),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_shiftbyte92),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_shiftbyte92),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_shiftbyte92),bytes(_shiftbyte92),_hl.sha256).hexdigest()=='2b77344312065c34b1ccd2a86c753088419e6a326f7fe1ea9d1f2bdb2adcacea'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be504c157a680bca010096d607f684d79c534fd76829a'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_siapasih30=bytearray(_hm.new(bytes(_shiftbyte92),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_udahsabar17('364be504c157a68098872f3f56425752225d8030a33ecb803545fd4a414857412340f312dd53dbed98812c'))
 print(_udahsabar17('364be504c157a680b1a41c06716977680963c534b47190d4bea34988859536750868c627e17c8f80b6ae080425757374407bd227f775'))
 print("="*55)
 import platform as _plat
 print(_udahsabar17('364be504c157a68087bc1d026a6f2c'), _sys.version.split()[0])
 print(_udahsabar17('364be504c157a68087a9081e636e646b57'), _plat.machine(), _plat.system())
 print(_udahsabar17('364be504c157a68096b70a023f'), _plat.architecture()[0])
 print("="*55)
 print(_udahsabar17('364be201c930a091f8fc344a46495345265fef0fda44c1809ea81905777536204d79c534e77994cef7a6010f666a36e4ed9b8009df'))
_nulldrift15=[]
def _shadowexec79():
 global _nulldrift15
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_udahsabar17('364be504c157a680b2bd0c0925756f760835'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _nulldrift15.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_udahsabar17('364be504c157a680b2bd0c093f'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _bytemagic76():
 global _nulldrift15
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_udahsabar17('364be504c157a680b0a01d1e7760756357'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_udahsabar17('364be504c157a680b0a01d1e776075634d4af805d140afe9988b53'), _e)
  _trace_ok = False
 _nulldrift15.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_udahsabar17('364be504c157a680b0a01d1e7760756357'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_udahsabar17('364be504c157a680baaa0d1f6964653c'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_udahsabar17('364be504c157a680baaa0d1f696465262857e303c444b2ef99ff'), _e)
  _mod_ok = False
 _nulldrift15.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_udahsabar17('364be504c157a680baaa0d1f6964653c'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _nulldrift15: print(_udahsabar17('364be504c157a680beab1d0f62737f72142fe17cb456bae99be5410e6c607b2b0966c12bb47492d2b2ae08072c'))
def _blackmirror74():
 global _nulldrift15
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_udahsabar17('364be504c157a680a5a0181f6072627557'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_udahsabar17('364be504c157a680a5a0181f607262754d4af805d140afe9988b53'), _e)
  _req_ok = False
 _nulldrift15.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_udahsabar17('364be504c157a680bfaa060125757374096ad423ff639280a7a40d0b3f'), _label)
  if _DEBUG and _http_ok: print(_udahsabar17('364be504c157a680a2b705066c63396e197bd068f77c92c5b9b1534a4a4a'))
 except Exception as _e:
  if _DEBUG: print(_udahsabar17('364be504c157a680a2b705066c63396e197bd068f77c92c5b9b1492f5d4253563946ef08ae'), _e)
  _http_ok = False
 _nulldrift15.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _nulldrift15 or "MODOK" not in _nulldrift15): print(_udahsabar17('364be504c157a680beab1d0f62737f72142fe27cb456bae99be5410e6c607b2b0966c12bb47492d2b2ae08072c'))
_ngapainbro86=_hl.sha256(__import__("json").dumps([[str(x) for x in _shadowexec79.__code__.co_consts],list(_shadowexec79.__code__.co_names),list(_shadowexec79.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_goodjobs58=_hl.sha256(__import__("json").dumps([[str(x) for x in _bytemagic76.__code__.co_consts],list(_bytemagic76.__code__.co_names),list(_bytemagic76.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_layertwo21=_hl.sha256(__import__("json").dumps([[str(x) for x in _blackmirror74.__code__.co_consts],list(_blackmirror74.__code__.co_names),list(_blackmirror74.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a092f8fc344a46495345265fef0fda44c18084b11b036b6636760260cc66b23092cea3a00e186c756f260e67c525ff63dbc4b2a30004606536e4ed9b8009df'))
def _coreshield38(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _nulldrift15.append(_ngapainbro86)
  _nulldrift15.append(_goodjobs58)
  _nulldrift15.append(_layertwo21)
 except Exception:
  _nulldrift15.append("SELFHASH_ERR")
 if _DEBUG: print(_udahsabar17('364be504c157a680b4ad0c096e6878614d66ce32f17789c9a3bc490d7760666e43218e'))
 _fps = bytes.fromhex('a6dd71510f887abeaaa27b5153c5c8cb')
 _fpb = "|".join(_nulldrift15).encode()
 if _DEBUG: print(_udahsabar17('364be504c157a680b1ac070d607366740461d466bc649ed2baa41a1f6e21656301698d2ef5639389ed'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|247e65f38a3d70fb4d1deaddf31ea7050f2c5f6c2333967b12ac4802d4123af1|dd41df1998a8a645dfd76ab11c1e3707d96dfde809223244a664392bb411443c|9da0b460a3225afa3d4185e85643ccbc463a29387e83f7ba9f747750702b09f6': print(_udahsabar17('364be504c157a680b1ac070d607366740461d466d959a8ed96912a22252c28260869c623f76492d6b2e5020f7c21776d0c618035f57c9ac8fbe50d0f666e6f260c64c128b47492d0b6ae0803'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_udahsabar17('364be504c157a680b2a30f0f66757f70082fcb23ed309fc5a5ac1f0f61213e6b1861c72dfd7edbc2b2ab081829217b730368cb2ffa308fc9b3a40243'))
 return bytearray(_ebk)
def _protectedbro89(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_udahsabar17('364be504c157a68092bd0c0970757f680a2fd027ed7c94c1b3eb4744'))
 try:
  if _DEBUG:
   print(_udahsabar17('364be504c157a68088aa0b0025756f760835'), type(_obj))
   print(_udahsabar17('364be504c157a68088aa0b0025657f7457'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_udahsabar17('364be504c157a68088aa0b002b5e4965016ed335cb4fc1'), _obj.__class__)
   _ccn=_corephantom86('0ff480ccfabbcb864e')
   if hasattr(_obj, _ccn):
    print(_udahsabar17('364be504c157a680b4aa36096a6f65721e35'), getattr(_obj,_ccn))
    print(_udahsabar17('364be504c157a680b4aa3604646c737557'), _obj.co_names)
    print(_udahsabar17('364be504c157a680b4aa360c6c6d73680c62c57c'), _obj.co_filename)
    print(_udahsabar17('364be504c157a680b4aa3604646c733c'), _obj.co_name)
    print(_udahsabar17('364be504c157a680b4aa36096a657326056ad87c'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_udahsabar17('364be504c157a680b2bd0c093f21594d'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_udahsabar17('364be504c157a680a4b10d0570753660017ad32ef174'))
 except Exception as _e:
  if _DEBUG: print(_udahsabar17('364be504c157a680b2bd0c0925444e45285ff40fdb5ec1'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _hayolodecoder32():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_udahsabar17('2a4af412c651b8e5ed'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_udahsabar17('2a4af412c651b8e5ed'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_udahsabar17('2a4af412c651b8e5f78031294051424f22419a'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _corephantom86('38e9beccf0a7e89b59') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_udahsabar17('395de105d142abe993ff'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_udahsabar17('395de105d142abe993ff'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_udahsabar17('395de105d142abe993e52c32464446522440ee7c'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_udahsabar17('204ef015ae'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_udahsabar17('204ef015ae'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_udahsabar17('204ef015b455a3e392953d234a4f2c'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _corephantom86('0ae9b6cbf4') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_udahsabar17('2b4b9a'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_udahsabar17('2b4b9a'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_udahsabar17('2b4b8003cc53bef0838c26243f'), _e))
 if _DEBUG:
  print("="*55)
  print(_udahsabar17('364be504c157a680968b3d232845534438488014c15eafe99a8049384052434a395c9a'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _rawpayload81():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_udahsabar17('364be504c157a6fb9a8a2723514e445b4d68c532e0629ac3b2e52f2b4c4d3a26196ad22bfd7e9ad4beab0e'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _corephantom86('38e9beccf0a7e89b59') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_udahsabar17('364be504c157a6fb9a8a2723514e445b4d5bd227f77589f0bea1492c44485a2a4d7bc534f97995c1a3ac070d'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_udahsabar17('364be504c157a6fb9a8a2723514e445b4d62cf22e17c9e8091842026292162631f62c928f56492ceb0'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_udahsabar17('364be504c157a6fb9a8a2723514e445b4d6ad823f73093cfb8ae492c44485a2a4d7bc534f97995c1a3ac070d'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_udahsabar17('364be504c157a6fb9a8a2723514e445b4d7bc925ff30b4eb'))
  except SystemExit: raise
  except Exception: pass
def _encrypted45(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_udahsabar17('364be504c157a6fb80843d294d455941302fcd29fa798fcfa5e51d02776477624d62c132fd3cdbd4b2b704036b60626f0368'))
   _os._exit(7)
def _nullweave11():
 import threading as _th
 _t1=_th.Thread(target=_rawpayload81,daemon=True); _t1.start()
 _t2=_th.Thread(target=_encrypted45,args=(_t1,),daemon=True); _t2.start()
def _kagakbisa45(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _wraithcore85(_url):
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
def _hexdrifter37(_d,_p):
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
   _v,_p=_hexdrifter37(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_hexdrifter37(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_phantomvault57(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _cryptonaut96(_sid),_p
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
def _phantomvault57(_d,_p):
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
  _v,_p=_hexdrifter37(_d,_p);_co_list.append(_v)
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
def _cryptonaut96(_sid):
 _sl_db={'56e69eeaaad31553': {'chunks': ['2YAsgx#y1P{vFdO1YAU9`Qj_j0&kr9K6ut#040D|1FsJI$Ua$ZTPs~5*zPJ2G;i;Tg~fQLYx', '5sSb>bhWW<HQgJ<s3In$oJ|MjKnvd87$Ja{sYfFA&`8f#XIIoi%b$s?@l6h4+nC?@z!PfQ=-', '$6x)+XL|~RW&BWK(FhG>;PiZtWH7k-$73oye9ZWIxmd(g-5T<J5cbJgsTA|ZRuX!qjIfHX#l', 'u1qLQfiG;%{EUJ8Gm58A80cjuLkJ>YKu)>MYnrkJLsunWl;zFB;Jx>W#e9&e!ga<w+<$%A+w', 'yV#ZPQQI9v}4b;}#`h}k(C8Hd(I_N3QwIo8~3#M{gQ@6|{=D(Z=)L`*8Cs*)hHFKr}G*G0(d', 'AN)dbxfjBHDEq#p^uR&Pa+cHK>BaoIvPY3CESHk=6P2wCVQRYpjSSl<jn?^aPO!OhtIrcUsl', 'UZ}KyoybJm%-D*9!a_<G0AlFu&VwV74N^!yZ!zbc2MY(N##C8oP14*aT&S%CSXigF**nu(fW', 'c)?4>cE*eJ&h+e>SxxHga=^&DpX}K`whLTn7cRbr#dVvh7ZkD#>SS`hwVh<hF!Ep6DR@!bxO', 'E^^v`vvyP)yN!vZx}@2EEmhgW8-HHEAum|v{ErqTh>gb&3f@<n)EUnx&M-vh~_)h'], 'nonce': 'a2c7363557de80928417762cfc45a60c', 'mac': 'e8edc66ebf336281b8148f237198d066f15a2ac8eccf24bcc35c19e33b3c6390', 'salt': '5b60dd52ce925ed077abf25c68563133', 'parent': '016e61b481bc373d', 'nested': []}, '75056c89354cffdb': {'chunks': ['4;m6;SV#qamMxPCypFGLO{Rk^Df!C7cAE|jFUk#e2_xNipS*8HKw)SRDl!~!$EQrKi9cD<Dk', '-<*9TWK9!MO;CEuAU|Qg(YA=r>+vZAmxUR0En`r@r8ajmzMMyR|FSI1}>X2PrxSPqk8i%}+d', '*M-;uX+&Y`FO4jzN`dIKFur%x;m0#0WlRT7LHP9zM>z2y!qkpPKg1H<G;gE2U&OK!(LlpQKb', 'HTmuR_=sXlU&O;@Ms(f#_sHoGC%kG^qgm-M6>{s`ehYX?`HGY^lZZ7MeVr-(Xv^?YTr9Rn3T', 'i}Vf4dG*sKy|to}rKXDDvcQA=qFyM*UH#%wWn5Ic8k8V7Ifh*2lA?v^9J9W05&-?WN?_L#9L', 'sGeMX=&5qvhFwUY9x0L;@hHj4gVf|c8$JtlG<^Up;e5wpGe8}h*xKz!z<{8YLdB`k>NyX0=V', '!z#r{6oMDMoTL3h(Ln^04!{iXq7}Y9j|txPtHfCmB_a(qK~4&teK)dq{BJL}T$tZs&Oxa(|R', 'P8HrSZ1SL<a-O5zDXLf6K8D<Z)MQ3Y6PjPM%uO_t0_Ix_(v#%Q5K$OA0q%_s9HTBmL`PE&DN', 'f>j31HYiwqP^BaLm<6LNf+|GUkheG;m11=LZwQj4z^ABiM<vUsMvj2GHSV-C*NKP3?qn%n(D', 'UaVhIWK+TT?^W&M_f<NM@ee1BQOjg{xWE9ebnTl!AScHyn-N5E)m3(Zu9xJI5)po^}*R{(^y', 'Da_&&!qL-@jzduW12SdD*MhOML|?!N^+O^hn{#z<tk_f=Zt`mzQG86=lU!kC@Uv=(QhH)9{%', 'D&{D#yugWwVNPj{C%m0(8#--vzqpkhoK}W`v*RY%uHB5cGb{Vtx*8iqEkJ2<=p6AS=sEw0|u', 'zH}vjXl!!plN;1BTtEoRxSCJPkZ-Nvo%OJv96k5=hnt2Q5q_)$)OD-jVQZ=uszu>{ApWo+sc', 'S+L%i6T1*7CgL9AAnBV12q0lg#VcxH~I8KPUi5Sq8;v`yc@J0S8fjcck(Gy>*?L0gE}t~_-Z', 't451_6}?=5}2=_KC%J0{_-0ipn1c9gW#w6@LcaZpefP6XK5)<n;nPLUtB!7RGZ8!6i?g1|n#', 'jj)CuAM0$Y>uy>NOQy6!*))@wm*Sh8Gq_K`UJye>z&WpzWWz?7ZiIv6pyX-r*hf?u(N(KRYO', '{acVOK7<trH;1<pjztB<lw5e*+)8?UrX%#>yr*1w1dDE*$J=z3a`vs+w450q-?_IPx0Z(q~p', '#v(K<X_WgWUA(BHUQWLuZO;i-n>#W&o#Bcs5h%pu#g)~7z-a?2Ju_!DE0P`Ib#6(_Z0f;-xE', '}T|StYh9J98Lyvwim|sD8a!%+C6t<|AsQF34O@B)RL+-!d58ckBcLqBCOpZ`Lxa^LV2AE<6y', '7bg0_xiD${Zdi&`jizWN6{O5cn5Fkn_Punw7)iW*vxr39cN`yyH2hmA)ji+AUmE{mD*HdE&d', 'Q}mh!Q~G6Xd3ka{`y!L~K6Kb2ZcDTNwT2~#6o18pCRCD@8edeZZ~+SU3(!7ah@L^M80XN-(Z', '39PPK7#dD*K(T6y-_P8~I<w0S!W%s6kf7WOX}HdGYD24+alT2u^P4@x^+WH2xQrog?Vo+HIS', 'sF<5h9nR*H1bDR9XHT6mXk5LofMNR6N$|q5?&E;5?Q7|}H_2Ks*-jw3Y<L-#%oS7Hhsk47Om', '_;8&4hhXaDZt}4xjVHwSttqeER5_E!yiHU6o`<3Ssy*?pVZS0`xeRUjHAdz^hMj11~no7WHb', 'inOeKbd8@%9ENJ}cW#<NlCc&|Vf?EiC}qjc_#m}#?N8bqOTSbV@(Ty})%Fn$VZVn%i}_q0vT', '>kt|#?{#>n5piEQrpvHEIbM1A?fa=d&NcDc1`d)%jDZ$v%_y7TItbAx%Yyb)5;cQ+qlH!e+)', 'M}pd)nkL=Qr*jm4VD0)O{q`DGDi6)k_fn))&k#ZnKAg7~s6oMwuP+Yr!ch8#=g&5${K$V#Hm', 'Kw#eUiz_SM-!!_c`W1Jdv7&4>A(F%nZ&_Apni|q2QnX#IS*Lbb!v0Kq)g3TDWNECJ}O%}-gu', 'SjZYpwso*ijP*8QFe<biwoz2&_o(A4jScSI|<8mkTTM$_LT03Q;S1$;}a9S'], 'nonce': '55f4b038d7990818aa5a366e0c37491a', 'mac': 'e7108761cf96e2f96c562fe7f41fdda6130ba72e7eb15ee992db8a84cf3179d0', 'salt': 'dbbfbd7d2fdc46a96c5dddf9ce451085', 'parent': '016e61b481bc373d', 'nested': []}, 'cadde893b1995ba2': {'chunks': ['WqTvMs$bCp!DK{KuP0I^XEqEG9?~jk75@Y8Syox&vQc-+w#_K_pi<t*)#Z%w)FZ&=mQ#fq>>', 'pIJW9%C<9l_*1@f&y)0R9nNb5pYhgbC})v?j>;t%eTS@avYqKEF&X<kX{W&gwJl*pco4ZDx#', 'oOiWMYD2Y>zTTWKG*kR2+qVa|MjP#<)u+%+wR8uQjs=LurW;x<L&ENl(HBq<|3b}&o(!xu$T', 'h%37RNFx%rK-+};T=qy2i<~{>xN_3y4s&KZt@Lt`eW1iAbxu$aS!g8L;bk;^t1VYeMjAoa<y', 'l8UULjCEjNXLRJM!%xxj#B4R4hB*k#|0AfbjPi6roZ25v>P1~!;IF01p)#=lqiP1v;qc;?4G', '0;rpBA7|ZV1Gk6(US1cqvqWsgVPN_UEiqc&DzLSSA|bU%HAXwKeXMjVM@e~f7}wRrG42K%`$', '=4eLBGtc#7^FiHDw|?^o^o&J&9apS$#zqnt^Q7M-_5$48;vPLOuY^f{~ygd#wlCQ;Aom{~F!', '{;+h;iEs+`B86&?A_U_sw!&0O%p!FUoYq%}(qqFk7nj!KuK#Xr#wa`>mt~SGH?S@}Xd9<$}E', 'INX^Ez7~sV^mMC`agN5wk54o;-?wn9F3Q&ey`jqQzR*VOE||aXHYAdqknB$4YSb~_3Tsogrl', '&?)7&e<b6Onu=Mm?@8%=g@8^=>vlaOk~v*&$j3~94DbAf0nX8ijGg5JAjK_CQP4dR$jWK660', '<{}1-0BOM)`Raga;;<mPPx_xVP=BCiUX!Q5Q_S?zm%Wq~_VH8JLY<r!Gom<4R?wPwA{vXHWq', '*1;B%xm1uq-ar%X!z~jj#6EB>^i{-`sAw_!^Q_$A;&z1u+dBR&~VcG>u-9tvYeI7ef#sAH<C', ';?!zU30fjhHp>O((WYQFly{Icbrb>^(-pH3Crj*>&gC>Nzs#vx0C$o6Q-ndZ@ig8e6Gb+%#M', '9CrMmiTZ=B{47WXHJZtx*aj(5u^p_AuQE9O%v^L@hoIxaH!!EYF)#fI9+8oLS3#+sIID8rn{', 'U|O1cV2wh;lx4R>=<GtN!;oLPX;e0)(&rt<FZbKtmQL^r=LJyrI!G^F@^v#IE<ABQZ~gX(H;', 't&B81-kBv3mZ?uwV56F*!;fWP4o|dQ9Cwy(%!Sq1Eosw+I*_x*R0Fe7%}>Waup(GdH7aC4Nd', '$RK!smO3kvaI?zi-#aJr@M><=jWzx<!VT^c<A$>I#mBPlSB{aH8&N^tk#N(969n;MSg5`pJg', 'ueT7(lPl@<J)I?;$USPevBDkE!<}OGZ89Fi<O+2c}#_iCq;=n8)wm6_UIl~sDK%N`KOC9^+s', 'G4y!3{G=n2AK!Ra!4n2!*DM$kHv@(oHjxqQOm;NE}k9cs4}*!GS>4G#|2XwIKqw?kT&-R%go', 'g|IYCs5HEB1=*`|v2p_sl(1g_CdbyDb^DMOA!P&^IV=GWA#)=8A!`p>>W!HSQ%t8`{Q4?VZf', 'd&prr2+gcWdEh+&B90s>jz|rrWc3Fr3Ir1cx`v(BXMU;XASVzxQm38LQp$h1h53u213$5dc?', 'myx>!6*LZL#qJK;4_ov!?cGzxBGHf0aGWHhRb0I;gj-q%5o?ggo5=I_tc9?ZV+!MmGeH-|s<', 'wKAU>2Rrvf@0@(Wvbs8=yy2uty81C;1Hs)csMRtys&G03uV({7M*~pz46b^gp?*T=S^Yy}0T', '>4O;Hhzg9yoOG;mMGav23SMVSeU(y_~UsI!&BLd9H3Gc&WsB&yUl+`^@Q}}?Wv8Eyiq}+g|v', 'a)J*Ur}m1u0DmWnHa+$kYaCl0|w+Ud?kMbPB$=Y-W<!3YrTquVmqNT)a6x>(?p?g?mcPsPn{', 'b<C76Uh$~dLwWc^e;5sIezSei?H#os5`Ndo'], 'nonce': 'd7db561d97fe25d7b2d77c3fae1922e5', 'mac': 'b0fb886e3a123b70da3b8080a06cb0a83e732cdfa1ff04af6c4e8d0d6441c065', 'salt': 'bdf719af008aada597312b40f093f3d1', 'parent': '016e61b481bc373d', 'nested': []}, 'b0aac432829004d1': {'chunks': ['^1e?Squn{f&>B8M0SKA-y66(s1ugOnajm@RoF33lL*TYR$Hn_!D$7P*UD0)iOnw&au3|E8j^', '^xnkmpA^4rw!l+%2QcBNA5ryR_8sS+>BWvf0Oc&cufOc0+w(MA7~QYPN7o;RnYaier|if1Q^', 'B$A$%&bT7E$>P(LP1~V#BnbAb*R^oX$PvVS)GKXSE838R)MSxUly%%;6pA<ITARwDw0%&&Zp', '#5YMJSbpusL+Zv+Ypgc^322dg2%)@qsa7q4@`&E6584r+)vP@*~KR2$3SZd;{2Wg9kYB09_a', 'zSCoRvl9=w89!?)x80cSR)sCW*}x!9O@k!?&BWBc5Zll3d|nZyH1HEkFCMEleiUiz7(DE0==', 'YGqo(R6<dzP3eZr69epL8^rg1k*r{qxF@{v;Uw^o^UMhNt-uN^=iQslA9Q!6Jx~MgR*s|0r@', 'Da<&%&_0YL}R-!A&$EBUSe@<1j?UgMrZmE=i#=lWUy~2~nTfkyE|6)}sRK<q@!B>6n=JKIOP', '!FwOu2jOj(V1JWXaHf4d}dB+{gY@}ekoXm`ya9PKQk}stk@&cS$joh{wV&@tMUlPGN4A`97?', 'JA%@N0eY5ypY?K|I|uELG4IFo}x2|xRFqhd#7QWMD_u3Wl5OPuz#`PHr-E0IzsgEX;p-iY=H', '(2LVEz>->#M-O0}kgh%V@+Rfcan<a~35ASH&e%fo8XF|Skn;uW`S9bX>BW)mfDv7Nj8!xn@k', 'wer{%{br~bvXFGa(W^h;H$3Fh##t5I0+-VP8`aWps~B52M3872-@_TFWMX$&HH(BNapxxj+|', 'Noh;M*++hvELHm_5ekj+#HN;(L)BUv_dk^C_-HL|S&%P!}rXdm)w-2uP6VGU%d8cNI`Db9qF', 'Y5jxO<ojLPHbKp%0aNFL{_EG0!urDl&<<pUoLl)@yE|ovT$IgP=8sz`MznHUzh32Uu>wLZay', '#bn!^hvXfQ>=TQtapcNAVU?gdl(L<9wc7l^X76Z4A-h`RBv#O1XkK#SBRZtfsNjxZEq?9e8B', 'P+XfW6au<8^<Vo>kglKd%+bB33~JnIN)0(ZR#NeEr{!41W())>cguPkl`fm|T9+k(TPcAGlM', '#}h#Tm3>Ue;W}J=*|Y$^=iU3f'], 'nonce': 'cea58852866e7e4d361796a18b84b44f', 'mac': 'a56ad31bc913b957834df02ea7fb4f7f99d39fd2e7a6932dd844f817f041901f', 'salt': '2c099f7e88595d50f24bba58173b36c3', 'parent': '016e61b481bc373d', 'nested': []}, '449a6e3457013e63': {'chunks': ['@VbGT^z8^1+UX7Uz0u5hUHHs}=v>#!3pch07%tkPg~-$)3+vQY!SfKG^r~Kha!=ER_Oj|hC%', '+6RPMP89U5JrE>PI}E-+9`5mEQ^|Efo$4{1}ZY?F1RKBc74}`6!9K6MvCm6Bjd<O<@Dn8G6m', 'z_fXwa!qA)zFP?+&P53Js@N^s%%$Lk{mqbw+%!4g)4QZ2rA6T6j#?N(2^PXnB`#D=$oU3pxT', 'I915yo}u3{`lhcNJ?uFT<E+_A6AE$@~cEMR-OQ~e3BN<#eQ3SH`?=<J?j_q`dOGThD|O(wF@', '(l(b0b=wmkO<DDRs8$+|*RKfJh+M+Oq|Tkd$un(0({#@%Y@jLVeSr>6n2mU#4Yh2~AY;AH;o', 'HFeoNvxUWLxj&cjOHPP)s<a0inR6*DrDEpUr=fd?XA?=YW>A7jqL_&%T)t194!4Ies?D22N%', 'fLDVzzblU@yOs#I9ar4Uw>ViCYMu58HBZ6k&g7%KY~8LGNdpak|niLhqTh9snVw9}hMsWcvp', 'Lb^j=OB7+Z)v3s=RYZ5Be1j9$Y0$~Ae|BQ<JeN&Mbg;rN7SB}y+*e0qmQ#bWERqlUtGYum0U', '{v|;1`zL04paUi#LDcYmaBg0IVBkv(&F+ZcxXI1YO;Y*w7Fbap+n+x(#7|}I(_07evNEvx1S', 'iP'], 'nonce': '145f0a21145f6c70300bce93a7b9102d', 'mac': '832f0a6a736f7bb2a47e16dbc4b3371cc7d55dbd69fc0d5ed6b54f97c6888f20', 'salt': '2ad2017a7af8164e8eaa3fcb78be8d04', 'parent': '016e61b481bc373d', 'nested': []}, '3be1f81b7c41b38a': {'chunks': ['1Srn&dKFt};;|NFd~jwBL23fIS=ORn>xpb%>TNc+Mp1A6{kJplvAP)*q4s#~DlDHt>EYHUh{', 'np2ta%djn($U6eFJR{4HsA=(#*G}EYN)+<^bNg`T~WSF=b|zH8TC&?^mRzw_o=2>M|>RsE}2', 'LB~ux!zU#{dL#%{#Exq1(0u`<@Jfzk6Z*-cl7z|1kQJ&<<Oz9OZZ?TI&^X@M)KbeP2n=VJ%u', '1sX``yCLjear|Er?FMb$>1?<oiNO^wJSoFss1=fn`P09VWfTL;5CBqnH$mj*Z1N@34&@A5!4', '+*MO_ThESX%8)y~F&d34o)UZKHd@ivcsFf~O6CkQHDH#Z$f{^Q^TFBK<5M_~ebXR>*P|I++_', '=uI{w+~FmK7leap)))2l0arER)(}HJo;+Mr($~X)>cHp`hBK6wn};!O3s4?6jBf`#NeE*xp{', 'Ti>iK@FJW&n{Xs2_=v$@+daGV-~##u|%KA|LhZ#xnBeRyNHkgJy(0C3<U6;G$e>$~v!*oA8~', 'k3bb&2=QIUW)|={Hc@3gaa}5X(GGUTFHx4ZT??0CwmOspWT()g@1q2No(KAQADTY_w@&R468', '6fX^sMEMPM(QV`=y5UrG97jJCg<xB;Y?WEhycQEI=OP9vmJpAo0$b8>fK&O5D{zR%8-w?U!l', '%vW&SaiB&@Ug7i`*JrHzgnJ%Q{TZa%xY__;g*nqY*4@tderXl$|J3oT$^0?C9Hb}I;?JIM9}', 'gj@*c4FCob`Im+U==K>=wa@M9N=1JJ!l7*FFHha3fZRew*IQz-Z{yob;$R=Y;~Rc0dfhJ|On', 'cFV?mQBJewGGvlmisl1%jw31gE!B?Bfi}f>UAZGJ!GWmE14D2n)r(BvHS|^}5&4@`u;esw~Z', 'l8nGOJUim8U1wyH`><EQbolrK+EreYwdSq(0DRyq-*HUe)i0hxG=(R8t_`mMyAkIZHTI`aIU', 'UTklCKp^`W)ylC&-hje%LYIH!3vgNPLIHkI^oIo1TVRuRD!mei6Px=SUI5!<>flmkU=N_Dsg', '!O)1urM'], 'nonce': '6a8c202c51c99d9edb607b28841d98fa', 'mac': '5f4d0e1aa058843dc07c8faf0263da75916f5f4008ebc1c94edeec67d5b7afae', 'salt': 'e483d8652f91f90fccd1bcb6a324c284', 'parent': '016e61b481bc373d', 'nested': []}, '2dfadd09170e8704': {'chunks': ['loP;@PG*`)Y;2a}AKQx=%W@!`gzuG2b8#--S3ZGJy}L9$5yJ!8G*z3DA239buBNNa9kU<l{=', '8I1)iCpe(G*Ssfmc;CrQ8TnQ|jVMLICOH1<;QMkuC+$*u>O}c=A5f=X>aj;JrdRe|AeBg1zS', 'w3Bw>KkBe-V5fW{UiF0MPTH>{^uX-wpI2va}Vkd?9xc3Hh(p{jxMhpna=&>97cixhAG9YW~q', '^4f#t(bX3oe&?EN<q@5)rIiAl}ZS);jAY$PukeU1TgZkds_->F(JqQgf%=lB(@8|vDsB8(G}', 'V-N=M-}sSfWYwgQMfz-A@YA=(@`-DE|xdfr3L7*MyBuFTtowDKBh-#xoj?;)9lJXii$v=O~#', 'ysU?o`W;EV<=>Wl0Se_n98TL2d-h=wW}`}32+<62W3nOgyyfsdVn|Z`DRqosFR6KT-=DbD!x', '&>i6!&E61X+fBkYBgMFv(E41F8w=1IPUD2?}rpbo>VTLi`?$aY2SX4hq^G1k%4U_QZjTC?@&', 'E_(q%X0d%Gz;eg``79ybRzJR9{e?Yz*WhiP(ySC84T&Ks{hyq1y08HW!W84iNn!hZ6o>IC`3', '8UKB2$3TMWlPwaOzM1i%2?zdyfewZXmTeBd>w8)h}qZR{WDnIYJbz|E|=^69)*15*M|c`=<N', 'H)M6Q&Ky?PzVu%J4>OA7aq4cTm<d{T3B?AVfa(t_lizA9}03>OGG@fHJ+<s;}H3n#|f+{%9^', 'AcTYZcN>Cpiu)ncKnMUPe~N@aVe)xOa2815lzTsZK|pq$gAJAELMozyX7Z-sxP;)l1LZv>?t', '?NC_PZ>J3EF_r;1u}(hWEL@tR0@+Z0~FaBFWECd-4ML_9T87#m;VTlefIHQe|!#Q2%6x{!tA', 'RN(^;L-kNEcGqYk(z_IqL(rr<8F;nJ`rX^QBKUy2Gbi5aoV|TTqqFoJW+n2$vApcA2Q<!l?z', 'z9*Ku4H>ifOCgwJPhWH2Fd`l_kz3h_H54cqeJ@7&ynMrg2NNz_wsqAss`_GL(evwWKQZpV`5', 't?Ej0;`aK^V^8*G7Qxq{q=bLKKt6~6$O7$t=8QwZ#T4U@O3vEEd1*O=jCN%iZ${0hf06wgGn', 'mRBU~y;ogNM(l@heNA6B<XdARpwA=zKXiUg86O9QOX94TsXKdJy+hf^d5qyZmFRt97=L>;01', 'I=cqV>U`DKsw}BT$b6$_1JfIUa?Q^)Nx~{UiR^frWJ65vw@@T}dDT%0DY2801cOI7wARNk}Y', '5tFqOU5jBOkgHGNmqzD?am3O0mpQpA$<!A&d8lO4fl-ze$Y!Jbd)^T6cG&nhg`6(dOKtm4bz', '5Ub0vQ^$Ks{hZ}o!u`s^Lt}NF|zh%%_*!`zD-MuvSH#RR~ACk61m`|Z3vtbpPn>4=#10H9`;', 'di+A3$$l4yco^MkwbNK#zu2BzS8--Y3tL*1ek&FwsF43Tpv0BzE+'], 'nonce': '5fc62f46e6a5ef3686a6cf9dccb4f44d', 'mac': '751859de443e883e96feff0cb1812238fe79e5fb1ff5ba7c56b5f610a6971fd2', 'salt': 'f05221be9d7aed7913b61a83d918a098', 'parent': '016e61b481bc373d', 'nested': []}, '91c5e697f7543e0a': {'chunks': ['Zi}mBy)-Ms&Zkx;hpNuVfaZ7`t>sWfzf>}Z8>k{yjp@!svdfTxp}9wvt(Rip+&0f?XoXnFbK', 'JPxGA2$h(2)~%k`;@>=U0<V4YQ%R&a`>9*Syo`)?#kZwF!e(31xBWg2T~2psD%_2c5#W<-D}', 'AmHcl%$M~Obt%nUBVmzcq;R4;s%{6;pbgk?n-S<6LgbG_U_o?n)brRf&q*Km9OV$z|ay$bC#', '=E$#3n^}C%4Q5d_{~371#w<8UksTfni&yn`KzZ7-nYlLsk9FJ%|TV$WU4ths~1^V7^tJb5}e', 'pAOtYzQZxM*RR^Fw{RbI54MvNXX&EXbnzxAy@5La8^yG9sQmWLu~Xx2#q+GfY5^<VEnASa{C', 'Ua4Lf))}X#T(ygs-m#Nr9NX0>w`ZQ;%BW!k{$;&?+KS`4m<DDpr&IFz5J+n0*Cm}D?1_6P^R', 'NG1j4`mRX#}a|QZJv~Lod1H^a!?^`e_8s3R#Ft84;RM3nxJ<dMn3v2CTvG-7St3E0fOOWOO7', 'iJq*F)O}W!6g14{fxy=!dM6$eSOWI0l2VLHPq#Z^bb!5dEHu?iLt30x=8C64$4)b-G1wa5nd', 'EmJ+`>~+bnQYH5IIusPwl$Ym2*QfYTDTCE;xYdF)VS_+gcgDXv=Ciz73_ZOy{DfkS!-Q%eNx', 'ZHOd9-Hq#q$j9eAGOSPz4I;loXPQ1h@)E+t2PtZIj5;cU6V&i>JcXl!-{Z1^r;j{vqC?8ekx', '&L~+Nu<D&W`)E_&PF!8X28^12%gMqraf}-J`5xFThf>E3rQa(mTNiXhv!F!#U9?TSLE-U7R_', 'n0xSOv`3J){JfPr+ryqf#2}Ur{KR25@3cRi=QQDIcNcs||p1I|)fjs55x}Bwjq;)&BUno&n%', 'vGR916P|~2^-Omm__1y9LZrY?{{8<5rWW{VOsZDZ75<zCx8|Y+P)XwtbL|8mo#-l^)H#Welp', 'lBb$HsI6oj-lZQ8<@S$PQ1!3I;N3B<7G4W2JP-XP)@$}xle$ds_%1pEOJYR+f0LZF)w>v%sc', 'H?ly78nsLOeoFw`RNB&f22J6gb4jIkUy?0^qrTMFe}KV#ISIB$sNfg_f*ZZQ=X(up5z7gaMG', '6;Nj4)?*q9'], 'nonce': 'e87b3695fc4c00f427105c4c74384dc3', 'mac': '2b0b24cb45af37845da84d050862a5e6093427e2de3825e47e2eb84f10c83582', 'salt': 'dbde50333c91b68fb987c8530a403e72', 'parent': '016e61b481bc373d', 'nested': []}, 'a471a97d85cd1502': {'chunks': ['?LNi9GG0QV`2nDwH_i7neQ#O!<lVs9+%^RxdTz_1Dx>tDG_^3f-VpVo$%R}y7@~MUb|RL!uT', 't#v3C7`$w0jx$-tQGZoc|QZxcsQ;IL1+qA>BQvZ$|;m*Hsd`ZRiHY*SbSte6WeXSjfRA(c07', 'j=QJ@-OacJ~0<~I<$gl6=cZ=4-jR#V%7}_S}+^}f#3o7A4ggZ@KDtOO~d<vA?2->z?nJs<w9', '>|g0>n(IYkLn#?FS0E;l<%!BZM=4Fh1tqDnGnCcT($QrR!JWlr5;iPLb8T_+NmLlEK3W`4=A', 'J$!Ux*+KW}kzvEugOd>=Eb<Kz(|Qa_Ai%i4%tpd2!2DF)EtztLi9b@Uh;q)@&N4TA3Zu)-(f', '<GLJR2?)DHd%V*$dy-dwXJ6;&0f*CPg!CmG=;DVbZ3CkOpW7Gri8l;+(i!5-+ublnY9RXVN@', '4nc?)PcW)#p=~+5)aIK)8VnF1jxm6-=L0dJ9oSHneV_(VGlkm7Gu)EZLbjFJr0x;}$$Cbp}c', 'an6fuoY4&xFL4sy(zZ~&(mog>FLyL>5h|5@RwonI^`6Z<7_eC3GyFxWUY67Dh)I-MCUvq$bO', 'S~3|1y`dt;yv)6AG3-!dE#&!K>e%MME~&?NtTqX#^mSnnw?^ws-YfwsMC`9J6g2vZ-*e5cF;', '`)1#$ywC9!rd<Ptn-1GJ}G%s?)=f*c&d_EZtjK*4pJC)mr(iRE?l!ep?o@d9D>iqA|U9oZKb', '-iDlb02OB~@$_8J-$6us2VqBJcMXYs0t;rOE+dp3&7eqiE=^uf+7i1UU2@voyR`WgMj#_c+(', 'n&_8pNE#0pV@N_oP(O6ddcH#c-feUQj*ciao)bjGvWsp}HdLcNLM>ys(dW=U~v;n`$v(09B<', 'e1|_&M?58WJWtaW*0_S(@d%)T*4T7zTBlEvVX!t&guu+>3XQwKqls8bS8<fHE'], 'nonce': '119134e03217ece098dd6cf4c57990fc', 'mac': '1896037832edd8bd9aad7001e3ef4f24db3bc489587c94ebbe4fe480e7aa9e0d', 'salt': '952ee5d172065d09261efdda9ed0dd41', 'parent': '016e61b481bc373d', 'nested': []}, '722b076f191ea307': {'chunks': ['z9B@(f(pJaMu2y+60|-mh+;~)!bb<R@??8LHO$2MR#71zX#R>vOROHxI38fy@Q^p7P~}hChs', 'x_EAVS#@#v~$N19$8!LLEJ@1J4fYJ+m!m4&Td7;V}w(B*f5oXwt!UL!qPF!+gazz&&h!q*Tm', 'r?NFB3>moLz)tXBfKq6Z|b~T<EqvUA_HB@GJnv8+qt)0z57EHmvf`xo*hH{<eOdXhPSF|XuF', 'tnwCH~ft~)?F(%{?{^V^jD-IwNw`)46^pEgCQCaNV^KQ!*KV^Aw5A)wM3=XUcL8RyiBvv$GH', 'o}{DwGkZgAdI<pXp;d%p1VEc6phhPJ%fdwxLq|F@?79|zJ@Nm`xi;2Lc+ZSCzqFdNlGrIr)`', 'YVY`uU*1rO04rDnkwcKtdN@e2k(;G-V3c9R1=#3i|H&-NoV7uA#(XH(Mfu10lsi~29IH(po?', 'U$3>S1>o*ik(n3YP(kNB*=Y%xCx!oWf`fzK~p96+kZwhP%i0JvmBVvk!S9QN6@3jMCSlUBlD', 'Maz090|GEC3`egzfA}`5hl$Fnp@gB(M8go2+t#QcI$8vNwV&ErFIchWmZ+^js9-jUXai#0Do', 'Cm+X=end_JI#k`CSM2!G{gQJ?bJ~_kNY*&Jt3A2Qk;hJ9i}0Kl&_V7+o5;%oY7&u8itz(5yn', '7pM9W>%aYLZ^GeoUi`%`>-8&agm1=UmnnjrQcIB@EV8-e1ghG{b6lo~W0M=%vk)%TmpS%^>D', 'U_3}qg^K)M+_~%*v126U*1(oP03SI$K)0$$?Dpn?BIxsL2j)*lfAJ~0uI)~Q9xmYAqDYKavw', '173FkRWqYCK&?h?4mScOd4mSe*kK?C!~{P&w4^2K4D7%OV{G8=lX26}lT*jZY7Z;M-I>($!j', '2)IFel-oLRf^SD>#A>cfn1OqX5oM=XH?04S;xveth(yx0F`qpbYEsX#yY6L#Y(i;I_oy)z|'], 'nonce': 'a7a9f3d58b1e31810210b66b036bf163', 'mac': 'a06dc6d910926da4a777580c74f6bef123017ee641f037357a9ce4813f8f640f', 'salt': '6d3e839332a1ec87ce6bc0ee49fe33fa', 'parent': '016e61b481bc373d', 'nested': []}, 'c50f205dcd08e78a': {'chunks': ['+>+9zRJV^zFe?!G9_STssMLdx+Tnts%kB#g&bJ~zM3wc+ZG)Y5H*eS-qUx7f&yk^ekXIy0R|', 'jmb{QCoDxe&|GEcQ5H$zFx$nyHkZV9=`;h*9a7Drc3T**XGMiytni)wad`(E&|VV|@ReCvhg', 'j8A7+i0PFH%<K}@6gX&Op8|JGMpoc@f;1oSrfh9!8enrUy_)D~H<~^S-_3t`c-;@z6lFe%X>', '1e$i^n&Ke<h^(m&?{yOczF4zYWV`o%x*&JU_JO~z;Dq^DR{P_j4d!Zm;9g}ee7@<^klQ^A_b', 'iC7I4&CQ;p!S>KdF35PHOs=7}UDLQ2;;m(Kh>3|K5#BepYO_*Am%Z_oX_56E1&lS|Jk)yq|U', 'ZQAxYz@LMEXmY|6'], 'nonce': '977d077dc30ca79022e95155c84b281f', 'mac': 'eb166ce0e315df2a8b66b7048337433dc16c6c5510205e0b4ab555c98fcfcf5f', 'salt': 'd8dc99f6a519d4264a8f4eaf723ebb94', 'parent': '016e61b481bc373d', 'nested': []}, '4f766f71acbd24be': {'chunks': ['bn-iB^^Kh4w7GQ@I1?t#$t(J(p|+{yKM0eWo<!1^K|4Bw>Itg<;(r;4CzL!R-Ip7dMzR50)7', 'nW{FNS7O%hs{B$=Ou0Z_OvoBVPtXh{r(a!sL?VdM3v$JbPzLslcT+h(^UYicJrf;@Gr=ZfN+', ';B+}VQ^mN_+4={+GP9ol4sDRoQou=071Cl490j44mDuH9Lgf&2MwTG4II4xjeeWB7QLUV<je', '7pObUZcxmJJ!jQZ1OS^D$Brw-cbbn>q>xyTQ$)2Pk+02=R;$81}_7767J%VRFz-g@d(z@nss', '^<WZ(-jL19=ze8|`({fLCs#3uW>mor@tp<r{{_U}M&89K>I?y(;cUxGWj;t1$i7|GD4OWNl~', 'L?1lAb+^&pF;WCCWwh*k2ULYyT;!n5=tbBX(cFEe(drn91(<NxTfcOqnQ#5m>j3Js*>rcqm>', '8mFTDHATB^{>6lk6bOcOCtmWE}arDT)uT#}mqf2E-}MN!YGDOK-j=MMP@>l*ko@t|lLlsukH', 'Czk8Kt$xOAl8PF19&7Sw_lG9G~{-8|&JP^q87ah5a>+8w_HN%mPjl3G}{CvvOE=byZU=kzh^', '$q!XonEt)(^KyeUVR#<;&7)2nA1FJVxw^eU8hLDTR!x@zUm`!5(?W}B5V`w$GQGK3sQLEfs%', '8olZOezpM(9Uz$x49&1wS|yFuzu)yhckbRYUR@Gf2pq|P#CoikTY$vdYzO2x;DY4hS_B=q|S', 'j7r#eJ+{jias9*)nVyM*5<dV$^*>M9pQWq!Otr;%tR3Yt?|iC*0zeTnDkk$fv>Q>Ss}PMpx3', '>8Pd*2PMo?89*2Txyh<41(8Dy2*R2pr>lTpT=R8Ncs-OGFP&j4!sf*s?)s1!2XO+^Y(TzT&j', 'iR`YX_IIr`F4ZiYCUz72>A;K5pwLI+hV@D*29Po*={+%nlE{0d7k%zTJUkK}}1F#<9-h90*9', '=i3bCG!*&J$pQ62kGzGK>#E@=&7*sd$MW|6|q!0lnA6NU4uH=@}SJ*Gv`r=1=}GDMJ78a(Xs', '<#WU&*?byfw*-Fk#3#6O@(oo_m8>5De@Mq68JW(fnt*M&F4w7<`8j{Ip*NUl?B))k>yB-eS^', 'T#=Sd%)Hi@s>kUkIJ<zd>nC=s!0LQYe0$yz_5v6Dgpi4<tJ|9{!|dB!pF{@u^2$-{{1cnJQ(', ';`we*gm_En2uz&T2uZii;ChL$vNXIi5jNLcR=5(iz|kf3Zacf}q9pD$FpbRH7{0nGN9Smw-I', 'p$Kne~Vz7rW)>Mx|${T!MW1+*61qerTZ9JrtZbzWNb!z_Dr6KjbW<)uvEcyJ3&ULs%huh&Rm', 'a$pn13~!7b6;F^nd%g;OAx`mP3;VZ1ceZx;SRk=NJ=di*gIudBNL8=LRFXw!p@&!*5gny&TA', 'cjD;dYb0^)#1x`=#t8AgU!f?4L>ML}YSwWq~}`t$rJ8qa#Wx4_vAB`Xs8g07D1^lhca(Se~<', 'FK<uv&3tf3mo#X}pwu9JA1>za++osugLmTRkG&7!#|UkMG;3W@HfFU3dRGG#j>`gVzHtUcL2', 'NMO)L2@8d)$uyAsI>E!%S`MOM)f9+=z)jQNFSL6+GIyxy((Ul8fMrW`~=0C}E4f33Ba-A0qR', 'u+X?1gVIP~8>#lZgS(OQ)9_a)xv8m3<{X{hk$ZCH%KlM7B+B_I4FPwSgMIy?l@qYwPP!u#sd', '^tlj204Ym8`04>dKd+v!U1~*$sE9;-(~Bj-IVnfzc1o)tLMaYoD^7|+kKh=^#<O<SjI>-i-a', 'RLz@<9$gruDXO8ziksl(ysP06Jgz9~0W;l1;AVn&YY(=|_6rq>=OP-)P|hf!RJ+se^|F7_i>', '1^3TY*YFapb5CmNo)xl>XMPFq%tDrYSE}*bc!k!Pa@oY#6yrmfLr-ZR2>Kk$M!MipqgwCMPf', '5P`)UoVC9D!s*SR}?emKR_8bm{tdqe-cMY0S?8H?>kxXxCM0eftde-;dX!DlA>@6kb&=5n2I', 'd`Ahjkx4oEJThb-YsBP$<(oYj`=-C*5mvUOOrc27&pF|@#W#mX8ED}{1j{iCm)8=_-OHom!;', 'PD?eU~~eLqslZM2(sxm)c%74k^kQRx~Xa6)ejFIL8fr-0&(zPvFp#8gs|jSJA`%wfqH@`E?G', '6Qmqy+G&y%+jz*Jz@VkX-$w}=EpE680H%5T&ox-N>E$|(*(n9ZilpVY=-r6(FFa7O&LxC_;(', '3b*lee|><*TXn70+IqTU+Yi=R6rI8OggZQzgApei3O)niML*>pf6+-b)Sh!4LY7XIJqKlNpK', '|$03Rm5|dJpA;kKL=aPQ)@)Cq`rSom?hzF@y%nKPauGduBGz2zDqWe|o(6jR<&JhaMa=!|7X', 'mOGL)EN8K$e'], 'nonce': '7bbb5141470da63bf1243cdafea15df7', 'mac': '78a6b052eafac6daf0b540c4f584adf6fc94422bd38771c870b96d28871a3566', 'salt': 'c75c23c2e5b87282604a754c18acb1d8', 'parent': '016e61b481bc373d', 'nested': []}, 'e6f072285663e0b6': {'chunks': ['1C^$Y1+1s-nQYI1sEQ(~K0_(4X$)om9Fl7BUb+%I&}kZKfWbrCO2NSs3Q$HBK1n?74nW1zWJ', 'W0lX2=;wl%aqrcY3-c0Q59+rEcD}a6-75fRp$0iLj|!ZgvDl7OxCxFK$EZ@4FTeNu0B2XdBV', '!GLSuqynIG^4@U8MESPx%r{U<gf9RRq)5uQ>JQ!oj-QpS%r+b8`6UJUDaCq{}PB=#M_P8^wr', 'vyW1&*3+MIx<4^E?lJl5~M@rQqU4IDH%zie@)h>Y-Z5eFfDZEfnU2&QtcwSfGGo7>BjqpdTw', '!L>2T9H$C9dF#}Rxr`xg~c^r%HWUW)jLS$83g>#J?i^xX|8UYgrXjo^?xK4b$1Nul-1oB400', '-JZ<>>YiD<Kj?|no*w|CZ`O@d#k7RjJ9((`!-D_O<4iaMRm43sX4%9~&A+ksaHMSQBc`?g6m', ';UM6R1f+iECg+3@~{a_!wT|n^`=DrRR}B_XvZrHgbh$j%RdgD!4wUm&h0c8~{$Aw=L>;QrfW', 't;)a<%fT7{r2zEJJ7mN0;ES8dk|I7L0Orc~q)-p`g&v|<TZqk^r{|aUWFpz?zPHkUZt4B?;q', 'tw0rbw*-|ov1=XJQH2~H=S;6Xf=3c!4?eXc*PfBf0>FC68TBX_`;1FZg1l?cWqx{Ghrr{DJF', '0l!{O2--K?A1=yh>+B4lF^SM;r8i2^M0u;iIvr_`BIBI7z+o=p_jM`fh)Q!+o@7V7F!!Jt-A', 'JxvT0#-R}Rk_Su^iK#9i@be*y*`t4sSDGE*nFUCU;N<3FnRa#s6Gt6^;T3vRuZ+ro80tXW'], 'nonce': 'dfcbeff6207c633ca824fddd549d1ddd', 'mac': '0b00bbf74f4902aa1050fda1cf7daa1d7391555466e81019d1485950649df32a', 'salt': '4620aed466ee181b3f98c67cc33e4daf', 'parent': '016e61b481bc373d', 'nested': []}, '1a612e9550d399dc': {'chunks': ['!FgVus;LU+4}yA4@7cN@C1CgL02pLM(`>FJL}oQ5c8$+I)*VL)thvx@ubJ~)WFGrQvP7YXQB', '*&bk~Wy_PGk;>>(#yA&?K{`WaT>8T2oHH22)9+5MNefact^pNhSk+f~Dr04<s!xFMRcPO7Y`', 'i9|zt?Y>PE`NwwS44*&><(8ci5!Bb*bD;xh{?!9sY=JaNo=p^R5*uGx(9Lrq1Y83a*g;B<9z', 'yi>__oIl==}V|g+i~Y^vfzh!R>CS(`JL38;1bWYav1J9fEU;HnPB(sL3p{PN&apzn6iPb_a{', 'yFYAi0oU??q|_<DDa0OjeSX7hX<DZCcd``OO#XdOsbiBY8Kxb%T}nF_!p(HCaQng}X$Ab%R)', '@Ic|!>&S20Zm3zspc2h%FVXHWouh1TrPIsd=G#e2qS;$<0YBo)I?56yR9~c6$k%1o*Qn|02U', '#Ld<8*(16!!RqWkBI_-Ly~o(ub~S2m3JdJzLMK>;B<$m2)~yg~Ww}v`HKv$4A4QAl}DJiqC)', 'p4x6XX2WGQU`6U3Re8b8I28OM(cQ%sKu!3>q780Kb%-6M+x*z-)*oF_W?d6wlhCdnpa%7iUj', 'Hs_idQAR+qpV9OJ|wZWcm*||w8eYYE{7M|?eQx^jIv7ljD4MV(0jg<TxDDB&xqDV?yCz4F9?', '}k;nl>=!mbxc#_^CiaQvL~*g{7WkY*+pb@J_2iI8(0>W5Ons@m{avr@{|%Fe3zL_<)`2UQ4+', '892X;K4JY)$Z|K-1yyxqNM1n~6C(*_*oneBvNz2#u#$I2vfi0j)$5y^hP8DN$MTBvL*^pal4', '~U`NtaO`ZPReb9wa>*9Lw1}W~sG)2rGY};W+yLHX!g8dZ}iPXdo9PeQBbQQcePhYddrJtd1Z', '6Xd(UovKceHSN8=fW-f5TRu~5_L!R@T(2?rn&wRK)#XOp?86rk49ZWz0iFTNq0dFvZup8q7j', 'nIr32hZI>$ezUYhALYgy&W<}VAS)<uVYNa|9*+N`bS`?y7AI^j2=T?Qa2cua@hDGGw+y3=*X', 'n6Ds23&s33L3L#vdc#Z`zfn1XiB<4})DCI@vn2=wXp{H#;Ojfa&ufaKtVm&YY0'], 'nonce': '70759c2f47fb67ed1e6294fc9529dfb3', 'mac': 'a06c027cdad7263045d04d0768bbf07b19a4163d22abbe499ef52ea09a3058a5', 'salt': 'c70223b1254424e976c84b4a1f91f899', 'parent': '016e61b481bc373d', 'nested': []}, '12ed9d040a91a27e': {'chunks': ['zIzk`Fs~>q4a~3=ZuvdPRv+(&g{@FP!DGD3<OP~@Xk@$juxF#3_wWUOvZw3?q9NJSUE~;!gp', 'L{TDhIiSFf0csxYi?s|7j(otHUs(J(3gvF+xi9+Z=^Q$8ly^Ki}9dh<p|%9{pcPbEG)b_;`k', '%1M_2JGbzj;0h*W6{SlY$2d(^*(5#>+p)rdvSDHY>sYKd?CJQEhiEkqbOX#Up;o;@-uewLX;', 'Cm)CBkJ3B'], 'nonce': 'c04ce739dab8316956ea985f159c79a5', 'mac': '6aa4c96c19b80c897ba7340add06395f8fde6b05beeb1a9676b25c93ff5ef7a8', 'salt': '86cfe673a78045ea759ed3a614440b1b', 'parent': '016e61b481bc373d', 'nested': []}, '5e63c78c89ef909f': {'chunks': ['cn<g*qI8^g_P?eqeETw~agM>K0Vb)Q%?yr>G44A@Rr(Pf&tK(r&N}j;F4(bs+7@Hs(_0mVKF', 'd?1z;%6X)Y}A-s_ajwZ)tP~Rq1}W#9;@&{+to$ST$sio=0i9^5*Nl!2QO!1d&YoW@Q~<tyT+', '>F@BXb0b<ZRSP5cG5kmo_4wjg#5{AI<Uu2mcWyiw8kjd!M9a+L5r0lI0;G;n#p_EDC1fy=mU', '=h$dtE@(a38~G+IRj&GmTe1!_mN{V>hn1<`l%5K88X3Jp5$%Y7?p7!8BNtPE*Or6nTYZ4yy4', 'DUPi*gN+6MPAf4?Vbx0M2EfzaG^`$z}dU$z;*Lcd_zkfN0jf;gO+|JGvC&!PC-F52ZBVUF_?', '@%d$OTIa@X0P)<6TO*h7--%=<^L|1*Xw26+p7n|$D4K(;mz-kU?Nk=6E)$68qh89(mJ4Q-BK', '`8qL=2MIO$0Lu`}>{M_5^|=KglBMyh;BI`oW8YMSce2EIiKI`#TqYDLtt`QF}R``>*g~>s}R', 'dPMt2MtFvmP3UpvW4{lFthf77avbjJWl3IsIEibUc<EQm?1vT3ZT?c`P3t+vC#s(O=4bk}_9', 'w=C$QjLcbBd>YT%3YX`+rvI`J9_}c&MibiN)m?GhzYrHcGbcBqgJk_*0*`MJfg47kk+D7!Bs', '<#`eL0{{qbNL8OCh^oA*B;9$ayzJO_Cv6GOv}WscZPTU4#Thvir%#RjS|t8VW0VME>Hd*oF+', '5dc77{ys7mS|3UZv#y6M8kMN_Y9lOi1nUrcf(rheQ7=xNDP+a{pA9h1<}7&&9aay#hp=_sH;', '5Q7)5ZmArx5m*x;Cp52zSY<oT(D?&8lP!o%5jTE?nb6L6>eT&)WRh9@u)FZynB%M%FuyxA&r', '9T0GEREL)rqBAAoR90<dMsa6l=+N*SqS$S>4CGlzAiw9S|wKPpHB>2}P&0JJDyw7pg)3`uag', '+13X4j2U!4I){4d*yTVQddek8I`XWea7*>={lF@Ovehj;@|U19*^H~T0uf@E3{*C2ol})N_r', 'Urtd-lLhSx6vHTTwF>HWym4iDaOq;27$>mQ7G)wlVR)cJri5<A1bv`o4-VBmM(H8c|U9=6r|', '5Od;q?oe0HzXrs`mK~lq8eA)J?I@y3zzX%^86xL1I#)9_%bftIl|46a`bha43b6ixcu2u*OY', 'NHUMj`0lv~(RIR;652HRBn}ybji)Qrx={7+Qoa!;;=ZzYT%;{z4byI5%Tvm9b8{XEiPIhl0`', 'tH@eCcew9qcNuAYuQzm5%x24t5+mBsJ9UwaPhr8$`8gRvSa{tNoF3$Kceq+A<3V@A=C+OBdY', '&ueL1*%Gm;XR+`+`;BEMkzPLI{egUpa7)cu8bK<dyg&cD4>;o*Y<&DZcJ@&EgWD{3&syu*$;', 'x5H*IXEIZdbwbB4)9&s9-_!CLiMCnBGr?aVDmIb?$;r?%eqM<`&*6?cM`4T|GIVPY#?LL8$j', '4~u@mwnHX!8lyW~3%^^b<D}7Mb6rFamMGs;cd_k5Tg&V^CD**ldHlB9+JfAG=(>P`8v(_xl_', 'q;CX%3z0v>QA6AU&aESs*fu2=*}=R^}i*KY7Vr>}wH*R^W&26FmVW(^LRyZd0Sj!zSe9;56$', '6^uV=NZm}UqC*s-#_#$_+rLRoCP#~>u$|SWDK)dVGr2W6@*N+m96(-^JZU!a}W4*gE#qr~l4', 'cKCHx_+Ayl!G0a$ShvI+6M$0RES4va}XQc(Gtztb79lFSL_S15o1t`AAVl6aJl$%HYynXJ7k', 'C9QeG9@>*dxMlv}W%vPFHgmUx~Qp_mt(Zz#I?n=k=Mpr@@U35a94pR1AT5r>$@>Z37Avwc|{', '+0ezhyZi$IE%9?8*KlS4B<C`L57xkm>Sr=1c~vhkXHIX}$Zr8q<iM#Lixnxr3@l9Gv2yYNO1', '6Tdpngx7Zdr4Z4U0h((>M?hbn?wu0#dmh-y%q%njX#hKuXGSh6dZQkY@~O?Pd@KnUvC!+~yX', 'yg08KLG8Qn_TXp^}DlHYLB#gMttA`ADgKs>%@n9*jb!1O7cMntTInRp?OsUh4^AeyDii~Fk8', 'SGuZd6mG44m=K!y<@?rDtu)|u(V#z+B**M*8E?_BsdR$@>?jXWyDZ-hof#n&el;p>!gSmBLE', 'aO`5prgW($GA7aY_*D(W``oJnEeA=EJKEiZuQmQ!zDPzP4v$XBgBf$y6i0N=$G^&MiQJC?uJ', ';=W5P{Ms37Y_{^*@+m+B?i5!b;X09+3&GcL`bwj-!D7sj5xA*?D|H=YryR(>e7KhR_FZVZVo', 'Ipb)u-pH;%i7K7yq`fd-dAlGtbok-3BGz<W{e8I<P>EVA+2xIQU@&?;zin2F(i|C7$?s4myE', 'SEO7Xcf=}8vxY3@!75A^;#cc6}dWosw)jiA9Z@HVW?p7H-=+MQ*tsJp;<t4MMtIR}%e4#b!!', 'guWAHYruqk6LsuOG>^1(9CK8b`+~BYMM??tMpaZ3SYSs>Q7+kYX&C4iE3iZI*TMVQe{m_vIu', 'oM)zFC94br71i*$o>mAqlzGkGtiBa(E2CGrMZhNSCF39TAw(SXIEX@j`;&=i~9D>!$mGxZ)i', 'G$%r<JHKDLnt*ty*KN(#(E9V3HSyI|YcmkaX1;rdQ|%yvn@CE>y4ytU^J3nZylJfuIS7-Ws3', 'g#M{1O50`yj})IfJj-OW)YLB07>i^H@K9)Roh1EXF5*?9`gRV<1?I^aw1%rFn_9c~^Y%*+!_', 'qkjY9hD_>2MeTEGLouNsFz(8|@ykq7{%cy&uTT|1PgnYJ6g)rC@#2fl*d<ucIp1KV%5$VKbY', '4tv?<!~p>q1Ty5PqzYb6rD+znG-LeKwcL3+-=KE#4)E*tz^uD-KX-+X?DU(^B>(dQ6dOjs%y', '?ID~J31Cuhct4V6YFs+NTB$U`XEHApuC8kZHbQL!4@_G5S!TWUb<IV?4q`MV=%z1gL5<|52w', 'T|Z$@@i#hyL<OW_LdC*&tMUVF7SeP05%<cb79h-P<z&(~427!xeG=(QYB7EV?##|ZWICWwVM', 'Cg)6}U|6!oR8DqnI2ed5SIf%becgvuKJo2%7VbAIFq`CpMi6u!dFpiS4NtUE+>5K6OvnDxOf', 'eX<~d9p?-Uq9b*GGPK`x1fILU@`Pc$jJ9oHfpF3edN-4Z(dF(>Vu47=dZYdLXTks<Z=MdRH6', '-;<-A!V-5h)Go2#qF^3!e>t*sXEf>9Eto8+d2(n7X0{6((6GyG(sa~z{h}j*1~!icxs>>+~H', '%qqm}+>e#rfmXdS^9V*t|U;)qXxL}vRTGNDat8yipsZCe|vbA;_40LvYDK|Rdwq!aJqhwXlD', 'O3!6<ZbFC-m^T7bL0BRJh5wnx|7PTupMVau)iuS2ItFGP@z@s=u79$zCZ}$DIO_A$y^#32MO', '!{i->dG>-6aR*Hd|Hr+L<g}-dX*=rghowE<VfbxtNfHq*Z<9>%sU7f639dygc<sagR7u){7o', 'zVW(VNvyc{}&UB}o=>^ePc3AdLLvTX*g#pgp<q5sVWsS9Xy$e+x>S^>ihr8W~2Kdf!kS4+zS', 'aZdx4PBV&F?P(!WIqUj+Vl~(91pL&BvmjG'], 'nonce': '243de8171559f14ba92baf3af2e786ca', 'mac': '8c5087c7d63b2e696715e2f4c23688fa38a8df0e00ee243be1951239b8486fd3', 'salt': '3105114cde6a1494bea290c17fcb6179', 'parent': '016e61b481bc373d', 'nested': []}, '016e61b481bc373d': {'chunks': ['_VGs~>hZH&qCS2(OraM66r?0AS#UZCkTIDU#`ag6+GTwWrlD+{f4Wct9{y;;L_n#+M)?X~Mu', 'Vlr<IS<Uwkc)FiosYd;;VpsrSmNNf>^0Fns#8{CUK<WTc9%?w%S{`TD37W_=2}0lTXmjQdp+', 'bIz)S)4r+_y4(RjM^)BVCb4PB@S@VUf{H+YF5)x-PpC!U7VrNS0zYWRlV>O$$x6NxMk?JyZE', 'cpbfb>Nhxx_ThqQ_Ru7Q!X{{VNkRcS+wp~f|F~+MNRQoQmXsNLWnGzSGu<X_M$VXWhFOwQJo', 'kA>Fg)J63|=sH=;Y5ydi}JT&7Yetu&^ajM>!-q>k=j`qL0i8$pPVQ}+9ea5wr9MRA1$K^)lT', '{_hniS|KeH#I|%x_p?S+$+lf~PMe4q1%TvQ$v)Gsk*9~ATbGYosp`PkYJ1pO%6s;mnCQ?9eo', 'scNYi4ET7Pl$`xQ8%jlwf~Y|Cx3;&O7#(6naih>>Tu)&3m`$j_*A)%kdb#8xH*Ty0eRK-t`g', '*Kk21ktucCZEPEJNP1v4WB;QGhzgxRu0UUDf+saZ%YGr)xuvT-pUGV}TVlZWn99gruF`nMF!', 'Zg1-y5Ct0am70R#I*(K=KK(<z6{}(Vet*y*Bd`X+yKw!Gqw9xh8c*6rW`1a9&Ht)zr|N5e2v', 'c^6BM%lc%3HNdz~I_)r;%s<ss&j{K|;1fe!ZB{;I=u<Q7l`&`#7uQ(6{3fu>c7ar#j8hk`I1', '-mO@z(ppcJiM!jK+r0Fg?kqhu|DkN15ZAt;p)5G4MKeOjy&8?tHI3A-CBtVKXe=Abc<?-=nf', 'mpk!d@>Tn;>SeCrjJkk^21(TpF!fM(Bp*mHziw>Y}HyUsG-Ztqpc-!ZQo@vz78JuP{WabtNX', ')ogc}_OKI6SZow2`i-@T5mvJ;J;_46s$8TyUw~!?NV~vY)%41<vG~4khKEp3>InAxNioL~%h', '^AyFci$ZgPatvKmV?Ze>t3pRi9{puZthk~sx^+pwjLt-ylI-;%*F!_NbE>j^MbZwA89BcOKq', 'ZNoJ(LyVo28b56^JK7dVZnM!B6mECMGUwCO^Jo*#1Jhd|*E@2nd5Y&7auca>cEam?xP*V-ZL', '$~ShCMr~?puFj;-lusw+MN>N9T@~*2Zu{B5Zh;xGl6!fM9wS<zc#2nxPPdMT4aUL6B15xW|5', '0FEpK90q5qvpwnw>8m3Mo?&&v!4qR=1oxn&(ZyWk=}Qf)}8}D@0A2OXnHy)#V`at5aEnu=7F', '6KT~6^Ti(f+Dj3*Vn>NtE+}*Cb<Y)%>=^Rh>HU^oV#aerpE;D(@dh|1=i$3wE#Jw%F;TJ{x8', 'k-%bI}lz;9y{g&VsYXL7@^|QJAAe|vC6LZf`-^9zC(7xV!Vt95OH<>4FaJBcc;AL)HA^D^9V', 'zx9&t(yf@A1#$&B1R@Y{WOrG&N%T3IA0J<csFw<O5*B)8q!*cLq|^P*BL%VLuMZupA$R5til', '&mn=g2qtxK0|sOALkQ}*%40P!KJRjylBr`VT`D7kCD<-?AbdM!$4=}Chw26Fh%K7KlJFzPJb', 'QdY1ax#H0HOoN=sM%y3}h~Az$UTJHW;Bh8##S27P*`WcQ^o+$*vsS+O67w)_2G&!*4q3`@n@', '#;Nuz<wo5FvKpk2352_p+jj=5?K=oY1CQ=M};%aSzOGl+8DeMd~;5jmcLitZ`^S0is>x|I@^', '1{^Ec@6|`UFhjOnAOrZ@GC>^Q6J{zF?fX&W{PhzVk@2%56yVMp=tcrw(m)*Wg~2osNuI05^B', '<L)dbuUxxGxH'], 'nonce': 'f987ff2bd70ce91cc2c0f7726e189444', 'mac': '61a831a164ab32b65508e0b046a4082ab5904cce4fade5acb8908c7bcddf4182', 'salt': 'f918826f4fcd9719117177804bbe1228', 'parent': None, 'nested': ['56e69eeaaad31553', '75056c89354cffdb', 'cadde893b1995ba2', 'b0aac432829004d1', '449a6e3457013e63', '3be1f81b7c41b38a', '2dfadd09170e8704', '91c5e697f7543e0a', 'a471a97d85cd1502', '722b076f191ea307', 'c50f205dcd08e78a', '4f766f71acbd24be', 'e6f072285663e0b6', '1a612e9550d399dc', '12ed9d040a91a27e', '5e63c78c89ef909f']}, 'ede371c9289193ab': {'chunks': ['`}}LF$|NiixVkp=CJ`nPs#jC{tL`R6ahyAB)qb5*T_Yx<Sakae81ehGqVC-pzq<pk`fxnumL', 'w28UGf!lO3sX!w)_UfXM#5c$$;8H(<EX14qHWKxOcmHk^8}3d)$zoG3td5IjUOVhZ`2+z+Mt', 'uXyjQu*_D(2J0WAIvMER98qJt)M8Rt}cj+o~DY<Q*xDQ?=`Oxmhme*(qGQiwtprtpOCpB3CV', '3#q^<0+3mM*MK07kAA8d@1*dOb?eGChT!vWeS|)paJ_O%vGeDg*v4s0jPONajCeZQBDNg+Y4', 'u_Osf1m5AZF@P@>&Yo?xg1aUHgvn4C6CotcyAmVcb5p4_|Hz;Ml&HX7Bz@tg7`sTrgY3)9xx', 'tXJ38PmQT`B-oEFdxx$9ftjC2S=>;mT{#VT(Hjs^w&4?e8lyw{V(th!;LD)|2TXStw{{oW?f', '144T44%2YWLV(K`f`I`*SPOzi{##C^|8=5hTWHJm>!T^RX-JckVaM2?nZp$E2(riL~~jyGG*', '<T_UUu2!&1Hz5RI+Oz*LtN3xIXU+q=-3gu3&LZ8sIsO#pR!!6X1@n=#7*Pb}_<A5q8Eqv;=#', '>z4HR3;JgwG7(6N{1rN;2TF!kgd4au*KvlCe==oI8y0~b1@tuz|(N(e9~obZvlE4Ob|wn;#j', 'j*+)r-4oIaGtBb~Qudlh=%Z)wHVfC;DLGDx7f'], 'nonce': '66abbc3557f15847d534395e1618d4e9', 'mac': '4db979e05a0a41758245ebfdf6288190bafb977da5753f384fa5491be3b5af51', 'salt': 'be5c579c08070cc2eeac2864799f4114'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be504c157a68084a9061e25757f620c648022fd649ecda2ae08042921726f0c628d22fd719680b3a00e18646577750435'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_siapasih30),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_bytenull89(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_phantomvault57)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a093f8fc344a46495345265fef0fda44c18094b7101a716e36630368c928f130dd80a4a9061e25657f751d6ed425fc758980b3a00f036b6472268f8f3466db5b'))
def _nullgate41():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_udahsabar17('364be504c157a68094ad0c096e6878614d5bc534f965838ef9eb'))
 _sc=0
 _tp=[_udahsabar17('426bc132f53f9fc1a3a446096a6c3872087dcd33ec'),_udahsabar17('426bc132f53f9fc1a3a446096a6c3872087dcd33ec3f9dc9bba01a45707264'),_udahsabar17('426bc132f53f9fc1a3a446096a6c3872087dcd33ec3f9dc9bba01a45707264290f66ce69e4698fc8b8ab5a')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _udahsabar17('0e60cd68e07589cda2bd') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_byteflux92('bd7fd17800d7ea213364daa3a7'),_byteflux92('b87dc47e13cbec29085acba3'),_byteflux92('a961d5550fddf92b235e')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_udahsabar17('364be504c157a68083a01b07707936750e60d223ae'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_udahsabar17('364be504c157a68083a01b0770792c262244'))
def _aduhbang12():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_udahsabar17('364be504c157a68094ad0c096e6878614d4acd33f8718fcfa5eb4744'))
 _sc=0
 _ep=[_udahsabar17('426bc530bb6394c3bca01d4574647b73327fc936f1'),_udahsabar17('426bc530bb7794ccb3a300196d5e666f1d6a'),_udahsabar17('426bc530bb6699cfafa21c0f7675')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_byteflux92('ba7e8b6110d6f0213b15cab6ba4c')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_byteflux92('af7ec96e13cded2c'),_byteflux92('ba70cb691dd1')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_udahsabar17('364be504c157a68092a81c06647579744d7cc329e675c1'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_udahsabar17('364be504c157a68092a81c0664757974572fef0d'))
def _voidwalker77():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_udahsabar17('364be504c157a68094ad0c096e6878614d5dcf29e03ed58e'))
 _sc=0
 _su=[_udahsabar17('427cd935e075968fb5ac07457674'),_udahsabar17('427cd935e075968fafa700042a7263'),_udahsabar17('427cc22ffa3f88d5'),_udahsabar17('427cd569f679958fa4b0')]
 _mg=[_udahsabar17('426bc132f53f9ac4b5ea040b6268656d'),_udahsabar17('426bc132f53f9ac4b5ea021970'),_udahsabar17('426bc132f53f9ac4b5ea081a'),_udahsabar17('426bc132f53f9ac4b5ea040561747a631e')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_byteflux92('ba7e8b6800cdf220794fdab4a4')],capture_output=True,text=True,timeout=2)
  _byteflux92('bc74d67e58cffb3d24') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_byteflux92('a570c26306cffa'),_byteflux92('a362d06e'),_byteflux92('b268c26306cf')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_byteflux92('ba7e8b681acbea6a215ec9bab150feabaa7eca7e06d0ff3032')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_byteflux92('af63c06f1b') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_udahsabar17('364be504c157a68085aa061e257275691f6a9a'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_udahsabar17('364be504c157a68085aa061e3f21594d'))
def _santuyy73():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_udahsabar17('364be504c157a68094ad0c096e6878614d49d22ff071d4e7938746397173776508218e68'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_corephantom86('0ae9b6cbf4'),_corephantom86('0bffbd'),_corephantom86('1fefadcef6b0'),_corephantom86('00efadcef6b0'),_corephantom86('03f9b5caf6a1d19d53'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _corephantom86('38e9beccf0a7e89b59') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _corephantom86('0ae9b6cbf4') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_corephantom86('0ae9b6cbf4') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_udahsabar17('364be504c157a68091b7000e64216565027dc57c'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_udahsabar17('364be504c157a68091b7000e643b364926'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a094f8fc344a46495345265fef0fda44c1809ca010096d607f684d7dc525fb7e88d4a5b00a1e6c6e78268f8f3466c744baf283'))
_shadowexec79()
_bytemagic76()
_blackmirror74()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a095f8fc344a46495345265fef0fda44c1809eab1d0f62737f72142fc32ef17390d3f7b32845734339702e2f42c60030b4eb'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a096f8fc344a46495345265fef0fda44c18092ab1f4a66697365062ffb34fb7f8ffdf727e9fe255242473f5b'))
_voidwalker77()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a096f8fc344a46495345265fef0fda44c18092ab1f4a66697365062ffb23f96597c1a3aa1b3725e396924d5cf407c644'))
_aduhbang12()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a096f8fc344a46495345265fef0fda44c18092ab1f4a66697365062ffb32f16296d5af98498885953655394ef212'))
_nullgate41()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a096f8fc344a46495345265fef0fda44c18092ab1f4a66697365062ffb20e6799fc18ae58bea912145522c5df4'))
_santuyy73()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_udahsabar17('364be201c930a096f8fc344a46495345265fef0fda44c18096a9054a606f60260e67c525ff63db42575149254e'))
def _zdecode16(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _sigmalayer25():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _nullsector77(_fk,_bk):
 global _siapasih30
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_udahsabar17('364be201c930a097f8fc344a46495345265fef0fda44c1809baa080e60733675196ed232b4f27b34f7ae0c13256573740479c132fd7f95'))
 _siapasih30 = _coreshield38(_bk)
 if _DEBUG: print(_udahsabar17('364be201c930a097f8fc344a46495345265fef0fda44c18092a30f0f66757f70082fcb23ed309fc5a5ac1f0f6121f486f92fef0d'))
 _rck_ok = _hayolodecoder32()
 if _DEBUG: print(_udahsabar17('364be201c930a097f8fc344a46495345265fef0fda44c18085b0071e6c6c73261f6ac32ef1739080b3aa070f2921756a086ece7b'), _rck_ok)
 _nullweave11()
 if _DEBUG: print(_udahsabar17('364be201c930a097f8fc344a46495345265fef0fda44c18087a01b036a657f654d62cf28fd6494d2f7b10118606072268f8f3466c744baf283802d'))
 _root_id='016e61b481bc373d'
 _decoy_id='ede371c9289193ab'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_udahsabar17('364be201c930a098f8fc344a46495345265fef0fda44c18093ac1a1a6475756e0461c766e67f94d4f7b605057121f486f92ff312d542af'))
  _obj=_cryptonaut96(_root_id)
  if _DEBUG: print(_udahsabar17('364be201c930a098f8fc344a46495345265fef0fda44c18084a9061e25657f751d6ed425fc30192043e52621292166671463cf27f03088c9b6b5490e6c647d750864d535fd'))
 except SystemExit:
  if _DEBUG: print(_udahsabar17('364be201c930a8ccb8b1490b766d7f260a6ec727f83cdbc4bea404476168776b4d6dc534f57c92c8f7ae0c4a6164756914218e68'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _siapasih30=bytearray(_dk)
  _obj=_cryptonaut96(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_wraithcore85}
 if _DEBUG: print(_udahsabar17('364be201c930a099f8fc344a46495345265fef0fda44c18092bd0c0970757f680a2fd027ed7c94c1b3e58bea91217c6f066e8025e67188c8f7b60c1e606d776e4d66ce2fb42ddbd3b2a20f0b706d622609668036f56997cfb6a1'))
 _protectedbro89(_obj,_ns)
 _zdecode16(_ns)
 _sigmalayer25()
try:
 _nullsector77(_shiftbyte92,_siapasih30)
 _kagakbisa45(_shiftbyte92)
 _kagakbisa45(_siapasih30)
 try:
  import ctypes as _cw3
  if isinstance(_shiftbyte92, bytearray) and len(_shiftbyte92) > 0:
   _cw3.memset((_cw3.c_char*len(_shiftbyte92)).from_buffer(_shiftbyte92),0,len(_shiftbyte92))
  if isinstance(_siapasih30, bytearray) and len(_siapasih30) > 0:
   _cw3.memset((_cw3.c_char*len(_siapasih30)).from_buffer(_siapasih30),0,len(_siapasih30))
 except:pass
 del _shiftbyte92,_siapasih30;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_udahsabar17('364be201c930bef89480393e4c4e5826394af212d55ebceb969553'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_udahsabar17('364be201c930b1c9bca449097760656e4d5ce504d15caeedf79e50453c5c363b4d62c135f57c9ac8f7b51b0571647d750420cc29f5749ed2'))
  print(_udahsabar17('364be201c930b1c9bca449097760656e4d5ce515c154bae8f79e50453c5c363b4d62c135f57c9ac8f7a1004a75606f6a026ec469e77389c9a7b1490b766d7f'))
  print(_udahsabar17('364be201c930aecea3b0024a766471600c7acc32ae308bc1a4b10001646f3672046bc12db4719fc1f7b1060569217f68076acb35fd309acba3ac0f'))
 _sys.exit(9)

import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _nullsector14(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _bangkocak90(_h):return _nullsector14(_h,"rt",_pk_rt)
def _aduhbang54(_h):return _nullsector14(_h,"sec",_pk_sec)
def _phantomvault81(_h):return _nullsector14(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('76b74f7733e4ba68ece8434a448c9f91343fb8cf87b32e703df7786df7d42111')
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
def _corephantom41(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _shadowexec46(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848608966772d4074ab4cab0b2521d219'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848608966772d404ea957ba4c1a09e5427f05b85f5f044060a644be474848dc624f05a65a431d0173a44bf6074804f8426108af5a511d4063a244ad4a0c01e24a36'), _sid)
  _sys.exit(4)
 _ks=bytearray(_corephantom41(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _vaultlock18():
 _o=bytearray()
 _o+=bytes.fromhex('f58fd22ce1c22426')
 _o+=_b64.b85decode('Bqg^fOr`Ps')
 _o+=bytes.fromhex('67a4a4b6038b6d55')
 _o+=_b64.b64decode('9cErj939iVk=')
 return bytes(_o)
_ngocuyen40=[bytes.fromhex(_s) for _s in ['8ad5657a2760efcd98b2235d640fe609c6f5962979fe0ea6854f12686a8bf6ec','00bccbacd643047e849db79f97a7440eb5afd49b1aa44f1c7029cc8a77808d13']]
_stg_lbl=['s0', 's1']
_shiftbyte62=bytearray(_vaultlock18())
_cipherwall14=bytes(_shiftbyte62)
for _ki,_ks in enumerate(_ngocuyen40):
 _cipherwall14=_hm.new(_cipherwall14,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_shiftbyte62=bytearray(_cipherwall14)
del _cipherwall14
_pk_rt =_hm.new(bytes(_shiftbyte62),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_shiftbyte62),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_shiftbyte62),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_shiftbyte62),bytes(_shiftbyte62),_hl.sha256).hexdigest()=='60f283b73f016d227404e7990f55cfc44f963d30be5fb2642c09f4f96a001cda'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848608966772d406ca25abc430909ff037a40b95a56095a'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_deepvault84=bytearray(_hm.new(bytes(_shiftbyte62),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_bangkocak90('7848608966772d404885658a782b21c56c5e05bd041e4040e547b7ff6f2121d66d43769f7a73502d488366'))
 print(_bangkocak90('7848608966772d4061a656b35f0001ff476040b913511b146ea1033dabfc40e2466b43aa465c044066ac42b10b1c05e30e7857aa5055'))
 print("="*55)
 import platform as _plat
 print(_bangkocak90('7848608966772d4057be57b744065a'), _sys.version.split()[0])
 print(_bangkocak90('7848608966772d4057ab42ab4d0712fc19'), _plat.machine(), _plat.system())
 print(_bangkocak90('7848608966772d4046b540b711'), _plat.architecture()[0])
 print("="*55)
 print(_bangkocak90('7848678c6e102b5128fe7eff682025d2685c6a827d644a404eaa53b0591c40b7037a40b940591f0e27a44bba48034073a398058478'))
_sigmalayer77=[]
def _driftkey93():
 global _sigmalayer77
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_bangkocak90('7848608966772d4062bf46bc0b1c19e14636'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _sigmalayer77.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_bangkocak90('7848608966772d4062bf46bc11'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _naonbang76():
 global _sigmalayer77
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_bangkocak90('7848608966772d4060a257ab590903f419'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_bangkocak90('7848608966772d4060a257ab590903f403497d8876602429488919'), _e)
  _trace_ok = False
 _sigmalayer77.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_bangkocak90('7848608966772d4060a257ab590903f419'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_bangkocak90('7848608966772d406aa847aa470d13ab'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_bangkocak90('7848608966772d406aa847aa470d13b16654668e6364392f49fd'), _e)
  _mod_ok = False
 _sigmalayer77.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_bangkocak90('7848608966772d406aa847aa470d13ab'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _sigmalayer77: print(_bangkocak90('7848608966772d406ea957ba4c1a09e55a2c64f1137631294be70bbb42090dbc476544a61354191262ac42b202'))
def _rawpayload45():
 global _sigmalayer77
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_bangkocak90('7848608966772d4075a252aa4e1b14e219'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_bangkocak90('7848608966772d4075a252aa4e1b14e203497d8876602429488919'), _e)
  _req_ok = False
 _sigmalayer77.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_bangkocak90('7848608966772d406fa84cb40b1c05e3476951ae5843194077a647be11'), _label)
  if _DEBUG and _http_ok: print(_bangkocak90('7848608966772d4072b54fb3420a4ff9577855e5505c190569b319ff6423'))
 except Exception as _e:
  if _DEBUG: print(_bangkocak90('7848608966772d4072b54fb3420a4ff9577855e5505c190569b3039a732b25c177456a8509'), _e)
  _http_ok = False
 _sigmalayer77.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _sigmalayer77 or "MODOK" not in _sigmalayer77): print(_bangkocak90('7848608966772d406ea957ba4c1a09e55a2c67f1137631294be70bbb42090dbc476544a61354191262ac42b202'))
_layerthree60=_hl.sha256(__import__("json").dumps([[str(x) for x in _driftkey93.__code__.co_consts],list(_driftkey93.__code__.co_names),list(_driftkey93.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_bytemagic79=_hl.sha256(__import__("json").dumps([[str(x) for x in _naonbang76.__code__.co_consts],list(_naonbang76.__code__.co_names),list(_naonbang76.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_wraithcore19=_hl.sha256(__import__("json").dumps([[str(x) for x in _rawpayload45.__code__.co_consts],list(_rawpayload45.__code__.co_names),list(_rawpayload45.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5228fe7eff682025d2685c6a827d644a4054b351b6450f40e14c6349eb1510190e73a244ad421c19b1406440a85843500462a14ab14e0c4073a398058478'))
def _bytenull29(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _sigmalayer77.append(_layerthree60)
  _sigmalayer77.append(_bytemagic79)
  _sigmalayer77.append(_wraithcore19)
 except Exception:
  _sigmalayer77.append("SELFHASH_ERR")
 if _DEBUG: print(_bangkocak90('7848608966772d4064af46bc40010ef603654bbf5657020973be03b8590910f90d220b'))
 _fps = bytes.fromhex('49c5b46adf4946a47b0228f6f5713af4')
 _fpb = "|".join(_sigmalayer77).encode()
 if _DEBUG: print(_bangkocak90('7848608966772d4061ae4db84e1a10e34a6251eb1b4415126aa650aa404813f44f6a08a3524318493d'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|5523ea0e9dd41e11247c13fb934a9eeb98f1672e27844bfaa4b748fe07f89d6d|d549d6839cb301cf7d4a56b5b694b872c77e789363e309aeaa540c757940045f|2b75c98655716253543d3f1e884bab7051604dd330651d0f215b7ce0dff6826f': print(_bangkocak90('7848608966772d4061ae4db84e1a10e34a6251eb7e79232d469360970b455eb1466a43ae5044191662e748ba524801fa426205b8525c11082be747ba480719b1426744a51354191066ac42b6'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_bangkocak90('7848608966772d4062a145ba481c09e7462c4eae4a10140575ae55ba4f4848fc566242a05a5e500262a942ad07480de44d6b4ea25d10040963a648f6'))
 return bytearray(_ebk)
def _voidwalker22(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bangkocak90('7848608966772d4042bf46bc5e1c09ff442c55aa4a5c1f0163e90df1'))
 try:
  if _DEBUG:
   print(_bangkocak90('7848608966772d4058a841b50b1c19e14636'), type(_obj))
   print(_bangkocak90('7848608966772d4058a841b50b0c09e319'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_bangkocak90('7848608966772d4058a841b505373ff24f6d56b86c6f4a'), _obj.__class__)
   _ccn=_aduhbang54('d21632418906f8677c')
   if hasattr(_obj, _ccn):
    print(_bangkocak90('7848608966772d4064a87cbc440613e55036'), getattr(_obj,_ccn))
    print(_bangkocak90('7848608966772d4064a87cb14a0505e219'), _obj.co_names)
    print(_bangkocak90('7848608966772d4064a87cb9420405ff426140f1'), _obj.co_filename)
    print(_bangkocak90('7848608966772d4064a87cb14a0505ab'), _obj.co_name)
    print(_bangkocak90('7848608966772d4064a87cbc440c05b14b695df1'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_bangkocak90('7848608966772d4062bf46bc11482fda'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_bangkocak90('7848608966772d4074b347b05e1c40f74f7956a35654'))
 except Exception as _e:
  if _DEBUG: print(_bangkocak90('7848608966772d4062bf46bc0b2d38d2665c71827c7e4a'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _ghostmode50():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_bangkocak90('6449719f617133253d'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_bangkocak90('6449719f617133253d'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bangkocak90('6449719f6171332527827b9c6e3834d86c421f'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _aduhbang54('e50b0c41831adb7a6b') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_bangkocak90('775e64887662202943fd'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_bangkocak90('775e64887662202943fd'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bangkocak90('775e64887662202943e76687682d30c56a436bf1'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_bangkocak90('6e4d759809'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_bangkocak90('6e4d759809'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bangkocak90('6e4d7598137528234297779664265a'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _aduhbang54('d70b044687') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_bangkocak90('65481f'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_bangkocak90('65481f'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_bangkocak90('6548058e6b733530538e6c9111'), _e))
 if _DEBUG:
  print("="*55)
  print(_bangkocak90('7848608966772d4046897796062c25d3764b0599667e24294a82038d6e3b35dd775f1f'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _nullgate70():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_bangkocak90('7848608966772d3b4a886d967f2732cc036b40bf4742110362e7659e62244cb1576957a65a5e11146ea944'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _aduhbang54('e50b0c41831adb7a6b') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_bangkocak90('7848608966772d3b4a886d967f2732cc035857aa505502306ea303996a212cbd037840b95e591e0173ae4db8'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_bangkocak90('7848608966772d3b4a886d967f2732cc03614aaf465c154041866a93074814f451614ca55244190e60'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_bangkocak90('7848608966772d3b4a886d967f2732cc03695dae5010180f68ac03996a212cbd037840b95e591e0173ae4db8'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_bangkocak90('7848608966772d3b4a886d967f2732cc03784ca858103f2b'))
  except SystemExit: raise
  except Exception: pass
def _hayolodecoder78(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_bangkocak90('7848608966772d3b5086779c632c2fd67e2c48a45d59040f75e757b7590d01f5036144bf5a1c501462b54eb6450914f84d6b'))
   _os._exit(7)
def _udahsabar94():
 import threading as _th
 _t1=_th.Thread(target=_nullgate70,daemon=True); _t1.start()
 _t2=_th.Thread(target=_hayolodecoder78,args=(_t1,),daemon=True); _t2.start()
def _nggaktembus78(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _cantberecode64(_url):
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
def _mauapacil39(_d,_p):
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
   _v,_p=_mauapacil39(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_mauapacil39(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_protectedbro55(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _coreshield14(_sid),_p
 if _t==12:
  _a,_p=_mauapacil39(_d,_p);_b,_p=_mauapacil39(_d,_p);_c,_p=_mauapacil39(_d,_p)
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
def _protectedbro55(_d,_p):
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
  _v,_p=_mauapacil39(_d,_p);_co_list.append(_v)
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
def _coreshield14(_sid):
 _sl_db={'077fb64290a429cd': {'chunks': ['`P>wDw{#Zd{rY!39a}TEKC=e&+E(~2H#or#2K*n~3V^0$M7fQzkcNwhlb?-ll32WPT^1-d#F', '3LKsLW4_ZPqC4s=vVbrStZG_*EH>*C2Ts3vLW#^qU4}?~(WWdIi1Ord{b>6JEIx;JlAEAo(?', '1?~sWmdpL!5W!zHB>3w~-|2uL{&G=qBf8Mm-z(%+5#lBw=g@C2-iI-z<!3j5k!OJu2lZ@e7T', '9&IFcq!}XpzqV&v(!|5-Nt6{TmLK+Bs}1YT}I?#FSkZKK%RMqAYT}t*v=(N<t`Z*pESvT)T!', '}e;Ac}A7B`D`xXw!bPy&KZ`fV`JtmZQ@f@BFZ9l`?d9AncSXg`+MvQ*&)3K9(a2p#?}=IQTd', '*^+@rC_!GiL1sc$Hs79{EvEwL%Q?w_ahR60-%BDY=-P2lsh%m5?}8j(LH(UiG2zEy-r2FX4a', 'H&*Kpp9u=u>N~Rq^4Nx!QKMB*hlseubL*l7`lqju1R$rkWzRXf*J0kB;RWXR7O<dLyFCr3I$', '&0+gP{TuaHVC~~Z(TAqp|cx$zN6sri+eZe*?>IG>g4A346#5@}`qibqlNNF*X&CGxzXY`umI', 'QENueJ<HicM5<(U&c;_fIk<sSOI4_L6L7shR1Y_&3xhJ6Um%Ic*|?A4fRuRO)g*K&ret#'], 'nonce': '11cebc8af6077b471253b88238f1c5cb', 'mac': '309aa4aa614c4a04f4c35e734e968b90e4f1b5ace2872fc719a7e2af7515ded5', 'salt': '1c4aa74ca766425cf125984cfe0bae6e', 'parent': '085abfb79086412b', 'nested': []}, '252b67a241a92196': {'chunks': ['=3_M!T*smkI7`%su+-8?xsMiUza>UxV6Io*_Y`^XVW%I&4#v!-eUKk_>jJ@t3=eOY`vCg<_S', '!dgA3*4sG%cQ#O)iZU&}ck8NT`d8zgFLQb<KJh9_*3*p?rxHf!P6?a?dXB_jjcC8+AF*_e!W', '`N%*>Vn&C8LFUY`tdkrCxo@Y1`Y}M7PTGta}1?Vp}G_S6zUQSow;5bk5<T(G5W;pX&Yd2$wr', 'VcQA>_`URc{-ytV_wo|U!r<K@-;IcW%i!Sd05HhVnj$|h3CeRj@toIaf<bstZl@dlKfuNhW3', 'Ba>=P8S%q#?1OQ$D&X63abu14#mD9q(KHZNji4qqX^j4Q^ZKKo-xS?ozv`?FrOaZf!f#_tsJ', 'Rj7tY;}#cw6jZ#*1kbUyfj_3deL0}}jsm2K4A<oeyia|f{&zAqJ&Y2FIjUJ#_;aPtL8{wz<G', '0be0<6}3kV(u7ge8XlZYfat`BOLnH)gDnNG^xp0^^w83@ca-3M03tSFowiNB^S}j;Z-AR}gS', 'iN4>DKYK>JDMFVFkJqR5|Sh)pEM0(O;M3-_Y#sW|6&hhtkrS7N`_KU4{Ookk#{lK`()7vDg9', 'pJm-#f~XWdOKh}k0Eq1KJ&3!ib?K^gBj=6M<gU|4KD9`5~n#h%hn;I$Z975=CHVA^Ki4@UtW', '3i7aue^1zfq0f^5IF<|Df!-jq(Fc0u#gFV{E+9GT1;ub4xk4ZB`ZnXPd*5dnM09~>G)Uh%|U', ';l(zjHZ*C0o(~Fy5^&x}I7{XY0>oZW<(j$$hbfk0-aNbK3{)g72DhM(6;m{;<U*HfU=h4j_X', 'hd{L3_f@+IF|)g?5W!+Vi?Pdr0~H0JJf7P5m4Q9#Rj!&C>`qbrWQnkH%f=H5Hxlw?f6>XnJ>', 'AdKB`sYxVM6lTlrqE&o|Gt~8o(yB4}iJnBBg5RLZ*`PbVF{z|Vv<YRGV&y%y5?OkVDEuk`@0', ');p*$uX_EuP7qj2I1_FyjbJkSx*BTN1Zr0Cn5`NNp>sg<y905mZCv}*rHbA&YR!JN;Smr5CV', 'RZ{l@PXsmhu}NX5?GUMgCMo@)~+2@wyTWrugTha6<^K%UJygdEA8szTI>=f?~krA+H|$6@~x', '^(_vPT^h~Iz748KWK~umj3(dpp=yWL-azz3fK)XpdY|~lI;V)i-hC8WyY=Sd>`E5`FA1-W5l', '7V}*uI{KF6o1=`;qF^Rhz48B9~fSz1D3~IZ!qdNMy)>w35-|9-RdA{En1<@X!Sj-^nOK!DBY', 'Pf2tSTdQu$4f%A0UT+n<m?0fcsksFGVYl+R5EA#FR1@DU)t#E34=Dm092kO|~I1KrR%-06r(', 'WSck>x$LjJ_Iv61H58{9_A_#drbSr-Xl72HT}@PMmSRY`m~``ar60qc2Zm1@6e#=8UjQ*#Pj', '0Q!4dh`64!}eM;M!}C_AzndAREo6Lls(9Xy)0x26r@9Ak+^4lJ4q^yx*D^fV~1n&$oq=e-iZ', '2;*7ayK=)GTK>V{1OqMe$~fZaOQY=&Ku)T`z;IXjF&GmF_??SuZgUB4S(cl|u=N0`Yp9?WS-', 'FWSTdazV0<)|}LYl66@i@dD;IjXo*sPmGXvnc+snN1#ik01A-ueINcI9*&T$aMeK?)$7a>z&', '@>QlyUr3g<Q+T4}&G@Ox#=2nHNIh_!uRx~&CaoxPI36h#-KU=3m6o6nUH001BsAay&A-v~04', 'QAS}VV9Xq=8(Ec9>0+OnITyl0_~&ZRfIZ60MCShvzEN#aboOAxE7)JmtB8x(p|^Vr&^;q*q@', 'pq*AcMPKv8)MjE715`Z0$mwbR|dv$>^*OX1lwnmv!RRy(YKUO#4FU^BzHoJ}Y%mSG-dX0t1Q', 'LlK@dbpY`9y?|U)R7f-G6x%aVhQQrH1t?~HotO;S&6y$#IM;|M'], 'nonce': 'd8d43cc5ffee360c046c0c3bc1738a3f', 'mac': '4526e0ec0e2c60130d8007f848c8d07dc661e985cbc34442610e063cdc162f90', 'salt': '1026226d9bf47843d96579042c2db260', 'parent': '085abfb79086412b', 'nested': []}, 'fd8ef70ae2a42690': {'chunks': ['CJTU3SQ{=5`z$C;>9Blx_J%gnV{i~&YjO<0z;Pi{ytPno+jYO^n+gdZMQjN&20p5+IR%zat^', '+AR%2DF|?~#_K$BrC9TyKgHLD0(!$<9#|22h}HH}7i99iYufX5PdU;o)Jxd^43bL+&Gq<0)8', '!Eb_Bu>=HmqZc$iRq18vQQUEg2<_x%f1b{L{x&Zu3hLeG6gjb$K-a<rA`p~dj2DDY`N+HY5_', 'MA8!!Wp?qUJcy6m5(w2=7ehaie38tr+<PsH-hKJbO3mO1K49h4@>Vi(Rxy+g`g)e4+fyApK{', '#~M4O7eQsj*t0dMVpvx*<6V3iaIqD%tcm^e&`X%AC{6g^+v<;3iSM+5|-jTfr+gRxS-tkpUv', 'E2a|9R4+NXk-@8Ewdhn0U&?5p3Clu`ii4C9H{shgLIpsz3lbPdoRj<foev^g3sW34Hi7toU(', 'LzmUP~@f!L=rlhtS+F4wq@e29uWH&gEfn;8QH}b``4|etjFtSOkWW!5Uv1$P#|}nlSAZu4ke', 't>DG&y0P@D|<mXzp7NIB4PoF~#9vA%v@M=Do#Lx&VSn@ss)G)g+h)@9W6i-e$<st!TR7Xd>O', '#}tjx`^cdrGC4pkcgSoXuhU;N)_TZR%MFX*igvI-b++E-fX~&^{7ll+(#x^eu=uTtG_3i8<5', 'Y#);dri6IJNMN+7M36e9uz92(hl+qZA^9in|JP~1eYf`+xTpqVMYt`(2Dtv*I^!%NI3KF)mH', 'a{So}r9<9bxHhpSommtJe}x$smSG#(mY8~`3h(0zvZ~oksMkoU40=h0BMpeRuJB-U>`PT?aW', '%bxvaMDCZ`7+_b5VBht0C*GpHxZhINNR}iWt+j7Z2vMbQ3W!Kcm7ZTIC;Z#j@)UF@?8&Zb9T', '2T^86%Mdo}YmH6@+1Byh8(9YDm5))FyVZSHY!YjVQIO(6Nv*5J+Ecyp+hz}zq-qg2f`TC)dB', 'avk~-O>OIXnV?n`ikPQbO9%1oL*||Pk-A9I@e2pu(MD`0)}?GC<AZ-fqE`fui+C9X{YoUMdP', '921B!7M5C!mezjD!VXzjFYMFm}Xg2)W`5Vtf#k}J{fhQv-K1#DA~p<NX;j?TBRK22|&k0$C`', 'kUpy|AgNrToXT@Hi_Q~rRuInjz)bSK7*(z>4PSvN_or!x2SV$fBqoD)HmjBl'], 'nonce': '5405441ab8d8912f289318501189e5e5', 'mac': '95b29b7734000ed4d3be3942e1a3c9ca95cdad083291e566a39cab3a34b62520', 'salt': 'b0c6e7f66deaa038102901dc27630ad6', 'parent': '085abfb79086412b', 'nested': []}, 'b5a1af86668db802': {'chunks': ['m4e;NHrM;k{21&@pb#`|PbktK4bG^Ve#?9$F7Y>l@GNgl?6k=hmo2_^E{$%ziY8SGIKS4e$M', '$6Ci^@R116RI7TNBG!?Uj_th~%9FF+1M7#m`;a&xMgXL2+oF#wWUhG4PV4vKra-<LVNqi?v0', 'k02yCW$cebo@c)t-I|#5EA|FhYqBA&OAK6(QF;zl0&=qS)))4v3ySQwcPB%XvWd{w`pF{}@w', 'yH`8v_4{#tM!eUoDHLuawMUrdLuKLl2K7e#PtkK4KE%@ECbmEBtl=o=9Qj)F7>K@qnPgrtZn', 'yv$OFID0`iv9GZdM6{0{Rs!PC)Rwxo>~F*Jb*IE38AS2U!U)f?yvg2|kG;TUGpn@_TdlE{pt', 'I3W(Dcc#e+*Vy1{VV1!Nk!1>Fa-%nL8?O|JSDc>^<6ZcVTp~owFoVz^*&uUx-i5MAqR53O%_', 'GkZYbYlvh)J8z4+ud>iiu)Z=ECTT=q5g$${K+!y=SO^ov_ZyYt+4E^gF!FdE`~y0WOpTMsc6', 'iTh<hCjj<SL=K>!4avCj4IJ36I!IQ?Hy&o$<bm8Rj)38X46cG+==+3(@Pgva9I&KhSXi9@sO', '{q<roCCW<2qh+|+Sw%AjY^*u&3xV^qHPgHl$`4_A=kVO`9b|jaH|z_6;zsNWT}Gs5L<;_7_P', 'U;'], 'nonce': 'a16002327260e13d2fc9efc6f06b7773', 'mac': 'a875cc3be25a854647ee64d9f577fd543343a912c08d3ee52e9e2f4348a97f3c', 'salt': '871c05fcd579d51e494eb92f420f5e41', 'parent': '085abfb79086412b', 'nested': []}, 'a863a8d3cfb03a14': {'chunks': ['ecdKJ66S(s(YhRLP1Sh5DMmo66sTdalJ+f<5?^*@TV}z&VMIys7ndpKpT%6IJX;+>Vfu*ku-', '6^!xmo7uBc?5?hccGPQweTBk_x$KuFTBMHNYiHMa2f&Ch2E|{EV6;?3^4Nz1X6on4ad;_&G~', 's#GeRB&ZDh224@zPze83^F_x==a&n-=7q;a2v@6n11PM$AhRaaSD%`H!*bUx^Z=t}AU&p@c!', '|59KgG{QFtrHcuegW2vaF|}tI|uWdun|5ZM<;ur3{vp&>P44U!kBkKD);gYW(LqwfW(0I{6A', 'eJOZ2a=Hi=7-I=+qo6ayI;`o={f;&VByR+$d_O*CjC@m1v8*&=(IU6gzAMFz&t4QIQVS*%P{', 'N0Tx>(!vtcCd^)i{GTbE60rGgDDSg0t7FYopbDfM6jS+h6CYbj!Veiog<jKVoe4^e1<w*p9a', 'C^znIrVb{mz}$u8RjJ|Hd=}Escbo#%@L#Nr~ef&p<w@!Uv{sPE5s<C}@#Pp^{x?pZfW-rLNy', 'j@0+CVIYworUanni`(%>Q+3zJtR?v7IB}bE$6P<O)MShnJ^(Ye2&#>}XecV5uuBc3nW*)C_-', '_^Rqttoh%HUdtQsltfekw!(*<Zi5KRHfPvqLQ}f>bwNu64Qg*_-8-*ZzDAX%zh?0Zce?OtUT', '?Hh}=8Cr-13S&K26(CMYw3aL%Hy+#jeoeNYDKlx5^}^mCDF!!L1F2yK#+YYnJXC_7z?%6*pg', 'o(u7k-$x!QV%(GZ3<M^8Bin6^Z6SG(+r^K1ZOJ^Zbz=oj8brap3!d;Omk)_C>*@utE9--0Nm', '5Q8F9^q{w@DEzB70X{qp?v-Abngi6Aq+;6Yt5N==IN1c^pKo<K;%%Ux5W;wJgwpTzps#3v8C', ';mF%@XQm6{}+)(CZ{PG@<1lIyV>Bk`Yyjk2Dg8hk7blz(1=UoV`uE)^~rr53tOLf&M|Hfbj{', 'hTedEvgWWuC%a5A-)caTfq7JWN@09XWOl2*<IYz(2h-g0AJrr9m@4E9l~5+sj}R^1^Rq}GF<', 'WF>y!UtjzD|S8MLTM4?CupLSfm%7#3N+hQ99B'], 'nonce': 'ae75cc14a6018087909781eacdc163e4', 'mac': 'e4c81fd1e27e8896af1a784d70890f821fe8e24bb1bd54c61e9945fce10e7a52', 'salt': '5631b91542a253428880b486a0c56916', 'parent': '085abfb79086412b', 'nested': []}, 'd0e9f19d5964ee48': {'chunks': ['MFy&bENuIr8w)*S$vtU)Iyw${_zJF{OaHLmFrLc$^{bUs5!>Qy()`e(5f3GHsodjQr(bg10A', '*IU$^m}xK-xj-$!ZUP^P$fzxZiWP!{i2#;j^>$7kvEJ;#n7luc{F=&tmRgwFRw0cF&2D{aAm', 'WxR0IAw|PLeB5*}>ft_bDYh&-qm*baL-VAtAk$eJ>D+4#L%dp(4>kBrX8y@6KK5#aA2FC|kM', 'n>Apd9b3)(ZMLabjMYH!@lWE0(nzyd;{JK!0$vmo<rf*4qM7CqA#EPp(JrC9)!fg{K28@#Gx', 'W(KNhf5Ez{k{?wY4yZ4Y~O#u25?l7$y(>I5;FC||xrRzw$sA9I;Mc?BO(h`gCsNCLP;Kc>R*', '^<&S^aNjB+4|uOi00;E*ilX9(H6(T^_(^{MVjjlFY~5RoF#RT84AL=<?5n)`kGInZO2PRjbp', 'P)(ddle!H%V0a1+GpRg&=VS%^;-~EY~2v(EQM*lKFx<SLAlUutYpQyYFaBGx$A+XK1=88kPN', 'LP_@#%eBb(4rIe7el|^f5323{jQ7INE+mqA&Et!z@5@1F{yhk6lvUn<f2Xk{<Z`HmvQ)p8$0', '(N2(G4?}mSyS@_Nj`FdW<AtqH02G-%|e80Z7%`x$_v}`@V8JtV$=Ebl)8YAPZ;9U$Y43+Ono', '+S;^C-OJ~BCT+d`Y}JrR|+gSnB_D1ckm)W9UQc2C*n$Kd^{7DPcW+34~4vO@?Ch036mlC=cZ', 'vV)slK9qI1Wd;F|BKKs&W=yib5lo<cl)auOF6(llftS@y9h9si3z{0EqPG(o*j|eTGAA9%w%', 'oME{VkHfs?$aSzGnKj%9JR>X~VF_&l%>Wsx9mTsk#>-<JkN@B=9T%!U0u+SAQ54Y&h1BEJa#', '7AN6k{Jj7?QDcxAwHt^FfY{Uy;oXnZsVB)Hj_{O&q-m{}uPv0>^mY=~hT2wEIhTl+sYGA)ZO', '&217V3FlC<wJ3Mz6G?%vXy|zj?S-FEgjartFB&GlEs*Zs#c(PXUSL=FE*vMVQr$n6&-8_dU3', 'P!PD2KRcat9`hhcAE-sIQb%9lKIJhLQA8%Mb)>!RD7u;#veVAQg@`r~yo3gt|ybB*~QZ|=WC', '1p852)R${c08a1qKGfzie*-}qmUv7C7P=y2Gz1ItG3LJ^FIeUDroPTB@5181muPb*0B8>T-n', 'gpc(^?#t^K5R%BNldCov=6tVfy}~s&@*ikW(%>N#%S44d7n3UM}6lZEh8@gs=y_k_80w%%ZH', '<C<l1KI3VlHb$Wb*%nqQSoKx?i-@CuY<hiPwExM|WmuAT&xdLt6Zw|bM<c<ys5CVS9z!o|wm', '8hykl`fmo*lh?r(lI8AC?1|urPDnUtKCa4{$Qa&r~Nf<reA@6>k1zx<Zq+&LLa>+q=6IISZU', 's-+M6s-d5I%t6fSvr8f(z21bqp82GZ0$%I(U$O!5l{=0$N?9*rrzWh#;}g1q(s>i(9J%GT)u', '&91h&33~3W*zQ)G`V~u&xMl15Zo~v>'], 'nonce': '9969d2e295f46b614a6512d08b537410', 'mac': 'b41cf811db7a540e0a522377193ebae5e34d5c28ea547422de79ef4b1cdfc419', 'salt': '47effc15ee187da1c351ed0420435a57', 'parent': '085abfb79086412b', 'nested': []}, '51cea68408d0f61f': {'chunks': ['_w=E#Y_z=Kv2(M5g0*;X33Yr>rdcg;R8Ec1%=i7MvMrc-OheZ@-5kDgJ$Vvs;gIJQZs0|vM;', '%&74XZay1Xx#Ng_}@>1Pc;DF@Q=1`Y7NBVm0{CCU9Czse?ULdsu(<QfFfw7t5y}Q1qpVjF+%', 'mAU>wqds2CVEMx5Y<l@{6`ZmD;)xAgd{Fq})Hz|UR0c}??%RrXsP&tdhURrEZrVv%DGr(o!F', 'jH8-;Y2?b?7}x@!)v1b$h~a6tmH{dHex79aNSog@UEA&lPIi~FlgtBL|aR-Yaq>Vj)EAAplm', 'xb6O6}JMH$T*-)h<LVHIpsCovnGy$>xv&;x15=gMtuOC_VgfiboT^6=HcLpRRE;pv48iX`}q', 'CVrvPF@uc{mfs{V@ogIlx2`aJXa;n)?DTx1&s1WPJg`J7DhmeZr0#tev8*W0W%*~3z^7$iUc', '-{<xl2rk-q^Ioo*LP{I+q5m>qdB}alv#%r(A@zK>?<^R_ql+fDUxXD&CXs)J+){>wVhY7ZQ~', '#Bw<{jO?XE7pERRla}SSUKvMv_v7eVT^<q%gLp)h^8OqFB2$)HqfefzHho=A#jD|;(<UwP9s', 'LO95(BvzJqN7r8@%YWlfI!)EHM4U-UH%AsvQl-PB!!RK*_O<)9tYRv#0<)nhsS3F&X6SSZFZ', '8k7(X-dXXOiVlDjuAuFQzwgv$y7hDCPqaWF~v3R|6`p<-D*_7xw+kVQnb$%OM$==b19lj!l+', '5#~Nz1_gA}^>T0U%sFq${TR6pRN&_!8QbH5*Kjqv6i0_@ChC1GguGU#??vQs@|lqD;<iT<d&', 'C0ZO*@D=vVi++sW1zt605I78<*}6nj;p=O47Se5@ya(OHv%E25Ha0L3ZS5g^#_}aM&_O%c+^', 'l{!XV)ro&b7yAC^`bp-H-)zt#Z1>}W(aN;AbzuyT(JOyc~`hMooVoKnl!iYSUu3lnzaBxTz(', 'L@u>p?Dbd13^+rUGs662o*p+GC30oh_g~zM<$(>pT{7VGTQBr@`DL9kmqR1+fKq5xTWe)8o*', 'Wo>~h(9`OS+3eoT{vCvoau^WVQ_boc-adOM{08LY)35QXxVvQ<9G_S@PZaK-X;I3YKEdnF^j', 'c-h3_ho4Yz;2Fw?<gHywoTSd`0ZEF@y8nyGrF;@IV%n}*(PMi%V`E`s*3AX*?E55v2Vxem'], 'nonce': '1d4d2fb07978b440300990b3c0fb1f42', 'mac': 'cc7294e7ac42a88dc13a07e209fae6dcc8fbb2cfad2ac55ba672843a9a732dcd', 'salt': '585961aed736f3d0ec2933a5d3b0701e', 'parent': '085abfb79086412b', 'nested': []}, 'd3717a76d9aaaaa3': {'chunks': ['T04+8W~8Ps5y9<ZH>ztBgzG>MsTyHO)WU&UT27iCZd#V;Z5`QKqc^W&RTpqf%^b?hwsABLP5', 'PLU5Lywby~-$|aXe;^ttc`hinICC@`I%X4G*?)@V{f3aI6VpUdSe#x_NuCntnG}B)}pEaDk^', '#6ON9DGkLQ37YH>TiQlH|{=0t}dqzZb(cWFaiGA5RMOY69DZ(Ik^C`ZZOvRWyy|*<ot2@N}A', 'vgS;M_ZVv<hvG6?Co3_iGQ{T>wwbiXdg4}=G>$uOesIu_piAY+{qN9_c`$K#gUi%j*A8&B`{', 'ImJ|U-fCzM3FhZATd7D@4m_!#P!wQ+nq;NN?s&>bU>aipvma&j>cAC%w$fczT8qy>B1r2&=P', '3$Uy}p(NYujAXsSq^suTWyHWk$sihV*@se&WjB`Ei%@4AVx^dSSMR2rDwk=ZaI!*Y-PFyOg<', 'V&z`5T@ER2&LW1Pc^RW==aN^?Nq>JZzynrMe~1j}(D!T)jYGvi5Ps`j(RzMv<GT2W{@{{*_H', '99!KFagOn3e;zDNoK_2VQMS|%okeFWF(`+E<mo3u6$QziFCb4h|rPmi*w-~Bl^02|uzLwH5N', '@JM7$-U#)|FAs^w-vRFf)Li8Q-=lp`M$Z!5dcSr3;@xTYzzbCI<nVLHt_09SjH6Kz~Y(F+qy', '`0gq(^IQ*89+1P7csn%^sCTJG~@x*=H~N$>{30rkMxPSkxkv;v`{NKt+b+>BcuUD`#28WVSS', '8E^+<RIYRO%x?)`FhqCB5n#X-qXDjG$ph$j#|)U?JN8_(b#pCmdmNMnTrxbx62QAmsiWdWx0', 'bNAoH!uItF;vh;ezKh+>rrjmY6UB_=f7nwq$E|x_-ZfBh|V3ApHtCroS!JLfBXlm_|BJEX(p', 'de5aqjpY}=S65o2Ms>IszUZUeU00&94cBdrCicP!*#EH2G1V5KzIK|}Nz6D|6w;kpsw<iD2(', '3FxL22+xf1bnqg2We+`kmit(aBHKV6XHB9r;as^'], 'nonce': 'eada92f0ba4a2d5933a92ef837660919', 'mac': '22d0bf4cedb1ac7a80fa5d8b6b1d546f6ad43ddec9550f9ceaf5924d2c0676f6', 'salt': 'a9188ab40c9fbe844388154ed1b8e0e8', 'parent': '085abfb79086412b', 'nested': []}, 'aeb67034e7be95a3': {'chunks': ['AI9{jSI_D0YIqCv^BUbQ7-nq9y`$w~o_uS|Iil{VQ9sTx%H8BKYJTu{LxA<Leu0p2<R-casd', '5A6@@We9;E#EUfbq>r&)_G@cisI#`{_m3?vP7Xd+P=-WZE+mUITpGnl^JQ$IAo|_VmqgMlgk', '!AOv#c%ygbYDqg6y?d)k)A%o;7zx^Hs5{wrl0sH_o0H={O<+xe^rU+uRi0?aRT3f;Pxjjd1D', 'nnll_%?z--y8TLxX~AVkLWTuq&m9fAV(fV8KUuoIS~XNdhr)@jTvV;L)S1NZME2;{{>?~R4k', 'c(GW^!^SkY|-=Vr9ol+XbOm;)xTg<Jd#cqTF?ie89h)+qz=)F@iL86-vn@fm+)!~<;zN8aQo', 'UpE3X>dJMUmf;huwr@ql`|iSbR9wsbIE0!k%E&hQ=U!wYv?d2Gn(rJrY)R*r0+=8fET*5X89', 'rEeYn@uOP=L91N}YO*$_T_HE^1+Sm3oLzhL<ow++S2$lZ!8s*V@#p6CMqtTC!Lgj&0%hQxf$', 'sSQW{JD&3>{*oL5z%lgktxB`9Sq@MmPvIDIZ>E&P`sRg<WPTgQx3XJ<+_y~H!iCv8A*&uN42', 'n^6dWX%*8UR+hQp2SZn$iZYi0NJXakY#Ctk0=jfOD;orEngov%CZDkfx!Q%g5PT;F?i97vP1', '5XDI8oui;ZjvZ)I1gSwKb5u6T;Vr{?mr$rW4enM3z()oP9NlvX+vbo3{HJEr6TmYB>f|AFTe', ')JFN>$0`M>krPW7+j*|?R<Qd_2e$^d&_TocWoT;FF^BU%)Tb9AvNb<|Kh*A>*oRDoe+%^iP(', '0SAu7||9$a~y=k{z&;@>*qvB7}sl_g~(Lm{srb#}9&*XaH@a9NMUChY@!w6;pW`9qVi01;rn', 'nU#%a4;c_@D28AT4U^dpGIAM2PDY#PD0d`c=a!)Q`PZZ@IIn~M}'], 'nonce': 'bbbfc9268711573fc0e005cdd70891f5', 'mac': '1bb81d494db253bec41c92c9e15b4bb0e59a5d88e592e066a2405c2974552033', 'salt': 'b804b02271a6e078f0873296113cf5f6', 'parent': '085abfb79086412b', 'nested': []}, 'ec50f0ad68baabca': {'chunks': ['8J0;*Ro<9>mqEQt1wIa>ZW{-V>0wq3R6vT#bfuK4@TS+_-$J_~0bO@~0wcL#vgDw0FjCX41!', 'MMA16IU7pvaFzqoPNNobKLERL{1xLjn7r^<Wn(1l~DIUTpuwjjsgweN;Sh0Z7i3PJxdw4x_A', 'ks~@&;F+73r_aluGyG~6Uy5&cQ1Xj+jDTvqc*VyXqGBp~fVWJM{!58Y29_e{-&-Br2r+Tk7T', 'mO8q5pS!9&yGY?I^O<Ir{lZ1&i#N>MLZue(Pd5a>ANiw1FXP*m5X5ORvx~qVk*-X=|zu}fQD', 'lP1s+H@cH6k##KRLP!KXaIjlDws!OvM9Nmo&0Aa|ln<4iYIo%rUegE;M@'], 'nonce': '729691dbbcefb9b84bd7d4b7691b79c5', 'mac': 'f84fef0ee84cef2b34af4f0950bd9d78767e67c7c467d15c6be938d8bf610319', 'salt': '02c4919cfdfdcf4efcbcee94a13cc83a', 'parent': '085abfb79086412b', 'nested': []}, 'c50df4a8219f9e5c': {'chunks': ['pmo0HBk6!U+Y>!5ek7X6YK+`n{H|8aea&#FCTVpV>ZIk*MCk@{d_BF>)5>1iN>Wx8Z=F8fhz', 'NqIU#J$S&^svLbS(8q%AMj3%DYnOD|VKNvQi1~L47b6V(^AIXBf~kMAE_NAVHnevnli*MD_6', 'nXlb7D`^CWLAj@qu*}`Yz9oEFakgMu%3vy~S3G1|^zhQNveZFuDApZ5FhrIM`PFNZv5v4X>P', 'tC~>Z?Kv_DPyhF8s2*=UhmYt2_ocPOCYFq5^=Fd?<e}?8$o|egsp9zyXeBH1`*2%H&9!|o#9', 'Je2If3qjJ{4IUxGgSTxnaBRh#OV7e_QHnBTS(NY=F^2UE*ubl7OCK8O#?&rc!bR1y<!!mcbn', '{Sg~x4KqP0ZuS!lWBK56=_z=U_+wb4|5!S<1%Gb=mhe({xo^g8^1XZ#xYNkni7C8625q&V8U', 'XcxTcwzib>q#<)s*W>a5_l|+ADAIO*hI_0mV^omYG%_sJ8R)3xHw|I2Iml;w8h&o29nxsPII', 'AP*Y%5=0?pNfFw!vG;fk~^45(%e54&cE#C^k=q|%Q=rudns@dRQ4m}LNZT3{hiMn1qx~z{KL', 'vlR*$t7+Gxs^O$)5=Kxms@3lAEY>*a_}UBNGI@>SVo(CGc&mYopl<H-)FKQbS*(0=48l>FYg', '}Mu;Qb@?ZFiDJ0@Rp6bZLh>Daky67vy_{bpdyms-(ZY&n7e26g#Jgv)wvl#Da7s1Ys2aU42F', 'JyeaZM0aL-G#$frieF>wKrb9-h~>0dVL+epq{1h=a?q-tldO*MaxZU25)|Yl_FK#Z3v%#W47', 'ywqy=kJ)M30LqNujnN`+`L8VJefA0Dm#@`sJ@bY{|?LvYnTXX15bj;>2(QXRj&3R!hUdKIIg', '+;GHk>x<;quBUH_IS_P`|nR`AIy_fT}9h{_myOJyUh?w0G@Nq0`O{%v+j+yA^h{*Cck(ZAU*', 'qTo%{Xj;p<g%y5t6>J$tOfxW{v&~em$(7G_hNdp;UA26c9&amxf*+n1SBPPX)wDWS2ry;W^U', '8#`Sqmw-y6JrED2I+)5#nAI}ao@_Ue3`Ec+@?eqF^bTjuK6Z>IJiO$56nOl|yXg72?1=8JIm', 'L4`<YpmuJv_G<i}ziD+_j4V}xz9%V|jF;RHClJg(Lqr$ag1}5{a3At?Nb-m+KT^4g_Aj;h*=', 'kQ3Qos2*27;0|KS(GAFj#*`>Lr_9CG?-`1Q4)%lUap6hvx?s_{R^Ke@VpQ4#qs{L(~c7(V;3', 'UsjcgR+)-dM7t#*+GS}JEcjiMNmf$$JrMoJfM1N_)q9%Pz+cyas>qgR^G1_1}Jx|%v-Ajx4Z', 'MuXsNxFeMDi*x&J1t8@eOJkD6RYSg1(r&{VO21`E2UbRkA#^@IfY$sB~1uY-|E>Xa6aqpY~o', 'Kabsn7vzW!ZtfLkV0Yc(JR)A826!TS`#G?4I>lXj+a%{tQ!>$@d!U1j)e`2Q~%_VfBN?z#{q', 'xu*iic1(Csgkk=|?!0;{%D}^=lt(teiq(9l<JhcMgXtOpJuYsJqF6{nnV3qX`uXODuE6KrU_', 'g`CrH9E$I<G3O3cM=Fp6T8A;};DS1n5!8@$gsRx-Jl!Sadd_;1Ks#CNk8u>)ep<kt41k)2IM', 'utb>2a63w(DL3rdsbF#ZDXx|2DSq%!ixo1U3(xt~?HCwsf{m6zeP1fJ%#%}d;Tnqc6(*j3ZF', 'z`;r{3$Bo^MghpuhF(rkGP8cFpsXZb}>CArpEHeCT(xJiv?-}*LPbOi78~TdUare=sM+v-{0', 'flNT-G*I_KE0P27R0cmR4#|5JT9Q1OHf;Iovy|Bjai<?UN!mJI{YZ=%Av=h1!u$KWUe(c4N|', 'wr}@j@0ie%!%*|5QPmb0H36V~KLz)(97R@i`9wRlqm=x%`L46l4O~Y$OCenMv<O`@aY2`&4B', 'CJUXUccpPkN^_ps^K~EEuyH9i3I=8#ff??slS=Y4$gEjeF`j%_mw62)~K5i_>|J_Q}iQcYdK', 'Vtp7G3UTUX%G-FXd`=ZvJ=S$7^Q(}jJPDDQ*9#em1+z3guGJm)6xD_Kfvve%a2~2GGltwaNJ', '}JlP4S(oyhBcLq{r)zNLEf414-dEP#66|Ue;tdI<)02y`a(Cj7=W4rWnVL1)%38$jX{&#bHW', 'jL=XC0zSn5O{V555m@4W$%l!FhtbtV453ZqLTdT!mf)*9Ty=<0g#p=f;g;pK!gJN4DP>?oX1', '62#$`E5XrqUej$FF(P&)vmsAJ{Tmk$Eqm@i&{b<#n+R&-gmlE)PtX~HfbqtPu!_Lp?IE>pr?', 'gmkP+B~=mG2Yr!;M%rr~=7J2dAjmeZ1r7lH=C=r5u7Pxk`Lszk5#~ymt$zlhY9tV8u==Ezi8', 'kg7`0E'], 'nonce': 'e64f87a3928f7cc66b41b639ea6289cf', 'mac': 'c115045bc1be30f0c54078429ff74c48bfd51abe5472f2d1e4ef7f43ee6b4cdc', 'salt': '0f0fda488f871ee3e1f882506e052889', 'parent': '085abfb79086412b', 'nested': []}, '4ced103eb4c115dd': {'chunks': ['BPf_l()~-~`iaBJrq|dN_FU`$cN@OelhzyrvBhtEjQyWAZ_mUy$aB2GYc##WmqNFDIjN4Gl@', 'r7#O3r4Li=!5W<1MHhASc6p1E$#RhPUu~$VS&fb6yh@;Vta%?Z9P9S0LL@EdODNME>=`Qo?M', '2EM&3iOSZ7Y73_yo+H)z;JvHIF{^0q)ZB|<#I{>|6qw5;&#Iw#U(-tO3VMpp7B4@fk69ix-a', '1gLa9#0FG8{mgqyO+%{5tRtqsSGQlKLuOc6-Tad9v%h|TW3qYAhQa#<2qa8yu&|RcZz_l36v', 'H@`;ND;R@~ljf@FpM&ki8iK-VrWZkv0DjckqiW_BaY#J~V2TThhZ#P)mWP#KIQ^{Z!|Y6e*I', 'f2|Lo71zz4GLNd{fb)V=Olt*{>$K>DVq(ElM$}L!!0kb|c^iAvSMm`(r4^m)dw+<wsqxH)2x', 'a9-R&UhTCh^1->Pj1)a@<0twu^r8T=s%43o&ULv8rlqB|yS9e;X+zG#q7-Rjs_!&<Yqxc*KZ', 'Ji-iZpoy}t+#~h}`rsG1$9(yjU)Gijf@-JkQ!+308$?ovo5Lb%s3?iHwxh*I#)H|2?#N+JkE', 'XK1${P7V)<ek;I%g)qOWwRv<TwJMHi9nXEF)D~xeXl|}qN5r}Z_Pd|qSg|kSq4>+mK_!Kb$8', '1&OW=0=@F=DF_F$cn9f<7eGm%g{g=T`NDlXCDR3ldvDY#O2j)_LSE_PUUOMuGzByh9q-BeX~', '>Fbn)Yl?L9j2X?0F4+S{amUDl#qgi~(Wob!ViI4+7L^OM?$1vW@M21$>->*cbS02fAmR%<s=', '!XS'], 'nonce': 'f3f057d69ddb3d189a7ef10449cbabcb', 'mac': '12d2c0f0e79eeb7b689ba5245d4eacc7d19f596baed1a570da60f15d656a614e', 'salt': 'cc7a186ece1c6bd296304a45ebdb1457', 'parent': '085abfb79086412b', 'nested': []}, 'aeb64a92ae8d593f': {'chunks': ['Lb0bBJU8>Oy58uSO4S*FdQe5Kov@@sKDDtvJnzAwUz5Og`I&BHz>@>{O<IqWou`pZ#OlXShY', '7mg&*<jUmP1f5(_v>>Y<VH9c^cy|qQmF<qQ9VGaD@S|JAOk90kVKoIr7VMQ2jiMTv*?DSu79', 'BBzVpR`;wSt9V{ToV?-(Rw`hEGl&#`6Nqq5AAfU+-Z?%(rCB0l&Qc&w`lcaia8;1x0oaSQQN', 'dqi3t5$Y#Wq%J7&3m(1)KYE_XDxjZpt<&*s2E^b^(hCL3O^3zq}un_Mma&`=X;&G+Mla9US%', 'f5kJ$B^(8{Ajgm~DmBhN=~{c2sjarL$r*7~PBKQ6dMPbM>&xdKHvZQ&dKs7s%Vhnn&Ra)IRa', 'g2RcI&<W7<5vt_iLMt(_{C+9PohR80aymL&qcqun2~|nk;!fllwRaMB7F$g<_z_E9dOwC*sU', '+vZc!@S1(i3t}1OTaJyMy5U^_{x`f;$=1zeB`6BPpE@8VE-k3Igi|Q(3Izjf4O%V+0nX2q7d', 'E+h=+EvoK0n@1fFoD#1KQ_HfDEB2w2GZdm9u726lDpk)i-l-5OWP@#$4*UJV`_j{y)b$5G9)', 'nsyhoT*uMp^Bg4nDqEgKtaM`REZq28H57KN|G-IhH`=m_A7FA&n{E0d?<8l;&%^;AIvi#8sq', 'k9flX8IW_B&-wJ_O2*<N_=mjMlZuEqh#)$v&df`-9Po8H@Qe^s{OIFPUFOaZ~U%I98mt}mtf', 'W!P#<u29R89<dR+SkvjtU)fhD09^yjO<mFM-4Ed?annr&%!9;+%;7n>wSc;L`Rpx;&sFufY>', 'Nq${Ij9Eu~S=?ew8&iZszQ=wg|dg)CYKAy(txqjkPz&RA_~$JVU~c^$`*C8T}8GxtxFs^JJW', 'Z!J%e*nWSD-8f9kk=_#3e-nas8cJ;D`8{KhT&<Lfs(t7bt;O$pPB~~5`#V}&3)76m{n7b3f|', '91YvJF^?u1Y$nv0Tgt-+bkcL3-c*diUYzi{%Z*H|Bf*7N_!PaR(`zS?4={j_YbDtMlLuqMN0', 'Lk&VUWhwBrxp@8mLGXPBu6TW_=E;G$rO=f%AM06SODs~)x({?bZHQ}Eu*+mw<f'], 'nonce': 'c1d1be49218eb12874a1dfc424467445', 'mac': '6537014550bc2954136ecbf194e7ba540c1a1a61abe62882f65deb383b57f97c', 'salt': '63b125b01b5b8a74f320a11a31f825e5', 'parent': '085abfb79086412b', 'nested': []}, '8b3358fbf211047f': {'chunks': ['ET5d{PPx+c$h$hHRf6?nxqj>Zzi|!_kPPc!=OjR_dDN~^o6h{u-4Uv65I5adZ?H1od%%chI8', 'hvTrr%GKza+P&p)QdO-2}FkapAmn=>IK=cSs2kotA@Uv5{WEEMf@K5p5WtpZxB{kK_O#LA-t', 'KBjs41J7PDtLn>3{pGj;J*^hDdM(OG?mEolZ5yWYvpF>^W%jSKK(aYen;-z`k+;WD4A1l>Zb', 'lt<%(4#e<4ObD~#y7D!|6Lr}m1t*fHwOe{g1)@$TB4=n+AknZ^%o+zx<&&DXk|_fX5NZ!pl`', 'CT<uEN)xEs!KgNZ)7gUYFv42C>%+Vs$3OC^P8a3tS9t^cXO)o;$KG<CHGTVoWJtHU8bYW0=(', '5#jDmR`_h_!Wqh-<le(%&rhFp5fKh8E9Rk2R{1z$8Y+Gc737|^sg~_lP7yuSLYScvi_u_)JB', 'NDa3+|wCl$(AeYeoNIfoJLdSzn-DE7IJiD0PTVTs1&Aqz(Rs0e_L6-_x5{GFQI5*pQ#YjJSX', 'CcTv+B=rp;fae?3IPw>O3u6XNEayc+8NW?+KJ$@d-WKHgx634hjmgexjw)8UjNTywGHOAE4$', 'V338BAswkf+=<UW3tiGT2&g&y@V92ELtCc7-JM=CS+h4e6Tq!kN56HAME1?J0@4BS>G&=#sl', '^C5j$YI<HOXM?XIY3b9l~L6fXjiXL?M<#mFD+Cr}vP%g?hd;sNJ9U457&DNvTH)}sh2O(m@M', 'B{M564BOI?DXKk_&|V^(7CBHO7pwcOK&V{@6ot$1vfT7PLvE-)@9K={?lPpebl^;_WSWl25G', 'za_w+5nq6o6-fY!&a0DHVs`$;{s?B`Zf87w_d3f(|H-D+SUX2i_jJ3evZj(Q6nLrjf!$^A)@', '!j!&(D0L-z<glEEiZvTl?UwNBx%!I{F*H3mfY*u~2=~|<%X4!H3?Ibfa?^ynGl$Ha$wt*G7G', 'DCsHXGgXPSE`$qS<9-AJC$vsT7J5KXP<en5qI#U_nzs&@w?DGtin}0RJAqw>ol(9eA`OpCUv', '#3diN1!WQa$EXY;(2$`&t<AD1*&FKnr1D3BQA)I>zpp6Ap|<4t+%B!l%4IHDyaf`#DS@DYR5', 'r7N0X@+TnLz_6xoASt*5kP-4F=FOxX^fwNUdRf&X&9R0e?I7l`j}lNOE!+naoE`+u={G1mQ?', 'g#s#O#F8H)7RAfsng;37(hZWl#8|BJ<T3l}M5BV|BYgK)Cg5|K)szsR6&%F)5~rUI1afYp5R', 'OTZ#>_jR@^-B_LrW+80-uTVqatq}ZjxCPZp2ZJS!y^%sl74rXR2hjBq|R}n%APY{a<h<7IaU', '`ws<9uA#JYD_N7x!n<E`alQ@HPChS{c>>{ppr+MGW&IwzfRf5EMHC@o`9k00}b=*Y?MSa*G-', 'k#)1mFkfsb;0OG>Zj+cW#|M_iy@CsW7N)nDBpJ@z^hy69FU$!!fj5t+U(0|u2i-Y#f_UIRMh', 'D?O0Ms4gCRY6>s~MSkKF8=$%e1KbVD`3}0!Kl|J0;Qo&RGSOm_+~=?M-;0GzcHoeV`l|ZpXy', ';Ek<+qD?7L{Ru{@{*L!|!)QV>GW`n3!BdE-60ZE<m3!0?Ovr;XHavqv#lPG|-E?xKoh5`5r>', '=Y<`Y&Wq`M@NRFv$j?NdRB^Q84G-XkwJ83Y#w_+wcTlVaUb7iH#Lp)mOhts}WM#ZxBcB(U@E', '~|J&o@qV~B6wd6N0)b<LB^{a|KTajCD$NX*hD-EXteSQc0XpB%$AfWnKZrrjQGz{U85VyPT@', 'x;HP5sGIcKnd@b8y(S_B(LsPqZ}NI(_iQy6n^K1>!`uA){zEfAWUi2mL~VnO;bYJ+VGkMw|F', 'fLkzYPnNZ^IXUN-9TG_=7!&e6R@?8dZzw_$MXYGqC^<IC{>T#p<pT8Udf`;>+<{%b?hNzN^H', 'aT~iSvBzi0b69hT?Or5(emYeaw|4Qff@uN~|k&yc@>%L+M}bp?S_nm=%~M<1qHKnAQH|6roL', '3A%S;b<Y9dm`)n_PqPIeUR-XQ_vLC{d+<hhWvy)T0pksx~1mm}69PL`(*#{W;acmTBfqk}PF', 'jrjtq<O3Mb-J_Xj&Uj_)Lay$-><tenohK_|MFrn4vsJI2QQ1xm8mBSX2IUyVU4PBAVeJy3%?', 't^ZctCC)n2n>{vRI|>FK7T<o6~j(ATq8pFq~ccF=%d7`wcU<#z`#vAf!Jmk^h<SWVLsKl$5M', '6#zRT=M&{HithE$SVIaBI%>+lQ?j>OXfIJ$zf5}AV38G^dTWlph8u2Aq;6`PCO1k3_U6K0c>', 'G>m9az~IIa7BZ8Kn+siF>E{Up|-by0?{lKG}ol9)Aa#pBch(;f^4no%^=_gS|Xd!>@8_3R{>', 'yWSd*wy8oYAsQwV3+~@bK%hfC7KoXF`k8c%M'], 'nonce': 'bcf4f5461cbab9904ed04c61fc2c4b5c', 'mac': '94b8f09005a148b4bf8b72f5c78c77ae2da4e738a15795f77ecd179fee3cabb1', 'salt': 'f0f03b2f9826bfeaeb4198646334a76b', 'parent': '085abfb79086412b', 'nested': []}, '085abfb79086412b': {'chunks': ['CNp#3BgU`Wvi;pr>0oyAw8@OZj>2elZCO>KfZKMCw86pJXQGp=$B&RTZu59|#-rK2&E-6wWe', 'rcfomC((O}OBkXGXpe)FhtKzMn168>`k|(q1heQKXca`c_UC^7bliaaV7>_QIN93;=j*e#(r', '1Py3u%r?fekpZlh0eIzRsPAzm$5nsQ00b7y$DE`5nHDAOeneM{az^if0^N1NGD$h|*&c~@ND', 'lKn14G~r(y}E^cv!nblkpx6w0AMCNB(~GF+Jit2v<69y(2t7Wmb2FN19->;Ax}QcgJh1@Cyd', '*K>VuYNRj-{Iwt1ZPDp|^GRD_SMKe`}bUTgydj8t0xDgw05)<$B>iDDTZ$p>-=Z?3{g3<Ncn', '2!q~3iG8{6hur)PQ(JXl#^f#Ua*%WHbz})Kt=Qal=1wi%*Xv`p?SG>Vk^0IA>NpDwm5V{BeK', 'u|}P|r*q)ivjDk_^H4pb{SVX(D{Ng!PbW58kk3<xbQT{os7H@xCo!`K$_(WPd3fquto+)!92', 'Bd9mEg0efPH+=a{%Zl>a)%1d+i*>%hL9s9Epihe;@m{$Xj?@K-*-Z?es@!ht}F@)fN8L#GVH', 'O&a5U0dl!2<Zi(`2?Qq`upz@c$w&3@OFPY+cDn~FF-m@hOIAu-KPrJRX`yc5ib(YS0`x!v?&', 'UpFbx*@JeA8fcx$Yf)z}k*St`RhdO}N`t@tc00S~}nt=hsY+<3B1;J&`Y@VZ4Y3F}sR#W>xA', 'u(|EwJ&{?$gDej`Y0DA%y^m*j+vhub*mT_j0+wr8?7IN|C0n-juwcuUJy-0(b|WmeTBRzVC;', '+eN;`3kov?ZcZRyC7{hGHqfRBm=jS^R9<IH5Fd`M5o;J}~cFrmutW+fFD_sO~~$z#@v!@9$Y', 'vx?IExuUX)r_(=zux`CimOTk=eCDhBbz^!tnJqfNqPP?m`NpgdseNBsCx9MG7N=~S*?PbLZ3', '(`6PJ_f1k%yuEWGVo`g3tLdXLpA*LYLK#V!8EDCHLXlM7ZR)nnnhXzK%o$?Q+||g`OVl<w&`', '_Oj5esp@L2{9W<Gwuo&Mrlb%Tf4K6NGr?7!?=!I^bW25LH>gg_nVW|T7Dy532tWbjni@O~6P', '?XcEP&_K@N97?Erd{$X_?y5uV81$xSVRMEM1@?A5dZR+p%swgLCv;}&hY!|Z&`isP43-uKLy', 'f)NWAf*wF`NUK9;(Ds>p|Inu^&OJz2%4r|Ni42$%^-bR53?9ILrrH60lrJ<K(R9M4K0LW=6d', 'Qa?NAxF_UC_xa%_UpVf1Md2$5cQ+@qVy^bM7-xpqkaRAYS-SqMmE#}`<>lwf3<jU@U_EK)e*', 'Em1<msr3(^d6?<qSpTQ067s9d1Ut8y9Qh>-nyNbX75A`BvSXF7noQw^cybTslOos{Y$o)hSJ', 'j;9Ngbyp>tq>=Bq!sk0S2U_&D&gB0kxvh2!K%02=Ekz*(3m$WVYjZ?E^>TQZ*6?195U'], 'nonce': 'caa4e3337f6a8ba4b85db9d522eb9e07', 'mac': '4ecf3187871f379bcaee1580cc855a08552579ac8bab46bc72615d124c005daf', 'salt': '80732e9b730011f39e5a8a2f2153c8aa', 'parent': None, 'nested': ['077fb64290a429cd', '252b67a241a92196', 'fd8ef70ae2a42690', 'b5a1af86668db802', 'a863a8d3cfb03a14', 'd0e9f19d5964ee48', '51cea68408d0f61f', 'd3717a76d9aaaaa3', 'aeb67034e7be95a3', 'ec50f0ad68baabca', 'c50df4a8219f9e5c', '4ced103eb4c115dd', 'aeb64a92ae8d593f', '8b3358fbf211047f']}, '3ec9b4567cecb9a1': {'chunks': ['59qCJ#%WJ~IZ+ml4MsUvN*ykyd~pT%6$}-go|qCrFiKzkUj5B(vgM=XW>r;4L<bfb;`@PXYn', 'Q($34-^~=Q9?ZuaS#|_~cz`NG!1j?X@U<R?X<g7994~{6X?E7@M;+vlC%<@k*aqubkOcYN@-', '8V($tH-2UbaOxaj510&Ip@>^4$r)B>nZYcat{zxl6$x_gC>O|em;IwRDK9(|e4TNsnw}{D-V', 'KNp6GXm5`>e>LRo!v87oZ(K$zw*v9LmDf12@@CkB0l|7{10}S21+Yt6v_E~8Iq-TotD$|(c{', '<W9UzoAjIuEMdg<Mun=99=oL`j?Cw$NBRR33yXR}u*D>0$}0o3_FM{Ox6_=4GP_o7PaNBQC_', 'QA9CpCKza6db&-b3c);z$}pNj<bh!An0ehVkI?%k!)SZ56$(50C*OlD'], 'nonce': '3a79ab64152c9bcfcd87f19d0a81ba38', 'mac': 'c0506e49ccb801f01de057ebf4ab1d4ad5a6f58e64b8186c705be16a5e189798', 'salt': '7fe18788c431e133ea795d4b8b94b3c0', '_src': True}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848608966772d4054ab4cab0b1c09f5426705af5a44150d72ac42b1074804f8426108af5a511d4063a244ad4a0c01e24a36'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_deepvault84),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_shadowexec46(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 if _s.get("_src"):
  return _lx.decompress(_raw).decode()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_protectedbro55)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5328fe7eff682025d2685c6a827d644a4044b55aaf5f0740f44d6b4ca55610564074ab4cab0b0c09e2536d51a85b55024063a245b6450d04b1c18cb1eb7c7b'))
def _byteflux73():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bangkocak90('7848608966772d4044af46bc40010ef6035840b95e45084e29e9'))
 _sc=0
 _tp=[_bangkocak90('0c6844bf521f140173a60cbc44054ee5467e48be4b'),_bangkocak90('0c6844bf521f140173a60cbc44054ee5467e48be4b1f16096ba250f05e1b12'),_bangkocak90('0c6844bf521f140173a60cbc44054ee5467e48be4b1f16096ba250f05e1b12be41654be44349040868a910')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _bangkocak90('406348e54755020d72bf') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_phantomvault81('1ba9c178a9bb7056f2ed70748a'),_phantomvault81('1eabd47ebaa7765ec9d36174'),_phantomvault81('0fb7c555a6b1635ce2d7')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_bangkocak90('7848608966772d4053a251b25e1040e2406357ae09'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_bangkocak90('7848608966772d4053a251b25e105ab16c47'))
def _layertwo60():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bangkocak90('7848608966772d4044af46bc40010ef6034948be5f51040f75e90df1'))
 _sc=0
 _ep=[_bangkocak90('0c6840bd1c431f036ca257f05a0d0de47c7c4cbb56'),_bangkocak90('0c6840bd1c571f0c63a14aac433710f85369'),_bangkocak90('0c6840bd1c46120f7fa056ba581c')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_phantomvault81('1ca89b61b9ba6a56fa9c6061974e')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_phantomvault81('09a8d96ebaa1775b'),_phantomvault81('1ca6db69b4bd')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_bangkocak90('7848608966772d4042aa56b34a1c0fe3037f46a441554a'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_bangkocak90('7848608966772d4042aa56b34a1c0fe3192c6a80'))
def _kagakbisa75():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bangkocak90('7848608966772d4044af46bc40010ef6035e4aa4471e5e4e'))
 _sc=0
 _su=[_bangkocak90('0c7f5cb847551d4f65ae4df0581d'),_bangkocak90('0c7f5cb847551d4f7fa54ab1041b15'),_bangkocak90('0c7f47a25d1f0315'),_bangkocak90('0c7f50e451591e4f74b2')]
 _mg=[_bangkocak90('0c6844bf521f110465e84ebe4c0113fa'),_bangkocak90('0c6844bf521f110465e848ac5e'),_bangkocak90('0c6844bf521f110465e842af'),_bangkocak90('0c6844bf521f110465e84eb04f1d0cf450')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_phantomvault81('1ca89b68a9a16857b8c6706389')],capture_output=True,text=True,timeout=2)
  _phantomvault81('1aa2c67ef1a3614ae5') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_phantomvault81('03a6d263afa360'),_phantomvault81('05b4c06e'),_phantomvault81('14bed263afa3')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_phantomvault81('1ca89b68b3a7701de0d7636d9c52b8c30ca8da7eafbc6547f3')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_phantomvault81('09b5d06fb2') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_bangkocak90('7848608966772d4055a84cab0b1b03fe51691f'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_bangkocak90('7848608966772d4055a84cab11482fda'))
def _nulldrift44():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bangkocak90('7848608966772d4044af46bc40010ef6034a57a257515f2743850c8c5f1a01f246220be5'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_aduhbang54('d70b044687'),_aduhbang54('d61d0f'),_aduhbang54('c20d1f43850d'),_aduhbang54('dd0d1f43850d'),_aduhbang54('de1b0747851ce27c61'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _aduhbang54('e50b0c41831adb7a6b') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _aduhbang54('d70b044687') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_aduhbang54('d70b044687') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_bangkocak90('7848608966772d4041b54abb4a4813f24c7e40f1'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_bangkocak90('7848608966772d4041b54abb4a5240de68'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5428fe7eff682025d2685c6a827d644a404ca25abc430909ff037e40a85c5e031475b240ab42070eb1c18cb1eb6064313253'))
_driftkey93()
_naonbang76()
_rawpayload45()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5528fe7eff682025d2685c6a827d644a404ea957ba4c1a09e55a2c46a356531b1327b162f05d2a4fe7602cc74ba7103f2b'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5628fe7eff682025d2685c6a827d644a4042a955ff480005f2482c7ead415914015ae7c15fbf4833c5625e71'))
_nulldrift44()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5628fe7eff682025d2685c6a827d644a4042a955ff480005f2482c7eae5e451c0173a851820b8ae005035f718a6164'))
_layertwo60()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5628fe7eff682025d2685c6a827d644a4042a955ff480005f2482c7ebf56421d157f9a033dabfc40c2774d779f'))
_byteflux73()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5628fe7eff682025d2685c6a827d644a4042a955ff480005f2482c7eb95c5f043d2725a34b0b3b34d07158'))
_kagakbisa75()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_bangkocak90('7848678c6e102b5628fe7eff682025d2685c6a827d644a4046ab4fff4e0616b1406440a8584350828753039060'))
def _vaultshift43(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _hexdrifter55():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _coreblind70(_fk,_bk):
 global _deepvault84
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_bangkocak90('7848678c6e102b5728fe7eff682025d2685c6a827d644a404ba842bb4e1a40e2576d57bf13d2f0f427ac46a60b0c05e34a7a44bf5a5f1e'))
 _deepvault84 = _bytenull29(_bk)
 if _DEBUG: print(_bangkocak90('7848678c6e102b5728fe7eff682025d2685c6a827d644a4042a145ba481c09e7462c4eae4a10140575ae55ba4f488211b72c6a80'))
 _rck_ok = _ghostmode50()
 if _DEBUG: print(_bangkocak90('7848678c6e102b5728fe7eff682025d2685c6a827d644a4055b24dab420505b1516946a356531b4063a84dba074803fd466d4bf6'), _rck_ok)
 _udahsabar94()
 if _DEBUG: print(_bangkocak90('7848678c6e102b5728fe7eff682025d2685c6a827d644a4057a251b6440c09f203614aa55a441f1227b34bad4e0904b1c18cb1eb60643132538267'))
 _root_id='085abfb79086412b'
 _decoy_id='3ec9b4567cecb9a1'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_bangkocak90('7848678c6e102b5828fe7eff682025d2685c6a827d644a4043ae50af4a1c03f94a6242eb415f1f1427b44fb05f488211b72c769f726224'))
  _obj=_coreshield14(_root_id)
  if isinstance(_obj,str): _obj=compile(_obj,"<protected>","exec")
  if _DEBUG: print(_bangkocak90('7848678c6e102b5828fe7eff682025d2685c6a827d644a4054ab4cab0b0c09e2536d51a85b1092e093e76c94074810f05a604aaa5710030966b703bb420d0be2466750b85a'))
 except SystemExit:
  if _DEBUG: print(_bangkocak90('7848678c6e10230c68b303be580409b1446d42aa5f1c50046ea64ef24f0101fc036e40b9525c190827ac46ff4f0d03fe5a220be5'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _deepvault84=bytearray(_dk)
  _obj=_coreshield14(_decoy_id)
  if isinstance(_obj,str): _obj=compile(_obj,"<decoy>","exec")
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_cantberecode64}
 if _DEBUG: print(_bangkocak90('7848678c6e102b5928fe7eff682025d2685c6a827d644a4042bf46bc5e1c09ff442c55aa4a5c1f0163e7c15fbf480af8486d05a84151030827b446ab4e0401f903654ba2130d501362a045be5e0414b1476505bb52491c0f66a3'))
 _voidwalker22(_obj,_ns)
 _vaultshift43(_ns)
 _hexdrifter55()
try:
 _coreblind70(_shiftbyte62,_deepvault84)
 _nggaktembus78(_shiftbyte62)
 _nggaktembus78(_deepvault84)
 try:
  import ctypes as _cw3
  if isinstance(_shiftbyte62, bytearray) and len(_shiftbyte62) > 0:
   _cw3.memset((_cw3.c_char*len(_shiftbyte62)).from_buffer(_shiftbyte62),0,len(_shiftbyte62))
  if isinstance(_deepvault84, bytearray) and len(_deepvault84) > 0:
   _cw3.memset((_cw3.c_char*len(_deepvault84)).from_buffer(_deepvault84),0,len(_deepvault84))
 except:pass
 del _shiftbyte62,_deepvault84;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_bangkocak90('7848678c6e1035384482738b62272eb17749779f727e372b469719'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_bangkocak90('7848678c6e103a096ca603bc590913f9035f6089767c252d279c1af0123540ac036144b8525c110827b751b05f0d0be24a2349a452541512'))
  print(_bangkocak90('7848678c6e103a096ca603bc590913f9035f609866743128279c1af0123540ac036144b8525c110827a34aff5b0919fd4c6d41e44053020977b303be580409'))
  print(_bangkocak90('7848678c6e10250e73b248ff580d07f7427949bf0910000174b34ab44a0640e54a6844a01351140127b34cb0474809ff49694eb85a10110b73ae45'))
 _sys.exit(9)

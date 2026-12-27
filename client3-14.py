import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _layerone92(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _vaultlock80(_h):return _layerone92(_h,"rt",_pk_rt)
def _byteflux44(_h):return _layerone92(_h,"sec",_pk_sec)
def _nggaktembus52(_h):return _layerone92(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('b041a7e9a4cd83dc4f17c8b3e2e84f09fdbe42c5965b69980971631f7f2b3e75')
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
def _nullgate55(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _corephantom75(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a06be8f5b4994987843e6e768003f6'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a06be8f5b49973859f2f2949a834ad62c55ad1dd9d995d8a8c2b221be90d8d52c544d4c184d84e888363621ba529ad7cc84dd4d384995e8e8c382f5fa033a52b'), _sid)
  _sys.exit(4)
 _ks=bytearray(_nullgate55(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _nulldrift58():
 _o=bytearray()
 _o+=bytes.fromhex('7e38668f817618f8')
 _o+=_b64.b64decode('5o76zTfgl4s=')
 _o+=bytes.fromhex('a87a706b29af2601')
 _o+=_b64.b85decode('hW|F^Jktis')
 return bytes(_o)
_siapasih41=[bytes.fromhex(_s) for _s in ['5491d8159a493520cc70ec46f035e17d12bbcc3373772c26030678698b84f3f1','0db613249e1b3b3ebba933ff26f01bbf21900509160b7783913054614f6f22b3']]
_stg_lbl=['s0', 's1']
_shadowexec90=bytearray(_nulldrift58())
_naonbang80=bytes(_shadowexec90)
for _ki,_ks in enumerate(_siapasih41):
 _naonbang80=_hm.new(_naonbang80,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_shadowexec90=bytearray(_naonbang80)
del _naonbang80
_pk_rt =_hm.new(bytes(_shadowexec90),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_shadowexec90),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_shadowexec90),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_shadowexec90),bytes(_shadowexec90),_hl.sha256).hexdigest()=='af98590d9e772b9deb5f77cd062d6b2d68cc943f348e5d9097f8d971579927b5'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a06be8f5b499518e9229265aa82eec67805bd4d49083'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_deepvault70=bytearray(_hm.new(bytes(_shadowexec90),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_vaultlock80('9755a06be8f5b49975a9ad1f1d7880148343c55f8a9cd999d86b7f6a0a728007825eb67df4f1c9f475afae'))
 print(_vaultlock80('9755a06be8f5b4995c8a9e263a53a02ea87d805b9dd382cd538dcba8ceafe133a9768348c8de9d995b808a246e4fa432e1659748ded7'))
 print("="*55)
 import platform as _plat
 print(_vaultlock80('9755a06be8f5b4996a929f222155fb'), _sys.version.split()[0])
 print(_vaultlock80('9755a06be8f5b4996a878a3e2854b32df6'), _plat.machine(), _plat.system())
 print(_vaultlock80('9755a06be8f5b4997b99882274'), _plat.architecture()[0])
 print("="*55)
 print(_vaultlock80('9755a76ee092b28815d2b66a0d7384038741aa60f3e6d39973869b253c4fe166ec67805bcedb86d71a88832f2d50e1a24c85c566f6'))
_nullweave68=[]
def _mimpikamu25():
 global _nullweave68
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4995f938e296e4fb830a92b'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _nullweave68.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4995f938e2974'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _bytemagic17():
 global _nullweave68
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_vaultlock80('9755a06be8f5b4995d8e9f3e3c5aa225f6'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_vaultlock80('9755a06be8f5b4995d8e9f3e3c5aa225ec54bd6af8e2bdf075a5d1'), _e)
  _trace_ok = False
 _nullweave68.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4995d8e9f3e3c5aa225f6'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_vaultlock80('9755a06be8f5b49957848f3f225eb27a'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_vaultlock80('9755a06be8f5b49957848f3f225eb2608949a66cede6a0f674d1'), _e)
  _mod_ok = False
 _nullweave68.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_vaultlock80('9755a06be8f5b49957848f3f225eb27a'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _nullweave68: print(_vaultlock80('9755a06be8f5b49953859f2f2949a834b531a4139df4a8f076cbc32e275aac6da87884449dd680cb5f808a2767'))
def _udahsabar55():
 global _nullweave68
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_vaultlock80('9755a06be8f5b499488e9a3f2b48b533f6'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_vaultlock80('9755a06be8f5b499488e9a3f2b48b533ec54bd6af8e2bdf075a5d1'), _e)
  _req_ok = False
 _nullweave68.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_vaultlock80('9755a06be8f5b499528484216e4fa432a874914cd6c180994a8a8f2b74'), _label)
  if _DEBUG and _http_ok: print(_vaultlock80('9755a06be8f5b4994f9987262759ee28b8659507dede80dc549fd16a0170'))
 except Exception as _e:
  if _DEBUG: print(_vaultlock80('9755a06be8f5b4994f9987262759ee28b8659507dede80dc549fcb0f167884109858aa6787'), _e)
  _http_ok = False
 _nullweave68.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _nullweave68 or "MODOK" not in _nullweave68): print(_vaultlock80('9755a06be8f5b49953859f2f2949a834b531a7139df4a8f076cbc32e275aac6da87884449dd680cb5f808a2767'))
_mauapacil38=_hl.sha256(__import__("json").dumps([[str(x) for x in _mimpikamu25.__code__.co_consts],list(_mimpikamu25.__code__.co_names),list(_mimpikamu25.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_cipherwall28=_hl.sha256(__import__("json").dumps([[str(x) for x in _bytemagic17.__code__.co_consts],list(_bytemagic17.__code__.co_names),list(_bytemagic17.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_coreshield58=_hl.sha256(__import__("json").dumps([[str(x) for x in _udahsabar55.__code__.co_consts],list(_udahsabar55.__code__.co_names),list(_udahsabar55.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28b15d2b66a0d7384038741aa60f3e6d399699f9923205ce130a37e89099b9280d74e8e8c38274fb860af79804ad6c1c9dd5f8d82242b5fe1a24c85c566f6'))
def _blackmirror64(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _nullweave68.append(_mauapacil38)
  _nullweave68.append(_cipherwall28)
  _nullweave68.append(_coreshield58)
 except Exception:
  _nullweave68.append("SELFHASH_ERR")
 if _DEBUG: print(_vaultlock80('9755a06be8f5b49959838e292552af27ec788b5dd8d59bd04e92cb2d3c5ab128e23fcb'))
 _fps = bytes.fromhex('8e4f9d2be115c6df579ef3e717f3f4ab')
 _fpb = "|".join(_nullweave68).encode()
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4995c82852d2b49b132a57f910995c68ccb578a983f251bb225a077c841dcc1819000'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|8c1f4652f963c0322c247e54c537106bbedb1675edec203eebf3566bb5ab03cd|13c5fefaf44788c0957576a16c7b5a479079ba80c62903085787742b4ef763fd|b8415dc2f61b662dc24d0357b908358e5b3d39e8710afe4372e368daf9e098da': print(_vaultlock80('9755a06be8f5b4995c82852d2b49b132a57f9109f0fbbaf47bbfa8026e16ff60a977834cdec680cf5fcb802f371ba02bad7fc55adcde88d116cb8f2f2d54b860ad7a84479dd680c95b808a23'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4995f8d8d2f2d4fa836a9318e4cc4928ddc48829d2f2a1be92db97f8242d4dcc9db5f858a38621bac35a2768e40d3929dd05e8a8063'))
 return bytearray(_ebk)
def _coreblind34(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4997f938e293b4fa82eab319548c4de86d85ec5c564'))
 try:
  if _DEBUG:
   print(_vaultlock80('9755a06be8f5b499658489206e4fb830a92b'), type(_obj))
   print(_vaultlock80('9755a06be8f5b499658489206e5fa832f6'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_vaultlock80('9755a06be8f5b4996584892060649e23a070965ae2edd3'), _obj.__class__)
   _ccn=_byteflux44('bf46d21c8ac87a4455')
   if hasattr(_obj, _ccn):
    print(_vaultlock80('9755a06be8f5b4995984b4292155b234bf2b'), getattr(_obj,_ccn))
    print(_vaultlock80('9755a06be8f5b4995984b4242f56a433f6'), _obj.co_names)
    print(_vaultlock80('9755a06be8f5b4995984b42c2757a42ead7c8013'), _obj.co_filename)
    print(_vaultlock80('9755a06be8f5b4995984b4242f56a47a'), _obj.co_name)
    print(_vaultlock80('9755a06be8f5b4995984b429215fa460a4749d13'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_vaultlock80('9755a06be8f5b4995f938e29741b8e0b'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_vaultlock80('9755a06be8f5b499499f8f253b4fe126a0649641d8d6'))
 except Exception as _e:
  if _DEBUG: print(_vaultlock80('9755a06be8f5b4995f938e296e7e99038941b160f2fcd3'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _gilabener55():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_vaultlock80('8b54b17deff3aafc00'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_vaultlock80('8b54b17deff3aafc00'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_vaultlock80('8b54b17deff3aafc1aaeb3090b6b9509835fdf'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _byteflux44('885bec1c80d4595942') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_vaultlock80('9843a46af8e0b9f07ed1'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_vaultlock80('9843a46af8e0b9f07ed1'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_vaultlock80('9843a46af8e0b9f07ecbae120d7e9114855eab13'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_vaultlock80('8150b57a87'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_vaultlock80('8150b57a87'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_vaultlock80('8150b57a9df7b1fa7fbbbf030175fb'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _byteflux44('ba5be41b84') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_vaultlock80('8a55df'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_vaultlock80('8a55df'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_vaultlock80('8a55c56ce5f1ace96ea2a40474'), _e))
 if _DEBUG:
  print("="*55)
  print(_vaultlock80('9755a06be8f5b4997ba5bf03637f84029956c57be8fcbdf077aecb180b68940c9842df'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _kagakbisa68():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_vaultlock80('9755a06be8f5b4e277a4a5031a74931dec76805dc9c088da5fcbad0b0777ed60b8749744d4dc88cd53858c'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _byteflux44('885bec1c80d4595942') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_vaultlock80('9755a06be8f5b4e277a4a5031a74931dec459748ded79be9538fcb0c0f728d6cec65805bd0db87d84e82852d'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_vaultlock80('9755a06be8f5b4e277a4a5031a74931dec7c8a4dc8de8c997caaa206621bb525be7c8c47dcc680d75d'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_vaultlock80('9755a06be8f5b4e277a4a5031a74931dec749d4cde9281d65580cb0c0f728d6cec65805bd0db87d84e82852d'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_vaultlock80('9755a06be8f5b4e277a4a5031a74931dec658c4ad692a6f2'))
  except SystemExit: raise
  except Exception: pass
def _nullsector36(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_vaultlock80('9755a06be8f5b4e26daabf09067f8e0791318846d3db9dd648cb9f223c5ea024ec7c845dd49ec9cd5f998623205ab529a276'))
   _os._exit(7)
def _coreshift78():
 import threading as _th
 _t1=_th.Thread(target=_kagakbisa68,daemon=True); _t1.start()
 _t2=_th.Thread(target=_nullsector36,args=(_t1,),daemon=True); _t2.start()
def _vaultshift33(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _layerthree11(_url):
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
def _wraithcore26(_d,_p):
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
   _v,_p=_wraithcore26(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_wraithcore26(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_santuyy45(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _phantomkey31(_sid),_p
 if _t==12:
  _a,_p=_wraithcore26(_d,_p);_b,_p=_wraithcore26(_d,_p);_c,_p=_wraithcore26(_d,_p)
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
  _v,_p=_wraithcore26(_d,_p);_co_list.append(_v)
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
def _phantomkey31(_sid):
 _sl_db={'e4ad5fb789e1dec2': {'chunks': ['9I5txc`|3Ib<ON8Hi#r&a4|=d<}}bQ{HkF%Z-29ycpZzc46VSPjvHk%yqFFbEyIc+Ijx;zNc', '#sxTEf9O?7OKV?-6`%&<%kXSoP5d>Unq{4Rh9jXrG#^qi*GMSKTOM`Ax+<xING|x37766ecB', '`h0+X>g0KZ6QjwdBP*r&hi3{5spt$k(1R!z$ph2kN1xUJf2heuVOzb7M3LBxyq6eGZvlwLYq', 'vsm&b!Hcc0(zVeECxj2rdG-5WHDF?dMGd|OFDFZxPO7pHJ?f-re8K%*TTDBYhC;}!<F!`yYj', '7Cukpa}N25&vZ!+fi#5oRdc1ya_SY@8o7&HXV@i8<~_(&8Xr6vLrfb-TWM^tzeQ|Bozt8pA~', 'p3v))u?b?60cd%e)TlH>>^>LZKw9IphJ8k)5g8(jZs~F~t-M6p^Q7XuDGI%1%;bw?cv_y>Gh', 'ZIF#e(*P0P_$Vxdg>_zV)lxh#b>r0hjqlJ%A`=vaPvCdT~L?BxXH@vys6_TiuaBGu&ULDnf=', 'n%5$RxBtz9VYJ3Q&V3hgqrw-4X>czk`3I@ELlPoz{!$4OB^pT{tuk;lIFK0w)@yoeoOv7?wu', 'VzWnQyCJBNoKL*Q_(8mqUFrDj{9iztnwx)k_4+NL78RGivw%d^GXyeycKgh*yr{Waa&~v'], 'nonce': 'e3b1311610a4fc029dd21beec87a2e70', 'mac': '197ab23b15fc603b9b12e57fc7e1bd40c8c51ec3d08536b14cda9e9fe068a402', 'salt': 'ec9ed688de5ebc2ee4d07ed310f444a9', 'parent': '9f003c2b8f228434', 'nested': []}, '6c39e16d24a1e514': {'chunks': ['98=HGuS-wEX|d$jE49Sm>o=r=@5AFy?}My;uAZSg5gqc9txfZPMStorS<y2O@c9cu+x6x@IP', '`6FVXMmO&QcEPAB2SdWd<+^e0{6?-u<4Kpy(YjFLO+nFRVHoXObzK*!J`p@iQ;q$`fmZkDEC', '!K>#gesbkdsM_2JfYSlZ@T>t^JQoeRpm{X<+`>!pZO%B)-)ONt?d-)|*<qv(`@2+hJl8JYHM', 'yM96o~81(XTrL9tZ{ot@p1DtOhDTA{SU@A^|+ceg?Qk?!_$cD@X`n8tl+NZKO6#6gBK6x;$o', 'mqCi6Es?~Qw8d;a859>~t<ij23i^5$}2FX$iclwf~zn{A*QA8PAXdniQmFievJkNaOc+8C!o', 'XvFeUYcgs5D<VRm0qDoTy#SU1DBbDBr4dOQe3Gm>sNZgYm@9JvmsqG=!pmIdb+UWC5s<mtg5', 'iTfzhj3%%BK6iM&y+}B<v0p9Q=RJ8V*HAx-2F*G5cq~@3ZoZbKMK7DCV_*dHKmJI0ZJ;Uf{J', 'M;o`W;6;geeQVRSH%#@qoz|Hl!4SI-2USaqfSG>7d+w+VhqPe$hhLi#cy~9<-CQNG{GGf7p+', '@$opJ4mKo2oJK{Y@LnBVFH+_pe8HfVrR!-#v~GSlD2S3GWKKJYtBIz*7DfAV4$>i_V(_$aqc', 'hcHcd<5v_;rIFU7WAr^X{yU9g2&81GQTmsc(|$OS}5sSyzrpuh9fZ3#eoI7e+84sw}Gy-qPs', '$1eqV|5w|L!`v(R;3bpPn5PfO%2srao`QLAT6ugCxXZB*Ci+cW*^kuVT_J&Pgd-sV<`Ar*2W', 'AzVvhA;Fdzko+*Xqj=2ss9iEHB<~+PO}^&q>qLoW{!5;&c{;3dkzjn(4(005~>)4A0(hjQY3', '6MQ0QET}Jk?qtEjx^nT&{kC0#HB$7T1&CpE$*m>+EU2pY<-35vbJArr8uLCl#t3dC*z<Iioz', 'Gb8{<fL|$M0nKgRXSdIjN$U`WUuYQlA}<d#=IdZsqCd=$eXqz@6(^FC;Zkova3d*+0x)q47g', 'xA6Y)s8iWv0q>!Lp{H@ONN3x0l`S(u8jc&PwMh7$dOr^q1i<b9-=?~xHuGH^%zgF7@6<r4Sc', '_`_gU2&OnEZ<iWxyW+}^T%ztJ>GtdrQR%$%j}BQfW1+o38vwMS0GEWXdRE9Xt*hr(X)pLLLN', 'UHZb5xqxx$N<^F1L)gYrw;Q0S#IOt11`sI_roHtc?2^?~gH7NTEK)qMqacg5Ac&r?=@Vzh9p', 'w4J3AYabxJw<Vt1bV)a=-BM5TF=!XsQ93=mhD~hk0qmc7Z7q0&n4DpdvF{*yHz3x@~nsk=l0', 'K*6c>s9U3G&y(sy2?SP)wO6+=dMb+d(dH@U6f)OMW7XjZs$2@FMV)8i<;myR|E3iCTp1|0Pf', 'fGlc@bzzuk$PQo9E>9@DqFd^qDnV0Bp8+7u}{l$8!&bL24elD-kG3QPEnIgV-(QYnKW?2FLh', '@>@*=Kx8}T9kzy)srPhV4)bT${>6KLOCq8XWd6=JW^tqcAOvEn;avVZrZyZJPjc@q5VgAS9k', 'u9C`AB~ON|x*4dralom$AI}x@g^O;xZw|@9h2x+^?rUQ~46|^67S1^d`RsRJ(LtXH^r4<4u|', '5=ape5UiCZ1!H-w9MuWwNSJH7?_FdA(_XBt?J)Rt}Py$H*j>!6W{})rot7MaG@Sbn(M4i*B7', '%r;NjG#>twsaG#fFU$xWSZ2ASmWllPxr8Fs(u=v^w)c!O)rIkS6Q-92~FmQgg=5mL0SAHrAt', 'nQ!(5*l*9(cQQWB)VU{$AiAV1IG;gKv`QuQoPVl)@p0p;Y<@fiKqMMwDT958qqRLrz6xWNe^', '{8auu>QZHUqNM{78ds1i+htnylHWvVcgE9r2}!ozg4Lzj2mIdSl*5_y`*Ck|rJvFE=r}QUpq', '|fYO}<Q^vDoXuG6*`vok?ND)7(`cv%MJfB$-w-VPLVXA!OZ=fKvYmYMm~-e;y!Ili6R*;QGl', 'AA3GFfQZ!d~EpIZ&jVLIjE)$RFq~2}Nq-juxLnD<zT3z6kJl>8#zVhFqPkZQ-%18s*emwLF`', 'e#r?BdYmou>|vAuI_+fTH3=5lVFne{H8KlmfZU9zQgG0z3?h0-SWj3+#I3!rdge+%g!7Wk5@', '?2#7+<s0qm$rjG@86r;sWlu6jm==wWzf2;VmW8OOVSxw0U~$*+~5e3l<vvbB#PXgp0fLZB)E', '%Ll=ktR536Oy}pq'], 'nonce': 'a033458a698cd4b8bd7795ea999714b2', 'mac': '9a8946dbd6ca93f0bb93379f9143e68177dbcd169ca107e36106c2a54550a3ba', 'salt': 'ba299b9fba3e7ebcb8909ac5c4d2ea81', 'parent': '9f003c2b8f228434', 'nested': []}, '6180f8eb63bedf8a': {'chunks': [')5er{BGAj}gKsz@`|-QF)1}DQ%MUe}Xbw@jG$A-Ok;0Ji2d%{(JR;n9k8IJ|!>JYr(5*y0WE', 'JuIs7{M;6r3JEC2p~F-G9|_Y;zn`x4pY64g>L({-Kfn1L6dq!|sZ0$DU`j8R)arvQXC#WXpV', '#?{__`puXc=3orV9xf+hRk_&+Bi>|pK2ABOt--xjNcDw!#laJHDLvtz9)>bvUGZN60F_jsVl', 'E}-P^o`M&cyG)}QOEEMIkk%CBC2{EVx<%6sE3m+mRf0H#@zG`b*CQ9;b{aaXW6Dq3_i#}HQs', 'zQ4*|e^i_9pVf+SW{)C_y-s5OUY^Oj?4u^lu|G1yMxw0<Vw7n}<*GMBLpBxTR?6Xor8*cMm6', 'VFV`6<CDe1&4=o_E0#iyuZ-ad#_qe3tnIqt6z?5iik2%RerOj8Wgs)6KvCGwQk&QQAL*QSX4', 'fQ>UUqX$wbSRC*qJ^?=@qi)%upWo2z#&5PUJ4CbBjy9l38%9uC1M>qm+EOOqPcikIhELw#sJ', 'i*n4o(JxQ0Cd?26tT4sxw1xvymyrg}@#C7eG@fE7@`A^fArNArY`;YdO97y0^WegVaWGc!PF', '1lJ6i~)c}QErWKVDep!r_G$>M!H4(;_k;N77pSdEwA(O1`h<WP{0mq4gi}5gwlPxoP~mbVar', 'uEWh3xcwFELqD<ZNPl(Uk$h=bIywl7syjqG4fQNDpc$sk`To-V+P$W#5%r8KM(gqs97n&+bp', '46OcAob&W7vP`vtWx%xlocU?rR3|~;2O6&MnE8TChVZk{D8_U&1?GUn1F6SbxZo5-FM^Bp+O', 'XU;^_ls{w=amW*1)>|uT*baXde+Rse9cLd;U}^w?%^7MsD+cuD0iaQlJBgn2_sK<~tDQ-$4!', '++yArJ=JHFNo@*EG3fn=0eMbO_w}?@$98fGVJ0dD6Uya)<<-%2WJ(}DT@Qq7S!OdbtKe=ZA4', '+PIB`I3Cq5aK{$1Ik^V@52vWA<x^KO4Ln=kc<L$J-*^WxpA}5{cW34=X^TFxSx`(+b1hL)&%', ';@h9Vbjg+YRzZmiB-m+REY#8Xw4DQ<mZzYGXUAFdxn^5kf&J;uI<8sHYW9bK^_y#0J_E@Q+^', 'j6xj2^`HwjI?P%I_K#r&MI?PU7dy(nf93T4ow0%OCt1C9&-U9`y(&tn+2THo<|Jdf=lc{Z@?', '&sa0CPGrz1KWK^*8CCKQW;T7MFxeM^!@|RZAX~ethpv0y%=}Xj%j?5>8;dI86l%qWL2twX)r', 'JIT9{ZX@UGer>PNnsoWIe+g(sUFn4z|ZuF;oW1f&?DLf%_;o?$Je$<cK?=*}@W<S10+5Wt!r', '!Ho-X!x6vqxT>B^<Dd^w)?nks7=5d#fO(vCgYawR>7EFs043+l?Q1zD~<rB{2F9%<q6G1LZC', 'AJsGK*By;&5$1DB!IK@`w3{T>?xHtAJUMm}JIyZGbf@Ecwk{3~?1hTqjuUi?|mLt^GDnT&Td', 'cdpW`s?%TMcBCo?7Z*%0rNV&^o$5=>js)UjCg@VmsNWGqN{93qlBi<Z0uxgNB;oR&`fqQ7m|', 'j*0LhwP4lL^MnPxF%}BMG3EEjIjogg)#7=LJ>O=r!Z6L@Bf^q0{*gh&+HioKYMDn%cu+=kR_', 't+{y_^)+AzU%BhfynfA(uWsm9s7u#_`NPLUfA4bdBjWTt6RYFmRw^6&#0BZYjZLvd-H#DvJf', '|EL`;}?Lom(a^eNT=$;>6#wxE5b$=aFl8XE>h5fn-$Rt>&<itzr&1Y$Ke#vQ(>~by<QV6-)7', '5=IX;4jL9qrg7t}Dh9O`{C$*hyRhB7*<2HifK9$;2i+=TV%89zw}on8C7|3K)ElNk^G13Q86', 'N_0~M`Z?GCZo}lcYfv|E6$d9)%vxq8ieE(*lC{a)7BPM!%NHJ6vbY-`'], 'nonce': 'b51868f53f35a3e7011817c17835683c', 'mac': '2ceeee3ac826775333a42094aa9d3ca0993496cda646eb96dda77ffce266101f', 'salt': 'e045721e349087d451b5b05fcaed9527', 'parent': '9f003c2b8f228434', 'nested': []}, 'f6f713263432339a': {'chunks': ['@xIZN6$)@R_Y(!!N1MUji|>(H1fTlFOX4UNKwUE8SpT#-L+b#dqzKLC>ddEC#Gl}LBD4uX8!', 'Ydhw~%Y2=RoQ(c}mEbhxP%yWTokvKIgi;zUT80K=#8Xlg51%!0Ls-H*kj~0e-wt{N54@eUn2', '`Ch9ZOM}(UAH{pqNKN$(yFP~NhgfiL;Zk;%UrCe_UQ{y<Ycmbrq@@D5y6S(4osrmsw!iIE`E', 'er81sMs*J4SpeTT<Mp2@?*$E&J49bI__nfR-|W?TNVo(7cCEYc>L)SMJtQUUxGcVOt&~=9hu', 'AI$#&$enGTW-y#S!*EQ6@p9nj{KS_6qwJ$r*6@OTc1(Oi^tAkmh%&dC9=W9$_Q#0Du}!%q{P', 'JtRlui33AdcTu*<fd&sm3obM=nildWk5UQ=LRkZH!t)L$1HEYz>^2V5l-U>VZ4IO~b??I$gx', 'lN2K22QVl2J|npp4Rv<OrXKiYtPm3;7B<<jEdCz!50aKHsP6#oxoA_Y{zBOXArlIb0EW%47=', 'la<u^h1V4HOt+bpZxAELS$+1{Dk!}7D$ONJDfgOY~610v?Lw43AIB8L{x}OA#=<k-QWEI>Nt', 'fDJE!PaD_eaxsa3;}zl6dOx8YnINU|Djx&n-@nLN!}MOxRaf!CuI;R@IiwkkAZprDZ*AG5=(', '>wYxx`sJ_$P}a5$9~<3j1b6Rh(R2mB27@Oo<`3dL5eTn%1%mQHPax1MUh@&w57X*KJYy26T$', '9I}<;>ilUQ7I2w;|Hl`JPdSCfa>-_r-&=~Zc9(Cnmfb`d?q<5(3BS<Y*A+M0Xi~w4%3q-gZ(', 'c`!Tx#}7Fz_HRmBwNWD_Dhb8#F20lb-Tyz?X!2LpK(cu-UUMcuZNZs4x79jo9z#$8QwNW)P`', '#jXLT|PpHtlx7?wdaz#A8!B=u^e0K|UzRfp5&&Uv$p_Hfw>z2eztF5#~eX&qzhW(*ODob1vE', 'wXL1@OV~VD|$^b`0!>oY*U$VE10T&i9vB#fJ$94Z6<AWPT3RN5U5S3QJ0%r;C-owbs=YZ(;E', 'uq&u9K*HXKbLczg|q{?dmR5rP$97@3j7c*~#Zt_nmT?87MQn2mzwKq&n?3D#P*<61*scTi-+', '-zdS%a&oFRJQ<z6jpL#@V=m-r+rfyMhd#icT=@p_d=;LuZFp@JmeDMPLT3NT'], 'nonce': '124c48485b15a080bdae90dd8ecb1fb9', 'mac': 'f36b9771e680c79941a7333a5e4a2e3f7cd0620482d04aab6e3d6a6731b24e21', 'salt': '9b773ed083d97438371671ef420b267b', 'parent': '9f003c2b8f228434', 'nested': []}, 'b6940e781da072f3': {'chunks': ['JyE+$?6`6wiR$5~JJ^Yju>&U=fYVu*!V89mO397Mv(6pgEBnc=$rE$uhtjOZhR$13R}O%$*|', 'JlTplZp&&+pQMdQ?<vxa^K_n>jK>anVK|XAimx$cPtlfi4?B%*%#zvo<WLUXcczHY$tt;S55', 'I3nd&!DeT8bL$XC|8+=~hL$Bh1WX__R8klezEO!yQs&nknvR4g33b|6D*s})HTtf$EowMe!i', '}}PEl=>Drn1r5O*^S0e*nRF`ZDnXnY(~E>FWZ}dj!B!5c+`7NUYO6iNiKt`e^etghl5tm)?(', '_dWzrvni~jIJHo^ai!nc#t_dQv1ktlH9Ec#$x4q0ZF%P@H)FP~In0<`FsK0XVEqL^N{#%SN~', 'FEQq{1vkpL$oj|cC7Q#{M5)#dQu|wmp~hA;WRF*aQHKLqPW}_S4#S*glaQ?=7YAF~x*@tKn!', 'DYxv#n8VTo}8|A2EewI3PhQ9|?QB1rkNi8W}Mpir^=s%CjiHp$^<RgmNb&Ms6TglHxm4Zc82', '`w#F<#>m-`Q!~o==WVEUpW*E%NSJgD9-_j%-UNtm%=-h_+EHT2Lm~IFOzZ*fUvw+4A1@Bk5$', 'pqo_HrpYuHH+VK6ZY3}!pefz$MfKS#*oH!YdTE;04Pm=m77lckrXH1iN2MVcc`2N_b0m&dBv', '~Z'], 'nonce': 'c85bcf836ff562e481436be40ccf04dd', 'mac': 'e05c55ebbb6a464b4a29f8d70c8b4a95683be1319f1a9e9bb764f5a811c42912', 'salt': 'b942402a0c9f4e6328bfc51e32e148c6', 'parent': '9f003c2b8f228434', 'nested': []}, '6d491bacfc744c99': {'chunks': ['(D2V<8}~!vV)6$r8jwm%UcE59Ay}BKjfNPLL2>0+86yK57pH~AV2?`WgY?IM6uO!ik#OW~T$', 'fE$fSU*Jh`lnHA2D>C?7dW}GtM}q!8O88)xlohJZc`#((k@d2nFlHXeek<r8!m?dgUGTA6(8', '=>e*JVq>)x_0^_*PhKE*8%&<OzVQPc54h=ieMq9mdd%$r1G|`h1QXbkb{a}6LhxZco=0aLGH', 'FX-f?L2<&cDUL*i{rKNftl}F=YmakBf(#3nZ3$ctg%MU$eWrkY$D06h)-(+dG6u6qXs(#;95', 'M5mz0#lP1?F-^yCv8k=N^^c46H_`d}jb7#d7nhx`z5<D!s9Fxc12FH>{_I%T5hz{t4%bb2E@', 'BRo(V#Amb*k@OB0!~+yabqel^kprW+JNhUjoAOPbXCg@xcKOXcy6he9iN^PM)$m(#T$-9L`f', 'Hc(-Jjcsx7*i&uo4d~%&c<jpxIN!np+<-u(jqk5{4V9d!7aL{;L55cX@1GG{2Vd9yTdXz@;E', 'oJ0<1O?z*p^Y^)WlPLjQ@X;}C{qyU-JSV^lJ5bDdr+Q7<73kuO{gO1(ej`A4dAM4d^AWhw&s', 'jxG6TicuhVr*Wv&@~PaZZH<MW-DbpAUZ6XC0F3Y-VDhmB@(Wg$^EF=X9rS675}6<p#zQQLY7', ';$$ofnb(SX5DEMc^+8SuznjfH#vA9LwpAxPOJIRw(!LiICI3he1i3v>^F!ZWW!P+8d6EIx#t', '4_1e(%jI66{$#~$`(lygcS65J9Am6sJff?St<DPiiGWeZH40yq;HCniGg3~p^Qm|77_}%>ef', 'ymZfRlIllBnF>mS~n{?RdjK!?NPpF^^D_NpjFO1TLE2k5zu8oY6!MjDECzwchw#8UYC|MC=S', '6C&F-bEF3jx%wzzmGLZV><nKm*qkagK;0i7&GwK7n$zN9fw!s$=Wo6BP#vfegegH`<p?6w%E', '!1Ed*wpjg*UY*Qn+v(H;2f))3U(wV>v<qtKo+xjsoe<7$bz!ZM*e3}<#{flc^Po+)4kz>0<j', '%#n5CKc&EHhnyXaSvY9!b%$J(-54^ouZ8h8gp'], 'nonce': '0012217017966e3258ab2c6df817f778', 'mac': 'b5321abc019384a0edd9c4e26b78018625d10421fce79ea0164f21d7c9d053c3', 'salt': 'f1c1f49583a687379e7cad494cdfb95a', 'parent': '9f003c2b8f228434', 'nested': []}, 'fdf52a8bc2862ecf': {'chunks': ['7Y<h3N{Q5cFH7aa5MsWg(!r<v5_mWlz#1!$A9feYLN;otZ3^48EMVFl4foa17Y@2zLQ;{^WJ', 'U}wS@E-<$^DxD*(5MNPZ#6u4$c|pvvi8=5iQe#$R{j{=#XY78iW_@zg6FG#6U5lMqO~KUH;Y', 'cOAXV)+;&)0mIrOlTV$wacHOvycY0>nS(4nX(FqE6a4f_BpJ31GOoQmpi(-7e3r2D4z4;YLx', 'OC!-(??fGoM^@Y2PbP^7`fk42~*){pH~UHAR}=s!<kN=U#sSYq2w@u*$_9}bpaUt;zpyb7<w', 'Jz=ObJ`k0I+9_wyE)ODU$PEL=|=5EQpq=#3oSThz81n((xYjh&A4%UhgsvLRP2I#+#nt35lA', 'G-;(#=c+jzS>Q#h*5Id>_lgL5ph;KXDCgdCK4GlIpIs?ctHHy+veS{H8Ur4$3v#F)%}rhg*Y', 'nHQMTx)$=TG=7C1kE(wl+9YV?BwJEE($E({4c<G2Vu>9f7C;x@5S?cKhT^9FT=H^FAh4$)_r', 't9}IQJ02-^(2#5nPG@bc|uH=?*q1Vk!g!hm_V$0=sF&3cZDGX7~6b+W19c2XdCh7R|UwcR#P', '~xIiuEFo7Jt`3W+J(o>094kUyZ5RA$JDz88+k+!u}N<3LA!w{joX8vFRJYyc~xVVome5VMkn', 'QeXj&oZ!>;y&)5cUOwC(iT>|UGCi8uQH9+D4R)x6vDP4;y1DsnC~a8IOEeHQf<K7oyek)@y&', '=5$6iAS88Z_1a^8JFG7J@(0|*CS3nZx^_@2)(<h1ga{a@s4u?BzZnS%a%6hnXxni|<I8rY>7', '4B|>z8~z%tPmTUhTBTH~A9tK;sf$<$avq4g2p8%xoFVUTmUmYni9kt3UGNxEY;k@x68sXGQ^', 'e?#Q=x7T}{I<hvGcc`h&YcXgI!_kKV-!i;Wbi76N+BqJ$>2$E-Tw*=7<vfh2TZI}>_5-owp_', 'sP3i7Bt);6zf<Z>9?3zJ-v*Uj#jl`GDBf_U-@1Uk!02L5C1WupN`)D_#VyxM!Ck<Dt7Hn$`L', 'C=x3d_5Ude2=Wmigz3Z1D?Ho+Ds<qJIF*RN$6)IRxfxqX<H5Wkz(ZpU7*b%(uktNf$mdZVA8', 'p)23d-GFId+AoZ~7r%^Hxq3A2U%OmrY1gP;Ln77loI;v$3#o8v_HiW$R5UW}tKt|uj*H~!VG', 'gu1SCy=a(V;2+q$DHWWIg*Od7+EY9r!OeL=xKRRM5%Q<-^G>1}tfg))ZJ_nL6E%v5Q!JcUd=', 'F_Y0+CAQAVEn+E_pOeRtvY;-drd%L;fM8oc(;ap2Qz=Gb{9&Mf)_Ki_VIV`PWM<*Qu{eyI@H', 'Vw)at0t%R#nfxn(k3j!wJD>WP_R%OV#X)tn8dY=c+_GXx!}mn)KV$swyc;^c$7MMKN82}nLO', 'K^A$y{f3uC|t+>59z%8u$xur(lxG^zzbu`?0tr%i_r5Zx|yA)7)yhgPkeQdq534W9y=js#bQ', 'zIaoOS7C9*F*(aonyyR9A+cZKm&^`B'], 'nonce': 'f87db99292080c04f28d9c1bb75f9595', 'mac': 'a96eaca7a040527b717e7b35df1aea207e05d44bde0dc895457f19a779a30269', 'salt': '54eac22d0bfadb4e21bdeae29aec254a', 'parent': '9f003c2b8f228434', 'nested': []}, '512c9bb6489d0711': {'chunks': ['!(jJ}4s@-mB+@w1Df8efo(e&#He{ZfRvVO|EQa`_Ssb!U&w&!7Sv?eWimn5d{^*~&t3mgiuO', 'psoPM_Ybzds-+V6{kGRk+-oTe<A>rjS~fVf#txg9K1Wo$X^r?{m}<=qQi>LXTBTsgnAu@he8', 'b0nKxlckXG%;<gTKw_1HUEPc?Ih}0R&?2fr|jB*pnIjiQFJvK>@(i>gAA=3;-xzVJh$^xcx_', '5FFQ_;N@a<V29MIK0>|>OMT0RPzaS<g#ON;-!2D!j41oO1&gr!(Tz<BCw*Zmp(!@7(ZG3a;)', 'yH=MMa&K9^YlLm}*9XI2(+Pvqnw4os5UB?L;A!sz8w)VKI`e>pFZnfv+>Yv=@UTF*xTQz2+d', 'GI*y#;o2KUh&gBv^}OHu&q3W+O6ponHxlI>Df9G#RFHC5>b#8k3p(OvG0A_jU7oOjA99??9_', 'xPy_Q(cTDvWBZ1QRXzbtBEG#F#9w7VK=}p^NgNsmalTy(jAeprt*YP6XC~<(xqN!}97rb<*4', '<uDj$>tInfWw?cN-cGsSMPcYHsSBan+$u?PU+XqZ!x|z*f549QwuSYUsx<1jz_t!{#@7Ro#%', ';<#8y)MO0_gu*#1sS<}#<uj>A!=iWvR5;}-bp;V^FD1L>F6*|JD5@Bz!1Pqr;*IItyPBTP9q', 'N2+7?*C2l)0@b7WlmK7dH6Sb#%rzr7bWI8jz_m=BsVW3D2{JvMM34TC>L%9aM+Ul<$rVh5RX', '-Y`=%hj<nsfp!*O&uiKkat2z%ID^~@+EmnqvJ?0s4gXe9Dl@GpKG4KEb597)-+~q``(QUsQt', 'DY;&C0;_r<})(VR9L0^dLu*FOS*^F%H(a)i;NgNdysBq-ED?K(1++1DJCLmB89$;sPSvi8XE', '+bXsCH+r!+mPl1yRw>3J@H8UkDAJ&cflB@mmfX;-&x}ww^aibcXXJc^3BND1?rWBXsm0$7jH', 'R6A08v_J)8(83fOxFc`uMqL3ZGZ#sb_xM}+hbGTkDnshw$%2wwQ<HM>_HP!_T+fA)H+7T>Bk', 'W6_apGIVGC$gqW)vC8I?uC#*0-m6ALrhy3Du<dkk*07bI8z!$4LRFBvVL1mH>e2I7^7a@U;u', '{HIciK7~2Y)@U8EJb$-+7Lf%Gv#6LN&eET5eOk~-$@VRmEfVGfIfr=YiGtf>C{JWBWd%Q$'], 'nonce': 'f6f73a0a31c20992b1337c132a6481a9', 'mac': '9ce6b5da055d88dbbcdca85f2db8cf60e0f6101190d77073cae5409d63146588', 'salt': 'f5b75a1f0ac0f8576563997f0cddfe8b', 'parent': '9f003c2b8f228434', 'nested': []}, '4ae070e6687eadca': {'chunks': ['PC{iIfv_Rmv6V67pqnCZ=5bIIM(b8knLW*McR>;T((fKat*7=_Z3P}QsNpG3dyszfzYFv7N|', 'X-0&`ZwXGBCbWfRrKc29wn&M=v2f_I=HP5E5T`^Z-^VSlh3p#}Lfj&vA(quMO2hQ~h=pbfF0', 'W&tac#X4J5-TX?8k><|IgdY8L#w&t3Wn$zNTQ;#bK=m}I<;bbivY&TI&-LvK~jGUM~wO(3LM', 'D3(Z{;F3f*KY;_dmb;@`ny6*{yAjCXFx#wSq*U>6{Fq9g5?sC$AlHB$kmy|jq&qmEa|zDaeB', 'L?wjVeE*+OavaJgku-K3s*qupUky!^?v=Fy6Z`@ge4N`6)p7mFaV2@t2}0ieCG^H@qA&~B$4', 'cpukx^J+iMviwZgywB+qIxnOwNWsRrGa2e{@hv6`FeyS5WJ$-4beE5pRbG{xeL>IYN}ThQzk', '1_O!c&*|1Cn3yl^kBToKH0Ye)K~ihHmE$VY~xsZ}pJ1qr;{;JE#AcCDiGqKwvknQ!rcpsA!v', 'X46{NGuW}65TfM<qL)#2f55ITEdaoaLu2&12vO$mPwd%g;!5^1t7&)>7kUMPjMt&%v1`K`Vz', 'b5Ob9LPS>bCa3KP0+tRc(T55H#)~|!}z-a`zVCUZq4wwzKs1FB?hDXMKB5YIMf0a`o=z*x(*', ';4ok_>xU6aHa1Oojg5Oj!sm;0kV6j}M0?vJfsC_!*0i^+CdIU7f0IsTWpif+PyD2&aFT)%`G', 'QHL=OH=lN86fz7TBjPM5mK)n(w=C0K6Jj5Ol%@BbA?`y)OR=t+e5}8Wyt!9~<-<>s4v)oRWT', 'F|I29|*YiDNpQJqkZ^Fl#$y1Pe&`Cd-EOOtd~y1<VFI97>qf>=lEBG`ekL6yEs(pO2*iYUa{', 'FAW*5*dQQ3WIW{~y`wfY&AXC*jmw6Ccw?7xln>Q82WN(;&wGHA<od_UEkPVvXxRoImm{YPjn', 'QCr>@CS2iiydu2s&ltsKW!*~*n=I>?K*YW9MS#?'], 'nonce': '62148f279a0b84e9d604f46047bc7a23', 'mac': '68b990a3725f9966b860132ff4ef81b1e83d3064dfa81728d73b5f621450b406', 'salt': 'f40d39279ae0fb2748497d4f865326e6', 'parent': '9f003c2b8f228434', 'nested': []}, '8f74d48e9888ecf0': {'chunks': ['0GiS=3LyOym^WCNh7Y{O!SyC`xs9+5gIXh@s4v+2Ln*Bnhi=f43#n7kvlR{#9k2jlUW<xBOH', 'UwjLWoqpwpIcUpwL*ViJk#Nvj@Kb72LUQuYilv!&dVd?UBa8dkD_g?L*7K+?n+6)%BI6r^)_', '&Kl--f)E=QjJmt1eIRS)3bs}ZHOL3ur>R4iS4MlyJPTs=G$xY1Zs6`N&=wVw|M4D{djAP*I#', '=Ie}p1GR&=H<@Y%qS$dj%0f>L7;R_#5XynKd8ay;=%6tD~gLsJM^>5$|!$*^Z~V3Urhv=bna', 'Fc$2Ay~ivph$5ulC9D2bVl@oW&$_{>ZxoOlO^Z1bS6gT%)nwiitKyiwQp!gt(Z2$|j+8>#+>', '*J8~ETw(-p`+s_zTZ{iZF$lQ(S8B*~VW?I+WS62~XBH&6gq$=%s*d9p<3-(S@;{J{x6SsI{X', ';|~d6OG(OhZ8sV072ItoxSl`^?s-lml{U*G$@LXKGN!F{A(!8zJtXx#lp^Xeiquz2Jl>ef4N', 'fJ+=3rWpIRc+<E26cVb9tMVc4WVeNr%N6$~kXcCrf+%=BP*AVH6T;e2j7NGN|P69;qm8`(S=', 'YBHA*u7jw6r8Gv>HM&TXH8h4Dbb{3n<H<=X$;sF!0DMih-~fw03Vr>sWnIo;O%3!j0V~~ZJ7', ';ml>qZtjA5mzoWM`mp}q3bsI@EUyzyVT|A4W^6O}*4kzfelcMNW3^Wz9gyE)hii;LE5SdR;o', 'TcwwJ4pI7pLpZLbK5mmK_l<S(93ZD+^DXs!mxn~j-GayUg{ny;WGQAQD+8>7Kdrf0h%L|)>$', 'UYc-MQg5@RdLKMg8z%G4XfSyTGGfyPCbq0TLhO5MCDrZq2C)pD?BLUR9~b<u0z$j%|rF4fhu', '{$E<vO+`W6`#<g{n_s=8b(=j%bP8t|Y_Qw4Lo#{NUyD;>mMxWMW'], 'nonce': '03b7f61c13b5f4c6df633dde0bd7330c', 'mac': '5673d54b3f9e1ca65d9a275437b7cae59a3f43c5408c8747456a1c5726d30719', 'salt': 'f24d0139439744aaddefc9c9c9b9e31e', 'parent': '9f003c2b8f228434', 'nested': []}, '000bde5b0348c39e': {'chunks': ['6((-uVqjl!4^IT4sQGX0V}h#fKingC7gYHi=Q^oJrDCauG@GNynvR&akN(g@3-w~r<*mzwfL', '7_&<IpTI4Oh*VdNs0XK#zkkYSFo%=B2=YZTPRHvkVmu)e#(&d0D<`uwj82xd1unPQVM2A1(&', 'TF}z@v!kM(B=!Sax$t#_`3}@d`TnBi5o1k`7CLRR8PyTddYp1r~R5h9E`<f{}(tqSE&qyk%=', 'Y4h}T17V*uPFo{l>J$wtMBj!t~s0>GSE~z`IVj|>GmRpwCTTZI?C=iww<-~2_p#N5Y`twfm8', '}KqkkcYC3|Gbo;D#{>rGxBVxP#IORlNE6(VBctC{<l^7FAbBc;$VtQq?ys!Wc51#Q%)e4oyM', '+H{qtrnXcKmb&Spp~1R{'], 'nonce': '774c4f164955063f09b353fb6e95a844', 'mac': 'beee879143e1e5529fb0036e3239b4a0e52d076b8a7c9bef6b3defd2eb05bd3b', 'salt': '97268cd638e4562a54f3030599dd5fc5', 'parent': '9f003c2b8f228434', 'nested': []}, '32fd56e9bc632877': {'chunks': ['?uR%(-3a|ALCTwjCd^1ygvu|5lpa*eYPp&tYl-H{F=h7&in!6dBs+r~(uQM`LT&jJF|9TIJD', 'f?1cx`auV#5&ldc7=&<|Y?5mKmt+Hd%5k>CoB7v6`gvRTKzWjizmyBRl%G!DB5Vs8MH`!hsp', 'M=8BI=sJZ~xkLRLhno9Z96S3xmv;L_#cyQ<2KcGBIV$UDkB$kM96QF+W@a^xo3|2}7an?YTk', '4Uvo9?f}}#24gq&}1OVZ+5%~FWkkP0TWlpId3jr09RJ3*c5oofTzF45&?LmSHAP*XhAzbL^H', '~&h>uf`MuY*)-Q3R6M(Hd${`Z>|vS$OXEA{X=2Ue9th9=`YTOxc%Zt7_0goiwcKuT+>=iv+(', 'W~iP3Q04z2ilR$KvIR<k=O%P=*V(3$kws2Nq2z=#v_;zXYh8W3^>Wa;v1)#T?i^;8N}R_Z)&', 'd%tDu0cthzDW&=n)CArGPa*8@!x9d9*hb=E`NBuOKzlIJ>==n}Iaof=Q;Ew!O<fX+-Y0a@j-', 'F9QyYAd02VWu@fY><uUNuIDKUd7x@kX#t`&)QFG#bHZvEyqwTj5BhkAn@TBZ=bHr2cLB;;nB', 'cM+O$pXYZO+EFn9D_<VV78|sF4DL&QoVPwWpoWd(pQLsHO#|JNnDJF)d0vCxq$+9!WWDP{-G', 'j^4cbU=S74~Jo53HIxp4j`$h+3I&mqhP`2<gU7CS<bmCuUXkh~FpD{)V&QdB8HXK(k609q=x', 'v-TrKX%l9IH7?lAdB(o*G(m_EazVyktyMfhk?qNH?PlI9h`H=sHZ5cJti?=}D5{&0YI=ng0x', '~GnF-jWYMmN2yysd&V9qKQvBN<njEYYO<Js9Heu6}&DGYcA>aM~|F0$8sf(^^gnb60M{$C;j', '>X5J6V>Eh?u^Oyt-VhPLYIJbFanQncNj9d%Yt7-5MRC!k{STMIQ_Ou^FNusIVNE9;Mgvg8=*', 'q-)lv+qS7@OVQ@E&2{x-}eYX(u-x8sQ!iirGq?vpO&;NX%R+6+s8#QOW4<S`?}d~38&gYD7n', '{2?fMqU+YW6XayRJ@uocM62ud|;ZJNW4GC!Y-<0Sux04O&IIX$K_dS7$EB_%ERmMLdLr~TMU', '#o<0wM9&x0XkZV2!XEK;!@Yg*i*<iV^Bq<N*@Zyi&qJD*xveT(D47<*lL~?{E-U|N)>?-ESd', '(<Dedkxl{&f)|RH8tC335(!0|_GOrXELW3#Ip+w9b-qzuG?4TmHDKaKl;_3Q3UJ=Hj3p^9=3', 'O^6y&Ls7Gp@xdXRoP<0kiOYg#n>|g`wBd<HkMFlA6XacviA<MsUBnNcY-ZCLQ$m=6g?#+@$K', '_lC1VvB?U1Sby~(7Zzkp}$S%k{wgDNJiO2-+89=Gid7j-83G2@ss-M6kFx2eEQ}>%#61CAV$', 'MA6h&7fLbw9jtzk(QMCFs5cdu8wEKWl1>K(0+acPvk`vfiddWkW`$lP(~D0eQ-2TWUGXjk;i', 'HBV-u63o&wTuuCGDVR`{#+Q=&bt-~+O!)+nJIHwUqmPstj1rTQFRcfm>wB<NVM!t%e9L;DEh', 'n#o_%i?fXrPj(;Gw$>&k&BUig3%?)v%&D#wN3Ca9mhft3465YsqMT*V8j36<AyVBxmej+O?H', 'N`cz5rrJy~=6yQN+?$x7;<sbH#Q3iRfgt`yZ`mPWh2D@FdlrG3wD+;SMGM>ZRnSooM+C|2Is', '+J4K{W<$0OGGMemZ><F;`^|I9>>+0E;sn}(fAFrW%4wsp;7Z`5}?*eW-8ZA3H3Rbh~etEN@k', 'dfjgp=ja>)w>6w(Uq>1$LPFy9auv_AC>PnV-~OcL?UR}49oTYyubS*7S>)0l{pv<lRYp5u5#', 'bzaG`jECYa>^nC2#2?;{P)sBlcA|ElbM(>LBi_(>EGhbmE-J@4SfG4Z$24zAD?PBba17ufx#', '0^cKD@+mQcsT^=VtO_D7wL&y*VynIx>iG<D=fFh>ZvM)P=F#3z`!z-V`pY=iI@0XMp0(6Fa2', '-g^n3TG8-S&O<qWrul~exHlzf(Zw5fst;5VxMg$oC%Ky)#e_+ongvLQ;xDCOhK39g{ke)nVu', 'd>4t5fc@#ev(~2#;uRVSgSMuGDbUTUwu$txYio{lrXEiyH`~IWu%O;&SH;vcBni(!YiPUPk<', 'HB!Qrh@Bur$Cpne%1`BdrX=|xzEXs1A<sRG3Q|Ezvj0OO-H#DO}EB||+Bx090}WuryUjA-(+', 'vLD+CY{oEtApUZF6`~?7EnWn5Hr+7U=ooEUxR8XDQ{|Pq`c>kD!`ghvGx4wb;WRLR&@X?7Nx', '*OP<({Dheei_Q<w@UwOPmlZQodY*udEDWuPD>L3n9eFIKLK)HxugWZ_)Zy;wsDIyw|@(rQy)', 'I4vO?4m6Tk%'], 'nonce': 'e7ca0f88d1d7cf12228d3434784729a6', 'mac': '1f2b1007d3ae9337486542ba5d84f0f9dfc059d4c62419d74282f9956e80f398', 'salt': '9b1f4cb91c05a0f23d05f4329ae43611', 'parent': '9f003c2b8f228434', 'nested': []}, '77382cfc2a8fa2a2': {'chunks': ['C-ipB!t5bC>u(&t>sN%o**L@cS!P!cVMD|4fQ_zeb9`Op?=58h8vX!UrCvE>XLK;j*_{I3ew', '7(ktNNxk#mL!>Pd94e*WxdG?qhJG8Ze801T+EU2`rxn&?+a<21n}nF@k~Yj_I7vzq*bfuO#w', 'kN)Z1vDn=IqR?=kp%jwi<LHM-R$?tJX^R+SH&0JxOu6~a3jqerqZ-?RrOZ+7__6ee<y~p85Q', '8+V}1(XvwA|?_dqpB%+D(iKX=DE+@l-=D(01<5h?XN_~4;W@<T3Q+!B)S2jyO$?cR<<Q33;j', '-6aiUK7qc{zn>}0xvW0N$fK+K;A8ZRji0Sy|ae8dGDN*;jBU|`byEk>uB;W*+PYfUjYW<AyI', '<~mnx=YnW`)3GZ%DhYy}ZYX(LXy&P$`|wv0FwDki!Nyi>+orxf@O1(HuXCdA-#I`T4Cw09CP', 'IuI8EEDRz7y4ppY+bjgik(wCbY-ULG9wA1woLq4B!vSW&dh#ttql;l8)&bUQC1gh&)>ODm=*', '0RKKAfsx%+S1*S>AXIaK+^VMe*-KJ_T==c2<>2#@h`+?|`n2!IVD71=BE}JUxyg;UlB3pA-O', 'bAZ({7<h<&Iu_2nr!yYTGb+PunW@S%@*cF9%9>A0ioi*PLq2<HAovy@hlm|6@7IukN(?!J#6', 'Co-40!uxC708Zc)R~s$_r+YeD&<@MD6izha!@bAH(o;kQ&e4xuIIxbp&GK1GMzFpH4DVBSvG', 'CejLH-<?tVrDW!XWy=))f*A($4Al^9j?4EpXfzOveQ*7}AV}e^c$8`DCsu#ea0y~3U!Br#'], 'nonce': 'ce88058044ad36be6f82745e8af92581', 'mac': '87c6ff0f14f28745d6f1e996aee208054b65ef6168a4610fcf5effc1e44756c9', 'salt': 'bd7289f7e3b265d7d36d6b6b477e3543', 'parent': '9f003c2b8f228434', 'nested': []}, 'bd36b3d81e8af97a': {'chunks': ['?0aq{!n(Fspd5@D)JY~4{9G<$VmR<DCJ~Eqv9j{h=m@Mkl!vFU&WB?-S~!`ptEzbwT`))K#8', '-MsK<Yv`a%3Y7&heYAW<!Tm!3V}2D0=QwrW2~>t<<Ae*79hmE?+i5U9X0b=Ah1!SHd2X1EXv', 'XDqQ|T7}I%Qtfid0^wp=~cjD9!<Q1lt<3dvURs|S@DX61$mJc#SL1L5TDE3$+2^1pM|D;U10', '>VpvuqRQb3P86Wc^<`J7JN;Jw;L2B%OBiK!-#;Ca|=~ox0?Kf!7xx8g{}&ezY@IvzE>MpT?>', ';d<}G)ndSgU<LZY!IL&Z?JU5pa}>l*r2Ax1c1G`ms?DTPwT9WIKt_V#P%g-}esaRN!%_NPy$', 'I8M!fusG6AYw`-SeQ8(Ra_S+>@3{-HTg6?e(t$;v9b7Qr#6E&8N)X|f(@Z1`<U6x*r;mg-`w', 'LRCkUtMjUM5=jzUgqIszu`P>%2^^?$J*jbnvHXx!j+&=iRFn`ZvRLZ~Rd?%9*d*{^V4!8`WM', 'meZwH?7DJeY^_srzvwh@}n2bOQ4B9qj5d70{khklQ8RmL_vQ2^4Xd)`052zr^TLdy4>`C4;%', 'y4nhBMS<EXkUJ2L0?r#oCBLWI%}aNiRflWioOk&4B07*E#Li^KEZ+Wtj7i9P~{Nm&kGN#<oM', 'PJmALV2#Ay2tohZf;iUIZYXFke1dfhMyMs;j$PamO=J}{S3KD{5<#fx?{h=ZQ8+njT&V>T-<', 'qfJk(JLXR|s9nh}{9=*~&o^a|-$&*<OLJd@ZcX_yCUM)V0!Yp4Bx!2Uqfr*_?s<+jo9J{{)%', 'YZOVWUQEjN;YNpBFPW0vz9SlNgLN@gr?4QahYtBv*2AF0JQw5XTGh_u((Hq16hxPng8?f>Fp', 'Vvy$0jJDUD%9QRPv4Rx)r=plpO02aA`J@Xe}2XBkahR;w*ySefCpDW&r3XlIZ=eXDs97W!lb', 'M+LnqM)uQ#-QF}Cq_+OK8E0ricKP8YBR0Jl!{k;jXiXd#3#Kl%h79?E<-&#gW>HK8-(e6-zF', 'y~0K?Y#5w(vAN#cbf*P`O3Nl5XO%w?uHdr?Nv=}=5TkFic-hgVT;cngM`HlR*4'], 'nonce': '8f9b1254928f86179c123027cfae8113', 'mac': 'b7c38eef72ec55ed4ab4333dfb06dd834e658282c35a9321b03f337938286327', 'salt': '03fad131a557c56fb2d04cec9b57f983', 'parent': '9f003c2b8f228434', 'nested': []}, 'b9950caa28d14c10': {'chunks': ['8wYr0{dvYknaKD7cEfAbeR9-Ju*!8{0^)X06bE;LLxrC=N9HbK1VCAO=p~B4AtuCq{<Sz%al', '(<zmPU-5_ooXuN5Xj-BA?q)vh>j0MbsLSZT6lSOy68I9T9=l_=iXf4whDysZ@p@eVS2>zE5V', 'nRqu(QUvL);%%fb+R9-*MT{G7%rEI16g3zsn`}n6iQC6=#tlY;%ujIe3U89gmGy}Y(4O;pc-', '5xDmUo9i1'], 'nonce': '9c42e00b659729a5b78a4f6c37c60480', 'mac': '7dde4eded5b7fc7589e6e6986cd024cd7cdf0af62401be0ae0b552379e23b5fa', 'salt': '1c4a4b59344f91192804bf6f20ae0d9b', 'parent': '9f003c2b8f228434', 'nested': []}, 'f9d3f9ff1d58d663': {'chunks': ['%S(>2VMy)-rrdTa|I0-Y)Ms1$diZGS`bcDs?0FWFsSogg4EGRU?~1G(W{2e>izBUDp1t0m_k', 'sqT#+pdryt|>{<MdURUQ1Fred5Od*u!+>ANMmONO!<FYZQzS$9XYn@X`?Y-yLw$DtPy+Y0SG', 'OP$f?Tp-0K;>ZVJ*u!T&c-S`g2T;dJjM&<_8!vkBY_Cc`GcT#F{`ZxELp+s~9U-OTHQ`7|Kp', '`b!tGp84qiCmsJa<S8d@>GuHgl@@Aq3;uR1Q;uRDNI+i(<k5uh<_1up}pUAT^u9nCef^9Bwl', 'f0_0L#<Rkfis(6XE94To|8iK*v3ZW}+Jr2b6Msk{t|MUS6B1B|87*||FNI66AHycAmnQWx_*', 'zA74Jar<WLh*6xBlW3ZW^p*U`X(ru2!7@%B(h{&!yU`hoN4F4)#fSc?4;wCpe#5%D<PqD%r1', 'nmID{SCuNhMaX)Qp+S7X!i0zn*J$<W75xEwfLn5$BBp>v~zOZwqG1i^d9tN@jCn3G}fCc<KG', 'hQK7julS^q4f|%Eta>GSA+JhupWt){mLolf9D!)*D;srv}{C(~wBa1SEx}QRg-9*IQ7=RKa3', '*|YB>pdH_@t#=uczNdzAwhHBa=0~PBGyu_gItHUZRrBnA1bQA2Zh19c2kTwmadM>H;e47pW(', 'd+c?vOt=I`m=C*m=;q}|Y{>@H)sm;17<U-1zDHo@`ZSN8-l5b+jcNECPs?M;5us};9DRFDIh', 'MwLB8@^8Hih__6t*&8vxSVHYp^5IIlJ5nn=Rxb00^)ASman4RB-`layP!&nKGaj#HWv$eqcx', 'R^E-fs^;PjwjiT62gHrGHJdBED_f0KXFqG1HP}DnIwN3yCC16Jz;n!4+=5fQT@!x2E~t!KRF', 'bPZz)tn$hTc`nbu$yZY`K0%1aTDZt&RiTZH;pyHq|butPu^ZQDKf)@~c?1+#-t^XI)jQWkH<', '_t?5tfJ}!j{l$|x2Pb!wu4@kXtt?Ix;2qLq$8R?_p*6e5Lg^qN|H%%R2lDM`(0A{LiixXu__', 'Zx4C&MoQP2G1>*9}2WlrUkV!lsB?=E1DSJMI%tw=w)Z>8;%XfJ^nF#C%8O8BaQ>?4$;+{3H{', ';zHWFbAnZv(xowDeihOCB?@a^NT>U+#u_4D4kSSWz{cw7B)8&KcpU;1DZ}6SIP*=eZQ*oKMQ', 'qXXRcbm<w^`c*Xqsnrf9vYXb^moEi}}qC`hNeQ_{rY!-G%qU5eQOg6-Qa2GO2b7A`laYkLhE', '0@BsX%zc)$fq<O%p*YUP+Y7h|P$avz|SkH(Qh|UiX5tc=?gMT?JsnU4(aj!5z{6WG!6bH--u', '<wxtAxDm3f^9JOy*J*p18$v5s;cKf38~w&n|-8FHGo}~vLIlqDtUMhXyO1w`26}#XCcDa_y&', 'Fu{}m|UYJX=Fy=$-0Q`gC&)~|ke$zvgzI;q)hauklN2E*7ImZ-XZ!t<d2IL%yjNw1nkk7F2P', '#GlvDF=WPqel){`vBQXAi)}VLlsWMGC@QGF_1Yk70TSpUR`>8T;AnDQX8J|~)%Mfu2hyx_L8', 'm-Di<i#~m4s|g1Nv6Y9N_5hg*48djJ-r<I>UA{4zjrZG39?4qZraItsb2X!pbjfq*C}X1&A(', 'o#iJk2;)9V04Nrm|rP48la&91lP~PP{??!rQX+=ft4DlU=(C?xe!H0qWr4Ag$CS(&FU75JD-', 'k+K6a>6fNNb!2V4K3(<qJ)8e&6mCO&?g(qtkIo^+yL(U{ELtvD>!U?n+TX{DvG0vr;Y+wJ!4', '74hG#w9QI1QZaC<czhOVu0R6-?~{oAsb64Eh1C8D#<IH+^>-zM{%rjpn>y1d@=MdWJorjm{0', 'Hh0uTPEl}>{Dkd7)0*i)Pia>>FOr}hzEkgin%DYuG0KzmAyjFRkR({EUtjs}Kv<1UpJo+(wp', 'li)BzHls;tk4NwIgdZY?YHw9z)oCzH2LJk;N1JF@Q)L(?^O<WuATk5O%`=XhM;U7<`NB@lX2', 'gW+ZhZ{2o4U`=dNu|CXcZ8I?ps36P<KqtgGwyze*EX<LSk%bu+k_S+DD1=+jy)>%^0H_ev9(', 'rmQ)Ox^J4f&4?Re*dqdue8q_?1twvXWXi1Z0?hBKFAEqJB0T-lUw=lN+yU9_eOW<l;(3$;q@', '5rX88B2I-u;7PMhyud+<9~W#WbKf)=;Va5$x32~hVe3>1jOq~JyU;8}dc^^XyCP~2~*AH{d}', '@@H`c6|^EzDjzF_rGN$Xw)cS^9pG$t9U@usuCG>R_-vX~@FA@rXc9Xy-&`NRxwXZHgDeMZzv', '0&DBenB=y!^Ir`7c((;OY>iSeDCO4OV!ig@Je&#CFlyf8>9EVijApkCC<)SFlumJ8$h`D@FJ', '{9=XDmFrOD>jEwHc_snJF2J5dwOe&Y3orPftFM@OfEo6TV+v2(dnwl5nsLmokNwS4VQV^9Cj', 'piaEt%=VN&?HH2`%5{nLGeeJS<Q~LW|8_2D$xDO=SaD0k1L+Msl1LL9z8Lk*dBS>wwyjmG%J', 'jW@w#ao27CtVA~c8h>ucdL43geoAV>*?M_zrjC0ZVz{Rum#c457;DT?JSDUx+QL?cGHSnan!', 'fh+a?aj#I+J1?cR&LXKVbQ%zEU#^HQ02*rBAEM~6BL~?=5k{eX9{J!*s3b1T&DM|nNYA-)Du', 'v5b#U?J};jf1C_LPUxO0m1?_Q$nn8FvXKtfl}30L8xrP24NA`SMIZC{<cBMYo-Gic00e*sWK', 'y+C!@34N0<pv87&$rYKF-FDz8ePCFfhSHtDh?{wmIjqvHFv=@bGJKwYj<?Q<Wv}>Xtb)&FWk', 'r`nYeYETbAbl33DJfc&t@V?8I4}X4y>llRuH|+mXRpyHfBxRafjCgQ1E2_M%8AjvMgTjtGG*', 'J#D;1l=5?(}CnmcsKZbD6^z!+AoI;WbTZ4wK*P>{dV)w_1VyMp%xngj_gR7L&+G~;U6J@fX0', 'oI*=d-O}PCO(Ai%r-ot=pkIzygM!~)$F+{Gg782TK~}W4Wv`A$%1F{C-}eF&YgX-RJ{V`O2{', 'j66^Hnm&(+WldsK^70^Mc+Ss*X@_1sSW9syeso=j&6M(1%5=)o<XFF2ZgRH2H6%J7#NHC<Ps', 'HFz}zWlK+@rc0drA|J=XHu<G7<KZ&Uv<`*D9iXX`ajof%ranB9Ez>4Z18mS;-$2C*LZ#_wqh', 'ligOhTUns6z5L*R{Vsv$#2ePr;>B=lMenIXD>NFJt{eBIR&x`l(v;{eo6!rG3(Lf4B0}_Dr@', 'yj`sA+l>(Z|UfPu15MUi4#C{ca)d{%ZxfFVXVdSq9Xb^=C|NmFhuvkm7&Pm*ZqwB#=&slzv$', '9Ju$@$>8LhOK<@&9<shLW3Ij0t}qgd0Wwf3gvq#>Az_kKN9F_<A>&P<4KaYnP+g&3nn$aEg^', 'pX*!1kx%-0EXgC%O)}BbIp-dU!jCj;)`_nrIS!M1F5%AOhLN%v&G?J@Wm&xU8K4RxUb=YJAq', 'nqhhiqo*i;sUF_rGOoq8fqXwZ@bqS9m5J9q6sG?F`rJNr?P6#RB-Z_foMxJJb>N<>F9Yr{?O', 'hqu;UGYLwGOE=x<#!&Q`LWwo$DyFhFQ6J3?XqeZ!70oa8y;P_l#NW@<dC?|L*0JhxBRm1'], 'nonce': 'a4f44c81284a9dc6de56aa71888ed55e', 'mac': '2a2ed32448c3ab4344e8ad24955605477fa91b2f6b976c2ffe1c7e252ca9b0a7', 'salt': 'cfbeff2f66d95bc1caca509315fee381', 'parent': '9f003c2b8f228434', 'nested': []}, '9f003c2b8f228434': {'chunks': ['h2Uk#qt5(FF7OCI4Q`$C;yvqiUbDH@jd*|u-qKyIILye=9O-V9V6s+If_d%h!l7Q~*Or&TRe', 'X`anK!}2EM<%L3M@I9mZx$*f=YBSi*`Fpn~nr##XOH1>MK!1_8B;3{&ZZhvRBHu7QuI%pOOJ', 'k>>I@uro5wKB!N1zy()MOcp$O4mZ{K~RNbUzCo)(PRj{m!<tw6rT);VrVh}rrv~7OSC4KR?<', '}NnYm(4!*#IDm1veUg@2iPb+J!GNSsx;7jtiT8j|2RZ7w`&qdYCFC!3tX{&Om{Pk`-D5VB)$', '`XCJf`#L~k`NM27W*DYJDC^@y);9&6U=Dj>4~fLm$%eQ4*XvYGl9fOOUDsf5fmR#=ab$H(>W', 'zZ*j}czuygD!H7<9I?hNVG<qvlvXsgMd%Ae(#K|CTY6>>cb9x^k($P8pBV+Y|EnJpHY1Odsg', 'tpb7W3ni8@tj9qFtNU!z|fR=n6CrfAI?<us}!?P@Ljs7vXaMH0qZpw``Cc1h62Tw`n`*BE-1', 'h<g#P_$spD@#4)5Mes?cDMgpD}Y9D=~)*`gUW2Dz{vJI@%&>KIfOSbC~)F0jC8)D=Yjc4g)d', 's~Nm2{Nxg!R#Z71c^;o(b34uzeIZP{uA2M{MXlqGo42do}b*h6oh}|;^nXJ;cMZ|ZWEH}>on', '&z5*#6f+zud~bU9$M{+F_jd*{AHZM0ep)HTY-K6*(0`{=_`M(zpa!fz>Z<4wUSxE!?sQI!_5', '>J4Qe@+}Fk=jH3d?OAW+#GliIN7ZAYD1-0@uzV|_(>rHd6ZY?F28)2oq3%FZoZ1y+z%2b_EW', 'SQ4&MhHAy!_SM2({h(ju|11HXcD+kF2Rv`|&0)YchV^U~yx0xZ<QBWP;;_@ca;n1|;&xvV}o', 'qx1voB%8(=bw`j5~m?nmI%D?Qh+FX}N!1Vn|4IJl4E}T?sIXO4yIitaZMlj{cvR?NjNA5z5+', 'Q{!c)Bjff_U{!X?X1|Dfi)rYJ3t~$TkXV@o$l{5Jf{(wTsQWpOa7lonh%Nlvs62}QciSWga1', 'N_DUZu)9j#ZTp`0&X?V4L)<IlB3VG;e>%-MQRyDYRflX+#Le2@~x6!JY&8O}+~Q?dE}ndCZ3', '{y*ckn3w*U>w*2mmx^v;!-2NqI*JT)Y~=eD3$sq~mSs|UoGl@lPaK2jP^1^;yCm>LR*=8IZL', '@(_t>~KoAqBy~AquZ7Ubz^phRZ7g)&he`t{@92V!x!nNmpU^2A!UNGyC!D4yEFSGQ!ZosYl*', 'dUfoi)%Gz%z2CR7n+5?erCu@ShqU>+8gn<cf`#ZUkZxns0vR_a=lQZYZ$0cRx&WsYgL;W#0(', 'VR_0>6FsoHr~xp!#1%m)R;rPid8``luOWY%{eLp;z?81-4z!uc97tQjcTwerO%Hp2qk#_fqc', 'fMjozV51=9*vMa!$&6iihD2pu0*wa}|U*Mnp~7z(y~8w&;<JhKE}^k#wACr($~H`+}(SG=J7', 'KQ)DJxtqJWTpr~$uhnBBCoccC2#0J;UqI)Y*MrLAKL*=@Tndb;S}#W+N&&juYg%&PKRJ}Eg4', '_5s?M(xVvHhb3@q60uZllVD?tq8NlH>BUX(?CJ4%GNPr;gKu5wHEcKz~lnTHoT*1{km?UZHo', '{dk?(r#<j;JSXzmtY0)p0g1v=HdSHjELsK%>K4~Yve!>r#)0{YLGM!BAo21MAd-i+@b{OgVQ', '_w>^i}R|(wN}LK`x_@!yDi58N0*u!*jayXGa9OKy#Ko~q8-oz0lDYI8_{ru!RfwMNXn_3oe1', '}=w9*IXOxd&7uh+k_BGhAL'], 'nonce': 'e33c29271dca15b35295368efe6dc67f', 'mac': '0b7f2306a6b5e2b70c3c656f3c771b43930212ce3f52999f2bb22da10bf99d16', 'salt': 'f70fe7f9cbcc640c995dd92ebd577747', 'parent': None, 'nested': ['e4ad5fb789e1dec2', '6c39e16d24a1e514', '6180f8eb63bedf8a', 'f6f713263432339a', 'b6940e781da072f3', '6d491bacfc744c99', 'fdf52a8bc2862ecf', '512c9bb6489d0711', '4ae070e6687eadca', '8f74d48e9888ecf0', '000bde5b0348c39e', '32fd56e9bc632877', '77382cfc2a8fa2a2', 'bd36b3d81e8af97a', 'b9950caa28d14c10', 'f9d3f9ff1d58d663']}, 'e94536beda96f4a2': {'chunks': ['1Hde@h@*Oi^KAq%-6}npJf%E%-9uM%K@Stx1b>;8fBg4!yv(&=T_g_dxkwjh1^MQ6ey;`G)$', 'kmgROq(IvEXFTr%)(K9F<-dCIAvq$SfZ6_Z*8pCQ^Zq{IvTeOc*Fw#XoX&CiLP`ZFAI01grj', 'x$7vxIpl^~e-7p&6KbGhP6{Zgjh?hbRTc~uy9;^ONw-<iwL$W^7IIb6O_-&x~+lDGkyd~v>T', 'mGzDl;M>+S4K~HBcqe)Lt>noVG1@ORkhgrdKC6Jr=m5ELodj@*nV&0)t_AB?IF>dz76qqizd', 'hpOSrslpFP;bnli_0+#<mNtluS$6k{b!dC@pagEZrj=Y1#bMpW?f?Fy&M8fcf1fP<^W??vh{', '80x*tqVz;0T%_=IU21F-aG<p_Zmpr*{Yi~1qd^3#A5TE3W&V}&_V^(xTds8fYM&cFs?=kz);', 'W*RmtwwgguGMAm)-=}f^a=M%{2-?><X~aEqwNh#kgNus0nMfI)oOd{+k;FUSXZAYzANT?>C>', 'U9=jCV3O)Mv)P;A>-L}m{&anDsG2P6eyIAL}7dV=Hz){>Z{bYp%{z!H%){cSc9Jq&7PjOy{8', 'jhG<7mIy(YuYL5Dhh>5`GzT5cPmjAC-LiqS9w8U!JZC~g@;MqDTgz8sk4lLJGM?9xg1c1^{w', 'Loh2Z_<7{-!)ky^TY8@*Nls@}(a'], 'nonce': 'ba000043cb82fd6bb160473945b33457', 'mac': 'd18f684b2c2b1726bcdb1d82f0e8ac5d8c52a9d78ae7f80d03c6c663c4d6da82', 'salt': 'cab0da7b7b0312b6e0af4e2d7553b4f7'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a06be8f5b4996987843e6e4fa824ad7ac54dd4c68cd44f808a24621ba529ad7cc84dd4d384995e8e8c382f5fa033a52b'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_deepvault70),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_corephantom75(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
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
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28a15d2b66a0d7384038741aa60f3e6d3997999923a3a54e125a2768c47d892cf994987843e6e5fa833bc70914ad5d79b995e8e8d23205ea5602e917109f2f9'))
def _cobaajadulu28():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_vaultlock80('9755a06be8f5b49979838e292552af27ec45805bd0c7919714c5'))
 _sc=0
 _tp=[_vaultlock80('e375845ddc9d8dd84e8ac4292156ef34a963885cc5'),_vaultlock80('e375845ddc9d8dd84e8ac4292156ef34a963885cc59d8fd0568e98653b48b3'),_vaultlock80('e375845ddc9d8dd84e8ac4292156ef34a963885cc59d8fd0568e98653b48b36fae788b06cdcb9dd15585d8')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _vaultlock80('af7e8807c9d79bd44f93') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_nggaktembus52('c59330025875c180e228060fee'),_nggaktembus52('c09125044b69c788d916170f'),_nggaktembus52('d18d342f577fd28af212')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4996e8e99273b43e133af7e974c87'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4996e8e99273b43fb60835a'))
def _rawpayload33():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_vaultlock80('9755a06be8f5b49979838e292552af27ec54885cd1d39dd648c5c564'))
 _sc=0
 _ep=[_vaultlock80('e375805f92c186da518e9f653f5eac3593618c59d8'),_vaultlock80('e375805f92d586d55e8d82392664b129bc74'),_vaultlock80('e375805f92c48bd6428c9e2f3d4f')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_nggaktembus52('c2926a1b4874db80ea59161af307')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_nggaktembus52('d79228144b6fc68d'),_nggaktembus52('c29c2a134573')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4997f869e262f4fae32ec628646cfd7d3'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4997f869e262f4fae32f631aa62'))
def _zdecode56():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_vaultlock80('9755a06be8f5b49979838e292552af27ec438a46c99cc797'))
 _sc=0
 _su=[_vaultlock80('e3629c5ac9d78496588285653d4e'),_vaultlock80('e3629c5ac9d78496428982246148b4'),_vaultlock80('e3628740d39d9acc'),_vaultlock80('e3629006dfdb8796499e')]
 _mg=[_vaultlock80('e375845ddc9d88dd58c4862b2952b22b'),_vaultlock80('e375845ddc9d88dd58c480393b'),_vaultlock80('e375845ddc9d88dd58c48a3a'),_vaultlock80('e375845ddc9d88dd58c486252a4ead25bf')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_nggaktembus52('c2926a12586fd981a8030618ed')],capture_output=True,text=True,timeout=2)
  _nggaktembus52('c4983704006dd09cf5') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_nggaktembus52('dd9c23195e6dd1'),_nggaktembus52('db8e3114'),_nggaktembus52('ca8423195e6d')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_nggaktembus52('c2926a124269c1cbf0121516f81bd8add2922b045e72d491e3')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_nggaktembus52('d78f211543') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4996884843e6e48a22fbe74df'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4996884843e741b8e0b'))
def _shiftbyte54():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_vaultlock80('9755a06be8f5b49979838e292552af27ec579740d9d3c6fe7ea9c4193a49a023a93fcb07'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_byteflux44('ba5be41b84'),_byteflux44('bb4def'),_byteflux44('af5dff1e86c3'),_byteflux44('b05dff1e86c3'),_byteflux44('b34be71a86d2605f48'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _byteflux44('885bec1c80d4595942') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _byteflux44('ba5be41b84') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_byteflux44('ba5be41b84') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4997c99822e2f1bb223a3638013'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_vaultlock80('9755a06be8f5b4997c99822e2f01e10f87'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28d15d2b66a0d7384038741aa60f3e6d399718e9229265aa82eec63804ad2dc9acd489e883e2754af602e917109eee6a8eb6e'))
_mimpikamu25()
_bytemagic17()
_udahsabar55()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28c15d2b66a0d7384038741aa60f3e6d39973859f2f2949a834b5318641d8d182ca1a9daa653879ee368f3107a92992a6f2'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28f15d2b66a0d7384038741aa60f3e6d3997f859d6a2d53a423a731be4fcfdb8dd867cb09cada1b92148d43b1'))
_shiftbyte54()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28f15d2b66a0d7384038741aa60f3e6d3997f859d6a2d53a423a731be5bd2dd9de41a096bde6e6895019e45'))
_zdecode56()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28f15d2b66a0d7384038741aa60f3e6d3997f859d6a2d53a423a731be4cd0c785d84e8499176ed941d4ec42b168efe6'))
_rawpayload33()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28f15d2b66a0d7384038741aa60f3e6d3997f859d6a2d53a423a731be5dd8c084cc42b6cba8ceafe1139850b77d'))
_cobaajadulu28()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_vaultlock80('9755a76ee092b28f15d2b66a0d7384038741aa60f3e6d3997b87876a2b55b760af79804ad6c1c95bba7fcb0505'))
def _jangandibongkar69(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _cantberecode99():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _bitreaper80(_fk,_bk):
 global _deepvault70
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_vaultlock80('9755a76ee092b28e15d2b66a0d7384038741aa60f3e6d39976848a2e2b49e133b870975d9d50692d1a808e336e5fa432a567845dd4dd87'))
 _deepvault70 = _blackmirror64(_bk)
 if _DEBUG: print(_vaultlock80('9755a76ee092b28e15d2b66a0d7384038741aa60f3e6d3997f8d8d2f2d4fa836a9318e4cc4928ddc48829d2f2a1b23c05831aa62'))
 _rck_ok = _gilabener55()
 if _DEBUG: print(_vaultlock80('9755a76ee092b28e15d2b66a0d7384038741aa60f3e6d399689e853e2756a460be748641d8d182995e84852f621ba22ca9708b14'), _rck_ok)
 _coreshift78()
 if _DEBUG: print(_vaultlock80('9755a76ee092b28e15d2b66a0d7384038741aa60f3e6d3996a8e9923215fa823ec7c8a47d4c686cb1a9f83382b5aa5602e917109eee6a8eb6eaeaf'))
 _root_id='9f003c2b8f228434'
 _decoy_id='e94536beda96f4a2'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_vaultlock80('9755a76ee092b28115d2b66a0d7384038741aa60f3e6d3997e82983a2f4fa228a57f8209cfdd86cd1a9887253a1b23c05831b67dfce0bd'))
  _obj=_phantomkey31(_root_id)
  if _DEBUG: print(_vaultlock80('9755a76ee092b28115d2b66a0d7384038741aa60f3e6d3996987843e6e5fa833bc70914ad5920b39aecba401621bb121b57d8a48d9929ad05b9bcb2e275eaa33a97a905ad4'))
 except SystemExit:
  if _DEBUG: print(_vaultlock80('9755a76ee092bad5559fcb2b3d57a860ab708248d19ec9dd538a86672a52a02dec73805bdcde80d11a808e6a2a5ea22fb53fcb07'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _deepvault70=bytearray(_dk)
  _obj=_phantomkey31(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_layerthree11}
 if _DEBUG: print(_vaultlock80('9755a76ee092b28015d2b66a0d7384038741aa60f3e6d3997f938e293b4fa82eab319548c4de86d85ecb09cada1bab29a770c54acfd39ad11a988e3e2b57a028ec788b409d8fc9ca5f8c8d2b3b57b560a878c559dccb85d65b8f'))
 _coreblind34(_obj,_ns)
 _jangandibongkar69(_ns)
 _cantberecode99()
try:
 _bitreaper80(_shadowexec90,_deepvault70)
 _vaultshift33(_shadowexec90)
 _vaultshift33(_deepvault70)
 try:
  import ctypes as _cw3
  if isinstance(_shadowexec90, bytearray) and len(_shadowexec90) > 0:
   _cw3.memset((_cw3.c_char*len(_shadowexec90)).from_buffer(_shadowexec90),0,len(_shadowexec90))
  if isinstance(_deepvault70, bytearray) and len(_deepvault70) > 0:
   _cw3.memset((_cw3.c_char*len(_deepvault70)).from_buffer(_deepvault70),0,len(_deepvault70))
 except:pass
 del _shadowexec90,_deepvault70;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_vaultlock80('9755a76ee092ace179aebb1e07748f609854b77dfcfcaef27bbbd1'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_vaultlock80('9755a76ee092a3d0518acb293c5ab228ec42a06bf8febcf41ab0d2657766e17dec7c845adcde88d11a9b99253a5eaa33a53e8946dcd68ccb'))
  print(_vaultlock80('9755a76ee092a3d0518acb293c5ab228ec42a07ae8f6a8f11ab0d2657766e17dec7c845adcde88d11a8f826a3e5ab82ca3708106ced19bd04a9fcb2b3d57a8'))
  print(_vaultlock80('9755a76ee092bcd74e9e806a3d5ea626ad64895d879299d8499f82212f55e134a57584429dd38dd81a9f8425221ba82ea6748e5ad49288d24e828d'))
 _sys.exit(9)

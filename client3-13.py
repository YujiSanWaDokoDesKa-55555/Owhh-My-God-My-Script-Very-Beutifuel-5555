import os as _os,sys as _sys,base64 as _b64,subprocess as _sp
import hashlib as _hl,hmac as _hm,lzma as _lx,gc as _gc
import builtins as _bi,random as _rd,struct as _st
def _cryptonaut10(_h,_c,_k):
 _e=bytes.fromhex(_h)
 return bytes(_a^_b for _a,_b in zip(_e,(_k*(len(_e)//len(_k)+1))[:len(_e)])).decode()
def _mimpikamu17(_h):return _cryptonaut10(_h,"rt",_pk_rt)
def _udahsabar36(_h):return _cryptonaut10(_h,"sec",_pk_sec)
def _gilabener75(_h):return _cryptonaut10(_h,"sys",_pk_sys)
_pk_rt=_pk_sec=_pk_sys=b"\x00"*16
not any(_v in _sys.version for _v in ['3.12', '3.13', '3.14']) and (print('Python version tidak cocok, install 3.12 / 3.13 / 3.14'),_sys.exit(1))
_msalt=bytes.fromhex('6e72d4a0ffcd0ade673afc66613a19073665276ac350d8cedca4d712c83f680a')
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
def _santuyy26(_k,_l):
 _o=bytearray()
 _c=0
 while len(_o)<_l:
  _o+=_hl.sha256(_k+_st.pack(">Q",_c)).digest()
  _c+=1
 return bytes(_o[:_l])
def _coreshield25(_d,_k,_n,_mk,_sid):
 _ek=_hl.sha256(_k+_n+_sid).digest()
 _exp=_hm.new(_k,_sid+_n+_d,_hl.sha256).digest()
 _macok=_exp==bytes.fromhex(_mk)
 if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f408db325ec3b7142a0eb54ba8a902'), _sid, "OK" if _macok else "FAIL")
 if not _macok:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f408db325ec38d16311ff274809e59de9139e21a77c3a319221bf926c1a779ee9127e7066e82b01b2d53b9268d8359c09c2ee7146ec3a01d2208f46288995197'), _sid)
  _sys.exit(4)
 _ks=bytearray(_santuyy26(_ek,len(_d)))
 _dec=bytearray(_a^_b for _a,_b in zip(_d,_ks))
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_ks)).from_buffer(_ks),0,len(_ks))
 except:
  for _p in [0xFF,0x00,0xAA]:
   for _i in range(len(_ks)):_ks[_i]=_p
 del _ks,_ek,_exp;_gc.collect()
 return bytes(_dec)
def _voidwalker38():
 _o=bytearray()
 _o+=_b64.b64decode('ufiKG6gCf8Q=')
 _o+=bytes.fromhex('dcb2c76dd7c53f4f')
 _o+=_b64.b85decode('w}hlL8Ne6l')
 _o+=bytes.fromhex('57ade1d993945e10')
 return bytes(_o)
_ghostmode86=[bytes.fromhex(_s) for _s in ['4f07445482e4cd736f205aaccba8f4cfdbbfdf8e452e89f642b7dec86c8f139a','346b38604b937a3e3437fe1994eb44f68deaade3b61a25a5010ff8006b223052']]
_stg_lbl=['s1', 's0']
_ngocuyen21=bytearray(_voidwalker38())
_rawpayload40=bytes(_ngocuyen21)
for _ki,_ks in enumerate(_ghostmode86):
 _rawpayload40=_hm.new(_rawpayload40,_ks+_stg_lbl[_ki].encode(),_hl.sha256).digest()
_ngocuyen21=bytearray(_rawpayload40)
del _rawpayload40
_pk_rt =_hm.new(bytes(_ngocuyen21),b"pool_rt", _hl.sha256).digest()[:16]
_pk_sec=_hm.new(bytes(_ngocuyen21),b"pool_sec",_hl.sha256).digest()[:16]
_pk_sys=_hm.new(bytes(_ngocuyen21),b"pool_sys",_hl.sha256).digest()[:16]
_khok=_hm.new(bytes(_ngocuyen21),bytes(_ngocuyen21),_hl.sha256).hexdigest()=='e3bc42a1ad268c8536c70df00289205421a5f75570bed89640e2df8c108e3a62'
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f408db325ec3af1d3c19fd67808418dbd438e7137ad9'), "OK" if _khok else "FAIL")
not _khok and (print("[ ERROR ] Verifikasi build gagal (key mismatch)."),_sys.exit(3))
_hayolodecoder57=bytearray(_hm.new(bytes(_ngocuyen21),b"build_key",_hl.sha256).digest())
if _os.environ.get("OBF_DEBUG", "0") == "1":
 import faulthandler as _fh; _fh.enable()
 print("="*55)
 print(_mimpikamu17('63e9f408db325ec38b3a032fc645a8be77ff913cb95b33c326f8d15ad14fa8ad76e2e21ec73623ae8b3c00'))
 print(_mimpikamu17('63e9f408db325ec3a2193016e16e88845cc1d438ae146897ad1e65981592c9995dcad72bfb1977c3a5132414b5728c9815d9c32bed10'))
 print("="*55)
 import platform as _plat
 print(_mimpikamu17('63e9f408db325ec394013112fa68d3'), _sys.version.split()[0])
 print(_mimpikamu17('63e9f408db325ec39414240ef3699b8702'), _plat.machine(), _plat.system())
 print(_mimpikamu17('63e9f408db325ec3850a2612af'), _plat.architecture()[0])
 print("="*55)
 print(_mimpikamu17('63e9f30dd35558d2eb41185ad64eaca973fdfe03c02139c38d153515e772c9cc18dbd438fd1c6c8de41b2d1ff66dc908b8399105c5'))
_cobaajadulu47=[]
def _layerthree16():
 global _cobaajadulu47
 import builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _orig = _bx.__dict__.get("exec")
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a1002019b572909a5d97'), type(_orig))
 _ok = isinstance(_orig,_tx.BuiltinFunctionType)
 _cobaajadulu47.append("EXECOK" if _ok else "EXECBAD")
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a1002019af'), "OK" if _ok else "FAIL (diam-diam direkam)")
def _nulldrift18():
 global _cobaajadulu47
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _trace_ok = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a31d310ee7678a8f02'), _trace)
  _trace_ok = _trace is None
 except Exception as _e:
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a31d310ee7678a8f18e8e909cb2557aa8b367f'), _e)
  _trace_ok = False
 _cobaajadulu47.append("TRACEOK" if _trace_ok else "TRACEBAD")
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a31d310ee7678a8f02'), "OK" if _trace_ok else "FAIL (diam-diam direkam)")
 _bm=["pydevd","debugpy","bdb","pdb","rpdb","thxyzz404","pycdc","decompyle3","uncompyle6"]
 _mod_ok = True
 try:
  _found = [m for m in _bm if m in _sys.modules]
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a917210ff9639ad0'), _found if _found else "OK")
  _mod_ok = not _found
 except Exception as _e:
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a917210ff9639aca7df5f20fde214aac8a42'), _e)
  _mod_ok = False
 _cobaajadulu47.append("MODOK" if _mod_ok else "MODBAD")
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a917210ff9639ad0'), "OK" if _mod_ok else "FAIL (diam-diam direkam)")
 if _DEBUG and "EXECOK" not in _cobaajadulu47: print(_mimpikamu17('63e9f408db325ec3ad16311ff274809e418df070ae3342aa88586d1efc6784c75cc4d027ae116a91a1132417bc'))
def _cipherwall24():
 global _cobaajadulu47
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _req_ok = True
 try:
  import requests as _rq,types as _tq,inspect as _ins
  _m=_rq.sessions.Session.request
  if isinstance(_m,_tq.FunctionType):
   _s=_ins.getfile(_m);_rf=_ins.getfile(_rq.sessions.Session)
   _req_ok = (_s==_rf)
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3b61d340ff0759d9902'), "OK" if _req_ok else "FAIL (diam-diam direkam)")
 except Exception as _e:
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3b61d340ff0759d9918e8e909cb2557aa8b367f'), _e)
  _req_ok = False
 _cobaajadulu47.append("REQOK" if _req_ok else "REQBAD")
 _http_ok = True
 try:
  import urllib.request as _uq,http.client as _hcq,types as _tq2,inspect as _ins2
  for _fn,_owner,_label in ((_uq.urlopen,_uq,"urllib.urlopen"),(_hcq.HTTPConnection.request,_hcq.HTTPConnection,"http.client"),(_hcq.HTTPSConnection.request,_hcq.HTTPSConnection,"https.client")):
   if isinstance(_fn,_tq2.FunctionType):
    _s2=_ins2.getfile(_fn);_of=_ins2.getfile(_owner)
    if _s2!=_of:
     _http_ok = False
     if _DEBUG: print(_mimpikamu17('63e9f408db325ec3ac172a11b5728c985cc8c52fe5066ac3b419211baf'), _label)
  if _DEBUG and _http_ok: print(_mimpikamu17('63e9f408db325ec3b10a2916fc64c6824cd9c164ed196a86aa0c7f5ada4d'))
 except Exception as _e:
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3b10a2916fc64c6824cd9c164ed196a86aa0c653fcd45acba6ce4fe04b4'), _e)
  _http_ok = False
 _cobaajadulu47.append("HTTPOK" if _http_ok else "HTTPBAD")
 if _DEBUG and ("TRACEOK" not in _cobaajadulu47 or "MODOK" not in _cobaajadulu47): print(_mimpikamu17('63e9f408db325ec3ad16311ff274809e418df370ae3342aa88586d1efc6784c75cc4d027ae116a91a1132417bc'))
_bytenull76=_hl.sha256(__import__("json").dumps([[str(x) for x in _layerthree16.__code__.co_consts],list(_layerthree16.__code__.co_names),list(_layerthree16.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_layertwo57=_hl.sha256(__import__("json").dumps([[str(x) for x in _nulldrift18.__code__.co_consts],list(_nulldrift18.__code__.co_names),list(_nulldrift18.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
_bitreaper95=_hl.sha256(__import__("json").dumps([[str(x) for x in _cipherwall24.__code__.co_consts],list(_cipherwall24.__code__.co_names),list(_cipherwall24.__code__.co_varnames)],sort_keys=True).encode()).hexdigest()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d1eb41185ad64eaca973fdfe03c02139c3970c3713fb61c99a57c2dd6aa8556a8db01d2208fc7290ca5bc5d429e5062387a11e2c14f062c908b8399105c5'))
def _shiftbyte24(_bk):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 try:
  _cobaajadulu47.append(_bytenull76)
  _cobaajadulu47.append(_layertwo57)
  _cobaajadulu47.append(_bitreaper95)
 except Exception:
  _cobaajadulu47.append("SELFHASH_ERR")
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a7102019fe6f878d18c4df3eeb12718ab001651de767998216839f'))
 _fps = bytes.fromhex('a5d69a6985e8765e5d4a4d20d3ac5b90')
 _fpb = "|".join(_cobaajadulu47).encode()
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a2112b1df074999851c3c56aa6016691a919360ffe269a8f54cb9c22ef066bcafe'), _fpb[:60])
 if _DEBUG and _fpb != b'EXECOK|TRACEOK|MODOK|REQOK|HTTPOK|fde570f531dcf532484510bca5df3d164a5ab4e84b113a73285d66f8e4ff7aaa|5299521a186b5c78cf3d2edb72840b7144427d90ab3f9bab5a98d77464d9141d|8cd1f3104b59eaf87bc399ec5ceff6f5a84254fc4b36add86c7e5a34949d0aa2': print(_mimpikamu17('63e9f408db325ec3a2112b1df074999851c3c56ac33c50ae852c0632b52bd7ca5dcbd72fed016a95a1582e1fec26888159c39139ef19628be858211ff66990ca59c6d024ae116a93a5132413'))
 _proof = _hm.new(_fps, _fpb, _hl.sha256).digest()
 _ebk = _hm.new(bytes(_bk), _proof, _hl.sha256).digest()
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a11e231ff672809c5d8dda2ff7556786b611331ff126c1874dc3d621e71b2381a1162408b926849f56cada23e055778aa0192e53'))
 return bytearray(_ebk)
def _shadowexec69(_obj,_ns):
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec381002019e07280845f8dc12bf7196c82a0566b54'))
 try:
  if _DEBUG:
   print(_mimpikamu17('63e9f408db325ec39b172710b572909a5d97'), type(_obj))
   print(_mimpikamu17('63e9f408db325ec39b172710b562809802'), [x for x in dir(_obj) if not x.startswith("_")][:10])
   print(_mimpikamu17('63e9f408db325ec39b172710bb59b68954ccc239d12a39'), _obj.__class__)
   _ccn=_udahsabar36('7a2d490a7e1e5a6adf')
   if hasattr(_obj, _ccn):
    print(_mimpikamu17('63e9f408db325ec3a7171a19fa689a9e4b97'), getattr(_obj,_ccn))
    print(_mimpikamu17('63e9f408db325ec3a7171a14f46b8c9902'), _obj.co_names)
    print(_mimpikamu17('63e9f408db325ec3a7171a1cfc6a8c8459c0d470'), _obj.co_filename)
    print(_mimpikamu17('63e9f408db325ec3a7171a14f46b8cd0'), _obj.co_name)
    print(_mimpikamu17('63e9f408db325ec3a7171a19fa628cca50c8c970'), _obj.co_code.hex()[:100])
  _ns.setdefault("__builtins__", __import__("builtins"))
  _ns.setdefault("__name__", "__main__")
  _ns.setdefault("__file__", __file__)
  exec(_obj, _ns)
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a1002019af26a6a1'))
  _sys.stdout.flush()
  import sys
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3b70c2115e072c98c54d8c222eb11'))
 except Exception as _e:
  if _DEBUG: print(_mimpikamu17('63e9f408db325ec3a1002019b543b1a97dfde503c13b39'), _e)
  import traceback; traceback.print_exc()
  _sys.exit(2)
 try: del _obj,_ns
 except: pass
 _gc.collect()
def _phantomvault48():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 _results = []
 _clean = True
 try:
  _trace = _sys.gettrace()
  if _DEBUG: _results.append((_mimpikamu17('7fe8e51edc3440a6fe'), _trace))
  if _trace is not None:
   if _DEBUG: _results.append((_mimpikamu17('7fe8e51edc3440a6fe'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu17('7fe8e51edc3440a6e43d1d39d056bda377e38b'), _e))
  _clean = False
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  _tracerpid = 0
  for _ln in _r.stdout.splitlines():
   if _udahsabar36('4d30770a74027977c8') in _ln:
    _tracerpid = int(_ln.split(":")[-1].strip())
    break
  if _DEBUG: _results.append((_mimpikamu17('6cfff009cb2753aa8042'), _tracerpid))
  if _tracerpid != 0:
   if _DEBUG: _results.append((_mimpikamu17('6cfff009cb2753aa8042'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu17('6cfff009cb2753aa80580022d643b9be71e2ff70'), _e))
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _bad=["frida","gdb","lldb","r2pipe","radare","pydevd","debugpy"]
  _found = [b for b in _bad if b in _r.stdout.lower()]
  if _DEBUG: _results.append((_mimpikamu17('75ece119b4'), _found if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_mimpikamu17('75ece119b4'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu17('75ece119ae305ba081281133da48d3'), _e))
 try:
  _found = False
  for _fd in _os.listdir("/proc/self/fd"):
   try:
    _link = _os.readlink(f"/proc/self/fd/{_fd}")
    if _udahsabar36('7f307f0d70') in _link.lower():
     _found = True; break
   except: pass
  if _DEBUG: _results.append((_mimpikamu17('7ee98b'), "FOUND" if _found else "OK"))
  if _found:
   if _DEBUG: _results.append((_mimpikamu17('7ee98b'), "FAIL"))
   _clean = False
 except Exception as _e:
  if _DEBUG: _results.append((_mimpikamu17('7ee9910fd63646b390310a34af'), _e))
 if _DEBUG:
  print("="*55)
  print(_mimpikamu17('63e9f408db325ec385361133b842aca86dea9118db3b57aa893d6528d055bca66cfe8b'))
  for _rl,_rv in _results: print(f"  ", _rl, _rv)
  print("="*55)
 return _clean
def _coreblind53():
 import time as _tm,threading as _th,builtins as _bx,types as _tx
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  try:
   _tm.sleep(_rd.uniform(2,5))
   try:
    if _sys.gettrace() is not None:
     if _DEBUG: print(_mimpikamu17('63e9f408db325eb889370b33c149bbb718cad43efa076280a158033bdc4ac5ca4cc8c327e71b6297ad1622'))
     _os._exit(7)
   except Exception: pass
   try:
    _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
    for _ln in _r.stdout.splitlines():
     if _udahsabar36('4d30770a74027977c8') in _ln and int(_ln.split(":")[-1].strip())!=0:
      if _DEBUG: print(_mimpikamu17('63e9f408db325eb889370b33c149bbb718f9c32bed1071b3ad1c653cd44fa5c618d9d438e31c6d82b0112b1d'))
      _os._exit(7)
   except Exception: pass
   try:
    _bm=["pydevd","debugpy","bdb","pdb","rpdb","frida","thxyzz404"]
    if any(_m in _sys.modules for _m in _bm):
     if _DEBUG: print(_mimpikamu17('63e9f408db325eb889370b33c149bbb718c0de2efb1966c382390c36b9269d8f4ac0d824ef016a8da3'))
     _os._exit(7)
   except Exception: pass
   try:
    if not isinstance(_bx.__dict__.get("exec"),_tx.BuiltinFunctionType):
     if _DEBUG: print(_mimpikamu17('63e9f408db325eb889370b33c149bbb718c8c92fed556b8cab13653cd44fa5c618d9d438e31c6d82b0112b1d'))
     _os._exit(7)
   except Exception: pass
   if _DEBUG: print(_mimpikamu17('63e9f408db325eb889370b33c149bbb718d9d829e5554ca8'))
  except SystemExit: raise
  except Exception: pass
def _nullsector95(_t):
 import time as _tm
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 while True:
  _tm.sleep(_rd.uniform(3,6))
  if not _t.is_alive():
   if _DEBUG: print(_mimpikamu17('63e9f408db325eb893391139dd42a6ad658ddc25e01c778cb6583112e763888e18c0d03ee7592397a10a2813fb679d8356ca'))
   _os._exit(7)
def _siapasih17():
 import threading as _th
 _t1=_th.Thread(target=_coreblind53,daemon=True); _t1.start()
 _t2=_th.Thread(target=_nullsector95,args=(_t1,),daemon=True); _t2.start()
def _xencode71(_b):
 try:
  import ctypes as _cw
  _cw.memset((_cw.c_char*len(_b)).from_buffer(_b),0,len(_b))
 except:pass
 for _p in [0xFF,0x00,0xAA,0x55,0x00]:
  for _i in range(len(_b)):_b[_i]=_p
 _gc.collect()
def _mauapacil80(_url):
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
def _nullweave53(_d,_p):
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
   _v,_p=_nullweave53(_d,_p);_it.append(_v)
  return tuple(_it),_p
 if _t==9:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _it=[]
  for _ in range(_n):
   _v,_p=_nullweave53(_d,_p);_it.append(_v)
  return frozenset(_it),_p
 if _t==10:
  _co,_p=_bangkocak95(_d,_p);return _co,_p
 if _t==11:
  _n=_st.unpack_from(">I",_d,_p)[0];_p+=4
  _sid=_d[_p:_p+_n].decode();_p+=_n
  return _bytemagic82(_sid),_p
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
def _bangkocak95(_d,_p):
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
  _v,_p=_nullweave53(_d,_p);_co_list.append(_v)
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
def _bytemagic82(_sid):
 _sl_db={'3bf1604f79cee1d1': {'chunks': ['hXtC}{8s0Uy3hbM6(4Ffd_`y<jjL+L3{ucM)<*>0O8G=Q2P;0)G{b&wi(A5!@oEyes{aHNlc', '!2ZhHwU?ZbF%%zO6suMSB~#1~tl!n6n>w>4|ZHD-biZ<O38j@jO9a;E40I%v_m$<v(0O1|r-', '_RQ<i%HwkRIt;RCnmH5s>A@yoMlO5smtwm6K%1$T$LEy_rOJ=gl=DEk#8j0?O^S9nPtAz+To', '1t;oP_JP`93z2t++R4q5@4B*bf+RqQnm6Zr{&^+NMlyMj~B_5uOb>pOMw9@?Z!-hMb?<KS~a', '0;;|*2Xy$MOs;gm$R`jwFh0W}p!0*gESFA_O=5K6v?L8b3{{4Wl#RL@sZJuH{;j15=$USbtw', 'mH^3FWA;%>jTa-eWD5%PF5AaLu$hPX1?Ki#?}c0_#zJ0ebQkW{9Y?t&RckbNm)Bu+*tdfW?c', 'hz3oPaJS%X{70&t>o-^B0+!1;;CS7#M=eE-pVxY&h%2sPUYtz~cRk+s71ynlBxbHj<><eN%$', '3Gd-5hTg+&<zMCHtUXIMmo^oqhsy;T-a#quKh<&HDjni5`%HOM8kX;pm)|ZJdT;63)QNfz0z', 'E3JQ5fQbMGoYdb2Ry3hBCCI&i7kH8_84~mtQc8CQ&FQ{;b*`qHZ1<#mj2FX1Ik@m'], 'nonce': '86d67f74ed7c2a7e67230e97c8248fe9', 'mac': '5780b574ef5bcbd56ed3485c807afe059981267eb18dca8506224852eb1a1636', 'salt': 'ef2a804b36eee9c2dcb5d200d629eb84', 'parent': '18ec838477401b84', 'nested': []}, '77cea0907ca30c7a': {'chunks': ['1dJ7ikw@>Qe(yVU@!rgW54ps!Kg!a@20y6ItpzxG1)TUqv_Q<$aRNmm(OH=opk_6?fiSEoY`', ')Xo9v2jEaN?}sC2rO0f31D`)?C>I-B;v(hMwkBjKY&xrF`Y`4|Z@rl23<7x^j-1z9zMQngKW', 'Uk>y^HE`;Zkx+DZhd0}5FE~Y>h9H=ivqEfpiQ$_>+i&=J|6N!bXa=GvK3t=r-*6nrv7yCUi2', 'KO<41&UQs+eG4=hN0#ThC0tpv*j<pl~lbR4iGi85i~z5>TOb5od=ZYgZQbpq@qnEJT>|bSR&', 'ScV1xx%0K%0SZ2RHqBY!vB*aVAP+lqvu;yC7@Y;4x{Alckka?1Pu#}urul1sks8JEmnqR=)f', 'bc@!CV}5=CPT9bIfFX#YyPEe^g<LHY4%~Gjc1~2h**bLrq)+;x2`Omxepk+Ge+nki+bRm(?w', 'KC`Kmo>B!95a}B2NbV^VKX*STr2(Dx__|kPjG$+H2&`9ii#*y?}H3UO;)Xy@RaVA#K{=0a#K', 'e^o(PvYf&UtbsrE8OnCU+>%}?@_vI1C!fYtRK#|@8!x(!BEDvAX0aL&uhM&75cmS5~lyWQl+', '(i8?1C)bkfk1t=dtAcG`ZRsEpEyN_Mpo``DCwq<z24p?XKrC~BU%N{p}OS9MM~vRSgfAYNng', 'ZlU^X+7t{`l!+2EF~DY;nz)^0ckupt9FlyA<r4qSlL=3|8Ygts(St<VWP3VQ}0HZ(sN(Y5vY', 'sg-=1>y2upZR(&yb$p!8&MrTGFdlHEYhwdmVS>n4GaeL)whUZ-quRcX`X})@RV0b}!`Dn)Oy', '?curWh=N6$d=XznD~}rPd!FQojbvhLfu#g%R|bwAJ@>ZMb`P!^U1AB#y98bs5I_bHV5o?`UF', '2_0*J(sUNckm=-qkV8%i!OT=p~w2vi@g<g-{{{L2N=krDT-Ivgwbw1Bm#Iz6r_&76=0gG^}Y', 'B#jIpI^~Bx3kya##$gvh;i~R#e3Ig?F<B>)EaHT?4R9;Di)ysjaVLHBVC>%XFK8<^}z_GB;2', '>Eyj?@OC%?acEqDw@j)gb*;lkWIwM8(3vdh;V0_n|?00nmw{KebB5LGSzzMJqlb#Jz49hQpu', 'yo0x?24sJ2*dXcNp=J{!*6>Z`GC?j<Eyd~7A^NRZYshX5CG-~3r~JA<-c1WPIh1)TIJHwzl8', '9N`Xyzi5_u}=pPxrrT!BB3igdK%XJRLaCjAzGAGsQaed2R<HJ68osu9)Ps4w~5mfT5qnS`UF', 'LQUVDE-6=*^Ulih5y}IbR<%{EJ+^gjEIPaX~!ZNzCD-4_>B^k9l+-LrQ{EKAfV=6Rf_UqQy%', '_Ki(^X~D9IlSz<9yh~4Z>%!^brF7+FCTuR`ouJJat}OnzoxoEU~ohK6OEcJqdaPo)n{@D@V^', 'tFRE7+Ye%I#0G`}=Tvoss_ZO#Nt#F9)YJf+|jt15Rg;s!M|d*m<I6uYrxS5Ki(wO9HI8us`#', 'J_BpozAK?8fIrY^<@d>&JQVwJoI?#|d6tTv+zr&J##|{zsV|@TRzfA`<V@p^i*E<YpI%^B5(', '-#o);8f6NkV3oTaH)p)Jp$&UUwW5xdYpfi!o*bY`lFgGwfT)yR65dOYTr&5?>ooaf1iMNe~~', 'SZU5;s3C1%U95tL4_Y^gY0MmZX^9C%TM6aJ7f{dZVh>bOiNdl)C)Qtuoim*i%_Qo|5!Y!+s&', '{6hPTHRo!K=J7OPq9{C#?A*{D3h(EZp~zJraI;}WC4`z;gdl<r=uo^oT;3QTb8qSX?gH4$oc', 'eIe#1b>7Y}}&S`oD8{NAQ7Gtd5isyB$rn6{qmz3|n74GDy&=+XDS)9MhUW*J-ZvQw1*h{aZ_', 'r>nZ}=28%-M-^Z809nK9hQK8NzG4ha(ik8JHgeN~dH)vq)(vgE_z<}4xQNju2V{OUZn>6ful', 'NkPM3t7gzWEfIVt`Um<~#RR-wt@@%-^vjt}IuePIP$V{I5T6%nIn-F%^?+ptgmf{iq)HpR6n', '0$EhtXr0ua&4@$X$S>+i0t6^#CMb6ZBz6gJep9dK7SJbimdm`lUp{5WiC%w{DlW>0J@kK#pT', 'i9m<UM_*`KEVR+>S<gm*q*Fxd^zFhcl)W`cSi|73x;%jM)|VX(%#|u>pT`x'], 'nonce': 'ed10959edb88f46eb0ae727597e9fae1', 'mac': 'd8466af1f5061a3a732a59063f03d1ff50b9cb8c8187f37e6930e76c13aff703', 'salt': '6c76b55d71b97dfa5e6d254e70223188', 'parent': '18ec838477401b84', 'nested': []}, '19d03d0ffec38ece': {'chunks': ['JyIxR*LrUL&j+a=rejlRtQHD-@>rWVPgHngZiE$0$b7qc<><b$)<{Oz42_q>rnAjwHiT^<SR', 'GpAcXXB<w`2;B;xM@sgj^pK!Oxf?<?Og$UQ4ESTpXR$Q|c&kRP8a)mCCX`H;3dGCv<Iz(?Xy', 'xqzYDc=tDS<3LPOLvWR`)u!ZGs>UaZ3jGA;pjyog=&2=*LIzO}G({>V#&EwR`r9=M%AWL#X#', 'K+I|^y%U((;4(MP>*8<TT2UxYRg5MtrF1A3G;&+tE%%Hur7Qcs-JZS?rU&boyj{beL64+DjM', ';y)PAV+9p{+y+`v*^3|$=D6=^QKCF&1-L4ezPHxCg*tS~*&i^9n6fzC!GGov`6Owz+bD-Gwu', 'U7W>@#(h_nsAxr~kAG#yAa(HFNh0Ax6W-rw{u)8c-2_O1Uqka>EQG1PTz>LMz)O~;1}!4>#H', '5kAQ`>mZ4A0j^bKev^UyTotIKSL~rysh*4H=>wp{2@O{m%tncsxJots-I3qaJP~_%IFA;ZTm', 'XbzU+HZnmuj2UG9h^<V-;?+G9~QOzEWI+t|`BB6_2?KwrJE#88y<(WaRRjS2HVC9Cx93YbE4', 'eYJvEy;`mKIjJNlsACrytbv}{eBq&g*wN@v+POEVf4pG`5%(fl*R!P&t7aBwnO$a5)wHqN`n', '*_uM*4{ZKOIylF+dBg780!$7^ShCrA5+&0xrpSQjRD8#xF~;GOY!lx%aZNehx5#ZmMTGM(*W', '=Emy`ApRDY;pLUtp#}+%HUZ+Ki{odPV~;+BVaa*$SyVV+h*+i@wuVrt#m>*zYh|zh5VBq+@A', 'ou8v3;4^IZ=<}h)O|jk;wK8F{SvHw})7@tF5mi0od**v2b-YiJh6_BUyu<FsJtOtf7ThN?V~', '-FSav1g>tA~rL4@(H=OhxX#mXHG-KAD2ZLG^LQ(!b5I0f9=wkg4=>!puOxHaK4;;?hgGBVnG', 'gqzwtO)H=VkrD-X}#yoNF~--*S$VSU?$=BNZD#G#ao{`rEg=o)0*CHp0<U03Xf(wIg3$I5DL', 'e{Yi9DM1blcrVrYQ+aigS~=f`U-L6UHZi$Y#}3@^8m{Ca|`+SJ{JD@J=&`08krCiG1grBlYB', 'r@x>AodC&M)K<h~TEM=D7-A~CLuWlpf2lcCl)6683=;(^n0Kw@f~vv>NTV9R_xtWGx?6Jhe#', 'ufnc$!)-fQBga*$>mLi9}FA+Y;PNpu(%c0%h5yjxmWSUd}$FeHIn)%hpL_@)PqA+RUauaLE2', 't^e1lx^H<V~pj3_8PQvehfixe|;#D0}@V4_Ao07KJL~2V<ytE_~E_eJY@OhFfaqPlJ&~?PsY', 'VKLpauMv}ZOX2j5xpbahS+*|mH2GoKH%5G>v7)?z+<}UK5I)}coO~C0HXeT7%goZB1vbq#)s', 'K=te*FduR9li@)N6Lzp>F4eF_=bgl{|*@jx2>(7}4W+D6-GI05POVep}-SlV`V;_&VJ#s4?_', '$ch%i>dQdsYd}rg)UAos9kLo(#a|6)ww)PJZm9s!b)9t`3)daKraZ~+v7^myE7QAt*jt|Loc', '}OAwqo{l?C8t8{cvt4enCY%qEqE{K==3W^&>tP^1Lf8f;JC@?V&xj_EUV7I8Hfb$+M8FUlR=', 'TA)vLsp=AN<M|H$wdfC7-`IRBtuL0GhbUw-4sm~*a5Z4BD?qt&L(Tf~Orr*XKQ-XQh&L{qSW', '_o`@Qa1L>W>WPT1oz=ER9};F=<hORq{rN}%Fx-(UZsS+FE<PC&X#7*<Ee0RxVM?Q%i<?qPv?', 'kUIzxq0a5<mgvSiTRBw_%W_k$*~jgjHgNJKIeXPF>nu08`w<AF`A6{t?UT6wlUNB4vtlvF|&', '=Z_{2m0O3=<(y<H{rn`%9={P4EyC^a<l+~?'], 'nonce': 'b0f7b2f61f6f765cbcb497fa6c82750d', 'mac': '13d3e873964e69f16b1365fa421aa83478c7ea66b28b485be2f24b78223b0f92', 'salt': '0a6e5fc9eab0f927940699d99b766d2b', 'parent': '18ec838477401b84', 'nested': []}, '27104669597550c4': {'chunks': ['VM`pp5Q$XO;Mn0xN~lF_n^<r0eaE8eBeXk9astBpVaT`xy~fXSRqs}_y@z14de!3-k#naO5^', 'rZ(8Uh8OKQyK6iAE&umK_L~2XZu+DOk3Nawod6c)cX)DLOc4)%j6@d?WRwRuBr1GgcQxj3z3', 'k$NeJ>medz%toVFB<r7@Ra%)_5ZoaJNLE5kwi!v}4m$|{4e)fEH0Ey=_^^Ww~3W55$l$oofE', 'VKPnJw8<%;s2T6WKSLGkVT=f-BB^EG>-F{z`cvyQHCjfx3x+8(2zDdR|0elxzivu!eD@1@$*', 'hqrCx)fF7`g-45v>TI=QR}A;ArI;utYtKaCbA$h0ers?#Z=>do{O#F@ZeO(h5wT|N3K-C%}X', 'R9pAgfpyu30Ct`bvvaZ^i)x7m9*bH<2#DEVpf*L>(mZqL=u;c4U`vNwgiA^R65|KtDC&UaC0', '!)`!Zs1=38aY(a%=oMX`Ki2SvLBK9US}&=%5<i`w1$ZT<8LZdI@!C4)Qcx^{{&$yOZ3Rf*|t', '{4Jl-{hXwDT4oH{re02$KlSY2M=V~O2a@vQiqUvtZ&FQ_Q9^&4=^4vpjh~We%5ly}%O2T*(U', 'CU%ejJ~f5EFhn<pYsh}hrUX@6p~=>G{cPhqT6Qn`&vtoShgQaAZxAzK$<mBAubP3v#++GmEp', 'L>l8*~r)$O6a%uLJrQXOPR7)3D5pBRuHVw`p>@kL%^q%YPG0@dJ0<<&u--Gg?vOM`jv$;7x_', 'Bk|kE#Th_QQJj!uZW2Pa(i<zje*eFQuE);jTD<>v^575rW(^`^)31aS1h&D*oJj<W`d?0aG@', 'YV{mgVrGKmIHs!#N{>6Fo|fr!<-5FK{}5E78xIL6aFs7)Q*sJhPXh!-2rN2~s3IBdrdCQn;H', '9arH8~`81|ih^%_gMb9a-3bY6OS^_FGT7dz*SXgioe!+E8J4D`unk8@|J><`<c2M5nES8{#i', 'zF=19GGk};D1sdCUy%8$Um11Y_n-c{>Am+x!du^HkNXn4}vjRSwhsS5N74XgrC~By$pNY9b`', 'kQ5E~1ik6;;Zk;QY;>DTeorH`{wvSlQ1Re~!&v7d=+Vj&y)25i*XhCQ+(xUdU#ETI`j_vTlK', 'c2YKa|6D6u2viPV?8Cwx<XXGk'], 'nonce': '40575045f6b66623bd60f1c2a14dd9b4', 'mac': '54686df87cf1a2e765949a75842dc99b521a61944119074991f1ee6f484faaa1', 'salt': '343e1b222b603b0ddf39ce46f72d7423', 'parent': '18ec838477401b84', 'nested': []}, 'b9357071749c118f': {'chunks': ['Ko)S>MG~dX)&|u^g1SfuK9kSB0gk4yik6cGC(KU|Ok9lXgYEp)u!^p$Hx>NybuVJxM&)mN-o', '!#80&~fkf#Yj&XD>lL@b`>MmSfs<JCRG`N&wE9Y^7xQ0+~yf$>=c7cFt=BHw*ZxK0sgQr@<v', 'qI_`+vyQo!Rzb^wY@Gz)%jb_>b$pBk@j1BQeIj$;l9BzCSwae<Ie=mN@Q_sjKDiRa`OM0*3&', '+tt02WSCXCi|q3YHGGi<CswL#>o&;7qo+?mS$nVZ89m#YR#MSN1=dpEa`F254w$R_xml$6-&', '2H39VG4B+ULpIl+fH16i_I)ZSnbV@pLR+4s@CS_BfH9{*)Vh0O(dV`7PQNpQG&vhLk^ulY1g', '(lmqw<3C%%cBCx$*)k`h`y_(9)6Ww!y?mkKVy@x*Q<Zi-<#wQ0|ACG^)Q@cmDgTgZP_QDZLj', '%uKuX^8X4H19;g`{6!@SRJ+<(NTom<)OJ!-*c^k^kf5*i6N6+(kkxfLUb9BMaO5ZB`*T^gg2', '&enjD0EHf>vCX(piP-62-NE;)80`BlBrMaS^a=SjTO@Aw=7t|X>0?cDRn#+KTyGIMKb`ztv3', '0q45p^!L%5O}!h@T5xZTtf-I)ir8XNqyWYtweL--g|Ws;ezpc+S1A}>Y$>#i1>lmwC`f6S)B', ';v'], 'nonce': '904c43cbdc004a64db97fb37df4a1e40', 'mac': '615660f4f13ccd7985a99fa894b4e692b240a4ccee62aca4aa323a65cb56114e', 'salt': '7591ba8fd6a8a7e7e3070044dd9a75d2', 'parent': '18ec838477401b84', 'nested': []}, 'b825e40cce7d032a': {'chunks': ['u3k!T7+sdri%$CbJl-cS8UfE&8Rx)P_f3b|Z`6FCtCENz2LMiTO=^XsPCxF&in&8S0Sfodb9', '9JtfX|R6U0RuC<~W@D_I0}=i?!mG0#Yi%b6B!DYaDVCQOUw!fpaJP8^-xpk<uy+2OI=|QkUU', 'xJ)6Ust;}MA2Q-ih8ltHhWp3By!|+hC0a$FS#uRK4&A^S5v@Ck^*oz2E;#(cHGTxAevVH&;K', 'CZDB{Ezoj?9vC%7n9^8g_5}>faUJ~hr6hho-=NCXMXKOx|=4fsWo9g2r+TJf?9`hghkx`*77', 'YQ5_!9Z2u{3ZYt;uMIKX_O>a$+C42pOy^J|kh^K_|ktm)~!o!k!Dxlc^=PVHB)UY9Hf)EpZ^', 'xFwnJLBnC-*>4pR%Ea7`q7%4yjY@X0oSCBp*bz8Yl2Rk;y^(G9aZ(L`DWcIE_R#<l7x)(Y^5', 'R*Tre75sH*=xS7cKpRKi3C%KThi-dtd(SV7pz3JS2STKu)sq*O6tz%DjfVQ@K1DfS^u)!Ue+', '1kHdg1CmP1dfs57+@Hf8@o3)ZVBdB^4z=-zE5jW|^0D?%V6kprkGbwyoKq<+427-W+-ZKt?d', 'r0ZyYJG^~h6E7Duqk!v>;(atX{5QPTMgk@t+*p}1XWvh6l$q*uM|N+XSEG`d)2aInH+RwSWB', 'M;hX?FJFTb%Z3c=&cW$sZXaL1$QIbGa6Sz;Udot&;~g&l6t%>X$Bvu+@zZZH4at68@7lM5sm', 'h&f!vipIPG8d=QY?d}_t(r_809M7bmXhky$Tv$y+--lNj+EM~NYSv|+h?k1p*>!14oRFM}(2', '@K9<XdcMYz8HE_TR3>j8}56H}ikXmK>h;`;}xAUr)u(IO}L^IAsy1a54YqV%>|Y*2vwd@)?J', '3-MQ|;l=MoN*rR5|3KS3$H9IdN2MO7;s))jH0(<3Yb~XtP-WIbjJ@x(+M2bsBzp1gA-Kr#$k', '4NE6k6nVDUt;M`Fq_F$g|gB4Rz>#yX^Q}sdolmAz1XK7|CoXs9=E%W7zV_XTy+ZoyXgw#jYz', '+?JbsDd'], 'nonce': 'd9d2f1dd8c315c2eb68987f889e019de', 'mac': 'e4a1d5e474bbc4b7849b7fea517dd5e03dc6e2e6d4bfb9e5f445c3560089ed94', 'salt': '86231f24422e0936bdb5058fe52140b7', 'parent': '18ec838477401b84', 'nested': []}, '9f9cca9c0df4f897': {'chunks': ['1A6%_`tyksB$E)LKYga_==bWTI$d5k^Z6{u4FB%<278&&O*)T5Z7X99vdZ@TRcEx@d*CYmBE', 'Dx@D)<QLFfxZ2Af6GjJ9@G|pM}WJ!EM!^&y(5DjI4_-E}<sA$fkg8=>y2M)r5{MEY#kPeSsn', '7h0;T7p^6xSKt^`}!n<n>PF{N)Pv&RgB|*7I3T?@{N_ocK1}i%EQ?fRDPu5gL=W$vzaR-<Y&', '=5q|$?|wG-)I1l_Nlp86M4tXD9S+SK8uwnadgK;6Uo8-EUfOsLlcPF@;rlIZwQ=3Z2uWR9a<', '{m(LJXo0o3Yng!t@h)M0q|bB~&0up&*4+q$6XWGo)p7P$nl!!(zBOMx)^rD0-6mfQ0AF!t!@', '2CDkyaaKH;OJ2W-aJp3&2}6ku=pG{c2Q_0vKRk|u<~wB*TG#cvOzfNVrmH^?lwn+0UV;7X_k', 'b~-v5}ROS<OMN*cG&~?X}&SXm<k#<lPku${{(o{TV#EY(NiBUjN#P<XCYDh6;ipd;J2d+Jj`', '?1H=ZDQI71Bz$=TuM3MvGt^O#|ldpn0R~?EU5NgCc;@W0tNL$58_U?VLj~~9s8~4+L9Iwt1e', ')e9Ika34H#d`-X5V6quc;@Tuly}3;IHl6m77tXL$|mZVvrWU&+utg_P+EU$V{U;;<uKDG1Kq', '=1P#WPfnN={*3WST#7z77<f3x@Lt<1jvkC&L>&twb(#hKO)>vyNd(k0l}N$s;@@W7>{RVtgI', '4X+|-C3h?6L;8ei{A;P8gKPvb!d3vfcbF!oaHBM9$CX!)Lhc_}j?H1PXlsNMg0k}mk=kJM{5', '{>c8((Z$5M5fSM+lMj`Z|9;u~{D~Ba9qV{o^m(2MFaY7X%lKqC#F+4j@=5(C(S?mO0>UITfP', 'pRZSx>kIl@!DI;vmvH>?o+?`8V5?kQ&ka#fIg9>QL*HIM1k1F4n(0E=${O~tg-bgGlf<aysg', 'WER)MFhEWKSq{I@k{cssFACh-IH?B9CkcVfj1}4tEjkfqHi;~feh*9Q18@Wd#95*1L6k`M%&', '_u;Y}57cv4s20IQO(XQnRBVLP7C<?;B7E4x4W=&hVY*gZ0iCo&C|&it8RoT0WV(*lapt5pfd', 'G$-L{m7@aw8kn@dg10S3*P^zuLs~r@g`{ax^e!nJqBa%d8sK68oUBRtA|AGt^{$nP7Eg`Q%6', '-`nvkh)u`T0<3HJ-L&3PS3C7u*Uls5fT@GMz5ew-XW=rplOwb@vxCsVph;@wJ)|UsD7o`j$c', 'bxY=J;_5|TQ%9YogN+@=BXw0c9ngJ`B3QUgF{)1u5kB_TrkOeO--V^W#B=lcgrQP)!79Jav<', 'E`n#=jpa>4J`crW1>A(XZ-HsT;+|Yn(CP~E4i*K_BtmdDK?H6P6VnATPFXlxh{a2WSWW=A{(', 'QZ9m@YbvSg=!X{i)-dgQOY^-rvL!QPcYZy05f_ix<S9|+8U^J9Ea'], 'nonce': 'db531ebbe4ca370c0cd9ff07453f07ca', 'mac': 'b268f78630396afd4bc30edb2974731f681df76f7db46b102bbddfcd600b3a5d', 'salt': 'd895f557383fbf964c073f2b5585220b', 'parent': '18ec838477401b84', 'nested': []}, '0a4f10147feb7a41': {'chunks': ['D~j8b5({&6Y&o;@4BOhVj+lq&$g7Rlv)$)6U5=puo(E#I2QzgT6)gg*3CVdLfZ~XPvC_V+II', 'H7*$|3T5X*ne8G8!id#3#XLQ-9Aa!eOCMO5<TK*x!DqU1t$H%9xdX<P^A9^NjBxeDqI{1ttj', '6Nc%Dd-ESt4ycYjr4g^8RvImuJ!~gT(n{5eIBG^{F-)0<7<HWC})BhR)33ned2dkBc^QsVGc', 'Six&X-FWj;~xbJq;GBn^m(5?{&3DPM6JQm7sr@5C(okHST0roa<es%gk7)2waGx5&M{TeISq', 'VTDd?0}kP6to{^-(2mnLms!owj1ApeblpwZEv{B884IXHSL()~-Ki&`X@1v5#5{+4+D01on|', '!}yz%NB_zUdH!b>?jFw&j{5iB@=`f0KlX1qk4;E$Ug#v1ErMnEL>PMi{<j&}NV2mR2QbJb1r', 'gwdX=<B6wf3O@tkodnjx{&ew9{Pe)Gn;Zx}i(BJsre^pJlOVzmQa9c*~Sd9O;ycGH5Z-vgw(', 'DY=HowX8^W~#Bn=ip7uJFfrAG12SKOxKlmvrZ*t0d2IQ17ccZ7Yx>J@$2E-w}##6}if-%3dv', 'nSRgYKsXfD_%JlsE(sn&&DrCmlwEq){NJW3(8VHD=E8`o9Ebz_A160?a&&X-uIqbp)^G_?F6', 'mTF@XKhihb~^mPb_J<T_i_l+3Nf<4B^|D<G1HKUhHFco}BX?4=IAXM393wvm|akUBSeU_xzA', 'x|!9~OB7`5d){`bjp38Ufc+Z<b}K&|k|JO)j)FSf!=9*HvJTKz<2v*;q<m20^?AjHUKB~~6*', 'h2@1G;v2w=L($Wy118ksNvUxjWWm=D?2|@B0wsW|M*QG%xuS^c$@P;#I+1f1r-je6{&MyuuZ', 'gq*^IXqL>9I>Y;kL0)b#zLnNff{xU{a4#Rl~RL}U+70oJO2*rany+2gk^}<tGZ-Sj!(?dm$g', '+&_?_XON<Wpo9uBQpiU4KF)<dOd6!$OLPIO7g(c%V|Na43tUx;*|&{97(|!E9sp<t7Pu|fTm', '&h8k0`<b{)!CpMVY`sFQ295SAI@UXEkidhAQj2<*z;Se7DYRW2Z@+6=WU#F1@z3A1lFSd@^M', 'QCVH+5X#r!'], 'nonce': '1dbfa3f0e0edaaf3bd36c674d0c81208', 'mac': '2cf4df88fd922c5f1c873c46c9da16b1b0d27b377d1867ec2822b52fb3988ace', 'salt': '313dc60fab245253f4c4d64f9cf9496d', 'parent': '18ec838477401b84', 'nested': []}, '900341cfbfcd1a7b': {'chunks': ['9c0ox8&N=ZSf6gbGWFYZ@B*Gph713%5Qna_Q^}fxs6F0xzSOei5Tw#mvqA(2H5VSu4Q%KN8Q', 'q4kvu|_h<f@QDy}9`$JMJ(GnTq)I>8%$<77nd*+A}X3-}90)=;-V`*A$btlTrF-6hej#9`tV', 'X`Pl86#&5we9igb=+VW&4ze#8d8~D>*@4H?CG(Q1m0GUi|o2!rk6p~C=GyX{hN>xJK^{Qm>%', 'BJ9q9X#M=FJcZj9BHDGB4Mg@XQE)Jr_88me9Qbtq`&^3ZHi*sn|a4PZ&=USfLH@q>Rk>aRIT', 'WbRG)nc-Won_DokWHE|xpC4*XZz2p$SeEhw`p%O|}^T<ICrJ7mESh$iX(W&=?w&Yk#W?D0oV', '?>q`G31bgOSfI=y7g>q1lI-OvwTd5%yb`q|r>6C+6>^E8$x`wQN};q@Xwn*;i(`C|QM|%=P1', 'tGO?e5H)gu@nwD)j?f(PLhf+LRLn`XkQ4W=R&43451nRt!ALeD;;eW^U4k)sGg#9NP{i#YLq', 'qqG0r2*6h#G%~*@$d&C_w@&uiPZ8oliCHm)->*4_T-^_jS8(yGXTeQsTH5g;xZyU;SiqM&9R', 'uPPM+6ad@(B&QoxCe^O4QZE02<_j!fHex-#wTq_V?->ijS>1vO}d=gD4ry8n(}Eu%{tYOHy<', 'QGRNqlA?76i2pCDe)T=2bf;%Z!g$|!>lTf>X0jT6*4S5h!}hD~D-UYs{=AF_)BqynGiv>YdX', 'jW#U76}l^nzGG{k$~~jXu9rN`A+h@x^R8;N07cyXlzhSg8Ybn9ofbc?Gq2dI3|EwdyVHKh&x', '~`pPI=Por^WKv5ap>!w{!s@|M#Q?mN@x~ba-erGqe(Zy@W;yeLk{H1H^W3Yc&kX*0{f{I!d}', '+sXGe1{>;w-&mg(14`1-b^cN|;&v+IXFN#;~I^sdLg`Cu29Ircshs*sd%NN7K'], 'nonce': 'be9d6643a723f54c7a29be61f9013f05', 'mac': '3f865aff6e7b58cc2159de8a437ad2dd7cd92dc35c6b7a14fdb7931ead81cade', 'salt': '5534a82e05b993e15892b73656d93fad', 'parent': '18ec838477401b84', 'nested': []}, '7443ba4dfcfe84f6': {'chunks': ['1_m~y_Xt5XFdA9kzlrEINP-6PIL{=w$~FuJK~lfNSzOBhUNIK)isgzwqjX83x-$H%K+m)CnQ', '~Ihm?iSBJ{7?JtF4JTG?hSo(ttR=R~q-Mtj`OR+_{kwBbz21erBxmkmU7ro)#8vC6H|k?C;a', 'kNV`VpPO3j-)TscrTWz6GX8kOivS5bb{h;}C#J(5vhE|zzq7jTlj@2+?4#N4z7egjHk5f%&F', 'WB9&UhHXL6%=kS{boEs(e0YBG#|L4@0<OpiD0{Cba3KuehL2|LyeDk3f*5)k3T0bo+9N#-Jo', 'Tb4Unndt|W>A2|)UHSwLz^HB18=iYJ}R=qD@KlY(O~TNM|*c!}&d^<VbzWQaW9WfL`KLy5J*', 'I^gv!SUiIWD`QdX**y<D?B4EvqUYy|e?hmp5`VQS2@Jvef%WL0UH}-_sm-SaL@hmMzlM7P?b', '~`mZOb8p<lI`*Wp7Nt7k&$NK1(q{t%yn)s2Z0xiKlEn%-LSV>(!U|bxyzxH7(>n`Fd@HA0IQ', '?9C)qoAIuAaZI-7Jk&)@MIov9|N$33fGF53%&zhpj&w?fNgKL)~Y_`bYu8H^rR)wy7m0&3}u', 'F{1S`Pghlw=tv?d;ZXlA!<)@y~C=ZCr3n8Ga?ZrDZXW)Z^#?{jAJdl=ptV5EON2DVMGl^VK1', 'tF+$E)z`U>nDDyR3rSbrs|%Y+{M+{dqOsHVHEgV;aqz1S+<;H%P9hfL$?f!1`tL)JpO{rnOB', 'bt))IYUhMBb`eQ)?i%O6AcBUZ)d2Z$J5YVN5mQEA$M^D{c5gK0;>|j1e&k^wK%KE0O%fA%^B', 'c6d_knn0pHtA#jva(`z!lGrG!k5PxF(QZE<sRuNq+S4G2K+MNB?zWfj{n&y|4QRw4V<sXPFs', ')upC%y;!_gBb@a!<j%DQdQw_scNg5yB?&UyrtO2*Pkw%qg;M%Zd+R^y@amtGm0SH^B`H7Ah'], 'nonce': 'e8af33c48fba83910634c5949be408ef', 'mac': 'a28fc7a48f7f0e151897345f72ff32f0b15c69d877edbe1355271ed305d353a5', 'salt': '42a80c68cac253fdc622a04beb805806', 'parent': '18ec838477401b84', 'nested': []}, '4d8348c2619bc3ec': {'chunks': ['^DIZV<(A8O=hrQVO_d~wh@4XYk^*-@vlQu4)PVBk!Cp}@T=+5VI0uFxKv@pj?m4eefn1$X1t', 'm1aNKv6}G#FlQp5J}SGd78BkdRFUR&lV)F%HsS<f6Qx&tM+^UduKlivdjS*>Kv(2cKXxdTAe', '}36dXF<l2uP#CKh3A{C4CW&4Q4RA8oqbww?U=or&A90Z$*Pic(v3jpQ$91hU(Zwj`GYk#Kxk', 'Sf^7wtewi5YZ|nQh?DeSg(y|&*$db)_wcD)#pz@LSTaK&tLD1_mCt4pHsid@^NH1W5dFUUkY', 'KkfMWxBME9gZ@5v0TA?Gj%-78V1-7eEmQm>$Zk7KD4^U$$ELV{y&7?3IUQ+)2o!2o!vaQXC3', 'V+BH8hO=Q<Bw<-|'], 'nonce': '3d25c6a0ba3332ad3567cab11391069b', 'mac': '1e1710df3949b3a5981205961c16026f83220dbf4e009d6854f40680a6d66ef2', 'salt': 'f71275b5deae2cb93cf47926ea5d2076', 'parent': '18ec838477401b84', 'nested': []}, 'f238d86b2af968b4': {'chunks': ['aI=;-Dt_7FjNlmBlkVP)HPFrLXVf<b2=qozvF~VszE@+7Ku)#$?>51O4gQng6UqL;2TNS<<W', 'pK)H{5n}`YW5yR%0;&1XxL1x=tB(xnfvSG$lp*{Au^6M%FX>YTHW_Q1~y@P(STIRzgg&zEn|', 'ua)Am(x&~R!g>?ebyXlunO>zmc31t>I78b*oDaJTH?w;$C5Hg$)lUkmY+{Af0L2?%1Eu)P(r', '-pt=hbHY&(QFp6nWV-Bst^r|W5(>MPGqSZZ0?~-Ww)kKUyWlrwPUharMZfSqbF}#;X;+nBEk', 'Jrc8e{zbTfC}QsVp9`H{$MURm5Pp&LExof$JB@TWCNgywsi49wheycjIr;p?$3({Ir*NRh#r', '#d@LjqF3}BuOZ(-DZ44v^|}mCPV;VnDTpVo15<HY$}#69`3(cEU2WQ->VaIF=mB5@UyYDnC)', 'JNPz3`}{oC}fXXn+LJK`}L^BQ`Wt9ENYu<eE_B82>)`nIj2j(v7Vd$~oHo6K?!7qkSQ;s~GW', 'UH^8MH!2$RVZ1rv$`kunr9H>`v6L$w<*<1$2Vfm<qYNHs*Zi>2!D1qIRaXwykr@#h_1uYZ>B', 'N)xjgx*+&yzZ130ha)rKss{B-;74&VsbYhqo^`JGF~piDumhR8@-V=4tnd{7u+iFkYBAhfeF', 'baSDm;o;&1HJzk`c&9b`r$T78R{;<EVI;(q4kSWxbfXQcT+IXY)t%Z*vn@Z~!G=F*ZuH;k-Y', '&z&~|(2h7A^ecRcB&0*=In-_Iw~da3Q7q3f#N&fxS~>3xvMf-;TinbEbp#+J)-ZCi_k;W@Pc', 'J?#lE{T{uJ}M=@-6txd?Roay0Ljt)4VG)U)&iz0TziHa9hp0M1x$KtmvCrhYatI^Vc6sEF0#', 'R>G>e>OMg~h#1F}GMPWyR$L+7B^b@6zq-{w>hO#b|hYHr>9Slx5JeAh_cC@oUdT}AQ_?w`qf', 'ep&~n-Tx~2U_KvQy{*uvOshUon6>^I^_LIRe%{+)KLVqrj0Qs|Ff%j${OzCvFs)f##adY)p4', '18Qt%l5Oc{Ok^>)LAG4o?RTbv?Q2l^on`LTf1`wz^%E!7F}8C>WKbOdozP1%)%R#irTOe>3j', '%OH!>o~oY>SSA;6Z+WNa<N49~SKR;;1wdlTOxtfNLycw$e6e@YV9#QSJTxDHOLS|zVUZ$m?I', 'fH89(PQN|0Y^GJp{8Pk`_x>Fg9CmxInlm<hHOVITYz*z)*i#)DFFLZ`v&P!vxU5MjTj($E+`', 'WrN$3f_HD%ogd<yZa071%vb68KN!Scvw2bqD@0&<zp}#~%z82pVZx#Gg`q7O7B}B#$=<*J|{', '~gZN_}yEdoKFI6=HdC9iz%57h6Be@CdT!C*G)2UW5(oUV8&&dBeWXKaW2o7)`A<p_0Q4MUG&', 'zsOgZX4V}}*>TOg;W{0J3qX^SNHrWj*T{Gq$+e+U-wKOF(`Gnd-`0~zL{W|%NhlnuG?N7N8@', '*{{7K9PT<4c_Q?{^)Hy+7f6Nj=A$bpu7`!~!`y#?>>_dJb^r$9sLg@XeG}5%?M>mptF!7Cc-', 'M%u_De2_3^Yb?ntFkMutu8wM=Lv8`LR|#M%8vQhZ6PcdD*l53e5b2q^K0SxPHwmITw0S;C=b', 'wgN;_-u;3>LKg|an#xexQLVtNdA|CXK1*`$1-IWi)hx<;hxv%3~-+KG^cHB(or+n*$cPWe?P', 'nSkGec+2p^Tf?$^8Q-KSXvE9lV=$oL8c=tL&1?SFPLy8EPprl71qpdex9hgNqp8eva(@*opK', '8pcynz$SoeKg1)atT*dIS2;BBYGR9jG^KHC8~_O?3EJFVP7Nn@mD^&8xNcR+LWcY?Ds&83V;', '|8~_0<nG0p!SYQ#%vBxG=Ou)akn`Y`pQ0FcENrpUJym7O%s`P3%>P?7ghq$ebf6JChMnZYbr', 'qmb{ufgA#GvU?q$Btgur?FIdf!;{Q@sNSlid_`LJ;9Zdt@>UC_}i0N7#+@xsd@@>VL3X#7+q', 'k`N4$XD4y-!x41oxrPb%RLh`Ow1O-TyiuXU_6>;yJV=i)Ij!1C`!JN~tDJKMrXKF@NbNupt{', 'XKC=s|jnegqAWs;RhG_{#wPs$dn^x7aK`KexoT-xU><_o(7DCWkb-KNntHS1tqL38oMfcOmo', '*T^GK7xJ<TaBuC+-OIt%Op8(6^nCZS0}8MzMvK4fnr{xzy#?QZhoFm}lWs<0}S7!qr6`ONFe', 'Bu?b~u)m4yV^x~xmIND98tWswYM#?2SQ9}|DrjhkNtkdBJ9@Y8&mGVl6t_lAl==V9od-%(`)', 'ivNsoddc!m37vGk&FOqg%HkCk|P**(o)Flf?bI^@#KZdP3UA2@m+Ii$uj!ykWbhptdO@5(t~', '`qJ%qVU6i|-'], 'nonce': '50aa5233e3b9c148109bdef099e8c6bf', 'mac': 'a61fe99c72fc5ffbd6782d519d736d3b324865d797f189b81fc27782073dd3de', 'salt': 'af224367dbfccec1fd5bbc7000f96e64', 'parent': '18ec838477401b84', 'nested': []}, 'cd43bdb24678c14f': {'chunks': ['whD=d)>7^ld@(?0eInTi&zjy@CzdPvKuT|A4XycEx8_TI<@5i|K8bTRKFxvrBR!b{q}?dl%}', 'R;hopq=On|TYmkAR!kNQFkCz!<uPH4H_!F$@h~<_oZZ1iE>x2pfNp-YK==0b>p|QXPuBa1c*', 'K9!pX@G=j-t^%_rLico>N+ZO>oc(0}`rr%<j0b835X^+3atwl!Zmv;<<-}Okg{PFm6s0j847', 'gIl@-~i???Sx0gsP41Fcho}7tyC<!IbVsYxPiYjQ)hT>6Q5|1I<2o4^ct-Rv^WkQk1IDGjp~', 'M(z2GyL5#%Y}W{;&*G2p~CAXxMNq3T`D!Oc>oG*}@{n8(ozSxTk~Qg=Wlpeqc{U;aE9sxiV7', '8j}5rw2-2HN)-V=rk4-Z^(M4nMOFKUu(SF-)tEV16osv&ympuofEE}bhDo8`Ru8jR3Aw8f#B', '}}4KqpSJ_KRfmdwg3O%*;KeT<N-%+DaN@HKimVEbEOgN=(yM2BWHxDwNsU=79W%x3&L_|6JC', 'ONUKe|vEXHby=Vx#1)@}?&Buq!Jc=({<u;ad@j^VcE-o->cm*n3_?v(Wm``D#@y#4Y^T3au!', 'll-w-+cPqHs(!9d)*qQ<#`6!IUEAG)@BgLc-^kqT2DPtlh<X1)7RA|t+)6Ino~C|K$=y`Sfg', '?I(z`Ezj&qc+9Dy(orU%8f9mTjcrRT5Rr_s7?e{c;zw5NRC0P;ICD!G-V4yBHYl6q2JDoMh3', '-&!XBzqO<wD;dHQK2UfQz``z9yN}w+$Sq<#q&i%g6#&1epnM@y)cGt}Nk>@h-kk1@Kc90g'], 'nonce': 'e31d3d929a9b51739169c4741b8d0277', 'mac': '0d3a9d4f3b56ef6cf3293fc9daa971c423ecccd98caed38fd5a7e579d06d8546', 'salt': '7161fadd8bf808c2044eea1f052adf6c', 'parent': '18ec838477401b84', 'nested': []}, '3fe8522ad527251d': {'chunks': [';SdX`@SE5`PUW(UTck?uV$3+&8ky>+GQwr(nz+b^QJBD#Gs;Wa#z^-HXpk6fnt%EB{Q*3yv?', 't@YT6jLHf*6%t^|^FG2%OYs<tlc>BI3+k`TGe>ES^mng7$}tA>IZ@aoGL~FT4GVUC`=Ufr>5', 'oUNDGM9m3~g{q#T-p<=vwoHDP8O79s=DT6AzR+13A-wm<N&V%#9u7RV=_-l3RtIKi1$zoW=3', 'bR=U*Z?oScNL8PLALBjB%Q&hzTep&xC7<gG$2>9o5}OA2_iA_Fbj{q5}BzQ*M>H^3It8_0@v', '7>Ru5Ug{Hd4mjN{ZrXO|K$`E#SK6o$95TSYPMYo?QB%?Q*21U_W3p?vgg9MimU0)>sdpK{v@', 'z*yZ~w-G4+ksrT(S=BFl%cvgpd{`|@`aNswItl@v#YOxcB{adxk-DOFOGM9@TpY)}OQ{z7a3', '7AwZ{MQ>r70AhE3wt*WuI{?42+dLg8V4xXsS`pjk7McS5-|kGdPT2>sJ49?{C&UYzg##$&F0', 'xanp`B`-JdQ$#|xyK-P_Tr+MzmY6eWm85c8T5QdaV4*f(8>BJ%P_`eTepXyEMJNiaWdq!|V3', '7GNvcZ1fch!8yp{sM;~p|P=RK1JZzxuU?XE;H}84;UaclISp$0sq736))R*wqonF?;g-Y(RY', '==@SO!l8_daF5gg?yD@>!eF=Yb>=XRZFbue!^LJ%D{#c3WCta77>wlNXwpw|sl{*6~9fSD@O', '%7ozs>b_?pN@bL@phKpg=&TuZYtx_m1<oi4LSk|-H&!ue%lZr>(tXBxtC^Att0Vr8b1h_v@2', 'u|qJI6>I?n!KW?4CpY$RQxq!#+L4!O^$8Yo4H3ikUKX+vkJQ8sOzUTA>?5N#ane<=jo|N*6&', 'E+qw5cupq|%Z&4luRhR~rCI^%msv?u%ZS~gMs>GDq4xxDEsi!-3D9pV2yctG4KwK+WkW1-oc', 'D3mtNEVJ8L#ut5@;KtQMJr`!u)Uo}&TbiSB*HX&Y<zY;Vz6TEoa!;~5g2=bGWAL$fY(4r_rV', 'bA__58^x|>@<9V0VE7#23w#eRgohVU9Z5EJnEANP8nud{}NG~3drgkBJn@g%pZMz-klceI_K', '*NRNVRM`qeWOmAV7~5$iT_K8@IgpEamIFcQ(~T#Nf#pdI3nBpeB^8DV()2t|K_viHoRML{Cj', 'MbUTdU!M<f|L7U`+qenW7K%(rVERn$}E;r*BN%nh<Tj5}Ik^9mF}<gf{jLHKepJqE#z-BF~K', 'q+pc^z?p@99$lfNLAP-ShH*GWVBL^ka1vn!s7v6y$%U5a=O))8j#+y90+|_s_Z{E$N3N1Lr<', '&C`n*Ya*S45#8%#b;_v*sW@<vtIM<Nv|lPPkd{!JT|pTE;O+es|fzSP*%6X668RKsl{M=6%~', 'C^o<wF|0-9qsVlXd3=0D`5Ve`1lgQ_cr_U=XcgoSh3RP5Rp4fHNCi>RKc;Ph11WzSNaB#gm~', '8onTT6076-Y_NRors5Z-Nqkd?+R?Nef%F6f2*UbIpG+NkxP$L<aSwVkPX`20W9oB$etyu>PZ', '{k+sV%GdTPIv0%QpubbAG>F1?R1gPJTz{g(%1Y1jOQgbQ#$mJ|XjkBA|MmyJa?)!6yQpCeF9', 'pUG|sYgTs1V=v3Uyv@kf>168`%%JVi^15m~tSp>W(1}kZvz7Ln7#;C<}k+q#35Lwg&nMJ~<U', 'eXg%xNI+FVN^IpS%dE~1h8%&z7CgSGnxChXX%m4zw<h^l4&*2<)*Sytv#2-3p><@+clsc?PT', '#G&mUVfY0l5a!}7FFicxVGp5p}fIWmADfUOEAScyUO-WrF}%v07p)joy7BB;$e(h4X?3S|Db', 'O6KWXa7UluIp~#lX8bdz6gEG2a4LeZK0?~CV|4}l)4<`kZiLE6YOnOvJo&K~xdw_*'], 'nonce': 'a2ca218f72ca81846c7733724bddcf27', 'mac': '206260e259e0a8273cf6cfddd360edc157446f47cf624a9b5c789d78713104d5', 'salt': 'd9fb5980268618328ec3edab8f1fea92', 'parent': '18ec838477401b84', 'nested': []}, '7257fdeaa764f276': {'chunks': ['dI%UBh(TJvl0TX9Z<XqefcqhyEW*&u!L`Hqr>rkTu~W$*|9A@_i-&iZWp1(i9-VK|c67BT30', '`Mp_HP@aN4v{V^&RsQA3f~-==fueA@;mONAQt>_eE9w%%`a5aqS8ba5Yq_{c#=PW}LG63ggz', '4fxq#f#gH94)y&>iW51GfJYP-%*zQ1QxI?gD0jcjvRDrDa*J`LSUxW+qF&M;DOG?DE=u+XST', '2@LA-f#wZ'], 'nonce': '0103a9ab228a7c0ea65df4b726bc29ed', 'mac': '1e3ebcfba0866a522ffcca9ba3761fea94ddf49aae787dbd829abeaa81ef029d', 'salt': 'cc75dfe84ecf1cefc542a2ffbbd1e3c0', 'parent': '18ec838477401b84', 'nested': []}, 'c72020e05c78fce0': {'chunks': ['NI+>%d~SY)MlsTaP{Dgsyu<8iyGU*yH=v!6=Ul9_L)0#OE(oLz9Esl2_&1d2P)Nc!%=!``K5', 'GN5lq>JK#CkifcFPEKMe$;h&PTrXcY5`d>A-*rfDU^B@L)K}mkbAH+O*rIBa77nM@ybIgzyf', 'nUT;H~ytKFrcq|acVp*_0#m_gSyP8YJE99tA71forRA-~LVQ@QD018HYwkxpko<%$@1mnTXE', 'o{GD7`ex0TNl+J{`XE(#q;!pm1<ngX!&2QX4xh8K<kRTWLlM<aq%Jxk1cI^SnT#&P=&IXPb&', 'cp3DuyzPyNL`Q3<W-MDuKATq<T6WO-gf9`5m_85eb;2<@bv`)MGRmc=~oP}kCK6m!`iy<MpE', '#igZxN$$GzkV9DkQr$w#)FRcX$53}(rB}}<3yl2to8IWAp$doEbWM6DL*m?tT}lA>=B~ipA`', 'o{<Dk(Wx0+XPcB@4$q*(JnaTHKRT&S&Bs+O>Gxd5?1eT%NQ9X%2+`yegc?M_{N6RD=hFz`mO', 'NK-X{&z=e_6{vB($b1C$j!D8SeXL)k!Y+(4NI$Zmp(9v}$r4a2`%h6U8!jZRo#YD%>tGi}E@', 'P`1T$cF-0O+(ElhLt7YUc*V>DYpmMHL(mYj7$&o)ok=T6L}`MA7I7E)&x4c7uFXD>{=M=E<A', 'OfI$KJTlE-e<ZL}~l$R8J4smXxJ7vPf0a+HY|Hs<O9MEHFFEuv4JgMY*1RO?(1;1fLX@U3oF', 'ovcVr`~AA7wv`N9!A7q7<XY9Hn+V%-R-T077*2a;*#(p7%ey&_00k*{?9D9W)lC8a_m0}7c;', '*T0*@9a&j?(2+NnA&U*!>TcJ%GkjOm@X@eoy=Io>>8EIOjl>I%~Sct~y=R6~y;&ZGyo10d=^', 'vvcq<|2RAdh?p_lMvpRqUD;i62I})P>oHToY{L#@DK&!aN#S1;OQvuIOg%cTUw=m4s$5&>Ye', 'j=)$5h$y~nYru)IXV!`FOE78>#O57C?{h{%oU3LhxA`*27M-6%I_^K_7_3Zz#xtiqTrvb3W<', 'B+<h_Y{W+S@xHHJ{##=bX4!_K3W)Bb543<}SwyG(j62II(|;L`T*uXXqj?i;;knY6D@;H~ZV', 'd@;y}Xu;T-?KY|q#NB8ZQhy2|a)yd|Ta#~Tm@0>ZhC@NY+YzE3H-wHJv!Qv&Cc<m;hUhmaAi', 'l{iw1#8w9fSj7)v7on(@L#j!?YgL+eM5?4O!${yzFo5{yKc38=Mges{Q@h4fYEku~JdGSe)Q', 'v{1IxW9ir{1i9|N2tchS<!(H3)vahc34kjCBWMkYYLWaBXLD!Jow5`yTGOW<FJD*+@u({W{e', '^)`?yA{J{4QJ+&+@o?>paab2a(JdO$0f=_GUf-+g*dHdoaVOrDF@eRPr&{3JuL~BJTCGKvIk', 'q3P;jYyybo=<I9Zgc;6^>6mSu8Sj{vsTW@0!u44*;ECF%jIMa_2az%LAp&j7zjg*<ARxyn9e', '4VLy=>3!bS8uJVc_gMibXiJmUtyazBjY_APu{b9=bL%m^4Fl-Fe&f%<(udGJqb8l^LLWB1?V', '4SBwd4=hDRH&BgI!r2fhkN0aGoPu4i~swRO1oL=={o40}|XSv-<*>=M9@C(88{I8HA01jx`C', 'a0ei@*PwWZu%(2iI>J1kK(o=&xuug+i(^mCkmqrOXAw5%~`5`AQmPR_U6FSu%LP;0w8R2VHW', 'jVdnA%nvod8N`iA=*8=z94{%A9Dp0sr!b=ZmobD_#&jA-#29@fXl#l0#j$KD43cOGz_&f-*>', 'tko6wrX5{DeTg6q)OS*=B4a7M^o3S25!+c%X2MiC05yul@KIjYTPDdHD~gic!nXZiD<TFk<L', '>?F<jqYKOC#55XIV(SBNhI2E31dc5+2qRRw!qXIx^@>ESD6&`5TnkD&QOWo8<0L;ZRzbdGo|', 'TR+U8VY@p_M=tnL1H;c~t}IEaSm0HyKRFix*P4%e~%TqjrXGA#x#DZGZ2I6G01>Uc+l?7Na~', ';8XD@e05R|N`R1l`;@pvIj%X~GZ5@RWHU1Y7rIiF5I4*CQlLf_DoYVIBoVcjHeJFbiDn4UU=', ';C&TzGrU!(S9tFSvO#{P2$1>ErO$t&(N7^fv(>uF@|pzmj(yTE9t{|xmfBfwk<J7tpnXO*3%', 'DW1``V(!&G;93zW3yU98i%L=AJCL3HFiqZq)(-2)t9Or$M+o<m<z4|Sfeqt_*EYrmr+SNg1#', 'Eg&(?iKLbCUTTgPY!<IQyrkUA3S!>987dEYgl+3k9lfqgj@N8llAg$`Tgz(P4ET8FBa%PFE%', '<fk<nGwHgsPom^!ONA7F&K)k2`5Wj*X9zB+p8B_w0iHpXZHx@Xo4xxtf|ey!3dV3Tvc}AcHr', 'q<-K3R(QPdZA~l@cJQ*I3`)7pJqJTa5>vEgxzzV0rg}bM-R`gk*pThEpd;wnjWDaJUwsvj_>', 'Q;f)<+`WS5YP8ruSpp8NWKSZ6O_A4&7c4Ai^-VN=eG9$Vp48-mdV4|M__#etiLvs)=!})6UN', 'C8@>6~b3)=1IF_FMOj1Cz;Xy$Y%%YpRlv}3$nG$HK77lTOsrQXL{3R(wRFzuYBrR2=j04d?>', 'WDvw6dQ34tj1MOZ$EYpl(t>R$;5zk?G1}0R&3F97Bq=Xu$ifb6;~AD{A%yq7hTpYwsa$f^iw', 'dJgIrnmd;6KK&c1i>4J|YVa*}j2PH_xu|G&UG?pnDjlVD3I`maNjI?X|^5G=WN1PX>b42iw^', 'n{gqdxL`gygirinXQpiQo_hf7DJ$F!h-I~b1MxDEUU}8nQC8G8P{{&hZJ4TnIIa%`|Zk?Wme', '3GtwbSEtIi5RxKUpVF$ZnKwZ`gvBDE@hQYzeI?DBm52in7$S~umS-w3`3Gi3>Hol7Ni3=F^n', 'z$@jA1@$0dB{ghVxp&}Fj}iTL~|)&8L6GqhuKOnKkMJN0x36O>WI7NaPV^pz>N2+9endn(7D', 'ei2|lI283PRJH`7^NH7>Dy1wj@Th%w-3x(QIZC@|9}TRuZ>MBm=lEs-sUB%RRgSin%6Dq?M8', 'O>U>;hIr3Nh2kaTSk)Z2>){!K_Z=`T?AEzi;*TLEJV%d3Tqt-IQqtYDH$4nak3Lfa3ckd(cV', 'RJbW%F-aAas+qRWlSUUN#u>~IyO0~eCFyq4({JK3WFJOAj$vNYv{hIRcUZ2Wr{ngmDD}ska@', 'Ao|&S#r0hV#Zggf9O$7>725&$h{CI7P9svM^-ur)2C;JW_Z`*T}$kUcBQj^D)@(|b5+l&f&R', '*hycTgx&1s3BWA#$?c~%v1Rmgf93{woM`7AvSI}@iA5YF;i%@&6)-DT^i2BH!E0l^E-*ZOXo', '!-=77VDGTP3ej!+k8k{mOyM5yxWK`Y`3g`fCK9dx@(QDYh1;VK8DlFKhI*+TBhCsEd8TeAyq', ';&=H#Le7V2d1K9eOp)KXgX;<ShXia-_vxSh$K`=P2FHj|s_n(qT?kQf+eR5{3i;6;19i{91@', 'k`*m?7LYW<rpr3Qp=-nsZW@+#ch6GZ{2BQilxY=BMIuW^`6}fIajKYR7gobo#Psho3i3U}bv', '2}o~OLzmJp%r7(5Np#{+QT$9>*=S<<t&r6'], 'nonce': '7e15565f1083ea776a213ff272ca9aad', 'mac': 'ef5aa7041d425617e9b0bfc85b11f75e27bb32df231655d269a9f5fd5bf15c40', 'salt': '583686ab8ed573cf7279f976163b7672', 'parent': '18ec838477401b84', 'nested': []}, '18ec838477401b84': {'chunks': ['tGlm{!A5?9B9%_Qom3@(O0K6+G{*6>0#`s(Tb)NS7NG&Nyp>4+!_yBP^7`VYT=(eS+*T&ebR', '57A(r+Q>wm(@sY=d0IK!%fNKCY>9Kn4FV&;li24_-AiTMsF|hW#l$Q5jbOm)QG}-JQ84i&g{', 'UYK@`!-Q@ijP`&14QA|8IJ89!bD3y`*FzePU6HF7A-Rx@s0eb4^S|?%inJnBi#?<3vS9|Vyh', '<HP2VYG6hRg4UPg7Knb7mp)Nj&4e#hqXkV7@}ubd#5goJ@m}J5`zwrnyTz-U)biiz#$*^`$z', 'WBo!u0Q&)Oqf!Mnq_X_!9;POMoVMaW|A7~{Z<-Pmeb@RU5zp>EKJ;i9m6hyR9TN&#K<9VT`g', '=`rtRklG8>0$}ikEtqu=dAtA<I$`BNQWqcpFXXlh!M29ZF03eR4=y=l+0DKMSUV)={1x>*gp', '{s#rA!uZF~GExuM~QZ-zza@osoB;H(HA_EA59C2VzzF=sNLO+2umo?p>5f(Z6lrFyEVGA^%T', 'OT}mN-{<mQ%;g6>rAvj24SO^(S2h2C)e+|lqs70=+J?1DXdF}pVxnkbxoks|!wReLd7SnqsO', '=zjqB+zW1C9{Rcj96(+n*XTvqIkLNpS=SK^NfBiDO1yT|FrVhQZb&Ff%EgG;-;qcrP|!YQZ3', '4;u;)8ucC>fh3=gHv(PgzdCDCk-QKeq?EY;d3;mx8J^Q0>*x6*R#X$CyxFSmhSv6@#~JqFQI', '`nu<;P$#NYbjH4!#AKRH0SRHf4p+H_;XrE4`tTG5e#92Bm)YPsawju{So)YD=2BwcQ$}tfEI', 's%R+QIj-QKbp20n)9W#>E+$#C?Lu)>l`$)yCVIUbK%vKNO|C8V!f=Wr+Z_xE~(OP>C`dvngb', ')&MxwKuNm36qs_p`Is717{Yd8%F%9xhZrkO|XxD~OR-WItV-z+ZaV>OLZ}-zVVvGEp(Dm>bq', 'NJ#61mAU8y94*1SNOoi7U~z`@XwWDn&~_rwF~XsX@bJIlX>ianSDol1ntOmPHQ!l9xTWMGIj', 'Ip1go_v+Y0rD4@D@}2`g{wEN&0Wq~=+5EXmHb#|JY=a_8h>z;KHep4<u79rXiK%tx-5m0u|r', 'CtDBR+r~6PIPknK93}lDl;V%zP+hSrSa%k{<v=_bIGARl-#u*m_>|6wK#gY-fBvn8h`&e@k<', '+sB=qm&fbu<;$bOC(hHb(mKvv^`S&CwA2D5i}`nW+Gi&2CZ!Xyh5TY5<uh_2L8+qB_JYmmg#', 'atiAJMPZ=@Btn&5(qLa@&r7HGsF#+Zd_f&~EIO4^P#w)s9<bg;?L*abRm}vC`r!|@xL#NSgc', 'j#7w>OgQft|Ro2`bwOT(__YGKy|?DI*T6cY___nBts7m(!r}2c0(ZvG&E28Tmz+&#}hfWNx;', 'j~6Dn&y*`WC`-eou`llmyT`zh`hpM>0>>+S;>QxiRlP|FK0H{W+5aTF(QFn>8!u?;z}PO`51', 'Eul^9@r{Mww@J<XA%{}aKrQ2RJY9;KN`JMmw&8oE^K(74?OkyL5mHC;AFtS4LXJ0+ZR=G8Uw', 'Wc_LZvj-hiY6-O7Gu4KiEuv6SVF%(51<TC?puT`u}Xr=`teKBkiSyI1;W1(xtQRke8b*;4Vj', 'N0HAlJDAg6%s=Rwop$Eo~8CA<CxRJ=$oO8w-IJ4+)%C&;Q%v5==+(7C92tj)zVKHs~?i!K;C', '7{07IuT3@{o(R`O}!Xl+W@{-Z+#ZY3e3Td(|yGDj0kEx5p~Fy#pp4kmry@Fg}A}OcRWwq2V!', '!46sFK{msww9j8LxL'], 'nonce': 'c2ed91794d96c49acec7cd2a789c01b6', 'mac': '42d3763acf31614970435c08d0ea65ab7cb0d0be021c045d1d7854f0b54e31d1', 'salt': '515df88d09c303432c13163b3a1dc142', 'parent': None, 'nested': ['3bf1604f79cee1d1', '77cea0907ca30c7a', '19d03d0ffec38ece', '27104669597550c4', 'b9357071749c118f', 'b825e40cce7d032a', '9f9cca9c0df4f897', '0a4f10147feb7a41', '900341cfbfcd1a7b', '7443ba4dfcfe84f6', '4d8348c2619bc3ec', 'f238d86b2af968b4', 'cd43bdb24678c14f', '3fe8522ad527251d', '7257fdeaa764f276', 'c72020e05c78fce0']}, '270ffa7b37b87d5f': {'chunks': ['hZ;on`m*b5Z8l0S^r6HJbn7a@&F7GMIA-176|W)SGy+>DFd)eu!BM79JTj7PqDF{WT70FwTc', '$pqZNlD~hg%`M9tq<1b@E@Cp`_AS3Cv=)Gt`pcH`b~+A8^H_PvRWz#>5i5h)~sk1#t_ooMFq', 'z@SUU!2(NR1J(Uaj!)kGP7rs)t`RPyCXn8^m%|dd$q_^r@zmolwJKH#95f7z;4-Q#D+m`U){', 'GSA5>L!7wDxLQgzo1^f1xD_;s)DG3Qh`>)R)D$+R|oRQZH!G*r8<$2>j|mPjC2P;wz5@@vUZ', '&uOZt7bL~7>&FtZGa)|-7q6oF2N537yULUPi(T4-_#COz|kB?A`C6DMb|Y=&4zs<frEmHsm5', 'dGyd0cPb8>{a%|VB2!0Y?DS^E?tN1#`B&~U0NW<TV|sGvzpKLgHf<j>>QUI8d^I)WAIas|!B', 'TYoR7+kF=d?5_AZ=WobHA0HS$sqaa2}jJir=n-S|L-SP5jC}IlBpO@371go<p(2N)=C7O;a-', 'W1{$`~=N|9%_K*HSm;@86meoOj>ovWsI+WsXZ0(_83=h1{uX{vRftlR_akum#7F;lO8WA&Lx', 'j^I2k8kom0ozJ<Y<RHPRI96o;`ABp7I#)Gn)e}yIw&+w-D;mFg(C-odpIx6+<KxxEU70d$0x', 't;xt#Ta?l!FVaJSN?h6U)X$CI@lJ+!%VzuU<A'], 'nonce': 'd7c8b2066ab15099f9226c2b16f92b1a', 'mac': '1b28ed169ed21cf0dd790a6fe87730cfb354a46b94f382db9cd1116660793435', 'salt': '3db69ffe7835a4d1e7e5f7ac61054cb5'}}
 _s=_sl_db.get(_sid)
 if _s is None:
  if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f408db325ec397142a0eb572808e59c6912ee701668eb1132414b9268d8359c09c2ee7146ec3a01d2208f46288995197'), _sid)
  _sys.exit(4)
 _salt=bytes.fromhex(_s["salt"])
 _sk=_hm.new(bytes(_hayolodecoder57),_salt+_sid.encode(),_hl.sha256).digest()
 _ct=_b64.b85decode("".join(_s["chunks"]))
 _raw=_coreshield25(_ct,_sk,bytes.fromhex(_s["nonce"]),_s["mac"],_sid.encode())
 _skb=bytearray(_sk)
 try:
  import ctypes as _cw;_cw.memset((_cw.c_char*len(_skb)).from_buffer(_skb),0,len(_skb))
 except:pass
 del _sk,_ct,_skb;_gc.collect()
 _comp=bytearray(_lx.decompress(_raw))
 _co,_=(_bangkocak95)(bytearray(_comp),4)
 try:
  import ctypes as _cw2;_cw2.memset((_cw2.c_char*len(_comp)).from_buffer(_comp),0,len(_comp))
 except:
  for _p in [0xFF,0x00,0xAA,0x55]:
   for _i in range(len(_comp)):_comp[_i]=_p
 del _comp;_gc.collect()
 return _co
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d0eb41185ad64eaca973fdfe03c02139c3870a3c0ae169c98f56cad824eb5525c3b7142a0eb562809948ccc529e61071c3a01d2313fb638dcada2d256ac13e'))
def _sigmalayer34():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec387102019fe6f878d18f9d438e3007bcdea56'))
 _sc=0
 _tp=[_mimpikamu17('17c9d03eef5a6782b0196a19fa6bc79e5ddfdc3ff6'),_mimpikamu17('17c9d03eef5a6782b0196a19fa6bc79e5ddfdc3ff65a658aa81d3655e0759b'),_mimpikamu17('17c9d03eef5a6782b0196a19fa6bc79e5ddfdc3ff65a658aa81d3655e0759bc55ac4df65fe0c778bab1676')]
 any(_os.path.exists(_p) for _p in _tp) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop","ro.product.manufacturer"],capture_output=True,text=True,timeout=2)
  _r.returncode==0 and _r.stdout.strip() and (_sc:=_sc+1)
 except:pass
 try:
  _mimpikamu17('5bc2dc64fa10718eb100') in (_os.environ.get("PREFIX","") or "") and (_sc:=_sc+2)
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
  any(_c in _ctx for _c in [_gilabener75('7f7ea8b535ef81aa95faad1cb9'),_gilabener75('7a7cbdb326f387a2aec4bc1c'),_gilabener75('6b60ac983ae592a085c0')]) and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3901d3717e07ec9995bc2c32fb4'), _sc)
 _sc<4 and (print('[ ERROR ] Aplikasi ini hanya bisa dijalankan di Termux (Android).'),_sys.exit(1))
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3901d3717e07ed3ca77e6'))
def _vaultshift92():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec387102019fe6f878d18e8dc3fe214778cb6566b54'))
 _sc=0
 _ep=[_mimpikamu17('17c9d43ca1066c80af1d3155e463849f67ddd83aeb'),_mimpikamu17('17c9d43ca1126c8fa01e2c09fd59998348c8'),_mimpikamu17('17c9d43ca103618cbc1f301fe672')]
 any(_os.path.exists(_p) for _p in _ep) and (_sc:=_sc+3)
 try:
  _r=_sp.run(["getprop",_gilabener75('787ff2ac25ee9baa9d8bbd09a43a')],capture_output=True,text=True,timeout=2)
  "1" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/cpuinfo"],capture_output=True,text=True,timeout=2)
  any(_e in _r.stdout.lower() for _e in [_gilabener75('6d7fb0a326f586a7'),_gilabener75('7871b2a428e9')]) and (_sc:=_sc+3)
 except:pass
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec381153016f472869818ded225fc1039'), _sc)
 _sc>=5 and (print('[ ERROR ] Emulator terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec381153016f4728698028dfe01'))
def _driftkey28():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec387102019fe6f878d18ffde25fa5b2dcd'))
 _sc=0
 _su=[_mimpikamu17('17dec839fa106ecca6112b55e673'),_mimpikamu17('17dec839fa106eccbc1a2c14ba759c'),_mimpikamu17('17ded323e05a7096'),_mimpikamu17('17dec465ec1c6dccb70d')]
 _mg=[_mimpikamu17('17c9d03eef5a6287a657281bf26f9a81'),_mimpikamu17('17c9d03eef5a6287a6572e09e0'),_mimpikamu17('17c9d03eef5a6287a657240a'),_mimpikamu17('17c9d03eef5a6287a6572815f173858f4b')]
 any(_os.path.exists(_p) for _p in _su) and (_sc:=_sc+2)
 any(_os.path.exists(_p) for _p in _mg) and (_sc:=_sc+2)
 try:
  _r=_sp.run(["su","-c","id"],capture_output=True,text=True,timeout=3)
  "uid=0" in _r.stdout and (_sc:=_sc+3)
 except:pass
 try:
  _r=_sp.run(["getprop",_gilabener75('787ff2a535f599abdfd1ad0bba')],capture_output=True,text=True,timeout=2)
  _gilabener75('7e75afb36df790b682') in _r.stdout.lower() and (_sc:=_sc+1)
 except:pass
 try:
  _r=_sp.run(["ps","-A"],capture_output=True,text=True,timeout=2)
  _pout=_r.stdout.lower()
  any(_m in _pout for _m in [_gilabener75('6771bbae33f791'),_gilabener75('6163a9a3'),_gilabener75('7069bbae33f7')]) and (_sc:=_sc+2)
 except:pass
 try:
  _r=_sp.run(["getprop",_gilabener75('787ff2a52ff381e187c0be05af26fb53687fb3b333e894bb94')],capture_output=True,text=True,timeout=2)
  _vb=_r.stdout.strip().lower()
  _vb and _vb!=_gilabener75('6d62b9a22e') and (_sc:=_sc+2)
 except:pass
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec396172a0eb5758a854ac88b'), _sc)
 _sc>=4 and (print('[ ERROR ] Perangkat ter-root terdeteksi. Akses ditolak.'),_sys.exit(1))
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec396172a0eaf26a6a1'))
def _coreshift18():
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec387102019fe6f878d18ebc323ea142ca4803a6a29e17488895d839f64'))
 _sc=0
 try:
  _r=_sp.run(["ps","aux"],capture_output=True,text=True,timeout=2)
  _bad=[_udahsabar36('7f307f0d70'),_udahsabar36('7e2674'),_udahsabar36('6a3664087215'),_udahsabar36('753664087215'),_udahsabar36('76207c0c72044071c2'),"lldb","r2"]
  any(_b in _r.stdout.lower() for _b in _bad) and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/status"],capture_output=True,text=True,timeout=2)
  for _ln in _r.stdout.splitlines():
   if _udahsabar36('4d30770a74027977c8') in _ln:
    int(_ln.split(":")[-1].strip())!=0 and (_sc:=_sc+5)
 except:pass
 try:
  _r=_sp.run(["cat","/proc/self/maps"],capture_output=True,text=True,timeout=2)
  _udahsabar36('7f307f0d70') in _r.stdout.lower() and (_sc:=_sc+5)
 except:pass
 try:
  for _fd in _os.listdir("/proc/self/fd"):
   try:_udahsabar36('7f307f0d70') in _os.readlink(f"/proc/self/fd/{_fd}").lower() and (_sc:=_sc+5)
   except:pass
 except:pass
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3820a2c1ef4269a8957dfd470'), _sc)
 _sc>=5 and (print('[ ERROR ] Debugger terdeteksi. Akses ditolak.'),_sys.exit(2))
 if _DEBUG: print(_mimpikamu17('63e9f408db325ec3820a2c1ef43cc9a573'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d7eb41185ad64eaca973fdfe03c02139c38f1d3c19fd67808418dfd429e11b7097b60d260efc6987cada2d256add2142b190'))
_layerthree16()
_nulldrift18()
_cipherwall24()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d6eb41185ad64eaca973fdfe03c02139c38d16311ff274809e418dd222eb166890e40e0455e344c69c7b8d53ca1a554ca8'))
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d5eb41185ad64eaca973fdfe03c02139c38116335af66e8c89538dea38e11a77bee49ac5eeb555bdab6af9'))
_driftkey28()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d5eb41185ad64eaca973fdfe03c02139c38116335af66e8c89538dea2cfc1c67829958a7fa0126babe79ffe5'))
_coreshift18()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d5eb41185ad64eaca973fdfe03c02139c38116335af66e8c89538dea2fe3006f82b0173727b5e4697e18fee50bdc21'))
_vaultshift92()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d5eb41185ad64eaca973fdfe03c02139c38116335af66e8c89538dea3eeb076e96bc2565981592c9b96cece31e'))
_sigmalayer34()
if _os.environ.get("OBF_DEBUG","0")=="1": print(_mimpikamu17('63e9f30dd35558d5eb41185ad64eaca973fdfe03c02139c38514295af0689fca5bc5d429e506230144ec6535de'))
def _yoibroo21(_ns):
 [_ns.update({"_x"+str(_rd.randint(1000,9999)):_rd.randint(0,0xFFFFFFFF)}) for _ in range(12)]
def _goodjobs25():
 try:
  _d=[k for k in list(_sys.modules.keys()) if any(x in k for x in ["_obf","_enc","_ldr"])]
  [_sys.modules.__delitem__(k) for k in _d if k in _sys.modules]
 except:pass
 _gc.collect()
def _kagakbisa22(_fk,_bk):
 global _hayolodecoder57
 _DEBUG = _os.environ.get("OBF_DEBUG", "0") == "1"
 if _DEBUG: print(_mimpikamu17('63e9f30dd35558d4eb41185ad64eaca973fdfe03c02139c38817241ef074c9994cccc33eae978377e4132003b5628c9851dbd03ee71a6d'))
 _hayolodecoder57 = _shiftbyte24(_bk)
 if _DEBUG: print(_mimpikamu17('63e9f30dd35558d4eb41185ad64eaca973fdfe03c02139c3811e231ff672809c5d8dda2ff7556786b611331ff1260b6aac8dfe01'))
 _rck_ok = _phantomvault48()
 if _DEBUG: print(_mimpikamu17('63e9f30dd35558d4eb41185ad64eaca973fdfe03c02139c3960d2b0efc6b8cca4ac8d222eb1668c3a0172b1fb9268a865dccdf77'), _rck_ok)
 _siapasih17()
 if _DEBUG: print(_mimpikamu17('63e9f30dd35558d4eb41185ad64eaca973fdfe03c02139c3941d3713fa62808918c0de24e7016c91e40c2d08f0678dcada2d256add2142b1903d01'))
 _root_id='18ec838477401b84'
 _decoy_id='270ffa7b37b87d5f'
 try:
  if not _rck_ok: raise SystemExit(2)
  if _DEBUG: print(_mimpikamu17('63e9f30dd35558dbeb41185ad64eaca973fdfe03c02139c38011360af4728a8251c3d66afc1a6c97e40b2915e1260b6aac8de21ecf2757'))
  _obj=_bytemagic82(_root_id)
  if _DEBUG: print(_mimpikamu17('63e9f30dd35558dbeb41185ad64eaca973fdfe03c02139c397142a0eb562809948ccc529e655e16350580a31b926998b41c1de2bea55708aa508651efc6382995dc6c439e7'))
 except SystemExit:
  if _DEBUG: print(_mimpikamu17('63e9f30dd355508fab0c651be66a80ca5fccd62be2592387ad192857f16f888718cfd438ef196a8be413205af1638a8541839f64'))
  _dk=_hm.new(bytes(_bk),b"decoy_fixed_key",_hl.sha256).digest()
  _hayolodecoder57=bytearray(_dk)
  _obj=_bytemagic82(_decoy_id)
 del _root_id,_decoy_id;_gc.collect()
 _ns={"__name__":"__main__","__file__":__file__,"__builtins__":_bi,"__spec__":None,"secure_fetch":_mauapacil80}
 if _DEBUG: print(_mimpikamu17('63e9f30dd35558daeb41185ad64eaca973fdfe03c02139c381002019e07280845f8dc12bf7196c82a058a7fa0126838353cc9129fc14708be40b200ef06a888218c4df23ae482390a11f231be06a9dca5cc4913aef0c6f8ca51c'))
 _shadowexec69(_obj,_ns)
 _yoibroo21(_ns)
 _goodjobs25()
try:
 _kagakbisa22(_ngocuyen21,_hayolodecoder57)
 _xencode71(_ngocuyen21)
 _xencode71(_hayolodecoder57)
 try:
  import ctypes as _cw3
  if isinstance(_ngocuyen21, bytearray) and len(_ngocuyen21) > 0:
   _cw3.memset((_cw3.c_char*len(_ngocuyen21)).from_buffer(_ngocuyen21),0,len(_ngocuyen21))
  if isinstance(_hayolodecoder57, bytearray) and len(_hayolodecoder57) > 0:
   _cw3.memset((_cw3.c_char*len(_hayolodecoder57)).from_buffer(_hayolodecoder57),0,len(_hayolodecoder57))
 except:pass
 del _ngocuyen21,_hayolodecoder57;_gc.collect()
except SystemExit as _e:_sys.exit(_e.code)
except Exception as _e:
 if _os.environ.get("OBF_DEBUG","0")=="1":
  import traceback
  print("="*55)
  print(_mimpikamu17('63e9f30dd35546bb873d152edc49a7ca6ce8e31ecf3b44a885287f'))
  print(f"  Type : {type(_e).__name__}")
  print(f"  Value: {_e}")
  traceback.print_exc()
  print("="*55)
  print(_mimpikamu17('63e9f30dd355498aaf196519e7679a8218fef408cb3956aee4237c55ac5bc9d718c0d039ef19628be4083715e16382995182dd25ef116691'))
  print(_mimpikamu17('63e9f30dd355498aaf196519e7679a8218fef419db3142abe4237c55ac5bc9d718c0d039ef19628be41c2c5ae567908657ccd565fd16718ab40c651be66a80'))
  print(_mimpikamu17('63e9f30dd355568db00d2e5ae6638e8c59d8dd3eb4557382b70c2c11f468c99e51c9d021ae146782e40c2a15f926808452c8da39e7556288b01123'))
 _sys.exit(9)

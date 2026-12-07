"""Recover official abs identity/version/date for contribution-calibrated leads."""
import concurrent.futures, pathlib, urllib.request
P=pathlib.Path(__file__).parent
IDS='27378 27379 27443 27474 27483 27527 27537 27538 27596 27608 27617 27627 27634 27644 27646 27660 27663 27677 27684 27687 27696 27705 27709 27731 27732 27739 27748 27755 27757 27760 27766 27785 27786 27793 27814 27826 27828 27864 27866 27871 27872 27876 27884'.split()
def fetch(id):
 f=P/f'SUP_ABS_2606.{id}_20261106.html'
 if f.exists():return
 try:
  with urllib.request.urlopen('https://arxiv.org/abs/2606.'+id,timeout=45) as r:b=r.read()
  f.write_bytes(b)
  print(id,len(b),flush=True)
 except Exception as e:print(id,type(e).__name__,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:list(ex.map(fetch,IDS))

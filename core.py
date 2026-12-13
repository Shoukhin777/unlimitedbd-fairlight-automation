# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def current_project(app):
    pm=app.GetProjectManager()
    p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no project")
    return p
def scalar(x,lo,hi):
    if type(x) not in (int,float) or not math.isfinite(x) or not lo<=x<=hi:raise ValueError("invalid decibel value")
    return float(x)
def run(d):
    ceiling=scalar(d["peak_ceiling_dbfs"],-20,0);out=[];seen=set();amplitudes=[]
    for x in rows(d["tracks"],64):
        i=integer(x["index"],1,64);role=x["role"];g=scalar(x["gain_db"],-60,12);peak=scalar(x["peak_dbfs"],-120,0)
        if i in seen or role not in ("narration","music","effects","ambience"):raise ValueError("invalid track")
        seen.add(i);adjusted=peak+g;amplitudes.append(10**(adjusted/20))
        out.append({"index":i,"role":role,"estimated_peak_dbfs":adjusted,"over_ceiling":adjusted>ceiling})
    worst=20*math.log10(sum(amplitudes)) if amplitudes else None
    return {"tracks":out,"conservative_sum_peak_dbfs":worst,"review_required":worst is None or worst>ceiling,"loudness_verified":False}
def inspect(app):
    p=current_project(app);t=p.GetCurrentTimeline()
    if not t:raise RuntimeError("no timeline")
    count=integer(t.GetTrackCount("audio"),0,64);out=[]
    for i in range(1,count+1):
        items=t.GetItemListInTrack("audio",i)
        if not isinstance(items,list) or len(items)>10000:raise ValueError("track inventory unavailable")
        out.append({"index":i,"item_count":len(items)})
    return {"audio_track_count":count,"tracks":out,"loudness_verified":False}

# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import subprocess,wave
def run(d):
    seen=set();out=[]
    for s in rows(d["segments"],100):
        i=ident(s["id"]);t=text(s["text"],1000);p=num(s["pause_ms"],0,5000)
        if i in seen or "\n" in t or "\r" in t:raise ValueError("invalid segment")
        seen.add(i);out.append({"id":i,"text":t,"pause_ms":p})
    if not out or sum(len(x["text"]) for x in out)>20000:raise ValueError("text budget")
    return {"segments":out,"total_characters":sum(len(x["text"]) for x in out)}
def synthesize(d,executable,model,output):
    plan=run(d);exe=Path(executable).resolve(strict=True);m=Path(model).resolve(strict=True);out=Path(output).resolve()
    if not exe.is_file() or exe.name.lower() not in ("piper","piper.exe") or m.suffix.lower()!=".onnx" or not m.is_file():raise ValueError("trusted Piper and model required")
    out.mkdir(exist_ok=False);report=[]
    for i,s in enumerate(plan["segments"]):
        target=out/f"segment-{i+1:03}.wav"
        subprocess.run([str(exe),"--model",str(m),"--output_file",str(target)],input=s["text"]+"\n",text=True,encoding="utf-8",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True,timeout=60)
        with wave.open(str(target),"rb") as w:
            if w.getnframes()<1 or w.getnchannels() not in (1,2) or w.getsampwidth()!=2 or not 8000<=w.getframerate()<=96000:raise ValueError("invalid PCM output")
            report.append({"id":s["id"],"file":target.name,"frames":w.getnframes(),"sample_rate":w.getframerate(),"pause_ms":s["pause_ms"]})
    return {"segments":report}

import json,sys,glob
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
out={}
for f in sorted(glob.glob("vo/DB_*.mp3")):
    segs,_=m.transcribe(f,language="hi",vad_filter=True,beam_size=1)
    out[f]=[(round(s.start,2),round(s.end,2),s.text.strip()) for s in segs]
    print(f,len(out[f]),flush=True)
    for a,b,x in out[f]: print("SEG",f[-8:-4],a,b,x,flush=True)
json.dump(out,open("asr.json","w"),ensure_ascii=False,indent=0)

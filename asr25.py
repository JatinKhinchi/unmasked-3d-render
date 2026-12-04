import json,sys
from faster_whisper import WhisperModel
f=sys.argv[1]
P="रावलपिंडी, पारुलकर, ग्रेवाल, हरीश सिंहजी, जाफ़ा, कामत, चाटी, कुरुविला, लंडी कोटल, लंडी ख़ाना, पेशावर, जमरूद, तोरख़म, उस्मान हामिद, भारतीय वायुसेना, पाकिस्तान।"
m=WhisperModel("medium",device="cpu",compute_type="int8")
segs,_=m.transcribe(f,language="hi",vad_filter=False,beam_size=1,word_timestamps=True,initial_prompt=P,condition_on_previous_text=False)
out=[]
for s in segs:
    out.append({"s":round(s.start,2),"e":round(s.end,2),"t":s.text.strip(),"w":[(round(w.start,2),round(w.end,2),w.word) for w in s.words]})
    print("SEG",out[-1]["s"],out[-1]["e"],out[-1]["t"],flush=True)
json.dump(out,open(f.split('/')[-1].replace('.mp3','.json'),"w"),ensure_ascii=False)

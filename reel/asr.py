from faster_whisper import WhisperModel
P="24 नवंबर 1971। एक आदमी ने सिर्फ़ 20 डॉलर का टिकट ख़रीदा, और कुछ ही घंटों में 200,000 डॉलर लेकर 10,000 फ़ीट की ऊँचाई से जहाज़ से कूद गया। जहाज़ था Northwest Orient Flight 305। पर्ची, ब्रीफ़केस, बम, पैराशूट, Seattle, कॉकपिट, पायलट, FBI, केबिन, क्लिप-ऑन टाई, UnMasked।"
for name in ["medium","small"]:
    m=WhisperModel(name,device="cpu",compute_type="int8")
    segs,_=m.transcribe("reel/vo.mp3",language="hi",vad_filter=False,beam_size=5,word_timestamps=True,initial_prompt=P,condition_on_previous_text=False)
    for s in segs:
        print(name,"SEG",round(s.start,2),round(s.end,2),s.text.strip(),flush=True)
        for w in s.words: print(name,"W",round(w.start,2),round(w.end,2),w.word,flush=True)

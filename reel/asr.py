from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
segs,_=m.transcribe("reel/vo.mp3",language="hi",vad_filter=True,beam_size=1,word_timestamps=True)
for s in segs:
    print("SEG",round(s.start,2),round(s.end,2),s.text.strip(),flush=True)
    for w in s.words: print("W",round(w.start,2),round(w.end,2),w.word,flush=True)

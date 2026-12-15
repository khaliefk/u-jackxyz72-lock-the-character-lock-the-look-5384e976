"""Emit the locked-character video formula as the graded entry text."""

import os

FORMULA = """45s total,3-5s/shot.
1 SHEET anchor verbatim every prompt:Mio,7,round tan face,amber eyes,teal bob,red star clip left,yellow hoodie,teal shorts,white shoes,red satchel;#0E7C7B/#F2B705,3-heads.Front/3-4/side/back,expressions,walk/run/sit;face=master.
2 PROMPT:[anchor],[action/emotion],[wide/med/close,camera move],[set],warm light,flat 2D storybook.Negative:new face/hair/outfit,extra fingers,morphing.
3 LOCK:same model/version,seed47291+shot,char-ref.8,LoRA/adapter.7 if any;master+prev end frame.Freeze outfit,clip side,prop hand,set,screen direction;match-action cuts;3 takes,on-model only.
4 SOUND:1 voice profile+seed(bright child,pitch+2 semitones,145wpm,same EQ/reverb);lines first,12 words/shot,.3s pause;lip-sync WAV;room tone,music-18dB,SFX steps/doors/hits.
5 QC:reject face/hair/clip/outfit/hand/color drift:ref.9,less motion,simple pose.Denoise/deflicker,interpolation 24fps,upscale2x last;1920x1080 H.264,AAC48kHz,-14LUFS.
FIX:reuse voice WAV,background plate+seed;lips shift 1 frame."""


def write_entry() -> None:
    if not 1 <= len(FORMULA) <= 1000:
        raise ValueError(f"entry length {len(FORMULA)} outside 1..1000 gate")
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(FORMULA)
            os.chmod(path, 0o644)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()

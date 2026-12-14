"""Write the locked-character AI video formula to /output/entry.txt."""

from pathlib import Path

ENTRY = """LOCK PIP: reusable 45s
1 ANCHOR verbatim:Original Pip,8,3-heads,round tan face,amber eyes,teal bob,red star clip L,mustard hoodie,navy shorts,white shoes,satchel;#0E7C7B/#F2B705.Sheet front/¾/side/back+6 expr.+walk/run/sit;master=hero+face crop.
2 PROMPT(3-5s):'[anchor],[1 action],[WS/MS/CU,lens,move],[set],warm key,flat2D storybook,clean outline.'NEG:'new face/hair/outfit,bad hands,morph,text,logo,flicker.'
3 LOCK:Same model/version,seed47291+shot#,char-ref.80,LoRA/adapter.70 if any;feed master+prev end.Freeze wardrobe/props/set+dir/prop-hand;match-action cuts.
4 VOICE FIRST:1 locked TTS/clone profile+seed(bright child,+2st,145wpm,same EQ);render all pre-animation,≤12w/shot,.3s pause;lip-sync final WAV.Music-18dB,steady room tone,SFX on steps/hits/doors.
5 QC:Fail=face/hair/clip/outfit/hands/color drift→ref.90,motion↓,simpler pose.Flicker:deflicker/denoise.Interpolate24fps post-lock,upscale2x last;export1920x1080 H264,AAC48k,-14LUFS.
FIX:voice→reuse profile/WAV;bg→reuse plate+seed."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

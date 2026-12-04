#!/usr/bin/env python3
import asyncio, pathlib, subprocess, tempfile
import edge_tts

ROOT=pathlib.Path(__file__).resolve().parents[1]
TEXT=ROOT/"projects/salon-startup/narration-hi.txt"
OUT=ROOT/"remotion-composer/public/salon-hindi-voice.mp3"

async def main():
    paragraphs=[p.strip() for p in TEXT.read_text(encoding="utf-8").split("\\n\\n") if p.strip()]
    with tempfile.TemporaryDirectory(prefix="salon-tts-") as tmpdir:
        tmp=pathlib.Path(tmpdir)
        files=[]
        for i, paragraph in enumerate(paragraphs):
            target=tmp/f"part-{i:03d}.mp3"
            await edge_tts.Communicate(paragraph, voice="hi-IN-MadhurNeural", rate="-7%", volume="+0%", pitch="+0Hz").save(str(target))
            files.append(target)
        silence=tmp/"pause.mp3"
        subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","0.35","-c:a","libmp3lame","-b:a","64k",str(silence)],check=True)
        listing=tmp/"concat.txt"
        lines=[]
        for f in files:
            lines.extend([f"file '{f}'",f"file '{silence}'"])
        listing.write_text("\\n".join(lines)+"\\n",encoding="utf-8")
        OUT.parent.mkdir(parents=True,exist_ok=True)
        subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(listing),"-c:a","libmp3lame","-b:a","128k",str(OUT)],check=True)
asyncio.run(main())
print(f"Generated Hindi narration: {OUT} ({OUT.stat().st_size} bytes)")

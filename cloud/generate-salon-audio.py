#!/usr/bin/env python3
import asyncio, pathlib, subprocess, sys
import edge_tts

ROOT=pathlib.Path(__file__).resolve().parents[1]
TEXT=ROOT/"projects/salon-startup/narration-hi.txt"
OUT=ROOT/"remotion-composer/public/salon-hindi-voice.mp3"
OUT.parent.mkdir(parents=True,exist_ok=True)
async def main():
    text=TEXT.read_text(encoding="utf-8").strip()
    communicate=edge_tts.Communicate(text, voice="hi-IN-MadhurNeural", rate="-7%", volume="+0%", pitch="+0Hz")
    await communicate.save(str(OUT))
asyncio.run(main())
print(f"Generated Hindi narration: {OUT} ({OUT.stat().st_size} bytes)")

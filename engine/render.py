#!/usr/bin/env python3
"""Render a NEXORA Reels video from a script.json.

    python3 engine/render.py posts/2026-12-14/script.json

Writes video.mp4 (1080x1920, 30 fps, H.264, silent AAC track) and cover.jpg
next to the script. Each scene is encoded to its own file first, then joined
with the concat demuxer, so one scene can be re-rendered without the others.
"""
import json, os, subprocess, sys, tempfile, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

FPS = 30
W, H = 1080, 1920
ENGINE = Path(__file__).resolve().parent
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]


def main(script_path, only=None):
    script_path = Path(script_path).resolve()
    out_dir = script_path.parent
    data = json.loads(script_path.read_text())
    scenes = data['scenes']
    tmp = Path(tempfile.mkdtemp(prefix='nx_'))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H})
        errors = []
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.goto((ENGINE / 'player.html').as_uri())
        pg.evaluate('document.fonts.ready')
        total = pg.evaluate('(s) => window.load(s)', scenes)
        pg.wait_for_timeout(300)
        if errors:
            raise SystemExit('player error: ' + '; '.join(errors))
        start = 0.0
        parts = []
        for i, s in enumerate(scenes):
            dst = tmp / f'scene{i:02d}.mp4'
            parts.append(dst)
            n = round(s['dur'] * FPS)
            if only is None or i in only:
                part = tmp / f'scene{i:02d}.part.mp4'
                ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', *ENC, str(part)], stdin=subprocess.PIPE)
                for f in range(n):
                    t = start + (f + .5) / FPS
                    pg.evaluate(f'window.seek({t})')
                    ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close()
                if ff.wait() != 0:
                    raise SystemExit(f'ffmpeg failed on scene {i}')
                part.rename(dst)
                print(f'scene {i} ({s["type"]}) {n} frames', flush=True)
            start += s['dur']
        # cover: middle of the first scene, or the script's cover_at (seconds)
        pg.evaluate(f'window.seek({data.get("cover_at", min(scenes[0]["dur"] - .3, 1.8))})')
        pg.screenshot(path=str(out_dir / 'cover.jpg'), type='jpeg', quality=90)
        b.close()
    lst = tmp / 'list.txt'
    lst.write_text(''.join(f"file '{x}'\n" for x in parts))
    joined = tmp / 'joined.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(joined)], check=True)
    final = out_dir / 'video.part.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(joined), '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', str(final)], check=True)
    final.rename(out_dir / 'video.mp4')
    shutil.rmtree(tmp, ignore_errors=True)
    print(f'done: {out_dir / "video.mp4"} ({total:.1f}s)')


if __name__ == '__main__':
    main(sys.argv[1])

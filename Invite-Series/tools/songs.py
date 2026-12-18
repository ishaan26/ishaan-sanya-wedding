# python tools/songs.py : cuts each function's song from the files in the main folder (which are never changed) into work/songs, all equally loud
# The home page's song is kept about half as loud as the invites, in the file itself, because iPhones ignore a page's volume.
# Start times were asked for by the family and moved to the nearest start of a note. Every song rises over its first half second. Haldi's Ranjha goes into its own project.
import glob, os, re, subprocess
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O = f'{here}/work/songs'; os.makedirs(O, exist_ok=True); LEN, LOUD = 112, -13
S = dict(vyah=('ANIMAL SATRANGA', 48.02), bhajan=('Krishna Bhajan', 80.38), cocktail=('O Rangrez', 84.0), saant=('Flute Version Dil Diyan Gallan', 36.28), music=('Bollywood Song - Nachde Ne Saare', 24.93), wedding=('Kesariya', 47.97), haldi=('Ranjha', 17.05), home=('Apna Bana Le', 5.95))
loud = lambda *a: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', *a, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf8', errors='replace').stderr)[-1])
import sys
for f, (n, t) in S.items():
    if sys.argv[1:] and f not in sys.argv[1:]: continue
    src, = glob.glob(f'{here}/../../{n}*.mp3'); N = 105.3 if f == 'haldi' else LEN; cut = ['-ss', str(t), '-t', str(N), '-i', src]; up, level = (.8, LOUD - 8) if f == 'home' else (.5, LOUD); g = level - loud(*cut); out = f'{here}/../Invite-Site/site/a/song.mp3' if f == 'haldi' else f'{here}/site/home/song.mp3' if f == 'home' else f'{O}/{f}.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *cut, '-map', '0:a', '-map_metadata', '-1', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:level=false,afade=t=in:d={up},afade=t=out:st={N - 3.5:.1f}:d=3.5', '-ar', '44100', '-b:a', '112k', out], check=True); print(f, f'{g:+.1f} dB', loud('-i', out), 'LUFS', os.path.getsize(out) // 1024, 'KB')

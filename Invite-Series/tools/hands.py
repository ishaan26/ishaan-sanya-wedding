# python tools/hands.py <folder with the renders of ../Invite-Art/hands.py> : packs the two hands for the home page
# hands.mp4 (whole width) and handsm.mp4 (the middle, all an upright phone shows): 60 pictures a second, colour on top, see-through mask below.
# First the meeting (frames START..149), a short hold, then her hand lifting and settling for a tap. hands0-7 / handsm0-7 are small still strips for phones that refuse to play video.
import math, os, subprocess, sys
from PIL import Image
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O, R = f'{here}/site/home', sys.argv[1]; N, HOLD, LIFT, DEEP = 150, 10, 56, 24
START = dict(hands=6, handsm=29) # frames before this are empty at this width; src/hands.js knows the same numbers
Y0, Y1 = 27, 675; X = dict(hands=(0, 2268), handsm=(463, 1805)); SIZE = dict(hands=(1920, 548), handsm=(1342, 648)) # the same band of the 2268 x 756 render as the still
pic = lambda i: Image.open(f'{R}/v/{i:03d}.png').convert('RGBA')
for n in X:
    order = [*range(START[n], N), *[N - 1] * HOLD, *[N - 1 - round(math.sin(i / LIFT * math.pi) ** 2 * DEEP) for i in range(LIFT + 1)]]; w, h = SIZE[n]; done = {}; out = f'{O}/{n}.mp4'
    for i in sorted(set(order)):
        a = pic(i).crop((X[n][0], Y0, X[n][1], Y1)).resize((w, h), Image.LANCZOS); m = a.getchannel('A'); s = Image.new('RGB', (w, h * 2)); s.paste(a.convert('RGB'), (0, 0), m); s.paste(Image.merge('RGB', [m] * 3), (0, h)); done[i] = s.tobytes()
    key = (N - START[n] + HOLD) / 60
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h * 2}', '-r', '60', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', '19', '-profile:v', 'high', '-bf', '2', '-force_key_frames', f'0,{key:.4f}', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', '-an', out], stdin=subprocess.PIPE)
    for i in order: p.stdin.write(done[i])
    p.stdin.close(); assert p.wait() == 0; print(n, SIZE[n], len(order), 'frames', os.path.getsize(out) // 1024, 'KB')
    FW, FH = (980, 280) if n == 'hands' else (580, 280); S = [round(30 + i * 119 / 47) for i in range(48)]
    for s in range(8):
        t = Image.new('RGBA', (FW, FH * 6))
        for j in range(6): t.paste(pic(S[s * 6 + j]).crop((X[n][0], Y0, X[n][1], Y1)).resize((FW, FH), Image.LANCZOS), (0, j * FH))
        t.save(f'{O}/{n}{s}.webp', quality=58, method=6, alpha_quality=80)
pic(N - 1).crop((0, Y0, 2268, Y1)).save(f'{O}/hands.webp', quality=86, method=6, alpha_quality=90); print('still', os.path.getsize(f'{O}/hands.webp') // 1024, 'KB')

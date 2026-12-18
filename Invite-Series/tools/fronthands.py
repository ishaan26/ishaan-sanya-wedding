# python tools/fronthands.py <folder with i000..i323.png from ../Invite-Art/hold.py and ink2.py> : the drawn hands as two videos (colour above, see-through mask below) and one still
import os, subprocess, sys
from PIL import Image
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O, R = f'{here}/site/front', sys.argv[1]; pic = lambda i: Image.open(f'{R}/i{i:03d}.png').convert('RGBA'); START, END = 6, 323
for n, w, h, q in (('hands', 1596, 816, 20), ('handsm', 1280, 656, 21)):
    out = f'{O}/{n}.mp4'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h * 2}', '-r', '60', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', str(q), '-profile:v', 'high', '-bf', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', '-an', out], stdin=subprocess.PIPE)
    for i in range(START, END + 1): a = pic(i).resize((w, h), Image.LANCZOS); m = a.getchannel('A'); s = Image.new('RGB', (w, h * 2)); s.paste(a.convert('RGB'), (0, 0), m); s.paste(Image.merge('RGB', [m] * 3), (0, h)); p.stdin.write(s.tobytes())
    p.stdin.close(); assert p.wait() == 0; print(n, os.path.getsize(out) // 1024, 'KB')
pic(END).save(f'{O}/still.webp', quality=86, method=6, alpha_quality=90)

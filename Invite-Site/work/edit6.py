exec(open('work/edit1.py',encoding='utf8').read().split("ed('tools/relief.py'")[0])
ed('tools/paste.py',[("warp = 16 * np.sin(x / 235 + .5) + 8 * np.sin(x / 97 + 2) + 9 * noise(120, 70)","warp = 46 * np.sin(x / 330 + .4) + 12 * noise(150, 90)"),
 ("edge = np.array([0, 128, 262, 405, 538, 672, 800, 930])","edge = np.array([-120, 190, 470, 735, 1040])"),
 ("np.abs(t) ** 5 * 15 + 1.2 * np.cos(t * 13 + i) * (1 - t * t)","np.abs(t) ** 7 * 26"),
 ("h += streak * 1.5 + streak2 * .75 + grit * .42 + lumps * 3.0 - pits * 4.2 + noise(45, 40) * 2.2","h = gf(h, 2.2) + streak * .22 + grit * .26 + lumps * 2.2 - pits * 2.6 + noise(60, 34) * 3.4 + noise(17, 11) * .9"),
 ("+ 6 * mc(noise(60, 3), [np.clip(v, 0, H - 1), x], order=1)","+ 2.5 * mc(noise(60, 6), [np.clip(v, 0, H - 1), x], order=1)"),
 ("# four finger passes, each leaving several fine ridges with sharp crests","# a few broad finger strokes with a raised lip between them")])
ed('tools/interact.mjs',[("await jump(.56);","await g.reload(); await g.waitForSelector('html.ready'); await wait(1200); await g.touchscreen.tap(187, 280); await wait(3900); await jump(.56);")])

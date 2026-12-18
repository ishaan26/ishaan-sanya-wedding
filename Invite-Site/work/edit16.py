import re
read = lambda p: open(p, encoding='utf8', newline='').read()


def save(p, t):
    open(p, 'w', encoding='utf8', newline='').write(t)


def swap(t, pairs):
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    return t


t = read('site/index.html')
t, n = re.subn(r' <button class="cap".*?</button>\r?\n', '', t)
assert n == 3, n
lines = [l for l in t.split('\n') if not l.startswith('.cap') and 'small invitations to play' not in l]
t = swap('\n'.join(lines), [
    (',.cap){display:none}', '){display:none}'),
    ('gap:10px;min-height:58px;min-width:116px;', 'gap:6px;min-height:44px;min-width:84px;'),
    ('padding:0 22px;border-radius:99px;border:2px solid #E9BC5C', 'padding:0 15px;border-radius:99px;border:1.5px solid #E9BC5C'),
    ('font:500 20px/1 J', 'font:500 16px/1 J'),
    ('.nav svg{width:20px;height:20px', '.nav svg{width:16px;height:16px'),
    ('bottom:calc(22px + env', 'bottom:calc(14px + env'),
    ('#hint span{font-size:17px;padding:10px 18px}', '#hint span{font-size:16px;line-height:24px;padding:10px 16px}'),
    ('--y:626;--s:42', '--y:672;--s:42'), ('--y:670;--s:220', '--y:716;--s:220'), ('--y:898;--s:104', '--y:946;--s:104'),
    ('--y:1012;--s:74', '--y:1062;--s:74'), ('--y:1096;--s:44">11', '--y:1148;--s:44">11'),
])
assert 'cap"' not in t and '.cap' not in t
save('site/index.html', t)

t = read('src/main.js')
lines = [l for l in t.split('\n') if "$$('.cap')" not in l]
assert len(lines) == len(t.split('\n')) - 1
save('src/main.js', '\n'.join(lines))

t = read('src/play.js')
lines = [l for l in t.split('\n') if not l.startswith('    poke:')]
assert len(lines) == len(t.split('\n')) - 1
save('src/play.js', swap('\n'.join(lines), [('wake, spot,', 'wake,')]))

t = read('tools/toys.mjs').replace('await caps(); ', '')
t = '\n'.join(l for l in t.split('\n') if not l.startswith('const caps') and not l.startswith('// every button'))
save('tools/toys.mjs', swap(t, [
    ("g.tap('[data-toy=urli]')", 'g.touchscreen.tap(195, 600)'),
    ("g.tap('[data-toy=dhol]')", 'g.touchscreen.tap(195, 680)'),
    ("g.tap('[data-toy=rangoli]')", 'g.touchscreen.tap(195, 700)'),
]))

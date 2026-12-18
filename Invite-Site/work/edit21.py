p='site/index.html'; t=open(p,encoding='utf8',newline='').read()
for a,b in [(".ready #fl{animation:none}\n",""),(".ready #load{visibility:hidden}",".ready #load{visibility:hidden;transition:visibility 0s 1.1s}")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,'w',encoding='utf8',newline='').write(t)

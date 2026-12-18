p='site/index.html'; t=open(p,encoding='utf8',newline='').read()
for a,b in [("<b style='background-image:${u}'></b></i>`});f.innerHTML=h;","<b class=\"r${r}\"></b></i>`;document.head.insertAdjacentHTML('beforeend',`<style>#fl .r${r}{background-image:${u}}</style>`)});f.innerHTML=h;")]:
    assert t.count(a)==1; t=t.replace(a,b)
# the loop body ended with the template literal; keep the for loop to one statement
open(p,'w',encoding='utf8',newline='').write(t)

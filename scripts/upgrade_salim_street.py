from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")
edits = [
("const renderer=new T.WebGLRenderer({canvas:$('#c'),antialias:false,powerPreference:'high-performance'});",
 "const renderer=new T.WebGLRenderer({canvas:$('#c'),antialias:true,powerPreference:'high-performance'});"),
("X.setAniso(Math.min(MOBILE?4:16,renderer.capabilities.getMaxAnisotropy()))",
 "X.setAniso(Math.min(MOBILE?8:16,renderer.capabilities.getMaxAnisotropy()))"),
("const pa=X.panorama(!MOBILE&&renderer.capabilities.maxTextureSize>=8192?2:1),sh=X.shops(K2),si=X.signs(K2);",
 "const pa=X.panorama(!MOBILE&&renderer.capabilities.maxTextureSize>=8192?2:MOBILE?1.25:1),sh=X.shops(K2),si=X.signs(K2);"),
("const sm=SET.q==='high'?(MOBILE?2048:4096):MOBILE?1024:2048;",
 "const sm=SET.q==='high'?(MOBILE?3072:4096):MOBILE?1024:2048;"),
("const w=innerWidth,h=innerHeight,pr=Math.min(devicePixelRatio||1,SET.q==='high'?2:MOBILE?1.35:1.5)*Q;",
 "const w=innerWidth,h=innerHeight,pr=Math.min(devicePixelRatio||1,SET.q==='high'?(MOBILE?1.8:2.5):MOBILE?1.35:1.5)*Q;"),
("if(o.sh){const n=Math.max(1,Math.round(w/4.9)),sw=w/n;",
 "const storefront=o.sh||(base===0&&s0>=0&&s1<=3260&&Fd<33&&fl<=5&&!['glass','frame','fins','civic','bank','panel'].includes(type)&&r()<.48);if(storefront){const n=Math.max(1,Math.round(w/4.9)),sw=w/n;"),
("c.add('shop',ss,side*(Fd-.05),base+1.65,rl,sw-.34,3.1,1,col('#fff',shut?.3:.85+r()*.3),cell(ty,4,4));",
 "c.add('shop',ss,side*(Fd-.05),base+1.65,rl,sw-.34,3.1,1,col('#fff',shut?.3:.85+r()*.3),cell(ty,4,4));c.add('box',ss,side*(Fd-.56),base+3.28,rl,sw-.18,.16,.92,col(shut?'#4b4c4e':pick(['#9a2925','#244b68','#315c45','#b17b32','#d0c3a9'],r)));if(!shut){const ac=['#a94b32','#d2b77f','#31566a','#8c342d','#526b4c','#b87938'][ty%6],alt=['#eee1c8','#f4e8d5','#dce5e7','#f0dfc8','#e7e1cf','#f3e5c9'][ty%6];c.add('box',ss,side*(Fd-.72),base+3.18,rl,sw-.12,.13,1.18,col(ac));for(let aw=0;aw<5;aw++)c.add('box',ss-sw/2+(aw+.5)*sw/5,side*(Fd-.735),base+3.10,rl,sw/5-.025,.15,1.2,col(aw%2?alt:ac));c.add('glow',ss,side*(Fd-.79),base+3.36,rl,sw-.3,.025,.025,col('#ffd69a',2))}c.add('box',ss,side*(Fd-.18),base+.18,rl,sw-.3,.28,.18,col('#554b40'));"),
("if(fl<7)for(let i=0;i<w/11;i++)if(r()<.75)c.add('tank',s0+3+r()*(w-6),side*(Fd+3+r()*5),base+H+.7,r()*6);",
 "if(fl<7)for(let i=0;i<w/11;i++)if(r()<.75)c.add('tank',s0+3+r()*(w-6),side*(Fd+3+r()*5),base+H+.7,r()*6);if(base===0&&fl>1&&!['glass','frame','fins','panel'].includes(type)&&r()<.78){const ax=s+(r()-.5)*w*.55,ay=base+gh+FH*(1+r()*(fl-1));c.add('box',ax,side*(Fd-.32),ay,rl,.82,.48,.42,col('#d4d0c7'));c.add('box',ax,side*(Fd-.55),ay,rl,.52,.22,.045,col('#5b6062'))}"),
("for(let q=0;q<(maw?5:3);q++){const s=a+8+r()*84;",
 "for(let q=0;q<(maw?5:(a<2050&&b>1650?5:3));q++){const s=a+8+r()*84;"),
("for(let q=0;q<(maw?24:14);q++){const s=a+r()*100;if(!maw&&!flat(s))continue;",
 "for(let q=0;q<(maw?24:(a<2050&&b>1650?25:14));q++){const s=a+r()*100;if(!maw&&!flat(s))continue;if(!maw&&a<2050&&b>1650&&q>=14&&(s<1680||s>2050))continue;"),
]
for old, new in edits:
    if old not in s:
        raise SystemExit("Missing expected source fragment: " + old[:100])
    s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("Applied", len(edits), "graphics and street-detail upgrades")

import sys, unicodedata, html
klc, out = sys.argv[1], sys.argv[2]
txt = open(klc,'rb').read().decode('utf-16').replace('\r','')
keys = {}
for line in txt.split('\n'):
    line=line.split('//')[0].rstrip()
    p=line.split('\t'); p=[x for x in p if x!='']
    if len(p)>=8 and len(p[0])==2 and p[1] not in('SHIFTSTATE',):
        try: sc=int(p[0],16)
        except: continue
        keys[sc]=p[3:8]  # s0,s1,ctrl,altgr,altgrshift
def dec(v):
    dead=v.endswith('@'); v=v.rstrip('@')
    if v=='-1': return None,False
    if len(v)==1 and not v in '0123456789abcdef' or (len(v)==1 and v.isdigit() and False): return v,dead
    if len(v)==1: return v,dead   # literal letter/digit
    return chr(int(v,16)),dead
# ---- geometry (units) ----
rows=[]
def row(y,items): 
    x=0
    for it in items:
        sc,w=it[0],it[1]
        rows.append((sc,x,y,w)); x+=w
row(0,[(0x29,1)]+[(s,1) for s in range(2,0x0e)]+[('Backspace',2)])
row(1,[('Tab',1.5)]+[(s,1) for s in (0x10,0x11,0x12,0x13,0x14,0x15,0x16,0x17,0x18,0x19,0x1a,0x1b)])
row(2,[('Caps Lock',1.75)]+[(s,1) for s in (0x1e,0x1f,0x20,0x21,0x22,0x23,0x24,0x25,0x26,0x27,0x28,0x2b)])
row(3,[('Shift',1.25),(0x56,1)]+[(s,1) for s in range(0x2c,0x36)]+[('Shift ',2.75)])
row(4,[('Strg',1.25),('Win',1.25),('Alt',1.25),('Space',6.25),('AltGr',1.25),('Win ',1.25),('Menü',1.25),('Strg ',1.25)])
U=64; PAD=14; GAP=3
W=15*U+2*PAD; TOP=96; H=TOP+5*U+PAD
def cat(c):
    if c is None: return None
    o=ord(c)
    if 0x370<=o<=0x3ff: return 'greek'
    if 0x2190<=o<=0x21ff: return 'arrow'
    if 0x2200<=o<=0x22ff or o in(0x2115,0x211a,0x211d,0x00d7,0x00b1,0xfe54,0xfe55,0x2044) or c in '≠≈≡≤≥': return 'math'
    if o>0x7f or c in '@€~\\{}[]|': return 'sym'
    return 'sym'
COL={'greek':'#7c3aed','arrow':'#059669','math':'#d97706','sym':'#2563eb'}
BG={'greek':'#f1ebff','arrow':'#e4f6ee','math':'#fdf1dc','sym':'#e6eefc'}
def esc(s): return html.escape(s)
o=[]
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, WenQuanYi Zen Hei, Segoe UI Symbol, sans-serif">')
o.append(f'<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3140"/><stop offset="1" stop-color="#1c2029"/></linearGradient>'
 '<filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.2" flood-color="#000" flood-opacity=".35"/></filter></defs>')
o.append(f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>')
o.append(f'<text x="{PAD+4}" y="44" font-size="30" font-weight="bold" fill="#f3f5fa">Zy\'s Hacker QWERTZ</text>')
o.append(f'<text x="{PAD+4}" y="68" font-size="14" fill="#9aa5bd">Deutsch (de-DE) · keine Dead Keys</text>')
# legend top right
lx=W-PAD-470
items=[('Normal / Shift','#1f2937','#ffffff'),('AltGr','sym',None),('Griechisch','greek',None),('Mathe','math',None),('Pfeile','arrow',None)]
x=lx
for name,c,_ in items:
    if _ : 
        o.append(f'<rect x="{x}" y="34" width="16" height="16" rx="4" fill="#fff"/><text x="{x+22}" y="47" font-size="13" fill="#cdd5e6">{name}</text>'); x+=22+len(name)*8+14
    else:
        o.append(f'<rect x="{x}" y="34" width="16" height="16" rx="4" fill="{BG[c]}" stroke="{COL[c]}" stroke-width="2"/><text x="{x+22}" y="47" font-size="13" fill="#cdd5e6">{name}</text>'); x+=22+len(name)*8+14
o.append(f'<text x="{PAD+4}" y="{TOP-10}" font-size="12.5" fill="#8591aa">links: Normal (unten) / Shift (oben)  ·  rechts: AltGr (unten) / AltGr+Shift (oben)</text>')
def glyph(x,y,c,size,fill,anchor):
    if c is None: return
    name=c
    if c==' ': name='␣'
    if c=='␣': pass
    ff=' font-family="WenQuanYi Zen Hei, DejaVu Sans"' if ord(c[0]) in (0xfe54,0xfe55) else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{ff}>{esc(name)}</text>')
for sc,x,y,w in rows:
    X=PAD+x*U+GAP/2; Y=TOP+y*U+GAP/2; ww=w*U-GAP; hh=U-GAP
    if sc==0x1c: continue
    if isinstance(sc,str):
        fill='#4a5163'; 
        if sc.strip() in('Tab','Caps Lock','Shift','Backspace'): fill='#434a5b'
        o.append(f'<rect x="{X}" y="{Y}" width="{ww}" height="{hh}" rx="8" fill="{fill}" filter="url(#sh)"/>')
        lab={'Backspace':'⌫','Tab':'Tab ⇥','Space':''}.get(sc.strip(),sc.strip())
        if sc.strip()=='Caps Lock': lab='Caps Lock'
        o.append(f'<text x="{X+(ww if sc.strip() in("Shift","Backspace") else 0)*0+ (X+ww/2)-X:.1f}" y="{Y+hh/2+5}" font-size="15" fill="#c8cfdf" text-anchor="middle" transform="translate({X:.1f},0)"></text>')
        o[-1]=f'<text x="{X+ww/2:.1f}" y="{Y+hh/2+5:.1f}" font-size="15" fill="#c8cfdf" text-anchor="middle">{esc(lab)}</text>'
        if sc=='Space':
            o[-1]=f'<text x="{X+ww/2:.1f}" y="{Y+hh/2+5:.1f}" font-size="13" fill="#7f8aa3" text-anchor="middle">Leertaste</text>'
        continue
    s0,s1,ct,ag,ags=[dec(v)[0] for v in keys[sc]]
    cs=[cat(ag),cat(ags)]
    c=next((k for k in cs if k),None)
    # key base
    o.append(f'<rect x="{X}" y="{Y}" width="{ww}" height="{hh}" rx="8" fill="#e9edf5" filter="url(#sh)"/>')
    o.append(f'<rect x="{X+3}" y="{Y+3}" width="{ww-6}" height="{hh-9}" rx="6" fill="#ffffff"/>')
    if c: o.append(f'<rect x="{X+ww/2:.1f}" y="{Y+3}" width="{ww/2-3:.1f}" height="{hh-9}" rx="6" fill="{BG[c]}"/>')
    letter = s0 is not None and s0.isalpha() and s0.isascii()
    big=19
    # left: shift top, normal bottom
    if letter:
        glyph(X+9,Y+25,s1,big,'#1f2937','start'); glyph(X+9,Y+hh-14,s0,big-1,'#1f2937','start')
    else:
        glyph(X+9,Y+23,s1,17,'#1f2937','start'); glyph(X+9,Y+hh-14,s0,17,'#1f2937','start')
    # right: altgr+shift top, altgr bottom
    for ch,yy in ((ags,Y+23),(ag,Y+hh-14)):
        if ch is None: continue
        k=cat(ch)
        glyph(X+ww-9,yy,ch,17,COL[k],'end')
# ISO enter
ex=PAD+13.5*U+GAP/2; ey=TOP+1*U+GAP/2
ent=f'M{ex},{ey} h{1.5*U-GAP} v{2*U-GAP} h{-(1.25*U-GAP)} v{-(U)} h{-0.25*U} z'
# polygon: top 13.5..15 ; bottom 13.75..15
x0=PAD+13.5*U+GAP/2+3; x1=PAD+15*U-GAP/2-3; xb=PAD+13.75*U+GAP/2+3
y0=TOP+U+GAP/2+3; ym=TOP+2*U+GAP/2; y2=TOP+3*U-GAP/2-3
pts=f'{x0},{y0} {x1},{y0} {x1},{y2} {xb},{y2} {xb},{ym} {x0},{ym}'
o.append(f'<polygon points="{pts}" fill="#434a5b" stroke="#434a5b" stroke-width="6" stroke-linejoin="round" filter="url(#sh)"/>')
o.append(f'<text x="{(xb+x1)/2:.1f}" y="{TOP+2.35*U:.1f}" font-size="15" fill="#c8cfdf" text-anchor="middle">Enter ⏎</text>')
o.append('</svg>')
open(out,'w',encoding='utf-8').write('\n'.join(o))

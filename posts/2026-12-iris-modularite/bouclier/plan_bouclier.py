import math, cairosvg
W,H=1080,1350; CX,CY=540,830; R=60; GAP=9
def hexpts(cx,cy,r):
    return [(cx+r*math.cos(math.radians(60*i-30)),cy+r*math.sin(math.radians(60*i-30))) for i in range(6)]
def path(pts): return 'M '+' L '.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z'
dirs=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
def ring(n):
    if n==0: return [(0,0)]
    out=[]; q,r=-n,n  # start
    q,r=dirs[4][0]*n,dirs[4][1]*n
    for d in range(6):
        for _ in range(n):
            out.append((q,r)); q+=dirs[d][0]; r+=dirs[d][1]
    return out
def axial(q,r):
    s=R+GAP/2
    return CX+s*math.sqrt(3)*(q+r/2), CY+s*1.5*r
# ring styles: (top, side, opacity, outward drift)
sty={1:('#1E3551','#13243A',1,0),2:('#0075BC','#005E94',1,0),3:('#69ACDF','#4E8FC4',0.45,0)}
parts=[f'<rect width="{W}" height="{H}" fill="#F4F7FB"/>']
for n in (3,2,1):
    top,side,op,_=sty[n]
    for i,(q,r) in enumerate(ring(n)):
        x,y=axial(q,r)
        if n==3 and i%3==1:  # some outer modules still drifting in
            dx,dy=x-CX,y-CY; L=math.hypot(dx,dy); x+=dx/L*45; y+=dy/L*45; o=0.3
        else: o=op
        parts.append(f'<g opacity="{o}"><path d="{path(hexpts(x,y+10,R))}" fill="{side}"/><path d="{path(hexpts(x,y,R))}" fill="{top}" stroke="#FFFFFF" stroke-opacity="0.6" stroke-width="2"/></g>')
# centre core: empty glowing hex for IRIS logo
parts.append(f'<path d="{path(hexpts(CX,CY+12,R*1.08))}" fill="#4E8FC4"/>')
parts.append(f'<path d="{path(hexpts(CX,CY,R*1.08))}" fill="#BFE0F7" stroke="#FFFFFF" stroke-width="4"/>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(parts)}</svg>'
open('plan-bouclier.svg','w').write(svg)
cairosvg.svg2png(bytestring=svg.encode(),write_to='plan-bouclier-1080x1350.png')
print(len(ring(1)),len(ring(2)),len(ring(3)))

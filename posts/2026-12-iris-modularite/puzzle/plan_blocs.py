import math, json
from shapely.geometry import box, Point, Polygon
from shapely.ops import unary_union
from shapely import affinity
S=600; A=180; B=420
P={'centre':box(A,A,B,B),'haut':box(0,0,B,A),'droite':box(B,0,S,B),'bas':box(A,B,S,S),'gauche':box(0,A,A,S)}
R=36; NECK=20
def knob(px,py,dx,dy):
    # tab centred at edge point (px,py) bulging in direction (dx,dy)
    c=Point(px+dx*(R+NECK*0.55),py+dy*(R+NECK*0.55)).buffer(R,64)
    w=R*0.95
    if dx==0: neck=box(px-w/2,min(py,py+dy*(NECK+R)),px+w/2,max(py,py+dy*(NECK+R)))
    else: neck=box(min(px,px+dx*(NECK+R)),py-w/2,max(px,px+dx*(NECK+R)),py+w/2)
    return unary_union([c,neck]).buffer(4,32).buffer(-4,32)
# joints: (owner, receiver, point, dir)
J=[('centre','haut',(300,A),(0,-1)),('centre','droite',(B,300),(1,0)),('centre','bas',(300,B),(0,1)),('centre','gauche',(A,300),(-1,0)),
   ('haut','droite',(B,90),(1,0)),('droite','bas',(510,B),(0,1)),('bas','gauche',(A,510),(-1,0)),('gauche','haut',(90,A),(0,-1))]
for o,r,(px,py),(dx,dy) in J:
    k=knob(px,py,dx,dy); P[o]=unary_union([P[o],k]); P[r]=P[r].difference(k.buffer(1.5))
# round outer corners slightly
for k_ in P: P[k_]=P[k_].buffer(-6,16).buffer(6,16)
# check tiling
tot=unary_union(list(P.values())); print('area',round(tot.area),'vs',S*S)
# explode: offsets (towards outside) — two close, two further => drifting inward
off={'centre':(0,0),'haut':(-40,-150),'droite':(150,-40),'bas':(40,150),'gauche':(-150,40)}
lift={k:0 for k in P}
for k_,(dx,dy) in off.items(): P[k_]=affinity.translate(P[k_],dx,dy)
cos30,sin30=math.cos(math.pi/6),0.5
sc=1.0
def iso(x,y,z=0): return ((x-y)*cos30*sc, (x+y)*sin30*sc - z*sc)
col={'centre':('#4FA3E0','#0075BC'),'haut':('#69ACDF','#4E8FC4'),'droite':('#005E94','#00476F'),'bas':('#4E6797','#3A4F78'),'gauche':('#1E3551','#13243A')}
T=110
WORDS={'centre':'Sur-mesure','haut':'Rapidité','droite':'Simplicité','bas':'Sérénité','gauche':'Proximité'}
order=sorted(P, key=lambda k_: P[k_].centroid.x+P[k_].centroid.y)
parts=[]; allpts=[]
def path(poly,z):
    pts=[iso(x,y,z) for x,y in poly.exterior.coords]; allpts.extend(pts)
    return 'M '+' L '.join(f'{a:.1f} {b:.1f}' for a,b in pts)+' Z'
for k_ in order:
    top,side=col[k_]; z0=lift[k_]
    # extrusion: stacked layers
    poly=P[k_]; c=list(poly.exterior.coords)
    quads=[Polygon([iso(*c[i],z0),iso(*c[i+1],z0),iso(*c[i+1],z0+T),iso(*c[i],z0+T)]).buffer(0) for i in range(len(c)-1)]
    bot=Polygon([iso(x,y,z0) for x,y in c])
    sideshape=unary_union(quads+[bot]).buffer(0.3)
    def p2(g):
        gs=[g] if g.geom_type=='Polygon' else list(g.geoms)
        out=''
        for q in gs:
            pts=list(q.exterior.coords); allpts.extend(pts)
            out+='M '+' L '.join(f'{a:.1f} {b:.1f}' for a,b in pts)+' Z '
        return out
    cx,cy=poly.centroid.x,poly.centroid.y
    if k_=='centre': cx,cy=A+(B-A)/2+off['centre'][0],A+(B-A)/2+off['centre'][1]
    rot=-90 if k_ in ('droite','gauche') else 0
    word=WORDS[k_]
    parts.append(f'<g id="{k_}"><path d="{p2(sideshape)}" fill="{side}"/><path d="{path(poly,z0+T)}" fill="{top}" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="2" stroke-linejoin="round"/><g transform="matrix({cos30:.4f} 0.5 {-cos30:.4f} 0.5 0 {-(z0+T)})"><text x="{cx:.1f}" y="{cy:.1f}" transform="rotate({rot} {cx:.1f} {cy:.1f})" text-anchor="middle" dominant-baseline="middle" font-family="Montserrat, sans-serif" font-weight="500" font-size="30" fill="#FFFFFF" fill-opacity="0.85">{word}</text></g></g>')
xs=[p[0] for p in allpts]; ys=[p[1] for p in allpts]
minx,miny,maxx,maxy=min(xs),min(ys),max(xs),max(ys); w,h=maxx-minx,maxy-miny
W,H=1080,1080; s=min(860/w,860/h)
tx=W/2-(minx+w/2)*s; ty=H/2-(miny+h/2)*s
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#F4F7FB"/><g transform="translate({tx:.1f} {ty:.1f}) scale({s:.3f})">{"".join(parts)}</g></svg>'
open('plan-puzzle-blocs.svg','w').write(svg); print('bytes',len(svg))

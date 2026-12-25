import cairocffi as C, math, random
from math import sin,cos,pi
INK=(.055,.075,.14); AMB=(.957,.62,.20); CREAM=(.98,.93,.82); RED=(.76,.25,.17)
W,H=1080,1920
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def surf(w,h):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h); return s,C.Context(s)
def sky(c,w,h,stops):
    g=C.LinearGradient(0,0,0,h)
    for p,col in stops: g.add_color_stop_rgb(p,*col)
    c.set_source(g); c.rectangle(0,0,w,h); c.fill()
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r)
    g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.4,*col,a*.4); g.add_color_stop_rgba(1,*col,0)
    c.set_source(g); c.arc(x,y,r,0,2*pi); c.fill()
def poly(c,pts):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
def dom(c,x,b,h):
    "Kirche mit hohem Suedturm; x=Turmmitte"
    u=h/100
    poly(c,[(x+5*u,b),(x+5*u,b-24*u),(x+12*u,b-47*u),(x+52*u,b-47*u),(x+60*u,b-24*u),(x+60*u,b)])
    for i in range(6):
        px=x+13*u+i*8.5*u; poly(c,[(px-1*u,b-22*u),(px,b-33*u),(px+1*u,b-22*u)])
    poly(c,[(x+40*u,b-45*u),(x+41*u,b-56*u),(x+42*u,b-45*u)])
    poly(c,[(x-9*u,b),(x-8*u,b-36*u),(x-6*u,b-38*u),(x-5*u,b-58*u),(x-3.4*u,b-60*u),(x-.5*u,b-98*u),(x,b-103*u),(x+.5*u,b-98*u),(x+3.4*u,b-60*u),(x+5*u,b-58*u),(x+6*u,b-38*u),(x+8*u,b-36*u),(x+9*u,b)])
    for dx,y0,y1 in((-8,34,50),(8,34,50),(-5,56,69),(5,56,69),(-6.4,36,46),(6.4,36,46)):
        poly(c,[(x+(dx-1)*u,b-y0*u),(x+dx*u,b-y1*u),(x+(dx+1)*u,b-y0*u)])
def houses(c,x0,x1,b,hmin,hmax,seed,col,win=None,wp=.3):
    r=random.Random(seed); x=x0
    while x<x1:
        w=r.uniform(.55,1.0)*hmax*.62; h=r.uniform(hmin,hmax); rf=w*r.uniform(.5,.85)
        c.set_source_rgb(*mix(col,(0,0,0),r.uniform(0,.12)))
        c.rectangle(x,b-h,w+1,h); c.fill()
        if r.random()<.6: poly(c,[(x-3,b-h+1),(x+w/2,b-h-rf),(x+w+3,b-h+1)])
        else: poly(c,[(x-3,b-h+1),(x+w*.15,b-h-rf*.7),(x+w*.85,b-h-rf*.7),(x+w+3,b-h+1)])
        c.rectangle(x+w*.7,b-h-rf*.75,w*.1,rf*.6); c.fill()
        if win:
            s=max(5,w*.1)
            for iy in range(int(h//(s*3))):
                for ix in range(3):
                    if r.random()<wp:
                        c.set_source_rgba(*win,r.uniform(.5,.95)); c.rectangle(x+w*(.18+.26*ix),b-h+s*1.2+iy*s*3,s,s*1.5); c.fill()
        x+=w
def tower(c,x,b,w,h):
    c.rectangle(x-w/2,b-h,w,h); c.fill(); poly(c,[(x-w*.62,b-h+1),(x,b-h-w*2),(x+w*.62,b-h+1)])
def smoke(c,x,y,t,col,a=.35,n=14,s=1,wind=60,seed=0):
    r=random.Random(seed)
    for i in range(n):
        p=((t*.11+i/n)%1); q=r.uniform(-1,1)
        glow(c,x+wind*s*p*p*4+q*30*s*p+sin(t+i)*6,y-p*520*s,(40+170*p)*s,col,a*(1-p)*min(1,p*6))
def clock(c,x,y,r,hours,ring=CREAM,face=INK,hand=CREAM,horizon=False):
    c.save(); c.arc(x,y,r,0,2*pi); c.clip()
    c.set_source_rgb(*face); c.paint()
    if horizon:
        g=C.LinearGradient(0,y-r,0,y+r*.5); g.add_color_stop_rgb(0,*mix(INK,RED,.25)); g.add_color_stop_rgb(.55,*RED); g.add_color_stop_rgb(1,*AMB)
        c.set_source(g); c.paint(); glow(c,x,y+r*.45,r*.9,(1,.8,.45),.8)
        houses(c,x-r*1.05,x+r*1.1,y+r*1.02,r*.3,r*.46,5,INK,AMB,.22)
        c.set_source_rgb(*INK); dom(c,x+r*.22,y+r*1.0,r*1.0)
    c.restore()
    c.set_source_rgb(*ring); c.set_line_width(r*.085); c.arc(x,y,r,0,2*pi); c.stroke()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(12):
        a=i*pi/6; L=.2 if i%3==0 else .1
        c.set_line_width(r*(.07 if i%3==0 else .045)); c.move_to(x+sin(a)*r*.82,y-cos(a)*r*.82); c.line_to(x+sin(a)*r*(.82-L),y-cos(a)*r*(.82-L)); c.stroke()
    for a,l,w in((hours/12*2*pi,.46,.105),((hours%1)*2*pi,.68,.07)):
        c.set_source_rgb(*hand); c.set_line_width(r*w); c.move_to(x,y); c.line_to(x+sin(a)*r*l,y-cos(a)*r*l); c.stroke()
    c.arc(x,y,r*.085,0,2*pi); c.fill(); c.set_line_cap(C.LINE_CAP_BUTT)
def font(c,s): c.select_font_face('Young Serif'); c.set_font_size(s)
def text(c,s,x,y,size,col=CREAM,a=1,center=True):
    font(c,size); e=c.text_extents(s); 
    if center: x=x-e[2]/2-e[0]
    c.move_to(x,y); c.set_source_rgba(*col,a); c.show_text(s); return e[2]
def horse(c,x,y,s,ph,rider=None,lance=False,flag=RED,wing=False):
    "Galopp nach rechts, y=Boden, s=Hoehe Widerrist"
    c.save(); c.translate(x,y-abs(sin(ph))*s*.07); c.scale(s,s); c.rotate(sin(ph)*.05)
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for hx,o,k in((-.5,0,-1),(-.42,.7,-1),(.38,2.6,1),(.46,3.2,1)):
        a=sin(ph+o)*.75; kx=hx+sin(a)*.3; ky=-.55+cos(a)*.28
        b=a+(-.5-.5*cos(ph+o))*.9*(1 if k>0 else .8)
        c.set_line_width(.13); c.move_to(hx,-.62); c.line_to(kx,ky); c.stroke()
        c.set_line_width(.07); c.move_to(kx,ky); c.line_to(kx+sin(b)*.3,ky+cos(b)*.3); c.stroke()
    c.move_to(-.62,-.72); c.curve_to(-.6,-1.02,-.3,-1.0,0,-.95); c.curve_to(.2,-.93,.35,-1.0,.48,-1.12)
    c.curve_to(.6,-1.27,.7,-1.42,.86,-1.5); c.line_to(.88,-1.6); c.line_to(.95,-1.5)
    c.curve_to(1.05,-1.42,1.14,-1.28,1.2,-1.2); c.curve_to(1.2,-1.1,1.1,-1.1,1.05,-1.15); c.curve_to(.95,-1.22,.88,-1.2,.84,-1.12)
    c.curve_to(.74,-.95,.68,-.8,.58,-.66); c.curve_to(.4,-.45,.1,-.52,-.1,-.5); c.curve_to(-.3,-.5,-.62,-.42,-.62,-.72); c.fill()
    c.set_line_width(.1); c.move_to(-.58,-.86); c.curve_to(-.8,-.95,-.9,-.8,-1.08,-.7+.08*sin(ph)); c.stroke()
    if rider:
        c.set_line_width(.15); c.move_to(0,-.98); c.line_to(.14,-.66); c.stroke()
        c.set_line_width(.26); c.move_to(-.02,-1.08); c.line_to(.06,-1.42); c.stroke()
        c.arc(.1,-1.7,.12,0,2*pi); c.fill(); poly(c,[(-.05,-1.72),(.1,-1.98),(.25,-1.72)])
        c.set_line_width(.09); c.move_to(.05,-1.45); c.line_to(.34,-1.3); c.stroke()
        if wing:
            c.set_line_width(.055); c.move_to(-.13,-1.2); [c.line_to(-.13-.27*sin(j/20*2.4),-1.2-j/20) for j in range(21)]; c.stroke()
            for i in range(8):
                u=i/7; bx=-.13-.27*sin(u*2.4); by=-1.2-1.0*u; c.set_line_width(.075); c.move_to(bx,by); c.line_to(bx-.17,by-.06); c.stroke()
        if lance:
            c.set_line_width(.035); c.move_to(-.3,-1.12); c.line_to(1.9,-1.95); c.stroke()
            c.set_source_rgb(*flag); w=.06*sin(ph*1.3); poly(c,[(1.72,-1.88),(1.05,-1.86+w),(1.22,-1.74),(1.0,-1.6-w),(1.62,-1.84)])
    c.restore()
def soldier(c,x,y,s,pike=True,lean=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(lean); c.set_line_cap(C.LINE_CAP_ROUND)
    c.set_line_width(.13); c.move_to(-.1,0); c.line_to(-.03,-.5); c.move_to(.12,0); c.line_to(.03,-.5); c.stroke()
    poly(c,[(-.2,-.4),(-.15,-.95),(.15,-.95),(.2,-.4)])
    c.arc(0,-1.1,.12,0,2*pi); c.fill(); poly(c,[(-.27,-1.14),(-.1,-1.3),(.1,-1.3),(.27,-1.14)])
    c.set_line_width(.09); c.move_to(.1,-.88); c.line_to(.3,-.68); c.stroke()
    if pike: c.set_line_width(.045); c.move_to(.3,0); c.line_to(.3,-2.1); c.stroke(); poly(c,[(.25,-2.05),(.3,-2.3),(.35,-2.05)])
    c.restore()
# ---- allgemeine Helfer ----
def L(w,h,f): s,c=surf(w,h); f(c); return s
def put(c,s,x=0,y=0,a=1):
    c.set_source_surface(s,x,y); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint_with_alpha(a)
def ground(c,y,col,t,sp):
    c.set_source_rgb(*col); c.move_to(0,H); [c.line_to(x,y+14*sin((x+t*sp)/170)+6*sin((x+t*sp)/61)) for x in range(0,W+12,12)]; c.line_to(W,H); c.fill()
def person(c,x,y,s,ph=0,run=False,robe=True,load=False,dir=1):
    "Mensch als Schattenriss; y=Boden, s=Groesse, ph=Laufphase (t*9 beim Rennen)"
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.05 if run else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND)
    if run: c.rotate(.16)
    c.set_line_width(.11); a=.55 if run else .1
    for k in(0,pi): c.move_to(0,-.5); c.line_to(sin(ph+k)*a*.45,-.25); c.line_to(sin(ph+k)*a*.7-(.12 if run and cos(ph+k)<0 else 0),-.02-(.1 if run and cos(ph+k)<0 else 0)); c.stroke()
    if robe: poly(c,[(-.2,-.3),(-.13,-.95),(.13,-.95),(.22,-.3)])
    else: poly(c,[(-.15,-.45),(-.15,-.95),(.15,-.95),(.15,-.45)])
    c.arc(0,-1.1,.12,0,2*pi); c.fill(); c.set_line_width(.085)
    if load: c.move_to(.1,-.85); c.line_to(.2,-1.2); c.stroke(); c.rectangle(-.24,-1.45,.48,.24); c.fill()
    else:
        for k in(0,pi): c.move_to(0,-.86); c.line_to(sin(ph+k)*a*.4+.04,-.62); c.line_to(sin(ph+k)*a*.6+(.16 if run else .05),-.5-(.08 if run else -.05)); c.stroke()
    c.restore()
def birds(c,t,n=14,y=1000,col=INK,speed=60):
    c.set_source_rgb(*col)
    for k in range(n):
        x=(k*97+t*(speed+k%5*9))%1700-80; yy=y+130*sin(k*2.1)+25*sin(t*.9+k); w=17+5*(k%3); f=sin(t*11+k*1.3)*w*.6
        c.set_line_width(4.5); c.move_to(x-w,yy-f); c.curve_to(x-w*.4,yy-w*.35,x,yy,x,yy); c.curve_to(x,yy,x+w*.4,yy-w*.35,x+w,yy-f); c.stroke()
class S: pass
def leer():
    q=S(); q.bg=L(W,H,lambda c:None); q.c=C.Context(q.bg); return q

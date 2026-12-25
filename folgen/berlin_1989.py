from art import *
NIGHT=[(0,(.03,.05,.13)),(.45,(.07,.12,.25)),(.7,(.16,.22,.36)),(1,(.24,.26,.36))]
DAWN=[(0,(.24,.33,.44)),(.4,(.50,.58,.64)),(.6,(.80,.77,.71)),(.75,(.95,.80,.62)),(1,(.9,.8,.7))]
BET=(.62,.63,.62); TEAL=(.10,.30,.34); LAMP=(1,.80,.45); SKIN=(.86,.66,.52)
COATS=[(.62,.20,.18),(.20,.36,.50),(.75,.55,.25),(.30,.42,.32),(.45,.30,.42),(.70,.66,.58),(.25,.27,.36),(.80,.42,.22)]
HAIR=[(.16,.11,.09),(.36,.23,.13),(.68,.52,.30),(.10,.09,.11),(.50,.46,.44)]
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in Berlin auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: neunzehnhundertneunundachtzig.",1,"Das Jahr 1989.")],txt=["Du wachst in Berlin auf.","Es ist 8 Uhr früh.","Das Jahr: 1989"],hl=2,min=6),
dict(say=[("Seit achtundzwanzig Jahren teilt eine Mauer deine Stadt.",3,"Seit 28 Jahren teilt eine Mauer deine Stadt.")],txt=["Seit 28 Jahren","teilt eine Mauer","deine Stadt."],hl=0,sfx=['wind']),
dict(say=[("Am Vormittag schreiben Beamte neue Regeln für Reisen in den Westen.",3)],txt=["Am Vormittag schreiben","Beamte neue Regeln für","Reisen in den Westen."],hl=2,hours=spin(8,11),sfx=['steps'],min=4.5),
dict(say=[("Kurz vor neunzehn Uhr liest ein Funktionär sie im Fernsehen vor.",3,"Kurz vor 19 Uhr liest ein Funktionär sie im Fernsehen vor.")],txt=["Kurz vor 19 Uhr","liest ein Funktionär","sie im Fernsehen vor."],hl=0,hours=spin(11,18.9),min=4.5),
dict(say=[("Ab wann gilt das?",1),("Sofort, unverzüglich.",1)],txt=["Ab wann gilt das?","„Sofort, unverzüglich.“"],hl=1,hours=18.95),
dict(say=[("Um zwanzig Uhr melden die Nachrichten:",2,"Um 20 Uhr melden die Nachrichten."),("Die Grenze geht auf.",1)],txt=["Um 20 Uhr melden","die Nachrichten:","Die Grenze geht auf."],hl=2,hours=spin(18.95,20),min=4.6),
dict(say=[("Tausende drängen zu den Übergängen.",2)],txt=["Tausende drängen","zu den Übergängen."],hl=0,hours=spin(20,22.5),sfx=['steps']),
dict(say=[("Um halb zwölf",1),("geht der Schlagbaum hoch.",1)],txt=["Um halb zwölf","geht der Schlagbaum hoch."],hl=1,hours=spin(22.5,23.5),sfx=['steps'],min=5),
dict(say=[("Kurz nach Mitternacht sind alle Übergänge in Berlin offen.",3)],txt=["Kurz nach Mitternacht","sind alle Übergänge","in Berlin offen."],hl=2,hours=spin(23.5,24.05),sfx=['bells'],min=4.8),
dict(say=[("Keine elf Monate später",1),("ist Deutschland wieder vereint.",2)],txt=["Keine 11 Monate später","ist Deutschland","wieder vereint."],hl=2,hours=8,min=4.8),
]
def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); c.fill()
def platte(c,x,b,w,h,nx,ny,col,win,seed,lit=.3):
    "Plattenbau: Raster aus Betonplatten und Fenstern"
    r=random.Random(seed); rect(c,x,b-h,w,h,col); rect(c,x+w*.4,b-h-h*.035,w*.16,h*.04,mix(col,(0,0,0),.2)); a,e=w/nx,h/ny
    for j in range(ny):
        for i in range(nx):
            on=r.random()<lit; rect(c,x+a*(i+.22),b-h+e*(j+.25),a*.56,e*.48,win if on else mix(col,(.08,.12,.2),.6))
    c.set_source_rgba(*mix(col,(0,0,0),.35),.6); c.set_line_width(max(1.2,e*.04))
    for j in range(1,ny): c.move_to(x,b-h+e*j); c.line_to(x+w,b-h+e*j)
    for i in range(1,nx): c.move_to(x+a*i,b-h); c.line_to(x+a*i,b)
    c.stroke()
def funkturm(c,x,b,h,col,hell):
    "schlanker Fernsehturm mit Kugel"
    c.set_source_rgb(*col); poly(c,[(x-h*.024,b),(x-h*.010,b-h*.56),(x+h*.010,b-h*.56),(x+h*.024,b)])
    rect(c,x-h*.006,b-h*.80,h*.012,h*.2)
    for k in range(5): rect(c,x-h*.0045,b-h*.80-h*.04*(k+1),h*.009,h*.041,(.75,.25,.2) if k%2 else CREAM)
    g=C.RadialGradient(x-h*.015,b-h*.61,0,x,b-h*.59,h*.05); g.add_color_stop_rgb(0,*mix(hell,(1,1,1),.4)); g.add_color_stop_rgb(1,*col); c.set_source(g); c.arc(x,b-h*.59,h*.048,0,2*pi); c.fill()
    rect(c,x-h*.047,b-h*.592,h*.094,h*.009,mix(col,(0,0,0),.5))
def mensch(c,x,y,s,k=0,arm='ab',ph=0,front=False,dark=0,gehen=False):
    "Mensch im Wintermantel; y=Boden, s=Groesse; arm: ab, hoch, wink"
    D=lambda q:mix(q,(.04,.06,.13),dark); co=D(COATS[k%8]); ha=D(HAIR[(k*3)%5]); c.save(); c.translate(x,y-(abs(sin(ph))*s*.03 if gehen else 0)); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND)
    c.set_source_rgb(*D((.13,.15,.22))); c.set_line_width(.105); u=sin(ph)*.09 if gehen else 0
    for q in(-1,1): c.move_to(q*.06,-.45); c.line_to(q*.07+q*u*.3,-.03-max(0,q*u)); c.stroke()
    c.set_source_rgb(*mix(co,(0,0,0),.12)); c.set_line_width(.10)
    for q in(-1,1):
        c.move_to(q*.13,-.88)
        if arm=='hoch' or(arm=='wink' and q>0): w=.05*sin(ph*1.3+q); c.line_to(q*.24+w*.4,-1.1); c.line_to(q*.21+w,-1.36); c.stroke(); c.set_source_rgb(*D(SKIN)); c.arc(q*.21+w,-1.42,.05,0,2*pi); c.fill(); c.set_source_rgb(*mix(co,(0,0,0),.12))
        else: c.line_to(q*.2,-.68); c.line_to(q*.18,-.5); c.stroke()
    c.set_source_rgb(*co); c.move_to(-.19,-.32); c.curve_to(-.19,-.7,-.2,-.97,-.07,-.98); c.line_to(.07,-.98); c.curve_to(.2,-.97,.19,-.7,.19,-.32); c.close_path(); c.fill()
    if front: c.set_source_rgb(*mix(co,(0,0,0),.3)); c.rectangle(-.008,-.95,.016,.62); c.fill()
    c.set_source_rgb(*D(COATS[(k+3)%8])); c.rectangle(-.09,-1.02,.18,.08); c.fill()
    c.set_source_rgb(*(D(SKIN) if front else ha)); c.arc(0,-1.13,.115,0,2*pi); c.fill()
    if front:
        c.set_source_rgb(*ha); c.arc(0,-1.155,.122,pi*.98,2.02*pi); c.fill(); c.set_source_rgb(*D((.15,.1,.1)))
        for q in(-1,1): c.arc(q*.042,-1.12,.013,0,2*pi); c.fill()
        c.set_line_width(.014); c.arc(0,-1.1,.05,.35,pi-.35); c.stroke()
    elif k%3==0: c.set_source_rgb(*D(COATS[(k+5)%8])); c.arc(0,-1.15,.125,pi,2*pi); c.fill(); c.rectangle(-.13,-1.17,.26,.04); c.fill()
    c.restore()
def mast(c,x,b,h,s=1,on=True):
    c.set_source_rgb(.18,.20,.25); c.rectangle(x-5*s,b-h,10*s,h); c.fill(); c.rectangle(x-5*s,b-h,64*s,8*s); c.fill()
    if on: glow(c,x+48*s,b-h+14*s,190*s,LAMP,.65); c.set_source_rgb(1,.95,.8); c.rectangle(x+26*s,b-h+7*s,42*s,9*s); c.fill()
def mauer(c,x0,x1,b,h,col,rohr=True,bunt=0,seed=1):
    r=random.Random(seed); rect(c,x0,b-h,x1-x0,h,col); x=x0; w=h/3
    while x<x1:
        w=min(w,x1-x); rect(c,x,b-h,w,h,mix(col,(0,0,0) if r.random()<.5 else (1,1,1),r.uniform(0,.08))); rect(c,x,b-h,max(2,h*.012),h,mix(col,(0,0,0),.35)); x+=w
    if bunt:
        c.save(); c.rectangle(x0,b-h*.86,x1-x0,h*.8); c.clip(); c.set_line_cap(C.LINE_CAP_ROUND); P=[(.85,.25,.35),(.2,.55,.7),(.95,.72,.2),(.35,.65,.4),(.9,.45,.2),(.95,.93,.88)]
        for _ in range(bunt):
            X=r.uniform(x0,x1); Y=b-h*r.uniform(.2,.65); z=h*r.uniform(.12,.24); q=r.choice(P); c.set_source_rgba(*q,.9); k=r.randrange(4); c.set_line_width(h*.045)
            if k==0: c.arc(X,Y,z,0,2*pi); c.stroke(); c.arc(X,Y,z*.45,0,2*pi); c.fill()
            elif k==1: c.move_to(X-z*1.4,Y); [c.line_to(X-z*1.4+z*.56*j,Y+(-1)**j*z*.5) for j in range(1,6)]; c.stroke()
            elif k==2: c.move_to(X,Y+z); c.curve_to(X-z*1.7,Y-z*.1,X-z*.7,Y-z*1.3,X,Y-z*.4); c.curve_to(X+z*.7,Y-z*1.3,X+z*1.7,Y-z*.1,X,Y+z); c.fill()
            else: c.move_to(X-z*1.5,Y+z*.4); c.curve_to(X-z*.5,Y-z*1.5,X+z*.4,Y+z*1.5,X+z*1.5,Y-z*.5); c.stroke()
        c.restore()
    if rohr:
        g=C.LinearGradient(0,b-h-h*.07,0,b-h+h*.09); g.add_color_stop_rgb(0,*mix(col,(1,1,1),.35)); g.add_color_stop_rgb(1,*mix(col,(0,0,0),.35)); c.set_source(g); c.rectangle(x0,b-h-h*.07,x1-x0,h*.15); c.fill()
def wachturm(c,x,b,h):
    rect(c,x-h*.07,b-h*.8,h*.14,h*.8,(.56,.57,.57)); rect(c,x+h*.02,b-h*.8,h*.05,h*.8,(.44,.45,.47)); rect(c,x-h*.13,b-h,h*.26,h*.23,(.66,.67,.66)); rect(c,x-h*.11,b-h*.95,h*.22,h*.10,(.12,.2,.27)); rect(c,x-h*.15,b-h*1.015,h*.30,h*.03,(.42,.43,.45))
    for k in(-.04,.04): rect(c,x+h*k-3,b-h*.95,6,h*.10,(.66,.67,.66))
    rect(c,x-3,b-h*1.13,6,h*.12,(.3,.3,.33)); 
def mikro(c,x,y,s,a,col=(.12,.13,.17)):
    c.save(); c.translate(x,y); c.rotate(a); c.set_source_rgb(.30,.32,.36); c.rectangle(-s*.035,-s,s*.07,s); c.fill(); c.set_source_rgb(*col); rr(c,-s*.10,-s*1.32,s*.2,s*.42,s*.1); c.set_source_rgba(1,1,1,.18); c.set_line_width(s*.012)
    for k in range(4): c.move_to(-s*.09,-s*(1.22-.07*k)); c.line_to(s*.09,-s*(1.22-.07*k)); c.stroke()
    c.restore()
def anzug(c,x,y,s,k,zettel=False,t=0):
    "Mann im Anzug hinter dem Tisch"
    su=[(.22,.25,.33),(.35,.33,.32),(.18,.20,.26),(.38,.34,.28)][k]; c.save(); c.translate(x,y); c.scale(s,s)
    c.set_source_rgb(*su); c.move_to(-.5,.1); c.curve_to(-.5,-.45,-.42,-.55,-.13,-.62); c.line_to(.13,-.62); c.curve_to(.42,-.55,.5,-.45,.5,.1); c.fill()
    c.set_source_rgb(.93,.92,.88); poly(c,[(-.12,-.62),(.12,-.62),(0,-.12)]); c.set_source_rgb(*[(.5,.18,.18),(.2,.3,.45),(.35,.36,.4),(.3,.4,.3)][k]); poly(c,[(-.035,-.56),(.035,-.56),(.05,-.22),(0,-.14),(-.05,-.22)])
    c.set_source_rgb(*SKIN); c.rectangle(-.08,-.74,.16,.15); c.fill(); c.save(); c.translate(0,-.88+(.012*sin(t*5) if zettel else 0)); c.scale(.17,.215); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
    c.set_source_rgb(*[(.45,.43,.42),(.30,.26,.24),(.62,.60,.58),(.2,.16,.14)][k]); c.save(); c.translate(0,-.95); c.scale(.185,.17); c.arc(0,0,1,pi*.95,2.05*pi); c.restore(); c.fill()
    c.set_source_rgb(.15,.1,.1); [(c.arc(q*.06,-.88,.014,0,2*pi),c.fill()) for q in(-1,1)]; c.set_line_width(.016); c.move_to(-.045,-.77); c.line_to(.045,-.77); c.stroke()
    if zettel:
        c.set_line_width(.15); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*mix(su,(0,0,0),.15)); w=.012*sin(t*4)
        for q in(-1,1): c.move_to(q*.42,-.3); c.line_to(q*.38,-.02); c.line_to(q*.24,-.16+w); c.stroke()
        c.set_source_rgb(1,.98,.92); c.rectangle(-.2,-.42+w,.4,.36); c.fill(); c.set_source_rgb(.5,.5,.55); [(c.rectangle(-.15,-.37+w+.06*j,.3-.05*(j%2),.014),c.fill()) for j in range(5)]
        c.set_source_rgb(*SKIN); [(c.arc(q*.21,-.17+w,.06,0,2*pi),c.fill()) for q in(-1,1)]
    c.restore()
def tor(c,x,b,s,col,hell):
    "klassizistisches Tor mit sechs Saeulen und Pferdewagen"
    rect(c,x-s*.62,b-s*.06,s*1.24,s*.06,mix(col,(0,0,0),.3)); rect(c,x-s*.56,b-s*.60,s*1.12,s*.55,mix(col,(.05,.05,.12),.72))
    for k in range(6):
        X=x-s*.56+k*s*.2075; g=C.LinearGradient(X,0,X+s*.082,0); g.add_color_stop_rgb(0,*mix(col,(0,0,0),.25)); g.add_color_stop_rgb(.4,*hell); g.add_color_stop_rgb(1,*mix(col,(0,0,0),.35)); c.set_source(g); c.rectangle(X,b-s*.60,s*.082,s*.55); c.fill(); rect(c,X-s*.01,b-s*.615,s*.102,s*.025,hell); rect(c,X-s*.01,b-s*.08,s*.102,s*.025,hell)
    rect(c,x-s*.59,b-s*.68,s*1.18,s*.075,hell); rect(c,x-s*.62,b-s*.70,s*1.24,s*.025,mix(col,(0,0,0),.15)); rect(c,x-s*.42,b-s*.80,s*.84,s*.105,col); rect(c,x-s*.45,b-s*.815,s*.90,s*.02,hell); rect(c,x-s*.17,b-s*.85,s*.34,s*.04,col)
    c.set_source_rgb(.25,.42,.38); B=b-s*.85; c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(4):
        X=x+(k-1.5)*s*.078; c.set_line_width(s*.012); [(c.move_to(X+q*s*.014,B),c.line_to(X+q*s*.014,B-s*.05),c.stroke()) for q in(-1,1)]; c.save(); c.translate(X,B-s*.07); c.scale(s*.026,s*.04); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); poly(c,[(X-s*.013,B-s*.09),(X-s*.012,B-s*.145),(X,B-s*.16),(X+s*.012,B-s*.145),(X+s*.013,B-s*.09)])
    poly(c,[(x-s*.022,B-s*.09),(x-s*.014,B-s*.21),(x+s*.014,B-s*.21),(x+s*.022,B-s*.09)]); c.arc(x,B-s*.225,s*.015,0,2*pi); c.fill(); poly(c,[(x-s*.01,B-s*.18),(x-s*.075,B-s*.23),(x-s*.05,B-s*.13)]); poly(c,[(x+s*.01,B-s*.18),(x+s*.075,B-s*.23),(x+s*.05,B-s*.13)])
    c.set_line_width(s*.008); c.move_to(x+s*.035,B-s*.1); c.line_to(x+s*.035,B-s*.29); c.stroke()
def baum(c,x,y,l,a):
    "rot-weisser Schlagbaum, Drehpunkt links"
    c.save(); c.translate(x,y); c.rotate(-a); rect(c,-90,-20,90,40,(.25,.27,.32)); n=9
    for k in range(n): rect(c,k*l/n,-15,l/n+1,30,(.80,.16,.14) if k%2==0 else (.96,.94,.90))
    c.set_source_rgb(1,.35,.2); c.arc(l,0,15,0,2*pi); c.fill(); glow(c,l,0,90,(1,.3,.15),.6); c.restore()
    rect(c,x-34,y-40,68,300,(.30,.33,.39)); rect(c,x-34,y-40,14,300,(.42,.45,.5)); c.set_source_rgb(.18,.2,.25); c.arc(x,y,22,0,2*pi); c.fill()
def auto(c,x,y,s,t):
    "kleiner Wagen von vorn"
    c.save(); c.translate(x,y+sin(t*17)*s*.004); c.scale(s,s); rect(c,-.42,-.12,.16,.14,(.06,.06,.09)); rect(c,.26,-.12,.16,.14,(.06,.06,.09))
    c.set_source_rgb(.50,.66,.68); rr(c,-.48,-.46,.96,.38,.08); poly(c,[(-.40,-.44),(-.30,-.80),(.30,-.80),(.40,-.44)]); c.set_source_rgb(.88,.88,.84); poly(c,[(-.31,-.80),(-.26,-.84),(.26,-.84),(.31,-.80)])
    c.set_source_rgb(.14,.2,.28); poly(c,[(-.33,-.47),(-.255,-.76),(.255,-.76),(.33,-.47)])
    for q in(-1,1): c.set_source_rgb(*mix(SKIN,(0,0,0),.25)); c.arc(q*.13,-.60,.06,0,2*pi); c.fill(); c.set_source_rgb(.25,.17,.12); c.arc(q*.13,-.615,.063,pi,2*pi); c.fill()
    rect(c,-.22,-.34,.44,.1,(.2,.24,.28)); [rect(c,-.21,-.335+k*.03,.42,.01,(.7,.72,.72)) for k in range(4)]; rect(c,-.50,-.15,1.0,.05,(.8,.8,.78)); rect(c,-.11,-.145,.22,.045,(.97,.97,.92))
    for q in(-1,1): glow(c,q*.35,-.31,.42,(1,.95,.7),.75); c.set_source_rgb(1,.98,.88); c.arc(q*.35,-.31,.075,0,2*pi); c.fill()
    c.restore()
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,DAWN); glow(c,760,1330,560,(1,.86,.62),.8); funkturm(c,430,1560,700,(.42,.47,.54),(.85,.84,.8))
        def stadt(c): [platte(c,x,1700,w,h,nx,ny,co,LAMP,s,.28) for x,w,h,nx,ny,co,s in((150,250,250,7,7,(.52,.56,.60),1),(560,300,310,8,9,(.56,.58,.60),2),(880,260,230,7,6,(.50,.53,.58),3),(1130,240,290,6,8,(.55,.56,.58),4))]; rect(c,0,1600,1400,200,(.36,.40,.42)); platte(c,20,1760,330,300,8,7,(.66,.64,.60),LAMP,5,.35); platte(c,700,1780,420,250,10,6,(.68,.65,.60),LAMP,6,.35)
        q.a=L(1400,H,stadt)
        def room(c):
            c.set_source_rgb(.62,.42,.20); c.paint()
            for y in range(0,24):
                for x in range(0,15):
                    X=x*96+(y%2)*48; Y=y*84; c.set_source_rgb(.74,.52,.24); c.arc(X,Y,36,0,2*pi); c.fill(); c.set_source_rgb(.50,.29,.15); c.arc(X,Y,20,0,2*pi); c.fill()
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(300,900,700,740); c.fill(); c.set_operator(C.OPERATOR_OVER); w=(.93,.91,.85)
            for a in((270,870,760,36),(270,880,36,780),(994,880,36,780),(636,880,28,780),(270,1040,760,20)): rect(c,*a,w)
            rect(c,230,1640,840,44,w); rect(c,230,1684,840,10,(.6,.56,.5)); rect(c,300,1720,700,220,(.80,.78,.72)); [rect(c,320+k*68,1735,44,205,(.70,.68,.62)) for k in range(10)]
            c.set_source_rgb(.36,.20,.12); rr(c,700,1530,250,112,14); rect(c,714,1546,120,80,(.78,.68,.48)); [rect(c,714,1552+k*11,120,3,(.45,.32,.2)) for k in range(7)]; rect(c,846,1552,90,26,(.96,.85,.55)); c.set_source_rgb(.85,.78,.62); [(c.arc(866+k*48,1608,13,0,2*pi),c.fill()) for k in range(2)]; c.set_source_rgb(.6,.6,.6); c.set_line_width(5); c.move_to(925,1532); c.line_to(985,1400); c.stroke()
            c.set_source_rgb(.70,.32,.20); poly(c,[(365,1560),(475,1560),(455,1640),(385,1640)]); c.set_source_rgb(.20,.40,.24); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND)
            for d in(-75,-42,-12,18,50,80): c.move_to(420+d*.2,1562); c.curve_to(420+d*.4,1500,420+d,1470,420+d*1.15,1455+abs(d)*.4); c.stroke()
        q.f=L(1300,H,room)
    if i==1:
        sky(c,W,H,DAWN); glow(c,250,1130,480,(1,.88,.66),.7); q.a=L(1400,H,lambda c:houses(c,-20,1400,1290,90,170,7,(.42,.43,.49),LAMP,.12))
        def streifen(c):
            mauer(c,0,1500,1370,150,BET); rect(c,0,1370,1500,600,(.72,.66,.54)); c.set_source_rgba(.55,.49,.38,.6); c.set_line_width(3)
            for k in range(14): y=1384+k*9; c.move_to(0,y); c.line_to(1500,y); c.stroke()
            rect(c,0,1520,1500,70,(.52,.53,.54)); rect(c,0,1552,1500,4,(.40,.41,.43)); rect(c,0,1590,1500,400,(.50,.52,.38)); [mast(c,x,1520,330,1) for x in(60,480,900,1320)]
            wachturm(c,760,1640,640)
        q.b=L(1500,H,streifen)
        def zaun(c):
            c.set_source_rgb(.22,.24,.29)
            for k in range(9): c.rectangle(k*200+20,1650,14,400); c.fill()
            c.set_line_width(4); [(c.move_to(0,y),c.line_to(1700,y),c.stroke()) for y in(1670,1710,1750,1790,1830,1870)]; c.set_line_width(2)
            for x in range(0,1700,22): c.move_to(x,1668); c.line_to(x,H); c.stroke()
        q.f=L(1700,H,zaun)
    if i==2:
        c.set_source_rgb(.36,.44,.42); c.paint(); rect(c,90,840,420,420,(.86,.88,.84)); 
        for k in range(15): rect(c,90,846+k*28,420,20,(.70,.76,.74))
        c.set_source_rgb(.30,.33,.33); c.set_line_width(14); c.rectangle(90,840,420,420); c.stroke(); glow(c,300,1050,480,CREAM,.35); [rect(c,650+k*58,1010,48,210,[(.55,.25,.2),(.25,.35,.42),(.62,.52,.3)][k%3]) for k in range(7)]; [rect(c,660+k*58,1050,28,50,CREAM) for k in range(7)]; rect(c,620,1220,500,20,(.32,.22,.15))
        rect(c,0,1560,W,400,(.45,.28,.17)); rect(c,0,1560,W,14,(.60,.40,.25))
    if i in(3,4):
        sky(c,W,H,[(0,(.05,.14,.18)),(.5,TEAL),(1,(.07,.18,.22))]); 
        for k in range(18): g=C.LinearGradient(k*62,0,k*62+62,0); g.add_color_stop_rgba(0,0,0,0,.28); g.add_color_stop_rgba(.5,.5,.8,.8,.10); g.add_color_stop_rgba(1,0,0,0,.28); c.set_source(g); c.rectangle(k*62,0,62,H); c.fill()
        glow(c,540,1150,620,LAMP,.3)
    if i==5:
        c.set_source_rgb(.23,.17,.20); c.paint(); [rect(c,k*90,0,45,1560,(.26,.19,.22)) for k in range(13)]; rect(c,0,1560,W,400,(.17,.11,.12)); glow(c,930,1010,420,LAMP,.55)
        c.set_source_rgb(.95,.72,.40); poly(c,[(850,1040),(890,900),(990,900),(1030,1040)]); rect(c,934,1040,12,520,(.3,.22,.18)); rect(c,120,1420,640,150,(.36,.21,.13)); [rect(c,140+k*205,1440,190,110,(.44,.27,.16)) for k in range(3)]
        c.set_source_rgb(.30,.18,.12); rr(c,150,960,580,460,26); c.set_source_rgb(.10,.10,.12); rr(c,180,990,430,400,30); [rect(c,632,1120+k*18,72,7,(.16,.1,.08)) for k in range(13)]; c.set_source_rgb(.75,.7,.6); [(c.arc(668,1020+k*52,17,0,2*pi),c.fill()) for k in range(2)]; c.set_source_rgb(.6,.6,.62); c.set_line_width(5); [(c.move_to(440,962),c.line_to(440+d,850),c.stroke()) for d in(-90,90)]
    if i in(6,7):
        sky(c,W,H,NIGHT); r=random.Random(3); [(c.set_source_rgba(1,1,1,r.uniform(.2,.7)),c.arc(r.uniform(0,W),r.uniform(700,1050),r.uniform(1,3),0,2*pi),c.fill()) for _ in range(40)]; houses(c,-20,1100,1330,90,170,17,(.09,.12,.21),LAMP,.35)
        glow(c,540,1250,560,LAMP,.45); c.set_source_rgb(.30,.36,.42); c.set_line_width(20); c.move_to(-60,1330); c.curve_to(200,900,880,900,1140,1330); c.stroke(); c.set_line_width(12); c.move_to(-10,1330); c.curve_to(240,1010,840,1010,1090,1330); c.stroke(); c.set_line_width(7)
        for k in range(1,20):
            u=k/20; X=-60+1200*u; Y=1330-430*3*u*(1-u); c.move_to(X,Y); c.line_to(X,1330); c.stroke()
        rect(c,0,1320,W,26,(.24,.29,.35)); rect(c,0,1346,W,600,(.17,.19,.25)); [mast(c,x,1400,360,1.1) for x in(110,900)]
        rect(c,860,1230,170,190,(.62,.64,.60)); rect(c,880,1255,130,70,(1,.86,.55)); rect(c,846,1215,198,20,(.35,.38,.42))
    if i==8:
        sky(c,W,H,NIGHT); glow(c,540,1200,720,LAMP,.6); tor(c,540,1440,590,(.72,.56,.34),(.95,.80,.52)); q.f=L(1300,H,lambda c:(mauer(c,0,1300,1640,240,BET,False,17,6),rect(c,0,1390,1300,16,(.80,.80,.76))))
    if i==9:
        sky(c,W,H,[(0,(.30,.45,.62)),(.4,(.62,.66,.70)),(.6,(.96,.78,.55)),(.72,(1,.88,.62)),(1,(1,.93,.78))]); glow(c,540,1330,640,(1,.93,.68),1); c.set_source_rgb(1,.97,.85); c.arc(540,1330,105,0,2*pi); c.fill(); houses(c,-20,1100,1420,60,120,27,(.62,.50,.50)); funkturm(c,205,1420,420,(.60,.50,.52),(.9,.8,.7)); rect(c,0,1415,W,600,(.55,.54,.40))
        def w(c): mauer(c,-10,330,1590,430,BET,True,5,12); mauer(c,750,1100,1590,430,BET,True,5,17); c.set_source_rgb(*mix(BET,(0,0,0),.15)); poly(c,[(330,1600),(620,1650),(560,1690),(250,1640)]); [poly(c,[(x,1640+z),(x+30,1610+z),(x+62,1640+z)]) for x,z in((690,10),(735,34),(640,60),(300,70))]
        q.f=L(W,H,w)
    return q
def masse(c,t,reihen,seed,push=0,dark=.25,hoch=.15,gehen=True,front=False):
    r=random.Random(seed)
    for j,(y,s,n) in enumerate(reihen):
        for k in range(n):
            x=(k+.5)*1160/n-40+r.uniform(-.2,.2)*1000/n; a='hoch' if r.random()<hoch else 'wink' if r.random()<hoch else 'ab'; mensch(c,x,y+r.uniform(-8,8)-push*t,s*r.uniform(.92,1.06),r.randrange(40),a,t*5+k*1.7+j,front,max(0,dark-.0*j),gehen)
def blitz(c,t,pts,seed=0):
    for k,(x,y) in enumerate(pts):
        u=(t*.9+k*.37+seed)%1.3
        if u<.16: glow(c,x,y,260,(1,1,1),.9*(1-u/.16)); c.set_source_rgba(1,1,1,1-u/.16); c.arc(x,y,20,0,2*pi); c.fill()
def draw(q,i,t,p,c,F):
    if i==0:
        for k in range(3): smoke(c,330+k*230,1420,t+k*4,(.9,.88,.86),.3,8,.45,60,k)
        put(c,q.a,-120-50*p); birds(c,t,7,1090,(.22,.26,.33),45); z=1+.08*p*p; c.translate(540,1300); c.scale(z,z); c.translate(-650,-1300); put(c,q.f); o=ease((t-.15)/1.4)
        for d in(-1,1):
            w=350*(1-o*.68); x=650+d*350; g=C.LinearGradient(x-d*w,0,x,0); g.add_color_stop_rgba(0,.98,.95,.88,.75); g.add_color_stop_rgba(1,.98,.95,.88,.95); c.set_source(g); c.move_to(x+d*30,890); c.line_to(x-d*w,890); s=8*sin(t*1.3+d); c.curve_to(x-d*w*.95+s,1150,x-d*w*.9+s,1350,x-d*w*.85+s,1520); c.line_to(x+d*30,1520); c.fill(); c.set_source_rgba(.75,.68,.58,.5); c.set_line_width(4)
            for k in range(1,6): c.move_to(x-d*w*k/6,892); c.line_to(x-d*w*k/6*.88+s*k/6,1518); c.stroke()
        rect(c,250,868,800,24,(.45,.28,.17))
    elif i==1:
        put(c,q.a,-60-30*p); put(c,q.b,-110-90*p)
        c.set_source_rgb(.20,.25,.22); [person(c,250+k*70+42*t,1588,150,t*5+k*.4,False,False) for k in range(2)]
        birds(c,t*1.5,12,1080,(.18,.2,.27),80); put(c,q.f,-100-190*p)
    elif i==2:
        put(c,q.bg); typ=t*9; ln=min(6.99,1+t*1.25); up=ln//1*34; k0=typ%1
        rect(c,320,1290-up-40,440,420+up,(.99,.97,.91)); c.set_source_rgb(.25,.25,.32)
        for j in range(int(ln)+1):
            w=360*(1 if j<int(ln) else ln%1)*(1 if j%3!=2 or j>=int(ln) else .6); y=1280-(int(ln)-j)*34; r=random.Random(j); x=358
            while x<358+w: v=r.uniform(20,62); c.rectangle(x,y,min(v,358+w-x),11); c.fill(); x+=v+11
        c.set_source_rgb(.12,.13,.16); rr(c,190,1300,700,58,28); [(c.set_source_rgb(.35,.37,.4),rr(c,x,1308,46,42,12)) for x in(160,874)]
        c.set_source_rgb(.22,.42,.44); c.move_to(210,1350); c.line_to(870,1350); c.line_to(960,1660); c.curve_to(960,1700,120,1700,120,1660); c.close_path(); c.fill(); c.set_source_rgb(.30,.52,.53); poly(c,[(230,1362),(850,1362),(866,1420),(214,1420)]); c.set_source_rgb(.07,.09,.12); c.move_to(410,1424); c.curve_to(440,1360,640,1360,670,1424); c.fill()
        c.set_source_rgb(.65,.67,.68); c.set_line_width(6); c.move_to(540,1420); c.line_to(540+60*sin(int(typ)*2.1)*(1-k0),1420-110*abs(sin(k0*pi))); c.stroke()
        for j in range(4):
            for k in range(11 if j<3 else 1):
                y=1462+j*52; x=248+k*56+j*8-(k-5)*-3*j; dn=(int(typ)*7)%33==j*11+k
                if j==3: c.set_source_rgb(.90,.87,.78); rr(c,350,y-8,380,34,16); continue
                c.set_source_rgb(.09,.12,.15); c.arc(x,y+6,23,0,2*pi); c.fill(); c.set_source_rgb(*(AMB if dn else (.92,.89,.80))); c.arc(x,y+(5 if dn else 0),19,0,2*pi); c.fill()
        c.set_source_rgb(.90,.88,.82); rr(c,950,1585,110,115,18); c.set_line_width(12); c.arc(948,1640,28,pi/2,1.5*pi); c.stroke(); smoke(c,1005,1580,t+6,(1,1,1),.25,7,.35,20)
    elif i==3:
        put(c,q.bg); z=1+.07*p; c.translate(540,1300); c.scale(z,z); c.translate(-540,-1300)
        for x,k in((110,1),(970,3),(330,2),(760,0)):
            if x!=760: anzug(c,x,1500,330,k,False,t)
        anzug(c,650,1510,390,0,True,t); rect(c,-60,1490,1200,300,(.52,.34,.20)); rect(c,-60,1490,1200,16,(.72,.50,.30)); [rect(c,k*170-20,1520,150,190,(.46,.29,.17)) for k in range(7)]
        [mikro(c,x,1500,110,a) for x,a in((500,.35),(560,.2),(760,-.25),(820,-.4),(200,.1),(960,-.1))]
        for k in range(6):
            x=70+k*195; y=1800+20*(k%2); c.set_source_rgb(.04,.09,.12); c.arc(x,y-70,62,0,2*pi); c.fill(); rr(c,x-120,y-15,240,300,70)
            if k%2: rr(c,x-20,y-190,120,76,10); c.set_source_rgb(.3,.42,.46); c.arc(x+40,y-152,22,0,2*pi); c.fill()
        blitz(c,t,[(300,1630),(690,1620),(1050,1640)])
    elif i==4:
        put(c,q.bg); c.save(); c.translate(540,1220+6*sin(t*2.2)); c.rotate(-.05+.012*sin(t*3)); z=1+.12*p; c.scale(z,z); rect(c,-262,-318,540,650,(0,0,0),.25); rect(c,-275,-330,550,650,(.98,.96,.89)); c.set_source_rgb(.18,.24,.45); c.set_line_width(5); c.set_line_cap(C.LINE_CAP_ROUND)
        for j in range(9):
            y=-265+j*62; r=random.Random(j+4); x=-225; c.move_to(x,y); e=r.uniform(120,225)
            while x<e:
                v=r.uniform(9,17); c.curve_to(x+v*.3,y-r.uniform(14,30),x+v*.7,y+r.uniform(2,13),x+v,y); x+=v
                if r.random()<.17: x+=20; c.stroke(); c.move_to(x,y)
            c.stroke()
        a=ease((t-1.9)/.6); c.set_source_rgba(.82,.2,.16,.95); c.set_line_width(11)
        if a>0: c.save(); c.scale(1,.27); c.arc(0,170/.27,215,-2.4,-2.4+2*pi*a); c.restore(); c.stroke()
        for d in(-1,1):
            c.save(); c.translate(d*272,150); c.scale(d,1); c.set_source_rgb(.20,.23,.31); poly(c,[(70,-60),(420,40),(420,300),(50,110)]); c.set_source_rgb(.94,.93,.9); poly(c,[(48,-62),(84,-62),(66,118),(28,104)]); c.set_source_rgb(*mix(SKIN,(0,0,0),.1)); rr(c,-10,-75,80,170,34); c.set_source_rgb(*SKIN); c.save(); c.rotate(-.25); rr(c,-74,-46,125,48,24); c.restore(); c.restore()
        c.restore(); [mikro(c,x,1790,s,a) for x,s,a in((330,250,.30),(470,215,.12),(610,215,-.1),(760,250,-.3))]; blitz(c,t,[(130,1000),(960,960)],.4)
    elif i==5:
        put(c,q.bg); fl=.85+.08*sin(t*13); c.save(); c.set_source_rgb(0,0,0); rr(c,198,1008,394,364,26); c.rectangle(204,1014,382,352); c.clip(); sky(c,W,1400,[(0,(.10,.25,.50)),(.8,(.18,.42,.68)),(1,(.25,.5,.75))]); g=ease((t-1.8)/1.2)*88
        rect(c,204,1290,382,90,(.35,.52,.35)); mauer(c,120-g,395-g,1300,140,(.80,.80,.78)); mauer(c,395+g,670+g,1300,140,(.80,.80,.78))
        if g>20: c.set_source_rgba(*AMB,min(1,g/80)); y=1345-14*abs(sin(t*4)); poly(c,[(395,y-150),(345,y-85),(377,y-85),(377,y),(413,y),(413,y-85),(445,y-85)])
        rect(c,204,1014,382,40,(.06,.14,.32)); [rect(c,225+k*62,1028,48,10,CREAM) for k in range(4)]; c.restore(); glow(c,395,1190,560,(.45,.68,1),.30*fl)
        u=ease((t-2.5)/.5); c.set_line_cap(C.LINE_CAP_ROUND)
        mensch(c,800,1900-60*u,470,1,'hoch' if u>.4 else 'ab',t*7,False,.45); mensch(c,330,1960,420,9,'ab',t,False,.5); mensch(c,540,1965,400,4,'ab',t,False,.5)
        c.set_source_rgb(.42,.22,.16); rr(c,130,1690,820,330,60); c.set_source_rgb(.50,.28,.19); rr(c,150,1700,380,200,40); rr(c,550,1700,380,200,40)
    elif i==6:
        put(c,q.bg); c.set_source_rgb(.10,.15,.14); [person(c,x,1425,150,0,False,False) for x in(420,560,700)]; baum(c,250,1400,560,0)
        z=1-.06*p; masse(c,t,[(1500,165,9),(1560,195,8),(1640,235,7),(1750,290,6),(1900,370,5)],8,9,.28,.14); [glow(c,90+k*180,1330+k%3*70-(t*25+k*17)%60,60,(.9,.93,1),.10) for k in range(6)]
    elif i==7:
        put(c,q.bg); o=ease((t-1.5)/1.3); g=max(0,t-1.9); r=random.Random(4); R=[]
        for k in range(30):
            lane=r.uniform(-1,1); d=1+k*.21+r.uniform(0,.12); d2=max(.02,d-g*.75); s=430/(d2+1.25); y=1330+s*1.22+35; x=540+lane*(200+s*1.35); R.append((y,x,s,k))
        ay=1.7-g*.55; s=560/(max(.05,ay)+1.0); R.append((1330+s*.98,560,s*.95,-1)); R.sort()
        for y,x,s,k in R:
            if k<0: auto(c,x,y,s,t)
            else: mensch(c,x,y,s,k,'hoch' if o>.3 and k%3 else 'wink' if o>.3 else 'ab',t*7+k,True,.12,g>0)
        baum(c,130,1500,830,1.25*o); glow(c,540,1400,500,LAMP,.15*o)
    elif i==8:
        put(c,q.bg); blitz(c,t,[(200,1330),(880,1300)],.2); [mensch(c,20+k*88,1400,165+12*(k*7%4),k*5+2,('hoch','wink','hoch','ab')[k%4],t*5+k*1.3,True,.08) for k in range(13)]; put(c,q.f,-90-60*p)
        masse(c,t,[(1720,250,7),(1860,330,6)],15,0,.42,.38,True); blitz(c,t,[(150,1560),(610,1530),(960,1580)],.7)
    elif i==9:
        put(c,q.bg); birds(c,t,11,1010,(.38,.34,.42),60)
        c.set_source_rgb(.35,.33,.36); c.rectangle(872,900,9,520); c.fill()
        for j,co in enumerate(((.10,.09,.10),(.78,.14,.13),(.98,.77,.18))):   # Fahne
            c.set_source_rgb(*co); f=lambda x:9*sin(x/32-t*5)*(x/190); c.move_to(872,910+j*42); [c.line_to(872-x,910+j*42+f(x)) for x in range(0,200,8)]; [c.line_to(872-x,953+j*42+f(x)) for x in range(192,-1,-8)]; c.fill()
        put(c,q.f); u=ease(t/2.3); h=u>.95
        for d,k in((-1,0),(1,1)): mensch(c,540+d*(230-172*u),1720,370,k,'hoch' if u>.6 else 'ab',t*6*(1-u*.8)+k,False,.12,not h)
        for d,k,y in((-1,12,1660),(1,5,1660)): mensch(c,540+d*470-d*60*p,y+90,300,k,'wink',t*5+d,False,.2)

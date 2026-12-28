from art import *
MORN=[(0,(.16,.42,.60)),(.35,(.42,.70,.80)),(.58,(.98,.82,.66)),(.7,(1,.66,.50)),(1,(.95,.6,.45))]
TAG=[(0,(.10,.36,.62)),(.45,(.34,.66,.84)),(.8,(.80,.92,.94)),(1,(.9,.95,.93))]
WHITE=(.96,.95,.91); SCHW=(.11,.12,.15); ROT=(.80,.26,.18); GOLD=(.88,.64,.22); GRAU=(.62,.64,.68); LAMP=(1,.82,.48)
HAUT=[(.90,.70,.56),(.55,.36,.25),(.80,.58,.42),(.94,.76,.62),(.40,.26,.19)]
KLEID=[(.93,.55,.18),(.16,.55,.58),(.90,.36,.34),(.96,.80,.34),(.35,.45,.72),(.95,.93,.86),(.55,.66,.30),(.82,.42,.58)]
HAAR=[(.25,.15,.09),(.70,.48,.22),(.10,.08,.08),(.45,.26,.13),(.55,.52,.50)]
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in Florida auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: neunzehnhundertneunundsechzig.",1,"Das Jahr 1969.")],txt=["Du wachst in Florida auf.","Es ist 8 Uhr früh.","Das Jahr: 1969"],hl=2,min=6),
dict(say=[("Rund eine Million Menschen warten auf einen Start.",3)],txt=["Rund eine Million","Menschen warten","auf einen Start."],hl=0,min=4.6,sfx=['wind']),
dict(say=[("Auf der Rampe steht eine Rakete,",2),("rund hundertzehn Meter hoch.",1,"rund 110 Meter hoch.")],txt=["Auf der Rampe","steht eine Rakete,","rund 110 Meter hoch."],hl=2,min=5),
dict(say=[("Ganz oben sitzen seit rund einer Stunde",2),("drei Astronauten.",1,"3 Astronauten.")],txt=["Ganz oben sitzen","seit rund einer Stunde","drei Astronauten."],hl=2,hours=lambda t:8+.02*t,sfx=['wind'],min=4.8),
dict(say=[("Um neun Uhr zweiunddreißig hebt sie ab.",2,"Um 9.32 Uhr hebt sie ab.")],txt=["Um 9:32 Uhr","hebt sie ab."],hl=0,hours=spin(8.1,9.54),booms=[1.0,2.2],sfx=['rumble'],min=5),
dict(say=[("Zwölf Minuten später",1,"12 Minuten später"),("kreisen die drei um die Erde.",2)],txt=["Zwölf Minuten später","kreisen die drei","um die Erde."],hl=0,hours=spin(9.54,9.74),min=4.6),
dict(say=[("Vier Tage nach dem Start",1),("landet die Fähre auf dem Mond.",2)],txt=["Vier Tage nach dem Start","landet die Fähre","auf dem Mond."],hl=2,hours=spin(9.74,16.28),sfx=['rumble'],min=5),
dict(say=[("Zum ersten Mal",1),("betritt ein Mensch den Mond.",2)],txt=["Zum ersten Mal","betritt ein Mensch","den Mond."],hl=0,hours=spin(16.28,22.93),min=5),
dict(say=[("Mehrere hundert Millionen Menschen sehen im Fernsehen zu.",3)],txt=["Mehrere hundert","Millionen Menschen","sehen im Fernsehen zu."],hl=1,hours=lambda t:22.95+.01*t,min=4.2),
dict(say=[("Acht Tage nach dem Start",1,"8 Tage nach dem Start"),("landen alle drei sicher im Pazifik.",2)],txt=["Acht Tage nach dem Start","landen alle drei","sicher im Pazifik."],hl=2,hours=spin(10.9,12.84),sfx=['wind'],min=5.4),
]
def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def rr(c,x,y,w,h,r,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); c.fill()
def ov(c,x,y,a,b,col=None,al=1):
    if col: c.set_source_rgba(*col,al)
    c.save(); c.translate(x,y); c.scale(a,b); c.new_sub_path(); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
def hg(c,x0,x1,col,hi=.12,lo=.35):
    g=C.LinearGradient(x0,0,x1,0); g.add_color_stop_rgb(0,*mix(col,(.1,.15,.3),lo*.5)); g.add_color_stop_rgb(.3,*mix(col,(1,1,1),hi)); g.add_color_stop_rgb(1,*mix(col,(.1,.15,.3),lo)); c.set_source(g)
def ln(c,pts,w,col=None):
    if col: c.set_source_rgb(*col)
    c.set_line_width(w); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
def sterne(c,t,y1,n=130,seed=2):
    r=random.Random(seed)
    for k in range(n): ov(c,r.uniform(0,W),r.uniform(0,1)*y1,*(r.uniform(1,3.2),)*2,(1,1,1),r.uniform(.25,.9)*(.75+.25*sin(t*2+k)))
def saturn(c,x,b,h,ab=0):
    "Mondrakete; x Mitte, b Boden, h Gesamthoehe; ab: erst ab dieser Hoehe (m) zeichnen"
    m=h/110.6; Y=lambda q:b-q*m
    def zyl(y0,y1,d0,d1,col):
        hg(c,x-d0*m/2,x+d0*m/2,col); poly(c,[(x-d0*m/2,Y(y0)),(x-d1*m/2,Y(y1)),(x+d1*m/2,Y(y1)),(x+d0*m/2,Y(y0))])
    if ab<67:
        for d in(-4,0,4): hg(c,x+(d-1.8)*m,x+(d+1.8)*m,(.35,.33,.34)); poly(c,[(x+(d-.9)*m,Y(1)),(x+(d-1.8)*m,Y(-4)),(x+(d+1.8)*m,Y(-4)),(x+(d+.9)*m,Y(1))])
        for d in(-1,1): c.set_source_rgb(*mix(WHITE,SCHW,.25)); poly(c,[(x+d*5*m,Y(8)),(x+d*9*m,Y(1.5)),(x+d*9*m,Y(-1)),(x+d*5*m,Y(0))])
        zyl(0,42,10.1,10.1,WHITE); zyl(42,67,10.1,10.1,WHITE)
        for y0,y1,xs in((0,9,(-5.05,0)),(26,37,(-5.05,0)),(9,15,(0,))):
            for d in xs: rect(c,x+d*m,Y(y1),2.52*m,(y1-y0)*m,SCHW)
        for q in(18,24,42,46,64): rect(c,x-5.05*m,Y(q),10.1*m,.35*m,mix(WHITE,SCHW,.35))
        rect(c,x-5.05*m,Y(46),10.1*m,4*m,SCHW,.9); c.set_source_rgb(*ROT)
        for k,l in enumerate('USA'): text(c,l,x+2.6*m,Y(23.5-k*3.1),3*m,ROT)
    zyl(67,73,10.1,6.6,WHITE); zyl(73,84,6.6,6.6,WHITE); rect(c,x-3.3*m,Y(76),3.3*m,3*m,SCHW); rect(c,x-3.3*m,Y(85),6.6*m,1.1*m,SCHW)
    zyl(84.9,92.5,6.6,3.9,WHITE); zyl(92.5,99.5,3.9,3.9,(.80,.82,.85)); rect(c,x-1.95*m,Y(94.3),3.9*m,.25*m,SCHW,.5)
    zyl(99.5,103,3.9,.9,WHITE)
    c.set_line_width(max(1,.16*m)); c.set_source_rgb(*mix(ROT,SCHW,.2))
    for d in(-1,1): c.move_to(x+d*.55*m,Y(102.6)); c.line_to(x+d*.3*m,Y(105.8)); c.stroke()
    for k in range(3): q=102.8+k; c.move_to(x-.5*m,Y(q)); c.line_to(x+.4*m,Y(q+1)); c.stroke()
    zyl(105.6,109.4,.75,.75,WHITE); zyl(109.4,110.6,.75,.1,WHITE)
def turm(c,x,b,h,arm=1):
    "roter Startturm links neben der Rakete, x=rechte Kante"
    m=h/110.6; w=12*m; c.set_source_rgb(*ROT); n=17; s=112*m/n
    for d in(0,w*.5,w): rect(c,x-d-.5*m,b-112*m,1*m,112*m,mix(ROT,SCHW,.1 if d else 0))
    for k in range(n+1): rect(c,x-w-.5*m,b-k*s-.4*m,w+m,.8*m,ROT)
    c.set_line_width(.5*m); c.set_source_rgb(*mix(ROT,SCHW,.2))
    for k in range(n):
        for d in(0,w/2): c.move_to(x-d,b-k*s); c.line_to(x-d-w/2,b-(k+1)*s); c.move_to(x-d-w/2,b-k*s); c.line_to(x-d,b-(k+1)*s); c.stroke()
    ln(c,[(x-w*1.3,b-119*m),(x+13*m,b-119*m)],1.4*m,ROT); ln(c,[(x-w*.5,b-112*m),(x-w*.5,b-124*m),(x+11*m,b-119*m)],.6*m); ln(c,[(x-w*.5,b-124*m),(x-w*1.2,b-119*m)],.6*m)
    if arm:
        for q in(14,40,48,64,72,82,93): rect(c,x,b-q*m,(6 if q<66 else 8.4 if q<90 else 9.6)*m*arm,2*m,mix(ROT,SCHW,.12)); rect(c,x,b-q*m,(6 if q<66 else 8)*m*arm,.5*m,mix(ROT,(1,1,1),.25))
def mensch(c,x,y,s,k=0,arm='ab',ph=0,dark=0,kittel=False):
    "Leute um 1969, meist von hinten"
    D=lambda q:mix(q,(.04,.05,.12),dark); co=D(KLEID[k%8]); h=D(HAUT[(k*3)%5]); ha=D(HAAR[(k*2+k//5)%5]); frau=k%2==0 and not kittel
    if kittel: co=D(WHITE)
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.012*sin(ph+k)); c.set_line_cap(C.LINE_CAP_ROUND)
    ln(c,[(-.06,-.45),(-.07,-.04)],.075,co if kittel else h if frau or k%3 else D((.25,.30,.42))); ln(c,[(.06,-.45),(.07,-.04)],.075)
    if frau: c.set_source_rgb(*co); c.move_to(-.10,-.95); c.line_to(.10,-.95); c.curve_to(.15,-.8,.10,-.7,.19,-.36); c.line_to(-.19,-.36); c.curve_to(-.10,-.7,-.15,-.8,-.10,-.95); c.fill(); rect(c,-.17,-.43,.34,.035,D(WHITE))
    else: rr(c,-.135,-.56,.27,.26,.03,co if kittel else D(((.25,.30,.42),(.70,.60,.42),(.45,.32,.24))[k%3])); rr(c,-.155,-.96,.31,.46,.07,co); [rect(c,-.155,-.86+j*.12,.31,.03,D(WHITE)) for j in range(3)] if k%3==0 and not kittel else None
    w=.03*sin(ph*2+k)
    for q in(-1,1):
        if arm=='hoch': P=[(q*.13,-.90),(q*.23,-1.10),(q*(.20+w),-1.36)]
        elif arm=='auge': P=[(q*.13,-.90),(q*.24,-.98),(q*.09,-1.10)]
        elif arm=='zeig' and q>0: P=[(.13,-.90),(.26,-1.04),(.42,-1.18+w)]
        else: P=[(q*.13,-.90),(q*.19,-.70),(q*.17,-.52)]
        ln(c,P[:2],.085,co); ln(c,P[1:],.06,h)
    rect(c,-.035,-1.02,.07,.09,h); ov(c,0,-1.1,.085,.105,h)
    c.set_source_rgb(*ha)
    if frau: ov(c,0,-1.13,.105,.11); rr(c,-.10,-1.15,.20,.22 if k%4 else .10,.05); 
    else: ov(c,0,-1.13,.092,.095)
    if k%5==3: ov(c,0,-1.17,.17,.035,D((.94,.84,.58))); rr(c,-.085,-1.26,.17,.10,.04)
    c.restore()
def auto(c,x,b,s,col,dark=0):
    "Kombi von hinten/seitlich vereinfacht, Seitenansicht"
    D=lambda q:mix(q,(.04,.05,.12),dark); c.save(); c.translate(x,b); c.scale(s,s)
    c.set_source_rgb(*D(col)); c.move_to(-1,-.16); c.line_to(-1,-.42); c.line_to(-.93,-.46); c.line_to(-.86,-.72); c.line_to(.18,-.72); c.line_to(.42,-.47); c.line_to(.95,-.42); c.line_to(1,-.16); c.close_path(); c.fill()
    c.set_source_rgb(*D((.36,.52,.60)))
    for P in([(-.84,-.47),(-.80,-.67),(-.48,-.67),(-.48,-.47)],[(-.43,-.47),(-.43,-.67),(-.10,-.67),(-.10,-.47)],[(-.05,-.47),(-.05,-.67),(.15,-.67),(.33,-.47)]): poly(c,P)
    rect(c,-.97,-.34,1.9,.1,D((.52,.33,.18))); rect(c,-1.03,-.2,2.06,.05,D((.80,.82,.84))); rect(c,.93,-.40,.06,.08,D((1,.93,.7))); rect(c,-1,-.40,.05,.1,D(ROT))
    for X in(-.62,.60): ov(c,X,-.14,.15,.15,D(SCHW)); ov(c,X,-.14,.08,.08,D((.85,.86,.88)))
    c.restore()
def palme(c,x,b,h,t,dark=0):
    c.set_line_cap(C.LINE_CAP_ROUND); D=lambda q:mix(q,(.04,.05,.12),dark); c.set_source_rgb(*D((.48,.34,.24))); c.set_line_width(h*.045); c.move_to(x,b); c.curve_to(x+h*.02,b-h*.4,x+h*.10,b-h*.7,x+h*.08,b-h); c.stroke(); X,Y=x+h*.08,b-h
    for k in range(9):
        a=-pi*.5+(k-4)*.52+.04*sin(t*1.5+k); u=h*.38; ex,ey=X+cos(a)*u,Y+sin(a)*u*.7+u*.32; c.set_source_rgb(*D(mix((.16,.42,.32),(.40,.60,.30),k%3/3))); c.move_to(X,Y); c.curve_to(X+cos(a)*u*.5,Y+sin(a)*u*.8-u*.12,ex,ey-u*.2,ex,ey); c.curve_to(ex-cos(a)*u*.2,ey-u*.05,X+cos(a)*u*.4,Y+sin(a)*u*.5+u*.06,X,Y); c.fill()
def meer(c,y,y2,t,col,hi,n=26):
    g=C.LinearGradient(0,y,0,y2); g.add_color_stop_rgb(0,*hi); g.add_color_stop_rgb(1,*col); c.set_source(g); c.rectangle(-60,y,W+120,y2-y); c.fill(); r=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(n*2):
        v=r.random()**1.5; Y=y+8+v*(y2-y-16); w=(14+90*v)*r.uniform(.6,1.4); X=(r.uniform(0,1300)+t*30*(.3+v))%1300-110; c.set_source_rgba(*mix(hi,(1,1,1),.4),.5*(.35+.65*abs(sin(t*1.1+k)))); c.set_line_width(1.5+3.5*v); c.move_to(X,Y); c.curve_to(X+w*.3,Y-7,X+w*.6,Y+6,X+w,Y); c.stroke()
def wolke(c,x,y,s,a=.6):
    c.set_source_rgba(1,1,1,a); c.push_group(); c.set_source_rgb(1,1,1); [ (c.new_sub_path(),c.arc(x+d*s,y-e*s,r*s,0,2*pi),c.fill()) for d,e,r in((0,0,34),(45,14,48),(105,6,40),(150,-6,28))]; rect(c,x,y,150*s,34*s); c.pop_group_to_source(); c.paint_with_alpha(a)
def faehre(c,x,b,s,flamme=0,t=0):
    "Mondfaehre; x Mitte, b Fussteller, s=Hoehe"
    c.save(); c.translate(x,b); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND)
    if flamme: 
        g=C.LinearGradient(0,-.15,0,.25); g.add_color_stop_rgba(0,.8,.9,1,.7*flamme); g.add_color_stop_rgba(1,.7,.85,1,0); c.set_source(g); w=.02*sin(t*40); poly(c,[(-.07,-.15),(-.2+w,.25),(.2-w,.25),(.07,-.15)])
    c.set_source_rgb(.4,.36,.32); poly(c,[(-.05,-.25),(-.10,-.13),(.10,-.13),(.05,-.25)])
    for q in(-1,1): ln(c,[(q*.28,-.40),(q*.52,-.03)],.028,(.80,.62,.30)); ln(c,[(q*.28,-.25),(q*.47,-.10)],.016); ov(c,q*.53,-.012,.075,.018,(.78,.66,.42))
    ln(c,[(0,-.3),(0,-.02)],.026,(.72,.54,.24)); ov(c,0,-.008,.07,.018,(.78,.66,.42)); [ln(c,[(-.045,-.08-.055*k),(.045,-.08-.055*k)],.01,(.9,.88,.8)) for k in range(5)]; ln(c,[(-.045,-.06),(-.045,-.45)],.009); ln(c,[(.045,-.06),(.045,-.45)],.009)
    r=random.Random(3); hg(c,-.32,.32,GOLD,.35,.5); poly(c,[(-.32,-.24),(-.36,-.30),(-.36,-.42),(-.32,-.47),(.32,-.47),(.36,-.42),(.36,-.30),(.32,-.24)])
    for k in range(16): X=r.uniform(-.33,.28); Y=r.uniform(-.45,-.27); c.set_source_rgba(1,.88,.5,r.uniform(.15,.5)); poly(c,[(X,Y),(X+.05,Y-.01),(X+.02,Y+.03)])
    rect(c,-.05,-.47,.1,.23,(.20,.18,.18)); ln(c,[(-.045,-.24),(-.045,-.47)],.009,(.9,.88,.8)); ln(c,[(.045,-.24),(.045,-.47)],.009); [ln(c,[(-.045,-.27-.045*k),(.045,-.27-.045*k)],.01) for k in range(5)]
    hg(c,-.3,.3,(.68,.70,.74),.3,.5); poly(c,[(-.24,-.48),(-.29,-.58),(-.27,-.72),(-.17,-.84),(.17,-.84),(.27,-.72),(.29,-.58),(.24,-.48)])
    c.set_source_rgb(.45,.47,.52); poly(c,[(-.12,-.50),(-.15,-.64),(-.09,-.80),(.09,-.80),(.15,-.64),(.12,-.50)]); c.set_source_rgb(.10,.12,.18)
    for q in(-1,1): poly(c,[(q*.025,-.74),(q*.105,-.72),(q*.06,-.62)])
    rect(c,-.055,-.59,.11,.09,(.15,.15,.18))
    for q in(-1,1): ln(c,[(q*.27,-.66),(q*.36,-.66)],.014,(.6,.6,.63)); ln(c,[(q*.36,-.71),(q*.36,-.61)],.03,(.5,.5,.55))
    ln(c,[(.12,-.84),(.15,-.95)],.012,(.8,.8,.8)); ov(c,.16,-.95,.055,.04,(.85,.85,.86)); ln(c,[(-.14,-.84),(-.14,-.98)],.007,(.8,.8,.8)); rect(c,-.05,-.89,.10,.05,(.5,.5,.55)); c.restore()
def mond(c,y,seed=1,sh=0):
    "Mondboden mit Kratern"
    g=C.LinearGradient(0,y,0,H); g.add_color_stop_rgb(0,.74,.73,.71); g.add_color_stop_rgb(1,.38,.38,.41); c.set_source(g); c.move_to(-60,H+40); [c.line_to(x,y+10*sin(x/140+seed)+5*sin(x/47)) for x in range(-60,W+80,12)]; c.line_to(W+60,H+40); c.fill(); r=random.Random(seed)
    for k in range(34):
        v=r.random()**1.4; Y=y+30+v*(H-y-40); a=(12+80*v)*r.uniform(.5,1.2); X=r.uniform(-20,W+20); ov(c,X,Y,a,a*.24,(.30,.30,.34),.55); ov(c,X+a*.08,Y+a*.06,a*.9,a*.19,(.60,.59,.59),.9)
    for k in range(40): v=r.random(); ov(c,r.uniform(0,W),y+25+v*(H-y),3+7*v,2+4*v,(.28,.28,.32),.8)
def erde(c,x,y,r):
    glow(c,x,y,r*2,(.4,.65,1),.35); c.save(); c.arc(x,y,r,0,2*pi); c.clip(); c.set_source_rgb(.16,.42,.74); c.paint()
    for a,b,w,h in((-.4,-.3,.4,.3),(.3,.2,.35,.45),(-.2,.6,.3,.2)): ov(c,x+a*r,y+b*r,w*r,h*r,(.35,.55,.35))
    for k in range(6): ov(c,x+r*(.5*sin(k*2.3)),y+r*(-.8+k*.32),r*.55,r*.07,(1,1,1),.85)
    ov(c,x+r*.75,y+r*.55,r*1.1,r*1.1,(.01,.02,.06),.75); c.restore()
def astronaut(c,x,y,s,bein=0,arm=0):
    "Raumanzug, Blick zum Betrachter abgewandt/seitlich nach rechts zur Leiter; y=Fuss"
    A=(.93,.93,.92); B=(.70,.71,.76); c.save(); c.translate(x,y); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    ln(c,[(.03,-.50),(.12,-.28),(.09,-.16-.06*bein)],.15,B); rr(c,.02,-.15-.06*bein,.19,.085,.03,(.35,.37,.42))
    rr(c,-.33,-1.0,.22,.46,.05,(.84,.84,.85)); rect(c,-.33,-.80,.22,.02,B); rect(c,-.29,-.95,.05,.07,ROT)
    hg(c,-.18,.17,A,.3,.25); rr(c,-.18,-.98,.35,.52,.11)
    ln(c,[(-.05,-.50),(-.04,-.27),(-.07,-.07)],.165,A); rr(c,-.17,-.09,.24,.09,.035,(.42,.44,.50)); ln(c,[(-.11,-.27),(.03,-.27)],.012,B)
    ov(c,.0,-1.13,.155,.165,A); ov(c,.055,-1.13,.105,.115,(.72,.50,.16)); ov(c,.075,-1.16,.055,.05,(1,.86,.50)); 
    ln(c,[(-.02,-.88),(.14,-.74-.03*arm),(.30,-.86-.06*arm)],.12,A); ov(c,.33,-.88-.06*arm,.055,.05,(.45,.47,.53)); rr(c,.0,-.80,.13,.10,.02,B); rect(c,.02,-.77,.03,.03,ROT)
    c.restore()
def kapsel(c,x,y,s):
    "Kommandokapsel, stumpfes Ende unten"
    hg(c,x-s,x+s,(.62,.46,.34),.35,.6); c.move_to(x-s,y); c.line_to(x-s*.24,y-s*1.55); c.line_to(x+s*.24,y-s*1.55); c.line_to(x+s,y); c.curve_to(x+s*.7,y+s*.3,x-s*.7,y+s*.3,x-s,y); c.fill(); ln(c,[(x-s*.97,y-s*.02),(x+s*.97,y-s*.02)],s*.08,(.28,.20,.18))
    for d in(-.42,.42): c.set_source_rgb(.12,.14,.2); poly(c,[(x+d*s-s*.12,y-s*.55),(x+d*s*.85-s*.07,y-s*.85),(x+d*s*.85+s*.07,y-s*.85),(x+d*s+s*.12,y-s*.55)])
    rr(c,x-s*.2,y-s*.95,s*.4,s*.6,s*.08,(.44,.32,.25)); ov(c,x,y-s*.72,s*.1,s*.1,(.12,.14,.2))
    c.set_source_rgba(.15,.1,.1,.35); [poly(c,[(x+d*s,y),(x+d*s*.6,y-s*.7),(x+(d+.12)*s,y)]) for d in(-.85,-.3,.2,.7)]
def schirm(c,x,y,r,a,X,Y):
    c.set_source_rgba(.95,.95,.92,.8); c.set_line_width(2.5)
    for k in range(9): u=-1+k*.25; c.move_to(x+(u*r)*cos(a),y+(u*r)*sin(a)); c.line_to(X,Y); c.stroke()
    c.save(); c.translate(x,y); c.rotate(a); n=8
    for k in range(n):
        u0,u1=-cos(pi*k/n),-cos(pi*(k+1)/n); c.set_source_rgb(*(mix((.93,.42,.16),(0,0,0),.06*abs(k-3)) if k%2 else mix(WHITE,(.3,.4,.6),.05*abs(k-3)))); c.move_to(0,-r*.82); c.curve_to(u0*r*.75,-r*.80,u0*r,-r*.4,u0*r,0); c.curve_to(u0*r*.8+u1*r*.2,r*.07,u1*r*.8+u0*r*.2,r*.07,u1*r,0); c.curve_to(u1*r,-r*.4,u1*r*.75,-r*.80,0,-r*.82); c.fill()
    c.restore()
def mondbild(c,w,h,t):
    "Fernsehbild: Astronaut auf dem Mond, schwarzweiss"
    rect(c,0,0,w,h,(.10,.11,.13)); rect(c,0,h*.62,w,h*.38,(.62,.64,.66)); c.set_source_rgb(.42,.44,.47); poly(c,[(w*.62,h*.62),(w*.70,h*.2),(w,h*.12),(w,h*.62)]); ln(c,[(w*.68,h*.45),(w*.56,h*.72)],w*.02,(.75,.76,.78))
    X=w*(.34+.03*sin(t*1.5)); Y=h*.86-abs(sin(t*2.6))*h*.05; s=h*.52; g=(.93,.94,.95); [rr(c,X+d*s,Y-s*.5,s*.15,s*.5,s*.05,g) for d in(-.18,.03)]; rr(c,X-.21*s,Y-s*.95,s*.42,s*.52,s*.1,g); ov(c,X,Y-s*1.08,s*.17,s*.17,g); ov(c,X+.03*s,Y-s*1.07,s*.11,s*.1,(.25,.27,.3)); [ln(c,[(X+d*.18*s,Y-s*.85),(X+d*.36*s,Y-s*(.62+.1*sin(t*3+d)))],s*.12,g) for d in(-1,1)]
    y=(t*60)%h; rect(c,0,y,w,h*.05,(1,1,1),.10)
    c.set_source_rgba(0,0,0,.16); [c.rectangle(0,k*6,w,2) for k in range(int(h/6))]; c.fill()
def setup(i):
    q=leer(); c=q.c
    if i==0:
        def aus(c):
            sky(c,1300,H,MORN); glow(c,860,1290,430,(1,.93,.7),.9); ov(c,860,1300,46,46,(1,.97,.85))
            c.set_source_rgb(.36,.42,.46); c.move_to(0,1352); [c.line_to(x,1338+5*sin(x/60)+3*sin(x/23)) for x in range(0,1310,10)]; c.line_to(1300,1360); c.fill()
            turm(c,498,1345,190); saturn(c,516,1345,190); rect(c,460,1338,90,14,(.40,.42,.45))
        q.a=L(1300,H,aus)
        def innen(c):
            T=(.20,.42,.44); c.set_source_rgb(.88,.83,.72); c.paint()
            for k in range(28): rect(c,0,k*34,1300,3,(.80,.74,.62))
            c.set_operator(C.OPERATOR_CLEAR); c.move_to(210,900); c.curve_to(400,868,900,868,1090,900); c.curve_to(1130,905,1150,930,1158,960); c.line_to(1230,1420); c.line_to(70,1420); c.line_to(142,960); c.curve_to(150,930,170,905,210,900); c.fill(); c.set_operator(C.OPERATOR_OVER)
            c.set_source_rgb(.30,.32,.36); c.set_line_width(16); c.move_to(70,1420); c.line_to(142,960); c.curve_to(150,930,170,905,210,900); c.curve_to(400,868,900,868,1090,900); c.curve_to(1130,905,1150,930,1158,960); c.line_to(1230,1420); c.stroke()
            c.set_source_rgb(*mix(T,(1,1,1),.12)); c.move_to(-20,1500); c.curve_to(300,1370,1000,1370,1320,1500); c.line_to(1320,H); c.line_to(-20,H); c.fill(); c.set_source_rgb(*T); c.move_to(-20,1560); c.curve_to(300,1450,1000,1450,1320,1560); c.line_to(1320,H); c.line_to(-20,H); c.fill()
            rr(c,560,1560,560,130,24,mix(T,SCHW,.55)); rr(c,590,1585,330,80,10,(.93,.80,.52)); [rect(c,610+k*24,1600,4,24 if k%3 else 38,(.35,.25,.18)) for k in range(12)]; rect(c,742,1590,6,70,ROT); [ov(c,x,1625,30,30,(.82,.83,.85)) for x in(975,1060)]; [ov(c,x,1625,14,14,(.55,.56,.6)) for x in(975,1060)]
            rr(c,470,905,360,86,34,(.22,.24,.28)); rr(c,484,917,332,62,26,(.62,.76,.82)); c.save(); c.rectangle(490,920,320,56); c.clip(); rr(c,470,962,180,60,16,(.20,.42,.44)); rr(c,665,962,180,60,16,(.20,.42,.44)); c.restore(); rect(c,636,860,28,50,(.22,.24,.28))
        q.f=L(1300,H,innen)
        def rad(c):
            c.set_source_rgb(.93,.90,.82); c.set_line_width(30); c.arc(300,300,235,0,2*pi); c.stroke(); c.set_line_width(26); [(c.move_to(300,300),c.line_to(300+225*cos(a),300+225*sin(a)),c.stroke()) for a in(.12,pi-.12,pi/2)]; ov(c,300,300,62,62,(.80,.82,.85)); ov(c,300,300,40,40,(.20,.42,.44))
        q.r=L(600,600,rad)
    if i==1:
        sky(c,W,H,MORN); glow(c,850,1130,460,(1,.93,.7),.9); ov(c,850,1130,44,44,(1,.97,.85)); c.set_source_rgb(.38,.45,.50); c.move_to(0,1192); [c.line_to(x,1172+5*sin(x/60)) for x in range(0,W+20,10)]; c.line_to(W,1192); c.fill(); turm(c,388,1180,230); saturn(c,410,1180,230)
    if i==2:
        sky(c,W,H,TAG); glow(c,860,1150,560,(1,.96,.80),.6); [wolke(c,x,y,s,.55) for x,y,s in((60,940,1.2),(800,1060,1.5))]
    if i==3:
        sky(c,W,H,TAG); glow(c,150,1300,560,(1,.96,.80),.6)
        def arm(c):
            for k in range(7):                       # Gittertraeger
                X=k*92; ln(c,[(X,1300),(X+92,1392)],11,mix(ROT,SCHW,.15)); ln(c,[(X,1392),(X+92,1300)],11)
            rect(c,0,1288,650,20,ROT); rect(c,0,1386,650,22,ROT); rect(c,0,1186,650,9,(.90,.88,.82)); [rect(c,k*92,1186,8,104,(.90,.88,.82)) for k in range(7)]
        q.a=L(700,H,arm)
        def raum(c): 
            rr(c,0,1150,250,262,14,WHITE); rect(c,0,1150,250,24,mix(WHITE,SCHW,.25)); rr(c,40,1212,110,120,8,(.30,.42,.50)); rr(c,48,1220,94,104,6,LAMP); mensch(c,95,1372,142,5,'ab',kittel=True); rect(c,40,1322,110,90,WHITE); rect(c,196,1190,54,222,mix(WHITE,SCHW,.12))
        q.b=L(260,H,raum)
    if i==4: sky(c,W,H,TAG); [wolke(c,x,y,s,.5) for x,y,s in((40,900,1.3),(800,1010,1.2))]
    if i==5:
        sky(c,W,H,[(0,(.01,.015,.05)),(1,(.02,.04,.10))])
        def kugel(c):
            for k in range(5): c.set_source_rgba(.35,.65,1,.10+.05*k); c.arc(1000,1300,900-k*14,0,2*pi); c.fill()
            c.save(); c.arc(1000,1300,830,0,2*pi); c.clip(); g=C.RadialGradient(800,1000,100,1000,1300,840); g.add_color_stop_rgb(0,.20,.52,.80); g.add_color_stop_rgb(.8,.10,.34,.66); g.add_color_stop_rgb(1,.35,.66,.92); c.set_source(g); c.paint(); r=random.Random(12)
            def land(cx,cy,R0,n,co):
                c.set_source_rgb(*co); P=[]
                for k in range(n): a=k*2*pi/n; q=R0*r.uniform(.65,1.2); P.append((cx+q*cos(a),cy+q*sin(a)*.8))
                M=[((P[k][0]+P[(k+1)%n][0])/2,(P[k][1]+P[(k+1)%n][1])/2) for k in range(n)]; c.move_to(*M[-1])
                for k in range(n): A=M[k-1]; Q=P[k]; B=M[k]; c.curve_to(A[0]+(Q[0]-A[0])*2/3,A[1]+(Q[1]-A[1])*2/3,B[0]+(Q[0]-B[0])*2/3,B[1]+(Q[1]-B[1])*2/3,*B)
                c.close_path(); c.fill()
            land(640,830,170,13,(.42,.56,.33)); land(1250,760,210,14,(.62,.58,.36)); land(980,1250,200,14,(.36,.54,.36)); land(500,1300,130,11,(.62,.58,.36)); land(1500,1300,200,12,(.42,.56,.33)); land(900,1850,200,12,(.42,.56,.33))
            c.set_line_cap(C.LINE_CAP_ROUND)
            for k in range(60): a=r.uniform(0,2*pi); d=800*r.random()**.5; X=1000+d*cos(a); Y=1300+d*sin(a); w=r.uniform(40,170); c.set_source_rgba(1,1,1,r.uniform(.45,.85)); c.set_line_width(r.uniform(9,24)); c.move_to(X-w,Y); c.curve_to(X-w*.3,Y-30,X+w*.3,Y+22,X+w,Y-8); c.stroke()
            c.restore()
        q.a=L(2000,2600,kugel)
    if i==6: sky(c,W,H,[(0,(.01,.01,.03)),(1,(.03,.03,.06))]); sterne(c,0,1450,150); erde(c,850,930,78); mond(c,1480,3)
    if i==7:
        sky(c,W,H,[(0,(.01,.01,.03)),(1,(.03,.03,.06))]); sterne(c,0,1400,120,5); erde(c,150,900,54); mond(c,1500,7)
        # Landebein mit Leiter, gross
        hg(c,640,1200,GOLD,.35,.5); poly(c,[(690,1240),(640,1190),(640,960),(700,900),(1100,900),(1100,1240)]); r=random.Random(5)
        for k in range(26): X=r.uniform(660,1050); Y=r.uniform(920,1200); c.set_source_rgba(1,.88,.5,r.uniform(.15,.5)); poly(c,[(X,Y),(X+70,Y-14),(X+26,Y+44)])
        hg(c,700,1200,(.66,.68,.72),.25,.5); poly(c,[(730,900),(700,850),(740,770),(1100,740),(1100,900)]); c.set_source_rgb(.40,.42,.47); poly(c,[(850,870),(850,790),(980,785),(980,870)])
        c.set_line_cap(C.LINE_CAP_ROUND); ln(c,[(900,1240),(620,1610)],30,(.80,.60,.26)); ln(c,[(1010,1240),(690,1530)],16,(.66,.48,.20)); ov(c,610,1640,120,30,(.50,.40,.24)); ov(c,610,1626,120,30,(.86,.70,.40))
        for d in(-34,34): ln(c,[(820+d,960),(640+d,1520)],11,(.92,.90,.84))
        for k in range(9): u=k/8.6; X=820-180*u; Y=960+560*u; ln(c,[(X-34,Y),(X+34,Y)],11,(.92,.90,.84))
    if i==8:
        rect(c,0,0,W,H,(.13,.10,.17)); 
        for y in range(0,46):
            for x in range(-1,12): rect(c,x*100+(y%2)*50,y*42,96,38,mix((.33,.17,.18),(.22,.13,.19),((x*7+y*3)%5)/5))
        rect(c,0,0,W,820,INK,.35); 
        for k in range(10): c.set_source_rgb(*(ROT if k%2 else WHITE)); poly(c,[(30+k*102,800),(132+k*102,800),(132+k*102,890),(30+k*102,890)]); c.arc(81+k*102,890,51,0,pi); c.fill()
        rect(c,40,945,1000,640,(.45,.28,.17)); rect(c,64,945,952,616,(.94,.74,.45)); glow(c,540,1000,640,(1,.95,.75),.7); rect(c,64,1262,952,20,(.50,.31,.18)); rect(c,40,1561,1000,30,(.36,.22,.14)); rect(c,0,1591,W,330,(.26,.24,.30)); [rect(c,0,y,W,3,(.18,.17,.22)) for y in(1650,1740,1850)]
        q.tv=[(90,1010,290,250),(405,975,300,287),(730,1010,270,250),(90,1318,270,240),(385,1318,320,240),(730,1318,270,240)]
        for k,(x,y,w,h) in enumerate(q.tv): rr(c,x,y,w,h,18,((.42,.25,.14),(.90,.88,.82),(.86,.36,.20),(.20,.45,.48),(.36,.22,.14),(.93,.74,.28))[k]); rr(c,x+w*.80,y+h*.1,w*.15,h*.78,6,(.16,.15,.17)); [ov(c,x+w*.875,y+h*u,w*.045,w*.045,(.82,.82,.80)) for u in(.24,.44)]; [rect(c,x+w*.835,y+h*(.6+.06*j),w*.08,3,(.6,.6,.6)) for j in range(4)]
        for k in(0,2): x,y,w,h=q.tv[k]; ln(c,[(x+w*.45,y),(x+w*.25,y-62)],4,(.35,.33,.34)); ln(c,[(x+w*.45,y),(x+w*.68,y-62)],4)
    if i==9: sky(c,W,H,[(0,(.12,.34,.60)),(.4,(.42,.68,.84)),(.66,(.96,.90,.78)),(.75,(1,.86,.68)),(1,(.9,.8,.7))]); glow(c,250,1390,520,(1,.95,.75),.8); [wolke(c,x,y,s,.6) for x,y,s in((40,1180,1.2),(790,1240,1.4))]
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        c.save(); z=1+.07*p; c.translate(540,1250); c.scale(z,z); c.translate(-630,-1250); put(c,q.a); meer(c,1352,1520,t,(.30,.55,.62),(.98,.78,.62),14); birds(c,t,6,1120,(.25,.30,.38),45); palme(c,985,1470,360,t,.25); palme(c,1090,1480,280,t+2,.32)
        o=ease((t-.1)/1.2); rect(c,0,860,1300,600,(.06,.06,.10),.75*(1-o)); put(c,q.f)
        c.save(); c.translate(370,1790); c.scale(1,.86); c.rotate(.03*sin(t*.8)); put(c,q.r,-300,-300); c.restore()
        a=.16*sin(t*1.9); c.save(); c.translate(650,990); c.rotate(a); ln(c,[(0,0),(0,90)],4,(.3,.3,.34)); [ov(c,38*cos(k*pi/4),130+38*sin(k*pi/4),21,21,WHITE) for k in range(8)]; ov(c,0,130,24,24,(.96,.72,.22)); c.restore(); c.restore()
    elif i==1:
        put(c,q.bg); meer(c,1190,1420,t,(.26,.54,.62),(.98,.76,.60),18); c.set_source_rgb(.93,.80,.60); c.move_to(0,1410); [c.line_to(x,1400+9*sin(x/90+t*.8)) for x in range(0,W+20,20)]; c.line_to(W,H); c.line_to(0,H); c.fill(); c.set_source_rgba(1,1,1,.7); c.set_line_width(7); c.move_to(0,1402+9*sin(t*.8)); [c.line_to(x,1400+9*sin(x/90+t*.8)) for x in range(0,W+20,20)]; c.stroke()
        c.save(); z=1.03+.05*p; c.translate(540,1500); c.scale(z,z); c.translate(-540-20*p,-1500); birds(c,t,7,1010,(.95,.95,.95),60)
        for k in range(13): mensch(c,-10+k*92,1500+(k*37%5)*7,170,k*3+1,('ab','auge','ab','zeig')[k%4],t,.05)
        for x,co in((220,(.90,.36,.30)),(790,(.18,.56,.60))):   # Sonnenschirme
            ln(c,[(x,1640),(x+16,1430)],8,WHITE)
            for j in range(6): c.set_source_rgb(*(co if j%2 else WHITE)); u0=-1+j/3; u1=u0+1/3; c.move_to(x+18,1385); c.curve_to(x+18+u0*80,1388,x+18+u0*130,1420,x+18+u0*140,1462); c.line_to(x+18+u1*140,1462); c.curve_to(x+18+u1*130,1420,x+18+u1*80,1388,x+18,1385); c.fill()
        auto(c,900,1690,190,(.20,.50,.54)); auto(c,130,1700,200,(.93,.70,.28))
        c.set_source_rgb(.93,.55,.20); poly(c,[(390,1700),(520,1500),(650,1700)]); c.set_source_rgb(.72,.36,.14); poly(c,[(485,1700),(520,1500),(560,1700)])
        for k in range(7): mensch(c,30+k*172,1890+(k%3)*22,330,k*7+2,('auge','ab','zeig')[k%3],t*1.2,.10)
        c.restore()
    elif i==2:
        put(c,q.bg); birds(c,t,7,1080,(.30,.40,.50),60); u=ease(max(0,t-.3)/3.0); h=1900*(1-u)+890*u; bx=540; b=1610
        c.set_source_rgb(.44,.56,.36); c.move_to(0,H); [c.line_to(x,1640+5*sin(x/50)) for x in range(0,W+20,20)]; c.line_to(W,H); c.fill()
        m=h/110.6; c.set_source_rgb(.62,.62,.62); poly(c,[(bx-60*m,1720),(bx-30*m,b+9*m),(bx+26*m,b+9*m),(bx+60*m,1720)]); rect(c,-20,1716,W+40,240,(.70,.69,.66)); [rect(c,0,1716+k*k*12+12,W,3,(.5,.5,.5)) for k in range(5)]
        rect(c,bx-28*m,b+5*m,52*m,6*m,(.50,.51,.55)); rect(c,bx-28*m,b+5*m,52*m,1.2*m,(.66,.67,.70)); turm(c,bx-8*m,b+5*m,h*1.03); saturn(c,bx,b,h)
        for k in range(6): X=((t*.13+k/6)%1); glow(c,bx+4*m+X*30*m,b-(50+8*(k%2))*m-X*5*m,(4+9*X)*m,(1,1,1),.55*(1-X))
        for k in range(8): mensch(c,60+k*137,1845+(k%2)*26,120,k*2+1,('ab','zeig','auge')[k%3],t,.12)
    elif i==3:
        put(c,q.bg); [wolke(c,(x+t*22)%1500-300,y,s,.7) for x,y,s in((200,1500,1.8),(900,980,1.1),(1300,1300,1.5))]; birds(c,t,6,1420,(.35,.45,.55),80)
        z=1+.05*p; c.translate(660,1250); c.scale(z,z); c.translate(-660,-1250); h=6000; m=h/110.6; saturn(c,680,1385+99.5*m,h,70)
        rect(c,680-1.95*m,1385,3.9*m,8,SCHW,.7)
        g=C.LinearGradient(570,0,800,0); [rr(c,665+d,1285,30,34,8,(.18,.24,.34)) for d in(-16,34)]; [rr(c,669+d,1289,22,26,6,LAMP,.75+.2*sin(t*3)) for d in(-16,34)]
        rect(c,-10,860,56,1100,ROT); [ln(c,[(0,880+k*110),(46,990+k*110)],9,mix(ROT,SCHW,.25)) for k in range(10)]
        put(c,q.a,-60,0); put(c,q.b,358,8)
        x=70+42*t; mensch(c,x,1290,175,5,'ab',t*6,kittel=True)
        for k in range(9): u=(t*.32+k/9)%1; glow(c,780+u*300,1600+20*sin(k*2)+u*50,40+120*u,(1,1,1),.5*(1-u))
    elif i==4:
        u=max(0,t-1.0); s=9*math.exp(-abs(t-1.6)*.5) if t>.8 else 0; c.translate(s*sin(t*47),s*cos(t*39)); put(c,q.bg); b=1560-15*u**2.2; h=760
        rect(c,-40,1640,W+80,320,(.46,.52,.36)); rect(c,-40,1690,W+80,300,(.40,.45,.33)); turm(c,470,1640,800,.45 if t>1 else 1)
        rect(c,360,1600,360,44,(.42,.43,.47)); on=ease((t-.6)/.5)
        if on:
            glow(c,540,b+90,430*on,(1,.72,.30),.8); L1=on*(250+min(420,60*u*u))
            for w,co in((60,(1,.50,.14)),(42,(1,.78,.32)),(22,(1,.98,.85))):
                f=1+.07*sin(t*50+w); c.set_source_rgba(*co,.92); c.move_to(540-w*.6,b+16); c.curve_to(540-w*1.35*f,b+L1*.4,540-w*.6,b+L1*.8,540,b+L1*(.6+w/150)*f); c.curve_to(540+w*.6,b+L1*.8,540+w*1.35*f,b+L1*.4,540+w*.6,b+16); c.fill()
        saturn(c,540,b,h)
        if t>1:                                   # Eisstuecke loesen sich
            r=random.Random(4)
            for k in range(26): v=((t*1.3+r.random())%1); rect(c,540+r.uniform(-50,50)*(1+v),b-h*r.uniform(.2,.75)+v*300,7,9,(1,1,1),.9*(1-v))
        r=random.Random(7); g=on*min(1,.3+u*.45)
        for k in range(46):
            a=r.random(); d=(1 if k%2 else -1); v=min(1,g*(.5+.7*a)); X=540+d*(60+620*a*v)+12*sin(t*2+k); Y=1690-(150*r.random()*v)*(1-.4*a)+30*r.random(); R0=(40+110*r.random())*(.35+.75*g)
            if on>0: glow(c,X,Y,R0*1.7,mix((1,.80,.55),(.96,.94,.92),min(1,a*1.3+.1)),.85*on)
        for k in range(10): mensch(c,20+k*116,1905+(k%2)*24,250,k*3+2,'hoch' if t>1.4+.13*(k%4) else 'auge',t*4,.62)
    elif i==5:
        put(c,q.bg); sterne(c,t,1500,170,4); c.save(); c.translate(430,2250); c.rotate(-.16*p-.05); put(c,q.a,-1000,-1300); c.restore()
        g=ease(t/2.5); glow(c,980,1420,300,(1,.95,.8),.5)
        X=260+330*p; Y=1130-80*p+8*sin(t); c.save(); c.translate(X,Y); c.rotate(-.24+.05*p); c.scale(1.3,1.3)   # dritte Stufe mit Raumschiff
        c.rotate(pi/2); m=9.2; o=84
        def zyl(y0,y1,d0,d1,col): hg(c,-d0*m/2,d0*m/2,col,.2,.6); poly(c,[(-d0*m/2,-(y0-o)*m),(-d1*m/2,-(y1-o)*m),(d1*m/2,-(y1-o)*m),(d0*m/2,-(y0-o)*m)])
        zyl(69,72.5,3.2,1.4,(.35,.35,.4)); zyl(72,84,6.6,6.6,WHITE); rect(c,-3.3*m,(o-76)*m-3*m,3.3*m,3*m,SCHW); zyl(84,85.2,6.6,6.6,SCHW); zyl(85.2,92.5,6.6,3.9,WHITE); zyl(92.5,99.5,3.9,3.9,(.78,.80,.85)); zyl(99.5,102.8,3.9,.8,(.86,.87,.90)); rect(c,-.6*m,(o-101.2)*m,1.2*m,.8*m,LAMP); c.restore()
    elif i==6:
        put(c,q.bg); u=ease(t/4.0); b=1190+440*u; X=470+60*u; n=min(1,max(0,(t-1.4)/1.6))*(1-.75*ease((t-3.9)/.9))
        ov(c,X,1645,60+240*u,8+26*u,(.12,.12,.16),.55*u); r=random.Random(6)
        for k in range(44):
            v=(t*1.5+r.random())%1; d=1 if k%2 else -1; glow(c,X+d*(40+520*v),1640-60*v*r.random()+30*r.random(),36+70*v,(.86,.84,.80),.6*n*(1-v))
        c.save(); c.translate(X,b); c.rotate(.05*(1-u)*sin(t*1.4)+.05*(1-u)); faehre(c,0,0,560,1 if t<3.9 else 0,t); c.restore()
        for k in range(22): v=(t*1.5+r.random())%1; d=1 if k%2 else -1; glow(c,X+d*(60+560*v),1690+40*r.random(),40+80*v,(.90,.88,.84),.5*n*(1-v))
    elif i==7:
        z=1+.06*p; c.translate(560,1450); c.scale(z,z); c.translate(-560,-1450); put(c,q.bg)
        a=max(0,min(1,(t-.5)/1.1)); b=ease((t-2.1)/.9); st=a*a*(3-2*a)
        x=690-50*st-120*b; y=1440+90*st+130*b+14*sin(pi*min(1,a))
        ov(c,x-10,1668,120*(.5+.5*b),16,(.12,.12,.16),.5*(.4+.6*b)); astronaut(c,x,y,460,1-b,1-b)
        if t>2.7:
            v=min(1,(t-2.7)/1.6); r=random.Random(2)
            for k in range(18): d=r.uniform(-1,1); ov(c,x-20+d*150*v,1662-r.uniform(10,46)*sin(pi*v),6*(1-v)+2,5*(1-v)+2,(.85,.84,.80),1-v)
    elif i==8:
        put(c,q.bg)
        for k,(x,y,w,h) in enumerate(q.tv):
            X,Y,B,Hh=x+w*.06,y+h*.1,w*.70,h*.78; c.save(); c.rectangle(X,Y,B,Hh); c.clip(); c.translate(X,Y); mondbild(c,B,Hh,t); c.restore(); glow(c,X+B/2,Y+Hh/2,w*.75,(.75,.85,1),.16+.03*sin(t*9+k))
        c.set_source_rgba(1,1,1,.07); poly(c,[(200,945),(330,945),(180,1561),(64,1561),(64,1480)]); poly(c,[(760,945),(900,945),(720,1561),(600,1561)])
        for k in range(8): mensch(c,60+k*140,1800+(k%2)*24,300,k*3+1,'ab' if k!=4 else 'zeig',t*1.3,.30)
        for k in range(5): mensch(c,120+k*215,2030+(k%2)*24,390,k*3+3,'ab' if k!=1 else 'zeig',t,.52)
    elif i==9:
        put(c,q.bg); meer(c,1440,H,t,(.05,.26,.42),(.52,.74,.80),30); c.set_source_rgb(.36,.42,.50); poly(c,[(700,1444),(690,1424),(1010,1424),(990,1444)]); rect(c,850,1396,50,30); rect(c,872,1372,6,30)
        T=3.9; u=min(1,t/T); y=1200+385*u; x=520+30*u+14*sin(t*1.1)*(1-u); sw=.03*sin(t*1.3)
        hx=130+70*t; c.save(); c.translate(hx,1085+8*sin(t)); c.set_source_rgb(.93,.93,.92); ov(c,0,0,46,20); poly(c,[(20,-12),(120,-14),(120,-4),(20,10)]); poly(c,[(108,-10),(130,-44),(132,-6)]); ov(c,-24,-3,17,12,(.25,.35,.45)); ln(c,[(0,-18),(0,-32)],5,(.3,.32,.36)); w=100*cos(t*38); ln(c,[(-w,-32),(w,-32)],5); c.restore()
        k=ease((t-T)/1.3); yy=y+(6*sin((t-T)*3) if t>T else 0)
        for d,h,r in((-1,290,150),(1,290,150),(0,345,155)): schirm(c,x+d*(195+60*k)+sw*300,max(y-h-95+(170*k if d else 90*k),850),r,d*(.28+.5*k)+sw,x,yy-118)
        if t>T:
            v=t-T
            c.save(); c.rectangle(0,0,W,1622); c.clip(); kapsel(c,x,yy+8,82); c.restore()
            r=random.Random(3)
            for j in range(40): d=r.uniform(-1,1); X=x+d*(80+200*min(1,v*1.4)); Y=1622-max(-20,(420*r.uniform(.4,1)*v-560*v*v)); ov(c,X,Y,9*r.uniform(.5,1.3),11*r.uniform(.5,1.3),(1,1,1),max(0,.9-v*.8))
            for j in range(3): c.set_source_rgba(1,1,1,max(0,.7-.4*v-.12*j)); c.set_line_width(7); c.save(); c.translate(x,1624); c.scale(110+(150+60*j)*v,16+22*v); c.arc(0,0,1,0,2*pi); c.restore(); c.stroke()
        else: kapsel(c,x,y,82)

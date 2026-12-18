from PIL import Image, ImageDraw, ImageFont
import math, subprocess, sys
S=2; W,H=1080,1920
V="/tmp/claude-0/-home-claude-clima-niteroi/995e3958-e76c-5cf7-93a8-1255fc919694/scratchpad/v/"
FD="/usr/share/fonts/truetype/google-fonts/ofl/opensans/"
def F(sz,w=400,it=False):
    f=ImageFont.truetype(FD+("OpenSans-Italic[wdth,wght].ttf" if it else "OpenSans[wdth,wght].ttf"),int(sz*S))
    nm={400:b'Regular',500:b'Medium',600:b'SemiBold',700:b'Bold'}[w]
    try: f.set_variation_by_name(nm if not it else b'Italic' if w==400 else {500:b'Medium Italic',600:b'SemiBold Italic',700:b'Bold Italic'}[w])
    except Exception as e: print("var",e)
    return f
def fit(txt,sz,w,maxw,it=False):
    while F(sz,w,it).getlength(txt)/S>maxw: sz-=1
    return F(sz,w,it)
LIGHT=(170,128,88); DARK=(101,79,65); WHITE=(255,255,255); BG=(247,247,247)
# ---------- fundo ----------
bg=Image.new("RGB",(W*S,H*S),BG); d=ImageDraw.Draw(bg)
def P(*a): return [v*S for v in a]
cx,r=280,241
# corpo escuro
d.rectangle(P(cx-r,0,cx+r,1345),fill=DARK)
d.pieslice(P(cx-r,1345-r,cx+r,1345+r),0,180,fill=DARK)
# arco claro (degradê vertical)
arc=Image.new("RGB",bg.size,LIGHT); ad=ImageDraw.Draw(arc)
for y in range(0,670*S):
    t=y/(670*S); ad.line([(0,y),(W*S,y)],fill=(int(176-14*t),int(135-12*t),int(95-10*t)))
m=Image.new("L",bg.size,0); md=ImageDraw.Draw(m)
md.rectangle(P(cx-r,0,cx+r,424),fill=255); md.pieslice(P(cx-r,424-239,cx+r,424+239),0,180,fill=255)
bg.paste(arc,(0,0),m)
# casca da pílula Medina
pill=(67,1245,505,1340)
pm=Image.new("L",bg.size,0); ImageDraw.Draw(pm).rounded_rectangle(P(*pill),48*S,fill=255)
pg=Image.new("RGB",bg.size,LIGHT); pgd=ImageDraw.Draw(pg)
for y in range(pill[1]*S,pill[3]*S):
    t=(y-pill[1]*S)/((pill[3]-pill[1])*S); pgd.line([(0,y),(W*S,y)],fill=(int(182-16*t),int(140-14*t),int(98-12*t)))
bg.paste(pg,(0,0),pm)
# molduras das fotos
SL=[(133,657),(696,1221),(1260,1785)]; IN=21; CH=38
def win(y0,y1):
    x0,x1=555,1080
    return (x0+IN,y0+IN,x1-IN,y1-IN)
for (y0,y1) in SL:
    d.rectangle(P(555,y0,1080,y1),fill=LIGHT)
bg=bg.resize((W,H),Image.LANCZOS)
# ---------- textos (camada RGBA) ----------
tl=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); t=ImageDraw.Draw(tl)
def T(x,y,s,f,fill=WHITE,anchor="mm"): t.text((x*S,y*S),s,font=f,fill=fill,anchor=anchor)
T(cx-4,576,"CASA À",F(46,600,True)); T(cx-4,618,"VENDA",F(46,600,True))
# ícone casa
def L(pts,w=5): t.line([(x*S,y*S) for x,y in pts],fill=WHITE,width=w*S,joint="curve")
L([(88,790),(88,745),(146,705),(204,745),(204,790),(176,790),(176,758),(150,758),(150,790),(88,790)])
L([(78,748),(146,696),(214,748)],5)
T(222,738,"ESTRELA",F(46,400),anchor="lm"); T(222,792,"DO NORTE",F(46,400),anchor="lm")
T(cx,850,"São Gonçalo - RJ",F(24,500,True))
for i,s in enumerate(["3 Quartos","Sala ampla","Cozinha ampla","Cisterna 4.000 L"]):
    y=910+i*64
    t.ellipse(P(126,y-6,138,y+6),fill=WHITE)
    T(160,y,s,fit(s,44,400,340),anchor="lm")
T(cx,1155,"Aceita proposta",F(27,400,True))
T(cx,1203,"R$ 410.000,00",fit("R$ 410.000,00",52,700,400))
T(cx,1274,"MEDINA",F(34,700)); T(cx,1315,"Consultor Imobiliário",fit("Consultor Imobiliário",25,500,400))
T(cx,1412,"CONTATO:",F(28,400,True))
# ícone WhatsApp simples
wx,wy=146,1463
t.ellipse(P(wx-20,wy-20,wx+20,wy+20),outline=WHITE,width=4*S)
t.polygon(P(wx-20,wy+22,wx-22,wy+34,wx-8,wy+27),fill=WHITE)
bz=[((1-u)**2*(wx-9)+2*u*(1-u)*(wx+7)+u*u*(wx+9),(1-u)**2*(wy-9)+2*u*(1-u)*(wy-9)+u*u*(wy+9)) for u in [i/20 for i in range(21)]]
t.line([(x*S,y*S) for x,y in bz],fill=WHITE,width=5*S,joint="curve")
t.ellipse(P(wx-13,wy-13,wx-4,wy-4),fill=WHITE); t.ellipse(P(wx+4,wy+4,wx+13,wy+13),fill=WHITE)
T(176,1463,"(21) 98880-7113",fit("(21) 98880-7113",36,600,320),anchor="lm")
tl=tl.resize((W,H),Image.LANCZOS)
# ---------- fotos ----------
def crop(path,cx0=360):
    im=Image.open(path).convert("RGB").crop((0,282,720,845))  # 720x563 limpo
    return im,cx0
PH=[("f1.png",290),("f6.png",400),("f3.png",400),("f5.png",360),("f4.png",300),("f2.png",360)]
IM=[crop(V+n,c) for n,c in PH]
SLOTS=[(0,1),(2,3),(4,5)]   # (A,B) por moldura
def mask(w,h):
    m=Image.new("L",(w*S,h*S),0)
    ImageDraw.Draw(m).polygon([(CH*S,0),((w-CH)*S,0),(w*S,CH*S),(w*S,(h-CH)*S),((w-CH)*S,h*S),(CH*S,h*S),(0,(h-CH)*S),(0,CH*S)],fill=255)
    return m.resize((w,h),Image.LANCZOS)
def photo(i,z,size):
    im,c=IM[i]; s=563/z
    x0=min(max(c-s/2,0),720-s); y0=(563-s)/2
    return im.resize((size,size),Image.BICUBIC,box=(x0,y0,x0+s,y0+s))
FPS=30; DUR=12; N=FPS*DUR; SW=6.0; XF=0.8
wins=[win(*s) for s in SL]; wsz=wins[0][2]-wins[0][0]
wm=mask(wsz,wsz)
out=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-i","/home/claude/clima-niteroi/musica.m4a","-t",str(DUR),"-af","afade=t=out:st=11:d=1",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-preset","veryfast","-c:a","aac","-b:a","160k","-ar","44100","-ac","2","-movflags","+faststart","casa.mp4"],stdin=subprocess.PIPE)
for n in range(N):
    tt=n/FPS; fr=bg.copy()
    for k,(a,b) in enumerate(SLOTS):
        za=1+0.09*min(tt/(SW+XF),1); zb=1+0.09*max(0,min((tt-SW)/(DUR-SW),1))
        pa=photo(a,za,wsz)
        if tt>=SW-XF/2:
            u=min(1,(tt-(SW-XF/2))/XF); pa=Image.blend(pa,photo(b,zb,wsz),u)
        x0,y0,_,_=wins[k]; fr.paste(pa,(x0,y0),wm)
    al=min(1,tt/0.9); 
    layer=tl if al>=1 else tl.copy()
    if al<1:
        a=layer.getchannel("A").point(lambda v:int(v*al)); layer.putalpha(a)
    fr.paste(layer,(0,0),layer)
    if n==int(2.5*FPS): fr.save("poster.jpg",quality=95)
    out.stdin.write(fr.tobytes())
out.stdin.close(); out.wait()

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, glob
W,H=720,1280; FPS=24
BASE=os.path.expanduser('~/workspace/video-editor')
WORK=os.path.expanduser('~/workspace/proactivity/d4-v7')
SANS=os.path.join(BASE,'fonts/overused-grotesk/fonts/ttf/OverusedGrotesk-SemiBold.ttf')
SERIF=os.path.join(BASE,'fonts/libre-caslon-condensed/fonts/ttf/LibreCaslonCondensed-BoldItalic.ttf')
ORANGE=(194,69,45)
def clamp01(v): return max(0.,min(1.,v))
def ease(t): t=clamp01(t); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def gif_frames(p):
    g=Image.open(p); out=[]
    try:
        while True:
            fr=g.convert('RGBA').copy()
            fr.putdata([(r,g_,b,0) if r>240 and g_>240 and b>240 else ((194,69,45,a) if g_>100 and b>100 and r<140 else (r,g_,b,a)) for r,g_,b,a in fr.getdata()])
            bb=fr.split()[3].getbbox()
            if bb: fr=fr.crop(bb)
            out.append(fr); g.seek(g.tell()+1)
    except EOFError: pass
    return out
icons={k:gif_frames(os.path.join(BASE,f'analysis/d4-recreate/icons/{k}.gif')) for k in ['clock','briefcase','growth','resilience','reading']}
files=sorted(glob.glob(os.path.join(WORK,'frames/f*.jpg')))
z=[Image.open(p).convert('RGB').resize((W,H)) for p in files]
N=len(z)
outdir=os.path.join(WORK,'out'); os.makedirs(outdir,exist_ok=True)
def paste_icon(img,name,f,cx,cy,size,alpha=1.0):
    if size<2 or alpha<=0: return
    src=icons[name][f%len(icons[name])]; sc=size/max(src.size); fr=src.resize((max(1,int(src.size[0]*sc)),max(1,int(src.size[1]*sc))))
    if alpha<1: fr.putalpha(fr.split()[3].point(lambda v:int(v*alpha)))
    img.paste(fr,(int(cx-fr.size[0]/2),int(cy-fr.size[1]/2)),fr)
def card_crop(src,w,h,focal=0.44):
    cw,ch=src.size; t=w/h
    if cw/ch>t:
        nw=int(ch*t); x=int((cw-nw)*0.5); box=(x,0,x+nw,ch)
    else:
        nh=int(cw/t); y=int((ch-nh)*focal); box=(0,y,cw,y+nh)
    return src.crop(box).resize((int(w),int(h)))
def gradient(img,y0=560,amax=190):
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); px=ov.load()
    for y in range(y0,H):
        a=int(amax*ease((y-y0)/(H-y0)))
        for x in range(W): px[x,y]=(0,0,0,a)
    img.paste(Image.alpha_composite(img.convert('RGBA'),ov).convert('RGB'),(0,0))
def words_line(d,words,x,y,size,color,t,dur=0.18,font_path=SANS):
    font=ImageFont.truetype(font_path,size)
    for txt,start in words:
        a=ease((t-start)/dur)
        if a>0: d.text((x,y),txt,font=font,fill=color+(int(255*a),))
        x+=d.textlength(txt,font=font)+13
    return x
for fi in range(N):
    t=fi/FPS
    if t<2.05:
        img=z[fi].copy(); gradient(img)
        d=ImageDraw.Draw(img,'RGBA')
        words_line(d,[('tinggal',0.24),('diem',0.66),('aja',1.06)],60,730,39,(255,255,255),t)
        a=ease((t-1.30)/0.35)
        if a>0:
            size=int(lerp(74,80,a)); d.text((60,775),'tiap waktu',font=ImageFont.truetype(SERIF,size),fill=ORANGE+(int(255*a),))
        for name,cx in [('clock',360)]:
            a=ease((t-0.85)/0.5)
            halo=Image.new('RGBA',(W,H),(0,0,0,0))
            ImageDraw.Draw(halo).ellipse([cx-82*a,1052-82*a,cx+82*a,1052+82*a],fill=(255,255,255,int(120*a)))
            halo=halo.filter(ImageFilter.GaussianBlur(18)); img.paste(halo,(0,0),halo)
            paste_icon(img,name,fi,cx,1052,150*a,a)
    elif t<99:
        img=Image.new('RGB',(W,H),(250,250,248))
        d=ImageDraw.Draw(img,'RGBA')
        for x in range(-H,W,64): d.line([(x,0),(x+H,H)],fill=(0,0,0,13),width=2)
        shrink=ease((t-2.05)/0.55)
        swap=ease((t-3.55)/0.55)
        if swap<=0:
            cw=lerp(W,600,shrink); chh=lerp(H,340,shrink); cx=lerp(0,60,shrink); cy=lerp(0,150,shrink)
        else:
            cw=lerp(600,620,swap); chh=lerp(380,430,swap); cx=lerp(60,50,swap); cy=lerp(88,742,swap)
        if shrink>0.4:
            ds=lerp(1.0,0.62,swap)
            bubble_cy=lerp(640,215,swap); avatar_cy=lerp(855,368,swap)
            a1=ease((t-2.35)/0.45); a2=ease((t-2.95)/0.45)
            slide=lerp(250,0,ease((t-2.95)/0.55))
            layer=Image.new('RGBA',(W,H),(0,0,0,0))
            paste_icon(layer,'briefcase',fi,200,avatar_cy-60,220*a1,a1*(1-swap))
            paste_icon(layer,'resilience',fi,520,avatar_cy-60,220*a1,a1*(1-swap))
            if swap>0:
                rise=lerp(120,0,swap)
                paste_icon(layer,'growth',fi,200,300+rise,220,swap)
                paste_icon(layer,'reading',fi,520,300+rise,220,swap)
            if 0<swap<1: layer=layer.filter(ImageFilter.GaussianBlur(3))
            img.paste(layer,(0,0),layer)
        card=card_crop(z[fi],cw,chh)
        if 0<swap<1: card=card.filter(ImageFilter.GaussianBlur(1.5))
        mask=Image.new('L',(int(cw),int(chh)),0)
        ImageDraw.Draw(mask).rounded_rectangle([0,0,int(cw)-1,int(chh)-1],radius=0,fill=255)
        img.paste(card,(int(cx),int(cy)),mask)
        d=ImageDraw.Draw(img,'RGBA')
        if swap<=0:
            words_line(d,[('nggak',2.41),('perlu',2.55),('kerja',2.81),('keras,',3.17)],60,1030,39,(20,20,20),t)
        else:
            words_line(d,[('nggak',3.62),('perlu',3.74)],60,500,39,(20,20,20),t)
            a=ease((t-3.86)/0.3)
            if a>0:
                size=int(lerp(74,80,a)); d.text((60,545),'upgrade diri',font=ImageFont.truetype(SERIF,size),fill=ORANGE+(int(255*a),))
    else:
        img=z[fi].copy()
        flash=ease((t-4.15)/0.12)
        if flash<1:
            white=Image.new('RGB',(W,H),(255,255,255))
            img=Image.blend(white,img,flash)
        gradient(img)
        d=ImageDraw.Draw(img,'RGBA')
        pass
        a=0
        if a>0:
            size=int(lerp(72,122,a)); d.text((64,786),'upgrade diri',font=ImageFont.truetype(SERIF,size),fill=ORANGE+(int(255*a),))
    img.save(os.path.join(outdir,f'seq{fi:03d}.jpg'),quality=92)
print('done',N)

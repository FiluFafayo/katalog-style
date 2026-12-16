from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob,os
import numpy as np
ROOT='/home/hatch/workspace/video-editor'
W,H,N=720,1280,84; OR=(194,69,45)
OG=f'{ROOT}/fonts/overused-grotesk/fonts/otf/OverusedGrotesk-SemiBold.otf'
OGL=f'{ROOT}/fonts/overused-grotesk/fonts/otf/OverusedGrotesk-Light.otf'
LC=f'{ROOT}/fonts/libre-caslon-condensed/fonts/ttf/LibreCaslonCondensed-BoldItalic.ttf'
def font(p,s): return ImageFont.truetype(p,int(s))
def ease(x): return 1-(1-min(1,max(0,x)))**3
def easeio(x):
    x=min(1,max(0,x)); return x*x*(3-2*x)
# transparent PNG cutouts: right person overlaps left by SHAPE, not by white rectangle
cuts=[Image.open(f'{ROOT}/analysis/n8-recreate/assets/12b-7/person-{i}.png').convert('RGBA') for i in range(1,8)]
words=['Karena','kamu','selalu','mikirin','kata','orang','lain.']
frames=[]
for i in range(N):
    im=Image.new('RGB',(W,H),(250,250,250)); d=ImageDraw.Draw(im)
    for x in range(0,W,120): d.line([x,0,x,H],fill=(235,235,235))
    for y in range(0,H,120): d.line([0,y,W,y],fill=(235,235,235))
    for cx,cy,sx,sy in [(36,36,1,1),(W-36,36,-1,1),(36,H-36,1,-1),(W-36,H-36,-1,-1)]:
        d.line([cx,cy,cx+44*sx,cy],fill=(120,120,120),width=4)
        d.line([cx,cy,cx,cy+44*sy],fill=(120,120,120),width=4)
    # zoom out f0-14, pause, ease-in-out pan f20-44; NO vertical shift during slide (shrink removed)
    zoom=1.25-0.25*ease(i/14)
    t2=(i-20)/(N-21); cam=1280*(1-(1-t2)**3) if i>=20 else 0
    # persons on their own layer so the slide blur hits only them
    player=Image.new('RGBA',(W,H),(0,0,0,0))
    for j,c in enumerate(cuts):
        # ascending to the right: leftmost shortest, rightmost tallest; bottoms aligned
        # enlarged: 1050-1260 px tall
        h=int((1050+j*35)*zoom); w=int(c.width*h/c.height)
        # block layering: each person is a full rectangular block pasted on top
        # of the one to its left; spacing 220 so each person stays mostly visible
        # SLIDE: per-column offset grows EXPONENTIALLY to the right,
        # MINUS (not plus): right columns slide further LEFT, lineup compresses
        # (plus spread it out and made it look flat/gepeng)
        pan_prog=(1-(1-t2)**3) if i>=20 else 0
        slide_off=-int(30*((1.5**j)-1)*pan_prog)
        # spacing 265 (more spread out at the start); tuned so that at the
        # final frame person 7 stops with its centre at screen centre (x=360)
        x=int((-60+j*265-cam)*zoom)+slide_off
        # POPUP: sequential, SAME duration (10f), ease-out, from leftmost column
        # person j starts 2 frames after the one to its left
        popup=int(180*(1-ease((i-j*2)/10)))
        ytop=int(1340*zoom)-h+popup
        if x+w<0 or x>W: continue
        r=c.resize((w,h),Image.LANCZOS)
        player.paste(r,(x,ytop),r)
    # slight plain Gaussian blur in the middle of the slide (f32-52, peak f42)
    if 32<=i<=52:
        import math
        rad=3*math.sin(math.pi*(i-32)/20)
        player=player.filter(ImageFilter.GaussianBlur(rad))
    im.paste(player,(0,0),player)
    d=ImageDraw.Draw(im)
    pw=int(620*ease(i/6))
    if pw>40:
        # pill gradient + shadow
        sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([360-pw//2,138,360+pw//2,202],32,fill=(0,0,0,90))
        im.paste(sh.filter(ImageFilter.GaussianBlur(8)),(0,0),sh.filter(ImageFilter.GaussianBlur(8)))
        d=ImageDraw.Draw(im); d.rounded_rectangle([360-pw//2,130,360+pw//2,194],32,fill=OR)
        if i>=5:
            t='nyinyir · sinis · cemberut · melirik · sombong · menertawakan · memutar mata · '
            f=font(OG,32)
            layer=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer)
            ld.text((80-int(cam),146),t*3,font=f,fill=(255,255,255,255))
            mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rounded_rectangle([360-pw//2,130,360+pw//2,194],32,fill=255)
            layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',(W,H),0),mask))
            im.paste(layer,(0,0),layer); d=ImageDraw.Draw(im)
    grad=Image.new('RGBA',(W,520),(0,0,0,0)); ga=np.linspace(0,235,520,dtype=np.uint8)
    grad.putalpha(Image.fromarray(np.repeat(ga[:,None],W,axis=1))); im.paste(grad,(0,H-520),grad); d=ImageDraw.Draw(im)
    if i>=34:
        n=sum(1 for f in [34,40,45,52,58,64,72] if i>=f)
        line1=' '.join(words[:min(4,n)]); line2=' '.join(words[4:n])
        d.text((56,940),line1,font=font(OGL,46),fill=(255,255,255))
        if line2: d.text((56,1000),line2,font=font(LC,64),fill=OR)
    if i==N-1: im=Image.blend(im,Image.new('RGB',(W,H),(180,30,20)),0.45)
    frames.append(im); im.save(f'{ROOT}/analysis/n8-recreate/12b-baru/out{i:03d}.jpg',quality=92)
refs=sorted(glob.glob(f'{ROOT}/analysis/n8-recreate/12b-baru/ref/ref*.jpg'))[:N]
# refs were deleted with rebuild; re-extract fallback handled outside
fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); sheets=[]
for r,im in zip(refs,frames):
    sheet=Image.new('RGB',(720,676),(20,20,20)); d=ImageDraw.Draw(sheet)
    sheet.paste(Image.open(r).resize((360,640)),(0,0)); sheet.paste(im.resize((360,640)),(360,0))
    d.rectangle([0,640,360,676],fill=(60,60,60)); d.text((10,646),'REFERENSI 12B',font=fb,fill='white')
    d.rectangle([360,640,720,676],fill=OR); d.text((370,646),'REBUILD 12B-S9 BARU',font=fb,fill='white')
    sheets.append(sheet)
if sheets:
    sheets[0].save(f'{ROOT}/analysis/n8-recreate/12b-baru/side-by-side.gif',save_all=True,append_images=sheets[1:],duration=42,loop=0,optimize=True)
    sheets[70].save(f'{ROOT}/analysis/n8-recreate/12b-baru/check-70.jpg',quality=90)
print(len(refs))

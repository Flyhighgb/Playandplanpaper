from PIL import Image, ImageDraw, ImageFont
def font(sz,w=800):
    F=ImageFont.truetype('/tmp/sg.ttf',sz)
    try: F.set_variation_by_axes([w])
    except Exception as ex: pass
    return F
W,H=1200,630
im=Image.new('RGB',(W,H),'#EEF2F7');d=ImageDraw.Draw(im)
sx,sy,sw,sh=760,70,330,467
d.rectangle([sx+6,sy+8,sx+sw+6,sy+sh+8],fill='#D3DCEB');d.rectangle([sx,sy,sx+sw,sy+sh],fill='white')
d.text((sx+24,sy+22),'Baby shower bingo',font=font(24,900),fill='#151E4A')
cx,cy,cs=sx+24,sy+70,(sw-48)/5
words=['Bib','Rattle','Teddy','Socks','Book','Wipes','Hat','Dummy','Bottle','Blanket','Muslin','Bath toy','FREE','Lullaby','Booties','Mittens','Swaddle','Bunny','Sling','Bouncer','Play mat','Card','Cot sheet','Teether','Towel']
for i in range(25):
    r,c=divmod(i,5);x0,y0=cx+c*cs,cy+r*cs
    if words[i]=='FREE': d.rectangle([x0,y0,x0+cs,y0+cs],fill='#FFF1A8')
    d.rectangle([x0,y0,x0+cs,y0+cs],outline='#151E4A',width=2)
    ft=font(13,700);tw=d.textlength(words[i],font=ft)
    d.text((x0+(cs-tw)/2,y0+cs/2-8),words[i],font=ft,fill='#151E4A')
for (x,y) in [(sx,sy),(sx+sw,sy),(sx,sy+sh),(sx+sw,sy+sh)]:
    dx=-1 if x==sx else 1; dy=-1 if y==sy else 1
    d.line([x+dx*6,y,x+dx*22,y],fill='#596273',width=2);d.line([x,y+dy*6,x,y+dy*22],fill='#596273',width=2)
d.text((70,90),'Play & Plan Paper',font=font(34,900),fill='#1B2A6B')
y=170
for line in ['Free printable','makers for','calendars, bingo,','charts and hunts']:
    d.text((70,y),line,font=font(62,850),fill='#1B2A6B');y+=74
d.rectangle([70,500,70+330,560],fill='#FFE45C',outline='#1B2A6B',width=3)
d.text((92,512),'Print it on A4 today',font=font(28,800),fill='#1B2A6B')
im.save('og.png')
def icon(n):
    i=Image.new('RGBA',(n,n),(0,0,0,0));dd=ImageDraw.Draw(i);s=n/30
    dd.rounded_rectangle([5*s,2*s,25*s,28*s],radius=2*s,fill='white',outline='#1B2A6B',width=max(2,int(2*s)))
    for yy in (9,13):dd.line([9*s,yy*s,21*s,yy*s],fill='#AEBCD6',width=max(1,int(1.6*s)))
    dd.line([8*s,21.5*s,22*s,21.5*s],fill='#FFE45C',width=int(5*s));dd.line([9*s,21.5*s,18*s,21.5*s],fill='#1B2A6B',width=max(1,int(1.8*s)))
    return i
icon(64).save('favicon.png')
a=Image.new('RGB',(180,180),'#EEF2F7');ic=icon(150);a.paste(ic,(15,15),ic);a.save('img/apple-touch-icon.png')
print('ok')

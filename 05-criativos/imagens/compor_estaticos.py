from PIL import Image, ImageDraw, ImageFont
import os
B=os.path.expanduser('~/workspace/LowTicket - IA/ofertas/cardapio-no-cesto/05-criativos/imagens')
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; SANSB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; SANS="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CREME=(251,246,236); OLIVA=(91,107,63); OLIVA_ESC=(66,80,44); TERRA=(196,85,45); TINTA=(43,36,26)
pecas=[
 ('teste-frango-crocante','estatico-1-frango-crocante','Tenho frango\ne 20 minutos. E agora?','180 receitas equilibradas no app, com tempo e temperatura.'),
 ('sair-do-basico','estatico-2-sair-do-basico','Sua air fryer faz muito\nmais que batata frita.','Café da manhã, jantar e sobremesa: 180 receitas em 6 categorias.'),
 ('semana-montada','estatico-3-semana-montada','A semana decidida\nantes do mercado.','Monte o cardápio em poucos toques, de segunda a domingo.'),
 ('lista-pronta','estatico-4-lista-pronta','A lista de compras\nse monta sozinha.','Quantidades para 2 ou 4 pessoas, por seção do mercado.'),
]
for src,out,head,sub in pecas:
    im=Image.open(f'{B}/brutas/{src}.png').convert('RGB').resize((1080,1350))
    # cream fade bottom 45%
    fade=Image.new('L',(1,1350),0)
    for y in range(1350):
        fade.putpixel((0,y), 0 if y<740 else min(245,int((y-740)/300*245)))
    im=Image.composite(Image.new('RGB',(1080,1350),CREME), im, fade.resize((1080,1350)))
    d=ImageDraw.Draw(im)
    d.text((72,880),head,font=ImageFont.truetype(SERIF,74),fill=TINTA,spacing=8)
    # wrap sub
    f=ImageFont.truetype(SANS,38); words=sub.split(); lines=[]; cur=''
    for w in words:
        if d.textlength(cur+' '+w,font=f)<=900: cur=(cur+' '+w).strip()
        else: lines.append(cur); cur=w
    lines.append(cur)
    d.text((72,1075),'\n'.join(lines),font=f,fill=OLIVA_ESC,spacing=6)
    # pill
    txt='Meu Menu Air Fryer · R$ 29,90 no Pix'; pf=ImageFont.truetype(SANSB,36)
    w=int(d.textlength(txt,font=pf))+64
    d.rounded_rectangle([72,1210,72+w,1286],38,fill=TERRA)
    d.text((72+w/2,1248),txt,font=pf,fill=CREME,anchor='mm')
    d.text((1008,72),'M',font=ImageFont.truetype(SERIF,64),fill=OLIVA_ESC,anchor='mm')
    im.save(f'{B}/{out}.jpg',quality=90)
    im.resize((540,675)).save(f'/tmp/{out}.jpg',quality=85)
    print(out)

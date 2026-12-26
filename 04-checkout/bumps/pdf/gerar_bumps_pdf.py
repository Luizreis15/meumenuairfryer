#!/usr/bin/env python3
"""Gera os PDFs de entrega dos 4 bumps do Meu Menu Air Fryer (mesmo padrao do livro)."""
import re, html
from pathlib import Path
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table,
                                TableStyle, PageBreak, KeepTogether, HRFlowable)

HERE = Path(__file__).resolve().parent
BUMPS = HERE.parent
IMG = BUMPS.parent.parent / "01-produto" / "prototipo" / "img"
TMP = Path("/tmp/mma-bumps-img"); TMP.mkdir(exist_ok=True)

CREME = colors.HexColor("#FBF6EC"); OLIVA = colors.HexColor("#5B6B3F")
OLIVA_ESC = colors.HexColor("#42502C"); TERRA = colors.HexColor("#C4552D")
TINTA = colors.HexColor("#2B241A"); AREIA = colors.HexColor("#F1E7D3")
LINHA = colors.HexColor("#D9CBAE"); CINZA = colors.HexColor("#6B5D49")

for name, f in [("Serif", "LiberationSerif-Regular"), ("Serif-Bold", "LiberationSerif-Bold"),
                ("Serif-Italic", "LiberationSerif-Italic"), ("Sans", "LiberationSans-Regular"),
                ("Sans-Bold", "LiberationSans-Bold"), ("Sans-Italic", "LiberationSans-Italic")]:
    pdfmetrics.registerFont(TTFont(name, f"/usr/share/fonts/truetype/liberation/{f}.ttf"))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic")
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Italic")

def S(name, **kw):
    base = dict(fontName="Sans", fontSize=10, leading=14, textColor=TINTA, alignment=TA_LEFT)
    base.update(kw); return ParagraphStyle(name, **base)

ST = {
 "cover_kicker": S("cover_kicker", fontName="Sans-Bold", fontSize=11, leading=14, textColor=TERRA, alignment=TA_CENTER),
 "cover_title": S("cover_title", fontName="Serif-Bold", fontSize=40, leading=43, textColor=OLIVA_ESC, alignment=TA_CENTER),
 "cover_sub": S("cover_sub", fontName="Serif-Italic", fontSize=15, leading=20, textColor=TINTA, alignment=TA_CENTER),
 "h1": S("h1", fontName="Serif-Bold", fontSize=26, leading=30, textColor=OLIVA_ESC, spaceAfter=6),
 "h2": S("h2", fontName="Serif-Bold", fontSize=15, leading=18, textColor=OLIVA_ESC, spaceBefore=12, spaceAfter=4),
 "h3": S("h3", fontName="Sans-Bold", fontSize=11, leading=14, textColor=TERRA, spaceBefore=10, spaceAfter=3),
 "body": S("body", fontSize=10, leading=14.5, spaceAfter=6),
 "small": S("small", fontSize=8.5, leading=11.5, textColor=CINZA),
 "caption": S("caption", fontName="Sans-Italic", fontSize=8, leading=10, textColor=CINZA, alignment=TA_CENTER, spaceBefore=3),
 "recipe": S("recipe", fontName="Serif-Bold", fontSize=17, leading=20, textColor=OLIVA_ESC, spaceAfter=2),
 "cat_kicker": S("cat_kicker", fontName="Sans-Bold", fontSize=8.5, leading=11, textColor=TERRA),
 "meta": S("meta", fontSize=9, leading=12, alignment=TA_CENTER),
 "meta_b": S("meta_b", fontName="Sans-Bold", fontSize=8.5, leading=11, textColor=OLIVA_ESC, alignment=TA_CENTER),
 "ing": S("ing", fontSize=9.5, leading=13),
 "toc": S("toc", fontSize=9.5, leading=13),
 "tocp": S("tocp", fontSize=9.5, leading=13, alignment=TA_RIGHT),
 "closing": S("closing", fontName="Serif-Bold", fontSize=30, leading=34, textColor=OLIVA_ESC),
 "closing_sub": S("closing_sub", fontName="Serif-Italic", fontSize=13, leading=17, textColor=TINTA),
}

COLLECTIONS = [
 dict(slug="sobremesas-especiais", title="Sobremesas Especiais", expected=30,
      sub="confeitaria e ocasiões na air fryer",
      cover=["bolo-cenoura.jpg", "banana.jpg", "pao-queijo.jpg"],
      pool=["bolo-cenoura.jpg", "banana.jpg", "pao-queijo.jpg"]),
 dict(slug="italiana", title="Culinária Italiana", expected=30,
      sub="clássicos italianos adaptados ao cesto",
      cover=["almondegas.jpg", "escondidinho.jpg", "legumes.jpg"],
      pool=["almondegas.jpg", "escondidinho.jpg", "legumes.jpg", "frango.jpg"]),
 dict(slug="low-carb", title="Low Carb", expected=25,
      sub="proteínas, legumes e queijos no centro do prato",
      cover=["frango.jpg", "peixe.jpg", "legumes.jpg"],
      pool=["frango.jpg", "peixe.jpg", "legumes.jpg", "omelete.jpg"]),
 dict(slug="fim-de-semana-ocasioes", title="Fim de Semana e Ocasiões Especiais", expected=25,
      sub="pratos de compartilhar e mesa de ocasião",
      cover=["asinha.jpg", "batata.jpg", "escondidinho.jpg"],
      pool=["asinha.jpg", "batata.jpg", "escondidinho.jpg", "almondegas.jpg", "frango.jpg"]),
]

def esc(t): return html.escape(str(t).strip())

def crop(src, w_mm, h_mm, tag):
    im = PILImage.open(IMG / src).convert("RGB")
    ratio = w_mm / h_mm; w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
    else:
        nh = int(w / ratio); y = (h - nh) // 2; im = im.crop((0, y, w, y + nh))
    im.thumbnail((1100, 1100))
    out = TMP / f"{Path(src).stem}-{tag}.jpg"
    im.save(out, quality=82)
    return str(out)

def parse(slug):
    text = (BUMPS / f"{slug}.md").read_text(encoding="utf-8")
    intro = ""
    m = re.search(r"^# .+\n\n\*\*Meu Menu Air Fryer\*\*.+\n\n(.+)$", text, re.M)
    if m: intro = m.group(1).strip()
    recipes = []
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        head = block.splitlines()[0].strip()
        nm = re.match(r"(\d+)\.\s+(.+)", head)
        if not nm: continue  # registro de teste interno nao entra no PDF de entrega
        fields = {}
        for line in block.splitlines()[1:]:
            fm = re.match(r"- \*\*(.+?):\*\*\s*(.+)", line.strip())
            if fm: fields[fm.group(1).strip()] = fm.group(2).strip()
        recipes.append(dict(num=int(nm.group(1)), name=nm.group(2).strip(), fields=fields))
    return intro, recipes

class Doc(SimpleDocTemplate):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw); self.pages_of = {}
    def afterFlowable(self, fl):
        def walk(x):
            key = getattr(x, "_key", None)
            if key: self.pages_of[key] = self.page
            for row in getattr(x, "_cellvalues", []) or []:
                for cell in row:
                    for item in (cell if isinstance(cell, list) else [cell]):
                        walk(item)
        walk(fl)

def make_footer(title):
    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(CREME); canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
        if doc.page > 1:
            canvas.setStrokeColor(LINHA); canvas.setLineWidth(0.6)
            canvas.line(15*mm, 14*mm, A4[0]-15*mm, 14*mm)
            canvas.setFont("Sans", 8); canvas.setFillColor(CINZA)
            canvas.drawString(15*mm, 10*mm, f"Meu Menu Air Fryer — {title}")
            canvas.drawRightString(A4[0]-15*mm, 10*mm, str(doc.page))
        canvas.restoreState()
    return footer

def cover(c):
    title = c["title"].replace(" e ", " e<br/>") if len(c["title"]) > 22 else c["title"]
    el = [Spacer(1, 18*mm),
          Paragraph("COLEÇÃO EXTRA · MEU MENU AIR FRYER", ST["cover_kicker"]),
          Spacer(1, 4*mm), Paragraph(title, ST["cover_title"]),
          Spacer(1, 3*mm), Paragraph("na Air Fryer", ST["cover_sub"]),
          Spacer(1, 2*mm),
          Paragraph(f"{c['expected']} receitas · {c['sub']}", ST["cover_sub"]),
          Spacer(1, 7*mm)]
    row = [Image(crop(s, 54, 74, "cover"), width=54*mm, height=74*mm) for s in c["cover"]]
    t = Table([row], colWidths=[56*mm]*3)
    t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                           ("LEFTPADDING", (0,0), (-1,-1), 1*mm), ("RIGHTPADDING", (0,0), (-1,-1), 1*mm)]))
    el += [t, Paragraph("Fotos ilustrativas de direção visual.", ST["caption"]), Spacer(1, 8*mm)]
    badges = [f"{c['expected']} receitas", "tempo e temperatura", "ponto seguro em cada receita"]
    bt = Table([[Paragraph(f"<b>{b}</b>", ST["meta_b"]) for b in badges]], colWidths=[56*mm]*3)
    bt.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), AREIA),
                            ("BOX", (0,0), (-1,-1), 0.6, LINHA), ("INNERGRID", (0,0), (-1,-1), 0.6, LINHA),
                            ("TOPPADDING", (0,0), (-1,-1), 3*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 3*mm)]))
    el += [bt, Spacer(1, 12*mm),
           Paragraph("Uma coleção a mais para a air fryer<br/>que você já tem render de verdade.", ST["cover_sub"]),
           PageBreak()]
    return el

def intro_flow(c, intro):
    el = [Paragraph("Como usar esta coleção", ST["h1"])]
    if intro:
        # remove referencia interna a bump/checkout da descricao de entrega
        txt = re.sub(r"\s*Substitui o bump sazonal[^.]*\.", "", intro)
        txt = re.sub(r"\s*[—–-]\s*distinta[^.]*\.", ".", txt)
        txt = re.sub(r"\s*Coleção distinta[^.]*\.", "", txt)
        txt = re.sub(r"\s*distinta das[^.]*\.", ".", txt)
        el.append(Paragraph(esc(txt), ST["body"]))
    el += [
     Paragraph("Leia a ficha antes de ligar o aparelho", ST["h2"]),
     Paragraph("Cada receita traz rendimento, ingredientes com quantidades, tempo e temperatura, modo de preparo "
               "e o ponto seguro de cozimento. Os tempos são faixas de referência: modelo, potência, tamanho do cesto "
               "e espessura da peça mudam o resultado. Quem manda é o ponto seguro descrito na ficha — centro opaco e "
               "sem rosado em frango e carne moída, peixe opaco em lascas, ovo sem centro líquido. Na dúvida, volte a "
               "peça por 2 minutos e confira de novo.", ST["body"]),
     Paragraph("Regras que valem para todas as receitas", ST["h2"]),
     Paragraph("• Não lote o cesto: ar precisa circular; em receita grande, faça em levas.<br/>"
               "• Papel manteiga ou alumínio soltos são proibidos — voam para a resistência. Use só presos sob o alimento "
               "e dentro do tamanho do cesto, quando a ficha indicar.<br/>"
               "• Só entram utensílios próprios para forno: refratário, forma de metal, silicone próprio para air fryer. "
               "Nada de plástico ou vidro comum.<br/>"
               "• Marinada de carne crua descarta, sempre. Nunca reaproveite como molho sem ferver.<br/>"
               "• Pré-aqueça quando a ficha pedir e vire ou mexa no ponto indicado: é isso que doura por igual.", ST["body"]),
     Paragraph("Sobre as fotos", ST["h2"]),
     Paragraph("As fotos desta edição são ilustrativas, de direção visual, e aparecem marcadas como ilustrativas. "
               "Elas mostram o espírito do prato, não substituem o ponto seguro descrito em cada ficha.", ST["body"]),
     PageBreak()]
    return el

def recipe_flow(c, r):
    f = r["fields"]
    kicker = Paragraph(f"{esc(c['title'].upper())} · RECEITA {r['num']} DE {c['expected']}", ST["cat_kicker"])
    title = Paragraph(esc(r["name"]), ST["recipe"]); title._key = f"{c['slug']}-{r['num']}"
    src = c["pool"][(r["num"] - 1) % len(c["pool"])]
    head = [kicker, title, Spacer(1, 2*mm),
            Image(crop(src, 180, 46, "banner"), width=180*mm, height=46*mm),
            Paragraph("Foto ilustrativa.", ST["caption"]), Spacer(1, 2*mm)]
    tempo = next((v for k, v in f.items() if k.startswith("Tempo e temperatura")), "")
    meta = Table([[Paragraph("<b>Rendimento</b>", ST["meta_b"]),
                   Paragraph("<b>Tempo e temperatura de referência</b>", ST["meta_b"])],
                  [Paragraph(esc(f.get("Rendimento", "")), ST["meta"]),
                   Paragraph(esc(tempo), ST["meta"])]],
                 colWidths=[70*mm, 110*mm])
    meta.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), AREIA),
                              ("BOX", (0,0), (-1,-1), 0.6, LINHA), ("INNERGRID", (0,0), (-1,-1), 0.6, LINHA),
                              ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                              ("TOPPADDING", (0,0), (-1,-1), 1.6*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 1.6*mm)]))
    el = [KeepTogether(head + [meta])]
    ings = [Paragraph("• " + esc(i), ST["ing"])
            for i in f.get("Ingredientes", "").split(";") if i.strip()]
    rows = [[ings[i], ings[i+1] if i+1 < len(ings) else ""] for i in range(0, len(ings), 2)]
    it = Table(rows, colWidths=[90*mm, 90*mm])
    it.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"),
                            ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 3*mm),
                            ("TOPPADDING", (0,0), (-1,-1), 0.7*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0.7*mm)]))
    el += [Paragraph("Ingredientes", ST["h3"]), it,
           Paragraph("Modo de preparo", ST["h3"]),
           Paragraph(esc(f.get("Preparo", "")), ST["body"])]
    seg = Table([[Paragraph(f"<b>Ponto seguro e segurança.</b> {esc(f.get('Segurança', ''))}", ST["body"])]],
                colWidths=[180*mm])
    seg.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#F7E9DF")),
                             ("BOX", (0,0), (-1,-1), 0.6, TERRA),
                             ("LEFTPADDING", (0,0), (-1,-1), 3*mm), ("RIGHTPADDING", (0,0), (-1,-1), 3*mm),
                             ("TOPPADDING", (0,0), (-1,-1), 2*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
    el += [Spacer(1, 2*mm), seg, Spacer(1, 4*mm),
           HRFlowable(width="100%", thickness=0.6, color=LINHA), Spacer(1, 4*mm)]
    return el

def build(c, pages_of=None):
    intro, recipes = parse(c["slug"])
    assert len(recipes) == c["expected"], (c["slug"], len(recipes))
    for r in recipes:
        for req in ("Rendimento", "Ingredientes", "Preparo", "Segurança"):
            assert r["fields"].get(req), (c["slug"], r["num"], req)
    el = cover(c) + intro_flow(c, intro)
    el.append(Paragraph("Sumário", ST["h1"]))
    rows = []
    for r in recipes:
        pg = str(pages_of.get(f"{c['slug']}-{r['num']}", "00")) if pages_of else "00"
        rows.append([Paragraph(f"{r['num']}. {esc(r['name'])}", ST["toc"]), Paragraph(pg, ST["tocp"])])
    t = Table(rows, colWidths=[164*mm, 16*mm])
    t.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0),
                           ("TOPPADDING", (0,0), (-1,-1), 0.5*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0.5*mm),
                           ("LINEBELOW", (0,0), (-1,-2), 0.4, colors.HexColor("#EADFC6"))]))
    el += [t, PageBreak()]
    for r in recipes:
        el += recipe_flow(c, r)
    el += [Spacer(1, 24*mm), Paragraph("Bom apetite.", ST["closing"]), Spacer(1, 4*mm),
           Paragraph("Volte ao app para montar a semana com as 180 receitas, gerar a lista de compras "
                     "e encaixar esta coleção nos dias de ocasião.", ST["closing_sub"])]
    doc = Doc(str(HERE / f"{c['slug']}.pdf"), pagesize=A4,
              leftMargin=15*mm, rightMargin=15*mm, topMargin=15*mm, bottomMargin=16*mm,
              title=f"Meu Menu Air Fryer — {c['title']} na Air Fryer ({c['expected']} receitas)",
              author="Meu Menu Air Fryer")
    foot = make_footer(c["title"])
    doc.build(el, onFirstPage=foot, onLaterPages=foot)
    return doc.pages_of

if __name__ == "__main__":
    for c in COLLECTIONS:
        p1 = build(c)
        p2 = build(c, p1)
        assert p1 == p2, f"paginacao mudou: {c['slug']}"
        print(c["slug"], len(p2), "receitas no sumario")
    print("ok")

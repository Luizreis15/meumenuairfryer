#!/usr/bin/env python3
"""Gera meu-menu-air-fryer.pdf e amostra-gratis.pdf da mesma base do app."""
import json, re, html
from pathlib import Path
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table,
                                TableStyle, PageBreak, KeepTogether, HRFlowable)

BASE = Path(__file__).resolve().parent.parent          # 01-produto/
OUT = BASE / "pdf"
IMG = BASE / "prototipo" / "img"
TMP = Path("/tmp/mma-pdf-img"); TMP.mkdir(exist_ok=True)

CREME = colors.HexColor("#FBF6EC"); OLIVA = colors.HexColor("#5B6B3F")
OLIVA_ESC = colors.HexColor("#42502C"); TERRA = colors.HexColor("#C4552D")
TINTA = colors.HexColor("#2B241A"); AREIA = colors.HexColor("#F1E7D3")
LINHA = colors.HexColor("#D9CBAE"); BRANCO = colors.white

pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Italic", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic")
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Italic")

def S(name, **kw):
    base = dict(fontName="Sans", fontSize=10, leading=14, textColor=TINTA, alignment=TA_LEFT)
    base.update(kw); return ParagraphStyle(name, **base)

ST = {
 "cover_kicker": S("cover_kicker", fontName="Sans-Bold", fontSize=11, leading=14, textColor=TERRA, alignment=TA_CENTER),
 "cover_title": S("cover_title", fontName="Serif-Bold", fontSize=44, leading=46, textColor=OLIVA_ESC, alignment=TA_CENTER),
 "cover_sub": S("cover_sub", fontName="Serif-Italic", fontSize=15, leading=20, textColor=TINTA, alignment=TA_CENTER),
 "cover_note": S("cover_note", fontSize=9, leading=12, textColor=colors.HexColor("#6B5D49"), alignment=TA_CENTER),
 "h1": S("h1", fontName="Serif-Bold", fontSize=26, leading=30, textColor=OLIVA_ESC, spaceAfter=6),
 "h2": S("h2", fontName="Serif-Bold", fontSize=15, leading=18, textColor=OLIVA_ESC, spaceBefore=12, spaceAfter=4),
 "h3": S("h3", fontName="Sans-Bold", fontSize=11, leading=14, textColor=TERRA, spaceBefore=10, spaceAfter=3),
 "body": S("body", fontSize=10, leading=14.5, spaceAfter=6),
 "small": S("small", fontSize=8.5, leading=11.5, textColor=colors.HexColor("#6B5D49")),
 "caption": S("caption", fontName="Sans-Italic", fontSize=8, leading=10, textColor=colors.HexColor("#6B5D49"), alignment=TA_CENTER, spaceBefore=3),
 "recipe": S("recipe", fontName="Serif-Bold", fontSize=17, leading=20, textColor=OLIVA_ESC, spaceAfter=2),
 "cat_kicker": S("cat_kicker", fontName="Sans-Bold", fontSize=8.5, leading=11, textColor=TERRA),
 "meta": S("meta", fontSize=8.5, leading=11, alignment=TA_CENTER),
 "meta_b": S("meta_b", fontName="Sans-Bold", fontSize=8.5, leading=11, textColor=OLIVA_ESC, alignment=TA_CENTER),
 "ing": S("ing", fontSize=9.5, leading=13),
 "step": S("step", fontSize=10, leading=14.5, leftIndent=16, firstLineIndent=-16, spaceAfter=4),
 "toc_cat": S("toc_cat", fontName="Sans-Bold", fontSize=11, leading=15, textColor=OLIVA_ESC, spaceBefore=10, spaceAfter=2),
 "toc": S("toc", fontSize=9.5, leading=13),
 "divider_title": S("divider_title", fontName="Serif-Bold", fontSize=32, leading=36, textColor=OLIVA_ESC),
 "divider_sub": S("divider_sub", fontName="Serif-Italic", fontSize=13, leading=17, textColor=TINTA),
}

CAT_ORDER = ["Café da manhã e brunches", "Lanches e petiscos", "Proteínas",
             "Legumes e acompanhamentos", "Refeições completas e jantares", "Sobremesas"]
CAT_IMG = {"Café da manhã e brunches": "pao-queijo.jpg", "Lanches e petiscos": "chips.jpg",
           "Proteínas": "frango.jpg", "Legumes e acompanhamentos": "legumes.jpg",
           "Refeições completas e jantares": "escondidinho.jpg", "Sobremesas": "bolo-cenoura.jpg"}
CAT_DESC = {
 "Café da manhã e brunches": "Para começar o dia sem fogão e sem repetir o mesmo pão com manteiga.",
 "Lanches e petiscos": "Crocância para a tarde, para a visita e para o fim de semana.",
 "Proteínas": "Frango, carne, peixe e ovo com ponto certo e tempero de verdade.",
 "Legumes e acompanhamentos": "O que transforma o prato principal em refeição completa.",
 "Refeições completas e jantares": "Jantar resolvido em uma travessa, um cesto ou uma montagem só.",
 "Sobremesas": "Doce de air fryer, do bolo de cenoura à banana caramelizada.",
}
HERO_IMG = [("omelete", "omelete.jpg"), ("pão de queijo", "pao-queijo.jpg"),
            ("coxinha de frango", "asinha.jpg"), ("dadinho", "chips.jpg"),
            ("frango crocante", "frango.jpg"), ("coxinha da asa", "asinha.jpg"),
            ("almôndegas", "almondegas.jpg"), ("tilápia", "peixe.jpg"),
            ("batata rústica", "batata.jpg"), ("legumes assados", "legumes.jpg"),
            ("escondidinho", "escondidinho.jpg"), ("frango com batata", "frango.jpg"),
            ("banana caramelizada", "banana.jpg"), ("bolo de cenoura", "bolo-cenoura.jpg")]

def crop(src, w_mm, h_mm, tag):
    """Recorta no centro para a proporção pedida; devolve caminho otimizado."""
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

def esc(t): return html.escape(str(t))

def fmt_range(v):
    if isinstance(v, list):
        return f"{v[0]} min" if v[0] == v[1] else f"{v[0]}–{v[1]} min"
    return f"{v} min"

def fmt_temp(r):
    t = r["temperatura_c"]
    if isinstance(t, list):
        return " → ".join(f"{x} °C" for x in t)
    return f"{t} °C"

def fmt_ing(i):
    q, u = i.get("quantidade"), i.get("unidade")
    if isinstance(q, (int, float)):
        qs = str(int(q)) if float(q).is_integer() else str(q).replace(".", ",")
        return f"<b>{qs} {esc(u or '')}</b> — {esc(i['item'])}".replace(" </b>", "</b>")
    return f"<b>{esc(q)}</b> — {esc(i['item'])}" if q else esc(i["item"])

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

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(CREME); canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
    if doc.page > 1:
        canvas.setStrokeColor(LINHA); canvas.setLineWidth(0.6)
        canvas.line(15*mm, 14*mm, A4[0]-15*mm, 14*mm)
        canvas.setFont("Sans", 8); canvas.setFillColor(colors.HexColor("#6B5D49"))
        canvas.drawString(15*mm, 10*mm, "Meu Menu Air Fryer — 180 receitas equilibradas")
        canvas.drawRightString(A4[0]-15*mm, 10*mm, str(doc.page))
    canvas.restoreState()

def cover(amostra=False):
    el = [Spacer(1, 20*mm),
          Paragraph("AMOSTRA GRÁTIS" if amostra else "LIVRO DIGITAL · APP + PDF", ST["cover_kicker"]),
          Spacer(1, 4*mm),
          Paragraph("Meu Menu<br/>Air Fryer", ST["cover_title"]),
          Spacer(1, 4*mm),
          Paragraph("12 receitas para provar" if amostra else "180 receitas equilibradas", ST["cover_sub"]),
          Paragraph("semana montada e lista de compras pronta", ST["cover_sub"]),
          Spacer(1, 7*mm)]
    imgs = ["frango.jpg", "bolo-cenoura.jpg", "legumes.jpg"]
    row = [Image(crop(s, 54, 74, "cover"), width=54*mm, height=74*mm) for s in imgs]
    t = Table([row], colWidths=[56*mm]*3)
    t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                           ("LEFTPADDING", (0,0), (-1,-1), 1*mm), ("RIGHTPADDING", (0,0), (-1,-1), 1*mm)]))
    el += [t, Paragraph("Fotos ilustrativas de direção visual.", ST["caption"]), Spacer(1, 8*mm)]
    badges = [["6 categorias", "tempo e temperatura", "ponto seguro em cada receita"]] if not amostra else \
             [["2 receitas por categoria", "tempo e temperatura", "ponto seguro em cada receita"]]
    bt = Table([[Paragraph(f"<b>{b}</b>", ST["meta_b"]) for b in badges[0]]], colWidths=[56*mm]*3)
    bt.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), AREIA),
                            ("BOX", (0,0), (-1,-1), 0.6, LINHA),
                            ("INNERGRID", (0,0), (-1,-1), 0.6, LINHA),
                            ("TOPPADDING", (0,0), (-1,-1), 3*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 3*mm)]))
    el += [bt, Spacer(1, 12*mm),
           Paragraph("Escolha pelo tempo que você tem, monte a semana<br/>e saia com a lista de compras pronta.", ST["cover_sub"]),
           PageBreak()]
    return el

def intro():
    return [
     Paragraph("Como usar este livro", ST["h1"]),
     Paragraph("O Meu Menu Air Fryer nasceu de uma cena conhecida: a air fryer na bancada, usada sempre "
               "para os mesmos três ou quatro pratos, enquanto o jantar da família cai no delivery por falta de ideia. "
               "Aqui são 180 receitas equilibradas em 6 categorias, pensadas para tirar o aparelho do básico — "
               "e, no app que acompanha este livro, você escolhe pelo tempo disponível e pelo ingrediente que tem em casa, "
               "monta a semana e gera a lista de compras pronta.", ST["body"]),
     Paragraph("Leia a ficha antes de ligar o aparelho", ST["h2"]),
     Paragraph("Cada receita traz rendimento, tempo de preparo, tempo de air fryer, temperatura, ingredientes com "
               "quantidades, passo a passo, ponto seguro de cozimento e alérgenos. Os tempos são faixas de referência: "
               "modelo, potência, tamanho do cesto e espessura da peça mudam o resultado. Quem manda é o ponto seguro "
               "descrito na ficha — centro opaco e sem rosado em frango e carne moída, peixe opaco em lascas, ovo sem "
               "centro líquido. Na dúvida, volte a peça por 2 minutos e confira de novo.", ST["body"]),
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

def recipe_flow(r, num, banner=False):
    el = []
    kicker = Paragraph(f"{esc(r['categoria'].upper())} · RECEITA {num}" +
                       (" · DESTAQUE" if r.get("heroina") else ""), ST["cat_kicker"])
    title = Paragraph(esc(r["nome"]), ST["recipe"]); title._key = r["id"]
    if banner:
        src = next((v for k, v in HERO_IMG if k in r["nome"].lower()), CAT_IMG[r["categoria"]])
        el += [kicker, title, Spacer(1, 2*mm),
               Image(crop(src, 180, 58, "banner"), width=180*mm, height=58*mm),
               Paragraph("Foto ilustrativa.", ST["caption"]), Spacer(1, 2*mm)]
    elif r.get("heroina"):
        src = next((v for k, v in HERO_IMG if k in r["nome"].lower()), CAT_IMG[r["categoria"]])
        cap = S("cap_left", fontName="Sans-Italic", fontSize=8, leading=10,
                textColor=colors.HexColor("#6B5D49"), spaceBefore=2)
        el += [kicker, title, Spacer(1, 2*mm),
               Image(crop(src, 118, 52, "hero"), width=118*mm, height=52*mm, hAlign="LEFT"),
               Paragraph("Foto ilustrativa.", cap)]
    else:
        el += [kicker, title]
    meta = Table([[Paragraph("<b>Rendimento</b>", ST["meta_b"]), Paragraph("<b>Preparo</b>", ST["meta_b"]),
                   Paragraph("<b>Air fryer</b>", ST["meta_b"]), Paragraph("<b>Temperatura</b>", ST["meta_b"]),
                   Paragraph("<b>Tempo total</b>", ST["meta_b"])],
                  [Paragraph(esc(r["rendimento"]), ST["meta"]),
                   Paragraph(fmt_range(r["tempo_preparo_min"]), ST["meta"]),
                   Paragraph(fmt_range(r["tempo_airfryer_min"]), ST["meta"]),
                   Paragraph(fmt_temp(r), ST["meta"]),
                   Paragraph(fmt_range(r["tempo_total_min"]), ST["meta"])]],
                 colWidths=[64*mm, 29*mm, 29*mm, 29*mm, 29*mm])
    meta.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), AREIA),
                              ("BOX", (0,0), (-1,-1), 0.6, LINHA), ("INNERGRID", (0,0), (-1,-1), 0.6, LINHA),
                              ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                              ("TOPPADDING", (0,0), (-1,-1), 1.6*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 1.6*mm)]))
    el = [KeepTogether(el + [Spacer(1, 2*mm), meta])]
    extra = []
    if r.get("tempo_espera_descricao"):
        w = f" ({fmt_range(r['tempo_espera_min'])})" if r.get("tempo_espera_min") else ""
        extra.append(f"<b>Espera à parte:</b> {esc(r['tempo_espera_descricao'])}{w}.")
    if r.get("observacao_tempo"):
        extra.append(f"<b>Tempo:</b> {esc(r['observacao_tempo'])}")
    if r.get("temperatura_descricao"):
        extra.append(f"<b>Temperatura:</b> {esc(r['temperatura_descricao'])}")
    if extra:
        el += [Spacer(1, 1.5*mm), Paragraph(" ".join(extra), ST["small"])]
    el += [Paragraph("Ingredientes", ST["h3"])]
    ings = [Paragraph("• " + fmt_ing(i), ST["ing"]) for i in r["ingredientes"]]
    rows = [[ings[i], ings[i+1] if i+1 < len(ings) else ""] for i in range(0, len(ings), 2)]
    it = Table(rows, colWidths=[90*mm, 90*mm])
    it.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"),
                            ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 3*mm),
                            ("TOPPADDING", (0,0), (-1,-1), 0.7*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0.7*mm)]))
    el += [it, Paragraph("Modo de preparo", ST["h3"])]
    for n, step in enumerate(r["preparo"], 1):
        el.append(Paragraph(f"<b>{n}.</b>  {esc(step)}", ST["step"]))
    seg = Table([[Paragraph(f"<b>Ponto seguro e segurança.</b> {esc(r['seguranca'])}", ST["body"])]], colWidths=[180*mm])
    seg.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#F7E9DF")),
                             ("BOX", (0,0), (-1,-1), 0.6, TERRA),
                             ("LEFTPADDING", (0,0), (-1,-1), 3*mm), ("RIGHTPADDING", (0,0), (-1,-1), 3*mm),
                             ("TOPPADDING", (0,0), (-1,-1), 2*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
    el += [Spacer(1, 2*mm), seg,
           Paragraph(f"<b>Alérgenos:</b> {esc(r['alergenos_texto'])}", ST["small"]),
           Spacer(1, 4*mm), HRFlowable(width="100%", thickness=0.6, color=LINHA), Spacer(1, 4*mm)]
    return el

def divider(cat, count):
    return [Spacer(1, 18*mm),
            Paragraph("CATEGORIA", ST["cat_kicker"]),
            Paragraph(esc(cat), ST["divider_title"]),
            Spacer(1, 3*mm), Paragraph(CAT_DESC[cat], ST["divider_sub"]),
            Paragraph(f"{count} receitas", ST["h3"]), Spacer(1, 5*mm),
            Image(crop(CAT_IMG[cat], 180, 92, "div"), width=180*mm, height=92*mm),
            Paragraph("Foto ilustrativa de direção visual.", ST["caption"]), PageBreak()]

# ---------- bônus (markdown simples) ----------
def md_inline(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", t)
    return t

def bonus_flow(path):
    el, lines = [], path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip() or ln.strip() == "---":
            i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            ncol = max(len(r) for r in rows)
            data = [[Paragraph(md_inline(c), ST["small"]) for c in r + [""]*(ncol-len(r))] for r in rows]
            t = Table(data, colWidths=[180*mm/ncol]*ncol, repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), AREIA),
                                   ("BOX", (0,0), (-1,-1), 0.6, LINHA), ("INNERGRID", (0,0), (-1,-1), 0.6, LINHA),
                                   ("VALIGN", (0,0), (-1,-1), "TOP"),
                                   ("TOPPADDING", (0,0), (-1,-1), 1.2*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 1.2*mm),
                                   ("LEFTPADDING", (0,0), (-1,-1), 1.5*mm), ("RIGHTPADDING", (0,0), (-1,-1), 1.5*mm)]))
            el += [t, Spacer(1, 3*mm)]; continue
        if ln.startswith("# "):
            p = Paragraph(md_inline(ln[2:].replace(" — Meu Menu Air Fryer", "")), ST["h1"])
            p._key = "bonus-" + path.stem; el.append(p)
        elif ln.startswith("## "):
            el.append(Paragraph(md_inline(ln[3:]), ST["h2"]))
        elif ln.startswith("### "):
            el.append(Paragraph(md_inline(ln[4:]), ST["h3"]))
        elif re.match(r"^\s*[-•] ", ln):
            el.append(Paragraph("• " + md_inline(re.sub(r"^\s*[-•] ", "", ln)), ST["body"]))
        elif re.match(r"^\d+\. ", ln):
            n, txt = ln.split(". ", 1)
            el.append(Paragraph(f"<b>{n}.</b>  {md_inline(txt)}", ST["step"]))
        else:
            el.append(Paragraph(md_inline(ln), ST["body"]))
        i += 1
    return el

BONUS = [("cardapio-30-dias.md", "Cardápio de 30 dias"),
         ("temperos-marinadas.md", "Temperos e marinadas"),
         ("molhos-caseiros.md", "Molhos caseiros"),
         ("bebidas-refrescantes.md", "Bebidas refrescantes"),
         ("limpeza-cuidados.md", "Limpeza e cuidados com a air fryer")]

def build_full(pages_of=None):
    recipes = json.loads((BASE / "app/dados/receitas.json").read_text(encoding="utf-8"))
    by_cat = {c: [r for r in recipes if r["categoria"] == c] for c in CAT_ORDER}
    el = cover() + intro()
    # sumário
    el.append(Paragraph("Sumário", ST["h1"]))
    for cat in CAT_ORDER:
        el.append(Paragraph(f"{esc(cat)} — {len(by_cat[cat])} receitas", ST["toc_cat"]))
        rows = []
        for r in by_cat[cat]:
            pg = str(pages_of.get(r["id"], "000")) if pages_of else "000"
            rows.append([Paragraph(esc(r["nome"]), ST["toc"]),
                         Paragraph(pg, S("tocp", fontSize=9.5, leading=13, alignment=2))])
        t = Table(rows, colWidths=[164*mm, 16*mm])
        t.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0),
                               ("TOPPADDING", (0,0), (-1,-1), 0.5*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0.5*mm),
                               ("LINEBELOW", (0,0), (-1,-2), 0.4, colors.HexColor("#EADFC6"))]))
        el.append(t)
    el.append(Paragraph("Bônus", ST["toc_cat"]))
    rows = [[Paragraph(name, ST["toc"]),
             Paragraph(str(pages_of.get("bonus-" + Path(f).stem, "000")) if pages_of else "000",
                       S("tocp2", fontSize=9.5, leading=13, alignment=2))] for f, name in BONUS]
    t = Table(rows, colWidths=[164*mm, 16*mm])
    t.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0),
                           ("TOPPADDING", (0,0), (-1,-1), 0.5*mm), ("BOTTOMPADDING", (0,0), (-1,-1), 0.5*mm)]))
    el += [t, PageBreak()]
    num = 0
    for cat in CAT_ORDER:
        el += divider(cat, len(by_cat[cat]))
        for r in by_cat[cat]:
            num += 1; el += recipe_flow(r, num)
        el.append(PageBreak())
    el += [Spacer(1, 18*mm), Paragraph("BÔNUS", ST["cat_kicker"]),
           Paragraph("Para ir além das 180", ST["divider_title"]), Spacer(1, 3*mm),
           Paragraph("Cardápio de 30 dias, temperos e marinadas, molhos caseiros, "
                     "bebidas refrescantes e limpeza e cuidados com o aparelho.", ST["divider_sub"]),
           Spacer(1, 5*mm), Image(crop("legumes.jpg", 180, 92, "div"), width=180*mm, height=92*mm),
           Paragraph("Foto ilustrativa de direção visual.", ST["caption"]), PageBreak()]
    for f, _ in BONUS:
        el += bonus_flow(BASE / "bonus" / f)
        el.append(PageBreak())
    el += [Spacer(1, 30*mm), Paragraph("Bom apetite.", ST["divider_title"]), Spacer(1, 4*mm),
           Paragraph("Monte a semana no app, gere a lista de compras e cozinhe sem pensar no que fazer. "
                     "A air fryer que você já tem rende muito mais do que três ou quatro pratos.", ST["divider_sub"])]
    doc = Doc(str(OUT / "meu-menu-air-fryer.pdf"), pagesize=A4,
              leftMargin=15*mm, rightMargin=15*mm, topMargin=15*mm, bottomMargin=16*mm,
              title="Meu Menu Air Fryer — 180 receitas equilibradas", author="Meu Menu Air Fryer")
    doc.build(el, onFirstPage=footer, onLaterPages=footer)
    return doc.pages_of

def build_amostra():
    recipes = json.loads((BASE / "app/dados/receitas.json").read_text(encoding="utf-8"))
    chosen = []
    for cat in CAT_ORDER:
        hero = [r for r in recipes if r["categoria"] == cat and r.get("heroina")]
        chosen += hero[:2]
    assert len(chosen) == 12, len(chosen)
    el = cover(amostra=True)
    el += [Paragraph("Uma prova do livro completo", ST["h1"]),
           Paragraph("Estas 12 receitas — duas de cada categoria — são uma amostra do Meu Menu Air Fryer. "
                     "No produto completo são 180 receitas equilibradas em 6 categorias, com o app para escolher pelo tempo "
                     "e pelo ingrediente, montar a semana e gerar a lista de compras pronta, mais os bônus: cardápio de "
                     "30 dias, temperos e marinadas, molhos caseiros, bebidas refrescantes e o guia de limpeza e cuidados.",
                     ST["body"]),
           Paragraph("Os tempos são faixas de referência e quem manda é o ponto seguro de cada ficha. "
                     "As fotos são ilustrativas, de direção visual.", ST["body"]),
           Spacer(1, 4*mm), HRFlowable(width="100%", thickness=0.6, color=LINHA), Spacer(1, 4*mm)]
    for n, r in enumerate(chosen, 1):
        el += recipe_flow(r, n, banner=True)
    el += [Spacer(1, 12*mm), Paragraph("Gostou da prova?", ST["h1"]),
           Paragraph("O Meu Menu Air Fryer completo traz as 180 receitas, o app com semana montada e lista de compras "
                     "pronta e todos os bônus, por <b>R$ 29,90 no Pix</b>, pagamento único e garantia de 7 dias.", ST["body"]),
           Paragraph("Sua air fryer rende muito mais do que três ou quatro pratos.", ST["divider_sub"])]
    doc = Doc(str(OUT / "amostra-gratis.pdf"), pagesize=A4,
              leftMargin=15*mm, rightMargin=15*mm, topMargin=15*mm, bottomMargin=16*mm,
              title="Meu Menu Air Fryer — Amostra grátis (12 receitas)", author="Meu Menu Air Fryer")
    doc.build(el, onFirstPage=footer, onLaterPages=footer)
    return [r["nome"] for r in chosen]

if __name__ == "__main__":
    pages = build_full()                 # passagem 1: registra páginas
    print("passagem 1:", len(pages), "marcadores")
    pages2 = build_full(pages)           # passagem 2: sumário paginado
    assert pages == pages2, "paginação mudou entre passagens"
    print("amostra:", build_amostra())
    print("ok")

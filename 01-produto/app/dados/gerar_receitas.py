#!/usr/bin/env python3
"""Gera receitas.json (base do app Meu Menu Air Fryer) a partir das fichas
detalhadas em ../../catalogo/fichas-*.md. Nenhum dado é inventado: campo
ausente na ficha vira null e entra no relatório de validação.
tempo_total_min = tempo_preparo + tempo_airfryer (faixa); espera
(geladeira, marinada, hidratação etc.) fica em tempo_espera_min, à parte.
secao_mercado é classificação derivada do nome do ingrediente (a ficha não
traz seção); item sem regra cai em "outros" e é listado no relatório.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
CAT = BASE.parent.parent / "catalogo"

ARQUIVOS = [  # (arquivo, prefixo do id, contagem esperada)
    ("fichas-cafe-da-manha.md", "cafe-da-manha", 25),
    ("fichas-lanches.md", "lanches", 30),
    ("fichas-proteinas.md", "proteinas", 40),
    ("fichas-legumes.md", "legumes", 30),
    ("fichas-refeicoes.md", "refeicoes", 35),
    ("fichas-sobremesas.md", "sobremesas", 20),
]
# Heroínas do índice 00-indice-180.md, casadas com a ficha oficial de cada uma
HEROINAS = {("cafe-da-manha", 3), ("cafe-da-manha", 1), ("lanches", 1),
            ("lanches", 11), ("proteinas", 1), ("proteinas", 2),
            ("proteinas", 26), ("proteinas", 16), ("legumes", 1),
            ("legumes", 18), ("refeicoes", 1), ("refeicoes", 2),
            ("sobremesas", 2), ("sobremesas", 1)}

lacunas = []          # (receita, campo, detalhe)
qtd_nao_numerica = [] # (receita, item, texto)
secao_outros = Counter()

def limpa(s):
    return re.sub(r"\*\*", "", s).strip().strip("·").strip()

def faixa_ou_int(a, b):
    return a if a == b else [a, b]

DUR = re.compile(r"(\d+)(?:\s*(?:–|-|a)\s*(\d+))?\s*(min|minutos|h|horas)\b")

def soma_duracoes(texto):
    """Soma durações de um texto de espera; faixa vira [min,max]."""
    lo = hi = 0; achou = False
    for m in DUR.finditer(texto):
        mult = 60 if m.group(3).startswith("h") else 1
        a = int(m.group(1)) * mult
        b = int(m.group(2)) * mult if m.group(2) else a
        lo += a; hi += b; achou = True
    return (lo, hi) if achou else None

def parse_tempos(prep_txt, air_txt, nome):
    obs = []
    m = DUR.match(prep_txt.strip())
    if not m:
        lacunas.append((nome, "tempo_preparo_min", prep_txt)); return None, None, None, None, None
    mult = 60 if m.group(3).startswith("h") else 1
    p_lo = int(m.group(1)) * mult
    p_hi = int(m.group(2)) * mult if m.group(2) else p_lo
    resto = prep_txt[m.end():].strip()
    # alternativa "10 min (com mandioca já cozida) ou 25 min cozinhando do zero"
    alt = re.search(r"\bou\s+(\d+)\s*(min|minutos)\b", resto)
    if alt:
        p_hi = max(p_hi, int(alt.group(1))); obs.append(f"preparo: {prep_txt}")
        resto = ""
    espera_min = espera_desc = None
    esp = None
    mp = re.search(r"\(\+\s*([^)]+)\)", resto)
    if mp: esp = mp.group(1)
    elif resto.startswith("+"): esp = resto[1:].strip()
    elif resto.startswith(", mais"): esp = resto[len(", mais"):].strip()
    elif resto.startswith("mais "): esp = resto[5:].strip()
    if esp:
        esp = esp.rstrip(".")
        s = soma_duracoes(esp)
        espera_desc = esp
        if s: espera_min = faixa_ou_int(*s)
        else: lacunas.append((nome, "tempo_espera_min", f"espera sem tempo na ficha: {esp}"))
    elif resto:
        obs.append(f"preparo: {prep_txt}")
    m2 = DUR.match(air_txt.strip())
    if not m2:
        lacunas.append((nome, "tempo_airfryer_min", air_txt)); a_lo = a_hi = None
    else:
        a_lo = int(m2.group(1)); a_hi = int(m2.group(2)) if m2.group(2) else a_lo
        resto2 = air_txt[m2.end():].strip()
        if resto2: obs.append(f"air fryer: {air_txt}")
    total = [p_lo + a_lo, p_hi + a_hi] if a_lo is not None else None
    return (faixa_ou_int(p_lo, p_hi), [a_lo, a_hi] if a_lo is not None else None,
            total, espera_min, espera_desc, "; ".join(obs) or None)

# ---------- seção de mercado (derivada do nome do item) ----------
REGRAS_SECAO = [
    ("mercearia", ["leite de coco", "leite condensado", "doce de leite", "farinha",
                   "fubá", "flocão", "polvilho", "goma de tapioca", "tapioca granulada",
                   "aveia", "açúcar", "arroz", "feijão", "lentilha", "grão-de-bico",
                   "quinoa", "macarrão", "nhoque", "canjica", "pipoca", "amido",
                   "maisena", "fermento", "chocolate", "cacau", "café", "mel",
                   "azeite", "óleo", "coco ralado", "amendoim", "castanha", "nozes",
                   "avelã", "granola", "uva-passa", "passas", "goiabada", "baunilha",
                   "essência", "tofu", "trigo para", "bicarbonato", "champignon", "caldo de frango", "caldo de carne", "milho verde em lata", "ervilha em lata",
                   "atum em lata", "sardinha em lata", "panko", "farinha de rosca"]),
    ("temperos e condimentos", ["sal ", "sal e", "pimenta", "páprica", "canela",
                   "orégano", "colorau", "cominho", "cúrcuma", "açafrão", "curry",
                   "louro", "noz-moscada", "cravo", "alho em pó", "cebola em pó",
                   "gengibre em pó", "ervas finas", "tempero", "extrato de tomate",
                   "molho de tomate", "passata", "ketchup", "mostarda", "maionese",
                   "vinagre", "shoyu", "molho inglês", "barbecue", "chimichurri",
                   "lemon pepper", "erva-doce", "gergelim", "molho de soja", "alecrim seco", "tomilho seco", "salsa desidratada"]),
    ("laticínios e ovos", ["queijo", "muçarela", "parmesão", "coalho", "ricota",
                   "requeijão", "manteiga", "leite", "iogurte", "creme de leite",
                   "nata", "cream cheese", "ovo", "gema", "claras", "chantilly"]),
    ("carnes e peixes", ["frango", "carne", "peixe", "tilápia", "salmão", "atum",
                   "camarão", "linguiça", "presunto", "bacon", "peru", "costelinha",
                   "acém", "patinho", "filé", "sobrecoxa", "coxa", "sardinha",
                   "lombo", "pernil", "mortadela", "salsicha", "picanha", "bife",
                   "alcatra", "cupim", "fraldinha", "maminha", "cordeiro", "polvo",
                   "lula", "mexilhão", "carne-seca", "carne seca", "charque", "paio",
                   "calabresa", "bacalhau", "bisteca", "peito de peru", "hambúrguer"]),
    ("padaria", ["pão", "massa de pastel", "massa folhada", "massa pronta",
                   "massa de esfirra", "baguete", "tortilha", "wrap", "rap10", "brioche"]),
    ("hortifruti", ["tomate", "cebola", "alho", "batata", "cenoura", "abobrinha",
                   "berinjela", "pimentão", "brócolis", "couve", "alface",
                   "cheiro-verde", "salsinha", "cebolinha", "coentro", "manjericão",
                   "alecrim", "tomilho", "hortelã", "limão", "laranja", "banana",
                   "maçã", "morango", "abacaxi", "manga", "mamão", "uva", "pera",
                   "abóbora", "mandioca", "inhame", "milho", "ervilha", "vagem",
                   "quiabo", "chuchu", "beterraba", "repolho", "acelga", "espinafre",
                   "rúcula", "pepino", "gengibre", "coco fresco", "abacate",
                   "maracujá", "kiwi", "pêssego", "ameixa", "figo", "caqui",
                   "melancia", "melão", "tangerina", "lima", "salsão", "aipo",
                   "alho-poró", "cogumelo", "shimeji", "shitake", "palmito",
                   "azeitona", "jiló", "maxixe", "cará", "batata-doce", "aipim",
                   "mandioquinha", "sálvia", "rabanete", "nabo", "agrião", "mostarda em folha"]),
]
def secao_mercado(item):
    s = " " + item.lower() + " "
    if re.match(r"\s*(água|gelo)\b", s) or "caldo do cozimento" in s:
        secao_outros[item] += 1; return "outros"
    for secao, chaves in REGRAS_SECAO:
        if any(k in s for k in chaves): return secao
    secao_outros[item] += 1; return "outros"

UNID_NORM = {"unidade": "un", "unidades": "un", "dentes": "dente", "folhas": "folha",
             "pitadas": "pitada", "fatias": "fatia", "ramos": "ramo"}
def parse_quantidade(peso, nome, item):
    s = limpa(peso)
    m = re.match(r"^(?:cerca de\s+)?(\d+(?:[.,]\d+)?)(?:\s*(?:–|-)\s*(\d+(?:[.,]\d+)?))?\s*"
                 r"(kg|g|ml|l|un|unidades?|dentes?|folhas?|pitadas?|fatias?|ramos?|discos?|rolos?|latas?|pacotes?|caixas?|maços?|cabeças?|xícaras?(?:\s*\(chá\))?|colher(?:es)?\s*\((?:sopa|chá)\))?"
                 r"\s*(\(.*\))?\s*$", s)
    if m and (m.group(3) or m.group(4) or True):
        def num(x): return float(x.replace(",", ".")) if ("." in x or "," in x) else int(x)
        q = num(m.group(1))
        if m.group(2): q = [q, num(m.group(2))]
        u = m.group(3)
        if u: u = UNID_NORM.get(u, u)
        return q, u
    qtd_nao_numerica.append((nome, item, s))
    return s, None

def parse_ingredientes(secao, nome):
    ings = []
    for linha in secao.splitlines():
        linha = linha.strip()
        if linha.startswith("|") and "---" not in linha and "Ingrediente" not in linha:
            cols = [c.strip() for c in linha.strip("|").split("|")]
            if len(cols) >= 2 and cols[0]:
                item = limpa(cols[0]); q, u = parse_quantidade(cols[1], nome, item)
                ings.append({"item": item, "quantidade": q, "unidade": u,
                             "secao_mercado": secao_mercado(item)})
        elif linha.startswith("- ") and " — " in linha:
            # sobremesas juntam 2+ ingredientes numa linha, separados por " · "
            partes = [p for p in linha[2:].split(" · ") if " — " in p]
            for parte in partes:
                item, resto = parte.split(" — ", 1)
                item = limpa(item)
                peso = limpa(resto)
                # quantidade é o trecho antes do parêntese de medida caseira,
                # salvo quando o parêntese faz parte de composto ("+ 30 ml")
                mp = re.match(r"^(.+?)\s*\((?:cerca de|aproximadamente|2 |1 |3 |4 |5 |6 |7 |8 |9 |½|¼|¾|1½|1/2|1/4|3/4)", peso)
                if mp and "+" not in peso: peso = mp.group(1)
                elif " (" in peso and "+" not in peso: peso = peso.split(" (")[0]
                peso = peso.split(",")[0] if re.match(r"^\d", peso) else peso
                q, u = parse_quantidade(peso, nome, item)
                ings.append({"item": item, "quantidade": q, "unidade": u,
                             "secao_mercado": secao_mercado(item)})
    return ings

ALERGENOS_CONHECIDOS = ["trigo/glúten", "glúten", "trigo", "leite", "ovo", "peixe",
                        "crustáceos", "camarão", "soja", "amendoim", "castanha-de-caju",
                        "castanhas", "nozes", "gergelim", "mostarda", "avelã"]
def nomes_alergenos(texto):
    t = texto.lower()
    if t.startswith("nenhum") or t.startswith("não contém"): return []
    achados = []
    for a in ALERGENOS_CONHECIDOS:
        if a in t and not (a in ("trigo", "glúten") and "trigo/glúten" in achados):
            achados.append(a)
    if "trigo" in achados and "glúten" in achados:
        achados = ["trigo/glúten" if a == "trigo" else a for a in achados if a != "glúten"]
    return achados

def secao_texto(corpo, titulo_regex):
    m = re.search(rf"^### {titulo_regex}\s*\n(.*?)(?=^### |^## |\Z)", corpo, re.M | re.S)
    return m.group(1).strip() if m else None

def parse_seguranca_alergenos(corpo, nome):
    ponto = proibido = alerg_txt = None; alergenos = None
    m = re.search(r"^- \*\*Ponto seguro[^:*]*:\*\* (.+)$", corpo, re.M)
    if m: ponto = limpa(m.group(1))
    m = re.search(r"\*\*(?:Utensílio proibido|Proibido):\*\* ([^\n]+)", corpo)
    if m: proibido = limpa(m.group(1))
    m = re.search(r"^- \*\*Alérgenos:\*\* (.+)$", corpo, re.M)
    if m:
        alerg_txt = limpa(m.group(1)); alergenos = nomes_alergenos(alerg_txt)
    if ponto is None:  # refeições: seções próprias
        t = secao_texto(corpo, r"Ponto seguro de cozimento")
        if t: ponto = " ".join(limpa(l.lstrip("- ")) for l in t.splitlines() if l.strip())
        t = secao_texto(corpo, r"Utensílio permitido/proibido")
        if t:
            mp = re.search(r"\*\*Proibido:\*\* (.+)", t)
            if mp: proibido = limpa(mp.group(1))
        t = secao_texto(corpo, r"Alérgenos")
        if t:
            linhas = [limpa(l.lstrip("- ")) for l in t.splitlines() if l.strip()]
            alerg_txt = " ".join(linhas)
            negritos = re.findall(r"\*\*([^*]+?)(?:[:.]|\*\*)", t)
            alergenos = []
            for n in negritos:
                alergenos += [a for a in nomes_alergenos(n) if a not in alergenos]
            if alerg_txt.lower().startswith("não contém"): alergenos = []
    if ponto is None:  # sobremesas: seções combinadas
        t = secao_texto(corpo, r"Ponto seguro · Alérgenos")
        if t:
            paragrafo = " ".join(l.strip() for l in t.splitlines() if l.strip())
            negritos = re.findall(r"\*\*([^*]+)\*\*", paragrafo)
            alergenos = []
            for n in negritos:
                alergenos += [a for a in nomes_alergenos(n) if a not in alergenos]
            alerg_txt = limpa(paragrafo[paragrafo.find("**"):]) if "**" in paragrafo else limpa(paragrafo)
            ponto = limpa(paragrafo.split("**")[0])
            if "nenhum" in paragrafo.lower() and not negritos: alergenos = []
        t = secao_texto(corpo, r"Utensílio · Cesto")
        if t:
            mp = re.search(r"Proibido: ([^.]+)\.", t)
            if mp: proibido = limpa(mp.group(1))
    if not ponto: lacunas.append((nome, "seguranca", "sem ponto seguro na ficha"))
    if not proibido: lacunas.append((nome, "seguranca", "sem utensílio proibido na ficha"))
    if alergenos is None:
        lacunas.append((nome, "alergenos", "sem campo de alérgenos na ficha")); alergenos = None
    partes = []
    if ponto: partes.append(f"Ponto seguro: {ponto}")
    if proibido: partes.append(f"Utensílio proibido: {proibido}")
    return " ".join(partes) or None, alergenos, alerg_txt

def campo(corpo, rotulos):
    for r in rotulos:
        m = re.search(rf"\*\*{r}:\*\* (.+?)(?= · \*\*|\n|$)", corpo)
        if m: return limpa(m.group(1))
    return None

receitas = []
for arquivo, prefixo, esperado in ARQUIVOS:
    texto = (CAT / arquivo).read_text(encoding="utf-8")
    blocos = re.split(r"^## (\d+)\. (.+)$", texto, flags=re.M)[1:]
    assert len(blocos) == esperado * 3, (arquivo, len(blocos) // 3)
    for i in range(0, len(blocos), 3):
        num, nome, corpo = int(blocos[i]), blocos[i + 1].strip(), blocos[i + 2]
        nome = limpa(nome)
        categoria = campo(corpo, ["Categoria"])
        tags_txt = campo(corpo, ["Tags"])
        tags = [t.strip().lower() for t in re.split(r"[·;,]", tags_txt)] if tags_txt else None
        if tags: tags = [t for t in tags if t]
        rendimento = campo(corpo, [r"Rendimento/porções", "Rendimento"])
        prep_txt = campo(corpo, ["Tempo de preparo", "Preparo"])
        air_txt = campo(corpo, ["Tempo de air fryer estimado", "Air fryer estimado"])
        temp_txt = campo(corpo, ["Temperatura"])
        temps = [int(x) for x in re.findall(r"(\d+)\s*°C", temp_txt)] if temp_txt else []
        temperatura = temps[0] if len(temps) == 1 else (temps or None)
        if not temps: lacunas.append((nome, "temperatura_c", str(temp_txt)))
        prep, air, total, espera, espera_desc, obs = parse_tempos(prep_txt, air_txt, nome)
        ing_sec = secao_texto(corpo, "Ingredientes") or ""
        ingredientes = parse_ingredientes(ing_sec, nome)
        prep_sec = secao_texto(corpo, "Modo de preparo") or ""
        passos = []
        for linha in prep_sec.splitlines():
            linha = linha.strip()
            mp = re.match(r"^\d+\.\s+(.+)", linha)
            if mp: passos.append(limpa(mp.group(1)))
            elif linha and passos and not linha.startswith(("-", "#", "|")):
                passos[-1] += " " + limpa(linha)
        seguranca, alergenos, alerg_txt = parse_seguranca_alergenos(corpo, nome)
        for campo_nome, valor in [("categoria", categoria), ("tags", tags),
                                  ("rendimento", rendimento), ("ingredientes", ingredientes),
                                  ("preparo", passos), ("seguranca", seguranca)]:
            if not valor: lacunas.append((nome, campo_nome, "vazio/ausente na ficha"))
        receitas.append({
            "id": f"{prefixo}-{num:02d}", "nome": nome, "categoria": categoria,
            "tags": tags, "rendimento": rendimento,
            "tempo_preparo_min": prep, "tempo_airfryer_min": air,
            "tempo_total_min": total, "tempo_espera_min": espera,
            "tempo_espera_descricao": espera_desc, "observacao_tempo": obs,
            "temperatura_c": temperatura,
            "temperatura_descricao": temp_txt if len(temps) > 1 else None,
            "ingredientes": ingredientes, "preparo": passos,
            "seguranca": seguranca, "alergenos": alergenos,
            "alergenos_texto": alerg_txt,
            "heroina": (prefixo, num) in HEROINAS,
        })

# ---------- validação ----------
erros = []
contagem = Counter(r["categoria"] for r in receitas)
esperado_cat = {"Café da manhã e brunches": 25, "Lanches e petiscos": 30,
                "Proteínas": 40, "Legumes e acompanhamentos": 30,
                "Refeições completas e jantares": 35, "Sobremesas": 20}
if len(receitas) != 180: erros.append(f"total {len(receitas)} != 180")
if dict(contagem) != esperado_cat: erros.append(f"categorias {dict(contagem)}")
if len({r['id'] for r in receitas}) != 180: erros.append("ids duplicados")
hero = [r for r in receitas if r["heroina"]]
if len(hero) != 14: erros.append(f"heroínas {len(hero)} != 14")
ESSENCIAIS = ["id", "nome", "categoria", "tags", "rendimento", "tempo_preparo_min",
              "tempo_airfryer_min", "tempo_total_min", "temperatura_c",
              "ingredientes", "preparo", "seguranca", "heroina"]
for r in receitas:
    for c in ESSENCIAIS:
        if r[c] is None or r[c] == "" or r[c] == []:
            if not (c == "heroina" and r[c] is False):
                erros.append(f"{r['id']} {r['nome']}: {c} vazio")
    if r["alergenos"] is None: erros.append(f"{r['id']}: alergenos null")
    p, a, t = r["tempo_preparo_min"], r["tempo_airfryer_min"], r["tempo_total_min"]
    plo, phi = (p, p) if isinstance(p, int) else p
    if t != [plo + a[0], phi + a[1]]: erros.append(f"{r['id']}: total não fecha")
    for ing in r["ingredientes"]:
        if not ing["item"] or not ing["secao_mercado"]:
            erros.append(f"{r['id']}: ingrediente sem item/seção {ing}")

saida = BASE / "receitas.json"
saida.write_text(json.dumps(receitas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
releitura = json.loads(saida.read_text(encoding="utf-8"))
assert len(releitura) == 180

multi_temp = [r for r in receitas if isinstance(r["temperatura_c"], list)]
espera_sem_num = [l for l in lacunas if l[1] == "tempo_espera_min"]
com_espera = [r for r in receitas if r["tempo_espera_descricao"]]
rel = ["# Base do app — relatório de validação (receitas.json)", "",
       f"- Objetos: **{len(receitas)}** · JSON válido (relido após gravar) · ids únicos: {len({r['id'] for r in receitas})}",
       "- Categorias: " + " · ".join(f"{k} {v}" for k, v in esperado_cat.items()),
       f"- Heroínas marcadas: **{len(hero)}** — " + "; ".join(r["nome"] for r in hero),
       f"- Ingredientes no total: {sum(len(r['ingredientes']) for r in receitas)} · passos de preparo: {sum(len(r['preparo']) for r in receitas)}",
       f"- Receitas com espera declarada à parte: {len(com_espera)} (tempo_espera_min); sem tempo quantificado na ficha: {len(espera_sem_num)}",
       f"- Temperaturas múltiplas (etapas): {len(multi_temp)} receitas com temperatura_c em lista + temperatura_descricao",
       f"- Quantidades não numéricas (texto da ficha, ex. 'a gosto'): {len(qtd_nao_numerica)}",
       f"- Ingredientes em secao_mercado 'outros': {sum(secao_outros.values())} ocorrências, {len(secao_outros)} itens distintos",
       f"- Erros de validação: **{len(erros)}**", ""]
if erros: rel += ["## Erros"] + [f"- {e}" for e in erros] + [""]
rel += ["## Lacunas (campo null ou sem dado na ficha)"]
rel += [f"- {n} · {c}: {d}" for n, c, d in lacunas] or ["- nenhuma"]
rel += ["", "## Itens em 'outros' (seção de mercado)"]
rel += [f"- {item} ×{n}" for item, n in secao_outros.most_common()] or ["- nenhum"]
rel += ["", "## Quantidades não numéricas (amostra)"]
rel += [f"- {n} · {i}: {q}" for n, i, q in qtd_nao_numerica[:40]]
(BASE / "relatorio-validacao.md").write_text("\n".join(rel) + "\n", encoding="utf-8")
print("\n".join(rel[:12]))
print("lacunas:", len(lacunas), "| qtd não numérica:", len(qtd_nao_numerica),
      "| outros distintos:", len(secao_outros))
sys.exit(1 if erros else 0)

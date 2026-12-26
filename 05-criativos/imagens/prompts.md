# Prompts de imagens — Meu Menu Air Fryer

Atualizado em 26/12/2026. Referência que manda: prancheta em `02-identidade/` — creme `#FBF6EC`, oliva `#5B6B3F`, oliva escuro `#42502C`, terracota `#C4552D`, tinta `#2B241A`, serifada editorial nos títulos, sans na interface, premium acessível, foto apetitosa. Nunca: depoimento inventado, economia sem conta, "testadas" sem registro, detox, autoridade chef, urgência falsa.

## Estáticos de anúncio 1080×1350 (26/12/2026, via MCP Digital Hera / GPT)

Rota: `hera_image_generate`, formato `1080x1350`, composição `copy` (respiro embaixo, sem faixa sólida), foto sem texto; headline/sub/pill compostos localmente com `compor_estaticos.py` (serifada + paleta da prancheta). Custo real: US$ 0,0407/peça, dentro da cota GPT Pro. Peça de teste gerada e conferida visualmente antes do lote; as 4 conferidas em prancha, headline sem corte.

Limite conhecido: não existe marca "meu-menu-air-fryer" no servidor MCP (disponíveis: ferias-sem-tela, growup, hera, secabc, sipan). Usada `ferias-sem-tela` (a mais próxima, quente) com prompt travando nossa paleta; o estilo âmbar/preto da marca foi neutralizado pelo prompt e conferido na imagem. Registrar a marca própria no servidor antes de produção em volume.

### 1. `estatico-1-frango-crocante.jpg` — peça de teste
Headline: "Tenho frango e 20 minutos. E agora?" · Sub: "180 receitas equilibradas no app, com tempo e temperatura." · Pill: "Meu Menu Air Fryer · R$ 29,90 no Pix"
Prompt da foto (bruta em `brutas/teste-frango-crocante.png`):
> Premium appetizing food photography for a Brazilian air fryer recipe app ad, vertical 4:5. Golden crispy paprika chicken pieces with rosemary and rustic potato wedges on a cream ceramic plate, terracotta linen napkin, olive-green accents, warm cream background #FBF6EC, soft natural window light, editorial cookbook style, generous empty cream space at the bottom third for headline text, no text, no letters, no logo, no people, no watermark. Color palette strictly cream, olive green #5B6B3F and terracotta #C4552D. Photorealistic, high-end food magazine.

### 2. `estatico-2-sair-do-basico.jpg`
Headline: "Sua air fryer faz muito mais que batata frita." · Sub: "Café da manhã, jantar e sobremesa: 180 receitas em 6 categorias."
Prompt (bruta em `brutas/sair-do-basico.png`):
> Premium appetizing overhead food photography, vertical 4:5, Brazilian home table with four different air fryer dishes in cream ceramic bowls: golden chicken wings, herb-crusted fish fillet, roasted colorful vegetables, and carrot cake slice with chocolate topping. Terracotta linen, olive-green napkins, warm cream background #FBF6EC, soft natural light, editorial cookbook style, dishes in upper two thirds, generous empty cream space at bottom third for headline, no text, no letters, no logo, no people. Palette strictly cream, olive green #5B6B3F, terracotta #C4552D. Photorealistic.

### 3. `estatico-3-semana-montada.jpg`
Headline: "A semana decidida antes do mercado." · Sub: "Monte o cardápio em poucos toques, de segunda a domingo."
Prompt (bruta em `brutas/semana-montada.png`):
> Premium appetizing food photography, vertical 4:5, seven small cream ceramic bowls in a neat row/grid each with a different colorful air fryer meal: chicken, fish, vegetables, omelette, meatballs, roasted potatoes, banana dessert. Terracotta linen runner, olive-green accents, warm cream background #FBF6EC, soft natural light, editorial cookbook style, bowls in upper two thirds, generous empty cream space at bottom third for headline, no text, no letters, no numbers, no logo, no people. Palette strictly cream, olive green #5B6B3F, terracotta #C4552D. Photorealistic.

### 4. `estatico-4-lista-pronta.jpg`
Headline: "A lista de compras se monta sozinha." · Sub: "Quantidades para 2 ou 4 pessoas, por seção do mercado."
Prompt (bruta em `brutas/lista-pronta.png`):
> Premium appetizing food photography, vertical 4:5, woven market basket with fresh ingredients for the week: tomatoes, zucchini, lemons, herbs, eggs, chicken breast wrapped in paper, on cream linen tablecloth, terracotta and olive-green accents, warm cream background #FBF6EC, soft natural window light, editorial cookbook style, basket in upper two thirds, generous empty cream space at bottom third for headline, no text, no letters, no logo, no people, no shopping list paper. Palette strictly cream, olive green #5B6B3F, terracotta #C4552D. Photorealistic.

## Kit Facebook/Instagram (26/12/2026, composição local)

Gerado por `../facebook/gerar_kit.py` (PIL, paleta da prancheta, fotos ilustrativas existentes do produto + prints reais do app). Sem prompt de IA: composição em código sobre assets aprovados.
- `perfil-1080.jpg` 1080×1080 — símbolo M serifado, "MEU MENU / AIR FRYER", legível no círculo.
- `capa-1640x924.jpg` — headline "180 receitas equilibradas. Semana montada. Lista pronta." + foto + tela do app (mobile corta laterais; página é só para veicular anúncio, Luiz dispensou ajuste em 26/12/2026).
- `post-1-circuito-app.jpg` a `post-5-frango-crocante.jpg` 1080×1350 — circuito, sair do básico, monte a semana, lista, frango crocante (10 min preparo, 14–16 min, 200 °C, 2 porções). Legendas em `../facebook/posts.md`, bio em `../facebook/bio.md`. Publicados no Facebook e no Instagram reaproveitado em 26/12/2026.

## Produto Greenn 512×512 (26/12/2026, composição local)

`../../04-checkout/produto-512.png` — foto do frango crocante + faixa oliva "Meu Menu AIR FRYER — 180 receitas equilibradas". Aplicada no produto principal e nos 4 bumps. Sem prompt de IA.

## Regras para o próximo lote

1. Uma peça de teste, conferência visual, depois lote pequeno. Custo/teto antes de gerar.
2. Foto gerada é ilustrativa: nunca fingir prato testado; heroínas finais com foto real da bancada.
3. Headline grande, zona segura (9:16: topo/base livres), IA declarada no anúncio.
4. Preço só onde couber, sempre R$ 29,90 no Pix, total honesto.

# Revisão de mesa — Café da manhã (25), Lanches (30) e Sobremesas (20)

Data: 26/12/2026. Cruzamento entre índices (`cafe-lanches.md`, `refeicoes-sobremesas.md`), fichas detalhadas e fichas-herói. Estado de todas as receitas segue **rascunho aguardando registro de teste**; nenhuma correção desta revisão inventa teste.

## Resumo de divergências por tipo

| Tipo | Quantidade | Leitura |
|---|---:|---|
| Tempo total do índice menor que preparo + air fryer da ficha (diferença > 5 min no teto da faixa) | 45 de 75 | O índice nasceu otimista: em geral registra algo próximo do tempo de cesto, não o total realista |
| Temperatura ficha × índice | 0 | Temperaturas consistentes nas 75 |
| Temperatura/tempo heroína × ficha | 2 | Omelete e coxinha têm versões diferentes |
| Rendimento heroína × ficha/índice | 1 | Dadinho: heroína 36/6 porções, ficha e índice 24/4 |
| Tag "rápida/até 20 min" que não fecha somando preparo | 9 | Corrigidas nas fichas nesta revisão |
| Risco culinário/segurança que exige ajuste ou alerta reforçado | 8 grupos | Ver seção própria |

## Divergência estrutural de tempo (a maior)

O "tempo total estimado" do índice não é total: comparando com preparo + teto da faixa de air fryer das fichas, 45 das 75 receitas estouram o índice em mais de 5 minutos. Exemplos extremos: coxinha índice 25 min × ficha 45 min de preparo + 12–16 de cesto (+ geladeira); bolinha de queijo 16 × 35 + 10–14 (+ geladeira); empada de palmito 28 × 35 + 18–22 (+ geladeira); bolo de cenoura 40 × 20 + 30–40; bolo de banana 35 × 12 + 28–38.

**Correção recomendada (pendente, decisão de base de dados):** no app e na página, tempo exibido = preparo + faixa de air fryer da ficha, com espera (geladeira, hidratação, resfriamento) declarada à parte como "prepara antes". A coluna do índice deve ser recalculada a partir das fichas ou renomeada para não prometer total que não fecha. Não corrigi o índice nesta revisão porque a fonte de verdade passa a ser a ficha; recálculo entra na montagem da base do app.

Receitas afetadas (> 5 min): café nº 3, 5, 12, 13, 14, 16, 19, 21, 22, 23, 24 (11); lanches nº 1–10, 16–26, 30 (22); sobremesas nº 2, 5, 6, 7, 8, 10, 12, 13, 16, 17, 19, 20 (12).

## Heroína × ficha

1. **Omelete de queijo e tomate** — heroína: omelete grande em forma, 160 °C, preparo 8 + cesto 10–13 min, 2 porções leves ou 1 generosa. Ficha/índice: ramequim, 180 °C, preparo 7 + cesto 8–11 min, 2 porções. São dois métodos. **Recomendação:** manter a versão ramequim da ficha como oficial (nome do índice já diz ramequim) e arquivar a heroína como variação, ou unificar nome/temperatura antes da foto. Pendente de decisão na bancada — a foto tem que ser da versão oficial.
2. **Coxinha sem fritura profunda** — heroína 190 °C, 14–18 min/leva; ficha e índice 200 °C, 12–16 min/leva. **Recomendação:** bancada decide; até lá, ficha segue o índice (200 °C) e a heroína fica marcada como divergente. Risco de 200 °C: empanado doura antes do centro aquecer em coxinha de 55 g vinda da geladeira — registrar na bancada com unidade de prova cortada.
3. **Dadinho de tapioca** — heroína 36 unidades/6 porções; ficha e índice 24/4. **Recomendação:** oficial é 24/4 (índice e ficha concordam); heroína deve ser reescalada ou marcada como rendimento de festa. Pendente.
4. **Pão de queijo de frigideira de ar** — heroína, ficha e índice consistentes em rendimento e temperatura; só o tempo total do índice (18) é otimista contra preparo 15 + descanso 10 + cesto 12–15.

## Tags corrigidas nesta revisão (aplicado nas fichas)

Tag rápida/até 20 min removida ou ajustada onde preparo + teto de cesto passa de 20 min:

- Café nº 21 esfirra aberta de queijo: "até 20 min" → "até 25 min" (total até 22).
- Lanches nº 3 pastel de queijo: removida "rápida" (15 + 8–11 por leva, várias levas).
- Lanches nº 10 chips de abobrinha: "rápida" → "iniciante" (20 de preparo + espera + 10–14/leva).
- Sobremesas nº 4 maçã assada (até 24), nº 7 churros (até 29), nº 10 cookie gigante (até 28), nº 14 cocada (até 23), nº 17 bolo de caneca (até 25), nº 19 morangos com crumble (até 25): removida "rápida/até 20 min".

Tags mantidas e conferidas: café nº 1, 2, 4, 6, 9, 10, 11, 15, 17, 18, 25; lanches nº 12, 13, 14, 15, 27, 30; sobremesas nº 1, 3, 9, 11 — todas fecham em até 20 min somando preparo e teto de cesto, em uma leva.

Observação: tag de tempo no app deve considerar levas. Receita "por leva" com 16–24 unidades em cesto de 4–5,5 L leva 2–3 levas; o tempo total real multiplica. Registrar número de levas na base.

## Riscos culinários e de segurança

1. **Pipoca (lanches nº 28)** — maior risco do lote: grão voando na resistência. Ficha já exige manual/acessório do fabricante e oferece alternativa na panela. **Ajuste recomendado:** tirar da vitrine de criativo/página e manter alerta no topo da ficha; avaliar se entra no catálogo final.
2. **Carne crua em massa (lanches nº 5 esfirra, nº 6 kibe)** — recheio cru assa dentro da massa; ficha pede unidade de prova. Manter conferência de centro sem rosado e ≥74 °C quando houver termômetro.
3. **Frango moído (lanches nº 18 isca, nº 19 nuggets)** — centro bem cozido, descarte de ovo/farinha do empanamento, não lavar frango cru. Já registrado; reforçar na bancada.
4. **Ovo com centro líquido (café nº 2 mexidos, nº 17 pochê; sobremesas nº 3 petit gâteau)** — ponto cremoso é intencional; ficha declara gema firme para grupos de risco. Petit gâteau: centro tremendo não pode virar massa crua líquida nas laterais.
5. **Mandioca e inhame (café nº 13, 14)** — sempre bem cozidos, sem centro duro; mandioca entra pré-cozida. Correto nas fichas.
6. **Castanhas com mel (lanches nº 27)** — queima rápida a 160 °C; exige mexer e vigiar. Alerta presente.
7. **Churros (sobremesas nº 7)** — massa quente de panela antes do cesto; risco de queimadura no manuseio e de estourar se a massa estiver úmida demais. Declarar descanso e secagem na ficha final.
8. **Pudim/mousse em ramequim (sobremesas nº 6, 13) e canjica (nº 18)** — alumínio bem preso, banho-maria de cesto com pouca água, canjica entra cozida (air fryer gratina). Correto; validar na bancada se a textura fecha sem forno.

## Correções aplicadas

- 9 tags de tempo corrigidas nas fichas (lista acima).
- Nenhuma temperatura alterada: ficha × índice já concordavam nas 75.

## Pendentes

1. Recalcular tempo total do índice/app a partir das fichas (preparo + cesto + levas, espera à parte).
2. Decidir versão oficial do omelete (ramequim 180 °C × forma 160 °C) antes da foto.
3. Bancada decide coxinha 190 °C × 200 °C com unidade de prova.
4. Reescalar heroína do dadinho para 24/4 ou marcar rendimento de festa.
5. Decidir permanência da pipoca no catálogo final.
6. Registrar número de levas por receita na base do app.

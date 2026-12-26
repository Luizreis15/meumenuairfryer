# Meu Menu Air Fryer — app PWA (local, NÃO publicado)

App mobile-first do produto: 180 receitas equilibradas, montar a semana
(seg–dom) e lista de compras consolidada por seção do mercado.
Identidade: creme `#FBF6EC`, oliva `#5B6B3F`, oliva escuro `#42502C`,
terracota `#C4552D`, tinta `#2B241A`.

**Estado: construído e testado localmente em 26/12/2026. Nada foi
publicado, nenhum deploy foi feito, o domínio segue vazio.**

## Como abrir (teste local)

O app lê `dados/receitas.json` por `fetch`, então precisa de um servidor
HTTP local (abrir o `index.html` direto do arquivo não carrega os dados):

```bash
cd "01-produto/app"
python3 -m http.server 8765
# abrir http://localhost:8765 no navegador (ideal: modo celular / 390px)
```

### Token de demonstração

```
<TOKEN-DEMO>
```

Digite na tela de acesso, ou entre direto pelo link de demonstração:
`http://localhost:8765/?token=<TOKEN-DEMO>`

Extras de teste: `&seed=demo` preenche uma semana de exemplo com as
receitas-herói (só se a semana estiver vazia) e `&tela=receita|semana|lista|favoritos`
abre direto na tela — foi assim que os prints em `prints/` foram gerados.

## O que funciona

- **Acesso por token** com tela própria; token fica salvo no aparelho.
- **Catálogo das 180 receitas** (`dados/receitas.json`) com busca por
  nome/categoria/tag, filtro por categoria (6), por **tempo total honesto**
  (preparo + air fryer, teto da faixa: até 20/30/45 min) e por ingrediente
  que a pessoa tem em casa (chips rápidos).
- **Receita passo a passo**: foto, tempo total/preparo/espera, temperatura
  (inclui etapas), rendimento, ingredientes com **porções 2/4 recalculando
  as quantidades numéricas**, preparo numerado, caixa de segurança/ponto
  certo e alérgenos.
- **Minha semana**: adicionar de qualquer card ou da receita escolhendo o
  dia (seg–dom), remover, porções da semana 2/4, limpar tudo.
- **Lista de compras consolidada**: soma as quantidades de todas as
  receitas da semana (escaladas pelas porções, kg→g), agrupa por seção do
  mercado (hortifruti, carnes e peixes, laticínios e ovos, padaria,
  mercearia, temperos e condimentos, outros), itens riscáveis com
  progresso e botão de copiar a lista.
- **Favoritos** com ♥ nos cards e na receita.
- **Persistência local** (`localStorage`): token, semana, favoritos,
  itens riscados e porções sobrevivem ao fechar e reabrir.
- **PWA**: `manifest.webmanifest` + `sw.js` (cache do app, dados e fotos
  para abrir offline após a primeira visita) + ícones 192/512.

## O que é ilustrativo / lacunas conhecidas

- **Fotos ilustrativas**: as 12 imagens em `img/` vieram do protótipo e
  são reaproveitadas por categoria (heroínas têm foto casada pelo nome).
  Nem toda foto mostra o prato da receita — no produto final entram as
  fotos próprias das heroínas e do catálogo. Nunca apresentar foto
  ilustrativa como prato testado.
- **Quantidades em texto** (74 ocorrências, ex. "a gosto", "10 g / 10 ml")
  não recalculam por porção e na lista aparecem como "a gosto / conferir".
- **Ingredientes com preparo no nome não se fundem** na lista
  ("alho amassado" ≠ "alho picado", "cebola picada" ≠ "cebola ralada"):
  a soma é por item+unidade exatos. Normalizar nomes na base
  (`dados/gerar_receitas.py`) encurta a lista — melhoria recomendada.
- **Token ainda é de demonstração**: a validação é local
  (`validarToken()` em `index.html`). Não é proteção real.
- Sem conta/sincronização entre aparelhos (decisão do desenho: token no
  teste, migrar para conta leve por e-mail se vender).
- Bônus (cardápio 30 dias, temperos, molhos, bebidas, limpeza) e bumps
  ainda não estão dentro do app; hoje vivem em `../bonus/` em markdown.

## O que falta para `app.meumenuairfryer.online`

1. **Hospedagem estática + HTTPS** no subdomínio (a pasta `app/` sobe
   como está; PWA e service worker exigem HTTPS).
2. **Token real no servidor**: endpoint `POST /api/validar-token`
   (estrutura já comentada em `validarToken()`), token individual gerado
   na compra via webhook do checkout, entregue por e-mail/área de
   entrega, com revogação e limite de aparelhos. Remover o token demo.
3. **Fotos próprias** das 14 heroínas (bancada) e do catálogo,
   substituindo `img/` e o rodízio por categoria.
4. **Base final**: receitas revisadas/testadas em bancada regenerando
   `dados/receitas.json`; normalizar nomes de ingredientes p/ a lista.
5. **Bônus dentro do app** (ou PDF de posse, conforme desenho) e
   página de suporte/recuperação de token.
6. **QA em aparelho real** (Android + iPhone): instalação do PWA,
   offline, circuito tempo → semana → lista ponta a ponta.
7. Só depois: checkout com bumps, pixel/CAPI com Purchase provado e
   campanha — gates da operação, nada liga sem aprovação do Luiz.

## Arquivos

```
app/
  index.html            app inteiro (telas, lógica, estilos)
  manifest.webmanifest  PWA
  sw.js                 service worker (offline)
  icon-192.png / icon-512.png
  dados/receitas.json   180 receitas (base do app e do PDF)
  dados/gerar_receitas.py, dados/relatorio-validacao.md
  img/                  12 fotos ILUSTRATIVAS por categoria
  prints/               app-acesso/catalogo/receita/semana/lista (.png + .jpg leve)
```

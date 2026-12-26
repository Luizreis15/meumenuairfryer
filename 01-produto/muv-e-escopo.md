# MUV e escopo — Meu Menu Air Fryer

## Promessa única proposta

**“Escolha pelo tempo que você tem, monte a semana e saia com a lista de compras pronta — 180 receitas de air fryer que tiram o aparelho do básico.”**

A promessa junta os três motores da original (variedade, economia, organização) sem número de economia inventado. Economia entra como consequência demonstrável (menos delivery, compra planejada), não como cifra prometida.

## MUV refinado: circuito tempo → semana → lista

O diferencial não é o catálogo; é o circuito fechado em menos de um minuto:

1. **Escolher** — filtro por tempo disponível, ingrediente que já tem em casa, refeição e porções.
2. **Montar** — arrastar/tocar para montar o cardápio da semana (modelos prontos de 7 e 30 dias como ponto de partida editável).
3. **Comprar** — lista consolidada por porções, agrupada por seção do mercado, com itens riscáveis e compartilhamento.
4. **Cozinhar** — modo passo a passo com tempo, temperatura, ponto de virar/mexer e aviso de segurança da receita.

Demonstração de 10 segundos: “tenho frango e 20 minutos” → receita → entra na terça → lista atualiza. Se esse circuito não estiver impecável no celular, não há produto — há PDF com maquiagem.

## Escopo do web app (núcleo vendável)

- Catálogo pesquisável das 180 receitas com foto, tempo total, temperatura, rendimento, ingredientes com quantidades escaláveis por porção, utensílio e segurança.
- Filtros: refeição, ingrediente principal, tempo máximo, dificuldade e tags (sem glúten, low carb, criança, marmita) apenas onde a receita realmente cumpre.
- Favoritos, planejamento semanal, modelos de cardápio editáveis e lista de compras consolidada.
- Modo de preparo passo a passo; PDF completo para baixar/imprimir.
- Acesso pelo navegador, instalável como app (PWA), sem mensalidade.

## Decisão técnica que precisa fechar antes de codar

Web app com conta cria suporte: senha, troca de aparelho, link vazado, hospedagem. Opções:

- **A. PWA estático + acesso por link/token da entrega** — barato e rápido; favoritos e semana salvos no aparelho. Risco: link compartilhado e perda de dados ao trocar de celular.
- **B. Conta leve por e-mail (link mágico)** — dados sincronizados e acesso revogável; custo de backend, e-mails e suporte de acesso.

Recomendação: começar em **A com token individual** para o teste, desenhando os dados para migrar para B se vender. Não prometer “vitalício” sem declarar o que acontece se o serviço sair do ar; o PDF é a garantia de posse do conteúdo.

## Catálogo: 180 receitas em 6 categorias

25 cafés da manhã e brunches · 30 lanches e petiscos · 40 proteínas · 30 legumes e acompanhamentos · 35 refeições completas · 20 sobremesas = 180.

Ajuste de taxonomia: categoria é prateleira; o filtro trabalha por tags cruzadas (tempo, ingrediente, ocasião), porque proteína e refeição completa se sobrepõem. Cada receita tem uma categoria principal e tags secundárias, sem duplicar contagem.

## Bônus (mesma arquitetura, conteúdo nosso)

1. Cardápio de 30 dias — modelos prontos dentro do app + PDF.
2. Temperos e marinadas.
3. Molhos caseiros.
4. Bebidas refrescantes (sem alegação detox).
5. Limpeza e cuidados com o aparelho, com segurança de utensílios.

## Order bumps propostos (estrutura fiel, conteúdo corrigido)

1. Sobremesas especiais — R$ 11,90
2. Culinária italiana — R$ 10,90
3. Low carb na air fryer — R$ 9,90
4. Fim de semana e ocasiões especiais — R$ 9,90 (substitui o bump de Natal fora de temporada; Natal volta como bump sazonal em novembro)

Regra anti-reclamação: bump não pode ser recorte do que a página já promete. Sobremesa do bump é coleção distinta das 25 da base, e a página diz isso.

## Preço hipótese

**R$ 29,90 no Pix**, pagamento único, próximo dos R$ 29,84 da original. Preço no cartão e parcelamento dependem da taxa do checkout escolhido e precisam ser exibidos com total honesto. Garantia de 7 dias.

## O que não entra

Assinatura, comunidade, nutricionista, alegação de saúde, chef inventada, foto gerada fingindo ser o prato testado e qualquer número de economia sem conta.

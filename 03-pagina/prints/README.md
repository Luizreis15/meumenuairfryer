# Prints do app na página

Arquivos referenciados por `03-pagina/index.html`: `print-1.jpg` a `print-4.jpg`
(catálogo, receita, semana, lista). print-1 também aparece no bloco Oferta completa.

Em 27/12/2026 o deploy da página subiu sem esta pasta e os 4 prints deram 404
(5 referências). Correção: redeploy produção Vercel dpl_8wYv8556vMx2q6hgo3z8AY4iihu4
incluindo prints/ (versões WebP 400px servidas nos mesmos caminhos .jpg),
img/ e depoimentos/ reaproveitados por SHA. Conferido ao vivo: 15/15 imagens 200.

Regra: deploy da página sempre inclui index.html + img/ + prints/ + depoimentos/.
Originais dos prints na pasta do produto 03-pagina/prints/.

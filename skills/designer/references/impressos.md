# Materiais impressos

Valores de **referência de mercado**. A especificação da gráfica sempre vence: peça o gabarito ou a ficha técnica dela antes de fechar o arquivo.

## Padrão quando a gráfica não informou

| Item | Padrão | Por quê |
|---|---|---|
| Sangria | 3 mm por lado | O corte varia alguns milímetros; o fundo precisa passar da linha de corte |
| Margem de segurança | 5 mm para dentro do corte (cartão: 3 a 4 mm) | Texto e logo perto do corte podem ser cortados |
| Cor | CMYK, perfil indicado pela gráfica (no Brasil é comum Coated FOGRA39 ou ISO Coated v2 para papel couché) | RGB convertido na gráfica muda cor sem controle |
| Resolução | 300 ppi efetivos no tamanho final (banner de grande formato visto de longe: 100 a 150 ppi) | Abaixo disso a foto pixeliza |
| Texto preto | 100% K, sem os outros canais | Preto em 4 cores desalinha e borra em texto pequeno |
| Preto de fundo grande | Preto rico (ex.: 60C 40M 40Y 100K), se a gráfica aceitar | 100% K em área grande fica acinzentado |
| Tinta total | Até ~300% | Excesso de tinta não seca e borra |
| Corpo mínimo de texto | ~6 pt; fio mínimo ~0,25 pt | Abaixo disso some na impressão |
| Fontes | Incorporadas no PDF ou convertidas em curvas | Fonte ausente na gráfica substitui por outra |
| Arquivo final | PDF/X-4 (ou X-1a se a gráfica pedir) com sangria; marcas de corte só se pedido | Formato padrão de pré-impressão. Gerado na etapa de editáveis (`exportacao-editavel.md`): a produção em HTML entrega só a prova em RGB |

## Formatos comuns (tamanho final, sem sangria)

| Peça | Tamanho | Observação |
|---|---|---|
| Cartão de visita | 90 x 50 mm (padrão no Brasil) | Frente e verso |
| Flyer / panfleto | A5 (148 x 210 mm) ou A6 (105 x 148 mm) | Uma mensagem só |
| Cartaz | A3 (297 x 420 mm) ou A2 (420 x 594 mm) | Leitura a distância: headline grande |
| Folder | A4 aberto com 1 ou 2 dobras | Montar o painel na ordem de leitura dobrado, não aberto |
| Banner roll-up | 80 x 200 cm ou 85 x 200 cm | Nada importante nos 15 a 20 cm de baixo (fica no suporte) |
| Lona / faixa | Medida do local | Pergunte ilhós e bainha |
| Adesivo | Medida + faca | Pedir o arquivo de faca da gráfica |
| Embalagem | Gabarito da gráfica | Nunca desenhar a planificação de cabeça |

## Acabamentos que mudam o arquivo

- **Faca especial** → camada separada com o contorno em cor especial nomeada (ex.: "Faca"), conforme a gráfica pedir.
- **Verniz localizado / hot stamping** → camada de máscara em cor especial, 100%, sem degradê.
- **Pantone** → usar a cor especial com o nome exato; não converter para CMYK se a gráfica imprimir em spot.
- **Dobra** → marcar as linhas de dobra nas guias e não colocar texto em cima delas.

## Checklist do PDF para gráfica

- [ ] Tamanho final correto + sangria aplicada em todos os lados
- [ ] Nada essencial fora da margem de segurança
- [ ] Documento em CMYK (ou spot, quando for o caso); nenhuma imagem RGB sobrando
- [ ] Imagens com 300 ppi efetivos
- [ ] Texto preto em 100% K
- [ ] Fontes incorporadas ou em curvas
- [ ] Camadas de faca/verniz separadas e nomeadas, se houver
- [ ] Ortografia e dados conferidos (telefone, endereço, QR code testado)
- [ ] Prévia PNG conferida

Ao entregar: "Arquivo preparado no padrão [X]. Confirme sangria, perfil de cor e formato com a gráfica antes de imprimir."

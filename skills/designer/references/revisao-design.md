# Revisão de design (etapa fixa)

Toda versão passa por esta revisão **antes de ser mostrada ao usuário**: as 3 direções, cada rodada de ajuste, o desdobramento do kit, as telas de motion e a versão final. Ela procura erros de diagramação, não de gosto. O objetivo é que nada chegue ao usuário com texto de botão torto, quase-alinhamento, margem errada para o canal, vazio sem intenção ou hierarquia confusa.

Duas partes, sempre as duas:
1. **Medição automática** (`scripts/revisao_design.py`): o que dá para medir na peça renderizada.
2. **Leitura visual com checklist** (seção 4): o que só o olho resolve, numa única leitura da imagem anotada.

---

## 1. Princípios (de onde vêm as regras)

| Princípio | Regra prática que a revisão cobra | Fonte |
|---|---|---|
| **Contraste** (Williams) | Elementos diferentes devem ser *muito* diferentes; diferença tímida parece erro. Níveis de tamanho a menos de ~1,2x um do outro não se leem como hierarquia | Robin Williams, *The Non-Designer's Design Book* [1][2] |
| **Repetição** | O mesmo papel (logo, CTA, título) repete posição, tamanho e estilo entre peças e páginas do kit | Williams [1][2] |
| **Alinhamento** | Nada é posto ao acaso: cada elemento se alinha a uma borda ou eixo de outro. Quase-alinhado (2–6 px de diferença) é o erro clássico, porque parece descuido | Williams [1][2]; Müller-Brockmann: o grid fixa as dimensões e os elementos se ajustam aos campos [3] |
| **Proximidade** | O que é relacionado fica junto; o espaço entre grupos é maior que o espaço dentro do grupo. Título fica mais perto do texto que introduz do que do bloco anterior | Williams [1][2]; Gestalt [6]; *Refactoring UI* [4] |
| **Grid e margens** | Margens e colunas constantes; o grid dá objetividade e consistência ao conjunto | Müller-Brockmann, *Grid Systems in Graphic Design* [3] |
| **Escala de espaçamento** | Espaços saem de uma escala (no DS) com passos de ≥ ~25%; espaçamentos quase iguais são inconsistência, não variação | *Refactoring UI* [4] |
| **Hierarquia** | Uma coisa domina; o resto é visivelmente secundário. Peso e cor contam tanto quanto tamanho; no máximo 2 pesos e 2 famílias | *Refactoring UI* [4]; Williams [1] |
| **Medida e entrelinha** | Texto corrido com 45–75 caracteres por linha (66 ideal; 40–50 em colunas); entrelinha maior em texto corrido, menor em títulos | Bringhurst, *The Elements of Typographic Style* [5] |
| **Viúvas, órfãs e "runts"** | Palavra sozinha na última linha de título ou parágrafo curto é erro de composição | [7] |
| **Centro óptico** | Texto em botão se centraliza pela tinta (altura de x / de maiúscula), não pela caixa da linha, que inclui entrelinha e descendentes | [8] |
| **Legibilidade e contraste** | Contraste mínimo WCAG AA (4,5:1; 3:1 para texto grande); corpo mínimo legível no dispositivo de destino | WCAG 2.x |

Para aprofundar (sem regras novas aqui): Ellen Lupton, *Thinking with Type*; Timothy Samara, *Making and Breaking the Grid*; Jan Tschichold, *The Form of the Book*.

---

## 2. Medição automática

```
python revisao_design.py {arquivo}.html --canal feed|story|reels|tiktok|shorts|banner|impresso|nenhum \
       [--impresso-largura-mm 148 --sangria-mm 3 --seguranca-mm 5] [--tokens design-system/tokens.json] [--saida pasta]
```

| Categoria | O que mede | Tolerância padrão | Nível |
|---|---|---|---|
| margem | Texto/botão dentro da margem mínima do canal (5% do menor lado no digital; sangria + 5 mm no impresso) e fora das zonas de interface (reels, tiktok, shorts, story) | — | falha (texto, botão); aviso (outros) |
| margem | Margens laterais do conteúdo desiguais | > 6% da largura e > 24 px | aviso |
| botão | Texto do botão fora do centro, medido pela tinta dentro da forma (horizontal) e pela faixa de x-altura (vertical) | > 3% da largura / > 7% da altura | falha |
| alinhamento | Bordas esquerda/direita e centros quase iguais | entre 1 px e max(6 px, 0,8% da largura) | aviso, um por grupo |
| espaço | Vãos verticais quase iguais | passos < 20% | aviso |
| espaço | Título mais perto do bloco de cima do que do texto que introduz | título ≥ 1,5x o texto | aviso |
| espaço | Vão fora da escala do DS (com `--tokens`) | > 8% do passo mais próximo | aviso |
| vazio | Vão vazio entre blocos | > 22% da altura e > 3x o espaçamento típico | aviso |
| vazio | Peso visual concentrado num lado | centro de massa a > 22% do centro | aviso |
| texto | Texto cortado/transbordando; texto sobre texto | — | falha |
| texto | Palavra sozinha na última linha | — | aviso |
| texto | Linha de texto corrido > ~75–80 caracteres | — | aviso |
| texto | Entrelinha: corrido fora de 1,25–1,75; título fora de 0,95–1,35 | — | aviso |
| texto | > 2 famílias; > 5 tamanhos; níveis a menos de 1,15x | — | aviso |
| texto | Corpo abaixo do legível (≈ 2,2% da largura no digital; 6 pt no impresso) | — | aviso |
| contraste | Texto sobre fundo sólido abaixo de WCAG AA | 4,5:1 / 3:1 grande | falha |
| contraste | Texto sobre imagem ou gradiente | — | "conferir no visual" |
| kit | Mesmo `data-papel` com margem diferente entre pranchetas | > 2 pontos percentuais | aviso |

Saídas: `{nome}_revisao.md`, `.json` e uma **imagem anotada por prancheta** (caixas numeradas: vermelho = falha, laranja = aviso, azul = conferir; linha azul fina = margem mínima). No Claude Code, ficam na raiz (são apoio, não apresentação).

### Para a medição funcionar bem, o HTML precisa de
- `class="prancheta"` + `data-nome` em cada peça.
- `id` com o nome da camada nos elementos (é o que aparece no relatório).
- `data-papel="logo" | "cta" | "titulo" ...` nos elementos que se repetem entre peças do kit.
- `data-fundo` em fundos que não cobrem a prancheta toda; `data-sangria` em elementos que encostam na borda de propósito.
- Botões como `<button>`, `.cta`, `.botao` ou `data-papel="botao"` (a detecção automática também pega caixas arredondadas só com texto).

### Intencional, não erro
Quebra de regra decidida (assimetria, texto sangrando, respiro grande antes do CTA, alinhamento óptico deslocado de propósito) leva `data-intencional="motivo em uma frase"` no elemento (ou na prancheta). O achado sai da contagem e vai para a lista "Intencional", com o motivo. Regras:
- Só marque intenção que você consegue explicar no racional da direção. "Ficou bonito assim" não é motivo.
- Nunca marque intenção para apagar uma **falha** de contraste, texto cortado ou área segura do canal: essas se corrigem.

---

## 3. Procedimento (em toda rodada)

1. Renderize e rode `revisao_design.py` com o canal da peça (e `--tokens` quando houver DS).
2. **Falhas: corrija todas** antes de mostrar. Rode de novo.
3. **Avisos:** corrija o que for erro; marque com `data-intencional` o que for decisão; rode de novo.
4. **Leitura visual única** da imagem anotada de cada prancheta com o checklist da seção 4 (uma leitura por rodada; use `--escala 0.5` no render se a peça for grande).
5. Ao mostrar ao usuário, uma linha: "Revisão de design: 0 falhas, 2 decisões intencionais (respiro antes do CTA; título sangrando à direita)". Não liste o relatório inteiro, a menos que ele peça.

Kit: rode no HTML com todas as pranchetas juntas, para a checagem entre peças funcionar.

---

## 4. Checklist visual (o que o script não mede)

**Alinhamento óptico**
- Formas redondas e pontiagudas (círculos, triângulos, ícones de play) ultrapassam um pouco a linha para *parecerem* alinhadas; aspas e pontuação penduradas fora da margem do bloco.
- Ícone ao lado de texto centralizado pela altura de x / maiúscula, não pela caixa.
- Título grande: kerning entre pares problemáticos (AV, To, Ty, r., "f'") e espaço entre palavras não abrindo buracos.

**Hierarquia e leitura**
- A primeira coisa lida é a mensagem principal; a ordem de leitura segue o objetivo (gancho → prova → CTA).
- Um único elemento dominante; o CTA é o elemento de ação mais óbvio.
- Bandeira do texto (contorno da margem irregular) sem dentes, escadas ou buraco no meio.

**Imagem e recorte**
- Recorte sem cortar cabeça, mãos, pés ou o produto em articulação estranha; ponto focal longe das zonas de interface.
- Texto sobre foto: contraste suficiente em toda a extensão (o script só mede fundo sólido).

**Marca**
- Área de proteção do logo respeitada; versão do logo certa para o fundo.
- Cores, fontes e estilo de ícone do design system, sem variação acidental.

**Texto final**
- Ortografia e acentuação; números, preços e datas conferidos com o que o usuário forneceu.

---

## 5. Por tipo de peça

| Peça | Como revisar |
|---|---|
| Estático, kit, impresso | Script + checklist em todas as pranchetas, com o canal certo (`--canal impresso` com as medidas da gráfica) |
| Telas de motion | Script nas telas (canal do vídeo) + checklist; cada tela de repouso é uma peça estática |
| Vídeo / motion renderizado | A autoconferência cobre área segura, legenda e OCR; aplique o checklist visual na folha de contato |
| Apresentação (.pptx) | Miniaturas em grade (skill pptx) + checklist; atenção a alinhamento repetido entre slides, margens iguais e títulos na mesma posição |
| Documento paginado | Checklist nas páginas renderizadas (viúvas, órfãs, títulos no pé da página, sumário batendo com as páginas). Para usar o script, monte cada página como uma prancheta |

Limites do script: mede caixas e tinta no estado renderizado; não entende intenção, nem julga beleza, nem lê texto sobre imagem. Os limiares são pontos de partida, não regras absolutas: se um aviso se repetir sem fazer sentido para uma marca, registre a exceção nas instruções do projeto.

---

## Referências
1. Robin Williams, *The Non-Designer's Design Book*, 4ª ed., Peachpit/Pearson — https://www.pearson.com/en-us/subject-catalog/p/non-designer-s-design-book-the/P200000000691/9780133966343
2. Garr Reynolds, "Design Fundamentals: Contrast, Repetition, Alignment, Proximity", Presentation Zen — https://presentationzen.com/blog/design-fundamentals-contrast-repetition-alignment-proximity
3. Josef Müller-Brockmann, *Grid Systems in Graphic Design* (trechos) — https://neugraphic.com/muller-brockmann/muller-brockmann-text2.html
4. Adam Wathan e Steve Schoger, *Refactoring UI* (notas) — https://rjseymour66.github.io/webdev/refactoring-ui/
5. Robert Bringhurst, *The Elements of Typographic Style*, 2.1.2 "Choose a comfortable measure" — https://webtypography.net/2.1.2
6. "The Gestalt Principle of Proximity", Built In — https://builtin.com/articles/gestalt-proximity-principle-design
7. "Rags, Widows & Orphans", Fonts.com Fontology — https://www.fonts.com/content/learning/fontology/level-2/text-typography/rags-widows-orphans
8. "Centering button text with text-box-trim (cap height)", Modern CSS — https://modern-css.com/centering-button-text-without-line-height-tweaks/

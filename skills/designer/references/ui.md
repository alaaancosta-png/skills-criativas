# UI: sites, landing pages e aplicativos

Interface é design que a pessoa **usa**, não só olha: ela toca, rola, preenche, erra e volta. Por isso, além da estética, a tela precisa funcionar em vários tamanhos, com o polegar, o mouse, o teclado e o leitor de tela. Este guia vale para landing page, site institucional, telas de app (iOS, Android, web app), protótipo navegável e para a revisão de uma interface que o usuário trouxer.

Produção: **HTML e CSS responsivos, mobile-first**, com os tokens do design system (`tokens.css`). As telas são mostradas no canvas Design (tipo Design do Artifact) ou publicadas como página (Artifact) quando forem um site de verdade. A conferência é feita com `scripts/ui_check.py` em vários tamanhos de tela, mais a revisão de design (6b) e os revisores (6c).

Os números deste guia (tamanhos de alvo, larguras, limites de desempenho) vêm das diretrizes da Apple (HIG), do Material Design, do WCAG 2.2 e do Core Web Vitals. Essas fontes mudam: quando um número decidir uma entrega, confira na documentação atual.

---

## 1. Briefing extra (só o que faltar)

| Pergunta | Por que importa |
|---|---|
| **Plataforma**: site, web app, app iOS, app Android ou os dois? | Muda padrões de navegação, tamanhos e componentes nativos |
| **Tipo**: landing de conversão, site institucional, e-commerce, app transacional, painel? | Muda a hierarquia: conversão pede um CTA dominante; app pede fluxo curto e repetível |
| **Dispositivos do público**: há dados de acesso (analytics)? Quanto é celular? | Decide o tamanho prioritário. Sem dado, trate o celular como principal |
| **Tarefa principal**: o que a pessoa precisa conseguir fazer (comprar, simular, agendar, entrar)? | É o fluxo que vai ser desenhado e testado primeiro |
| **Sistema base**: design system da marca, Material, HIG ou do zero? | Componentes e padrões herdados |
| **Destino**: só mostrar, protótipo navegável, código para um time (React, Tailwind…) ou Figma? | Decide o formato de entrega e se vale usar biblioteca de componentes (catálogo, seção 7) |
| **Acessibilidade**: alvo WCAG 2.2 AA (padrão) ou outro? Tema escuro? Idiomas? | Entra nos critérios de aceite |

Setor regulado (financeiro, seguros, saúde): sinalize o que compliance costuma pedir na interface (taxas visíveis antes do aceite, termos linkados no ponto da decisão, confirmação de operações).

---

## 2. Responsividade

### 2.1 Tamanhos de teste
Desenhe e confira, no mínimo, celular pequeno (360), celular (390), celular grande (430), tablet em pé (768), tablet deitado ou notebook pequeno (1024), notebook (1280), desktop (1440) e desktop largo (1920). O `ui_check.py` testa todos esses por padrão.

### 2.2 Como construir
- **Mobile-first**: o CSS base é o do celular; `min-width` acrescenta o que o espaço maior permite. Nada de "versão mobile" que esconde conteúdo importante.
- **Breakpoints pelo conteúdo**, não pelo aparelho: mude o layout onde ele quebra (linha longa demais, card espremido), não em larguras de marca de celular.
- **Fluido entre os pontos**: `clamp()` para tamanhos de fonte e espaçamentos, grid com `minmax()` e `auto-fit`, container queries para componentes que vivem em larguras diferentes.
- **Grid**: 4 colunas no celular, 8 no tablet, 12 no desktop; margens laterais de 16 a 24 no celular.
- **Medida de texto**: de 45 a 75 caracteres por linha (`max-width: 65ch` no corpo).
- **Imagens**: `srcset` e `sizes`, WebP ou AVIF, `width`/`height` declarados (evita a página pular), `loading="lazy"` fora da primeira tela.
- **Tela de celular de verdade**: `<meta name="viewport" content="width=device-width, initial-scale=1">`; altura com `dvh` (a barra do navegador aparece e some); áreas seguras com `env(safe-area-inset-*)` (notch, barra de gestos).
- **Toque ou mouse**: `@media (hover: hover)` só para efeitos de hover. No toque, nada importante pode depender de hover. `@media (pointer: coarse)` para alvos maiores.
- **Orientação**: confira celular deitado em telas com vídeo, mapa ou formulário longo.
- **O que muda por tamanho**: navegação (barra inferior ou menu no celular, barra superior no desktop), colunas (1 → 2 → 3), tabelas (viram cards ou rolam dentro de um contêiner com indicação visual), imagens (recorte próprio por proporção, com `<picture>`), densidade (mais respiro no toque).

---

## 3. Onde as coisas ficam: alcance, olhar e esforço

### 3.1 Celular: zona do polegar
- Boa parte do uso é com uma mão, e a pessoa troca de pegada o tempo todo (pesquisas de observação de Steven Hoober). O mapa é uma aproximação, não uma regra fixa.
- **Zona fácil**: terço inferior e centro da tela. Ponha ali a **ação principal** e a navegação frequente: barra de navegação inferior (de 3 a 5 destinos), botão principal fixo na base, botão flutuante.
- **Zona difícil**: topo, sobretudo o canto oposto à mão. Ponha ali o que é raro ou o que não pode ser tocado sem querer: configurações, excluir, sair.
- **Telas grandes**: quanto maior o aparelho, mais longe fica o topo. Busca e filtros que são muito usados descem (barra inferior ou folha que sobe da base).
- Ação destrutiva nunca fica colada na ação principal.

### 3.2 Tablet
Segurado com as duas mãos pelas laterais: os controles frequentes ficam nas **bordas laterais, na altura média**. No modo deitado, o layout ganha painel lateral (lista + detalhe).

### 3.3 Desktop: padrão de leitura
- Em página com muito texto e pouca hierarquia, o olhar desce em **F**: lê o começo das primeiras linhas e depois só a margem esquerda (pesquisas de rastreamento ocular da Nielsen Norman Group). Em página com pouco texto e muito visual, o olhar faz **Z**.
- Não é para "encaixar" o conteúdo no F, e sim para evitar que a pessoa precise dele: títulos que dizem a ideia, as primeiras palavras de cada bloco carregando o sentido, listas, destaques.
- **Lei de Fitts**: o tempo para clicar cresce com a distância e diminui com o tamanho do alvo. Ação principal grande e perto de onde o olhar e o cursor já estão; ações relacionadas juntas.

### 3.4 CTA
- **Um CTA principal por tela**, com cara de principal; os secundários com peso visual menor (contorno ou texto).
- **Rótulo com o verbo do resultado** ("Simular meu seguro", não "Enviar"), pela skill **redator**.
- **Primeira tela**: a pessoa precisa entender o que é a página e ver o caminho para a ação. Em página longa de convencimento, repita o CTA onde o argumento se completa e no fim, e considere uma barra fixa na base do celular.
- Marque o botão principal com `data-cta="primario"`: o `ui_check.py` confere a posição dele na zona do polegar.

---

## 4. Tamanhos, espaços e texto

| Item | Mínimo | Recomendado |
|---|---|---|
| **Alvo de toque ou clique** | 24 × 24 px (WCAG 2.2, critério 2.5.8, AA), ou 24 px livres em volta | 44 × 44 pt (Apple) / 48 × 48 dp (Material) em toque; 44 × 44 é o nível AAA (2.5.5) |
| **Espaço entre alvos de toque** | — | 8 px ou mais |
| **Corpo de texto** | 12 px para qualquer texto | 16 px no celular; de 16 a 18 px no desktop; entrelinha de 1,4 a 1,6 |
| **Campo de formulário no celular** | — | Fonte de 16 px (abaixo disso o iOS dá zoom ao tocar) |
| **Contraste** | Texto 4,5:1; texto grande 3:1; bordas e ícones de componentes 3:1 (WCAG 1.4.3 e 1.4.11) | — |

Ícone sem texto precisa de `aria-label` e, se não for universal, de rótulo visível. A área de toque pode ser maior que o desenho (padding).

---

## 5. Padrões que costumam decidir a experiência

### 5.1 Navegação
- Até 5 destinos principais **visíveis** (barra inferior no app, barra superior no site). Menu escondido (hambúrguer) reduz o uso do que está dentro dele: use para o secundário.
- A pessoa sempre sabe onde está (item ativo marcado, título da tela, breadcrumb no desktop) e como voltar.
- O voltar do aparelho e do navegador funciona (rota por tela, sem quebrar o histórico).

### 5.2 Formulários
- **Rótulo visível acima do campo**; placeholder não substitui rótulo.
- Uma coluna; campos agrupados por assunto; só os campos necessários.
- `type` e `inputmode` certos (`email`, `tel`, `numeric`) e `autocomplete` (`name`, `email`, `postal-code`, `cc-number`…), para o teclado certo e o preenchimento automático.
- **No Brasil**: máscara de CPF, CNPJ, CEP, telefone e data; endereço preenchido a partir do CEP; valores em R$ com vírgula decimal; datas em DD/MM/AAAA.
- Erro **junto do campo**, dizendo o que fazer ("Digite os 11 números do CPF"), validado ao sair do campo, não a cada tecla. Nunca apague o que a pessoa digitou.
- Botão de enviar que mostra que está carregando e não aceita clique duplo.

### 5.3 Estados de todo componente
Padrão, hover (só no mouse), foco visível (teclado), pressionado, desativado, carregando, erro, sucesso e, nas telas, **vazio** (primeiro uso, busca sem resultado), **carregando** (esqueleto no formato do conteúdo) e **erro** (o que houve e como tentar de novo). Desenhe todos. Interface que só tem o "caminho feliz" quebra na primeira tela vazia.

### 5.4 Feedback e movimento
- Toda ação tem resposta visível em até cerca de 100 ms (estado pressionado, carregamento).
- Microinterações de 100 a 300 ms; transições de tela de 200 a 500 ms; easing de saída (`ease-out`) para o que entra.
- Movimento explica (de onde veio, para onde foi), não enfeita. Sempre com `@media (prefers-reduced-motion: reduce)`.

### 5.5 Tema escuro (se pedido)
Tokens por tema, não inversão de cores; fundo cinza muito escuro em vez de preto puro; contraste conferido nos dois temas; imagens e logo com versão para fundo escuro.

---

## 6. Acessibilidade (alvo: WCAG 2.2 AA)

- HTML semântico (`header`, `nav`, `main`, `button` para ação, `a` para navegação, títulos em ordem); ARIA só quando não houver elemento nativo.
- Tudo funciona pelo teclado, em ordem lógica, com foco visível e nunca escondido por barra fixa.
- `alt` em toda imagem (`alt=""` nas decorativas); vídeo com legenda.
- Cor nunca é o único sinal (erro tem ícone e texto, não só vermelho).
- `lang` no `<html>`; zoom de 200% sem quebrar o layout.
- Para uma auditoria completa, use a skill **design:accessibility-review** sobre a versão aprovada.

---

## 7. Desempenho (o design decide boa parte)

Metas do Core Web Vitals: LCP (carregamento do maior elemento) até 2,5 s, INP (resposta à interação) até 200 ms, CLS (layout que pula) até 0,1. O que o design controla:
- uma imagem pesada na primeira tela, no máximo, e otimizada;
- fontes: no máximo 2 famílias e poucos pesos, com subconjunto, `font-display: swap` e pré-carregamento da principal;
- espaço reservado para imagens, anúncios e banners de cookies (sem pulo de layout);
- animações em `transform` e `opacity`, não em `top`, `width` ou sombra grande.

---

## 8. Processo na skill

1. **Briefing** (seção 1) e **fluxo principal** em lista (telas e passos), aprovado antes de desenhar.
2. **Texto da interface** (títulos, botões, erros, estados vazios) pela skill **redator**, no limite de espaço de cada componente.
3. **Três direções = três sistemas de interface**: cada uma com a tela principal (home ou landing), uma tela do fluxo principal e um formulário com estados, mostradas **no celular e no desktop**. A diferença é de conceito (navegação, hierarquia, densidade, linguagem visual), não de cor.
4. **Desdobramento** da direção escolhida: todas as telas do fluxo, todos os estados, todos os tamanhos. Componentes reaproveitados, não redesenhados por tela.
5. **Conferência** antes de mostrar qualquer versão:
   ```bash
   python scripts/ui_check.py telas_V1.html --saida revisao/ui
   ```
   Corrija todas as falhas; avisos corrigidos ou justificados com `data-intencional="motivo"`. Leia a folha `ui_folha.png` (a primeira tela de todos os tamanhos lado a lado) e as capturas anotadas dos celulares (mapa da zona do polegar). Rode também `revisao_design.py --canal nenhum` nas telas estáticas, para contraste, alinhamento e tipografia.
6. **Revisores** (Etapa 6c), com os critérios de UI abaixo, nos portões das direções e do desdobramento.
7. **Entrega**, conforme o destino:
   - **mostrar ou validar**: telas no canvas Design e protótipo navegável como página (Artifact);
   - **site de verdade**: página publicada (Artifact), um arquivo HTML autocontido;
   - **time de desenvolvimento**: HTML/CSS limpo com tokens e componentes, e especificação de handoff pela skill **design:design-handoff**; se o time usa uma biblioteca de componentes (catálogo, seção 7), monte com ela;
   - **Figma**: só a pedido, pelo conector do Figma.

### Critérios de UI para o prompt dos revisores
Acrescente ao prompt, nos portões de UI, logo depois dos critérios da frente:

```text
# Critérios de UI (além dos da sua frente)
Frente ESTRATÉGIA:
UE1. Tarefa principal: em cada tela, a próxima ação do fluxo principal é óbvia em poucos segundos. Ação escondida, ambígua ou concorrendo com outra do mesmo peso = GRAVE.
UE2. Alcance: no celular, a ação principal está na zona fácil do polegar (terço inferior) ou numa barra fixa na base; ação destrutiva longe da principal. Falha = GRAVE.
UE3. Texto da interface: botões com o verbo do resultado, erros que dizem o que fazer, estados vazios que orientam. Falha = MODERADO; em botão principal ou erro de formulário = GRAVE.
UE4. Responsivo: celular e desktop contam a mesma história com a mesma hierarquia; nada importante some no celular. Falha = GRAVE.
Frente ACABAMENTO:
UA1. Componentes: o mesmo componente tem o mesmo desenho, tamanho e comportamento em todas as telas. Divergência = GRAVE.
UA2. Estados: existem os estados de foco, erro, carregando, desativado e vazio onde a tela precisa. Estado faltando no fluxo principal = GRAVE.
UA3. Ritmo: espaçamentos da escala do sistema, alinhamentos e margens laterais consistentes em cada tamanho de tela. Falha = MODERADO.
UA4. Alvos e texto: nada abaixo dos mínimos da seção 4 que o relatório do ui_check não tenha marcado como intencional. Falha = GRAVE.
```

O dossiê dos revisores ganha a folha `ui_folha.png`, as capturas anotadas e o relatório do `ui_check.py`.

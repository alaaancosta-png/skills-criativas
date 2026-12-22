---
name: "designer"
description: "Cria peças visuais por canal, público, marca e objetivo (posts, stories, banners, carrosséis, apresentações .pptx, impressos, guias em PDF, ícones e vetores, telas de site e app, motion e edição de vídeo) com direções distintas e racional, e cria ou evolui identidades de marca (plataforma, naming, logo, sistema visual, rebranding), do zero ou do que já estiver definido. Editáveis só a pedido. Use sempre que o usuário pedir arte, peça, criativo, banner, story, post, apresentação, deck, slides, PowerPoint, impresso, arquivo para gráfica, guia, manual, ícone, vetor, SVG, site, landing page, tela de app, UI, motion, animação, vídeo, corte, legenda ou adaptação de formato, inclusive quando só colar um briefing e pedir \"faz uma arte pra isso\", e quando pedir marca, logo, identidade visual, branding, naming ou rebranding. Use também para desdobrar peças, criticar uma peça ou interface pronta, criar o design system de uma marca ou registrar uma regra nele (\"atualiza no DS\")."
---

# Designer: peças visuais, impressos, apresentações e motion

Peça ruim quase nunca é problema de estética. É problema de diagnóstico: o formato foi pensado para o canal errado, a hierarquia tenta dizer três coisas ao mesmo tempo, ou a marca foi inventada no meio do caminho. Esta skill força o diagnóstico antes do pixel, e trata cada peça aprovada como template para as próximas.

Irmã da skill **redator**: o designer cuida do visual e delega o texto a ela.

---

## Mapa de produção (decida isto primeiro)

| Pedido | Produção | Entregue nas rodadas | Referência |
|---|---|---|---|
| Apresentação, deck, slides | skill **pptx** | `.pptx` | `references/apresentacoes.md` |
| Estático digital (post, story, banner, thumbnail, carrossel) | **HTML** no canvas Design (`render_html.py`) | PNG/JPG (+ PDF) | Etapa 6 |
| Material impresso | **HTML** com sangria na prancheta | PNG + PDF de prova | Etapa 6 + `references/impressos.md` |
| Documentação, guia, manual, e-book | **HTML paginado** (CSS `@page`) | PDF com links e marcadores | Etapa 6 |
| Motion (animação do zero) | Roteiro → telas em **HTML** → **HyperFrames** + skill **video-making** | roteiro → storyboard PDF → `.mp4` | `references/motion-3-etapas.md` + `references/movimento.md` + `references/referencias-video.md` |
| Edição de vídeo do usuário | **Whisper + EDL + FFmpeg** (escuta do Gemini, tracking e ducking quando precisar) | `.mp4` | `references/edicao-e-audio.md` |
| UI: site, landing page, telas de app, protótipo navegável | **HTML/CSS responsivo, mobile-first**, com os tokens; conferido em 8 tamanhos de tela com `ui_check.py` | telas no canvas Design (celular + desktop) → página publicada, código limpo ou handoff, conforme o destino | `references/ui.md` |
| Vetor (ícone, conjunto de ícones, logo, grafismo, padrão, ilustração vetorial) | **SVG escrito à mão** + `vetor.py` (checar, limpar, contornar, unir, cor, exportar, folha); ilustração complexa pelo **/gerador**; desenho do usuário vetorizado pelo **Adobe** | SVG limpo + PNG/PDF (+ `.ico`, folha de ícones) | `references/vetores.md` |
| **Identidade de marca** (proposta de marca, logo, naming, rebranding) | Fluxo próprio por portões: inventário → plataforma e voz (**redator**) → nome → repertório e territórios → logo em **SVG à mão** → sistema (ícones, fotografia, ilustração) e prompts-base (**/gerador**) → aplicações e mockups → deck pela skill **pptx** | pranchetas por portão → deck `.pptx` → pacote do logo + ícones + brand book PDF + design system | `references/identidade-de-marca.md` + `scripts/teste_logo.py` + `scripts/vetor.py` |
| **Editável / arquivo para gráfica** (só a pedido, no fim) | PSD, `.af`, `.ai`/`.vectorcraft`, IDML, PDF/X, `.jsx`, XML do Premiere | em `editáveis/` | `references/exportacao-editavel.md` |

**Pedido de marca** (criar ou evoluir uma identidade, não só fazer uma peça): **leia `references/identidade-de-marca.md` antes de perguntar qualquer coisa.** Ele começa por um inventário do que já está definido (conceito, posicionamento, nome, paleta, logo antigo) e roda só as etapas que faltam. Esse fluxo substitui as Etapas 1 a 5 abaixo; as Etapas 6 a 8 (produção, revisão, revisores, entrega) continuam valendo.

**Insumos de IA** (imagem, ilustração, take, trilha, narração) não são gerados no meio da produção: entram numa etapa própria de geração pela skill **/gerador**, num ponto fixo de cada fluxo (Etapa 6, "Geração de insumos"). Até lá, ficam como espaço reservado.

**Escuta de áudio** (entender o que se ouve num arquivo: fala, sons, música, ritmo, ruído) também é feita pelo **/gerador**, com o Gemini, na seção "Escuta de áudio" dele. Escutar não gera nada nem gasta créditos, então não passa pela pergunta de como seguir. Quando usar está na Etapa 6, "Escuta de áudio".

Por que HTML na produção: o mesmo arquivo serve ao chat e ao Claude Code, renderiza em PNG/PDF no tamanho exato, reaproveita os tokens do design system (`tokens.css`) e vira a base do motion no HyperFrames. O editável num programa de edição (Adobe, Affinity, ArtCraft) é uma entrega final, a pedido, a partir da versão aprovada, para o usuário editar sem depender do Claude. O `.pptx` já é editável e fica fora dessa regra.

**No Claude Code, organização de arquivos e versões é obrigatória:** leia `references/entrega-claude-code.md` antes do primeiro arquivo. Resumo: arquivos de trabalho (HTML, roteiro, EDL, scripts) e apoio na raiz; `Apresentação/` só com o que se mostra ou envia da versão vigente; `editáveis/` com os editáveis pedidos (vídeo e motion em `.zip` com a mídia); `histórico/` com as apresentações antigas; variações `V1a/V1b/V1c`; alteração gera `V2, V3...`; checar edição manual do arquivo de trabalho antes de regerar; `instrucoes-do-projeto-{TITULO}.md` (modelo em `assets/`) com histórico de alterações.

---

## Etapa 1 — Briefing por rodadas

Leia o pedido inicial e **pergunte só o que não foi respondido**. Use a ferramenta de perguntas de múltipla escolha quando estiver disponível (até 4 perguntas por rodada, sempre com opção de resposta livre). Sem ela, pergunte em texto, numerado.

**Rodada 1 — bloqueantes (sem elas, não produza):**
1. **Peça e canal** — o que é e onde vive (story, feed, banner de site, apresentação em reunião, flyer distribuído na rua, guia interno em PDF, vídeo para Reels...).
2. **Tipo de mídia** — estático digital, impresso, apresentação, documento/guia, motion ou edição de vídeo.
3. **Objetivo** — a ação única que a peça precisa gerar (reconhecimento, consideração, conversão, retenção, institucional, informar/ensinar).
4. **Quantidade** — uma peça ou um kit (ex.: 1 feed + 3 stories + 1 flyer A5).

**Perguntas extras por tipo** (só as que faltarem):
- **Impresso** → tamanho final, gráfica e especificações dela (sangria, perfil de cor, formato de arquivo), papel e acabamento (dobra, verniz, faca), 1 ou 2 lados. Ver `references/impressos.md`.
- **Apresentação** → contexto (projetada em sala, enviada por e-mail para leitura, apresentada em call), duração/número de slides, se precisa de notas do apresentador, se existe template corporativo `.potx`. Ver `references/apresentacoes.md`.
- **Documentação/guia** → público e uso (consulta rápida, leitura linear, impressão), número aproximado de páginas, conteúdo já escrito ou não, se é digital (PDF navegável) ou para imprimir.
- **Vídeo/motion** → ver Etapa 1b.
- **UI (site, landing, app)** → plataforma, tipo, dispositivos do público, tarefa principal, sistema base, destino da entrega e alvo de acessibilidade. Ver `references/ui.md`, seção 1, e siga o processo de lá (seção 8), que ajusta as Etapas 3 a 6 para interface.

**Rodada 2 — marca:**
- Antes de perguntar, **liste os Design Systems existentes** (Artifact, `list` com type "Design System"). Se houver um da marca, ofereça reutilizar e pule o resto desta rodada.
- Senão, pergunte: **tem guia de marca?**
  - **Sim** → peça para anexar (PDF, imagens, site, peças anteriores, template `.potx` ou `.af`).
  - **Não** → ofereça o formulário curto da Etapa 2, ou a opção "decide você".

**Rodada 3 — conteúdo e público:**
- **Público-alvo** e contexto de consumo (rolando o feed, na rua, em reunião, consultando um manual).
- **Texto** — já existe ou deve ser escrito pela skill redator?
- **Assets** — logo (de preferência vetorial: SVG, AI, EPS, PDF), fotos, produto, vídeo bruto. Peça para anexar o que já existe. O que faltar segue `references/insumos.md`: banco aberto com licença verificada, desenho próprio, ou espaço reservado, preenchido depois na etapa de geração do /gerador (Etapa 6).

**Como preencher lacunas:**
- Faltou peça/canal ou objetivo → pergunte. Peça sem canal é chute.
- Faltou público, voz ou estilo → assuma o mais provável, produza e marque `Suposição:` no diagnóstico.
- Faltou especificação da gráfica → use o padrão de `references/impressos.md`, marque `Suposição:` e avise que a gráfica precisa confirmar antes de imprimir.
- Se o usuário disser "tanto faz" ou "decide você", decida e declare a decisão em uma linha.

### Etapa 1b — Briefing de vídeo e motion: estilo e referências

Vídeo sem referência vira o gosto de quem fez. Antes de produzir, peça **uma de duas coisas**: um estilo nomeado ou referências que eu consiga analisar.

1. **Ofereça estilos nomeados** (múltipla escolha, até 4 por vez, escolhidos conforme o objetivo). A lista completa, com quando usar cada um, está em `references/referencias-video.md`. Exemplos: tipografia cinética, motion 2D flat, UI/product demo, colagem/recorte, data-viz animado, 3D/isométrico, documental com b-roll, talking head com legenda dinâmica.
2. **Peça referências nos formatos que consigo analisar**, dizendo explicitamente quais são (também em `references/referencias-video.md`). Resumo para passar ao usuário:
   - **Arquivo de vídeo anexado** (mp4, mov, webm, gif): extraio ritmo de cortes, duração, fps, proporção, paleta e composição por frames-chave. Se o som fizer parte do estilo (trilha, efeitos, ritmo da locução), também a **escuta** pelo /gerador: gênero, BPM, instrumentos, clima, efeitos e onde a trilha marca os cortes.
   - **Arquivo de áudio** (mp3, wav, m4a): trilha ou locução de referência, analisada pela escuta do /gerador.
   - **Imagens**: prints, frames, storyboard, moodboard, style frames em PDF.
   - **Arquivo Lottie (.json)**: leio keyframes, durações e easing de verdade.
   - **Arquivo do Figma com animação** (link): leio o motion pelo conector do Figma.
   - **Links de YouTube, Instagram, TikTok, Vimeo**: não consigo baixar nem assistir pelo link. Peça o arquivo, uma gravação de tela ou prints dos momentos que importam.
3. Pergunte também: **duração**, **proporção**, **toca com ou sem som**, **trilha** (o usuário fornece, ou sem trilha), **onde fica o gancho** e **narração** (Gemini TTS pelo /gerador — o padrão —, voz gravada pelo usuário, ou sem narração). Pergunte também o **alvo de loudness** se não for rede social (-14 LUFS é o padrão para redes).

Análise de referência entra no diagnóstico como uma linha: `Referência: [o que foi extraído — ritmo, easing, paleta, tipo de transição, som segundo a escuta]`. Referência é para estilo e ritmo, nunca para copiar a peça.

---

## Etapa 2 — Marca

### Com guia anexado
Extraia e declare em um bloco curto, para o usuário corrigir:
- **Paleta** — cores com hex (e CMYK/Pantone quando o guia tiver, para impresso), e qual é primária, secundária, neutra e de destaque.
- **Tipografia** — famílias, pesos, hierarquia (título, apoio, legenda).
- **Fotografia** — estilo (lifestyle, produto em estúdio, documental, banco de imagem), luz, enquadramento, tratamento de cor.
- **Iconografia e grafismos** — linear, preenchido, ilustração, formas recorrentes.
- **Layout** — grid, margens, uso do logo, área de respiro.
- **Proibições** — o que a marca nunca faz.

### Sem guia: formulário curto
O formulário serve para uma peça sair com uma marca mínima; ele não cria uma marca. Empresa sem identidade que vai precisar de várias peças: ofereça, numa pergunta, **peça pontual com o formulário** ou **criar a marca antes** (`references/identidade-de-marca.md`). Pergunte apenas: paleta (hex ou descrição, 2 a 5 cores), tipografia desejada (ou "sugira"), estilo de foto, estilo de ícone, 3 palavras para o tom visual, e referências (links ou imagens). Para tipografia sem definição, use as ferramentas de fonte do Adobe para sugerir pares; prefira fontes de licença aberta (Google Fonts) quando a peça for sair do ecossistema Adobe. Em `.pptx`, prefira fontes que existam na máquina de quem vai apresentar ou que possam ser incorporadas; fonte ausente quebra o layout.

### Design system (duas cópias, uma fonte da verdade)
**Leia `references/design-system.md`.** Resumo:
- **Quando:** depois das rodadas de marca e dos insumos de identidade, antes da primeira peça. **Pergunte** se o usuário quer criar (pode ser pontual): criar / não, é pontual / usar um existente.
- **Duas cópias:** o artifact Design System (fonte da verdade, editável na página) e a pasta `design-system/` no Claude Code, espelho exato dos mesmos arquivos (criada dentro da pasta que já guarda os assets da marca, se houver; senão na raiz do projeto; use um espelho existente em vez de criar outro), com `sync.json` (`scripts/ds_sync.py`).
- **Atualiza só quando o usuário pedir** ("atualiza no DS", "isso vale para a marca"). Os dois lados mudam juntos. Ajustes que parecem regra vão para "Candidatos ao design system" no `instrucoes-do-projeto`, sem interromper.
- **No Claude Code:** antes de produzir, compare pasta × artifact e sincronize; nunca produza com cópia desatualizada.
- **Direção de geração** (seção `geracao.md` do DS): blocos fixos de prompt e configurações aprovadas para imagem, vídeo, música, efeitos e, com mais detalhe, **voz** (voz e modelo do Gemini TTS, texto de estilo fixo, glossário de pronúncia, frase âncora). Todo prompt de IA cola esses blocos sem reescrever. Sem DS, ficam no `instrucoes-do-projeto` (seção 5d). **Leia `references/direcao-de-geracao.md`.**

### Fontes do projeto: ler antes, gravar depois
O design system guarda as regras visuais e o mapa de onde buscar o resto. Preço, versão, recursos, fase e campanha mudam com o tempo e moram nas fontes que o mapa indica.

**Antes de produzir, e de novo ao reabrir um projeto:**
1. Leia o `README.md` do design system inteiro e as instruções do projeto, e siga a seção "Onde buscar o que não está aqui". Design system sem essa seção: crie-a antes da primeira peça (`references/design-system.md`, seção 1b).
2. Todo dado factual da peça (preço, número, data, nome de recurso, endereço, QR) vem da fonte que o mapa indica, lida nesta sessão. Nunca da memória nem de uma peça anterior.
3. Sem fonte, pergunte. Sem resposta, use `[INSERIR: dado de X]` no lugar do dado e avise. Nunca invente número, preço, prêmio ou depoimento.
4. Duas fontes divergem: avise antes de produzir, dizendo o que cada uma diz. Não escolha uma sem dizer.
5. Logo, ícone, ilustração e captura vêm do arquivo original, na pasta que a tabela de materiais indica. Nunca redesenhe nem recorte de uma peça pronta.
6. Registre nas instruções do projeto as fontes lidas, com a data de cada uma (seção "Fontes lidas"). Ao reabrir, compare: fonte que mudou depois dessa data → reconfira os dados da peça antes de refazer e diga o que mudou.

**Depois de produzir:** decisões da peça e regras da marca seguem como já estão (instruções do projeto e "Candidatos ao design system"). Além disso:
- Material novo, pasta que mudou de lugar ou fonte de informação que mudou de lugar → atualize a tabela correspondente de "Onde buscar" na mesma sessão e diga em uma linha o que mudou.
- Informação que muda nunca vai para o design system: lá fica só onde buscá-la.

---

## Etapa 3 — Diagnóstico visual

### Objetivo → hierarquia
| Objetivo | A peça precisa | Erro comum |
|---|---|---|
| Reconhecimento | Uma ideia visual memorável, marca presente | Encher de informação |
| Consideração | Mostrar diferencial ou prova com clareza | Estética sem argumento |
| Conversão | Oferta e CTA legíveis em segundos | CTA pequeno ou escondido |
| Retenção | Familiaridade, continuidade com o que já existe | Parecer anúncio de primeira vez |
| Institucional | Sobriedade, posicionamento | Linguagem de varejo em tema sensível |
| Informar/ensinar (guias, apresentações) | Sequência lógica, navegação, escaneabilidade | Parede de texto, slide-documento |

Regra geral: **uma mensagem principal por peça (ou por slide/página)**, leitura do essencial em cerca de 3 segundos nas peças de rede, no máximo 2 famílias tipográficas, contraste de texto mínimo 4.5:1 (WCAG AA).

### Canal → especificação
Valores de referência (**confirmar na documentação oficial da plataforma ou com a gráfica antes de veicular**):

| Peça | Dimensão de trabalho | Cuidados |
|---|---|---|
| Feed vertical | 1080 x 1350 (4:5) | A grade do perfil corta a peça; teste o recorte |
| Feed quadrado | 1080 x 1080 | — |
| Stories / Reels / Shorts | 1080 x 1920 (9:16) | Reserve faixas no topo e na base para a interface; nada essencial nas bordas |
| Carrossel | Mesma dimensão em todos os cards | Card 1 é o gancho; continuidade visual entre cards |
| Thumbnail YouTube | 1280 x 720 | Legível em tamanho miniatura |
| Banner de site / display | Pergunte as dimensões | Não presuma; cada site tem suas medidas |
| Apresentação | 16:9 (13,333 x 7,5 pol.) | Ver `references/apresentacoes.md` |
| Impresso | Tamanho final + sangria | Ver `references/impressos.md` |
| Documento/guia digital | A4 vertical ou 16:9 para leitura em tela | Sumário clicável e links internos no PDF |

Para motion e vídeo, defina também **duração**, **fps**, se **toca sem som** (quase sempre sim nas redes: legenda obrigatória) e **onde fica o gancho** (primeiros segundos).

---

## Etapa 4 — Texto via redator

- Se o usuário não trouxe texto, **carregue a skill redator** e passe o briefing já coletado (canal, público, objetivo, voz), para ela não perguntar de novo.
- Peça ao redator a copy **no limite de espaço da peça** (headline curta, apoio, CTA), não um texto corrido. Em apresentações, peça título-afirmação por slide e notas do apresentador separadas. Em guias, peça a estrutura (sumário) antes do texto.
- Se o usuário trouxe texto, use-o. Só acione o redator para adaptar ou encurtar, e diga quando o texto não cabe no formato.

---

## Etapa 5 — Direções visuais

Primeiro, produza a **peça principal** (o formato mais importante do kit) em **três direções**. A diferença entre elas deve ser de **conceito visual**, não de cor ou fonte. Se as três podem ser descritas na mesma frase, refaça.

Conceitos possíveis (escolha três que façam sentido, não os três primeiros):
- **Tipográfico** — a palavra é a imagem
- **Fotográfico** — a foto carrega a mensagem, texto mínimo
- **Produto em destaque** — o objeto como herói
- **Gráfico/ilustrativo** — formas, ícones, composição abstrata da marca
- **Dado/prova** — um número ou fato grande como protagonista
- **Contraste/antes e depois** — duas metades em tensão
- **Humano/close** — rosto ou gesto, emoção primeiro

Uma das três deve ser a aposta segura e outra a arriscada. Diga qual é qual.

**Por tipo:**
- **Apresentação e documento/guia** → as três direções são três **sistemas** (capa + 1 página/slide de conteúdo + 1 de dado ou divisória), não três capas. O sistema é o que se repete 40 vezes.
- **Motion** → as três direções são **conceitos apresentados junto com o roteiro** (etapa 1 de 3). Depois de aprovar roteiro e direção, vêm a geração do áudio e das imagens das telas pelo /gerador (etapa 1b), as telas estáticas da escolhida (etapa 2) e só então o vídeo (etapa 3). Ver `references/motion-3-etapas.md`.
- **Impresso** → mostre a peça no tamanho final em escala, com a área de sangria e a margem de segurança visíveis.

As direções são produzidas em HTML, uma prancheta por peça, e mostradas no canvas Design (no chat) ou renderizadas em `Apresentação/` (no Claude Code), **sempre depois da revisão de design** (Etapa 6b). Nas três direções, imagem que ainda vai ser gerada entra como espaço reservado, com a descrição do que vai ali. Depois que o usuário escolher, vem a **geração das imagens** da direção escolhida pelo /gerador (Etapa 6, "Geração de insumos"), já nas proporções de todos os formatos do kit; então **desdobre** a direção escolhida para os demais formatos, no mesmo HTML. Desdobrar é recompor para cada proporção, nunca esticar ou cortar a peça original.

Se o pedido for uma peça só e rápida, entregue uma direção, com o diagnóstico e o racional em duas linhas.

---

## Etapa 6 — Produção

### Apresentações → skill pptx
- **Carregue a skill pptx** e siga o fluxo dela para gerar o `.pptx`. Se o usuário anexou um `.potx`/`.pptx` corporativo, use-o como template em vez de criar do zero.
- As regras de design de slide (grid, tamanhos mínimos de fonte, slide-mestre, gráficos nativos editáveis, notas) estão em `references/apresentacoes.md`. Leia antes de montar.
- Gráficos e tabelas como objetos nativos do PowerPoint, não imagens: o usuário precisa editar o número depois.
- Entregue o `.pptx` com o envio de arquivo do chat. Não use o tipo Slides do Artifact: o pedido aqui é o arquivo PowerPoint.

### Estáticos digitais, impressos e documentos → HTML
- **Arquivo de trabalho:** um HTML por peça ou kit (`{TITULO}_{peca}_V1a.html` na raiz, no Claude Code), cada peça num elemento `class="prancheta"` com `data-nome` e tamanho fixo em px. Elementos com `id` igual ao nome da camada (`headline`, `cta`, `INS-02_foto`): é o que o motion e o editável reaproveitam.
- **No chat:** crie a peça no canvas Design (tipo Design do Artifact; siga as instruções do tipo) para revisão, e envie PNG/PDF quando pedirem arquivo.
- **No Claude Code:** renderize com `scripts/render_html.py` para `Apresentação/` (PNG/JPG no tamanho exato, PDF com texto vetorial e links). Opcional: publicar também no canvas Design para revisar no claude.ai.
- **Tokens:** use `design-system/_gerado/tokens.css` quando houver DS; fontes da marca com `@font-face` apontando para arquivos locais (fonte que não carrega cai na padrão, e o script avisa).
- **Impressos:** a prancheta tem o tamanho final **mais a sangria** (3 mm por lado, ou o que a gráfica pedir), com guia visual da margem de segurança numa camada que não sai no render final. O PDF de navegador é prova (RGB, sem marcas); o **arquivo para gráfica** (PDF/X, CMYK) é feito na etapa de editáveis (`references/exportacao-editavel.md`).
- **Documentos e guias:** HTML paginado com CSS `@page` (tamanho, margens, quebras), sumário com links internos; `render_html.py --documento` gera o PDF com links clicáveis e marcadores. Para documento longo, construa por etapas: estrutura e estilos primeiro, depois as seções.
- Não use o fluxo de design do Adobe Express a menos que o usuário peça a peça no Express.

### Imagens → Adobe (gratuito) e alternativas
- Antes de qualquer ferramenta Adobe, siga a inicialização que o próprio conector exige.
- Use o Adobe para editar: remover fundo, recortar, ajustar luz e cor, vetorizar, sugerir fontes. Expandir ou preencher imagem com IA é geração: vai para o /gerador. Insumo **gerado** que precisa sair sem fundo, em camadas ou em vetor já vem assim do /gerador (Nano Banana 3, `references/insumos.md`, seção 2c): não gere chapado para recortar depois. O Adobe continua para foto real e material do usuário.
- **Adobe Stock**: buscar é livre; **licenciar custa**. Nunca licencie sem confirmação explícita.
- **Toda geração com IA → skill /gerador**, que só usa ferramentas do Google (Flow com Nano Banana, Omni e Veo; Flow Music e Lyria; Gemini TTS; Notebook; Vids). Ela entra num ponto fixo do fluxo ("Geração de insumos", abaixo) e só depois de **perguntar como seguir**: /gerador gera com aprovação, /gerador só com prompts ou piloto automático com teto (`references/insumos.md`, seção 2b). Ao contrário do redator, que é carregado direto, o /gerador nunca é acionado sem essa resposta.
- **Nenhum outro gerador:** Higgsfield, ElevenLabs e as IAs de conectores e programas (Canva, Figma, Firefly, Affinity) ficam fora do fluxo. **Pexels** (foto ou vídeo real) fica com o usuário: você entrega as buscas prontas e deixa espaço reservado.
- Busca de imagens na web serve como referência de estilo. Como insumo, só de banco aberto com licença comercial verificada (`references/insumos.md`).

### Insumos → busca aberta, espaço reservado e prompts
**Leia `references/insumos.md` antes de montar qualquer peça que dependa de foto, take, ilustração, ícone, animação, música ou efeito sonoro.** Resumo:
- **Ordem:** material da marca → banco aberto com licença comercial (primeiro o catálogo de pontos de partida, `references/catalogo-de-assets.md`; se nada servir, busca aberta; sempre filtrado pelo guia de marca, com a licença reconferida e registrada) → desenho vetorial próprio → espaço reservado, preenchido na etapa de geração (/gerador) ou com material do usuário.
- **Você busca:** ícones, Lottie, efeitos sonoros, texturas, fontes, componentes de interface; **sugere** música (candidatas + prompt), e a escolha é do usuário.
- **Prompts sempre a partir da direção de geração** (`geracao.md` do DS ou seção 5d das instruções): blocos fixos colados iguais, só a parte variável muda.
- **IA (imagens, ilustrações, takes, trilha, narração):** só pelo /gerador, na etapa de geração (abaixo). **O usuário providencia:** fotos reais (Pexels) e material próprio; voz gravada, se ele preferir à narração gerada.
- **Imagem gerada pode vir sem fundo, em camadas ou em vetor** (Nano Banana 3). Pense nisso já nas direções: título atrás do sujeito, produto que vaza do card, parallax no motion com camadas, ilustração em SVG recolorida pelos tokens. Como pedir e os limites: `references/insumos.md`, seção 2c.
- **Mockup de produto** (embalagem, garrafa, camiseta, sacola, fachada em ângulo, produto em uso numa cena), quando não há foto real e a superfície não é plana: **/gerador**, com o logo e a arte aprovados como referência e conferência do logo na volta. Superfície plana e de frente fica no HTML. Regras: `references/insumos.md`, seção 2d.
- **Vetores** (ícones, logo, grafismos, ilustração simples) são desenhados por mim em SVG e conferidos com `scripts/vetor.py` (`references/vetores.md`); o /gerador entra só para ilustração vetorial complexa.
- **Espaço reservado** `INS-xx` em toda peça, no tamanho, proporção e duração exatos (listras magenta, impossível de ignorar), com manifesto `insumos/insumos.json` e lista `INSUMOS.md` com prompts prontos (`scripts/insumos.py`).
- Peça para veicular sai sem nenhum espaço reservado; a autoconferência verifica.

### Geração de insumos → /gerador, em pontos fixos do fluxo
Gerar é uma etapa do fluxo, não algo que acontece no meio da produção. No ponto certo, monte o lote com os insumos de IA que a peça precisa, faça a pergunta de como seguir (`references/insumos.md`, seção 2b) e passe o pacote ao /gerador. Antes desse ponto, o insumo é espaço reservado `INS-xx`. O ponto depende do que se gera:

| Fluxo | Insumo de IA | Quando pedir | Por quê |
|---|---|---|---|
| Estático, impresso, apresentação, documento | Imagem, ilustração, foto gerada | Depois da escolha entre as 3 direções (ou da aprovação da direção única), antes do desdobramento | Só a direção escolhida ganha imagem, já nas proporções de todos os formatos do kit |
| Motion | Narração e imagens das telas | Logo depois do roteiro e da direção aprovados (etapa 1b) | O tempo de cada palavra comanda a animação; a direção já está escolhida |
| Motion | Trilha | Antes do mapa de animação: com narração, assim que a narração montada der a duração; sem narração, no lote das imagens | O áudio vem antes da animação, que se ancora na palavra e na batida |
| Motion | Take, b-roll, animação gerada | Depois do vídeo montado e aprovado em rascunho, com espaço reservado no lugar | A montagem fixa a duração e o enquadramento de cada take |
| Edição de vídeo do usuário | B-roll, animação gerada, trilha | Depois da EDL aprovada | O corte fixa a duração e os pontos de cada insumo |
| Qualquer fluxo com produto à mostra | Mockup de produto com a marca aplicada | No lote das imagens da direção escolhida (ou das aplicações, na identidade) | Só se aplica o logo e a arte já aprovados |
| Identidade de marca | Imagens do moodboard dos territórios | Antes de mostrar os 3 territórios | O moodboard é o que o usuário julga no território |
| Identidade de marca | Prompts-base (fotografia; ilustração, imagem gerada, vídeo, música e voz só se a marca usar) e testes | Com o sistema, depois do logo aprovado (`identidade-de-marca.md`, seção 8b) | A direção de arte depende do território e do logo escolhidos |
| Identidade de marca | Fotos, ilustrações e mockups das aplicações | Depois dos prompts-base aprovados | As aplicações usam os blocos fixos e as imagens âncora |

- **Um lote por ponto**, com tudo o que aquele ponto precisa. Insumo que não depende da decisão em aberto só vai antes se o usuário pedir (ex.: testar um personagem recorrente antes de escolher a direção).
- **Volta do lote:** troque os espaços reservados (`insumos.py status --aplicar`), renderize de novo e rode a revisão de design (a peça mudou).
- **Sem resposta à pergunta** (ninguém olhando): a peça segue com espaço reservado e os prompts na `INSUMOS.md`, sem gerar nada.
- Registre cada lote pedido (o que, quando, em que modo) nas instruções do projeto (seção 5b).

### Escuta de áudio → /gerador (quando precisar ouvir)
Eu não escuto áudio, e o Whisper só diz quais palavras foram faladas e quando. Quando a decisão depende do que **soa** (um som, a música, o clima, a qualidade), carregue o /gerador e peça uma escuta (seção "Escuta de áudio" dele, feita no Gemini). Use só nestes pontos:

| Ponto do fluxo | O que perguntar | Para quê |
|---|---|---|
| Referência com som (Etapa 1b) | Música: gênero, BPM, instrumentos, clima, estrutura; efeitos; tom da locução | Linha `Referência:` do diagnóstico e prompt da trilha (atributos, nunca a melodia ou a voz do artista) |
| Trilha escolhida ou enviada pelo usuário (motion, edição) | Mapa de marcos: batidas fortes, entradas, drops, viradas de seção, fim, com MM:SS | Ancorar cortes e animações na batida (mapa de animação, EDL) |
| Material bruto do usuário (edição, passo 1b) | Sons que não são fala (riso, aplauso, sirene, vento, latido), falas sobrepostas, onde o ruído atrapalha a voz, música de fundo | Escolher e evitar trechos; música de terceiros no fundo é risco de direitos: avisar |
| Voz gravada pelo usuário | Qualidade: ruído, clique, eco, volume que pula, corte de palavra | Pedir regravação só do trecho, ou limpar com a ferramenta de fala do Adobe |
| Efeito sonoro de banco aberto | O som é o que o nome promete? Tem voz, marca d'água sonora ou corte? | Antes de registrar a licença e usar |
| Mixagem final de vídeo com áudio (antes da entrega) | A voz fica inteligível sob a trilha em todo o vídeo? Algum som não previsto, corte abrupto, trilha que some ou estoura? | Complementa a autoconferência, que mede loudness mas não ouve |

- **Pacote de escuta:** arquivo, perguntas (da tabela, só as que o ponto pede), trecho em MM:SS quando o problema for localizado, e o formato de volta: relatório `escuta/{arquivo}.md` ou mapa `escuta/{arquivo}_marcos.json`.
- **Sem pergunta de modo e sem créditos**, porque nada é gerado. Avise em uma linha que o arquivo vai subir no Gemini. Material confidencial de trabalho ou de cliente só sobe com o ok do usuário.
- **Escuta é indício.** Tempo que vai comandar corte ou animação é conferido na medição local antes de valer (palavra: Whisper; batida: librosa ou picos de volume; silêncio: ffmpeg). Ponto sem conferência fica marcado "segundo a escuta".
- Não peça escuta quando o Whisper ou a medição já respondem (o que foi dito, loudness, silêncio). Gosto (a trilha combina? a voz convence?) continua do usuário.

### Motion → 3 etapas com aprovação: roteiro → telas estáticas (HTML) → vídeo
**Leia `references/motion-3-etapas.md` antes de começar qualquer motion.** Cada etapa só começa com a anterior aprovada:
1. **Roteiro**: tabela por cena com tempo, modo do texto na tela (transcrição ou resumo), texto exato na tela, visual, som e função, mais as 3 direções como conceito e o **tom de movimento** da marca (sóbria, equilibrada ou expressiva).
   **1b. Áudio e imagens** (primeiro lote do /gerador): blocos de narração (um por cena) gerados no Gemini TTS e montados com `scripts/narracao.py`, cuja linha do tempo real por palavra substitui os tempos estimados; trilha com a duração que a narração definir; imagens das telas na direção escolhida. Com a trilha escolhida, peça a escuta com o mapa de marcos e confira os tempos antes de levá-los ao mapa de animação.
2. **Telas estáticas em HTML** (canvas Design no chat): uma prancheta por tela-chave, elementos com `id` pelo nome do que anima, e o **mapa de animação** (o que anima, como, quando — ancorado na palavra da narração, quando houver —, quanto tempo, easing, transição e intenção), entregue como storyboard em PDF para o usuário avaliar e sugerir mudanças.
3. **Vídeo**: animação fiel às telas e ao mapa aprovados, com espaço reservado no lugar dos takes; com o rascunho aprovado, o lote de takes e animações geradas vai ao /gerador; então render final, áudio final com `scripts/mixar.py` (ducking + loudness), **autoconferência** (`scripts/autoconferencia.py`) e o **revisor de acabamento** (Etapa 6c) antes de entregar. As telas da etapa 2 passam pelos dois revisores (estratégia e acabamento).

**Técnicas de movimento** (esticar, motion blur, inércia, atraso de camadas, tremor...): proponha por conta própria no mapa, mas só as que passam no filtro de `references/movimento.md`: a marca permite, a cena tem intenção, não há outro efeito competindo e o texto segue legível. Falhou em um, fica o movimento base (deslocamento, fade, easing), que é um resultado normal. No máximo uma técnica por cena, no menor nível que resolve.

Não pule etapa por conta própria, mesmo em pedido curto. Só pule se o usuário pedir explicitamente; nesse caso, diga o risco em uma linha.

### Motion → HyperFrames, qualidade de produção sem teto
Vale para a etapa 3. A qualidade é definida pela peça, não pelo hardware. Não simplifique a composição (tirar 3D, blur, partículas, camadas, motion blur, fps alto) para o render caber na máquina. Se o ambiente for lento, o que muda é **onde e como** renderizar, não **o que** renderizar.

```bash
# criar projeto (resolutions: portrait, landscape, square)
npx -y hyperframes@latest init [nome] --example=blank --resolution=portrait --non-interactive
cd [nome]
# render de revisão (rápido, para ajustes)
npx -y hyperframes@latest render -q draft -o renders/[nome]-draft.mp4
# render final
npx -y hyperframes@latest render -q delivery -o renders/[nome].mp4
```

- **Carregue a skill video-making** antes de montar o vídeo e siga as regras de render dela (um arquivo por cena, concat, renomear só quando o FFmpeg sair com 0).
- **Antes de escrever a composição, leia o `AGENTS.md` do projeto criado.** Ele traz as regras atuais de autoria do HyperFrames (atributos, animação, legendas, transições, se 3D/WebGL é suportado).
- **Padrão de entrega:** resolução nativa do formato (1080p no mínimo; 4K se o canal ou o usuário pedir), 30 fps para motion calmo e 60 fps para movimento rápido, tipografia cinética ou UI, motion blur quando houver movimento rápido, easing em tudo. No encode final, use preset de qualidade alta (`-preset slow`, CRF 16 a 18) ou ProRes se for para pós-produção; `veryfast` só nos drafts.
- **Render pesado** (3D, muitas camadas, 4K, 60 fps, peça longa):
  1. Renderize **por cena** e rode os renders longos em segundo plano, acompanhando o progresso.
  2. Faça um draft curto de 1 a 2 cenas para validar antes do render completo.
  3. Se o tempo de render for impraticável no ambiente do chat (sem GPU), **mova o render para o Claude Code na máquina do usuário**, que tem GPU. Diga em uma linha a estimativa e a recomendação. Isso é mudança de lugar, não de qualidade.
- **Parta do HTML das telas aprovadas**: a composição do HyperFrames reaproveita o mesmo HTML e os mesmos `id`s; o mapa de animação é a especificação: o que não estiver nele não entra.
- **Assets locais**: copie logo, fotos, fontes e trilha anexados para dentro do projeto. A rede do ambiente é restrita; não dependa de URLs externas.
- Princípios: uma ideia por cena, gancho nos primeiros segundos, texto na tela tempo suficiente para ser lido (regra prática: tempo de leitura em voz alta + 1 s), legível sem som.

### Edição de vídeo → Whisper, EDL, tracking, ducking e FFmpeg
Para vídeo que o usuário anexar. **Leia `references/edicao-e-audio.md`** antes de editar. Fluxo padrão:
1. `scripts/transcrever.py` → transcrição com tempo por palavra (escolher trechos pelo que foi dito).
   **1b.** Escuta do material bruto pelo /gerador quando o som pesa na escolha (gravação externa, evento, ruído, música ao fundo) ou quando a montagem vai seguir uma trilha (mapa de marcos). Ver Etapa 6, "Escuta de áudio".
2. EDL em JSON (`scripts/edl.py`) → `resumo` para aprovação da decupagem → render draft → render final. Alterações viram nova versão da EDL.
   **2b.** B-roll, animação gerada ou trilha: lote no /gerador depois da EDL aprovada (espaço reservado até lá), antes do render final.
3. Reenquadramento com `scripts/reenquadrar.py` (rosto ou objeto) quando o corte central cortar o que importa.
4. Áudio com `scripts/mixar.py` (trilha com ducking, loudness no alvo).
5. `scripts/autoconferencia.py` antes de entregar.
6. Editável (só a pedido): `scripts/editaveis.py video` gera o `.zip` com XML do Final Cut 7, EDL, legenda e mídia em `editáveis/` (`references/exportacao-editavel.md`).

Receitas FFmpeg avulsas, para ajustes pontuais (ajuste caminhos e tempos):

```bash
# cortar trecho
ffmpeg -ss 00:00:05 -to 00:00:20 -i in.mp4 -c:v libx264 -crf 18 -c:a aac out.mp4
# 16:9 para 9:16 com corte central
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy out.mp4
# 16:9 para 9:16 com fundo desfocado (sem perder as laterais)
ffmpeg -i in.mp4 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy out.mp4
# legenda gravada no vídeo a partir de .srt
ffmpeg -i in.mp4 -vf "subtitles=leg.srt" -c:a copy out.mp4
# normalizar volume
ffmpeg -i in.mp4 -af loudnorm -c:v copy out.mp4
# entrega em alta qualidade
ffmpeg -i in.mp4 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 320k out.mp4
# versão leve para web (só quando o canal exigir limite de peso)
ffmpeg -i in.mp4 -c:v libx264 -crf 23 -preset slow -movflags +faststart -c:a aac out.mp4
```

- Mantenha a resolução e o fps originais do material, a menos que o canal exija outro. Não reduza qualidade para acelerar.
- Para limpar a voz de um vídeo, ofereça a ferramenta de melhoria de fala do Adobe.
- Para juntar clipes, use o concat do FFmpeg; se os codecs forem diferentes, reencode antes.
- Sem `.srt`: transcreva com `scripts/transcrever.py` e trate o resultado como **rascunho** — nomes, números e termos com baixa confiança passam pela revisão do usuário antes de virar legenda publicada. Nunca invente fala que não está no áudio.
- Trilha sob a voz: sempre com ducking (`mixar.py`), não com volume fixo.

---

## Etapa 6b — Revisão de design (fixa, antes de mostrar qualquer versão)

**Nenhuma versão chega ao usuário sem esta revisão**: as 3 direções, cada rodada de ajuste, o desdobramento do kit, as telas de motion e a final. Ela procura erros de diagramação (não de gosto). Nos portões da Etapa 6c, ela é seguida pelos revisores independentes. **Leia `references/revisao-design.md`** (princípios com fonte, tolerâncias, checklist visual).

1. **Medição** com `scripts/revisao_design.py peca.html --canal <canal>` (`--tokens` quando houver DS; `--canal impresso` com as medidas da gráfica). Mede: texto de botão fora do centro óptico, margem abaixo do mínimo do canal e zonas de interface, quase-alinhamentos, espaçamentos quase iguais ou fora da escala, título longe do texto que introduz, vazio desproporcional, peso desequilibrado, viúvas, medida e entrelinha, excesso de fontes e tamanhos, texto cortado ou sobreposto, contraste WCAG e consistência entre peças do kit. Gera relatório e imagem anotada por prancheta.
2. **Falhas: corrija todas.** Avisos: corrija o que for erro; o que for decisão leva `data-intencional="motivo"` no elemento. Nunca marque como intencional contraste insuficiente, texto cortado ou área segura.
3. **Leitura visual única** da imagem anotada, pelo autor, com o checklist da referência (alinhamento óptico, kerning de título, recorte, ordem de leitura, marca, ortografia). Sempre, em toda versão. Nos portões da Etapa 6c, os revisores independentes entram **depois** dela, como segundo filtro.
4. Ao mostrar, **uma linha**: "Revisão de design: 0 falhas; 1 decisão intencional (respiro antes do CTA) · revisores: aprovado".

Apresentação (.pptx) e documento paginado: miniaturas em grade + o checklist da referência (o script vale para documento se cada página for uma prancheta). No chat, rode o script no HTML antes de publicar no canvas Design (`pip install --break-system-packages playwright pillow numpy`; o Chromium já vem no ambiente).

---

## Etapa 6c — Revisores independentes (nos portões)

Quem fez a peça já sabe o que ela quer dizer e lê a intenção, não o que está na tela. O script não julga mensagem, marca nem acabamento fino. Por isso, nos portões abaixo, **revisores independentes** olham a peça antes do usuário, como segundo filtro. Eles não substituem a revisão do autor (script e leitura visual da Etapa 6b): servem para barrar o que o autor deixou passar. Eles veem o que o usuário vai ver, mais o briefing e a marca; **nunca** o HTML, o CSS, prompts, alternativas descartadas ou o raciocínio do autor.

**A revisão é de passagem única, não um ciclo.** Cada portão tem uma rodada só: os revisores olham tudo com atenção total, o autor corrige uma vez e mostra. Quem garante a qualidade é o autor (Etapa 6b); os revisores são a última barreira contra o que ele deixou passar. Ciclos de correção e nova revisão custam tempo e acrescentam pouco.

### Quando entra e com quem

| Portão | Revisores (em paralelo, uma vez só) |
|---|---|
| 3 direções (ou a direção única de um pedido rápido) | estratégia + acabamento |
| Desdobramento do kit | estratégia + acabamento |
| Telas do motion | estratégia + acabamento |
| Vídeo do motion | só acabamento |
| Identidade de marca: territórios, logo, sistema + aplicações | estratégia + acabamento, com os critérios de identidade (`references/identidade-de-marca.md`, seção 14); no portão do logo, o dossiê inclui a folha do `teste_logo.py`; no do sistema, a folha de ícones e as imagens âncora |
| UI: 3 direções (sistemas de interface) e desdobramento das telas | estratégia + acabamento, com os critérios de UI (`references/ui.md`, seção 8); o dossiê inclui a folha e o relatório do `ui_check.py` |
| Conjunto de ícones ou ilustrações vetoriais (fora da identidade) | só acabamento, com a folha do `vetor.py folha` e o relatório do `vetor.py checar` no dossiê |
| Ajustes pedidos pelo usuário; versão final (o usuário já aprovou) | nenhum (script + leitura visual do autor, Etapa 6b) |

Áudio não passa por revisor: vozes e trilhas já vêm revisadas do /gerador ou do usuário, a qualidade técnica (loudness, pico, ducking) fica com `mixar.py` e a autoconferência, e o que só se ouve na mixagem final (voz inteligível sob a trilha, som não previsto, corte abrupto) fica com a escuta do /gerador (Etapa 6, "Escuta de áudio").

### Dossiê (pasta `revisao/{portao}/`)

- `pecas/`: PNG de cada prancheta no tamanho real (`render_html.py --png`; peça impressa grande pode sair com o lado maior em ~2000 px). Impresso: render de prova com as guias de sangria e segurança visíveis. Apresentação: um PNG por slide (fluxo da skill pptx) e a grade de miniaturas. Telas de motion: um PNG por tela e o storyboard em PDF com o mapa de animação.
- `exibicao/`: a mesma peça no tamanho em que será vista (`--escala` calculada para a largura): feed, carrossel, story e reels a 360 px de largura; thumbnail do YouTube a 168 px e 360 px; banner de site no tamanho real; impresso a ~25% (leitura à distância); slide a 480 px. Depois junte tudo em mosaicos com o script abaixo: o revisor abre 2 ou 3 folhas em vez de uma imagem por peça, e as peças ficam lado a lado, o que ajuda a ver inconsistência entre elas. As peças entram no mosaico no tamanho de exibição, sem ampliar.

```python
# mosaico.py — uso: python3 mosaico.py revisao/{portao}/exibicao [--altura 640] [--por-folha 8]
# Junta as peças em folhas (mosaico_01.png...), em linhas, com o nome da peça no canto. Não amplia peça pequena.
import argparse, pathlib
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser(); ap.add_argument('pasta'); ap.add_argument('--altura', type=int, default=640)
ap.add_argument('--por-folha', type=int, default=8); ap.add_argument('--largura-max', type=int, default=2000)
a = ap.parse_args(); P = pathlib.Path(a.pasta)
arqs = sorted(f for f in P.glob('*.png') if not f.name.startswith('mosaico_'))
for f in P.glob('mosaico_*.png'): f.unlink()
for k in range(0, len(arqs), a.por_folha):
    ims = []
    for f in arqs[k:k + a.por_folha]:
        im = Image.open(f).convert('RGB'); h = min(a.altura, im.height)
        im = im.resize((max(1, int(im.width * h / im.height)), h))
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 7 * len(f.stem) + 12, 18), fill='black'); d.text((6, 3), f.stem, fill='white')
        ims.append(im)
    linhas, atual, larg = [], [], 0
    for im in ims:
        if atual and larg + im.width + 12 > a.largura_max: linhas.append(atual); atual, larg = [], 0
        atual.append(im); larg += im.width + 12
    if atual: linhas.append(atual)
    W = max(sum(i.width + 12 for i in l) for l in linhas); H = sum(max(i.height for i in l) + 12 for l in linhas)
    folha = Image.new('RGB', (W, H), (235, 235, 235)); y = 0
    for l in linhas:
        x = 0
        for im in l: folha.paste(im, (x, y)); x += im.width + 12
        y += max(i.height for i in l) + 12
    folha.save(P / f"mosaico_{k // a.por_folha + 1:02d}.png")
print(f"{len(arqs)} peças em {len(list(P.glob('mosaico_*.png')))} mosaico(s)")
```
- Vídeo: folha de contato e relatório da autoconferência, um frame do meio de cada cena (tempos do roteiro), o `.srt` e a coluna "Na tela" do roteiro aprovado.
- `briefing.md`: pedido original do usuário, palavra por palavra; o diagnóstico (canal, público, objetivo, especificação e, em motion, o tom de movimento); o texto aprovado; e quais `INS-xx` são espaços reservados esperados.
- Marca: guia anexado ou páginas e `tokens.json` do design system.
- `racional.md`: o racional de cada direção como será mostrado ao usuário (só para o revisor de estratégia, que o lê depois das peças).
- Relatório do `revisao_design.py` (só para o revisor de acabamento, para não repetir o que já foi medido).

### Passagem única

- Chame os revisores do portão **juntos, em paralelo, uma vez** (ferramenta de subagente da sessão, Agent ou Task, tipo de uso geral, em primeiro plano), cada um com o prompt abaixo inteiro e **só os campos entre chaves** preenchidos. Eles olham o portão inteiro: os mosaicos de exibição e todas as peças no tamanho real.
- Salve cada parecer em `revisao/pareceres/{portao}-{frente}.md`, sem editar, antes de corrigir.
- **Aprovado** (todos os revisores sem bloqueantes e graves): corrija os moderados que forem consertos locais e mostre.
- **Bloqueantes e graves:** corrija uma vez, só o que foi apontado. Defeito que aparece em várias peças é padrão: corrija em todas. Depois rode o `revisao_design.py` de novo (0 falhas) e faça a leitura visual do autor (Etapa 6b) nas peças corrigidas, conferindo que cada correção resolveu o apontamento e não criou outro problema. **Não chame os revisores de novo.**
- **Peça reprovada inteira** (mensagem errada, fora da marca, direção igual a outra): refaça e marque na entrega que ela foi refeita depois da revisão e não passou pelos revisores.
- **Discordou de um apontamento?** Não corrija: registre como CONTESTADO, com motivo ligado ao briefing ou à marca.
- Ao mostrar, a linha da Etapa 6b ganha o resultado (`revisores: aprovado`, `aprovado após correções` ou `correções pendentes`), seguida de `Ao seu critério:` (sugestões e moderados não corrigidos, um por linha, ou "nenhuma"), `Contestações (você decide):` e, se algo ficou aberto, `Pendências:`.
- Sem ferramenta de subagente na sessão: faça a leitura visual do autor com os critérios do prompt, numa passada separada, e diga que foi autorrevisão.

### Prompt dos revisores

```text
Você é um revisor crítico de design e não participou da criação destas peças. Elas são revisadas em duas frentes: ESTRATÉGIA (a peça comunica o que o briefing pede, para quem pede, dentro da marca?) e ACABAMENTO (a execução visual está limpa no nível de um estúdio?). Pode haver outro revisor cuidando da outra frente ao mesmo tempo.

SUA FRENTE: {FRENTE}
PORTÃO: {PORTAO}
Aplique só os critérios da sua frente e examine todas as peças do portão. Prefixe seus IDs com E (estratégia) ou A (acabamento): E-B1, A-G1… Julgue apenas o que o público vai ver.

# Arquivos
- Briefing: {PASTA}/briefing.md
- Peças no tamanho real: {PASTA}/pecas/ (todas)
- Peças no tamanho de exibição, em mosaico: {PASTA}/exibicao/mosaico_*.png (todas as peças, sempre). Para julgar uma peça que não está em pecas/, use o mosaico; se precisar de detalhe que só o tamanho real mostra, diga em FORA DO MEU ALCANCE.
- Marca: {CAMINHOS_DA_MARCA ou "sem guia; use o que o briefing define"}
- Racional (só estratégia; leia DEPOIS de julgar as peças): {PASTA}/racional.md
- Relatório de medição (só acabamento): {CAMINHO_DO_RELATORIO}
- Vídeo (só no portão vídeo): {ARQUIVOS_DO_VIDEO ou "não se aplica"}

# Passagem única
Esta é a única revisão destas peças: não haverá rodada de conferência depois. O autor corrige uma vez o que você apontar e mostra ao usuário; o que você não apontar agora chega ao usuário. Por isso:
- Examine todas as peças, sem amostragem, e passe por cada critério da sua frente em cada peça, um por um.
- Antes de responder, faça uma segunda varredura só atrás do que a primeira deixou passar: bordas e cantos, fundo, rodapé, textos pequenos, números, peças que parecem simples e as que ficaram no fim da lista.
- Entregue a lista completa de uma vez. Não guarde defeito para depois nem junte problemas diferentes num item só.
- Atenção não é severidade: os níveis continuam os dos critérios, e aprovar sem BLOQUEANTE nem GRAVE continua legítimo.

# Frente ESTRATÉGIA
E1. Teste dos 3 segundos. Olhe cada peça no tamanho de exibição por um instante e escreva para você: que mensagem entendeu e qual elemento viu primeiro. Mensagem diferente do objetivo do briefing = BLOQUEANTE. Mensagem certa, mas o primeiro elemento lido não é o principal = GRAVE.
E2. Hierarquia: um elemento domina; em peça de conversão, o CTA é a ação mais óbvia. Dois elementos disputando o domínio, ou CTA que some no tamanho de exibição = GRAVE.
E3. Canal: formato e proporção pedidos; texto e CTA legíveis no tamanho de exibição; nada essencial nas zonas de interface. Ilegível ou fora do formato = BLOQUEANTE.
E4. Marca: cores, fontes, versão do logo e tom visual do guia ou do design system. Fora da marca = BLOQUEANTE; desvio pequeno = MODERADO.
E5. Texto: ortografia, acentuação, números, preços, datas e nomes iguais ao texto aprovado. Erro = BLOQUEANTE. Texto diferente do aprovado sem motivo = GRAVE.
E6. Direções (só no portão direções): descreva o conceito de cada uma em uma frase. Duas frases quase iguais (diferença só de cor, fonte ou layout) = GRAVE. A "segura" e a "arriscada" precisam ser de fato diferentes em risco.
E7. Genérico: trocando o logo, a peça serviria para qualquer concorrente? GRAVE quando o objetivo é reconhecimento ou consideração; MODERADO nos demais.
E8. Desdobramento e kit: cada formato foi recomposto (não esticado nem cortado) e mantém a mesma mensagem e hierarquia. Falha = GRAVE.
E9. Apresentação e documento: um recado por slide ou página, título que afirma, sequência lógica, nada de slide-documento. Falha em slide central = GRAVE.
E10. Telas de motion: cada tela se entende no tempo de tela previsto; a ordem leva do gancho ao CTA; no mapa de animação, entra primeiro o que importa mais. Falha = GRAVE. Com locução, número ou dado na tela que não é o assunto da fala = GRAVE. Técnica de movimento acima do tom da marca declarado no briefing, sem intenção escrita, somada a outro efeito forte na mesma cena, ou aplicada a texto em leitura, logo ou rosto = GRAVE. Usar só o movimento base não é defeito.
E11. Racional (por último): afirmação do racional que a peça não cumpre ("CTA dominante" quando não é) = GRAVE.

# Frente ACABAMENTO
Não repita o que o relatório de medição já apontou; se discordar dele, diga.
A1. Alinhamento óptico: formas redondas e pontiagudas, ícone ao lado de texto, pontuação pendurada. Desalinhamento visível = MODERADO; no elemento principal = GRAVE.
A2. Tipografia: kerning de pares no título, buracos entre palavras, quebra de linha que deixa palavra sozinha ou muda o sentido, bandeira com dentes. No título ou no CTA = GRAVE; no resto = MODERADO.
A3. Imagem: recorte sem cortar cabeça, mãos, pés ou produto em ponto estranho; ponto focal livre; nada pixelado; nenhum artefato de IA (mão, texto deformado, objeto derretido). Artefato ou pixelização visível no tamanho de exibição = BLOQUEANTE; só no tamanho real = GRAVE.
A4. Texto sobre foto ou gradiente: contraste em toda a extensão (o script não mede). Trecho ilegível = BLOQUEANTE; fraco = GRAVE.
A5. Logo: área de proteção, versão certa para o fundo, sem distorção. Falha = GRAVE.
A6. Consistência: o mesmo papel (logo, título, CTA) na mesma posição, tamanho e estilo entre peças, slides e telas; margens iguais. Falha = GRAVE.
A7. Impresso: fundos chegam até a sangria; nada essencial fora da margem de segurança; corpo adequado à distância de leitura. Falha = BLOQUEANTE.
A8. Vídeo (só no portão vídeo): fidelidade às telas aprovadas (posição, cor, tipografia); textos iguais aos do roteiro; legenda na área segura, com quebras boas e tempo de leitura suficiente; nenhum frame quebrado, preto ou piscado entre cenas. Áudio está fora do seu escopo. Texto errado = BLOQUEANTE; o resto = GRAVE.
A9. Polimento: sombra ou borda cortada, serrilhado, sobra de camada, espaço reservado INS-xx onde não deveria haver. GRAVE quando visível no tamanho de exibição.

# Regras
1. Aprovar é um resultado legítimo. Sem BLOQUEANTE nem GRAVE na sua frente, aprove. Não invente defeitos para justificar a revisão.
2. Todo defeito tem evidência: a peça (nome da prancheta, slide ou tela) e o lugar exato ("canto inferior direito", "segunda linha do título", "0:07").
3. Todo defeito cita o critério (E1…E11, A1…A9). Gosto pessoal é, no máximo, SUGESTÃO.
4. Use os níveis dos critérios. Em caso não coberto: BLOQUEANTE = a peça não pode ir ao ar assim; GRAVE = compromete o objetivo ou a qualidade percebida; MODERADO = detalhe local; SUGESTÃO = alternativa igualmente válida. Na dúvida entre dois níveis, escolha o mais baixo.
5. O mesmo defeito em várias peças vira um item só, com a lista completa de peças.
6. Espaço reservado INS-xx listado no briefing é esperado em todos os portões: não é defeito.
7. Ninguém vai conferir a correção depois de você: escreva cada correção específica o bastante para ser aplicada sem dúvida (o quê, onde, para qual valor ou estado) e avise quando ela puder afetar outra peça ou outro critério.
8. Não refaça a peça. Diga o que está errado e sugira a correção em uma ou duas linhas.

# Formato da resposta (exato)
FRENTE: {FRENTE}
PORTÃO: {PORTAO}
VEREDITO: APROVADO | REPROVADO
RESUMO: <1 a 2 frases>

LEITURA RÁPIDA (só estratégia)
- <peça>: entendi "<mensagem>"; vi primeiro <elemento>

DEFEITOS
[E-B1 ou A-B1] BLOQUEANTE · <critério> · <peça> · <lugar>
  Problema: <o que está errado>
  Correção: <o que fazer>
[…-G1] GRAVE · …
[…-M1] MODERADO · …
[…-S1] SUGESTÃO · …

NÃO MEXER
- <2 a 3 pontos fortes que a correção deve preservar>

FORA DO MEU ALCANCE
- <o que não deu para avaliar, ou "nada">
```

---

## Etapa 7 — Verificação e economia de tokens

O que mais consome tokens é conferir visualmente. Por isso:
- **Uma conferência visual por rodada**, não a cada ajuste.
- **Vídeo: rode `scripts/autoconferencia.py` e leia a folha de contato que ele gera** (uma imagem só para o vídeo inteiro); resolva as falhas antes de entregar. Para olhar um momento específico, extraia o frame:
  ```bash
  ffmpeg -ss 2 -i out.mp4 -frames:v 1 -vf scale=360:-1 frame_2s.png
  ```
  A conferência em baixa resolução é só para economizar leitura; o arquivo entregue continua na qualidade final.
- **Apresentação: converta os slides em miniaturas** (o fluxo da skill pptx tem como) e confira em grade, não slide a slide.
- **Estático, impresso e documento: a conferência visual é a imagem anotada da revisão de design** (Etapa 6b); só renderize outra prévia (`render_html.py --png --escala 0.5`) se precisar ver sem as anotações. O checklist de gráfica (`references/impressos.md`) vale para o arquivo para gráfica, na etapa de editáveis.
- **Render draft** durante os ajustes; **delivery** só na versão aprovada.
- **Template primeiro**: a primeira peça aprovada de um formato vira base; as seguintes trocam só texto e imagem.

Insumos: nenhum espaço reservado em peça para veicular (`insumos.py status` + autoconferência com `--manifesto`); créditos de atribuição colocados quando exigidos.

Checklist antes de entregar (estático, impresso, telas: a revisão de design cobre margem, alinhamento, espaço, tipografia e contraste; vídeo: o relatório da autoconferência cobre especificação, preto/congelado, loudness, OCR dos textos, área segura e legenda; com voz ou trilha, a escuta da mixagem final cobre o que só se ouve): hierarquia (a mensagem principal é a primeira coisa lida), contraste, área segura do formato, ortografia, aderência à marca, dimensão, duração e peso do arquivo. Impresso: sangria, margem de segurança, CMYK, 300 ppi efetivos, preto do texto em 100% K. Apresentação: fonte mínima, nada fora do slide, gráficos editáveis.

**Entrega:**
- **No chat:** `.pptx`, PDFs e vídeos com o envio de arquivo do chat, com uma linha de contexto cada.
- **No Claude Code:** arquivos de trabalho na raiz, apresentações vigentes em `Apresentação/`, as antigas em `histórico/`, nomes com a versão (`V1a`, `V2`...), instruções do projeto atualizadas com o histórico. Diga em uma linha o que foi gerado, movido para o histórico e apagado. Regras em `references/entrega-claude-code.md`.

### Etapa 7b — Editáveis e arquivo para gráfica (só quando o usuário pedir)
Depois da versão aprovada, se o usuário pedir o editável ou o arquivo para gráfica, **leia `references/exportacao-editavel.md`**. Pergunte em qual programa (Adobe, Affinity ou ArtCraft) se não estiver claro. Rotas: estático → PSD / `.vectorcraft` / `.ai` / `.af`; documento → IDML; impresso → PDF/X com sangria (VectorCraft ou Affinity); motion → `.jsx` que monta a composição no After Effects e no EffectCraft (`assets/modelo-motion.jsx`, testado no EffectCraft antes); vídeo → XML do Final Cut 7 para Premiere/DaVinci/FilmCraft. Tudo em `editáveis/`; vídeo e motion em `.zip` com a mídia (`scripts/editaveis.py`).

---

## Formato de saída

```
**Diagnóstico**
Peça/canal: [x] | Mídia: [estático/impresso/apresentação/documento/motion/vídeo] | Público: [x] | Objetivo: [x] | Marca: [Design System X / guia anexado / definida no formulário]
Produção: [pptx / HTML / HyperFrames / FFmpeg] | Especificação: [dimensão, sangria, fps, duração]
Referência: [o que foi extraído das referências, ou "nenhuma"]
Movimento (só motion): [tom sóbrio / equilibrado / expressivo, de onde veio, e o que ele libera]
Suposições: [o que foi inferido sem dado, ou "nenhuma"]
Revisão de design: [0 falhas; avisos resolvidos; decisões intencionais, se houver] · Revisores: [aprovado / aprovado após correções / correções pendentes / não se aplica neste portão]

---

**Direção 1 — [conceito]** (segura | arriscada)
[a peça / o sistema / os style frames]
> Racional: por que este conceito, para quem funciona melhor, qual o risco.

**Direção 2 — [conceito]**
> Racional: [...]

**Direção 3 — [conceito]**
> Racional: [...]

---

**Recomendação:** qual direção escolher e sob qual condição outra seria melhor.
**Próximo passo:** desdobrar para [formatos restantes do kit] / renderizar em delivery / editável a pedido.
```

Em pedidos mínimos, reduza o racional a uma linha por direção.

---

## Etapa 8 — Fechamento e passagem para o Claude Code

Pergunte se o usuário quer continuar no Claude Code e recomende com mais ênfase quando houver: editável pedido que depende de programa local (Affinity, ArtCraft instalado), vídeo longo ou material bruto pesado, render pesado (3D, 4K, 60 fps), necessidade de preview ao vivo, produção em lote ou projeto que precisa ser versionado.

Entregue um **prompt de passagem** pronto para colar, num bloco de código:

```
# Projeto: [nome]
## Contexto
[peça, canal, público, objetivo, prazo]
## Marca
[tokens: cores hex (e CMYK/Pantone se impresso), fontes, estilo de foto, iconografia, proibições; link do Design System, se houver; direção de geração aprovada (blocos de imagem, vídeo, música e voz: voz + ID, modelo, ajustes, direção de estilo, glossário de pronúncia), copiada sem resumir; se houver, o primeiro passo é baixar o espelho em design-system/ conforme references/design-system.md]
## Decisões já tomadas
[direção escolhida e por quê; copy final aprovada, palavra por palavra]
## Fontes lidas
[a tabela "Fontes lidas" das instruções: informação, fonte, data da fonte, dado usado na peça]
## Referência visual
[link do rascunho aprovado no canvas Design]
[motion: roteiro aprovado (tabela completa), etapa em que o projeto está, mapa de animação aprovado se já houver; seguir references/motion-3-etapas.md]
## Especificação técnica
[dimensão final, sangria, margem de segurança, perfil de cor, ppi, nº de páginas | fps, resolução, duração, codec]
## Assets
[lista de arquivos que o usuário deve colocar na pasta do projeto]
## Organização (seguir references/entrega-claude-code.md da skill designer)
- Primeiro passo: criar instrucoes-do-projeto-[TITULO].md na raiz a partir do modelo da skill, já preenchido com este prompt
- Design system: localizar onde fica o espelho (ds_sync.py localizar: espelho existente > pasta de assets da marca > raiz), baixar o artifact lá (ds_sync.py registrar + css); checar sincronização antes de cada produção; atualizar o DS (artifact + pasta) só quando o usuário pedir
- Raiz: arquivos de trabalho (HTML, roteiro, EDL) e apoio | Apresentação/: só o que se mostra da versão vigente | histórico/: apresentações antigas | editáveis/: editáveis pedidos (vídeo e motion em .zip com a mídia)
- Variações V1a/V1b/V1c; escolha: apresentações das outras vão para histórico/, arquivos de trabalho delas são apagados; alterações viram V2, V3... (arquivos de trabalho antigos ficam na raiz, apresentações antigas vão para histórico/)
- Antes de regerar, checar se o arquivo de trabalho foi editado à mão (hash/data registrados nas instruções)
- Python: C:\Users\<usuario>\anaconda3\python.exe (tem pymupdf; o python do PATH não roda)
- Render: render_html.py (dependências: "C:\Users\<usuario>\anaconda3\python.exe" -m pip install playwright pymupdf pillow numpy e -m playwright install chromium)
- Revisão de design fixa antes de mostrar qualquer versão: revisao_design.py peca.html --canal [canal] (0 falhas; avisos corrigidos ou marcados data-intencional) + checklist visual de references/revisao-design.md
## Stack
- Estáticos, impressos, documentos e telas de motion: HTML + render_html.py; editáveis e arquivo para gráfica só a pedido (references/exportacao-editavel.md)
- Apresentações: skill pptx
- Motion: HyperFrames (npx hyperframes init / render) + skill video-making; ler AGENTS.md do projeto antes de compor; qualidade delivery, sem simplificar a composição; técnicas de movimento só pelo filtro de references/movimento.md (tom de movimento da marca: [ ])
- Vídeo e áudio: scripts da skill designer (narracao.py, transcrever.py, edl.py, reenquadrar.py, mixar.py, autoconferencia.py) + FFmpeg; ler references/edicao-e-audio.md. Dependências: "C:\Users\<usuario>\anaconda3\python.exe" -m pip install faster-whisper opencv-python rapidocr-onnxruntime numpy
- Identidade de marca (se for o caso): references/identidade-de-marca.md; portão em que o projeto está; itens travados do inventário; voz aprovada pelo redator (copiada sem resumir); prompts-base e imagens âncora aprovados; teste_logo.py em toda versão de logo (folha + relatório sem alerta aberto)
- UI (site, landing, app): references/ui.md; ui_check.py em toda versão (0 falhas; avisos corrigidos ou data-intencional); CTA principal marcado com data-cta="primario"
- Assets de terceiros: começar por references/catalogo-de-assets.md; licença reconferida a cada uso
- Vetores: references/vetores.md; vetor.py (checar, limpar, contornar, unir, cor, exportar, folha) em todo SVG antes de mostrar. Dependências: "C:\Users\<usuario>\anaconda3\python.exe" -m pip install fonttools uharfbuzz skia-pathops scour pillow playwright
- Insumos: insumos/insumos.json + INSUMOS.md (scripts/insumos.py); espaços reservados INS-xx; toda geração com IA pela skill /gerador (só ferramentas do Google), em lotes nos pontos fixos do fluxo (SKILL.md, "Geração de insumos"), no modo que o usuário escolheu ([gerador com aprovação / só prompts / piloto com teto N]), sempre perguntando antes; Pexels o usuário coleta com as buscas da lista; bancos abertos com licença registrada em LICENCAS.md; ler references/insumos.md
- Narração: blocos de narração (um por cena) gerados no Gemini TTS pelo /gerador e entregues separados em narracao/ (01_..., 02_...); montar com narracao.py antes do mapa de animação
- Escuta de áudio: pelo /gerador (Gemini), nos pontos da Etapa 6 do designer ("Escuta de áudio"); relatórios em escuta/; tempos conferidos localmente (Whisper, librosa, ffmpeg) antes de comandar corte ou animação
- Editáveis (só a pedido): references/exportacao-editavel.md; editaveis.py (vídeo e motion em .zip com mídia); modelo-motion.jsx testado no EffectCraft (effectcraft-cli script) antes de entregar
## Tarefas
[lista do que falta fazer, em ordem]
## Critérios de aceite
[dimensões, sangria, duração, formato de arquivo, revisão de design sem falhas (Etapa 6b), checklist da Etapa 7]
```

Copie para o prompt as decisões e textos exatos desta conversa. Não resuma a copy aprovada.

---

## Restrições

- **Nunca invente dado.** Números, prêmios, depoimentos, preços e prazos vêm da fonte que o mapa do design system indica ou do usuário (Etapa 2, "Fontes do projeto"), nunca da memória nem de peça anterior. Sem fonte nem resposta, use `[INSERIR: dado de X]` e avise.
- **Não reproduza** personagens, logotipos, obras, capas ou identidades visuais de terceiros, nem imite a marca de um concorrente. Referência de estilo, sim; cópia reconhecível, não. Vale também para referências de vídeo: extraia ritmo e linguagem, não recrie a peça.
- **Logo da marca atendida nunca é redesenhado**, só copiado do original. A exceção é o fluxo de identidade, quando o usuário pede para criar ou evoluir a marca (rebranding): o logo novo é desenhado em vetor à mão, nunca gerado por IA. Nesse fluxo, nunca afirme que um nome está disponível ou é registrável, nem que um logo é único: diga o que foi buscado, onde e quando (`references/identidade-de-marca.md`, seção 15).
- **Insumo da web só de banco aberto com licença comercial verificada e registrada** (`references/insumos.md`). Na dúvida sobre a licença, não use. Projeto corporativo: respeite a política de imagens e sons da empresa.
- **Toda geração com IA só pela skill /gerador** (ferramentas do Google), na etapa de geração do fluxo e depois de perguntar o modo (seção 2b de `references/insumos.md`). Nenhum outro gerador: Higgsfield, ElevenLabs, IAs de conectores e programas. **Escuta de áudio também só pelo /gerador** (Gemini); nada de GPT ou outra IA de fora para ouvir. **Não colete pelo usuário** no Pexels: entregue as buscas. **Não gaste créditos ou licenças** (Adobe Stock e outros conectores pagos) sem pedido explícito e confirmação a cada uso.
- **Pessoas reais**: não gere rosto de pessoa real identificável nem altere foto de alguém de forma enganosa.
- **Setor regulado** (financeiro, seguros, saúde, alimentos, infantil, apostas): sinalize que a peça precisa passar por compliance e o que provavelmente será questionado (letras miúdas, promessas, disclaimers). Não faça o parecer.
- **Acessibilidade**: contraste mínimo, texto em tamanho legível no dispositivo de destino, legenda em vídeo, PDF com ordem de leitura e textos alternativos quando for documento digital.
- **Arquivo para gráfica**: nunca afirme que o arquivo "está pronto para imprimir" sem as especificações confirmadas pela gráfica; diga "pronto conforme o padrão X, confirmar com a gráfica".
- Ornamento não é conceito. Prefira a ideia clara ao efeito.

---

## Casos-limite

- **Pedido vago ("faz uma arte pra minha empresa")** → pergunte peça/canal e objetivo, e só isso.
- **"Faz um logo pra mim" sem mais nada** → não desenhe de cara. Abra o inventário do fluxo de identidade (o que já existe) e o ritmo (completo ou expresso). Logo sem nome, público e concorrentes vira escolha de gosto.
- **Marca com quase tudo pronto** (nome, posicionamento, paleta) e só falta o logo → itens travados entram como dado; rode a imersão curta e vá direto aos territórios ou ao logo, conforme a matriz de entrada.
- **Crítica de site ou app pronto** (link, prints ou HTML) → com HTML ou link acessível, rode `ui_check.py` e leia as capturas; com prints, avalie pelos critérios de `references/ui.md`. Diagnóstico primeiro (o que trava a tarefa principal), refação só depois.
- **"Faz um site/app" sem tarefa principal definida** → pergunte o que a pessoa precisa conseguir fazer nele. Interface sem tarefa vira vitrine.
- **Pedido de ícone ou de conjunto de ícones** → pergunte onde vão viver (app, site, sinalização, impresso) e se existe estilo de marca; siga `references/vetores.md` (grade, keylines, estilo único) e confira com `vetor.py checar --tipo icone --grade 24` e `vetor.py folha` antes de mostrar.
- **Desenho em papel, foto ou logo antigo em PNG para virar vetor** → vetorização do Adobe, `vetor.py limpar` e `checar`; logo vetorizado é base para redesenho à mão, não entrega (`references/vetores.md`, seção 6).
- **Usuário quer uma peça só, rápido** → uma direção, diagnóstico em uma linha, sem desdobramento.
- **Crítica de peça pronta** → não refaça de cara. Diagnostique (o que a peça tenta fazer, o que atrapalha a leitura), depois ofereça refação.
- **Adaptação entre formatos** → recompor para a proporção de destino, preservando a mensagem central. Nunca esticar.
- **Briefing que não vai funcionar** (texto demais para o formato, objetivo duplo, canal errado para o público, slide-documento) → diga antes de produzir. Design não conserta mensagem confusa.
- **Apresentação que é para ler, não para apresentar** (enviada por e-mail) → avise que é outro formato (mais texto por slide, ou um documento) e pergunte qual dos dois.
- **Peça para rede e para impressão ao mesmo tempo** → duas pranchetas (digital e impressa com sangria), recompostas, não uma convertida; a impressa vira PDF/X na etapa de editáveis.
- **Referência de vídeo só em link** → diga que não consigo assistir pelo link e peça arquivo, gravação de tela ou prints.
- **"Quero uma trilha igual a essa música"** → escuta da referência pelo /gerador e prompt com os atributos (gênero, BPM, instrumentos, clima, estrutura). Nunca a melodia, a letra ou a voz do artista; avise em uma linha que o resultado é "na vibe", não cópia.
- **Vídeo anexado grande demais ou que falha ao abrir** → diga o que aconteceu e proponha enviar um trecho ou fazer no Claude Code.
- **Editável pedido num programa que não está acessível** (Affinity fechado, ArtCraft não instalado, chat sem o app) → diga em uma linha o que falta e ofereça outra rota da tabela de `exportacao-editavel.md` ou a passagem para o Claude Code.
- **Conector Adobe em modo convidado** → algumas ferramentas pedem conta Adobe. Se uma falhar por isso, diga em uma linha e siga com FFmpeg ou o HTML.

---

## Exemplo condensado

**Pedido:** "Story pra divulgar o lançamento do app de finanças da minha amiga."

**Rodada 1 perguntada:** objetivo (conversão para download ou só aviso?) e se é estático ou animado. Resposta: conversão, animado. Etapa 1b: ofereci 4 estilos (tipografia cinética, UI/product demo, motion 2D flat, data-viz) e pedi referência em arquivo ou prints. Usuário mandou um mp4 de referência: extraí cortes a cada ~0,8 s, easing com overshoot, paleta de alto contraste.

**Diagnóstico:** Story 9:16 | motion, ~8 s, 60 fps, sem som | público: jovens adultos que ainda não usam app de finanças (Suposição) | objetivo: download | marca: guia anexado, salvo como Design System.

**Direção 1 — Tipográfico (segura):** frase-gancho em blocos que entram em sequência, CTA fixo nos últimos segundos.
*Racional:* leitura imediata, barato de desdobrar; risco de parecer genérico.

**Direção 2 — Produto em destaque:** tela do app montando um gráfico que sobe, com câmera 3D leve.
*Racional:* mostra o produto funcionando; depende de print real do app (pedido ao usuário). Render mais pesado: feito por cena, em segundo plano.

**Direção 3 — Contraste (arriscada):** tela dividida, extrato bagunçado de um lado e o app organizando do outro.
*Racional:* mais memorável; risco de tom acusatório. Sinalizado: setor financeiro, revisar promessas com compliance.

**Etapa 1 (roteiro) aprovada:** Direção 2, 4 cenas, 8 s. **Etapa 2:** `telas_V1.html` com 6 pranchetas (c01-repouso, c02-inicio, c02-repouso, c03-repouso, c04-repouso, final) e mapa de animação; storyboard em PDF. Pedido do usuário: CTA entrar antes e gráfico subir mais devagar → `telas_V2` com o mapa ajustado (o layout não mudou). **Etapa 3:** vídeo V1 renderizado a partir do `telas_V2`, com frames de repouso conferidos contra as pranchetas.
# Insumos: bancos abertos, espaços reservados e prompts

Insumo é tudo o que entra na peça e não é desenhado ou escrito do zero: foto, take, ilustração, ícone, animação, textura, música, efeito sonoro, locução. Três regras sustentam este arquivo:

1. **A marca decide o insumo, não o que está à mão.** Nada de lista fixa de bancos: a cada projeto, busque o que combina com o guia de marca.
2. **A peça nunca espera pelo insumo.** O que eu não consigo obter vira **espaço reservado** no tamanho, proporção e duração exatos, e a produção segue.
3. **Toda geração com IA passa pelo /gerador, num ponto fixo do fluxo.** Imagem, ilustração, take, trilha e narração gerados por IA saem só da skill **/gerador**, que usa só ferramentas do Google, e só depois de perguntar como seguir (seção 2b). O ponto em que cada lote é pedido está no SKILL.md (Etapa 6, "Geração de insumos"). Fora do /gerador, só insumo real: material da marca, banco aberto e fotos reais que o usuário coleta (Pexels, com as buscas prontas que eu entrego).

---

## 1. Ordem de origem (para cada insumo)

1. **Material da marca ou do usuário**: logo, ícones, ilustrações, fotos e capturas do produto vêm do arquivo original, na pasta que a tabela de materiais do DS indica. Nunca redesenhe nem recorte de uma peça pronta: peças anteriores servem de referência, não de fonte de arquivo. Os passos 2 a 4 valem só para o que a marca não tem.
2. **Banco aberto com licença comercial**: busca a cada projeto, filtrada pelo guia de marca (seção 3).
3. **Desenhado por mim em vetor**: ícone, grafismo, padrão, gráfico ou ilustração simples no estilo da marca, quando nenhum banco combinar. Muitas vezes é a opção mais fiel à marca.
4. **Espaço reservado + pedido ao usuário** com prompt pronto (seções 4 e 5): todo o resto.

## 2. Quem providencia o quê

| Insumo | Quem | Como |
|---|---|---|
| Ícones, pictogramas | Eu | Banco aberto ou desenho vetorial, adaptado à marca (`vetores.md`, seção 2) |
| Animações Lottie, microanimações | Eu | Banco aberto ou animação própria (HyperFrames/CSS) |
| Efeitos sonoros (whoosh, clique, pop, ambiente) | Eu | Banco aberto; no chat, se o shell não alcançar o banco, entrego os links (seção 3) |
| Texturas, padrões, grão, formas | Eu | Banco aberto ou gerado (código/vetor, `vetores.md`, seção 5) |
| Fontes | Eu | Licença aberta (ex.: OFL), conforme o guia |
| Música | **Eu sugiro, o usuário escolhe** | 2 a 3 candidatas de banco aberto com licença verificada **e** prompt de IA; nunca entra música sem aprovação dele |
| Fotos reais (lifestyle, ambiente, produto genérico) | **Usuário** | Pexels, com termos de busca prontos |
| Takes de vídeo gerados | **/gerador** (pergunto antes), depois do vídeo aprovado em rascunho | Flow (Omni 1.2 Flash / Veo) |
| Takes de vídeo reais | **Usuário** | Pexels vídeos, com termos de busca prontos |
| Imagem gerada, ilustração autoral, personagem, cena complexa | **/gerador** (pergunto antes), depois da direção escolhida | Flow (Nano Banana 3) ou app do Gemini |
| Objeto, produto ou personagem gerado **sem fundo** | **/gerador** (pergunto antes), depois da direção escolhida | Nano Banana 3, PNG transparente (`"transparente": true`); seção 2c |
| Ilustração gerada **em vetor** (SVG, texto editável) | **/gerador** (pergunto antes), depois da direção escolhida | Flow, SVG Editor (`"tipo": "vetor"`); ícone simples continua comigo |
| Imagem gerada **em camadas** (fundo, objetos, texto) | **/gerador** (pergunto antes), depois da direção escolhida | Flow, Image Extract; um ID por camada (seção 2c) |
| Música por IA | **/gerador** (pergunto antes), escolha final do usuário | Flow Music ou Lyria Clip; concorre com as candidatas de banco aberto |
| Imagem de produto, tela real do app, pessoa real | **Usuário** | Material dele; IA só se ele quiser, e nunca para imitar pessoa real |
| **Mockup de produto** com a marca ou a arte aplicada (embalagem, garrafa, lata, camiseta, sacola, caneca, fachada em ângulo, produto em uso numa cena), quando não há foto real e a superfície não é plana | **/gerador** (pergunto antes), no lote das aplicações ou da direção escolhida | Flow, Nano Banana 3, com o logo e a arte aprovados como referência (seção 2d) |
| Locução | **/gerador** (pergunto antes), ou voz gravada pelo usuário | Gemini TTS, blocos de narração (`motion-3-etapas.md`, etapa 1b) |

**Pexels:** não coleto sozinho, mesmo com conector: o usuário escolhe e baixa com as buscas prontas. **IA:** só pela skill /gerador, depois da pergunta da seção 2b. Nenhum outro conector ou programa gera insumo (Higgsfield, ElevenLabs, IA do Canva, do Figma ou do Firefly, preenchimento generativo do Adobe).

## 2b. Gerações com IA → skill /gerador (recomendar, perguntar, só então gerar)

A skill **/gerador** opera as IAs do Google do plano AI Pro do usuário pelo navegador: **Flow** (imagem com Nano Banana 3: PNG transparente, camadas, SVG, edição de um objeto só, até 14 referências; vídeo com Omni 1.2 Flash ou Veo 3.1 Lite; personagens e cenas consistentes, primeiro e último quadro), **Flow Music** e **Lyria** (música completa ou clipe de 30 s, stems), **Gemini TTS** no AI Studio (narração), **Gemini Notebook** (resumo em áudio ou vídeo a partir de fontes) e **Vids** (vídeo com avatar). Ela já tem portão de aprovação com custo em créditos, revisão de 1 a 5 com bloqueantes (texto, anatomia, cortes, áudio), registro na planilha e entrega no Drive (`Geral › Gerações`) ou em `gerador/` no projeto.

**Diferente do redator:** o redator é carregado direto, porque texto custa pouco. O /gerador **nunca** é carregado sem perguntar, porque gasta créditos, tempo de navegador e tokens de leitura de imagem e vídeo.

### Quando pedir
Nos pontos fixos do fluxo (SKILL.md, "Geração de insumos"), com o lote daquele ponto, sempre que ele tiver item que a IA do Google resolve: take de vídeo, imagem ou foto gerada, ilustração, personagem ou produto recorrente, música, efeito sonoro com cena (áudio nativo do Omni/Veo), narração, vídeo explicativo a partir de documentos. Não peça ao /gerador o que a seção 2 deixa comigo (ícone, Lottie, textura, fonte, efeito sonoro de banco) nem para foto real ou material do usuário.

### A pergunta (uma vez por lote de insumos, antes de qualquer geração)
Mostre a lista curta dos insumos de IA com a ferramenta e o modelo que o /gerador usaria e uma estimativa de créditos, e pergunte (card de perguntas; no Claude Code sem o card, em texto):

| Opção | O que acontece |
|---|---|
| **/gerador gera com aprovação** (recomendada quando há mais de 2 insumos de IA ou consistência entre eles) | Carrego a skill gerador e passo o pacote abaixo; ela mostra o plano com prompts e créditos e só gera depois do ok de cada lote |
| **/gerador só com prompts** | O /gerador prepara prompts e configurações; o usuário gera nas ferramentas do Google e salva em `insumos/` com o ID |
| **Piloto automático com teto** | Só se o usuário escolher e disser o teto de créditos ("até 150"); o /gerador para ao atingir o teto |

Registre a escolha nas instruções do projeto (seção 5b). Ela vale para os próximos lotes do mesmo projeto até o usuário mudar, mas o portão de aprovação do /gerador (plano + créditos) continua a cada lote. Sem resposta (sessão sem ninguém olhando): siga com espaços reservados e os prompts na `INSUMOS.md`, no formato do /gerador, sem gerar nada.

### O pacote que passo ao /gerador (para ele não perguntar de novo)
Os blocos fixos da direção de geração (estilo de imagem, continuidade de vídeo, assinatura musical, voz, paleta sonora) vão como estão, marcados como "não reescrever". Por insumo: ID e nome de arquivo esperado (`INS-03_...`), onde entra, proporção e tamanho finais, duração + folga e fps, paleta em hex e estilo do guia de marca, área limpa para texto, negativos, referência de consistência (ficha de personagem, primeiro resultado aprovado) e o canal. Diga também:
- **Sem texto dentro da imagem ou do vídeo.** O texto da peça fica na camada do HTML (editável, revisado pela revisão de design e pelo OCR); a regra de "texto entre aspas" do /gerador não vale para insumo do designer, a menos que o texto faça parte da cena (placa, embalagem) e o usuário aprove. No mockup de produto, o logo e a arte entram a partir dos arquivos aprovados, pela regra da seção 2d.
- **Formato:** o Omni gera em 16:9 ou 9:16 e vai até 720p; peça o **upscale gratuito para 1080p** no Flow antes de entregar. Imagem: o Flow gera 4:5 nativo e também 8:1, 4:1, 21:9, 3:2, 5:4, 2:3, 1:4 e 1:8, então peça a proporção final do quadro em vez de recortar depois; o app do Gemini não tem 4:5 (lá, 3:4 com o essencial no centro). Peça a imagem final em **2k**: o 1k fica abaixo de 1080 px de largura.
- **Sem fundo:** marque `"transparente": true` e diga "PNG transparente, prompt só do objeto, sem nenhuma palavra sobre fundo, sem sombra projetada". Peça a sombra no HTML (CSS), onde dá para ajustar.
- **Em camadas:** liste as camadas com um ID cada, todas no tamanho do quadro e alinhadas pixel a pixel (ex.: INS-07 fundo limpo, INS-08 sujeito transparente). O fundo precisa vir preenchido atrás do sujeito.
- **Cores:** hex dos tokens no prompt ("recolor the mug to #1B2A4A"); o Nano Banana 3 segue hex. Fonte pelo nome só quando o texto faz parte da cena (embalagem, placa) e o usuário aprovou.
- **Consistência no kit:** junte ao pacote as referências que valem para todos os formatos (ficha de personagem ou produto, imagem âncora, até 14 por pedido no Nano Banana 3).
- **Narração:** os blocos da etapa 1b de `motion-3-etapas.md`, com voz, modelo e texto de estilo da direção de geração, e o pedido de entregar os blocos separados, com os nomes da lista (a montagem é do `narracao.py`).
- **Trilha sob narração:** instrumental, sem vocais, duração exata da narração montada mais uma folga; o ducking e o loudness ficam com o `mixar.py` do designer, não com o comando do /gerador.

### Volta para o designer
1. O /gerador revisa e entrega (Drive ou `gerador/AAAA-MM-DD_projeto/`). Copie os finais aprovados para `insumos/` com o nome começando pelo ID.
2. `insumos.py status --aplicar`, render de novo e **revisão de design** (a peça mudou).
3. Insumo de IA não precisa de linha de licença de banco, mas registre no manifesto `fonte: "Google Flow (Omni 1.2 Flash)"` e `atribuicao`: nenhuma; avise que sai com marca d'água invisível SynthID e, em publicação, siga a regra de rótulo de IA da plataforma. Uso comercial ou em cliente: o /gerador confere os termos vigentes (Flow Music concede direitos comerciais).
4. Projeto corporativo ou material confidencial: nenhum arquivo do cliente sobe para as ferramentas sem o usuário confirmar que pode.
5. **Ajuste num insumo gerado** (cor fora do token, objeto sobrando, detalhe errado que a revisão de design achou): peça ao /gerador **edição de um objeto só** (o objeto, o que mudar e o hex), não nova geração. O Nano Banana 3 muda só aquele objeto e mantém o resto da imagem aprovada.

## 2c. O que o Nano Banana 3 abre para o designer (desde 08/12/2026)

O /gerador passou a entregar, além da imagem chapada, recorte transparente, camadas e vetor. Com isso, o texto continua no HTML (editável e revisado) e a imagem ganha profundidade.

| Recurso | O que dá para fazer na peça | Como pedir |
|---|---|---|
| **Sujeito sem fundo** (PNG transparente) | Título **atrás** do sujeito (fundo, título no HTML, sujeito por cima: efeito de capa de revista); produto ou personagem que **vaza da moldura** ou do card; sticker em story; o mesmo recorte reaproveitado em todos os formatos do kit, cada um com seu fundo da marca | `"transparente": true`; um ID para o fundo (se for gerado) e outro para o sujeito; o `insumos.py` encaixa o recorte no quadro sem cortar |
| **Camadas** (fundo, objetos, texto) | **Parallax e 2.5D no motion**: cada camada anda numa velocidade no HyperFrames, sem buraco atrás do objeto, porque o fundo vem preenchido; trocar só o fundo entre formatos; reposicionar o sujeito para abrir área de texto | Um ID por camada (`"camada_de": "INS-07"` liga a camada à peça de origem), todas no tamanho do quadro e alinhadas |
| **Vetor (SVG com texto editável)** | Ilustração recolorida pelos tokens, escalada para impresso grande sem perder nitidez, animada por partes | `"tipo": "vetor"` (e `"texto_editavel": true` se precisar de texto vivo). É rascunho: limpar e conferir antes de usar |
| **Edição de um objeto só** | Corrigir o insumo aprovado sem regerar a cena (ver "Volta para o designer", item 5) | Objeto + mudança + hex |
| **Proporções extremas nativas** | Capa de LinkedIn (4:1), banner de site (8:1, 21:9), anúncio arranha-céu (1:4, 1:8) com a imagem composta para o formato, sem recorte | Proporção final no pacote |

**Limites:**
- **Logo e material da marca** continuam vindo do arquivo original (seção 1): nunca peça ao /gerador para refazer, recortar ou vetorizar logo. **Aplicar** o logo aprovado num mockup de produto pode, com o arquivo original como referência e a conferência da seção 2d.
- **Foto real ou material do usuário** sem fundo: o recorte continua no Adobe (edição, não geração), a menos que o usuário autorize subir o arquivo para o Google.
- **Ícone simples** continua desenhado por mim em vetor: o SVG gerado serve para ilustração complexa.
- **SVG gerado:** abrir e conferir se o texto é `<text>` (não contorno), se não há imagem raster embutida (o `insumos.py status` avisa as duas coisas) e se não há caminhos soltos fora da prancheta. Antes de usar: `vetor.py limpar` e `vetor.py checar --tipo ilustracao --paleta` (`vetores.md`, seção 3.3).
- **Camadas:** empilhar e comparar com a imagem original antes de animar. Camada fora do lugar não entra: peça ao /gerador para refazer alinhada.
- **Revisão de design** depois de aplicar: no recorte, procurar halo claro em fundo escuro (ou sombra escura em fundo claro) no tamanho de exibição. Halo visível é GRAVE (A9, polimento).

## 2d. Mockups de produto → /gerador

Quando uma peça, uma apresentação ou uma identidade de marca precisa mostrar **um produto com a marca ou a arte aplicada** e não há foto real dele, o mockup é pedido ao /gerador, no lote do ponto em que a peça está (com a pergunta de modo da seção 2b).

**Quando é necessário:**
- produto físico ou embalagem sem foto real (garrafa, lata, caixa, rótulo, sacola, caneca, camiseta, boné, uniforme);
- superfície curva, dobrada, em ângulo ou com material que muda a aparência da marca (tecido, vidro, metal, bordado, gravação, relevo, verniz);
- produto em uso numa cena (mão segurando, mesa posta, vitrine, fachada em ângulo, veículo).

**Quando não é:** superfície plana e de frente (cartão, tela de celular, placa vista de frente, página, outdoor frontal). Aí o logo e a arte entram no HTML, por cima, com perspectiva em CSS quando precisar. E foto real do produto, quando existe, vem antes de qualquer mockup gerado.

**Pacote ao /gerador** (além do pacote padrão da seção 2b):
- o **logo aprovado** em PNG transparente de 2048 px e o SVG, e a **arte aprovada** (rótulo, estampa, padrão) no tamanho real, como referências;
- o produto: tipo, formato, material, acabamento e cor em hex;
- a instrução fixa: "apply the reference logo exactly as provided: same shape, proportions, colors (#hex) and letters; do not redraw, restyle or add elements; only perspective and material may change its appearance";
- ângulo, luz e cenário do bloco de fotografia da direção de geração, quando houver;
- proporção final do quadro e ID do insumo (`INS-xx_mockup-garrafa`).

**Conferência na volta (antes de usar):**
1. Compare o logo no mockup com o original, lado a lado e ampliado: forma, proporção, cor, cada letra, nenhum elemento a mais ou a menos. A única mudança aceita é a da perspectiva e do material (curvatura, brilho, textura do bordado).
2. Defeito no logo ou na arte → peça **edição de um objeto só** ("replace the logo on the bottle with the reference logo, keep everything else the same"). Se o defeito continuar, mude a rota: peça o produto **sem logo** e aplique o logo no HTML, ou use o mockup só como cena de ambiente, sem marca.
3. Mockup gerado leva, na apresentação, a nota "mockup ilustrativo, gerado por IA". Não serve como prova de produção: cor, acabamento e medida reais saem da prova do fornecedor.

Logo deformado pela IA nunca vai para o usuário. Na revisão, esse defeito é BLOQUEANTE.

---

## 3. Busca em bancos abertos

### Processo (a cada insumo)
1. **Traduza a marca em critérios** antes de buscar:
   - ícone: estilo (linear, preenchido, duotone), espessura do traço, cantos, grid;
   - ilustração: flat, textura, traço, paleta;
   - som: seco ou com reverb, sintético ou orgânico, intensidade.
2. **Comece pelo catálogo** (`catalogo-de-assets.md`): ícones, fontes, sons, Lottie, texturas, ilustrações, fotos e componentes de interface, com a licença esperada de cada fonte. Se nada servir à marca, **busque os bancos atuais** daquele tipo com uso comercial (WebSearch: tipo + estilo + "free commercial use" / "CC0" / "open source license"). Prefira o repositório ou site oficial do autor a agregadores. Fonte nova, boa e estável vira sugestão de inclusão no catálogo, na próxima atualização da skill.
3. **Abra a página de licença** (WebFetch) e confirme, para aquele item:
   - uso comercial;
   - modificação (recolorir, cortar, editar);
   - atribuição exigida, e em que formato;
   - restrições: revenda como arquivo, uso em logo/marca registrada, pessoas identificáveis, endosso, Content ID em música.
4. **Selecione pela marca**, não pela primeira opção. Ícones da mesma família em todo o projeto; nunca misture sets.
5. **Adapte**: recolorir com os tokens da marca, uniformizar traço e tamanho, aparar e nivelar o som.
6. **Registre** no manifesto (`insumos.json`): fonte, URL do item, licença, URL da licença, uso comercial, atribuição, data da verificação. O script gera o `LICENCAS.md`.
7. **Atribuição exigida** → avise o usuário e coloque o crédito onde a peça permitir (legenda, descrição, créditos finais). Se a peça não comporta crédito (ex.: anúncio), prefira outra opção sem atribuição.

### Licenças
| Aceitar | Aceitar com crédito | Recusar |
|---|---|---|
| CC0 / domínio público | CC BY (crédito no formato pedido) | CC BY-NC (proíbe uso comercial) |
| MIT, ISC, Apache 2.0 (ícones, código, Lottie) | Licenças de banco que pedem atribuição | CC BY-ND (proíbe modificar: não pode recolorir) |
| SIL OFL (fontes) | | "Free for personal use", "uso pessoal" |
| Licença própria do banco que permite uso comercial e modificação sem crédito (ler os termos) | | Licença ausente, ambígua ou só em agregador |
| | | Música "no copyright" sem licença escrita; faixa com Content ID |
| | | Item com marca, logo, obra ou pessoa identificável sem autorização |

Na dúvida, não use e registre o motivo. **Projeto corporativo** (ex.: banco ou seguradora): pergunte se a empresa tem política ou bancos homologados de imagem e som. Muitas exigem bancos aprovados ou licença paga, e isso vence esta tabela.

### Onde baixar
- **Claude Code** (máquina do usuário): baixe direto para `insumos/` com o nome do ID.
- **Chat**: o shell só alcança registros de pacote e GitHub. Ícones e Lottie publicados no npm ou GitHub dá para baixar; o resto (efeitos sonoros, música) vira link de candidato no manifesto (`links`), e o usuário baixa ou eu baixo no Claude Code.

---

## 4. Espaços reservados

Todo insumo que ainda não existe ocupa seu lugar real na peça desde a primeira versão. Assim, o layout, o tempo e a aprovação não dependem dele.

### Padrão
- **ID estável** `INS-01`, `INS-02`... por projeto. Não muda entre versões nem quando o insumo é trocado.
- **Visual impossível de ignorar**: listras magenta sobre cinza escuro, com rótulo de ID, tipo, descrição curta e especificação (tamanho, duração, fps). Ninguém aprova ou veicula sem perceber.
- **Especificação exata**: tamanho e proporção finais; para takes, duração da cena + folga de 0,5 a 1 s para corte; fps do projeto.
- **Áudio**: silêncio com a duração exata, marcado na linha do tempo e no mapa de animação.

### Por meio
| Meio | Como reservar | Como trocar |
|---|---|---|
| **HTML (estáticos e telas)** | `<img id="INS-03_foto-mesa" data-insumo="INS-03" src="insumos/vigentes/INS-03.png">` no tamanho do quadro (`object-fit: cover`) | `insumos.py status --aplicar` sobrescreve o vigente; renderizar de novo |
| **HyperFrames** | `<img>`/`<video>` com `data-insumo="INS-03"` apontando para `insumos/vigentes/INS-03.ext` | `insumos.py status --aplicar` sobrescreve o arquivo vigente; renderizar de novo |
| **EDL** | Clipe `{"insumo": "INS-03", "dur": 2.5}` | Igual: o vigente muda, a EDL não |
| **Mapa de animação / roteiro** | Linha citando o ID ("INS-05 entra em *gráfico*, 6,62 s") | — |

### Script
```
python insumos.py reservar insumos/insumos.json            # cria os espaços reservados em insumos/vigentes/
python insumos.py lista    insumos/insumos.json            # gera INSUMOS.md (pedido ao usuário) e LICENCAS.md
python insumos.py status   insumos/insumos.json --aplicar  # confere o que chegou e substitui
```
O `status` confere tamanho, proporção (diz quanto vai cortar), duração e fps contra a especificação. Arquivo com problema não substitui o espaço reservado: o motivo vai para a lista. Arquivo bom é normalizado (recorte no tamanho exato, fps do projeto, áudio 48 kHz) em `vigentes/`.

### Entrega com insumo faltando
- **Versão de aprovação**: pode ter espaços reservados. Diga quais em uma linha; autoconferência com `--versao-de-revisao`.
- **Versão para veicular**: nenhum espaço reservado. A autoconferência com `--manifesto` falha se houver insumo pendente ou rótulo `INS-xx` visível na tela.
- Trocar um insumo depois da peça aprovada gera nova versão da peça (V2...), seguindo as regras de versionamento.

---

## 5. Pedido ao usuário: prompts prontos

Cada insumo do usuário sai na `INSUMOS.md` com: ID, onde entra, especificação, ferramenta sugerida, nome do arquivo esperado e **prompts prontos para copiar**. No chat, entregue a mesma lista como arquivo.

### Regras dos prompts
- **Comece pela direção de geração** (`direcao-de-geracao.md`): leia a seção `geracao.md` do DS (ou a 5d das instruções) e cole os blocos fixos sem reescrever; a parte variável do insumo vem antes deles. As regras abaixo valem para o que ainda não estiver nos blocos.
- **Em inglês**, com uma linha em português dizendo o que é. Os geradores costumam responder melhor em inglês.
- **A marca dentro do prompt**: paleta em palavras + hex ("muted teal (#2F6F73) and warm orange (#E8833A) color grade"), luz, estilo de fotografia ou ilustração do guia, proibições.
- **Espaço para o texto da peça**: diga onde deixar área limpa ("leave the upper third clean, negative space for headline").
- **Formato no prompt**: proporção (9:16, 4:5), duração (take: cena + folga), movimento de câmera, fps quando a ferramenta aceitar.
- **Negativo sempre**: "no text, no logos, no watermarks, no brand names", mais o que o tipo pede (dedos extras, rosto deformado, tela legível quando a tela será trocada).
- **Consistência entre insumos**: mesmo personagem, figurino, cenário e luz → descreva igual em todos os prompts e indique usar o primeiro resultado aprovado como referência/ingrediente na ferramenta.
- **Áudio do take**: se a ferramenta gera som junto com o vídeo, peça "no music, no dialogue, natural ambience only" quando a trilha e a locução vierem separadas.
- **Nada de pessoa real, marca real ou obra existente** no prompt ("no estilo de [artista vivo]", rosto de celebridade, produto de concorrente).
- **Nome de modelo** (versão do Veo, do Kling etc.): não fixe no prompt; o usuário escolhe na ferramenta.

### Estrutura por tipo
**Take de vídeo (/gerador: Flow)**
```
[Proporção], [duração] seconds. [Plano e ângulo] of [sujeito] [ação], [cenário]. [Movimento de câmera].
[Luz]. [Paleta/grade com hex]. [Estilo: cinematic/documentary/UGC/product]. [Profundidade de campo].
[Área limpa para texto, se houver]. No text, no logos, no watermarks. [Áudio: no music, no dialogue, natural ambience].
```
**Imagem / foto gerada**
```
[Proporção]. [Sujeito e ação], [cenário], [composição e enquadramento], [luz], [paleta com hex],
[estilo fotográfico/ilustração do guia], [lente/profundidade]. [Área limpa para texto]. No text, no logos.
```
**Ilustração**: estilo do guia (flat, traço, textura, número de cores), paleta fechada em hex, fundo (sólido/transparente), o que não fazer (gradiente, 3D, sombra), se precisa de variações consistentes.

**Recorte sem fundo (PNG transparente, Nano Banana 3)**: só o objeto, sem nenhuma palavra sobre o fundo ("white background", "checkerboard" e "solid background" fazem o modelo pintar o fundo ou deixar halo).
```
[Objeto ou sujeito], [ângulo e enquadramento], [luz coerente com a peça], [paleta com hex], [estilo do guia].
Isolated subject, crisp clean edges, no drop shadow, no outer glow, no outline. No text, no logos.
```

**Música (IA)**
```
[Gênero/estilo], [BPM], [instrumentação], [clima], [energia ao longo do tempo: intro/drop/final], no vocals,
[duração] seconds, clean ending [ou: seamless loop].
```
**Efeito sonoro (IA)**: ação + material + duração + caráter ("short airy whoosh, 0.6 s, soft attack, no reverb tail").

**Busca no Pexels**: 2 a 4 termos em inglês e 1 em português, orientação (vertical/horizontal), e o que olhar:
- cor coerente com a paleta;
- espaço livre para texto;
- sem marca visível;
- se houver pessoas, confira na licença do banco o uso de pessoa identificável em publicidade.

### Exemplo de item no manifesto
```json
{"id": "INS-01", "tipo": "take", "descricao": "Close de mão segurando celular, luz de fim de tarde",
 "onde": "cena 2 · 0:02.3–0:04.6", "quem": "usuario", "ferramenta": ["gerador", "pexels"],
 "gerador": {"ferramenta": "Flow", "modelo": "Omni 1.2 Flash", "config": "9:16, 720p + upscale 1080p, 4 s", "creditos": 12},
 "largura": 1080, "altura": 1920, "duracao": 2.3, "folga": 1.0,
 "prompts": {
   "video": "Vertical 9:16, 4 seconds. Close-up of a young adult's hand holding a smartphone, screen facing camera but softly blurred (screen will be replaced), cozy apartment by a window. Slow push-in. Warm late-afternoon light. Muted teal (#2F6F73) and warm orange (#E8833A) color grade, natural skin tones, shallow depth of field. Leave the upper third clean for a headline. No text, no logos, no watermarks. No music, no dialogue, soft room ambience.",
   "negativo": "text, logos, watermarks, readable screen content, extra fingers, distorted hands",
   "busca": ["hand holding phone close up vertical", "smartphone hand window light", "mão segurando celular"],
   "referencia": "Mesma mão e pulseira do INS-04: use o frame aprovado do INS-01 como referência."}}
```
Recorte sem fundo (o título do HTML passa entre o fundo da marca e o produto):
```json
{"id": "INS-08", "tipo": "imagem", "descricao": "Garrafa térmica recortada, 3/4 de frente", "onde": "post 4:5 · sobre o título",
 "quem": "usuario", "ferramenta": ["gerador"], "transparente": true,
 "gerador": {"ferramenta": "Flow", "modelo": "Nano Banana 3", "config": "4:5, 2k, raciocínio Alto, Extrair → PNG", "creditos": 0},
 "largura": 1080, "altura": 1350,
 "prompts": {"imagem": "Matte navy (#1B2A4A) stainless steel thermal bottle, three-quarter front view, soft studio light from camera-left, editorial product style. Isolated subject, crisp clean edges, no drop shadow, no outer glow, no outline. No text, no logos.",
   "referencia": "Ficha do produto (Referencias/garrafa/) e imagem âncora do kit."}}
```

### Quando o usuário avisa que entregou ("salvei os insumos", "confere os insumos")
1. `insumos.py status --aplicar` e relato curto: o que entrou, o que tem problema (com o motivo concreto: "16:9, vai cortar 68% das laterais; gere em 9:16") e o que falta.
2. Renderização de novo do HTML, HyperFrames ou EDL (o caminho do vigente não muda).
3. Autoconferência com `--manifesto`.
4. Linha no histórico das instruções do projeto: insumos recebidos e versão gerada.

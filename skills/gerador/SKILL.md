---
name: "gerador"
description: "Cria imagens, vídeos, músicas, narrações e áudios e escuta/analisa áudios só com as IAs do Google (Flow, Flow Music, Gemini, Notebook, Vids, AI Studio). Use em /gerador, em pedidos de gerar mídia com IA, para interpretar o som de um arquivo e quando o /designer pedir insumos ou escuta."
---

# /gerador: produção de mídia com as IAs do Google

Skill para gerar imagem, vídeo, música e áudio usando o plano **Google AI Pro** do usuário (na conta Google dele), operando as ferramentas pelo navegador. O plano só vale nas interfaces web. A API do Gemini é cobrada à parte (ver "Modo API").

Dados verificados em **26/11/2026**; imagem (Nano Banana 3) e seletor de vídeo do Flow conferidos em **09/12/2026**; escuta de áudio (Gemini) em **14/12/2026**. Modelos, custos e telas mudam rápido: se esta data tiver mais de 30 dias, confira os seletores de modelo e a linha "A geração vai usar N créditos" na própria interface antes de confiar nas tabelas abaixo, e atualize a skill.

## Regras de ouro

1. **Nada é gerado sem aprovação.** O padrão é: plano + prompts + custo estimado → o usuário aprova → gerar. O usuário gosta de validar o que sai.
2. **Modos de trabalho** (o usuário escolhe; se não disser, use o padrão):
   - **Só prompts:** entregar prompts e configurações prontos para ele gerar sozinho.
   - **Gerar com aprovação (padrão):** eu gero depois do ok de cada lote.
   - **Piloto automático:** só se ele pedir explicitamente e com um teto de créditos ("pode gerar até 200 créditos"). Parar ao atingir o teto.
3. **Rascunho barato primeiro, final depois** (360p antes de 720p, imagem em 1k com raciocínio Baixo antes de 2k com raciocínio Alto, clipe de 30 s antes da faixa completa, 1 bloco de narração antes do roteiro inteiro).
4. **Nunca** digitar senha, resolver captcha, comprar créditos de IA, aceitar termos ou mudar configurações da conta: isso é com o usuário. Downloads pedem permissão arquivo por arquivo.
5. **Sem pessoas reais identificáveis, logos/marcas de terceiros, personagens protegidos ou menores.** Material confidencial de trabalho ou de cliente não sobe para nenhuma ferramenta sem o usuário confirmar que pode.
6. **Só ferramentas do Google.** Toda geração é feita nas ferramentas do mapa abaixo ou pela API do Gemini. Nada de ElevenLabs, Higgsfield ou outra IA de fora, nem como alternativa ou rascunho. Fora do Google, só a pós-produção local (ffmpeg, Python). Vale também para **escutar** áudio: a escuta é do Gemini, nunca do GPT (Audio Understanding do GPT-6.3 Astra) ou de outra IA.

## Mapa das ferramentas (o que usar para quê)

| Ferramenta | URL | Melhor para | Limite no Pro |
|---|---|---|---|
| **Google Flow** | flow.google.com | Imagens e vídeos com controle: projetos, personagens, cenas, referências, várias variações; edição por objeto, PNG transparente, camadas e SVG (Nano Banana 3) | 1.000 créditos/mês + 50/dia; mostra o custo antes de gerar |
| **Flow Music** | www.flowmusic.app | Músicas completas com edição (Replace, Extend, Cover, stems, upload de beat) | 10.000 créditos/mês (~2.000 músicas) |
| **App do Gemini** | gemini.google.com/app | Peça única rápida, edição conversando, música rápida, escuta de áudio | Limite por uso computacional: renova a cada 5 h até um teto semanal (ver Configurações > Limites de uso) |
| **Gemini Notebook** (ex-NotebookLM) | notebooklm.google.com | Resumos em áudio/vídeo a partir de fontes (PDF, Drive, links) | 20 resumos de áudio/dia e 20 de vídeo/dia |
| **Google Vids** | vids.google.com | Vídeo montado com avatar de IA, roteiro, trilha Lyria | Avatares e trilhas exclusivos do Pro/Ultra |
| **AI Studio** | aistudio.google.com | Voz (TTS), testes de modelo, controle fino, escuta com saída em JSON; Nano Banana 3 com os parâmetros da API (transparência, SVG, upscale) | Limites maiores do Pro valem só na interface web. O Google diz que o Nano Banana 3 abre no AI Studio com o plano Pro, sem chave paga: confirmar no primeiro uso |
| **Pomelli** (grátis, fora do plano) | labs.google.com/pomelli | Campanha de marca a partir do site da marca | Só em inglês |

## Guia de modelos: quando usar cada um

### Imagem
| Modelo | Use quando | Evite quando |
|---|---|---|
| **Nano Banana 3** (padrão do Flow desde 08/12/2026) | Quase tudo: exploração, peça final, muito texto, tradução de peça, consistência de marca, até 14 referências, edição em várias rodadas, edição de um objeto só, PNG transparente, camadas, SVG | — |
| **Nano Banana 2.1** | Segunda opinião quando o 3 insiste num erro de estilo | Primeira escolha: o 3 custa o mesmo e faz mais |
| **Nano Banana 2 Lite** | Volume e velocidade, thumbnails de exploração | Edição em várias rodadas ou várias referências (não é otimizado) |
| ~~Nano Banana Pro~~ | Saiu do Flow no plano Pro em 08/12/2026 (o Ultra mantém até 22/12). Na API ainda existe (`gemini-3-pro-image`), mas custa cerca de 4 vezes o Nano Banana 3 por imagem em 1K: não usar | — |

No Flow, em 09/12/2026, gerar imagem com Nano Banana 3 mostrava **0 créditos** (imagem e upscale entram em limite diário, não em créditos). Confira a linha de custo antes de gerar.

**Configuração do Nano Banana 3 no Flow:** 1k ou 2k nativo (2k só em plano pago, o Pro tem), nível de raciocínio Baixo, Médio ou Alto, ×1 a ×4. Para entregar, gerar em 2k: o 1k fica abaixo de 1080 px de largura no 1:1. No download, o Pro baixa até 2K; 4K e 8K são só do Ultra.

**O que o Nano Banana 3 trouxe** (e onde fica):
- **Editar um objeto só:** no Flow, abrir a imagem > Editar > Selecionar e clicar no objeto (ele detecta e nomeia cada objeto). Aparecem quatro botões: Editar (prompt só para aquele objeto), Extrair (sai em PNG transparente), Cor e Remover. Edição em lote de até 5 imagens. O resto da cena fica intacto.
- **Cor por hex e fonte pelo nome:** no prompt, "recolor the mug to #1B2A4A", "set the headline in Montserrat ExtraBold". Serve para aplicar o design system do /designer sem descrever cor por adjetivo.
- **Fundo transparente:** Extrair no editor, a Flow Tool Sticker Maker ou, na API, `background: "transparent"`. Não escrever "white background", "solid background" nem "checkerboard" no prompt: o modelo pinta o fundo ou deixa halo.
- **Camadas:** a Flow Tool Image Extract separa fundo, objetos e texto em camadas, preenchendo o que estava escondido atrás de cada peça. Na API, 3 a 6 camadas por pedido.
- **SVG em camadas com texto editável:** só no Flow (Flow Tool SVG Editor) e na API. Tratar como rascunho: abrir num editor de vetor e conferir se o texto é texto de verdade e se os caminhos estão limpos.
- **Proporções novas no Flow:** 8:1, 4:1, 21:9, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16, 1:4 e 1:8. **4:5 agora é nativo**.
- **Estilos salvos no app do Gemini:** estilo montado com referências, cores e fontes, salvo e chamado com @menção em outras imagens, sem reescrever o prompt.

Limites de referência: o Nano Banana 3 aceita até 14 imagens de referência no Flow e na API.

### Vídeo
| Modelo | Custo no Flow (Pro) | Use quando |
|---|---|---|
| **Omni 1.2 Flash** (padrão) | 360p: 1 crédito/s · 720p: 3 créditos/s (até 10 s). De 11 a 15 s: +2 ou +6 por segundo extra. Extensão: 1 ou 3 por segundo | Quase tudo: texto, imagem ou vídeo → vídeo, edição conversando, referências, texto na tela, áudio nativo, continuar o clipe |
| **Veo 3.1 Lite** | 10 créditos (4, 6 ou 8 s, 720p) | Plano simples e barato com áudio nativo, diálogo curto |

Veo 3.1 Fast, Veo 3.1 Quality e Omni 1.1 Flash saíram do Flow em 5/12/2026: em 09/12/2026 o seletor de vídeo só tinha Omni 1.2 Flash e Veo 3.1 Lite.

Conta rápida: 1.000 créditos = cerca de 100 vídeos de 10 s em 360p, ou cerca de 33 em 720p, ou 100 de Veo Lite. O upscale de vídeo para 1080p é grátis (1 a 10 s); 4K é só do Ultra. **Créditos não acumulam** de um mês para o outro.

### Música
| Modelo / lugar | Use quando |
|---|---|
| **Lyria 3.5 no Flow Music** | Música completa (~2 a 3 min) com voz e letra, quando vai precisar editar trechos, gerar cover, separar stems ou partir de um beat próprio |
| **Lyria 3.5 no app do Gemini** ("Criar música") | Faixa completa rápida, sem edição |
| **Lyria 3 Clip** (clipe de 30 s) | Iterar estilo, jingle, vinheta, loop |
| **Trilha no Vids** | Trilha de fundo para um vídeo montado no Vids |

A letra sai no idioma do prompt: para letra em PT-BR, escreva o prompt em português. Pedidos de voz de artista específico ou de letra protegida são bloqueados.

### Áudio e voz
| Opção | Use quando |
|---|---|
| **Resumo em áudio do Notebook** | Podcast a partir de fontes, em PT-BR. Formatos: Deep Dive (conversa longa), Brief (1 voz, menos de 2 min), Critique (crítica construtiva), Debate (duas visões) |
| **Resumo em vídeo do Notebook** | Explicativo narrado em slides, em PT-BR. O formato Cinematic é só em inglês |
| **Gemini TTS (AI Studio)** | Narração, inclusive a final (padrão do usuário): 30 vozes prontas (ex.: Kore firme, Puck animada, Charon informativa, Sulafat calorosa), português suportado, estilo controlável, até 2 vozes por pedido |
| **Áudio nativo do Omni/Veo** | Som ambiente, efeitos e falas dentro da cena |

### Escuta de áudio (interpretar o que se ouve)

Eu não escuto áudio; o Gemini escuta. Ele recebe o arquivo e responde sobre o que se ouve: fala (transcrição literal, quem fala, falas sobrepostas), sons que não são fala (sirene, latido, vento, clique, aplauso), música (gênero, andamento, instrumentos, clima, estrutura, onde muda) e qualidade (ruído que atrapalha a voz, distorção, corte, volume que pula), com marcação de tempo em MM:SS. É o equivalente do Google ao Audio Understanding do GPT-6.3 Astra.

| Lugar | Use quando | Limite e custo (conferir no primeiro uso) |
|---|---|---|
| **App do Gemini** (padrão) | Escuta avulsa, revisão de áudio, referência de trilha | MP3, M4A, WAV e outros; no Pro, até ~2 h de áudio por pedido (anúncio de 2025). Conta no limite de uso do Gemini, não em créditos do Flow |
| **AI Studio** | Mapa de marcos em JSON, escolha do modelo, áudio longo | Mesmo modelo da API, com os limites da interface web do Pro |
| **API** (Modo API, cobrada à parte) | Lote ou automação no Claude Code | `gemini-3.8-flash` (14/12/2026): até 9,5 h por pedido, 32 tokens por segundo de áudio; acima de 20 MB, upload pelo Files API |

**Quando usar:**
- Revisão de áudio de tudo o que eu gero (camada 2 da Revisão de áudio).
- Referência sonora do usuário ("quero uma trilha nessa vibe"): extrair gênero, BPM, tom, instrumentos, estrutura e clima e transformar em prompt da Lyria. Descrever atributos, nunca pedir a melodia, a letra ou a voz do artista.
- Mapa de marcos de uma trilha (batidas fortes, entradas, drops, viradas de seção, fim) para o /designer ancorar cortes e animações.
- Áudio nativo de vídeo do Omni ou do Veo: fala não pedida, som que não combina com a ação, trilha que muda de um clipe para o outro.
- Pedido de escuta do /designer (material bruto, voz gravada, efeito de banco, trilha escolhida, mixagem final): seguir o pacote dele.
- Pergunta avulsa do usuário sobre um áudio ("o que é esse barulho aos 0:40?").

**Vídeo:** quando a pergunta é só sobre o som, extrair o áudio antes (`ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 audio.wav`). Quando precisa casar som e imagem (sincronia labial, som que combina com a ação), mandar o vídeo inteiro.

**Prompts** (em português, um assunto por pedido; com o trecho em MM:SS quando o problema for localizado):
- **Transcrição:** "Transcrição literal, com marcação de tempo MM:SS a cada frase e quem está falando. Não corrija nada, não resuma. Marque [inaudível] onde não der para entender."
- **Sons:** "Liste em ordem todos os sons que não são fala, em tabela: início MM:SS | fim MM:SS | som | volume (baixo, médio, alto) | certeza (alta, média, baixa)."
- **Música:** "Descreva esta música: gênero, andamento em BPM, tom, instrumentos, clima, estrutura por seção com MM:SS e os momentos de impacto (batida forte, entrada, drop, parada, final) com MM:SS."
- **Qualidade:** "Aponte, com MM:SS, onde há ruído que atrapalha a voz, distorção, clique, chiado, corte no meio de palavra, respiração exagerada, voz metálica, mudança de timbre ou de volume."
- **Comparação:** anexar os dois arquivos (ex.: bloco novo e bloco âncora) e perguntar o que muda em timbre, ritmo, volume e clima.

**Regras:**
- **Escutar não é gerar:** não gasta créditos do Flow e não passa pelo portão de aprovação nem pela pergunta de modo. Avisar em uma linha que o arquivo vai subir no Gemini. Material confidencial de trabalho ou de cliente só com o ok do usuário (regra de ouro 5).
- **Arquivo no computador do usuário:** no app do Claude, o upload é pelo navegador, então o arquivo precisa estar no computador dele. Arquivo do ambiente de trabalho vai para Downloads (`device_commit_files`) e é anexado de lá. Se o navegador não conseguir anexar, pedir para o usuário arrastar o arquivo para a conversa do Gemini.
- **É indício, não prova.** O Gemini pode deixar passar som baixo ou fala sobreposta e errar o tempo em um ou dois segundos. Tempo que vai comandar corte ou animação é conferido na medição local antes de valer (silêncio e pico com ffmpeg, palavra com o Whisper do /designer, batida com o `marcos.py` do /designer). Resposta vaga: perguntar de novo sobre um trecho curto.
- **Sem escuta, sem descrição:** som que não passou pelo Gemini não é descrito.
- **Entrega:** relatório em `escuta/{arquivo}.md` (tabela com MM:SS) e, para mapa de marcos, `escuta/{arquivo}_marcos.json` (`[{"t": 8.0, "tipo": "drop", "nota": "..."}]`, tempo em segundos). O que não foi conferido localmente vai marcado "segundo a escuta". Escuta não entra na planilha de Registro (não é peça gerada).
- Naturalidade, emoção, sotaque e se a trilha "combina" continuam com o usuário.

## Formatos de entrega

| Uso | Proporção | Tamanho final | Gerar em | Observação |
|---|---|---|---|---|
| Feed do Instagram (retrato) | 4:5 | 1080 × 1350 | 4:5 no Flow; 3:4 e recortar no app do Gemini | A grade do perfil mostra a imagem em 3:4: o essencial fica no centro |
| Feed quadrado / LinkedIn | 1:1 | 1080 × 1080 | 1:1 | |
| Carrossel | 4:5, todos os cards iguais | 1080 × 1350 | 4:5 no Flow; 3:4 e recortar no app do Gemini | Mesma proporção, margens e estilo em todos os cards |
| Story, Reels, TikTok, Shorts | 9:16 | 1080 × 1920 | 9:16 | A interface cobre cerca de 14% do topo e 20% da base (aproximação): sem texto nem rosto ali |
| Miniatura do YouTube | 16:9 | 1280 × 720 | 16:9 | O texto tem que ser legível em tamanho de celular |
| Link compartilhado (LinkedIn, site) | 1,91:1 | 1200 × 628 | 16:9 e recortar | |

Recorte e prévia com `recortar()` e `previa_celular()` (seção Ferramentas de pós-produção). Se o texto não dá para ler na prévia de 360 px, a peça reprova.

## Workflow

### 0. Pré-voo
1. Descobrir o ambiente: app do Claude ou Claude Code (seções no fim).
2. Abrir a ferramenta e confirmar o login. Se aparecer "Fazer login" ou "Cadastre-se", pedir para o usuário entrar. O Flow Music tem cadastro separado em www.flowmusic.app.
3. Checar o saldo: créditos do Flow no avatar do perfil; limites do Gemini em Configurações > Limites de uso.

### 1. Briefing
Perguntar só o que faltar e que mude o resultado (no máximo 4 perguntas, de preferência em um único card de perguntas):
- **Objetivo e canal:** onde a peça vai rodar (Reels, feed, YouTube, apresentação, impresso).
- **Formato:** proporção (9:16, 1:1, 4:5, 16:9), duração, resolução.
- **Marca e estilo:** design system existente (se houver, usar /designer), referências visuais, paleta, tipografia.
- **Texto na peça:** texto exato, em PT-BR, revisado (se precisar escrever, usar /redator).
- **Áudio:** trilha, narração, diálogo ou silêncio. Se tiver trilha para vídeo, perguntar também: duração exata em segundos, momentos que a música precisa marcar (ex.: "o produto aparece no segundo 8"), se precisa repetir em loop e se vai ter narração por cima (aí a trilha é instrumental).
- **Quantidade e orçamento:** número de variações e teto de créditos.

Se o pedido já estiver claro, não perguntar: declarar a suposição em uma linha e seguir.

**Pedido vindo do /designer:** o designer chama o /gerador em lotes, em pontos fixos do fluxo dele: imagens depois da direção escolhida; no motion, narração e imagens das telas logo depois do roteiro, trilha antes da animação e takes depois do vídeo montado em rascunho; na edição de vídeo, b-roll e trilha depois do corte aprovado. Cada lote chega com o pacote do designer (IDs `INS-xx`, nomes de arquivo, tamanho, duração e folga, blocos da direção de geração): não perguntar de novo o que o pacote responde. O modo de trabalho que o usuário escolheu no designer vale aqui, e o portão de aprovação (plano + créditos) continua a cada lote. Sem texto dentro da imagem ou do vídeo, a menos que o pacote peça: o texto fica no HTML do designer. Se o pacote pedir objeto recortado (produto, personagem, ícone), entregar PNG transparente gerado pelo Nano Banana 3 (Extrair ou Sticker Maker) em vez de recortar na mão; se pedir a peça em partes, entregar as camadas (Image Extract) ou o SVG (SVG Editor), um arquivo por camada. Entregar com o nome do ID (`INS-03_...`).

**Pedido de escuta do /designer** (arquivo + perguntas + formato de volta): não gera nada. Seguir a seção "Escuta de áudio", sem portão de créditos, e devolver `escuta/{arquivo}.md` (e `_marcos.json` quando pedir).

### 2. Roteamento
Escolher ferramenta, modelo e configuração, com uma linha de justificativa. Regras:
- Peça única e rápida → app do Gemini. Série, consistência ou controle de custo → Flow.
- Recorte, camadas ou vetor (sticker, ícone, produto sem fundo, peça para o /designer animar ou reeditar) → Flow com Nano Banana 3 e a Flow Tool certa (ver "Flow Tools do Nano Banana 3" no Mapa das interfaces). SVG só sai no Flow e na API.
- Personagem, pet ou produto recorrente → **ficha de personagem**:
  - 3 a 5 imagens de referência (frente, perfil, corpo inteiro, fundo neutro). Para pet ou produto real, partir de fotos reais. O Nano Banana 3 aceita até 14 referências por pedido: sobra espaço para referências de estilo e de cenário junto com a ficha.
  - Uma descrição curta e fixa em inglês, colada igual em todo prompt (ex.: "black-and-white tuxedo cat: black back and head, white muzzle, chest and paws").
  - Guardar em `Gerações/_referencias/<nome>/` no Drive (no Claude Code, `gerador/_referencias/<nome>/` na pasta do projeto).
  - No Flow, criar o personagem em **Personagens** e usar em **Elementos**.
- **Vídeo começa pela imagem (padrão):** gerar uma imagem-chave por plano no Nano Banana (0 crédito no Flow), revisar pelas regras de imagem e pelo revisor de lógica (6b) e mostrar ao usuário. Só depois da aprovação, animar em **Frames**: só o primeiro quadro, ou primeiro e último para forçar uma mudança de enquadramento. Ao animar, descrever a ação e a câmera com clareza, porque imagem animada tende a mexer pouco.
- **Exceção, direto do texto:** câmera muito livre (voo pela cidade, volta de 360° no personagem), muita ação ou vários personagens entrando e saindo, ou exploração rápida sem visual definido. No roteiro de planos, marcar o plano como exceção e dizer por quê.
- Precisa de vários planos → gerar plano a plano, ou usar timecodes no prompt (`[0-3s] ...`).

### 3. Prompts
- Escrever o prompt de imagem e vídeo **em inglês** (o Flow recomenda; o Omni só tem suporte completo em inglês). Texto que aparece na peça vai **entre aspas, em PT-BR**.
- Prompt de música com letra: em português.
- Preparar 2 ou 3 variantes com ângulos realmente diferentes, não sinônimos.
- Templates:

**Imagem (Nano Banana):** `[Sujeito] + [Ação] + [Local/contexto] + [Composição] + [Estilo]`, com luz, lente e material específicos. Descrever o que quer, não o que não quer ("empty street", não "no cars"). Começar edição com verbo forte ("Remove...", "Replace...", "Place...") e dizer o que deve ficar igual. Com o Nano Banana 3: cores da marca em hex ("navy #1B2A4A") e fonte pelo nome ("headline in Montserrat ExtraBold"); para fundo transparente, descrever só o objeto, sem nenhuma palavra sobre o fundo.
> Ex.: *Flat-lay of a navy ceramic coffee mug on light oak, soft morning window light from camera-left, top-down shot, generous negative space on the right for text, minimal Scandinavian editorial style. Headline text "Bom dia começa aqui" in bold white sans-serif, top right.*

**Vídeo (Omni 1.2 Flash):** enquadramento e movimento + estilo + luz + local + ação. Pode ser menos prescritivo que no Veo: descreva o objetivo e deixe o modelo completar.
- Para um plano único: "one continuous shot, no scene cuts".
- Câmera: "static / locked off", "push in", "dolly zoom", "handheld smartphone".
- Som: descreva a trilha e o ambiente; para tirar algo, use negativa simples ("No dialogue.").
- Tempo: "After 3 seconds..." ou `[0-3s]`.
- Texto na tela: escreva a frase exata.
- Edição: pedido curto + "Keep everything else the same."
- Extensão: até 40 s no total.

**Vídeo (Veo 3.1):** `[Câmera] + [Sujeito] + [Ação] + [Contexto] + [Estilo e ambiência]`. Fala entre aspas (`A woman says, "Vamos nessa."`), `SFX: ...`, `Ambient noise: ...`. Timecodes no formato `[00:00-00:02] ...` para vários planos.

**Workflow de vídeo (padrão: imagem primeiro, depois animar):**
1. **Roteiro de planos**, em tabela: `# | duração | origem (imagem-chave ou texto) | enquadramento e câmera | ação | áudio | transição`. Planos de 4 a 8 s (o Omni vai até 10 s, ou 15 s no Pro; o Veo faz 4, 6 ou 8 s).
2. **Bloco de continuidade:** um parágrafo fixo, colado igual em todos os prompts (de imagem e de vídeo), com personagem (ficha), roupa, local, hora do dia e luz, paleta e lente. De um plano para o outro, muda só a ação e a câmera.
3. **Imagens-chave:** uma por plano no Nano Banana, já no formato final (9:16 para Reels). Revisar como imagem: composição, anatomia, texto, área segura. **Este é o portão de aprovação principal**: o usuário aprova o visual de cada plano aqui, de graça.
4. **Animar:** cada imagem aprovada vira o primeiro quadro em **Frames** (Omni 1.2 Flash, 360p). O prompt de animação descreve só o movimento: ação, câmera e som. Para dois planos que se ligam, usar o último quadro do anterior como primeiro do próximo, ou estender o clipe no Omni.
5. **Montar e revisar** a sequência em 360p (revisão quadro a quadro) e só então gerar em 720p os planos aprovados.

**Música (Lyria):** gênero + BPM + tom + instrumentos + clima + estrutura com tags (`[Verse] [Chorus] [Bridge]`) + duração. Letra própria em bloco separado das instruções musicais. Para instrumental: "instrumental only, no vocals".

**Trilha para vídeo:**
- Pedir uma duração um pouco maior que a do vídeo; depois cortar e fazer fade-out de 1 a 2 s.
- Com narração: instrumental, sem vocais, arranjo simples na região da voz (sem sintetizador ou sopro alto em primeiro plano). Abaixar a trilha quando a voz entra (ducking, comando em Ferramentas de pós-produção). Volume final do vídeo: −14 LUFS.
- Loop: pedir "seamless loop, same chord at start and end" e conferir a emenda.
- Marcos do vídeo (ex.: produto aparece no segundo 8) vão no prompt com timestamp.

**Voz (Gemini TTS):** o texto é lido literalmente, então o roteiro precisa ser preparado antes.
- **Nunca mandar o roteiro inteiro de uma vez.** Quebrar em blocos e fazer um pedido por bloco:
  - 1 parágrafo por bloco, de 2 a 4 frases, até uns 400 caracteres (uns 20 a 25 s de fala). É regra da casa, não limite oficial: o Google não publica limite, mas recomenda turnos curtos.
  - Frases de até ~20 palavras; oração longa vira duas frases.
  - Cortar sempre no fim de uma frase.
  - Para estimar a duração: ~150 palavras por minuto em PT-BR.
- **Escrever para o ouvido:**
  - Números, datas e valores por extenso ("R$ 19,90" → "dezenove e noventa"; "26/11" → "vinte e seis de novembro").
  - Abreviações expandidas ("Sr." → "senhor", "km" → "quilômetros", "3x" → "três vezes").
  - Siglas escritas como devem soar: soletrada com hífens ("I-A") ou como palavra ("ONU").
  - Nome próprio ou estrangeirismo que o modelo erra: grafia fonética ("Lyria" → "Lí-ria").
  - Tirar emojis, markdown, parênteses, barras, URLs e hashtags.
- **Pontuação é direção:** vírgula = pausa curta, ponto = pausa, reticências ou travessão = hesitação. Tags de pausa e reação em inglês entre `< >`, mesmo com texto em português (`<short pause>`, `<laugh>`, `<sigh>`). Nada de tags de efeito sonoro.
- **Direção curta e igual em todos os blocos:** o tom vai no campo de estilo ("tom caloroso, ritmo calmo") e é o mesmo texto em todos os blocos. Segundo o Google, descrição longa de personagem a cada pedido é a causa mais comum de a voz mudar no meio. Mesma voz, mesmo modelo e mesmo texto de estilo do começo ao fim.
- **No portão de aprovação:** mostrar o roteiro já quebrado em blocos numerados, com a duração estimada de cada bloco e do total.
- **Teste primeiro:** gerar só o bloco 1, revisar, e só então o resto.
- **Arquivos:** `narracao_01.wav`, `narracao_02.wav`... Se um bloco falhar, refazer só ele. Pedido do /designer: usar os nomes da lista de blocos dele (`01_gancho`...) e entregar os blocos **separados**, sem juntar: a montagem e o tempo de cada palavra ficam com o `narracao.py` do designer.
- **Montagem (pedido avulso, fora do designer):** todos os blocos em WAV no mesmo formato, juntar com 0,3 s de pausa e normalizar o volume. Referência: −16 LUFS para podcast, −14 LUFS para vídeo de rede social, pico máximo −1,5 dB.

```bash
ffmpeg -f lavfi -t 0.3 -i anullsrc=r=24000:cl=mono pausa.wav
# lista.txt: file 'narracao_01.wav' / file 'pausa.wav' / file 'narracao_02.wav' ...
ffmpeg -f concat -safe 0 -i lista.txt -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 narracao_final.wav
```

### 4. Portão de aprovação
Apresentar uma tabela e esperar o ok:

| # | Peça | Ferramenta | Modelo / config | Créditos estimados | Prompt |
|---|---|---|---|---|---|

Somar o total do lote e o saldo restante depois dele. Para vídeo, o orçamento inclui:
- imagens-chave: 0 crédito no Flow (no app do Gemini, contam só no limite diário);
- animação em 360p de todos os planos + final em 720p dos aprovados + **30% de margem para refação**;
- se o lote passar de 30% do saldo do mês, avisar antes e sugerir onde cortar (menos variações, planos mais curtos, Veo Lite em vez de Omni em 720p);
- nunca passar do teto que o usuário aprovou; ao chegar a 80% dele, parar e mostrar o que falta.

### 5. Geração
- Antes de clicar em gerar, ler na interface "A geração vai usar N créditos". Se o número passar mais de 20% da estimativa, parar e avisar.
- Gerar o rascunho, mostrar, e só então gerar o final.
- Guardar no registro o nome do projeto, o modelo e a configuração usada.

### 6. Revisão (obrigatória antes de entregar)
Avaliar cada peça de 1 a 5:

| Critério | O que olhar |
|---|---|
| Aderência ao briefing | Objetivo, canal, mensagem |
| Qualidade técnica | Anatomia (mãos, rostos), física, morphing, cortes indesejados, artefatos, nitidez |
| Texto e marca | Ortografia PT-BR letra por letra, acentos, tipografia, cores, logo correto |
| Consistência | Personagem, produto e estilo iguais entre peças e planos |
| Áudio | Ver "Revisão de áudio" abaixo: palavras puladas ou inventadas, pronúncia, cortes, volume, emendas, sincronia labial |
| Formato | Proporção, duração, resolução, legibilidade no celular |

**Bloqueantes** (reprovam a peça mesmo com média alta): erro de português, marca ou logo errado, pessoa real ou propriedade intelectual de terceiros, anatomia grotesca, corte em plano que deveria ser contínuo, fala inventada, formato errado.

**Decisão:** aprovar (tudo ≥ 4, sem bloqueante) · iterar · regenerar · trocar de modelo.

**Escada de iteração** (do mais barato ao mais caro):
1. Edição pontual: em imagem no Flow, pelo editor (Selecionar o objeto > Editar, Cor ou Remover), que não mexe no resto da cena; fora do Flow, por conversa ("keep everything else the same").
2. Ajustar o prompt, mudando uma variável por vez.
3. Mudar a configuração (resolução, duração, referências).
4. Trocar o modelo.
5. Mudar a abordagem (gerar keyframe no Nano Banana e usar Frames; criar Personagem).

Depois do segundo filtro (6b), mostrar ao usuário a peça e a nota. A decisão final é dele.

#### Revisão de áudio (voz, música, resumo do Notebook, áudio de vídeo)
Eu não escuto áudio: quem escuta é o Gemini (seção "Escuta de áudio"). A revisão tem três camadas, e a última é sempre do usuário.

**1. Checagem técnica**, quando o arquivo estiver acessível (pasta conectada no app do Claude ou pasta local no Claude Code):

```bash
ffmpeg -hide_banner -nostats -i bloco.wav -af "silencedetect=noise=-40dB:d=1.5,ebur128=peak=true" -f null - 2>&1 | grep -E "silence_(start|end)|^\s+I:|^\s+Peak:"
ffprobe -v error -show_entries format=duration -of csv=p=0 bloco.wav
ffmpeg -hide_banner -nostats -sseof -0.15 -i bloco.wav -af volumedetect -f null - 2>&1 | grep mean_volume
```

| Sinal | Suspeita |
|---|---|
| Duração 25% acima da estimada | Repetição ou trecho inventado |
| Duração 25% abaixo da estimada | Palavra pulada ou corte |
| Silêncio de mais de 1,5 s no meio | Travou ou pulou trecho |
| Pico acima de −1 dBFS | Distorção (clipping) |
| Volume integrado diferente entre blocos (mais de 2 LU) | A emenda vai pular de volume |
| Volume médio dos últimos 0,15 s acima de −35 dB | Corte no meio da palavra |

**2. Escuta do Gemini** (seção "Escuta de áudio"): dois pedidos, a transcrição literal e a qualidade (em voz por blocos, anexar também o bloco 1 aprovado como âncora e pedir a comparação). Comparar a transcrição com o roteiro ou a letra e procurar:
- palavra pulada, repetida, trocada ou inventada;
- número, sigla ou nome lido errado;
- tag ou instrução lida em voz alta;
- trecho em outro idioma ou com sotaque de Portugal;
- no pedido de qualidade e na comparação: chiado, clique, respiração exagerada, voz metálica, mudança de timbre ou de volume entre blocos.

**3. Escuta do usuário:** entregar a lista de trechos suspeitos com minuto e segundo, dizendo quais vieram da medição e quais da escuta do Gemini. Naturalidade, emoção, ritmo e sotaque só ele julga com certeza, e o que o Gemini não apontou não está garantido.

**Artefatos por tipo:**
- **Voz:** tudo acima, mais mudança de timbre, velocidade ou volume entre blocos, e pausa estranha no meio da frase.
- **Música (Lyria):** letra embolada ou com palavras inventadas (comparar com a letra pedida), voz metálica, sílabas cortadas, final abrupto, mudança brusca de andamento. Corrigir com Replace só no trecho.
- **Resumo em áudio do Notebook:** fato errado ou inventado (conferir contra as fontes), nome pronunciado errado, conversa que foge do tema. Não dá para editar: regerar com uma instrução de foco.
- **Áudio nativo de vídeo:** fala não pedida, boca fora de sincronia, trilha que muda de um clipe para o outro.

**Bloqueantes de áudio:** palavra errada, pulada ou inventada; nome ou número errado; corte no meio da palavra; voz que muda entre blocos; distorção.

**Correção:** refazer só o bloco ou trecho → se a pronúncia insistir, reescrever o trecho foneticamente → trocar de voz só em último caso, porque obriga a refazer todos os blocos.

#### Revisão de vídeo (quadro a quadro)
Screenshot do player não basta. Com o arquivo baixado:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:format=duration -of default=nw=1 plano.mp4
ffmpeg -i plano.mp4 -vf "fps=2,scale=320:-1,tile=4x4" folha_%02d.jpg     # 2 quadros por segundo, 16 por folha
ffmpeg -hide_banner -nostats -i plano.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"   # cortes
ffmpeg -sseof -0.1 -i plano.mp4 -frames:v 1 -update 1 ultimo_quadro.png  # emenda com o próximo plano
```

- Abrir as folhas com Read e procurar: rosto ou corpo que se deforma (morphing), mão ou membro a mais, objeto que some ou aparece, texto que embaralha, luz piscando, roupa ou cor que muda.
- Comparar o primeiro quadro do vídeo com a imagem-chave aprovada: tem que ser a mesma imagem.
- Movimento: se o plano ficou parado demais, reforçar a ação e a câmera no prompt, ou usar primeiro e último quadro.
- A detecção de cortes não pode acusar corte num plano que deveria ser contínuo.
- Comparar o último quadro de cada plano com o primeiro do seguinte.
- O áudio do vídeo passa pela Revisão de áudio.
- Anotar cada problema com o segundo exato.

#### Revisão de imagem
- **Texto:** conferir com OCR (`conferir_texto()`); qualquer diferença, inclusive acento, reprova. Depois conferir a olho, porque o OCR erra em fonte decorada.
- **Celular:** abrir a prévia de 360 px (`previa_celular()`). No story, nada importante nas faixas vermelhas.
- **Recorte:** depois de recortar para o formato final, conferir se nada importante saiu (cabeça, orelha, texto, logo).
- **PNG transparente:** rodar `conferir_transparencia()` e abrir as duas prévias (fundo claro e escuro) com Read. Reprova: sem canal alfa, cantos que deveriam estar vazios e não estão, halo claro na prévia escura ou sombra escura na prévia clara.
- **Camadas:** empilhar as camadas na ordem e comparar com a imagem original: nada pode ter mudado de lugar ou de tamanho, e o fundo precisa estar preenchido onde o objeto saiu.
- **SVG:** abrir num editor de vetor ou renderizar para PNG e conferir se o texto continua texto (não virou contorno), se a fonte é a pedida e se não há caminhos soltos ou fora da prancheta.

#### 6b. Segundo filtro: revisor de lógica (imagem e vídeo)

A revisão acima é minha, e eu estou focado no objetivo da peça: enquanto ajusto o que o usuário pediu, deixo passar o que não faz sentido na cena (um relógio do tamanho de um prato; linhas de "apitando" num relógio que a cena diz estar desligado). Por isso, **toda imagem e todo vídeo, antes de ir para o usuário, passa por um revisor independente** que olha só uma coisa: erros de lógica. Ele não vê prompts, tentativas anteriores nem o meu raciocínio; vê a peça, a cena aprovada e as referências.

- **Quando:** depois da minha revisão (passo 6), em toda versão que vai ser mostrada ao usuário: imagem-chave, imagem final, rascunho e final de vídeo. Pegar o erro na imagem-chave é o mais barato: evita pagar créditos para animar um quadro errado. Áudio não passa por este revisor (continua com a Revisão de áudio). No modo "só prompts", só quando o usuário mandar as peças que gerou.
- **Arquivos:** a peça no tamanho real e a prévia de 360 px (`previa_celular()`). Antes do download (imagem-chave no Flow), uma captura de tela da imagem aberta no maior tamanho possível, nunca a miniatura da grade. Vídeo: as folhas de quadros, o primeiro e o último quadro e a imagem-chave aprovada (comandos da Revisão de vídeo). Referências da ficha de personagem, quando houver.
- **Cena aprovada:** o que deve aparecer, em que estado, em que lugar e momento, em português, tirada do roteiro de planos ou da tabela do portão. Não mande o prompt técnico.
- **Como chamar:** ferramenta de subagente da sessão (Agent ou Task, tipo de uso geral, em primeiro plano), com o prompt abaixo inteiro e só os campos entre chaves preenchidos. Uma chamada só por versão. Salve o parecer em `revisao/pareceres/{peça}.md`.
- **Ajustes:** aplique o que ele pedir pela escada de iteração, começando pelo degrau que ele indicou. Edição pontual de imagem no Nano Banana (0 crédito no Flow) vai direto. O que gasta créditos só entra se couber no orçamento aprovado no portão (a margem de 30% para refação); se não couber, pare e pergunte ao usuário.
- **Passagem única:** o revisor olha cada versão uma vez só; **não o chame de novo** para a mesma versão. Aplicados os ajustes, eu mesmo confiro a versão corrigida: regras de imagem ou vídeo do passo 6 e, com o inventário do prompt, a região ajustada e o entorno (em vídeo, os planos refeitos e as emendas com os vizinhos), para ver se o ajuste resolveu e não criou outro erro. A versão seguinte do fluxo (por exemplo, o vídeo animado a partir da imagem-chave) tem a sua própria revisão única.
- **Discordou?** Se o "erro" é intencional na cena aprovada (um relógio gigante numa peça surreal), não ajuste: registre como contestado, com o motivo.
- **Ao mostrar ao usuário:** uma linha `Revisão de lógica: aprovada` (ou `2 ajustes feitos: relógio reduzido; tela do relógio apagada`), mais `Pendências:` quando um ajuste não resolver ou não couber no orçamento e `Contestações:` quando houver.
- **Sem ferramenta de subagente:** faça o método do prompt você mesmo, numa passada separada, começando pelo inventário, e diga que foi autorrevisão.

```text
Você é um revisor de coerência visual e não participou da geração destas peças. O agente que gerou já conferiu qualidade técnica, texto e formato, mas estava focado no objetivo principal e pode ter deixado passar detalhes que não fazem sentido na cena. Seu trabalho é só este: achar erros de lógica (o que não poderia existir, ou não poderia estar assim, naquela situação) e dizer como ajustar.

# O que a peça deveria mostrar
- Pedido do usuário: {PEDIDO}
- Cena aprovada (o que aparece, em que estado, em que lugar e momento): {CENA}
- Texto que aparece na peça: {TEXTO ou "nenhum"}
- Referências de personagem, pet ou produto: {CAMINHOS_DAS_REFERENCIAS ou "nenhuma"}
- Formato e uso: {FORMATO}

# Arquivos
- Peças no tamanho real: {CAMINHOS}
- Prévias no tamanho de exibição (360 px): {CAMINHOS}
- Vídeo (folhas de quadros a 2 por segundo, primeiro e último quadro, imagem-chave aprovada): {CAMINHOS ou "não se aplica"}

# Passagem única
Esta é a única revisão desta versão: não haverá rodada de conferência depois. O agente aplica uma vez os ajustes que você pedir e mostra ao usuário; o que você não apontar agora chega ao usuário. Por isso:
- Faça o inventário completo de todas as peças (e, no vídeo, de todas as folhas de quadros), sem amostragem, e passe por cada critério L1 a L9 em cada uma.
- Antes de responder, faça uma segunda varredura só atrás do que a primeira deixou passar: bordas, fundo, reflexos, mãos e patas, mostradores e textos pequenos, os últimos segundos do vídeo.
- Entregue a lista completa de uma vez. Não guarde defeito para depois.
- Atenção não é severidade: os níveis continuam os de baixo, e aprovar sem BLOQUEANTE nem GRAVE continua legítimo.

# Método, nesta ordem
1. Inventário. Antes de julgar, descreva para você, região por região numa grade 3×3, tudo o que aparece: objetos, pessoas, animais, textos e luz, cada um com tamanho aproximado e estado (ligado ou desligado, aberto ou fechado, cheio ou vazio, molhado ou seco, aceso ou apagado). Comece pelas bordas e pelo fundo, não pelo elemento principal: o erro que escapou costuma estar onde ninguém estava olhando.
2. Confronto. Compare o inventário com a cena aprovada e com o bom senso físico, item por item, com os critérios abaixo.
3. Prévia. Confira na prévia de 360 px o que um espectador comum perceberia.

# Critérios
L1. Escala e proporção: tamanhos compatíveis entre si e com o ambiente. Compare com o que tem tamanho conhecido (mão, rosto, porta, mesa, celular). Relógio de pulso do tamanho de um prato, xícara maior que uma cabeça = erro.
L2. Estado e contexto: o estado de cada coisa combina com a cena. Relógio desligado não tem linhas de vibração nem tela acesa; bebida gelada não solta vapor; noite não tem sombra dura de sol; quem acabou de sair da chuva não está seco.
L3. Física: sombras e reflexos coerentes com a fonte de luz; nada flutua sem apoio; líquidos obedecem à gravidade; perspectiva coerente; a mão que segura encosta no objeto.
L4. Contagem e partes: dedos, patas, pernas de móvel, rodas, botões; nada duplicado, nada fundido (mão que vira xícara).
L5. Função: objetos montados e usados do jeito que funcionam: celular com a tela virada para quem usa, ponteiros e números possíveis no relógio, teclado plausível, cabo ligado a algo, bicicleta com corrente.
L6. Texto no cenário: placas, rótulos, telas e mostradores sem texto embaralhado ou em idioma que não faz sentido no lugar.
L7. Cena e lugar: tudo o que a cena aprovada pede está lá; nada que não foi pedido muda o sentido; época, país e cultura coerentes (tomada, placa de carro, rua e objetos de onde a cena se passa).
L8. Consistência: personagem, pet e produto iguais às referências (cor, marcas, proporções); roupa, cenário e luz iguais entre peças e planos; no vídeo, o primeiro quadro é a imagem-chave aprovada.
L9. Vídeo no tempo: nada some ou aparece sem motivo; nada se deforma entre quadros; ação possível (o copo não enche sozinho, os pés não deslizam); direção do olhar e do movimento coerente entre planos; corte só onde a cena prevê corte. Anote o segundo.

# Níveis
- BLOQUEANTE: erro que o público percebe na prévia, ou que contradiz a cena aprovada (estado errado do objeto principal, escala absurda, personagem diferente da referência, contagem errada em elemento em destaque).
- GRAVE: erro visível no tamanho real, em segundo plano, que um espectador atento notaria.
- MODERADO: só aparece com zoom.
- SUGESTÃO: não é erro de lógica (gosto, composição).

# Como pedir o ajuste
Para cada defeito, indique o degrau mais barato que resolve:
1. Edição pontual: diga qual objeto selecionar no editor e escreva a instrução pronta, em inglês, terminando com "keep everything else the same".
2. Ajuste de prompt: qual variável mudar.
3. Mudança de configuração. 4. Troca de modelo. 5. Mudança de abordagem.
Uma instrução por defeito; junte ajustes só quando forem no mesmo objeto.

# Regras
1. Aprovar é um resultado legítimo. Sem BLOQUEANTE nem GRAVE, aprove. Não invente defeitos.
2. Todo defeito tem evidência: a peça, a região ("terço superior direito") ou o segundo do vídeo, e o que está errado.
3. Fora do seu escopo: estética, composição, o texto principal da peça (já conferido por OCR), formato e áudio.
4. Ninguém vai conferir o ajuste com você depois: escreva cada instrução específica o bastante para resolver de primeira (o objeto, a região e o tamanho ou estado certo) e avise quando ela puder mexer em outra parte da cena.
5. Se algo pode ser intencional (um relógio gigante numa cena surreal), aponte como GRAVE e pergunte "isso é intencional?"; o agente confere com a cena aprovada.

# Formato da resposta (exato)
VEREDITO: APROVADO | AJUSTAR
RESUMO: <1 a 2 frases>

INVENTÁRIO (curto)
- <peça>: <objetos principais com tamanho e estado, em uma linha>

DEFEITOS
[B1] BLOQUEANTE · L<n> · <peça> · <região ou segundo>
  Problema: <o que não faz sentido>
  Ajuste (degrau <n>): <instrução pronta>
[G1] GRAVE · …
[M1] MODERADO · …
[S1] SUGESTÃO · …

FORA DO MEU ALCANCE
- <o que não deu para avaliar, ou "nada">
```

### 7. Entrega
- **Destino:**
  - **App do Claude (chat):** Google Drive, **Meu Drive › Geral › Gerações** (buscar a pasta "Gerações" dentro de "Geral"; se não existir, criar). Uma subpasta por projeto, `AAAA-MM-DD_projeto`, com os finais na raiz dela e os brutos em `brutos/`.
  - **Claude Code:** na pasta do projeto aberta, em `gerador/AAAA-MM-DD_projeto/` (brutos em `brutos/`).
- **Caminho no app do Claude:**
  1. Baixar pelo botão de download da ferramenta, pedindo permissão arquivo por arquivo. O arquivo cai em Downloads, no computador do usuário.
  2. Pedir acesso à pasta Downloads uma vez por sessão (`device_request_folder_access`) e trazer o arquivo para o ambiente de trabalho (`device_stage_files`).
  3. Recortar, montar, mixar e revisar aqui (Ferramentas de pós-produção).
  4. Subir para o Drive com `create_file`: `parentId` da subpasta, `contentMimeType` certo (`image/png`, `image/jpeg`, `video/mp4`, `audio/wav`, `audio/mpeg`), `disableConversionToGoogleType: true` e o conteúdo como referência de arquivo (`sha256:<hash do sha256sum>:<caminho absoluto>`), sem digitar base64. O final sobe primeiro, os brutos depois.
  5. Mandar o final também no chat (SendUserFile), com o link da pasta.
- **Nome:** `AAAA-MM-DD_projeto_peça_modelo_v01.ext` (ex.: `2026-11-26_cafeteria_caixa_nb2_v01_4x5.jpg`).
- Avisar que tudo sai com marca d'água invisível SynthID (e C2PA em imagem e Omni). Em publicação, seguir as regras de rótulo de IA da plataforma.
- Uso comercial: o Flow Music concede direitos comerciais. Para o resto, conferir os termos vigentes antes de uso pago ou em cliente.
- Para adaptar formato no Flow: ferramentas "Video Resizer" (proporção) e "Type Overlays" (texto animado).

### 8. Registro e avaliação de modelos
Planilha **Gerador — Registro** (aba `Registro`, na pasta Gerações; se não existir, criar com as colunas abaixo). Uma linha por peça gerada, inclusive as reprovadas. Colunas A a R:
`Data | Projeto | Peça | Ferramenta | Modelo | Configuração | Créditos do Flow | Resumo do prompt | Aderência | Qualidade técnica | Texto e marca | Consistência | Áudio | Formato | Média | Decisão | Aprendizado | Arquivo final`
- Ler `Registro!A:R` antes e escrever na primeira linha vazia. Nota que não se aplica fica vazia.
- A coluna Média é fórmula. A planilha está em português, então o separador é `;`: `=IF(COUNT(I5:N5)=0;"";AVERAGE(I5:N5))`. Com vírgula dá `#ERROR!`.
- Arquivo final: link do arquivo no Drive.
- Em vídeo, anotar no Aprendizado se o plano veio de imagem-chave ou de texto, para comparar os dois caminhos com o tempo.
- Anotar no Aprendizado os erros de lógica que o revisor pegou ("Nano Banana 2.1: errou a escala do relógio"), para ver com o tempo quais modelos erram o quê.
- No Claude Code sem o conector do Sheets: `gerador-log.csv` na pasta do projeto, mesmas colunas.

A cada 10 peças, ou quando o usuário pedir, resumir o que funcionou com cada modelo e propor ajustes nesta tabela de roteamento.

## Receitas prontas

- **Post ou carrossel:** Nano Banana 3 ×4 em 4:5, 1k, raciocínio Baixo (exploração) → escolher → 2k, raciocínio Alto, com o texto exato, cores em hex e fonte pelo nome → ajustes pelo editor (selecionar o objeto) → redimensionar para 1080 × 1350 → OCR e prévia de celular → Drive.
- **Sticker, ícone ou produto sem fundo:** Nano Banana 3 no Flow, prompt só do objeto → Extrair no editor (ou Sticker Maker) → baixar PNG → `conferir_transparencia()` → Drive.
- **Peça editável para o /designer:** gerar a peça → Image Extract (camadas: fundo, objetos, texto) ou SVG Editor (vetor com texto editável) → conferir camadas ou SVG (Revisão de imagem) → entregar um arquivo por camada com o ID do pacote.
- **Reels 9:16:** roteiro de planos + bloco de continuidade → imagem-chave 9:16 por plano no Nano Banana (0 crédito) → aprovação do usuário → animar em Frames com Omni 1.2 Flash em 360p → montar e revisar quadro a quadro → 720p dos aprovados → trilha (Flow Music ou Lyria Clip) → narração em blocos no Gemini TTS → ducking e −14 LUFS → Drive.
- **Personagem consistente:** ficha (referências + descrição fixa) em `Gerações/_referencias/<nome>/` → Personagens no Flow → usar em Elementos em todas as cenas.
- **Jingle ou vinheta:** Lyria Clip 30 s, 3 estilos → escolher → Lyria 3.5 no Flow Music → Replace só no trecho ruim → exportar stems.
- **Trilha a partir de referência:** escuta da referência (prompt Música) → atributos em prompt da Lyria, sem citar artista nem melodia → Lyria Clip 30 s, 3 variações → escolher → faixa completa no Flow Music → escuta de qualidade.
- **Mapa de marcos para edição:** escuta da trilha (prompt Música, momentos de impacto) → `escuta/{trilha}_marcos.json` → conferência com o `marcos.py` do /designer → entregar com os tempos medidos.
- **"O que tem nesse áudio?":** app do Gemini → prompts Sons e Transcrição → tabela com MM:SS, marcada "segundo a escuta".
- **Estudo ou podcast:** fontes no Gemini Notebook → resumo em áudio (Brief para revisão rápida, Debate para seminário) em PT-BR.
- **Vídeo institucional com apresentador:** roteiro (/redator) → Vids com avatar de IA + trilha Lyria.
- **Campanha a partir do site de uma marca:** Pomelli (em inglês) → revisar e traduzir com /redator.

## Mapa das interfaces (observado em 26/11/2026; imagem no Flow em 09/12/2026)

**Flow** (flow.google.com)
- Início: botão "Novo projeto" (o nome padrão é data e hora; renomear pelo ⋮ ao lado do nome). No topo ficam os links para Flow Music e Flow TV, e o selo PRO.
- Barra lateral: Todas as mídias, Personagens, Cenas, Biblioteca, Ferramentas, Criar ferramenta, Lixeira.
- Barra de prompt (embaixo):
  - **+**: anexar mídia ou referências. O menu do topo tem Enviar (do computador), Nova coleção, Criar personagem e Nova cena. O Flow **não** importa do Google Fotos: para usar foto de lá, ir pelo app do Gemini.
  - **Chip de configuração**: abas Imagem/Vídeo. No vídeo: Frames/Elementos, proporção 16:9 ou 9:16, modelo, 360p/720p, duração, ×1 a ×4 e a linha "A geração vai usar N créditos". No vídeo, os modelos são Omni 1.2 Flash e Veo 3.1 Lite. Na imagem: proporção (8:1 a 1:8, com 4:5 "Redes sociais"), modelo (Nano Banana 3, 2.1 ou 2 Lite), 1k/2k, nível de raciocínio (Baixo, Médio, Alto), ×1 a ×4.
  - **Botão faísca**: liga o Flow Agent.
  - **Seta**: gerar.
- Agente: tem configurações próprias ("Confirmar antes de gerar": manter **Sempre**; padrões de imagem e vídeo; **Memória** do projeto para regras de marca, que só devem ser adicionadas com o ok do usuário). Quando eu estiver operando, preferir o modo direto, com o agente desligado, porque o custo é previsível. O agente serve para brainstorm.
- Avisos de novidades aparecem ao abrir: avançar com a seta e clicar em "Começar".
- **Imagem aberta:** no topo, Baixar (1K original ou 2K aprimorada; 4K pede upgrade para o Ultra). Embaixo, Editar e Animar. **Editar** abre o editor (só na web): à esquerda, Selecionar e Cortar; caixa "O que você quer mudar?" para editar a imagem inteira. Com Selecionar, clicar num objeto mostra Editar, Extrair, Cor e Remover, e uma caixa de prompt só para aquele objeto. O histórico de versões fica à direita.
- **Flow Tools do Nano Banana 3** (Ferramentas > Modelos > "Nano Banana 3 tools", só na web; os recursos avançados são do Pro e do Ultra):
  - **SVG Editor:** transforma a imagem em SVG em camadas, com texto editável.
  - **Image Extract:** separa a imagem em camadas (fundo, objetos, texto).
  - **Sticker Maker:** sticker em fundo transparente.
  - **Collage:** monta colagem com recortes.
  - **Form Fill:** preenche um objeto com texto e imagens.
  - **Parallax Poster:** transforma pôster 2D em cena 2.5D (útil para motion; conferir o formato de saída no primeiro uso).
  - **Image Brush:** transforma objetos em pincéis.
  - **Blueprint Editor:** redesenha um ambiente editando a planta baixa.
  - Também úteis, na mesma tela: Mockup (aplica a imagem em ambientes), Shot Explorer (novos ângulos da cena), Style Writer (transforma moodboard em prompt de estilo), Mask Magic (edição por segmentação).

**App do Gemini** (gemini.google.com/app)
- Menu **+**: Criar imagem, Criar vídeo e Mais ferramentas (Criar música, Canvas, Deep Research, Aprendizado guiado).
- Seletor de modo no topo: Auto, Ajuda no dia a dia, Análise mais profunda.
- Criar imagem: proporções 1:1, 9:16, 3:4, 4:3 e 16:9. **Não tem 4:5**: gerar em 3:4 com sobra no topo e na base e recortar depois. O botão "Formato" escolhe entre Imagem e GIF.
- Anexar do Google Fotos: + > Mais uploads > Google Fotos. O seletor abre numa janela que só funciona com clique do usuário; pedir para ele anexar e não enviar a mensagem.
- Clicar na imagem gerada abre a tela cheia, com download e edição (Esboço, Texto). Não usar a edição sem pedido.
- Desde 08/12/2026 (Nano Banana 3, segundo o anúncio; conferir na tela no primeiro uso): editor em painel lateral com Restyle, Select, Resize e Erase, galeria de modelos e estilos, estilos salvos chamados com @menção, e até 10 imagens por pedido no Pro.
- Pode aparecer um convite para conectar Gmail, Agenda e Fotos: responder "Agora não", a menos que o usuário peça.
- Anexar áudio para escuta: + > Enviar arquivos (web) ou Arquivos (celular); MP3, M4A ou WAV (conferir o caminho no primeiro uso).

**Flow Music** (www.flowmusic.app)
- Caixa "Descreva sua música..." com + (upload), ajustes e entrada de áudio.
- Modos: Criador de vídeo, Por diversão, Artista, Produtor.
- Remix: Songs > ⋮ > Remix > Extend, Cover ou Replace.
- O link no Flow abre nova aba, que o navegador do app bloqueia: navegar direto para a URL.

## Como usar no app do Claude (Cowork)

- **Navegador:** usar o navegador integrado do app (preferido do usuário). Antes do primeiro passo, carregar a skill `built-in-browser` e as ferramentas `Claude_Browser` via ToolSearch, em lote. A alternativa é o Claude in Chrome, se o usuário pedir.
- O login do Google fica salvo no perfil do navegador integrado entre sessões. Se cair, pedir para o usuário entrar de novo.
- Antes de pedir que o usuário faça algo no navegador (login, captcha), conferir com `tabs_context` se o painel está visível. Se estiver oculto, pedir **Cmd+Shift+B** (Mac) ou **Ctrl+Shift+B** (Windows) no app do Claude.
- **Ler a página:** preferir `get_page_text`, `read_page` ou `find`. Usar screenshot para avaliar a peça gerada e para clicar por coordenada.
- **Aprovação de sites:** se a ferramenta pedir, usar `request_access` com escopo "site" para flow.google.com, gemini.google.com e flowmusic.app.
- **Conectores:** usar Google Sheets e Drive para o registro e a organização. Eles não geram mídia.
- **Mostrar e entregar:** seguir o passo 7 (Entrega): Downloads → ambiente de trabalho → revisão → Drive em Gerações → arquivo no chat.
- **Agendamento:** dá para criar uma tarefa agendada (ex.: "toda segunda, 3 propostas de post"), sempre parando no portão de aprovação.

## Como usar no Claude Code

1. **Instalar a skill:** se `/gerador` não aparecer no menu `/`, copiar este arquivo para `~/.claude/skills/gerador/SKILL.md` (pessoal, vale em todos os projetos) ou para `.claude/skills/gerador/SKILL.md` (só no projeto).
2. **Navegador:** instalar a extensão Claude in Chrome (Chrome ou Edge), entrar no Google nesse Chrome e iniciar com `claude --chrome`. Usar `/chrome` para ver o status, reconectar ou deixar "Enabled by default". O Claude Code pausa em login e captcha para o usuário resolver.
3. **Fluxo:** o mesmo deste documento. Os downloads caem na pasta de downloads do Chrome; mover para `gerador/AAAA-MM-DD_projeto/` dentro da pasta do projeto, rodar ali as Ferramentas de pós-produção (precisa de ffmpeg, Python com Pillow e `tesseract` com o idioma `por`) e registrar.
4. **Lote por API (opcional):** usar o Modo API abaixo, com a chave em variável de ambiente.

## Ferramentas de pós-produção

Salvar como `ferramentas.py` no ambiente de trabalho (ou na pasta do projeto) e importar. Testado em 26/11/2026.

```python
"""Ferramentas de pós-produção do /gerador."""
import subprocess, sys, unicodedata, difflib
from PIL import Image, ImageDraw

FORMATOS = {  # nome: (largura, altura)
    "feed": (1080, 1350), "quadrado": (1080, 1080), "story": (1080, 1920),
    "youtube": (1280, 720), "link": (1200, 628),
}

def recortar(src, formato, dst, foco_y=0.5):
    """Recorte central para o formato e redimensiona. foco_y: 0 = topo, 1 = base."""
    w_alvo, h_alvo = FORMATOS[formato]
    im = Image.open(src).convert("RGB")
    W, H = im.size
    alvo = w_alvo / h_alvo
    if W / H > alvo:                      # sobra largura
        nw = round(H * alvo); x = (W - nw) // 2
        caixa = (x, 0, x + nw, H)
    else:                                 # sobra altura
        nh = round(W / alvo); y = round((H - nh) * foco_y)
        caixa = (0, y, W, y + nh)
    out = im.crop(caixa).resize((w_alvo, h_alvo), Image.LANCZOS)
    out.save(dst, quality=95)
    return out.size

def previa_celular(src, dst, story=False):
    """Miniatura com 360 px de largura; no story, marca as faixas cobertas pela interface."""
    im = Image.open(src).convert("RGB")
    im = im.resize((360, round(im.height * 360 / im.width)))
    if story:
        d = ImageDraw.Draw(im, "RGBA"); h = im.height
        d.rectangle((0, 0, 360, int(h * 0.14)), fill=(255, 0, 0, 90))
        d.rectangle((0, int(h * 0.80), 360, h), fill=(255, 0, 0, 90))
    im.save(dst)

def _norm(t):
    t = unicodedata.normalize("NFC", t).lower()
    return " ".join("".join(c for c in t if c.isalnum() or c.isspace()).split())

def conferir_texto(imagem, esperado):
    """OCR em português; lista as palavras pedidas que não foram lidas iguais (acentos contam)."""
    lido = subprocess.run(["tesseract", imagem, "-", "-l", "por"],
                          capture_output=True, text=True).stdout
    a, b = _norm(esperado).split(), _norm(lido).split()
    dif = [(op, a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in
           difflib.SequenceMatcher(None, a, b).get_opcodes() if op != "equal"]
    return {"lido": lido.strip(), "diferencas": dif}  # lista vazia = texto confere

def conferir_transparencia(src, prefixo):
    """PNG transparente: confere o canal alfa e salva prévias em fundo claro e escuro (procurar halo)."""
    im = Image.open(src)
    if im.mode != "RGBA":
        return {"ok": False, "motivo": f"sem canal alfa (modo {im.mode})"}
    a = im.getchannel("A")
    hist, total = a.histogram(), im.width * im.height
    vazio = sum(hist[:16]) / total        # alfa abaixo de 16 conta como vazio
    borda = sum(hist[16:240]) / total     # pixels semitransparentes (contorno)
    w, h = im.size
    cantos = all(a.getpixel(p) < 16 for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)))
    for nome, cor in (("claro", (255, 255, 255)), ("escuro", (24, 24, 24))):
        fundo = Image.new("RGBA", im.size, cor + (255,))
        Image.alpha_composite(fundo, im).convert("RGB").save(f"{prefixo}_{nome}.png")
    return {"ok": vazio > 0.01 and cantos, "vazio": round(vazio, 3),
            "semitransparente": round(borda, 3), "cantos_vazios": cantos}

if __name__ == "__main__":
    print(globals()[sys.argv[1]](*sys.argv[2:]))
```

Uso: `recortar("bruto.png", "feed", "final_4x5.jpg", foco_y=0.4)` · `previa_celular("final.jpg", "previa.png", story=True)` · `conferir_texto("final.jpg", "Bom dia começa aqui")` (lista `diferencas` vazia = texto confere) · `conferir_transparencia("sticker.png", "revisao/sticker")` (`ok` falso = sem alfa ou cantos preenchidos; abrir as prévias `_claro` e `_escuro`).

**Trilha com narração (ducking).** Abaixa a trilha uns 14 dB quando a voz entra. Trocar 15 pela duração do vídeo e 13 pela duração menos 2:

```bash
ffmpeg -i voz.wav -i trilha.mp3 -filter_complex "[0:a]asplit=2[v1][v2];[1:a]atrim=0:15,afade=t=out:st=13:d=2[m];[m][v1]sidechaincompress=threshold=0.01:ratio=20:attack=20:release=500[duck];[duck][v2]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[out]" -map "[out]" -ar 48000 mix.wav
```

**Juntar planos e colocar o áudio final:**

```bash
# planos.txt: file 'plano_01.mp4' / file 'plano_02.mp4' ...
ffmpeg -f concat -safe 0 -i planos.txt -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k video_montado.mp4
ffmpeg -i video_montado.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest video_final.mp4
```

## Modo API (opcional, cobrado à parte)

Os benefícios do AI Pro **não** valem para a API. O Google Developer Program dá US$ 10 por mês em créditos do Cloud, mas exige faturamento ativo. Usar só se o usuário quiser lote ou automação.

- Chave: em `GEMINI_API_KEY` no ambiente. Nunca colar a chave no chat, nem gravar em arquivo versionado.
- Confirmar o ID atual do modelo em ai.google.dev antes de rodar: os IDs abaixo são de 26/11/2026 (imagem: 09/12/2026).
- Mostrar a estimativa de custo e esperar aprovação, como no portão.
- **Nano Banana 3** (`gemini-nano-banana-3`, só no nível pago): US$ 0,0336 por imagem em 1K, 0,0504 em 2K, 0,113 em 4K e 0,3402 em 8K; em lote (Batch), metade. Mesmo preço do 2.1 até 4K. Transparência, camadas, SVG, upscale e máscara só existem na versão `v1beta` da API e pedem `google-genai` 3.8.0 ou mais novo.
- Cuidados do Nano Banana 3: transparência só em PNG (nunca JPEG); SVG em camadas é turno único (sem `previous_interaction_id`) e não combina com busca; no turno de upscale, não mandar texto nem proporção; 8K precisa de entrada de 2K ou mais (1K → 2K → 8K); camadas e SVG voltam em várias saídas (usar `_salvar_todas`).

```python
# pip install "google-genai>=3.8.0"   |   export GEMINI_API_KEY=...
import base64
from google import genai
client = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})  # recursos do NB3 estão no v1beta

def _salvar(b64, caminho):
    with open(caminho, "wb") as f:
        f.write(base64.b64decode(b64))

def _salvar_todas(r, prefixo):
    """Camadas e SVG voltam em várias saídas: salva todas (svg ou png) e devolve quantas."""
    n = 0
    for step in r.steps or []:
        if step.type != "model_output":
            continue
        for b in step.content or []:
            if b.type == "image" and b.data:
                ext = "svg" if "svg" in str(b.mime_type or "") else "png"
                _salvar(b.data, f"{prefixo}_{n:02d}.{ext}")
                n += 1
    return n

def imagem(prompt, arq="img.png", tamanho="1K", proporcao="1:1", transparente=False,
           modelo="gemini-nano-banana-3"):
    fmt = {"type": "image", "image_size": tamanho, "aspect_ratio": proporcao, "mime_type": "image/png"}
    if transparente:
        fmt["background"] = "transparent"
    r = client.interactions.create(model=modelo, input=prompt, response_format=fmt)
    _salvar(r.output_image.data, arq)
    return r.id  # guardar para editar ou ampliar depois

def camadas(prompt, prefixo="camada", proporcao="3:4"):
    """Prompt numerado: (1) Layer 0: fundo completo; (2) Layer 1: ONLY ... on transparency; ..."""
    r = client.interactions.create(
        model="gemini-nano-banana-3", input=prompt, generation_config={"thinking_level": "high"},
        response_format={"type": "image", "image_size": "2K", "aspect_ratio": proporcao, "mime_type": "image/png"})
    return _salvar_todas(r, prefixo)

def svg_camadas(prompt, prefixo="peca", proporcao="3:4"):
    r = client.interactions.create(
        model="gemini-nano-banana-3", input=prompt, response_modalities=["text", "image"],
        generation_config={"image_config": {"task": "svg_layering"}, "thinking_level": "medium"},
        response_format={"type": "image", "image_size": "2K", "aspect_ratio": proporcao})
    return _salvar_todas(r, prefixo)  # sai o .svg e uma prévia em .png

def ampliar(interaction_id, arq="img_4k.png", tamanho="4K"):
    r = client.interactions.create(
        model="gemini-nano-banana-3", previous_interaction_id=interaction_id,
        generation_config={"image_config": {"task": "upscale"}},
        response_format={"type": "image", "image_size": tamanho, "mime_type": "image/png"})
    _salvar(r.output_image.data, arq)

def musica(prompt, arq="musica.mp3", modelo="lyria-3-clip-preview"):  # "lyria-3.5" = faixa completa
    r = client.interactions.create(model=modelo, input=prompt)
    _salvar(r.output_audio.data, arq)

def video(prompt, arq="video.mp4", modelo="gemini-omni-1.1-flash"):  # vídeos > 4 MB: usar delivery "uri"
    r = client.interactions.create(model=modelo, input=prompt)
    _salvar(r.output_video.data, arq)

def escutar(arquivo, pergunta, modelo="gemini-3.8-flash"):
    """Escuta de áudio: 32 tokens por segundo (1 min ≈ 1.920 tokens), até 9,5 h. Vídeo: extrair o áudio antes."""
    f = client.files.upload(file=arquivo)  # obrigatório acima de 20 MB
    r = client.interactions.create(model=modelo, input=[
        {"type": "text", "text": pergunta},
        {"type": "audio", "uri": f.uri, "mime_type": f.mime_type}])
    return r.output_text

def voz(texto, estilo, voz="Kore", arq="voz.wav", modelo="gemini-3.8-flash-tts"):
    r = client.interactions.create(
        model=modelo,
        input=[{"type": "user_input", "content": [{
            "type": "text", "text": texto,
            "annotations": [{"type": "speech_metadata", "style": estilo}]}]}],
        response_format={"type": "audio"},
        generation_config={"speech_config": [{"voice": voz}]},
    )
    _salvar(r.output_audio.data, arq)
```

## Solução de problemas

| Sintoma | O que fazer |
|---|---|
| "Fazer login" / "Cadastre-se" | Pedir para o usuário entrar (o Flow Music tem cadastro próprio) |
| Captcha ou verificação de idade | É com o usuário; esperar |
| "Não disponível no seu país" | VPN não resolve; usar outra ferramenta do mapa |
| Créditos do Flow acabaram | Esperar os 50 diários ou o mês virar. Comprar créditos só com ordem explícita do usuário, e quem compra é ele |
| Limite do Gemini atingido | Renova a cada 5 h até o teto semanal; passar para o Flow |
| Modelo sumiu do seletor | Provavelmente foi aposentado: usar o substituto e atualizar esta skill |
| Página abre nova aba e nada acontece | Navegar direto para a URL |
| Aviso de que a página escreveu na área de transferência | Avisar o usuário para conferir antes de colar |
| Resultado com cortes em plano único | Acrescentar "one continuous shot, no scene cuts" |
| Texto da peça com erro | Nano Banana 3 em 2k com raciocínio Alto, texto entre aspas e fonte pelo nome; corrigir pelo editor selecionando só o texto |
| Nano Banana Pro sumiu do seletor do Flow | Foi substituído pelo Nano Banana 3 em 08/12/2026 (o Ultra mantém até 22/12). Usar o 3 |
| PNG transparente com halo, contorno branco ou fundo pintado | Tirar do prompt qualquer palavra sobre fundo ("white background", "checkerboard"); refazer com Extrair no editor |
| Download em 4K ou 8K pede upgrade | É só do Ultra: no Pro, baixar em 2K. Se precisar de mais, só pela API (paga), com o ok do usuário |
| Camadas desalinhadas ao empilhar | Pedir "full-canvas, pixel-registered layers, do not re-center, enlarge or crop any layer" e refazer |
| Voz mudou de timbre no meio | Estilo diferente ou longo demais entre blocos: usar o mesmo estilo curto em todos e refazer o bloco que destoou |
| Voz leu a instrução ou a tag em voz alta | Tirar a instrução do texto e passar para o campo de estilo; tags só em inglês entre `< >` |
| Palavra ou sigla pronunciada errado | Reescrever foneticamente só naquele bloco |
| Áudio acaba cortado | Bloco longo demais: dividir em dois e refazer |
| Fórmula da planilha de registro dá `#ERROR!` | Planilha em português: usar `;` no lugar de `,` |
| Upload para o Drive falha ou demora demais | Arquivo grande: subir o final primeiro; se continuar falhando, avisar o usuário que o arquivo está em Downloads para ele arrastar para a pasta |
| Personagem muda entre planos | Faltou o bloco de continuidade ou a ficha: colar a descrição fixa e usar o personagem em Elementos |
| Corte detectado num plano que devia ser contínuo | Regerar com "one continuous shot, no scene cuts" ou encurtar o plano |
| Imagem animada ficou quase parada | Descrever a ação e a câmera com verbos claros, ou dar primeiro e último quadro |
| Gemini não aceita o áudio para escuta | Converter: `ffmpeg -i entrada.ext -ac 1 -ar 16000 -b:a 64k escuta.mp3` e anexar de novo |
| Áudio longo demais para a escuta no app | Cortar em trechos de 10 min (`ffmpeg -ss 600 -t 600 -i in.wav parte_02.wav`) e somar o início de cada trecho aos tempos, ou usar o AI Studio |
| Escuta vaga ou com tempos desencontrados | Perguntar sobre um trecho curto ("entre 00:20 e 00:35") e conferir na medição local; tempo que não bate fica fora do mapa de marcos |
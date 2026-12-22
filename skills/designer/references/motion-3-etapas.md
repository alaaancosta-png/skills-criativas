# Motion em 3 etapas: roteiro → telas estáticas (HTML) → vídeo

Animar é a etapa mais cara de refazer. Erro de mensagem descoberto no vídeo custa um render; descoberto no roteiro custa uma frase. Por isso cada etapa só começa depois que o usuário aprova a anterior, e cada uma resolve um tipo de problema:

| Etapa | Decide | Não decide ainda |
|---|---|---|
| 1. Roteiro | O que se diz, em que ordem, quanto tempo cada coisa fica na tela | Visual |
| 1b. Áudio e imagens (/gerador) | A voz real, o tempo exato de cada palavra, a trilha e as imagens das telas | Animação |
| 2. Telas estáticas (HTML) | Como cada momento se parece + o que anima e como | Timing fino e render |
| 3. Vídeo | Movimento real, ritmo, mixagem e, depois do rascunho, os takes gerados | Nada de conteúdo ou layout novo |

**Portões:** não produza telas sem roteiro aprovado, nem vídeo sem telas aprovadas. As telas podem começar com o roteiro aprovado, mas o mapa de animação só fecha com o áudio pronto: a narração montada (os tempos vêm dela) e a trilha escolhida. Pular etapa só se o usuário pedir explicitamente ("vai direto pro vídeo"); nesse caso diga em uma linha o risco (retrabalho no render) e registre no histórico.

**Geração pelo /gerador, em três pontos:** narração e imagens das telas logo depois do roteiro (1b); trilha antes do mapa de animação; takes e animações geradas depois do vídeo aprovado em rascunho (etapa 3). Ver SKILL.md, "Geração de insumos".

Edição de vídeo do usuário (corte, legenda, reenquadramento) não passa por este fluxo: segue `edicao-e-audio.md`.

---

## Etapa 1 — Roteiro

Produza com a skill **redator** para o texto na tela e a locução, passando o briefing já coletado.

**Formato (tabela, uma linha por cena):**

| Cena | Tempo (in → out) | Duração | Modo | Na tela (texto exato) | Visual / ação | Locução / som | Função |
|---|---|---|---|---|---|---|---|
| 1 | 0:00 → 0:02 | 2,0 s | transcrição | "Seu dinheiro some?" | Headline sobre fundo da marca | — | Gancho |
| 2 | ... | | | | | | Desenvolvimento / Prova / CTA |

Acima da tabela, em 4 linhas: duração total, proporção e fps, tocar com ou sem som, e o **tom de movimento** da marca com a fonte (`movimento.md`, seção 1). Ex.: `Movimento: tom sóbrio (seção de motion do DS) · frequentes até sutil, pontuais fora`.

**Regras do roteiro:**
- Gancho até 2 s, CTA nos últimos segundos e tela final com a marca.
- **Modo de cada cena** (transcrição ou resumo): segue a regra da skill redator (Etapa 3, "Texto na tela: transcrição ou resumo"). Na transcrição, a tela mostra a fala, e cada palavra acende quando é dita; no resumo, o tema e os itens com as palavras ditas, cada um entrando quando é falado.
- **A tela mostra aquilo de que a fala está falando.** Se a fala cita os presentes, a tela mostra os presentes, não o número de um deles. Número, data ou dado só aparece quando o argumento é o número. Teste do mudo: sem som, a sequência de telas ainda conta o que a fala diz?
- Tempo de leitura: o tempo de ler o texto em voz alta + 1 s no mínimo. Se não cabe, corte texto, não tempo.
- A soma das durações tem que bater com a duração total pedida.
- **Direções:** as 3 direções visuais da Etapa 5 (do SKILL.md) entram aqui como **conceito**: um parágrafo cada (estilo, tom, ideia visual), sobre o mesmo roteiro. O roteiro só varia entre direções quando o conceito mudar a narrativa; nesse caso faça roteiros `V1a/V1b/V1c`.
- Aprovação: o usuário aprova o roteiro **e** a direção. Alterações pedidas → `roteiro_V2`, e assim por diante.

---

## Etapa 1b — Áudio e imagens: primeiro lote do /gerador

Vem logo depois do roteiro e da direção aprovados, antes do mapa de animação: o tempo de cada palavra e a batida da trilha comandam a animação. Faça a pergunta de como seguir (`insumos.md`, seção 2b) e passe ao /gerador, num lote só, a narração e as imagens das telas na direção escolhida. Sem narração, a trilha vai no mesmo lote; com narração, vai assim que a narração montada der a duração e os pontos de virada.

### Narração (quando o projeto tiver voz)

| Fonte | Como funciona |
|---|---|
| **Gemini TTS pelo /gerador (padrão)** | O designer entrega os **blocos de narração**; o /gerador gera, revisa e entrega os blocos separados; o designer monta |
| Voz gravada pelo usuário | Arquivo único ou um por bloco, na mesma pasta; mesmo fluxo de montagem |
| Sem narração | Pula a narração; o tempo vem do roteiro (leitura + 1 s) |

Voz por IA só pelo /gerador, com ferramenta do Google. ElevenLabs, Higgsfield e outras ferramentas de fora não entram.

**1. Blocos de narração** (entregues logo após o roteiro aprovado), um por arquivo:

| Arquivo | Texto exato (para o ouvido) | Pausa depois |
|---|---|---|
| `01_gancho` | Seu dinheiro some antes do fim do mês? | 0,35 s |
| `02_problema` | Você anota tudo, mas nada fecha. | 0,8 s |

- **Um bloco por cena:** de 1 a 4 frases, até uns 400 caracteres (uns 20 a 25 s de fala), cortado no fim de uma frase. Bloco curto deixa refazer só o trecho que falhou.
- **Voz fiel ao projeto:** antes dos blocos, leia a seção de voz da direção de geração (`direcao-de-geracao.md`, 1.4). No topo da lista vão voz, modelo e texto de estilo, iguais para todos os blocos. A intenção de cada bloco vem do texto e da pontuação (pergunta, reticências, `<short pause>`), não de mudar o estilo: estilo diferente entre blocos é a causa mais comum de a voz mudar no meio. Sem voz registrada ainda: o /gerador testa vozes com o bloco 1, o usuário escolhe, e a escolha vai para a seção 5d das instruções (e para o DS, se ele pedir).
- **Texto para o ouvido** (regras de voz do /gerador): números, datas e valores por extenso ("R$ 49,90" → "quarenta e nove e noventa"), sem abreviação, sigla escrita como deve soar, palavras do glossário de pronúncia com a grafia que a voz lê certo. Avise o usuário onde o texto falado ficou diferente do texto da tela.
- Numere com zero à esquerda e deixe saltos se fizer sentido (`10_cta`), para inserir blocos sem renomear tudo.
- Salve a lista como `narracao_blocos_V{n}.md` na raiz (Claude Code) e o texto também como `roteiro_narracao.txt` no formato `01_gancho: texto`, que o script lê.

**2. O /gerador gera e entrega** os blocos **separados**, com os nomes da lista, em `narracao/` na raiz do projeto (no chat, no ambiente de trabalho). Ele não junta os blocos: a montagem é do `narracao.py`, que mede o tempo de cada palavra. Extensão e sufixos extras não atrapalham; a ordem vem do número.

**3. Montagem** com `scripts/narracao.py` (ver `edicao-e-audio.md`):
```
python narracao.py narracao --roteiro roteiro_narracao.txt [--pausas pausas.json] --modelo medium
```
Gera `narracao.wav` (blocos nivelados no mesmo volume, silêncio das pontas aparado, pausas aplicadas), `narracao_timeline.json/.md` (início e fim de cada bloco e palavra) e `narracao.srt` (legenda com o texto do roteiro e o tempo real).

**4. Revisão com o usuário**: mostre a linha do tempo e os alertas (palavra que o áudio não bate com o roteiro → ouvir e, se for erro, pedir ao /gerador para refazer só aquele bloco). Na rodada seguinte o script diz quais blocos foram refeitos, novos ou removidos.

**5. O tempo real substitui o estimado**: atualize a coluna Tempo do roteiro com a linha do tempo da narração e use-a na etapa 2. Duração total diferente da pedida → ajuste pausas, corte texto ou avise; não acelere a voz.

### Trilha e imagens das telas
- **Trilha:** o pacote leva a duração exata (da narração montada ou, sem narração, do roteiro), os pontos que a música marca (virada, CTA) e "instrumental, sem vocais" quando houver narração. Concorre com as candidatas de banco aberto; a escolha é do usuário. Com a trilha escolhida, peça ao /gerador a escuta com o mapa de marcos (batidas fortes, entradas, drops, viradas, fim, em MM:SS), confira cada tempo nos picos de volume ou com librosa e só então anote no mapa de animação os momentos que ela marca. Tempo não conferido entra marcado "segundo a escuta".
- **Imagens das telas:** foto, ilustração ou personagem que aparece nas telas, já na direção escolhida, sem texto dentro (o texto fica no HTML). Chegam antes das telas finais; enquanto não chegam, espaço reservado.
- **Imagem que vai se mexer por partes** (parallax, sujeito entrando sobre o fundo, objeto saindo da cena): peça **em camadas** ou com o **sujeito sem fundo**, um ID por camada, todas no tamanho da tela e com o fundo preenchido atrás do sujeito (`insumos.md`, seção 2c). No mapa de animação, cada camada vira um elemento com movimento próprio. A Flow Tool Parallax Poster entrega 2.5D pronto, mas sem controle de tempo e easing: prefira as camadas e anime no HyperFrames.

---

## Etapa 2 — Telas estáticas (HTML) + mapa de animação

### Que telas produzir
Uma **tela-chave** por estado visual relevante, não por segundo:
- A composição em repouso de cada cena (o momento em que tudo já entrou e o texto está legível).
- Estados intermediários só quando a transição for parte da ideia (ex.: gráfico vazio → gráfico cheio, antes → depois).
- Primeiro e último frame do vídeo.

Regra prática: 1 a 2 telas por cena. Texto, layout, grafismos e tokens da marca saem **finais**: o que for aprovado aqui é o que vai animar. Insumos que ainda não existem (take ou animação a gerar na etapa 3, foto real que o usuário vai coletar, efeito sonoro) entram como **espaço reservado `INS-xx`** no tamanho e na duração exatos, com o manifesto e a lista de prompts criados nesta etapa (`insumos.md`). O mapa de animação cita o ID ("INS-01 entra em *gasto*, 5,92 s").

### Onde ficam
- **Um HTML com uma prancheta por tela** (`class="prancheta"`, `data-nome="c01-repouso"`, `c02-inicio`, `c02-repouso`...), no tamanho e proporção finais do vídeo. No chat, mostre no canvas Design.
- **`id` por elemento que anima** (`c02-headline`, `c02-grafico-barra-1`, `c02-cta`): é o mesmo nome usado no mapa, na composição do HyperFrames e no `.jsx` do editável.
- **Anotações de motion** (setas de direção, trajetórias, números que remetem ao mapa) num elemento `class="anotacoes"` por prancheta, visível no storyboard e escondido no render das telas finais.

### Mapa de animação (obrigatório junto com as telas)
Para cada tela, uma tabela. Este é o documento que o usuário avalia:

| # | Elemento (camada) | Entra / sai / transforma | Como (movimento) | Início → fim | Duração | Easing | Intenção / técnica | Observação |
|---|---|---|---|---|---|---|---|---|
| 1 | c01-fundo | já em tela | leve zoom in 100 → 104% | 0:00 → 0:02 | 2,0 s | linear | base | respiração |
| 2 | c01-headline | entra | sobe 40 px + fade, palavra por palavra | 0:00,2 → 0:00,8 | 0,6 s | ease-out (cubic) | base | stagger 80 ms |
| 3 | c01-cartao | entra | vem da direita 600 px, passa 12 px do ponto e volta | 0:00,8 → 0:01,3 | 0,5 s | mola | peso: inércia sutil, 2% | só porque a marca permite |

Feche cada cena com a **transição para a próxima** (corte seco, match cut no elemento X, wipe, morph...) e com o **som** (beat, whoosh, trilha), se houver.

**Com narração, ancore o tempo na palavra**: "headline entra em *dinheiro* (0,26 s)", tirado de `narracao_timeline.md`. Assim o movimento continua sincronizado mesmo se uma frase for regravada (basta reler a linha do tempo).

**Técnicas expressivas passam pelo filtro de `movimento.md`** (leia antes de fechar o mapa): marca, intenção, carga da cena e legibilidade, nessa ordem. Percorra cena a cena e proponha a técnica quando ela passar; quando não passar, escreva `base` e siga. No máximo uma por cena. É aqui que se decide: na etapa 3 nada novo entra. Feche o mapa com a linha `Técnicas: ... Descartadas: ... (motivo)`.

Vocabulário: diga o movimento em termos concretos (px, %, graus, ms), nunca "entra de forma dinâmica". O usuário precisa conseguir discordar de um número.

### Entrega da etapa 2
- **Storyboard** em `Apresentação/`: um PDF com as telas em ordem, cada uma ao lado do seu mapa de animação (ou com as anotações visíveis). É isso que o usuário revisa.
- PNGs das telas, se ajudarem a revisão no celular.
- **`INSUMOS.md`** com os takes e animações do lote da etapa 3 (prompts prontos, no formato do /gerador) e o que o usuário coleta (fotos reais). As fotos reais ele pode providenciar em paralelo à revisão das telas.
- Pergunte de forma direta: o que muda nas telas, e o que muda no movimento.
- Alterações → `telas_V2`. Se a alteração tocar texto ou ordem, atualize o roteiro também e registre as duas.

### Storyboard
Antes do storyboard, rode a **revisão de design** nas telas (`revisao_design.py telas_V1.html --canal <canal do vídeo>`, `revisao-design.md`): cada tela de repouso é uma peça estática e precisa sair sem falhas. As anotações de motion são ignoradas pela revisão.

`render_html.py telas_V1.html --um-pdf` gera o storyboard (uma tela por página, com as anotações); as tabelas do mapa vão no mesmo PDF ou num `mapa-animacao_V1.md` ao lado. No chat, as telas ficam no canvas Design e o storyboard vai como arquivo.

---

## Etapa 3 — Vídeo

- **Fidelidade às telas aprovadas:** a composição do HyperFrames parte do HTML aprovado das telas, com os mesmos `id`s, medidas, posições e tokens. Nada é redesenhado nesta etapa.
- **Takes e animações geradas: lote no /gerador depois do rascunho aprovado.** O render de aprovação sai com espaço reservado no lugar dos takes (autoconferência com `--versao-de-revisao`). Aprovado o rascunho, a montagem fixa a duração e o enquadramento de cada take, e o lote vai ao /gerador com esses números (duração + folga, proporção, o que entra e sai do quadro). Na volta, `insumos.py status --aplicar` e render de entrega, que não pode ter espaço reservado.
- **Siga o mapa de animação à risca.** O que não estiver no mapa não entra (sem "melhorias" improvisadas). Se algo do mapa não funcionar em movimento, pare e proponha a mudança antes de renderizar.
- Fluxo técnico, qualidade e render: seção "Motion → HyperFrames" do SKILL.md (draft durante ajustes, delivery na aprovada, sem simplificar a composição por hardware).
- **Checagem de fidelidade antes de entregar:** extraia o frame do momento de repouso de cada cena e compare lado a lado com a tela aprovada. Posição, cor, texto e escala precisam bater; diferenças viram ajuste antes da entrega. Com técnica expressiva, confira também o frame do pico do efeito (borda cortada, cor alterada, texto coberto).
- **Áudio final** com `scripts/mixar.py`: narração + trilha com ducking, loudness no alvo do canal, junto do vídeo. A legenda vem do `narracao.srt` (texto do roteiro, tempo real).
- **Autoconferência obrigatória** (`scripts/autoconferencia.py`) antes de entregar, com `--textos` tirado da coluna "Na tela" do roteiro, `--srt`, `--voz narracao.wav` e a área segura do canal. Falhas são corrigidas antes da entrega; o resultado vai numa linha junto com o vídeo.
- Alterações no vídeo → `V2` do vídeo. Se a alteração for de layout ou texto, ela volta para as telas (atualize o HTML das telas e depois o vídeo), para as telas continuarem sendo a fonte da verdade.
- **Editável de motion** (só a pedido, depois da aprovação): `.jsx` para After Effects e EffectCraft, em `.zip` com a mídia (`exportacao-editavel.md`).

---

## Nomes de arquivo (Claude Code)

```
{raiz}/
├── {TITULO}_{peca}_roteiro_V1.md
├── narracao_blocos_V1.md / roteiro_narracao.txt   blocos para o /gerador
├── narracao/  01_gancho.wav, 02_problema.wav...   blocos entregues pelo /gerador
├── narracao.wav, narracao_timeline.json/.md, narracao.srt
├── {nome}_autoconferencia.md + {nome}_folha.png
├── {TITULO}_{peca}_telas_V1.html
├── {TITULO}_{peca}_mapa-animacao_V1.md      (se não estiver dentro do storyboard)
├── {projeto-hyperframes}/                     apoio do vídeo
├── Apresentação/
│   ├── {TITULO}_{peca}_storyboard_V1.pdf
│   └── {TITULO}_{peca}_V1.mp4
├── histórico/        storyboards e vídeos de versões anteriores
└── editáveis/        {TITULO}_{peca}_V1_motion.zip (só a pedido)
```

Cada etapa tem sua própria numeração. As regras de `entrega-claude-code.md` valem para todas (variações `a/b/c`, arquivos de trabalho das não escolhidas apagados, arquivos de trabalho antigos mantidos, apresentações antigas para `histórico/`, checar edição manual antes de regerar). O roteiro em `.md` conta como editável, então fica na raiz.

No `instrucoes-do-projeto`, registre em "Versão atual" a etapa em que o projeto está e a versão aprovada de cada etapa.

# Direção de geração: blocos fixos de prompt no design system

Imagem, vídeo, música e voz geradas por IA mudam de cara a cada pedido quando o prompt é reescrito do zero. A fidelidade vem de **blocos fixos**: trechos de prompt e configurações aprovados uma vez, guardados no design system e **colados iguais** em toda geração do projeto e da marca. Entre um pedido e outro, muda só a parte variável (sujeito, ação, texto falado); o bloco fixo não muda.

Onde fica:
- **Com design system:** seção `geracao.md` do DS (artifact + espelho), com o mesmo procedimento das outras seções (`design-system.md`).
- **Sem DS (projeto pontual):** seção "5d. Direção de geração" do `instrucoes-do-projeto`, no mesmo formato. Se o projeto virar recorrente, ela entra no DS quando o usuário pedir.

Áudio é a parte mais frágil (voz troca de timbre, ritmo e sotaque entre blocos; música muda de clima entre faixas) e a que eu não consigo conferir ouvindo: a escuta do Gemini pelo /gerador aponta diferenças, mas quem aprova é o usuário. Por isso a seção de áudio é a mais detalhada, e cada parâmetro aprovado é registrado com o número exato, não com adjetivo.

---

## 1. Modelo da seção `geracao.md`

Cada bloco tem: o texto pronto para colar (em inglês para imagem, vídeo e música; em português para direção de voz), a configuração da ferramenta, a referência aprovada e a linha "aprovado em [data], na peça [x]". Campo sem decisão fica `a definir na primeira geração aprovada`, nunca inventado.

### 1.1 Imagem
```
BLOCO DE ESTILO (colar no fim de todo prompt de imagem)
[estilo: editorial photography / flat illustration / 3D clay...], [luz: soft window light from camera-left, warm 3200K],
[lente e profundidade: 50mm, shallow depth of field], [tratamento de cor: muted teal (#2F6F73) and warm orange (#E8833A) grade,
lifted blacks], [textura: subtle film grain], [composição padrão: generous negative space on one side].
NEGATIVOS: no text, no logos, no watermarks, [proibições do guia: no neon, no stock-photo smiles...]
```
- **Ferramenta e modelo preferidos:** ex.: Flow, Nano Banana 3 (1k e raciocínio Baixo para exploração, 2k e raciocínio Alto para final). DS que ainda registra "Nano Banana Pro" ou "2.1 para exploração, Pro para final": o Pro saiu do Flow no plano Pro em 08/12/2026; avise e proponha o Nano Banana 3 como substituto, sem trocar no DS sozinho.
- **Recorte, camadas e vetor:** se a marca usa sujeito recortado, ilustração vetorial ou parallax com frequência, registre aqui o padrão (ex.: "produto sempre em PNG transparente, sombra feita no CSS"; "ilustrações em SVG, paleta fechada em 4 hex").
- **Fichas de personagem e produto recorrentes:** descrição curta fixa em inglês + 3 a 5 imagens de referência (frente, perfil, corpo inteiro). As imagens ficam no grupo de assets `Referencias` do DS; no Flow, o personagem criado em Personagens usa essas mesmas imagens.
- **Imagem âncora:** a primeira imagem aprovada, usada como referência de estilo nas seguintes.

### 1.2 Vídeo
```
BLOCO DE CONTINUIDADE (colar em todo prompt de vídeo)
[câmera padrão: locked-off or slow push-in only, no handheld], [ritmo: one continuous shot, 4–6 s per shot],
[luz, local e hora: same as image block], [grade: same hex], [lente], [fps: 30].
ÁUDIO NATIVO: no music, no dialogue, natural ambience only.
```
- **Movimentos permitidos e proibidos**, duração típica de plano, transições da marca (corte seco, wipe na cor primária...).
- **Modelo e resolução padrão** (ex.: Omni 1.2 Flash, rascunho em 360p, final em 720p + upscale para 1080p).

### 1.3 Música
```
ASSINATURA MUSICAL (prompt base, colar e só acrescentar duração e marcos)
[gênero], [BPM: 92–100], [tom e modo: minor, warm], [instrumentação fixa: Rhodes, soft kick, brushed snare, upright bass],
[clima: confident, calm], [energia: low intro, lift at 70%, clean ending], instrumental only, no vocals.
EVITAR: [instrumentos proibidos: no EDM drops, no electric guitar solo]
```
- **Faixa âncora:** a primeira trilha aprovada (arquivo e link no Flow Music). Novas faixas partem dela (Cover ou Extend) ou citam o mesmo prompt base.
- **Com letra:** idioma, tipo de voz, temas permitidos e proibidos.
- **Vinheta / assinatura sonora:** duração, instrumentos, em que momento entra.
- **Mix:** a trilha sob voz sempre com ducking (`mixar.py`: redução em dB, ataque e soltura aprovados) e loudness final por canal (ex.: −14 LUFS redes, −23 LUFS TV).

### 1.4 Voz (narração e personagens)
Registre **números e nomes exatos**, tirados da tela da ferramenta. Quem gera a voz é o /gerador, no Gemini TTS: depois do primeiro bloco aprovado, registre a voz, o modelo e o texto de estilo que ele usou.

| Campo | Exemplo |
|---|---|
| Ferramenta | Gemini TTS (AI Studio), pela skill /gerador |
| Voz | nome da voz pronta (ex.: Kore) |
| Modelo | o nome exato que aparece no seletor do AI Studio |
| Outras configurações | as que a tela do AI Studio mostrar, com os valores exatos |
| **Direção de estilo (curta, fixa)** | "tom caloroso e seguro, ritmo calmo, sorriso leve na voz" — o mesmo texto em todos os blocos. Direção longa ou diferente a cada pedido é a causa mais comum de a voz mudar no meio |
| Idioma e sotaque | PT-BR, sotaque neutro do Sudeste (ou o que a marca pedir) |
| Ritmo | palavras por minuto de referência (~150 em PT-BR) e pausas padrão: vírgula curta, entre frases 0,35 s, entre blocos 0,8 s |
| **Glossário de pronúncia** | nome da marca, produtos, siglas e estrangeirismos com a grafia que a voz lê certo ("Nike" → "Náiki"; "IA" → "I-A"). Cresce a cada erro corrigido |
| Regras de texto | números, datas e valores por extenso; sem abreviação, emoji, parênteses ou URL; tags de pausa em inglês entre `< >` se a ferramenta aceitar |
| Arquivo e volume | formato de entrega (ex.: WAV 48 kHz) e loudness da voz antes da mixagem |
| **Frase âncora + arquivo de referência** | um bloco aprovado guardado como referência de timbre e ritmo; todo bloco novo é comparado com ele antes de entrar: primeiro pela escuta do /gerador (os dois arquivos juntos, "o que muda em timbre, ritmo e volume?"), depois pelo usuário, ouvindo |

Mais de um personagem: uma tabela por voz, com o nome do personagem.

**Nos blocos de narração** (`motion-3-etapas.md`, etapa 1b), voz, modelo e texto de estilo vão no topo, iguais para todos os blocos. A intenção de cada bloco vem do texto e da pontuação, não de mudar o estilo. Configurações não mudam entre blocos.

### 1.5 Efeitos sonoros
```
PALETA SONORA
[caráter: dry, soft, organic / synthetic UI], [família: airy whooshes 0.4–0.8 s, soft wooden clicks, no booms],
[volume relativo: −12 dB abaixo da voz], [sem cauda de reverb longa].
```
- Efeitos aprovados de banco aberto: nome, link e licença (vão também no `LICENCAS.md`); reutilize os mesmos arquivos em vez de buscar outros parecidos.

### 1.6 Proibições gerais de geração
O que nunca entra em nenhum prompt da marca (pessoas reais, estilos de artista, concorrentes, temas sensíveis do setor), mais o que o guia proíbe.

---

## 2. Como cada etapa usa a seção

| Momento | O que fazer |
|---|---|
| Criar o DS (com pergunta, `design-system.md` seção 1) | Incluir `geracao.md` com o que o guia e as referências já definem; o resto como `a definir na primeira geração aprovada` |
| Marca nova, criada no fluxo de identidade | Os blocos são criados de propósito com o /gerador, com testes e imagem âncora aprovada por bloco (`identidade-de-marca.md`, seção 8b), e entram no `geracao.md` quando o DS nasce |
| Escrever qualquer prompt (`INSUMOS.md`, pacote do /gerador, candidatas de música, blocos de narração) | **Ler `geracao.md` antes** e colar os blocos sem reescrever. A parte variável vem antes do bloco |
| Passar o lote ao /gerador (`insumos.md`, seção 2b) | Enviar os blocos como "bloco de continuidade" e "direção de voz": são o mesmo conceito que a skill dele usa |
| Geração aprovada pelo usuário | Registrar os parâmetros exatos no histórico do projeto (instruções, seção 5d) na hora: garante a fidelidade dentro do projeto. Para o DS, anotar em "Candidatos ao design system" e mencionar em uma linha ao fechar a rodada |
| Usuário pede "atualiza no DS" | Procedimento da seção 2 de `design-system.md`: só o pedido, artifact e pasta juntos |
| Resultado fora do padrão (voz mudou, cor saiu do tom) | Conferir primeiro se o bloco foi colado igual e a configuração é a registrada; só depois mexer no prompt |

Bloco fixo **nunca** muda por ajuste pontual de uma peça ("nessa cena, voz mais animada"): o ajuste vai na parte variável daquela peça e no histórico. Se o ajuste se repetir, vira candidato.

## 3. Limites
- Os geradores não garantem resultado idêntico mesmo com o mesmo prompt; o bloco fixo reduz a variação, não zera. A referência aprovada (imagem âncora, faixa âncora, frase âncora) é o que o usuário usa para julgar.
- Modelos e nomes de ajuste mudam (o /gerador confere a data dos dados dele). Quando um modelo registrado sair do ar, avise e proponha o substituto como candidato; não troque no DS sozinho.
- Eu não escuto áudio: timbre, emoção e sotaque são aprovados pelo usuário. A escuta do Gemini (pelo /gerador) aponta suspeitas, como mudança de timbre ou clima diferente da faixa âncora, mas não aprova. O que dá para medir (duração, loudness, silêncios, palavras puladas) segue `edicao-e-audio.md` e a revisão de áudio do /gerador.

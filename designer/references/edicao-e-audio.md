# Edição, áudio e conferência: Whisper, EDL, Vision, OpenCV, tracking, OCR, ducking e autoconferência

Scripts em `scripts/` desta skill. Todos têm `--help` com o formato completo. No Claude Code, copie para a raiz do projeto os que forem usados (são apoio) e registre na seção Ambiente das instruções.

| Script | Para quê |
|---|---|
| `narracao.py` | Monta a narração a partir de uma pasta de blocos (Gemini TTS pelo /gerador, ou voz gravada), nivela o volume, gera a linha do tempo palavra por palavra e a legenda |
| `transcrever.py` | Transcreve material bruto do usuário (entrevista, gravação) com tempo por palavra |
| `edl.py` | Edição por lista de cortes em JSON: render, resumo e exportação CMX 3600 (.edl) para Premiere/DaVinci |
| `reenquadrar.py` | Reenquadramento com tracking (rosto ou objeto) e exportação do rastreio para ancorar gráficos |
| `mixar.py` | Voz + trilha com ducking, loudness no alvo do canal, junção com o vídeo |
| `editaveis.py` | Editável de vídeo (XML Final Cut 7 + EDL + SRT + mídia) e de motion (`.jsx` + mídia) em `.zip`, só a pedido (`exportacao-editavel.md`) |
| `autoconferencia.py` | Relatório antes da entrega: especificação, preto/congelado, silêncio, loudness, OCR, área segura, legenda e sincronia + folha de contato |

Além dos scripts, a **escuta do Gemini** (pelo /gerador, seção "Escuta de áudio") cobre o que nenhum deles ouve: sons que não são fala, música, clima e qualidade. Ver a seção "Escuta (Gemini)" abaixo.

## Instalação

- **Chat:** `pip install --break-system-packages faster-whisper opencv-python-headless rapidocr-onnxruntime numpy` (a cada conversa nova).
- **Claude Code (Windows do usuário):** uma vez só, com o Python certo:
  `"C:\Users\<usuario>\anaconda3\python.exe" -m pip install faster-whisper opencv-python rapidocr-onnxruntime numpy`
  FFmpeg precisa estar no PATH. Os modelos (Whisper, detector de rosto) baixam na primeira execução.
- Se uma instalação falhar, diga qual e siga com o que funciona; não troque a ferramenta por uma pior sem avisar.

## Whisper (faster-whisper)

Dois usos, dois scripts:
- **Narração com texto conhecido** (`narracao.py`): o Whisper mede **quando** cada palavra é dita. O texto da legenda vem do roteiro, não do Whisper, então a ortografia é a do roteiro. O script também aponta palavra a palavra onde o áudio diverge do roteiro.
- **Material bruto** (`transcrever.py`): o Whisper descobre **o que** foi dito. O resultado é rascunho: nomes próprios, números, siglas e termos técnicos passam por revisão antes de virar legenda. O `.md` lista as palavras de baixa confiança para conferir ouvindo.

Modelo: `medium` para narração (só mede tempo), `large-v3` para material bruto. Sem GPU, o `large-v3` é lento em vídeo longo: rode no Claude Code e em segundo plano, não troque por um modelo menor para ganhar tempo.

Alertas de divergência são para **ouvir o trecho**, não para refazer na hora: o Whisper erra palavras curtas e vozes muito sintéticas. Erro confirmado no áudio → o usuário regrava só aquela frase.

## Escuta (Gemini)

O Whisper responde **o que foi dito e quando**. A escuta do Gemini, pedida ao /gerador, responde **o que soa**: sons que não são fala, música, clima, falas sobrepostas, ruído e defeitos. Os pontos do fluxo em que ela entra estão no SKILL.md, Etapa 6, "Escuta de áudio". Divisão de trabalho:

| Pergunta | Quem responde |
|---|---|
| Palavras, tempo de cada palavra, legenda | Whisper (`narracao.py`, `transcrever.py`) |
| Loudness, pico, silêncio, duração | `mixar.py`, `autoconferencia.py`, ffmpeg |
| Que som é esse, onde a voz fica difícil, o que a música faz e quando, a voz mudou de timbre | Escuta do Gemini |
| Gosto (combina, convence, emociona) | Usuário |

**Mapa de marcos** (trilha que comanda cortes ou animação): a escuta devolve `escuta/{trilha}_marcos.json` com `[{"t": 8.0, "tipo": "drop", "nota": "..."}]`. O tempo da escuta pode errar um ou dois segundos, então confira antes de usar. `marcos.py` cola cada marco no evento medido mais próximo (batida ou ataque) e marca o que ficou longe demais:

```python
# marcos.py — uso: python marcos.py trilha.wav escuta/trilha_marcos.json [tolerancia_s=1.5]
# pip install librosa (chat: --break-system-packages). Testado em 14/12/2026 numa faixa sintética de 120 BPM.
import json, sys, librosa, numpy as np
y, sr = librosa.load(sys.argv[1], sr=22050, mono=True)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
ref = np.concatenate([librosa.frames_to_time(beats, sr=sr),
                      librosa.frames_to_time(librosa.onset.onset_detect(y=y, sr=sr, backtrack=True), sr=sr)])
tol = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
marcos = json.load(open(sys.argv[2], encoding="utf-8"))
for m in marcos:
    i = int(np.argmin(abs(ref - m["t"]))); d = float(ref[i] - m["t"])
    m["t_medido"], m["desvio_s"], m["conferido"] = round(float(ref[i]), 2), round(d, 2), abs(d) <= tol
json.dump(marcos, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"BPM medido: {float(np.atleast_1d(tempo)[0]):.0f}")
for m in marcos: print(m["tipo"], m["t"], "->", m["t_medido"], "ok" if m["conferido"] else "LONGE: perguntar de novo só esse trecho")
```

- No mapa de animação e na EDL, use `t_medido`. Marco com `conferido: false` não comanda nada até ser refeito (nova escuta de um trecho curto em volta dele).
- Em música densa sempre existe algum ataque perto: para drop e entrada, confira também que o volume sobe ali (`ffmpeg -af ebur128` mostra o loudness momentâneo).
- BPM da escuta diferente do medido em mais de 5%: vale o medido.

## EDL (edição como documento)

Toda edição de material do usuário com mais de um corte vira `montagem_V{n}.json` na raiz antes de renderizar:
1. Transcreva (`transcrever.py`) e leia o `.md` para escolher trechos pelo que foi dito.
2. Escreva a EDL: fonte, in, out, nota (função do trecho), áudio sim/não (b-roll), enquadramento.
3. `edl.py resumo` → mostre a lista ao usuário (é a "decupagem" para aprovação, barata de mudar).
4. `edl.py render ... --draft` para revisão; render final sem `--draft`.
5. Alteração pedida → `montagem_V{n+1}.json` (a EDL é editável: fica na raiz, as anteriores ficam).
6. Se o usuário quiser finalizar no editor dele: `edl.py cmx` gera o `.edl` (CMX 3600) para importar no Premiere/DaVinci.

Crossfades e transições elaboradas: siga a skill video-making (crossfade dentro do arquivo da cena).

## Vision (leitura de imagens pelo próprio Claude)

Ler imagem custa tokens; use com propósito:
- **Folha de contato** (gerada pela autoconferência ou `ffmpeg ... tile`): uma imagem com 10 a 24 frames resolve a conferência visual de um vídeo inteiro.
- **Escolha de trechos e de capa**: extraia candidatos (um frame a cada N segundos, ou nos cortes de cena), monte em grade e escolha olhando a grade, não frame a frame.
- **O que só o olho resolve**: acentuação, kerning, cor fora da marca, rosto cortado, expressão ruim no frame de capa. O OCR não confere acento com segurança; isso é tarefa da leitura visual.

## OpenCV e tracking

`reenquadrar.py`:
- `--modo rosto`: detector YuNet, segue o maior rosto (ou o mais próximo do anterior). Uso típico: entrevista 16:9 → 9:16.
- `--modo objeto --caixa x,y,w,h --inicio t`: rastreador CSRT a partir de uma caixa no instante `t`. Uso: produto, tela, pessoa de costas.
- Câmera virtual suave (alisamento sem atraso + zona morta), com trava para o alvo nunca sair do quadro.
- `--rastreio arquivo.json`: centro do alvo por frame (0..1). Serve para:
  - recorte estável por clipe na EDL (`"enquadrar": "tracking"`);
  - **ancorar gráficos** (seta, etiqueta, blur de placa) no HyperFrames: converta cx/cy para px da composição e anime pela lista de pontos.
- Alerta se o alvo se perder em mais de 20% do vídeo: corrija com `--modo objeto`, `x` manual por clipe na EDL ou corte o trecho.
- Para reenquadrar **sem** pessoa ou objeto definido (paisagem, tela), prefira `x` manual por clipe ou o fundo desfocado.

## Ducking e loudness

`mixar.py` substitui a receita antiga de "trilha a 30%":
- A trilha abaixa sozinha quando a voz entra (compressor com sidechain) e volta nas pausas. `--reducao` define quantos dB abaixa (padrão 10; testado: pedido 6/10/14 → real ~7/11/15 dB).
- `--ataque`/`--soltura` controlam a velocidade: padrão 80 ms para abaixar, 600 ms para voltar.
- Loudness final em duas passadas (mede, depois aplica linear): padrão -14 LUFS e -1 dBTP para redes. **Confirme o alvo do canal**; TV/broadcast no Brasil costuma pedir -23 LUFS. Registre o alvo nas instruções do projeto.
- `--exportar-trilha` salva o stem da trilha já com ducking, se o usuário quiser ajustar no editor.
- Saída `.mp4` com `--video`: junta direto no vídeo (vídeo copiado, sem reencode).

## Autoconferência (obrigatória antes de entregar vídeo)

```
python autoconferencia.py Apresentação/{arquivo}.mp4 --largura 1080 --altura 1920 --fps 30 --duracao 15 \
       --textos textos.txt --srt legenda.srt --voz narracao.wav --area-segura reels --lufs -14 --saida .
```
- `textos.txt`: o texto que deve aparecer na tela, tirado do roteiro ("0:00-0:02 | Seu dinheiro some?").
- **Falha** (corrigir antes de entregar): especificação errada, tela preta no meio, loudness fora do alvo, texto esperado ausente ou diferente, texto sob a interface da plataforma, legenda longa demais, sobreposta ou fora da fala.
- **Aviso** (conferir e decidir): imagem parada por muito tempo (pode ser hold intencional), silêncio, legenda rápida demais para ler, acentuação (sempre conferida na folha de contato).
- Presets de área segura (`reels`, `tiktok`, `shorts`, `stories`) são **aproximações** das zonas ocupadas pela interface. Confirme no guia atual da plataforma; com outra regra, passe o retângulo permitido.
- O relatório (`{nome}_autoconferencia.md`) e a folha de contato ficam na **raiz** (são apoio, não apresentação). Leia a folha de contato uma vez e resolva as falhas antes de entregar.
- Ao entregar, diga em uma linha o resultado ("aprovado com 2 avisos: hold de 4 s na cena 3, intencional; acentos conferidos").

Testado em vídeo sintético com defeitos plantados: pegou tela preta, legenda deslocada 1,2 s, texto na faixa inferior do Reels e palavra trocada na tela. Ainda não testado com material filmado real.

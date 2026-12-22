# Referências de vídeo e motion

## O que consigo analisar (dizer isto ao usuário)

| Referência | O que eu extraio | Como |
|---|---|---|
| **Arquivo de vídeo anexado** (mp4, mov, webm, mkv) | Duração, fps, resolução, proporção, ritmo de cortes (tempo médio por plano), frames-chave para composição, paleta, tipografia, tipo de transição, volume da trilha | `ffprobe`, detecção de cena e extração de frames com FFmpeg, leitura das imagens |
| **GIF** | O mesmo que vídeo, sem áudio | FFmpeg |
| **Imagens** (prints, frames, storyboard, moodboard, style frames em PDF) | Composição, paleta, tipografia, grafismos, linguagem visual | Leitura direta |
| **Lottie (.json)** | Keyframes reais, durações, curvas de easing, camadas | Leitura do JSON |
| **Figma com animação** (link) | Movimento, durações e easing definidos no arquivo | Conector do Figma |
| **Sequência de prints com tempo anotado** ("0:03 entra o logo") | Estrutura e ritmo aproximados | Leitura direta |
| **Som do vídeo ou arquivo de áudio** (mp3, wav, m4a) | Gênero, BPM, instrumentos, clima e estrutura da trilha; efeitos sonoros; tom e ritmo da locução; momentos em que a trilha marca os cortes | Escuta do Gemini pelo /gerador (seção "Escuta de áudio" dele), com os tempos conferidos na medição local |

**O que não consigo:**
- **Assistir a links** de YouTube, Instagram, TikTok, Vimeo ou similares: o ambiente não baixa vídeo dessas plataformas. Peça o arquivo, uma gravação de tela ou prints dos momentos que importam.
- **Ouvir com os meus próprios ouvidos.** Quem escuta é o Gemini, pelo /gerador: a escuta descreve gênero, clima, letra e momentos de impacto, mas pode deixar passar som baixo e errar o tempo em um ou dois segundos. Os tempos que comandam cortes são conferidos nos picos de volume ou com librosa, e a escolha da trilha continua do usuário.
- **Arquivos de projeto** (.aep, .prproj, .drp): peça um render ou um export (Lottie, mp4).

Comandos úteis:
```bash
# metadados
ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of json ref.mp4
# momentos de corte (troca de cena acima de 30%)
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
# um frame a cada 2 s em baixa resolução para leitura
ffmpeg -i ref.mp4 -vf "fps=0.5,scale=360:-1" ref_%02d.png
```

Registre a análise no diagnóstico em uma linha: ritmo, easing percebido, paleta, tipo de transição, densidade de texto e técnicas de movimento reconhecidas (nomes e níveis de `movimento.md`). Referência com técnica acima do tom da marca não libera a técnica: aponte o conflito e pergunte.

## Estilos nomeados (oferecer 3 a 4 conforme o objetivo)

| Estilo | Funciona para | Risco |
|---|---|---|
| **Tipografia cinética** | Anúncio, frase de impacto, lançamento sem imagem | Ficar genérico se o texto for fraco |
| **Motion 2D flat / ilustrado** | Explicar serviço, institucional leve | Parecer template se não tiver ideia visual |
| **UI / product demo** | App, SaaS, mostrar o produto funcionando | Depende de telas reais do produto |
| **Data-viz animado** | Resultado, relatório, prova com número | Dado do usuário obrigatório |
| **Colagem / recorte / stop-motion digital** | Marca jovem, cultural, editorial | Poluição visual |
| **3D / isométrico** | Produto físico, tecnologia, premium | Render pesado: planejar por cena |
| **Liquid / morphing de formas** | Marca, abertura, transições de identidade | Abstrato demais para converter |
| **Glitch / retrô (VHS, grão, CRT)** | Entretenimento, nostalgia, música | Datar rápido; legibilidade |
| **Minimalista suíço / grid** | Corporativo, B2B, institucional sóbrio | Frio se a marca for calorosa |
| **Documental com b-roll** | Bastidor, case, depoimento | Precisa de material filmado |
| **Talking head + legenda dinâmica** | Conteúdo de criador, educação, Reels | Depende do vídeo do usuário |
| **Match cut / whip transitions** | Moda, lifestyle, ritmo alto | Exige material planejado para casar |

Para cada estilo escolhido, defina antes de animar: fps (30 ou 60), curva de easing dominante, duração média por cena, tratamento de texto (entrada, permanência, saída) e o tom de movimento da marca, que define quais técnicas expressivas podem entrar (`movimento.md`). O estilo não libera técnica sozinho: tipografia cinética em marca sóbria continua no movimento base ou sutil.

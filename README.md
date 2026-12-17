# Skills criativas para o Claude

Três skills de [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) para trabalho de marketing e comunicação, escritas em português do Brasil. Elas foram pensadas para funcionar juntas, mas cada uma pode ser usada sozinha.

| Skill | O que faz | Comando |
|---|---|---|
| [`designer`](designer/) | Peças visuais calibradas por canal, público e marca (posts, stories, banners, carrosséis, apresentações, impressos, ícones, vetores, motion e edição de vídeo), além de identidade de marca e design system. Entrega direções distintas com racional; editáveis e arquivo para gráfica só no fim. | `/designer` |
| [`redator`](redator/) | Copy publicitária na voz da marca atendida: anúncios, headlines, legendas, e-mail marketing, landing pages, roteiros curtos, CTAs e manifestos, com variantes de ângulos persuasivos distintos e revisão que tira a "cara de IA" do texto. | `/redator` |
| [`gerador`](gerador/) | Geração de imagem, vídeo, música, narração e áudio com as IAs do Google (Flow, Flow Music, Gemini, NotebookLM, Vids, AI Studio), e escuta/análise de áudio pelo Gemini. | `/gerador` |

## Como as três se conectam

- O **/designer** cuida da peça. Quando precisa de imagem, vídeo, trilha ou locução gerada por IA, ou de alguém que "escute" um áudio, ele chama o **/gerador**.
- O **/redator** cuida do texto. Ele pede o guia de comunicação da marca antes de escrever e pode alimentar o /designer com a copy aprovada.

## Instalação

**No Claude (app ou claude.ai):** baixe o pacote pronto da pasta [`dist/`](dist/) e envie em *Configurações > Capacidades > Skills*.

| Pacote | Download |
|---|---|
| designer | [`designer.skill`](https://github.com/alaaancosta-png/skills-criativas/raw/main/dist/designer.skill) |
| redator | [`redator.skill`](https://github.com/alaaancosta-png/skills-criativas/raw/main/dist/redator.skill) |
| gerador | [`gerador.skill`](https://github.com/alaaancosta-png/skills-criativas/raw/main/dist/gerador.skill) |

O `.skill` é um `.zip` com a pasta da skill dentro; se o seu app pedir `.zip`, basta renomear a extensão.

**No Claude Code:** copie a pasta para `~/.claude/skills/` (uso pessoal) ou `.claude/skills/` dentro do projeto.

```bash
git clone https://github.com/alaaancosta-png/skills-criativas.git
cp -r skills-criativas/designer skills-criativas/redator skills-criativas/gerador ~/.claude/skills/
```

## Requisitos

- **designer:** os scripts em `designer/scripts/` usam Python 3 e bibliotecas comuns de imagem e vídeo (Pillow, OpenCV, ffmpeg, Playwright para renderizar HTML, Whisper para transcrição). Cada script diz o que precisa no início do arquivo.
- **gerador:** usa as ferramentas do Google pelo navegador; o modo API precisa de `GEMINI_API_KEY` no ambiente (nunca no código).
- **redator:** sem dependências.

## Licença

[MIT](LICENSE) © 2026 Alan Lima da Costa

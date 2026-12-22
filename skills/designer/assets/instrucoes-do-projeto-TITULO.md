# Instruções do projeto — {TITULO}

> Arquivo de controle do projeto. Ler inteiro antes de qualquer alteração. Atualizar a cada versão gerada, escolha feita ou edição manual detectada.

## 1. Projeto
- **Título:** {TITULO}
- **Marca / cliente:** 
- **Peça(s) e canal:** 
- **Objetivo:** 
- **Público:** 
- **Prazo:** 
- **Setor regulado?** não / sim — [o que passa por compliance]

## 2. Marca
- **Design System:** [link do artifact / "pontual, sem DS"] · espelho: [caminho, ex.: `Marca X/design-system/`] · última sincronização: [data, versão]
- **Cores:** primária `#` · secundária `#` · neutra `#` · destaque `#` (CMYK/Pantone se impresso)
- **Tipografia:** título [família, peso] · corpo [família, peso] · legenda
- **Fotografia / iconografia:** 
- **Proibições:** 

## 2b. Fontes lidas
> Todo dado factual da peça (preço, número, data, nome de recurso, endereço, QR) vem de uma fonte do mapa "Onde buscar o que não está aqui" do DS. Dado sem fonte: `[INSERIR: dado de X]` na peça e "sem fonte" aqui. Ao reabrir o projeto, compare a data de cada fonte com a de hoje.

| Informação | Fonte (caminho ou link) | Data da fonte | Lida em | Dado usado na peça |
|---|---|---|---|---|

## 3. Especificação técnica
| Item | Valor |
|---|---|
| Formato(s) | [ex.: A4 retrato, 16 páginas / 1080x1350] |
| Unidade e perfil de cor | [mm, CMYK FOGRA39 / px, sRGB] |
| Sangria e margem de segurança | [3 mm / 5 mm] |
| Resolução | [300 ppi / 72-144] |
| Exportações | [PNG/JPG/PDF via render_html.py; editáveis pedidos: formato e programa] |
| Pós-processamento | [ex.: `pos_pdf.py --toc-pages 2 --offset 0` / nenhum] |
| Critérios de aceite | |

## 4. Ambiente
- **Python:** `C:\Users\<usuario>\anaconda3\python.exe` (já tem pymupdf). O `python` do PATH é o atalho da Microsoft Store e não roda.
- **Script de pós-processamento de PDF:** [caminho do script; padrão: `scripts/pos_pdf.py` da skill designer, copiado para a raiz do projeto]
- **Render:** `render_html.py` (playwright + chromium instalados? [sim/não])
- **Revisão de design:** `revisao_design.py` com `--canal [canal]` [e `--tokens design-system/... ` se houver DS]; exceções aceitas para esta marca: [ex.: "assinatura sangra à direita: intencional"]
- **Editáveis:** programa preferido do usuário para este projeto [Adobe / Affinity / ArtCraft]; presets do Affinity em português, se usado (`FileExportOptions.allPresetNames`)
- **Scripts do projeto:** [ex.: `gerar_peca.js`, `narracao.py`, `mixar.py`, `autoconferencia.py` — o que cada um gera]
- **Dependências de vídeo instaladas?** [sim/não — faster-whisper, opencv-python, rapidocr-onnxruntime]

## 4b. Vídeo e áudio (se houver)
- **Narração:** [Gemini TTS pelo /gerador / voz gravada / sem narração]
- **Voz e configurações:** [voz do Gemini TTS, modelo e texto de estilo usados pelo /gerador — para regravar igual]
- **Blocos de narração vigentes:** `narracao_blocos_V?.md` · pasta `narracao/`
- **Trilha:** [arquivo e licença] · ducking `--reducao [10] dB`
- **Loudness alvo:** [-14 LUFS / -1 dBTP redes · outro: ___]
- **Área segura:** [reels / tiktok / shorts / stories / retângulo]
- **Última autoconferência:** [arquivo, resultado, data]

## 5. Estrutura de pastas
```
{raiz-do-projeto}/
├── instrucoes-do-projeto-{TITULO}.md
├── {TITULO}_{peca}_V1a.html        ← arquivos de trabalho
├── scripts, assets, fontes, pos_pdf.json...  ← apoio
├── insumos/  insumos.json · INSUMOS.md · LICENCAS.md · vigentes/  ← insumos e espaços reservados
├── Apresentação/   ← só o que se mostra ou envia, da versão vigente
├── histórico/      ← apresentações antigas (e editáveis substituídos)
└── editáveis/      ← editáveis pedidos; vídeo e motion em .zip com a mídia
```

## 5b. Insumos
- **Manifesto:** `insumos/insumos.json` · pendentes: [n] · última conferência: [data]
- **Gerações com IA (skill /gerador):** modo escolhido [gerador com aprovação / só prompts / piloto com teto de N créditos] em [data]; lotes pedidos [o que · etapa · data]; créditos usados no projeto: [n]
- **Política de assets da empresa:** [não se aplica / bancos homologados: ___]
- **Créditos obrigatórios:** [ver LICENCAS.md / nenhum]
- **Consistência visual entre insumos de IA:** [personagem, cenário, luz, referência aprovada]

## 5c. Candidatos ao design system
> Ajustes pedidos que parecem regra da marca. Só entram no DS quando o usuário pedir.

| Data | Ajuste | Peça de origem | Status |
|---|---|---|---|

## 5d. Direção de geração (parâmetros aprovados)
> Registro imediato do que foi aprovado, para manter as gerações fiéis neste projeto. Com DS, a fonte é `geracao.md` do DS e aqui ficam só as diferenças e os candidatos; sem DS, esta seção é a direção completa (modelo em `references/direcao-de-geracao.md` da skill designer).

- **Imagem:** bloco de estilo [colar] · modelo [ ] · imagem âncora [arquivo] · fichas de personagem/produto [ ]
- **Vídeo:** bloco de continuidade [colar] · modelo e resolução [ ]
- **Música:** assinatura musical [colar] · faixa âncora [arquivo/link] · ducking [dB, ataque, soltura] · loudness [LUFS]
- **Voz:** ferramenta [ ] · voz + ID [ ] · modelo [ ] · ajustes [estabilidade, similaridade, estilo, velocidade] · direção de estilo fixa ["..."] · sotaque [ ] · pausas [ ] · frase âncora [arquivo]
- **Glossário de pronúncia:** [palavra → grafia lida]
- **Efeitos sonoros:** paleta [colar] · arquivos aprovados [ ]

| Data | Parâmetro aprovado | Peça de origem | Já está no DS? |
|---|---|---|---|

## 6. Decisões aprovadas
- **Direção escolhida:** [V?] — [conceito, por quê]
- **Copy final (palavra por palavra):**
  > 

## 7. Versão atual
| Campo | Valor |
|---|---|
| Versão | V1a |
| Motion: tom de movimento | [sóbria / equilibrada / expressiva] — fonte: [DS / guia / suposição]; exceções: [ ] |
| Motion: etapa atual | [roteiro / telas / vídeo] — aprovados: roteiro_V?, telas_V?, vídeo V? |
| Arquivo de trabalho | `{TITULO}_{peca}_V1a.html` |
| Última modificação registrada | [data e hora do arquivo] |
| SHA-256 registrado | [hash do arquivo de trabalho após a última gravação feita por script] |
| Apresentações vigentes | `Apresentação/...` |
| Editáveis entregues | `editáveis/...` [formato, programa] |

## 8. Histórico de alterações
| Versão | Data | Pedido | O que mudou | Edição manual detectada? | Gerados | Movidos para histórico/ | Apagados |
|---|---|---|---|---|---|---|---|
| V1a, V1b, V1c | | Primeira rodada: 3 direções | [conceito de cada uma] | — | | — | — |

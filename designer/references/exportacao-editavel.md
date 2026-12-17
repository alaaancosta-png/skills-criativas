# Etapa final: editáveis e arquivo para gráfica

A produção acontece em HTML (estáticos, documentos e telas de motion), HyperFrames (motion), EDL + FFmpeg (vídeo) e pptx (apresentações). O editável num programa de edição é uma **entrega final, só quando o usuário pedir** ("quero o editável", "manda em PSD", "converte pro After Effects", "arquivo pra gráfica"), sempre a partir da versão aprovada. Nunca no meio das rodadas.

Gatilho e pergunta: **em qual programa?** (Adobe, Affinity ou ArtCraft) e, se não estiver claro, **qual formato**. Registre a resposta nas instruções do projeto: a próxima vez já sabe.

## Rotas por tipo

| Peça | Formato | Abre em | Rota | Confiança |
|---|---|---|---|---|
| Estático / imagem em camadas | `.psd` | Photoshop, PhotoCraft, Affinity | HTML → camadas renderizadas (fundo, imagens, textos) montadas em PSD pelo PhotoCraft (MCP/CLI) ou pelo Affinity (MCP) | média |
| Estático vetorial | `.vectorcraft` / `.ai` (compatível com PDF) / SVG | VectorCraft; Illustrator abre `.ai` e SVG | HTML → SVG ou PDF → VectorCraft abre e salva `.vectorcraft`/`.ai` | média |
| Estático no Affinity | `.af` | Affinity | Affinity via MCP (só no Claude Code com o app aberto, `affinity.md`): reconstruir a peça aprovada com camadas nomeadas | média |
| Documento / guia | `.idml` | InDesign, DesignCraft | DesignCraft importa e exporta IDML (não testado); alternativa: PDF editável | média-baixa |
| **Arquivo para gráfica** | PDF/X-4 (ou o que a gráfica pedir) | gráfica | VectorCraft headless: abre o PDF/SVG da peça, aplica sangria e CMYK e exporta PDF/X (testado: X-4 com sangria de 3 mm e marcas de corte) ou Affinity | média-alta |
| Motion | `.jsx` + mídia, em `.zip` | **After Effects e EffectCraft** | `assets/modelo-motion.jsx`: só o bloco PROJETO muda, preenchido a partir do mapa de animação; `editaveis.py motion` empacota | média |
| Vídeo editado | XML Final Cut 7 + EDL + SRT + mídia, em `.zip` | Premiere, DaVinci, FilmCraft | `editaveis.py video` a partir da EDL aprovada | média |
| Apresentação | `.pptx` | já é editável | — | — |

Antes de prometer um formato de um app do ArtCraft, confira a documentação técnica de formatos do app (`docs/file-format-parity.md` no repositório dele): o README costuma estar atrasado em relação ao código.

## Arquivo para gráfica (impressos)

O PDF de navegador sai em RGB, sem sangria e sem marcas. Para gráfica:
1. A peça impressa já é desenhada em HTML **com a sangria dentro da prancheta** (prancheta = tamanho final + 3 mm por lado, ou o que a gráfica pedir; texto e logo dentro da margem de segurança). Ver `impressos.md`.
2. Render em PDF (`render_html.py --pdf`).
3. VectorCraft headless (`vectorcraft-cli run --in peca.pdf`): define a sangria do documento, converte as cores para o perfil CMYK da gráfica e exporta com `document.exportPdf {"standard": "pdfX4", "bleed": {"useDocument": true}, "marks": {"trim": true}}`. Confira com o checklist de `impressos.md` (caixa de corte, sangria, fontes, cor).
4. Preto de texto em 100% K: defina no HTML o preto de texto como uma cor marcada e converta para `{c:0,m:0,y:0,k:100}` no VectorCraft.
5. Diga: "preparado no padrão PDF/X-4 com 3 mm de sangria; confirme com a gráfica".

## Motion → `.jsx`

1. Copie `assets/modelo-motion.jsx` para a raiz como `{TITULO}_{peca}_V{n}.jsx` e preencha **só** o bloco `PROJETO` a partir do mapa de animação aprovado: uma camada por elemento (mesmo nome das camadas da tela), chaves com tempo, valor e easing.
2. Mídia citada como `midia/<arquivo>` (insumos vigentes, narração, trilha). Fontes pelo nome PostScript.
3. **Teste no EffectCraft antes de entregar** (Claude Code com o EffectCraft instalado, ou o CLI compilado na sessão):
   ```
   effectcraft-cli script "<caminho completo>/{TITULO}_{peca}_V{n}.jsx" --save-as teste.ecproj
   effectcraft-cli info teste.ecproj
   effectcraft-cli render-frame teste.ecproj --time 2.0 --max-side 480 --out frame_2s.png
   ```
   Passe o **caminho completo** do `.jsx` (com caminho relativo o EffectCraft não sabe a pasta do script e não acha `midia/`). Confira no `info` se todas as camadas e mídias entraram e se o script não listou avisos; compare 2 a 4 frames de repouso com o vídeo aprovado. Diferença grande → corrija o bloco PROJETO.
   Testado (EffectCraft 0.24): texto, retângulo com escala animada, take de vídeo, narração e trilha com volume em keyframes; o easing chega certo nos keyframes ("freio" = 90% de influência, "desacelera" = 75%). Não precisa ligar preferência de acesso a arquivos para importar.
4. `python editaveis.py motion {arquivo}.jsx --saida editáveis/{TITULO}_{peca}_V{n}_motion.zip --midia ...` (falha se faltar mídia).
5. O que não cabe no modelo (efeitos, máscaras, 3D, expressões): acrescente funções ao final do bloco PROJETO só se o usuário pedir esse recurso no editável, e teste no EffectCraft; senão, avise o que não veio.

## Vídeo → `.zip` com XML

`python editaveis.py video montagem_V{n}.json --saida editáveis/{TITULO}_{peca}_V{n}_editavel.zip --voz narracao.wav --trilha trilha.wav --srt legenda.srt`

- Faixas: V1 clipes, A1 áudio dos clipes, A2 voz, A3 trilha com o ducking em keyframes de volume.
- Não vai no XML: reenquadramento por clipe, cor e efeitos. O LEIA-ME diz isso.
- Testado: XML válido e empacotamento. **Não testado** abrindo no Premiere/DaVinci: na primeira entrega, peça ao usuário para confirmar que abriu.

## Entrega

- Tudo vai para `editáveis/` (`entrega-claude-code.md`). Editável de vídeo e de motion sempre em `.zip` com a mídia dentro.
- Nome com a versão da peça aprovada (`_V3_editavel.zip`, `_V3.psd`).
- No chat: envie o arquivo; um `.zip` grande demais para o chat vai pelo Claude Code.
- Uma linha de entrega: formato, programa, o que não veio e se foi testado.
- Se o usuário editar o editável e depois pedir mudança, pergunte se a mudança é no editável dele (pelo MCP do programa, quando houver) ou numa nova versão a partir da produção.

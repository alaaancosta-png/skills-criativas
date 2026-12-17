# Entrega no Claude Code: pastas, versões e instruções do projeto

Vale sempre que a skill estiver rodando no Claude Code (ou quando o prompt de passagem for executado lá).

## 1. Primeira ação do projeto

1. Defina o `{TITULO}` em kebab-case curto (ex.: `guia-marca-x`). Ele entra em todos os nomes de arquivo.
2. Crie, na raiz do projeto, `instrucoes-do-projeto-{TITULO}.md` copiando `assets/instrucoes-do-projeto-TITULO.md` desta skill e preenchendo o que já se sabe do briefing.
3. Se o projeto já tiver esse arquivo, **leia-o inteiro antes de qualquer coisa**. Ele vence o que estiver na memória da conversa. Em seguida, confira a seção "Fontes lidas": compare a data de modificação atual de cada fonte com a registrada. Se mudou, reconfira os dados da peça que vieram dela antes de refazer qualquer coisa, e diga em uma linha o que mudou.
4. Crie na raiz as pastas `Apresentação/`, `histórico/` e `editáveis/` (esta só quando o primeiro editável for pedido).
5. Se o projeto tem design system (link nas instruções ou no prompt de passagem), decida onde fica o espelho (`design-system.md`, seção 3.0: junto dos assets da marca ou na raiz), baixe-o lá e gere o `tokens.css` (`design-system.md`, seção 3). Em toda sessão seguinte, rode a checagem de sincronização antes de produzir.
6. Copie da skill para a raiz os scripts que o projeto vai usar e registre-os na seção Ambiente:
   - estáticos, documentos e telas: `render_html.py` e `revisao_design.py` (dependências: `"C:\Users\<usuario>\anaconda3\python.exe" -m pip install playwright pymupdf pillow numpy` e `-m playwright install chromium`, uma vez);
   - vídeo e narração: `narracao.py`, `transcrever.py`, `edl.py`, `reenquadrar.py`, `mixar.py`, `autoconferencia.py` (dependências: `faster-whisper opencv-python rapidocr-onnxruntime numpy`), ver `edicao-e-audio.md`;
   - insumos: `insumos.py`; editáveis: `editaveis.py`.

## 2. Estrutura de pastas

```
{raiz}/
├── instrucoes-do-projeto-{TITULO}.md
├── {TITULO}_{peca}_V2.html            arquivos de trabalho (HTML das peças e telas, roteiro, EDL, .jsx)
├── fontes/, scripts, configs           apoio usado no projeto
├── design-system/                      espelho do DS (ou dentro da pasta de assets da marca)
├── insumos/                            insumos.json, INSUMOS.md, LICENCAS.md, INS-xx_*, vigentes/
├── Apresentação/                       só o que se mostra ou se envia, da versão vigente
├── histórico/                          apresentações antigas, com a versão no nome
└── editáveis/                          editáveis pedidos (PSD, .af, .ai, IDML, PDF/X, .zip de vídeo e motion)
```

- **Raiz:** os arquivos de trabalho e tudo que é usado para produzir (HTML, roteiro, EDL, `.jsx`, scripts, fontes, projeto HyperFrames).
- **`Apresentação/`:** só os arquivos de visualização ou envio da **versão vigente** (PNG, JPG, PDF, PPTX, MP4, MP3...). O `.pptx` entra aqui porque é o arquivo que se envia.
- **`histórico/`:** toda apresentação que sai de `Apresentação/` vem para cá, com o nome intacto (o nome já leva a versão). Nada é apagado de `histórico/` sem o usuário pedir.
- **`editáveis/`:** só o que o usuário pediu na etapa de editáveis (`exportacao-editavel.md`). Vídeo e motion sempre em `.zip` com a mídia dentro. Um editável substituído por versão nova vai para `histórico/`.
- Mesmo nome-base entre arquivo de trabalho, apresentação e editável: `{TITULO}_{peca}_V2.html` → `Apresentação/{TITULO}_{peca}_V2_feed-4x5.png` → `editáveis/{TITULO}_{peca}_V2.psd`. Peça com várias páginas em PNG: sufixo `_p01`, `_p02`.

## 3. Versionamento

Insumos não levam V: o ID `INS-xx` é estável e o arquivo vigente é o mais recente entregue. Trocar um insumo depois da peça aprovada gera nova versão da **peça**.

| Momento | Arquivos de trabalho (raiz) | Apresentações |
|---|---|---|
| Primeira rodada | Três direções `V1a`, `V1b`, `V1c` | Cada uma em `Apresentação/` |
| Usuário escolhe uma (ex.: V1b) | Apaga os de V1a e V1c; V1b mantém o nome | V1a e V1c vão para `histórico/` |
| Usuário pede alteração | Cria `V2` (próximo número); **os antigos ficam** na raiz | As da versão anterior vão para `histórico/` |
| Alteração pedida com opções | `V2a`, `V2b`... e, na escolha, a mesma regra | Idem |
| Kit com várias peças | Numeração por peça; peça que não mudou não ganha versão nova | Só as peças que mudaram vão para o histórico |
| Motion | Numeração por etapa: `roteiro_V1`, `telas_V1`, vídeo `V1` (`motion-3-etapas.md`) | Storyboards e vídeos antigos vão para `histórico/` |
| Editável novo de uma versão nova | — | O editável anterior sai de `editáveis/` para `histórico/` |

Ao mover ou apagar, liste no chat o que foi para o histórico e o que foi apagado, e grave nas colunas do histórico do projeto. A ordem do usuário ("escolho a V1b", "altera X") já é a autorização; não peça confirmação de novo.

## 4. Edição manual do arquivo de trabalho (checar antes de regerar)

O usuário às vezes edita o arquivo de trabalho direto (o HTML de uma peça, o roteiro, a EDL, um `.jsx`). Regerar do zero apagaria esse trabalho.

**Antes de qualquer nova versão:**
1. Calcule o SHA-256 e leia a data de modificação do arquivo vigente:
   ```
   "C:\Users\<usuario>\anaconda3\python.exe" -c "import hashlib,sys,os,datetime as d;f=sys.argv[1];print(hashlib.sha256(open(f,'rb').read()).hexdigest(), d.datetime.fromtimestamp(os.path.getmtime(f)))" "{arquivo}"
   ```
2. Compare com "Versão atual" nas instruções.
3. **Igual** → gere a nova versão normalmente.
4. **Diferente** → houve edição manual:
   - Compare o arquivo com a última versão gerada (diff do texto) e identifique o que mudou. Se não der para saber, pergunte.
   - Diga ao usuário, em uma ou duas linhas, o que foi detectado.
   - **Parta do arquivo editado**: copie-o como a nova versão e aplique a alteração pedida em cima dele.
   - Marque "sim — [o que mudou]" na coluna "Edição manual detectada?".
5. Depois de salvar a nova versão, grave o novo hash e a data em "Versão atual".

Editáveis entregues em `editáveis/` (PSD, `.af`...) seguem a mesma ideia: se o usuário pedir mudança depois de editar um deles, pergunte se a mudança é no editável dele ou numa nova versão a partir do arquivo de trabalho.

## 5. Renderização e pós-exportação

- **Estáticos, documentos e telas:** `render_html.py` gera PNG/JPG/PDF em `Apresentação/` (PDF com links e, em documentos, marcadores do sumário). Fontes da marca com `@font-face` local; o script avisa se alguma não carregar.
- **Revisão de design antes de renderizar para `Apresentação/`:** `revisao_design.py {arquivo}.html --canal <canal>` (`revisao-design.md`). Só renderiza com 0 falhas. Relatório e imagens anotadas (`*_revisao.md/.json/.png`) ficam na raiz; os da versão anterior podem ser sobrescritos.
- **PDF de outro programa sem links** (ex.: um PDF exportado pelo Affinity na etapa de editáveis): rode `pos_pdf.py` antes de entregar (formato no cabeçalho do script).
- **Python.** Use sempre `C:\Users\<usuario>\anaconda3\python.exe` (já tem pymupdf). O `python` do PATH é o atalho da Microsoft Store e não roda. Se o caminho não existir, diga e pergunte qual usar; não instale outro Python.

## 6. Atualização das instruções

A cada rodada, atualize no mínimo: "Versão atual", uma linha nova no "Histórico de alterações", "Fontes lidas" (toda fonte lida de novo) e, se mudou, "Decisões aprovadas" (copy palavra por palavra). O histórico nunca é reescrito, só cresce.

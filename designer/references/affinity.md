# Affinity (.af) via MCP

**Só na etapa de editáveis** (`exportacao-editavel.md`): quando o usuário pede o `.af` de uma peça aprovada, ou o arquivo para gráfica no Affinity. A produção acontece em HTML; aqui a peça aprovada é reconstruída no Affinity com camadas nomeadas, a partir do HTML e dos tokens. Salve o `.af` em `editáveis/` (não na raiz) e exporte prévias só se pedirem.

## 1. Onde ele existe

O MCP do Affinity (by Canva) é **local**: roda dentro do app aberto na máquina do usuário e responde em localhost. Por isso:
- **Claude Code** e **Claude Desktop** na mesma máquina → alcançam o MCP.
- **Chat na nuvem** → não alcança. Faça rascunho e passagem (Etapa 8 do SKILL.md).

Os nomes exatos das ferramentas mudam entre versões. Não presuma: procure por "affinity" no ToolSearch e leia a descrição de cada ferramenta antes de usar. O MCP também expõe documentação e scripts de biblioteca; leia-os antes do primeiro script da sessão.

## 2. Setup (passar ao usuário quando faltar)

1. No Affinity: **Settings > Model Context Protocol > Enable Affinity MCP**. Escolher as permissões e reabrir o app se for pedido.
2. Permissões que precisam estar ligadas para esta skill: **acesso a arquivos** (desligado por padrão; sem ele não dá para salvar o `.af` nem importar assets). Os recursos de IA do Canva ficam desligados: geração com IA é só pela skill /gerador.
3. Claude Desktop: instalar o conector oficial do Affinity em Connectors.
4. Claude Code: adicionar o servidor local. Comando de referência (confirmar porta na tela de configurações do Affinity):
   ```bash
   claude mcp add --scope user --transport sse affinity http://localhost:6767/sse
   ```
5. O app precisa estar **aberto** durante todo o trabalho.

Limitações conhecidas (versão beta, confirmar na versão instalada): acesso a arquivos restrito a pastas liberadas; scripts não fazem pinceladas, cliques ou atalhos de teclado; parte das ferramentas generativas não tem comando por script.

## 3. Fluxo de produção

1. **Criar o documento certo de primeira** — tamanho final, unidade (px para digital; mm para impresso e documento), orientação, número de páginas/pranchetas, perfil de cor (sRGB para digital; CMYK para impresso, perfil indicado pela gráfica), DPI (72/144 para tela; 300 para impressão), sangria e margens. Converter depois quase sempre estraga cor e layout.
2. **Estrutura antes de conteúdo**:
   - Peça única: grid e guias, depois camadas.
   - Documento/guia: **páginas-mestre** (capa, abertura de capítulo, página de conteúdo, página de dado), **estilos de parágrafo e caractere** (título, subtítulo, corpo, legenda, nota), **estilos de cor** com os tokens da marca, numeração automática e sumário.
3. **Camadas nomeadas e agrupadas** por função (`fundo`, `foto-principal`, `headline`, `cta`, `logo`, `sangria-extensao`). O `.af` é entregue para o usuário editar; camada "Layer 37" é dívida para ele.
4. **Assets**: importar da pasta liberada. Logo vetorial sempre que existir. Fotos com resolução efetiva suficiente para o tamanho final (impresso: 300 ppi efetivos).
5. **Texto**: frames de texto ligados a estilos, nunca formatação manual solta. Em documento longo, fluxo de texto entre frames.
6. **Salvar o `.af`** em `editáveis/` com o nome da versão aprovada: `{TITULO}_{peca}_V3.af` (pastas em `entrega-claude-code.md`).
7. **Exportar** (só se pedirem, ex.: PDF para gráfica) para `editáveis/`. Os presets estão **em português** (ex.: `PDF (digital - alta qualidade)`, `PNG`): liste com `FileExportOptions.allPresetNames` e use o nome exato retornado. Conforme o destino:
   | Destino | Exportação |
   |---|---|
   | Rede social / web | PNG (ou JPG de alta qualidade para foto) no tamanho exato, sRGB |
   | Impressão | PDF/X (X-4 ou o que a gráfica pedir) ou o preset "press ready", com sangria e marcas de corte se a gráfica pedir, fontes incorporadas |
   | Documento digital | PDF com marcadores, links internos e hiperlinks ativos, imagens comprimidas para tela |
   | Documento para imprimir | Seguir a linha "Impressão" |
8. **Pós-processar PDFs com links**: o Affinity não grava links no PDF. Com sumário, índice, URLs ou referências cruzadas, rodar o script registrado nas instruções do projeto (padrão: `scripts/pos_pdf.py` da skill) com `C:\Users\<usuario>\anaconda3\python.exe`.
9. **Prévia para conferência**: exportar um PNG pequeno por página/peça e conferir (Etapa 7).

## 4. Desdobramento de kit

Uma prancheta por formato no mesmo `.af`, com nomes (`feed-4x5`, `story-9x16`, `banner-1200x628`). Recompor em cada prancheta, sem escalar o grupo inteiro. Peças digital e impressa da mesma campanha: arquivos separados (RGB e CMYK).

## 5. Quando o MCP falha

- Sem resposta → app fechado ou MCP desligado: pedir para abrir o Affinity e ligar o MCP.
- Erro de arquivo → pasta não liberada nas permissões.
- Comando inexistente → ler a documentação exposta pelo próprio MCP e adaptar; não inventar comando.

# Design system: uma fonte da verdade, duas cópias

| | Design system no Claude (padrão) | Versão em arquivo |
|---|---|---|
| Onde | Artifact do tipo **Design System** | Pasta `design-system/` no lugar definido pela seção 3.0: junto dos assets da marca, se existirem; senão, na raiz do projeto |
| O que é | **Fonte da verdade**; o usuário vê e edita na página | Espelho exato dos arquivos `project/` do artifact + `sync.json` |
| Formato | `tokens.json`, `README.md`, seções `*.md`, `components/`, `assets/`, `design-system.json` | Os mesmos arquivos, nos mesmos caminhos (sem o prefixo `project/`) |

O design system guarda as regras visuais e o mapa de onde buscar o resto. Informação que muda com o tempo (preço, versão, recursos, fase, campanha) nunca é copiada para ele: fica na fonte, e o design system diz qual é.

Mesmo formato dos dois lados: sincronizar é copiar, nunca traduzir. Como escrever cada arquivo (formato de `tokens.json`, índice, assets, capa, limites) é definido pelo **`SKILL.md` do próprio tipo Design System**. Leia-o do tipo a cada criação ou revisão em vez de confiar em memória: o formato pode mudar entre versões.

---

## 1. Criar (no início do projeto, com pergunta)

Depois das rodadas de marca (Etapa 2) e dos insumos de identidade, **antes da primeira peça**:

1. Liste os Design Systems existentes (Artifact `list`, type "Design System"). Se houver um da marca, ofereça usá-lo e pule para "Espelhar".
2. Pergunte (múltipla escolha):
   - **Criar design system para este projeto** (recomendado quando a marca vai ter mais de uma peça ou vai voltar);
   - **Não, é pontual**: a marca fica só no `instrucoes-do-projeto` (seção Marca), sem DS;
   - **Usar um que já existe**: liste pelo nome.
3. Criar: siga o `SKILL.md` do tipo. Uma chamada com o `type_url` e o título (nome da marca), depois os arquivos a partir das fontes reais: guia anexado, logos copiados (nunca redesenhados; marca criada no fluxo de identidade usa os arquivos do pacote do logo aprovado, `identidade-de-marca.md` seção 11), tokens com valores exatos e nota de uso em cada um, README como brand book, capa.
   - Com pouco material, faça o sistema pequeno que o tipo descreve e diga o que ficou suposto.
   - Inclua o que esta skill coleta e o tipo comporta:
     - a seção **"Onde buscar o que não está aqui"** no `README.md` (seção 1b);
     - seções `.md` de fotografia e ilustração, iconografia, layout, motion (com o tom de movimento e as técnicas liberadas e proibidas, `movimento.md`), voz e proibições;
     - grupo de assets `Referencias` com as referências visuais aprovadas;
     - estilo de insumos (critérios para ícones e sons);
     - **`geracao.md` — direção de geração**: blocos fixos de prompt e configurações para imagem, vídeo, música, efeitos e voz, no modelo de `direcao-de-geracao.md`. O que ainda não foi decidido fica `a definir na primeira geração aprovada`.
4. **Espelhe** (seção 3) se estiver no Claude Code. No chat, o espelho nasce quando o projeto for para o Claude Code.

Projeto pontual que depois vira recorrente: ofereça criar o DS a partir do que está no `instrucoes-do-projeto`.

## 1b. Seção "Onde buscar o que não está aqui"

Todo design system tem esta seção, no `README.md`, logo depois da apresentação da marca. Ao criar um design system, ou ao abrir um que não a tenha, crie-a e avise em uma linha.

**Informação** — `pergunta | fonte | muda quando`. No mínimo:
- o que o produto ou serviço faz hoje;
- preço e oferta;
- público;
- momento da marca (lançamento, promoção, fase);
- decisões de texto já tomadas;
- telas ou fotos reais do produto.

**Materiais** — `material | pasta`. No mínimo: logos, ícones, ilustrações, fotos, capturas, fontes, trilhas e peças anteriores.

Regras:
- A seção diz **onde** está cada informação, nunca o valor dela (o preço, a versão, a lista de recursos ficam na fonte).
- Fonte ou pasta que o usuário não informou: pergunte. Sem resposta, escreva "a definir". Nunca invente um caminho.
- As duas tabelas são atualizadas na mesma sessão, sem esperar pedido, quando surgir material novo, uma pasta mudar de lugar ou uma fonte de informação mudar de lugar (seção 2, exceções).

## 2. Atualizar: só quando o usuário pedir

O DS **não muda sozinho**. Ajuste visual numa peça ("aumenta esse título", "troca o verde") fica na peça e no histórico do projeto, mesmo que pareça regra.

**Gatilho:** pedido explícito para registrar no design system. Exemplos: "atualiza no DS", "salva isso no design system", "isso vale para a marca", "registra essa regra".

**Exceções (sem pedido, sempre avisando em uma linha o que mudou):** criar a seção "Onde buscar o que não está aqui" num DS que não a tem (seção 1b) e atualizar as tabelas dela quando surgir material novo, uma pasta mudar de lugar ou uma fonte de informação mudar de lugar. Siga o procedimento de registro abaixo, publicando só o `README.md`. Uma pergunta nova na tabela de informação, ou qualquer outra mudança no DS, continua dependendo de pedido.

**Sem interromper:** quando um ajuste pedido parecer regra da marca, anote uma linha em `instrucoes-do-projeto` → "Candidatos ao design system" (data, o ajuste, peça de origem). Não pergunte no meio do trabalho. Ao fechar a rodada, só se houver candidatos novos, mencione em uma linha que existem, sem pedir decisão. O usuário decide quando e se registra.

**Procedimento ao registrar** (os dois lados, sempre juntos):
1. Leia o estado atual do artifact (o índice e cada arquivo que vai mudar), nunca de uma cópia antiga: o usuário pode ter editado na página.
2. Aplique **só** o que foi pedido, nas palavras do usuário. Uma regra de texto vai na seção certa (ex.: pontuação depois de trecho em Bold → seção de tipografia + README, se for regra geral). Uma mudança de valor vai no token, com a nota de uso atualizada.
3. Publique no artifact conforme o `SKILL.md` do tipo: só os arquivos alterados, o índice por último, `lastChange` com `by` = usuário, `via` = "Claude" ou "Claude Code" e `note` = a regra em uma frase.
4. Grave os mesmos arquivos em `design-system/` e rode `ds_sync.py registrar` com a versão nova do artifact (Claude Code).
5. Tire o item da lista de candidatos, se estava lá, e registre no histórico do projeto.
6. Confirme em uma linha o que mudou e onde ("Tipografia: pontuação após Bold também em Bold. Artifact e pasta atualizados.").

Geração aprovada (voz, trilha, imagem âncora): os parâmetros exatos vão na hora para o histórico do projeto (seção 5d das instruções), o que já garante a fidelidade dentro do projeto; para o DS, viram candidatos, como qualquer regra.

Peças já entregues **não** são refeitas automaticamente com a regra nova; pergunte se alguma deve ser atualizada (vira nova versão dela).

## 3. Espelho e sincronização (Claude Code)

Nos comandos abaixo, `design-system` é o caminho escolhido em 3.0 (pode ser `Marca X/design-system`).

### 3.0 Onde fica a pasta (decida antes de criar ou baixar)
1. **Caminho já registrado** em `instrucoes-do-projeto` (Marca → espelho): use-o.
2. Senão, rode na pasta do projeto que o usuário escolheu:
   ```
   python ds_sync.py localizar . --url <link do DS> --marca "<nome da marca>"
   ```
   O script procura, ignorando `Apresentação/`, `insumos/vigentes/`, `node_modules` e similares:
   - **espelho existente do mesmo DS** (pasta com `sync.json` apontando para o mesmo link) → use, nunca crie outro;
   - **DS em arquivo sem `sync.json`** (`tokens.json` + `design-system.json`) → compare com o artifact antes de usar e pergunte qual vale se divergirem;
   - **pasta que já guarda os assets da marca**, pontuada por nome (marca, brand, identidade, logos, fontes, guia...), arquivos de logo, fontes e guia em PDF. Quando os assets estão em subpastas (`Marca/Logos`, `Marca/Fontes`), a recomendada é a pasta-mãe → crie `design-system/` **dentro dela**;
   - nada disso → `design-system/` na raiz do projeto.
3. Se o projeto escolhido parece ser parte de uma pasta maior da marca (ex.: `Marca X/reels-novembro/`), rode `localizar` também uma ou duas pastas acima. Um espelho por marca, compartilhado entre os projetos dela, é melhor que um por projeto.
4. **Empate, espelho de outro DS ou pasta fora da escolhida** → pergunte, mostrando as opções que o script listou. Não mova nem renomeie as pastas de assets do usuário: o DS entra ao lado delas.
5. Registre o caminho no `instrucoes-do-projeto` (Marca → espelho). Ele não muda depois sem o usuário pedir.

### Baixar (artifact → pasta)
1. `Artifact list` com `scope: "files"` no link do DS → versão atual e caminhos.
2. `Artifact read` com `paths`: todos os arquivos sob `project/` (exceto os gerados pela página: `tokens.css`, `manifest.json`, `api/`).
3. Assets: para cada registro em `design-system.json` → `assetGroups.<Grupo>.files`, `Artifact read` com o `blob` como `path`, salvando em `design-system/assets/<Grupo>/<name>`.
4. Copie tudo para `design-system/` sem o prefixo `project/`.
5. `python ds_sync.py registrar design-system --url <link> --versao <versão> --direcao baixou`.
6. `python ds_sync.py css design-system` → `design-system/_gerado/tokens.css` para HyperFrames e HTML. É derivado local: não sincroniza.

### Checagem obrigatória antes de produzir qualquer peça no Claude Code
1. `python ds_sync.py estado design-system` (mudanças na pasta desde a última sincronização).
2. `Artifact list scope:"files"` → versão do artifact × `versao` em `sync.json`.
3. Decida:

| Artifact mudou? | Pasta mudou? | Ação |
|---|---|---|
| não | não | Segue |
| sim | não | Baixa (o usuário editou na página) e diz em uma linha o que mudou |
| não | sim | Mostra a diferença; se o usuário confirmar, sobe para o artifact (procedimento da seção 2, passos 3 e 4, com `--direcao subiu`) |
| sim | sim | Mostra os dois lados e pergunta qual vale; nunca sobrescreve sem resposta |

### Sem acesso ao artifact numa sessão
Grave a mudança pedida na pasta, rode `ds_sync.py pendente --nota "<o que mudou>"` e avise em uma linha. Na próxima sessão com acesso, a checagem mostra o pendente e sobe.

### No chat
Não há pasta: o pedido de registro atualiza só o artifact. O prompt de passagem para o Claude Code inclui o link do DS e a instrução de baixar o espelho como primeiro passo.

## 4. Como cada produção usa o DS

| Produção | Lê de |
|---|---|
| Qualquer peça | `README.md` inteiro primeiro (regras e "Onde buscar o que não está aqui"), depois `tokens.json`; os dados factuais, das fontes que o mapa indica |
| Editável no Affinity, Photoshop ou ArtCraft (etapa final) | `tokens.json`: crie no documento os estilos de cor e de texto com os nomes dos tokens, para o usuário editar pela paleta |
| HyperFrames / HTML | `_gerado/tokens.css` (variáveis CSS, temas por `data-theme`, classes `.ds-<grupo>-<estilo>`) |
| pptx | Cores do tema e fontes do arquivo a partir dos tokens |
| Prompts de insumos, pacote do /gerador, blocos de narração, candidatas de música | `geracao.md` (blocos fixos, colados sem reescrever) + paleta em hex e proibições |
| Autoconferência e checklist | Contraste e proibições do README |

Valor que a peça precisa e o DS não tem: use o mais próximo do sistema, marque `Suposição:` e anote em "Candidatos ao design system". Não invente token novo no DS.

# Identidade de marca: da ideia ao sistema

Fluxo para **criar ou evoluir uma marca**: proposta de marca, identidade visual, logo, naming com identidade, rebranding, sub-marca, identidade de campanha, evento, produto ou pessoa. Ele começa onde o usuário estiver. Pode partir de um conceito ou modelo de negócio, ou de pontos já resolvidos (nome, posicionamento, paleta, logo antigo).

Princípio: **estratégia antes do símbolo**. O logo é uma das últimas decisões. Logo desenhado antes de saber para quem a marca fala, contra quem ela compete e o que ela promete acaba escolhido por gosto, e gosto não se defende numa apresentação.

Este fluxo substitui as Etapas 1 a 5 do SKILL.md para pedidos de marca. Revisão de design (6b), revisores independentes (6c), insumos, /gerador, redator, pptx e entrega seguem as regras de sempre.

Duas skills irmãs trabalham dentro dele, em pontos fixos:
- **redator**: voz da marca, mensagens-chave, lista longa de nomes, tagline e textos das aplicações (seções 4b, 5 e 9). É carregado direto, sem pergunta, como em qualquer pedido de texto.
- **/gerador**: imagens do moodboard dos territórios (seção 6), **prompts-base** de fotografia e, se a marca usar, de ilustração, imagem gerada e vídeo (seção 8b), e mockups de produto (seção 9). Nunca é carregado sem a pergunta de modo (`insumos.md`, 2b).

Vetores (logo, ícones, grafismos, ilustração simples) seguem `vetores.md` e são conferidos com `scripts/vetor.py`.

---

## 0. Quando entra e quando não entra

| Situação | Caminho |
|---|---|
| "Cria uma marca / um logo / a identidade para X" | Este fluxo |
| Marca existe, mas quer modernizar, ajustar ou trocar | Este fluxo, seção 12 (rebranding) |
| Marca com guia ou design system, e o pedido é uma peça | Fluxo normal (Etapas 1 a 7) |
| Empresa sem marca que pede só uma peça ("faz um post pra minha loja") | Pergunte: **peça pontual** (formulário curto da Etapa 2) ou **criar a marca antes** (este fluxo). Não comece a identidade sem o usuário pedir |
| Logo pronto, falta o resto do sistema | Este fluxo, a partir da seção 8 |

### Ritmo: completo ou expresso
Pergunte no início, junto com o inventário (seção 1):

- **Completo, por portões** (recomendado para marca que vai ao mercado). Cada etapa é aprovada antes da próxima: plataforma e voz → nome → território → logo → sistema e prompts-base → proposta.
- **Expresso, uma rodada.** Imersão rápida (5 concorrentes e um repertório curto), plataforma em 5 linhas, voz resumida pelo redator (tom é / não é e 3 frases) e 3 propostas completas, cada uma com território, logo e 3 aplicações. Há um portão só, e depois o sistema da escolhida, com os prompts-base de fotografia. Serve para teste de conceito, portfólio, TCC ou ideia em validação. Avise em uma linha o risco: a marca é escolhida com menos estratégia por trás.

---

## 1. Ponto de partida: inventário do que já existe

Antes de qualquer briefing, descubra o que já está decidido. Use o card de múltipla escolha ("Quais destes já estão definidos?", várias opções) e peça para colar ou anexar cada item marcado.

| # | Item | Exemplos do que o usuário traz |
|---|---|---|
| 1 | Conceito ou modelo de negócio | pitch, canvas, descrição em 2 frases |
| 2 | Público | persona, segmento, pesquisa |
| 3 | Concorrentes | lista, prints |
| 4 | Posicionamento e proposta de valor | frase de posicionamento, diferencial |
| 5 | Personalidade e tom de voz | atributos, arquétipo, guia de voz |
| 6 | Arquitetura | marca-mãe, endosso, linha de produtos |
| 7 | Nome | nome escolhido, lista de candidatos |
| 8 | Tagline | assinatura verbal |
| 9 | Logo | logo atual, rascunho, esboço à mão |
| 10 | Cores e tipografia | paleta, fontes, referências |
| 11 | Pontos de contato prioritários | app, loja física, embalagem, redes, fachada, uniforme |

Classifique cada item em um de três estados e mostre o resultado ao usuário em um bloco curto, para ele corrigir:

- **Travado.** Entra como dado e não é refeito. Só aponto risco concreto e verificável, e o usuário decide. Exemplos: marca igual registrada na mesma classe, cor idêntica à do concorrente direto, fonte sem licença para logo, nome com conotação ruim em outro idioma do mercado-alvo.
- **Rascunho.** É ponto de partida, e posso propor ajuste. Digo em uma linha o que mudou e por quê.
- **Aberto.** Eu crio.

Regras de dependência (o que espera o quê):
- Sem nome definido, não há logo. Um logotipo é o desenho de um nome.
- Sem território aprovado, não há paleta nem tipografia final.
- Sem plataforma, mesmo enxuta, não há território, porque os atributos da personalidade são o critério para julgar as direções.
- Item travado que conflita com outro travado (ex.: posicionamento premium e paleta de varejo popular): aponte antes de produzir, sem escolher um lado.

### Matriz de entrada

| O usuário chega com | Etapas que rodam | Primeiro portão |
|---|---|---|
| Só a ideia ou o modelo de negócio | 2 → 11, completo | Plataforma |
| Plataforma definida (público, posicionamento, personalidade) | Resumo da plataforma em 1 página para confirmar → 5 (se o nome estiver aberto) → 6 → 11 | Confirmação da plataforma |
| Nome definido, resto aberto | 2, 3, 4 → checagem do nome (5.4), sem refazer → 6 → 11 | Plataforma |
| Nome e posicionamento definidos | Imersão curta (3) → 6 → 11 | Territórios |
| Nome, posicionamento e paleta ou fonte | Imersão curta → 6 com o que está travado fixo em todos os territórios → 7 → 11 | Territórios |
| Logo existente que precisa evoluir | 12 (diagnóstico de equity) → nível de mudança → 6 ou 7 → 11 | Diagnóstico + nível |
| Logo aprovado, falta o sistema | 8 → 11 | Sistema |

Em qualquer linha: voz aberta passa pela seção 4b antes do nome e do território; sistema aberto passa pela rodada "Universo visual" do briefing (seção 2), pelo sistema (8) e pelos prompts-base (8b).

---

## 2. Briefing (só o que estiver aberto)

Rodadas pelo card de perguntas, como na Etapa 1. Pergunte só o que o inventário deixou aberto.

**Bloqueantes:**
1. **O que é**: negócio ou conceito em 2 frases, o que vende e como ganha dinheiro.
2. **Para quem**: público principal e o momento em que ele encontra a marca.
3. **Por que é diferente**: o que só esta marca faz, ou faz melhor.
4. **Onde a marca vive**: os 3 a 5 pontos de contato mais importantes. Isso decide o tipo de logo: ícone de app pede símbolo, fachada pede leitura à distância, bordado pede poucos detalhes.
5. **Alcance**: bairro, cidade, país ou internacional. Afeta o naming, o domínio e o registro.

**Extras (só os que faltarem):**
- Concorrentes que o usuário conhece; marcas que ele admira, de qualquer setor, e o porquê.
- O que a marca **nunca** pode parecer.
- Restrições: setor regulado, marca-mãe com guia, prazo, produção barata (impressão em 1 cor, carimbo, bordado, gravação a laser).
- Ambição: marca de produto único ou guarda-chuva para uma linha futura.

**Universo visual e sensorial** (uma rodada própria; cada item recebe *sim*, *não* ou *não sei, propõe você*):

| Pergunta | Por que importa |
|---|---|
| **Fotografia**: a marca vai usar foto? Qual o papel dela (protagonista ou apoio)? Mostra pessoas, produto, lugares, bastidores? Vai ter ensaio próprio, banco de imagem, foto gerada por IA ou uma mistura? | Decide a direção de fotografia, o prompt-base do /gerador e se precisa de um briefing para fotógrafo |
| **Ilustração**: usa? Onde (site, embalagem, redes, app)? Algum estilo que agrada ou que é proibido? | Decide se há guia de ilustração e prompt-base de ilustração |
| **Iconografia**: precisa de ícones? Onde (app, site, sinalização, embalagem, cardápio)? Quantos, por alto? | Decide o tamanho do conjunto de ícones e o estilo (`vetores.md`, seção 2) |
| **Grafismos e padrões**: a marca vai ter elementos de apoio (padrão, moldura, textura)? | Entra no sistema derivado do logo |
| **Movimento e vídeo**: logo animado, vinhetas, Reels, vídeos institucionais? | Decide princípios de motion e prompt-base de vídeo |
| **Som e voz**: assinatura sonora, trilha própria, narração com voz fixa? | Decide os blocos de música e voz da direção de geração (só se a marca pedir) |
| **Produto físico ou embalagem**: existe? Tem foto real? | Decide se as aplicações precisam de mockup de produto pelo /gerador (seção 9) |

Preencher lacunas segue a Etapa 1: assuma o mais provável, marque `Suposição:` e siga. Exceções: o "o que é" e o "para quem" sempre se perguntam.

---

## 3. Imersão (pesquisa do setor)

Uma marca só é distinta em relação às outras. A imersão é rápida (no modo expresso, 5 concorrentes) e sempre vem antes de qualquer desenho.

1. **Concorrentes**: 5 a 10 diretos e indiretos, por busca na web e no site de cada um (pelo navegador, com captura, quando a busca não mostrar o logo). Registre em `imersao.md`: nome, link, tipo de logo (logotipo, símbolo + nome, monograma, emblema), cores dominantes em hex aproximado, família tipográfica (serifa, sem serifa, manuscrita, display), tom e promessa principal.
2. **Mapa visual do setor**: 2 eixos escolhidos a partir do briefing (ex.: tradicional ↔ moderno, acessível ↔ premium, técnico ↔ humano), com os concorrentes posicionados. Mostre como visual inline no chat ou como slide da proposta.
3. **Códigos do setor**, em três colunas:
   - **Obrigatório**: o que o público espera para confiar (solidez em finanças, limpeza em saúde).
   - **Clichê**: o que todo mundo usa e não diferencia mais. Exemplos: verde e folha em sustentabilidade; escudo em seguros; lâmpada em inovação; engrenagem em indústria; check e onda em tecnologia; aperto de mão em consultoria.
   - **Espaço livre**: cor, forma ou tom que ninguém ocupa.
4. Posicionamento aberto: use a skill **marketing:competitive-brief** para a análise de mensagem dos concorrentes.
5. **Repertório criativo** (busca nova a cada projeto, nunca uma lista pronta). Pesquise na web direções criativas, estilos visuais, movimentos de arte e design, tendências atuais de identidade, tipografia, fotografia, ilustração e iconografia, e marcas de **outros setores**, a partir dos atributos da plataforma e do espaço livre do mapa. Fontes: publicações e premiações de design, portfólios de estúdios, catálogos de fundições tipográficas, acervos de museus e de movimentos de design. Para cada direção que puder servir, registre em `imersao.md` (seção "Repertório"): o nome da direção ou do estilo, 1 linha do que ela é, o link e **o que dela serviria a esta marca**.
   - Filtro de longevidade: marque o que é tendência que envelhece rápido. Marca dura anos; tendência pode entrar num elemento de apoio, raramente no logo.
   - Use o que servir e descarte o resto. Nos territórios (seção 6) e no sistema (seção 8), o racional diz qual direção do repertório inspirou cada escolha.
   - Referência é ponto de partida, nunca modelo para copiar: nenhuma peça, logo ou ilustração de terceiros é reproduzida.
   - Na hora de definir fotografia, ilustração e ícones (seção 8), volte ao repertório e, se faltar, faça uma busca curta só daquele item.

A imersão serve para mapear, nunca como banco de referência visual: nenhum elemento de concorrente entra numa direção. As fontes ficam listadas em `imersao.md`.

---

## 4. Plataforma de marca (se aberta ou em rascunho)

O que é decidido aqui vira o critério de todas as escolhas visuais. Entregue em **1 página**: um bloco no chat no modo expresso, ou o primeiro slide da proposta no modo completo.

| Componente | Formato |
|---|---|
| **Propósito** | 1 frase: por que a marca existe além de vender |
| **Posicionamento** | Para [público] que [necessidade], [marca] é [categoria] que [diferencial], porque [prova]. |
| **Proposta de valor** | O benefício principal em uma linha, do ponto de vista do cliente |
| **Personalidade** | 3 a 5 atributos, cada um com **é / não é** (ex.: "próxima, não informal demais") |
| **Arquétipo** (opcional) | Um apoio para alinhar, não uma fórmula; só se o usuário gostar do recurso |
| **Voz da marca** | Pela skill **redator** (seção 4b), logo depois da plataforma |

**Testes antes de mostrar:**
- **Troca de nome:** com o nome de um concorrente no lugar, a frase de posicionamento continua verdadeira? Se sim, ela é genérica e precisa ser refeita.
- **Atributo inútil:** um atributo que nenhum concorrente negaria ("qualidade", "confiança", "inovação") não diferencia nada. Troque por um que tenha um contrário possível.

**Portão: plataforma aprovada.** É texto, então não passa pelos revisores visuais. O autor confere contra a imersão antes de mostrar.

---

## 4b. Voz da marca (skill redator)

Com a plataforma aprovada (ou travada), **carregue a skill redator** e passe o pacote, para ela não perguntar de novo: plataforma (1 página), público, imersão (concorrentes, tom de cada um e espaço livre), alcance, setor e restrições. Diga que **não existe guia de comunicação: a tarefa é criá-lo**.

Peça ao redator:
1. **Definição de tom de voz**, no formato dele: arquétipo principal e secundário, tom em pares é / não é, vocabulário da casa e vetado, gramática (tratamento, pessoa verbal, emoji, caixa alta, pontuação) e três frases de exemplo no mesmo tema, escritas na voz.
2. **Mensagens-chave**: de 3 a 5 frases que a marca repete em todo lugar (o que é, para quem, por que ela).
3. **Pitch** em 2 frases, para apresentar a marca.
4. **Manifesto curto**, só se o usuário quiser.

O redator roda a revisão dele (anti-IA e revisores de voz e texto). A voz também precisa passar no teste da troca de nome: se servir ao concorrente, é genérica.

**Portão: voz aprovada.** Pode ser mostrada junto com a plataforma, num bloco só. A voz aprovada vira a seção de voz do design system e um slide da proposta, e é o briefing do redator nas próximas chamadas deste fluxo: lista longa de nomes (5.3), tagline (5.5) e textos das aplicações (9).

---

## 5. Naming (se o nome estiver aberto)

### 5.1 Critérios
Derivados da plataforma e do alcance:
- curto e fácil de dizer e soletrar em português (e em inglês, se o alcance for internacional);
- sem conotação ruim nas línguas do mercado;
- distinto no setor (não começa nem termina igual ao concorrente);
- com espaço para crescer (não prende a marca a um produto se ela pretende ter vários);
- disponível (5.4).

### 5.2 Rotas
Escolha 3 a 4 que façam sentido:
- descritivo (diz o que faz);
- sugestivo ou evocativo (sugere o benefício);
- metafórico (imagem de outro universo);
- inventado (palavra nova, mais fácil de registrar e mais cara de fixar);
- composto ou aglutinado (duas palavras numa);
- nome próprio (fundador, lugar);
- estrangeiro (só se o alcance ou o público justificar).

Acrônimo, só com motivo forte: é difícil de lembrar e de registrar.

### 5.3 Funil
1. **Lista longa**: cerca de 30 nomes, agrupados por rota, gerados pela skill **redator** com os critérios (5.1), as rotas escolhidas (5.2), a plataforma e a voz aprovada. O funil, a checagem e a apresentação ficam com o designer.
2. **Corte** pelos critérios: 8 a 10 nomes.
3. **Shortlist**: 3 a 5 nomes, cada um com o racional (rota, o que evoca, ligação com a plataforma), o resultado da checagem (5.4), o nome escrito em texto simples, sem design (para o desenho não influenciar a escolha), e o nome em uso: "pede um X", "@x", "x.com.br", dito ao telefone.

### 5.4 Checagem de viabilidade (indício, nunca parecer)
| O quê | Como | Como registrar |
|---|---|---|
| Marca registrada | Busca no INPI (busca.inpi.gov.br → Marca → radical e expressão exata) nas classes de Nice do negócio (identifique a classe antes). Use o navegador quando houver; senão, entregue o termo e o link | "Nenhuma marca igual encontrada na classe X em DD/MM/AAAA". Nunca "disponível" nem "registrável" |
| Domínio | registro.br (.com.br) e .com, pelo navegador | Livre ou ocupado, com a data |
| Perfis | @ no Instagram, TikTok e LinkedIn, por busca | Livre, ocupado ou parecido |
| Uso no mercado | Busca na web pelo nome + setor | Empresas homônimas, com link |
| Língua | Significados e gírias em PT, EN e ES; pronúncia ambígua; como soa dito em voz alta | O problema encontrado, ou "nada" |

Sempre avise: **registrabilidade quem confirma é advogado ou agente de propriedade industrial**. Recomende pedir o registro no INPI e comprar o domínio e os @ **antes** de investir em produção. Termos como "banco", "seguros", "investimentos" ou "saúde" no nome podem depender de autorização regulatória: sinalize para compliance ou jurídico.

### 5.5 Tagline
Pela skill **redator**, depois do nome escolhido, com a plataforma e a voz como briefing: 3 opções de ângulos diferentes.

**Portão: nome escolhido pelo usuário.** Nome travado no inventário passa só pela checagem 5.4: os riscos são reportados e o nome não é refeito.

---

## 6. Territórios de marca (3 direções de conceito)

Um território é a ideia visual da marca antes do logo. Escolher território primeiro evita o erro mais caro do branding: aprovar um logo bonito que não sustenta um sistema.

**Cada território tem:**
- **ideia central** em 1 frase e uma **palavra-conceito**;
- **moodboard** de 6 a 9 imagens;
- **paleta preliminar**: 3 a 5 cores em hex, com a proporção de uso;
- **direção tipográfica**: 1 ou 2 famílias, com licença verificada;
- **elementos**: forma, grafismo, textura, estilo de foto ou ilustração;
- **universo de imagem**: como seria a fotografia (assunto, luz, cor), se há ilustração e de que tipo, e um esboço do estilo de ícone, com 1 ou 2 exemplos;
- **origem no repertório**: qual direção criativa da imersão inspirou o território e o que foi aproveitado dela;
- **tradução da personalidade**: tabela atributo → decisão visual (ex.: "próxima" → cantos arredondados, foto em luz natural, sem fundo escuro);
- **uma aplicação rápida** para o território não ficar abstrato: um post ou um cartão, com o nome em fonte da família proposta (ainda não é o logo).

**Regras:**
- Os três precisam ser diferentes de **conceito**, como na Etapa 5. Se cabem na mesma frase, refaça.
- Um **seguro** (dentro dos códigos do setor, com um desvio), um **arriscado** (quebra um código de propósito) e um intermediário. Diga qual é qual.
- Itens travados (paleta, fonte) entram fixos nos três, e a diferença vem do resto.
- **Imagens do moodboard que o usuário vai ver**: de banco aberto com licença comercial verificada ou do /gerador, num lote pedido neste ponto, depois da pergunta de modo (`insumos.md`, 2b). Sem resposta, o moodboard sai com espaço reservado e prompts. Imagem de marca de terceiros só entra na imersão, nunca no território.
- **Produção**: HTML, uma prancheta 1920×1080 por território (vira slide), mais a prancheta da aplicação rápida.

**Portão: território escolhido.** Revisão de design (`--canal nenhum`) e revisores de estratégia e acabamento, com os critérios de identidade (seção 14). Se o usuário quiser combinar territórios, a combinação vira um território novo, mostrado em 1 prancheta antes do logo.

---

## 7. Logo

### 7.1 Tipo de assinatura
Decida a partir do nome, dos pontos de contato e do território:

| Tipo | Quando | Cuidado |
|---|---|---|
| **Logotipo** (só o nome) | Nome curto e distinto; marca nova que precisa fixar o nome | Precisa de desenho próprio; só a fonte digitada não é logo |
| **Símbolo + logotipo** | App, avatar, produto, fachada: lugares onde o nome não cabe | O símbolo precisa funcionar sozinho em 16 px |
| **Monograma** | Nome longo; luxo, tradição, moda | Letras genéricas viram qualquer marca |
| **Emblema ou selo** | Artesanal, alimentos, tradição, eventos | Perde leitura na redução: exige versão simplificada |
| **Mascote** | Infantil, comunidade, varejo popular | Custo alto de manutenção (poses, expressões) |
| **Identidade dinâmica** | Cultura, eventos, tecnologia | Precisa de regras rígidas, senão vira bagunça |

### 7.2 Exploração
- **12 a 20 miniaturas** em SVG dentro do território escolhido, **em preto sobre branco, sem cor**, porque cor esconde forma fraca. Cada miniatura tem 1 linha com a ideia.
- O autor filtra para **3 direções**. Se o usuário quiser participar, mostre a folha de miniaturas e pergunte quais ele marcaria (card, várias opções) antes de refinar.
- Ideia que usa um clichê do setor (seção 3) só passa com uma virada forte e nomeada.

### 7.3 Construção (das 3 escolhidas)
- **SVG escrito à mão**: paths limpos, `viewBox` justo, coordenadas inteiras ou de meio ponto, sem nós sobrando, sem efeitos (sombra, gradiente, brilho) na versão principal. Gradiente só como variação.
- **Logotipo a partir de fonte**: só uma fonte cuja licença permita uso em logo. A OFL (Google Fonts) permite. Fonte comercial precisa de licença que cubra logotipo: confira os termos e registre em `LICENCAS.md`. Converta em contorno (`vetor.py contornar`, que usa o kerning e as ligaduras da própria fonte) e então desenhe por cima: kerning óptico par a par, ajuste de peso, um corte, uma ligadura ou um terminal próprio. Com moderação: o ajuste existe para dar identidade, não para chamar atenção.
- **Correções ópticas**: formas redondas e pontas passam um pouco da linha de base e da altura (cerca de 1 a 3%); traços horizontais um pouco mais finos que os verticais; vãos internos equilibrados a olho, não por régua.
- **Malha e módulo**: área de proteção e tamanhos derivados de uma medida do próprio logo (altura do "x", largura do símbolo), desenhados numa prancheta de construção.

### 7.4 Versões obrigatórias
Principal; alternativa (outra orientação: horizontal ou vertical); símbolo ou monograma isolado, se houver; cada uma em cor, monocromática positiva (preto) e negativa (branco). Quando o teste apontar perda de detalhe, inclua a **versão de redução**, simplificada para ícone e favicon. A mono que depende de cor tem desenho próprio, com vão entre as partes.

Ferramentas (`vetores.md`, seção 4): `vetor.py unir --vazados` monta a mono a partir da versão em cor, transformando o detalhe claro em furo; `vetor.py cor --mapa` monta o negativo; `vetor.py checar --tipo logo --paleta` confere cada versão (texto em contorno, sem raster, sem efeito, cores da paleta, `viewBox` justo).

### 7.5 Testes (`scripts/teste_logo.py`, antes de mostrar)
```bash
python scripts/teste_logo.py logo_horizontal.svg logo_simbolo.svg --saida testes_logo \
       --cores "#0B3D2E,#F4EDE1,#E8573A" --fundo-icone "#0B3D2E" --icone logo_simbolo.svg \
       --prefixo {TITULO}_logo_V1a [--foto cena.jpg]
```
O script gera **uma folha de testes** (cor, silhueta, redução real e ampliada em pixels, fundos da paleta, foto, ícone de app, avatar e favicon) e um relatório que mede o menor detalhe (abaixo de que altura ele some), a dependência de cor e o contraste da cor que toca cada fundo. Leia a folha (1 imagem) e resolva os alertas antes de mostrar:
- detalhe que some acima de 24 px → versão de redução ou redesenho;
- dependência de cor acima de 25% → mono com desenho próprio;
- fundo da paleta sem contraste (< 3:1) → regra de uso: naquele fundo, só a mono.

### 7.6 Originalidade (indício)
- Compare com os logos da imersão: mesma forma, mesma letra estilizada do mesmo jeito ou mesma cor no mesmo setor → refaça.
- Não tenho busca reversa de imagem. Ofereça ao usuário fazer no Google Lens se quiser, e recomende a **busca figurativa no INPI** (classificação de Viena) antes do pedido de registro.
- Nunca afirme que o logo é único. Escreva "não encontrei semelhante entre os concorrentes analisados".

### 7.7 IA no logo
O logo final é **sempre desenhado em vetor à mão**, nunca gerado por IA: o risco de semelhança com marca existente é alto, a proteção autoral é incerta e o vetor sai sujo. O /gerador entra no fluxo de marca para moodboard, prompts-base de imagem e mockups de produto (que recebem o logo aprovado como referência, seção 9), não para criar o símbolo. Se o usuário pedir explicitamente para explorar o símbolo com IA:
1. avise o risco em uma linha;
2. siga a regra do /gerador (pergunta de modo);
3. use o resultado só como referência para redesenhar do zero em vetor.

### 7.8 Apresentação das 3 direções de logo
Uma prancheta 1920×1080 por direção, com:
- o logo grande em fundo neutro e o conceito em 1 frase;
- a construção (malha e módulo);
- as versões em cor, mono e negativo;
- a folha de redução resumida (16, 32 e 64 px);
- 2 ou 3 aplicações rápidas (ícone de app, cartão, post);
- o racional ligado à plataforma (quais atributos o desenho expressa e como).

Diga qual é a segura e qual é a arriscada.

**Portão: logo escolhido.** Revisão de design, `teste_logo.py` sem alerta aberto e revisores com os critérios de identidade (seção 14). Rodadas de ajuste depois da escolha seguem a Etapa 6c: só o autor revisa, sem revisores.

---

## 8. Sistema visual (com o logo aprovado)

Todo item da tabela termina **definido** ou marcado **não se aplica**, com o motivo tirado do briefing (rodada "Universo visual"). Nenhum fica em branco: é o que impede a marca de ter logo bonito e posts improvisados.

| Parte | O que definir |
|---|---|
| **Paleta** | Primária, secundária, neutras, destaque e, no digital, cores funcionais (erro, sucesso, aviso) e a sequência de cores para gráficos. Hex e RGB exatos. CMYK por conversão, marcado "confirmar na prova da gráfica". Pantone mais próximo, marcado "aproximado, conferir no guia físico". Proporção de uso (ex.: 60/30/10). Combinações aprovadas com contraste medido: texto 4,5:1, elemento gráfico 3:1 |
| **Tipografia** | No máximo 2 famílias (título e texto), licença conferida para web, impressão e app, fonte de reserva do sistema e escala de tamanhos |
| **Iconografia** | Estilo derivado do logo (peso do traço, raio, terminais, ângulos), grade e regras de `vetores.md` (seção 2). Conjunto inicial com os ícones que os pontos de contato pedem (em geral de 8 a 24), desenhados à mão, conferidos com `vetor.py checar --tipo icone --grade 24` e `vetor.py folha` |
| **Fotografia** | Direção em 6 eixos: **assunto e casting** (quem e o que aparece, diversidade, idade, estilo), **luz**, **cor e tratamento** (hex de referência), **enquadramento e lente**, **cenário** e **o que nunca mostrar**. Mais: prompt-base pelo /gerador (8b), critérios para escolher foto de banco aberto e, se a marca vai fazer ensaio próprio, um **briefing para fotógrafo** (lista de cenas, enquadramentos, luz, figurino, objetos de cena) |
| **Ilustração** (se a marca usar) | Guia de estilo de `vetores.md` (seção 3.1), 3 ilustrações-modelo (simples à mão; complexas pelo /gerador) e prompt-base pelo /gerador (8b) |
| **Grafismos e padrões** | Derivados do logo (recorte do símbolo, padrão, moldura, ritmo), em vetor, com regras de escala e cor (`vetores.md`, seção 5) |
| **Movimento** (se a marca usar vídeo ou motion) | Princípios: curvas de easing, durações típicas, como o logo e os textos entram e saem, transições da marca, **tom de movimento** (sóbria, equilibrada ou expressiva) e técnicas liberadas e proibidas (`movimento.md`). Assinatura animada de 2 a 3 s, a pedido, pelo fluxo de motion em 3 etapas. Prompt-base de vídeo pelo /gerador (8b), se a marca for gerar vídeo |
| **Som e voz** (só se a marca pedir) | Assinatura sonora, trilha-base e voz de narração, como blocos de música e voz da direção de geração (8b) |
| **Layout** | Grid e margens para 2 ou 3 formatos-chave |
| **Regras do logo** | Área de proteção, tamanho mínimo (px e mm, tirado da folha de testes), fundos permitidos e 6 a 8 **usos incorretos** desenhados: distorcer, recolorir fora da paleta, contorno, sombra, girar, fundo sem contraste, reorganizar elementos, trocar a fonte |

Para fotografia, ilustração e ícones, volte ao repertório criativo (seção 3) e, se faltar, faça uma busca curta só daquele item: estilos atuais que sirvam aos atributos da plataforma, com o filtro de longevidade. O racional de cada escolha cita a direção que a inspirou.

---

## 8b. Direção de geração da marca (/gerador)

Os **prompts-base** são os blocos fixos que fazem toda foto, ilustração ou vídeo gerado depois ter a cara da marca (`direcao-de-geracao.md`). Numa marca nova, eles são criados agora, de propósito, em vez de ficarem "a definir na primeira geração".

**Quais blocos:**
- **fotografia**: sempre que a marca usar foto (mesmo que o plano seja ensaio próprio, o bloco serve para cenas de apoio e mockups);
- **ilustração**, **imagem gerada** (3D, colagem, textura) e **vídeo**: só se a marca for usar, conforme a rodada "Universo visual" do briefing;
- **música** e **voz**: só se a marca pedir.

**Passo a passo:**
1. **Direção de arte primeiro.** Escreva, para cada bloco, a direção em português, tirada do território e do sistema: os 6 eixos da fotografia; estilo, traço e paleta da ilustração; câmera, ritmo e luz do vídeo. Inclua a paleta em hex e as proibições.
2. **Pergunta de modo** (`insumos.md`, 2b), com a lista de blocos a calibrar, o número de testes e a estimativa de créditos.
3. **Pacote ao /gerador** ("definir os prompts-base da marca"): a direção de arte de cada bloco, a paleta em hex, as proibições, o moodboard e a imagem do território aprovado como referência, e o formato de volta: o bloco no modelo de `direcao-de-geracao.md` (seção 1), com texto em inglês, configuração e negativos. Peça **de 3 a 4 testes por bloco**, em rascunho barato, com assuntos diferentes (pessoa, produto, ambiente), para provar que o bloco segura a cara da marca quando o assunto muda. Sem texto e sem logo nas imagens de teste.
4. **Volta**: o usuário escolhe a **imagem âncora** de cada bloco. Bloco e âncora vão para a seção `geracao.md` do design system, que é criado na entrega (seção 11), ou para a seção 5d das instruções do projeto, se não houver DS. Como é a criação do sistema, não uma atualização, não precisa do pedido "atualiza no DS".
5. **Sem resposta à pergunta de modo**: escreva os blocos você mesmo, marcados "a validar na primeira geração aprovada", com os prompts de teste na `INSUMOS.md`.

As imagens aprovadas nos testes podem entrar nas aplicações (seção 9) e no brand book como exemplos da direção.

---

## 9. Aplicações (a prova do sistema)

- **4 a 8 pontos de contato** do briefing, em ordem de prioridade, recompostos para cada formato, em HTML. Exemplos: ícone de app e splash; avatar, post e story; cartão de visita frente e verso; assinatura de e-mail; topo de site; placa ou fachada; embalagem ou sacola; uniforme ou crachá.
- **Textos das aplicações** (post, cartão, assinatura, topo de site): pela skill **redator**, com a voz aprovada.
- **Fotos e ilustrações** das aplicações: as imagens âncora e os testes aprovados na seção 8b, ou novas gerações com os prompts-base (lote deste ponto, com a pergunta de modo).
- **Mockups**: escolha a rota pela superfície.

| Superfície | Rota |
|---|---|
| Plana e de frente (cartão, tela de celular, placa vista de frente, página, post) | **HTML**: o logo e a arte entram por cima, com perspectiva em CSS quando precisar |
| Produto físico, embalagem ou superfície curva, dobrada ou com material (garrafa, lata, caixa em ângulo, camiseta, boné, sacola, caneca, bordado, gravação, relevo, fachada em ângulo, veículo) ou produto em uso numa cena | **/gerador**, como mockup de produto (diretriz geral em `insumos.md`, seção 2b), com o logo aprovado como referência |

  Foto real do produto, quando existe, vem antes de qualquer mockup gerado. No deck, todo mockup gerado leva a nota "mockup ilustrativo, gerado por IA".
- Impresso (cartão, papelaria): prancheta com sangria (`impressos.md`).

**Portão: sistema + aplicações.** Revisão de design e revisores de estratégia e acabamento, com os critérios de identidade.

---

## 10. Proposta de marca (apresentação)

Deck pela skill **pptx**, com as regras de `apresentacoes.md` e notas do apresentador com o racional. O que estava travado vira 1 slide de contexto ("o que já estava decidido").

Estrutura base (corte o que não se aplica):
1. Capa
2. O desafio (contexto em 1 frase)
3. O que encontramos (mapa do setor, códigos, espaço livre)
4. Plataforma (posicionamento, personalidade é / não é)
5. Voz da marca (tom é / não é, frases de exemplo, mensagens-chave)
6. Nome (rota, racional, checagem) e tagline, se foram criados
7. Repertório e território escolhido
8. Logo: conceito
9. Construção
10. Versões e redução
11. Paleta
12. Tipografia
13. Iconografia
14. Fotografia (direção e imagens âncora)
15. Ilustração, grafismos e movimento (o que se aplicar)
16 a 19. Aplicações e mockups
20. Próximos passos (registro no INPI, domínio, produção, design system)

Momentos de apresentação:
- **Modo completo**: os portões de território e de logo são mostrados como pranchetas (canvas Design no chat, ou `Apresentação/` no Claude Code), e o deck fecha a marca escolhida.
- **Modo expresso**: um deck com as 3 propostas completas e, depois da escolha, o deck final.

O deck passa pela revisão de design nas miniaturas. Não passa pelos revisores, porque os portões dele já passaram.

---

## 11. Entrega final (depois da aprovação)

- **Pacote do logo** em `editáveis/logo/` no Claude Code, ou enviado por arquivo no chat:
  - SVG de cada versão em cor, mono e negativo, com o texto em contorno;
  - PDF vetorial;
  - PNG transparente (512, 1024 e 2048 px);
  - favicon (`.ico` com 16, 32 e 48 px; PNG 180 para apple-touch; 192 e 512 para web app);
  - ícone de app.
  EPS, `.ai` ou `.af`, só a pedido (`exportacao-editavel.md`).
  Gere com `vetor.py exportar logo.svg --png 180,192,512,1024,2048 --pdf --ico` para cada versão (`vetores.md`, seção 4) e confira com `vetor.py checar --tipo logo`.
- **Ícones** em `icones/` (SVG com `currentColor` + folha-índice) e **grafismos** em SVG, conforme `vetores.md`.
- **Brand book em PDF**: HTML paginado, `render_html.py --documento`, com plataforma, voz, logo, regras, sistema (inclusive iconografia, fotografia, ilustração e movimento) e aplicações.
- **Design system**: crie pelo fluxo de `design-system.md` com o logo aprovado como arquivo original, a voz do redator na seção de voz, os ícones e grafismos nos assets e os prompts-base e imagens âncora em `geracao.md`. A partir daqui, vale a regra de sempre: o logo nunca é redesenhado, só copiado.
- **`LICENCAS.md`** com as fontes e as imagens usadas.
- **Instruções do projeto**: decisões de marca e checagens (INPI, domínio, @) com data.
- **Avisos finais**, em 3 linhas no máximo: registrar a marca (classes indicadas), comprar o domínio e os @, compliance se o setor for regulado.

---

## 12. Rebranding e evolução

1. **Diagnóstico de equity** antes de propor qualquer coisa:
   - o que o público reconhece hoje (cor, forma, nome, símbolo, tom): isso é patrimônio;
   - o que é problema: leitura ruim, cara de datado, falha no digital (ícone, favicon, modo escuro), semelhança com concorrente, desalinhamento com o novo posicionamento.

   Rode `teste_logo.py` no logo atual: a folha mostra os problemas técnicos com evidência.
2. **Nível de mudança** (recomende um e pergunte):
   - **Refresh**: redesenha o mesmo logo (correções ópticas, peso, kerning), atualiza tipografia e paleta, e a marca continua reconhecível;
   - **Evolução**: mantém 1 ou 2 ativos-chave e muda o resto;
   - **Redesign**: identidade nova, só com motivo forte (fusão, reposicionamento, problema legal ou de registro).
3. Toda proposta mostra o **antes e depois lado a lado**, no mesmo tamanho e no mesmo ponto de contato.
4. Aqui, e só aqui, o logo existente pode ser redesenhado, porque o usuário pediu. O arquivo original fica guardado como referência (`marca/original/`).
5. Peças já em circulação: liste quais precisam ser trocadas e em que ordem, sem refazer nenhuma sem pedido.

---

## 13. Marca de conceito, campanha, evento, produto ou pessoa

- **Arquitetura** (pergunte se há marca-mãe e peça o guia dela):
  - **monolítica**: usa a marca-mãe com um descritor;
  - **endossada**: marca própria com "by [mãe]";
  - **independente**: marca própria sem vínculo visível.

  A sub-marca herda o que a arquitetura manda (paleta, tipografia, assinatura) e só cria o resto.
- **Campanha ou evento** (vida curta): plataforma enxuta (conceito + tom), sistema focado nas peças e logo opcional (lettering ou selo). Pule a checagem de INPI, salvo se o usuário quiser proteger o nome.
- **Marca pessoal**: a personalidade é da pessoa real e a foto é real dela. Nunca gere o rosto dela por IA.
- **Conceito sem negócio real** (portfólio, TCC, exercício): mesmo fluxo; a checagem de viabilidade (5.4) é opcional e perguntada.
- **Setor regulado** (financeiro, seguros, saúde, alimentos, infantil, apostas): sinalize no briefing o que compliance costuma questionar no nome, na tagline e nas promessas. Não faço o parecer.

---

## 14. Portões, revisões e critérios de identidade

| Portão | O usuário aprova | Revisão antes de mostrar |
|---|---|---|
| Inventário + briefing | Resumo do ponto de partida | — |
| Plataforma | 1 página | Autor, contra a imersão |
| Voz | Tom, frases de exemplo, mensagens-chave | Revisão do próprio redator (anti-IA + revisor de voz e texto) |
| Nome | Shortlist → 1 | Autor + checagem 5.4 |
| Territórios | 3 → 1 | 6b + revisores de estratégia e acabamento |
| Logo | 3 → 1 | 6b + `teste_logo.py` + `vetor.py checar` + revisores |
| Prompts-base | Imagem âncora de cada bloco | Revisão do próprio /gerador (revisão de imagem e revisor de lógica) |
| Sistema + aplicações | O conjunto | 6b + `vetor.py checar` e `folha` nos ícones + revisores |
| Deck da proposta | O deck | 6b nas miniaturas |
| Ajustes pedidos | — | 6b (autor) |

Os revisores seguem a Etapa 6c: **uma passagem só, em paralelo**, e o autor corrige uma vez, sem nova rodada. Nos portões de território, logo e sistema, o dossiê ganha a plataforma (1 página), a voz, o mapa do setor e, no portão de logo, a folha e o relatório do `teste_logo.py`. No portão do sistema, entram também a folha de ícones (`vetor.py folha`), o relatório do `vetor.py checar` e as imagens âncora dos prompts-base. Acrescente ao prompt dos revisores, logo depois dos critérios da frente, o bloco abaixo, copiado inteiro:

```text
# Critérios de identidade de marca (além dos da sua frente)
Frente ESTRATÉGIA:
IE1. Rastreabilidade: cada atributo de personalidade da plataforma aparece em alguma decisão visual. Atributo sem tradução visível = GRAVE.
IE2. Diferenciação: compare com o mapa do setor. Forma, letra estilizada ou cor iguais às de um concorrente direto listado = BLOQUEANTE; direção que só repete os clichês do setor = GRAVE.
IE3. Nome e logo: o desenho ajuda a ler e pronunciar o nome. Leitura ambígua ou letra que vira outra = GRAVE.
IE4. Sistema: o território ou o logo sustenta as aplicações prioritárias do briefing (ícone de app, fachada, bordado…). Não sustenta = GRAVE.
IE5. Universo de imagem: fotografia, ilustração e ícones parecem da mesma marca que o logo e a paleta, e seguem a direção aprovada. Imagem que serviria a qualquer marca, ou que contradiz um atributo da plataforma = GRAVE.
IE6. Texto nas aplicações: está na voz aprovada (tom é / não é, vocabulário). Fora da voz = GRAVE.
Frente ACABAMENTO:
IA1. Redução: legível na menor versão prevista na folha de testes (ícone e favicon). Ilegível = BLOQUEANTE.
IA2. Monocromático: a silhueta é reconhecível e não depende de cor para separar partes. Falha = GRAVE.
IA3. Construção: curvas tortas, junções desencontradas, espessuras inconsistentes sem intenção, falta de correção óptica visível. No símbolo ou no nome = GRAVE; no resto = MODERADO.
IA4. Logotipo: kerning par a par, espaço interno das letras, peso coerente com o símbolo. Falha no nome = GRAVE.
IA5. Ícones: mesma grade, espessura, terminais, cantos e peso óptico em todo o conjunto; nada empasta em 20 px. Ícone fora do padrão = GRAVE.
IA6. Mockup: o logo aplicado está idêntico ao original (forma, proporção, cor, letras), sem deformação além da perspectiva e do material. Logo alterado = BLOQUEANTE.
```

---

## 15. Restrições específicas deste fluxo

- Nunca imite logo, símbolo ou identidade de concorrente ou de marca famosa, nem "na vibe". A imersão serve para mapear o setor; o repertório criativo serve de ponto de partida, nunca de modelo para copiar.
- Nunca afirme que um nome está disponível ou é registrável, nem que um logo é único. Diga o que foi buscado, onde e quando.
- Nunca use fonte sem licença para logotipo.
- O logo final é vetor desenhado à mão (7.7).
- Item travado não é refeito. Risco concreto é apontado, e quem decide é o usuário.
- Toda geração com IA (moodboard, prompts-base, foto da marca, mockup de produto) segue o /gerador, nos pontos deste fluxo e depois da pergunta de modo.
- No mockup gerado, o logo vem do arquivo aprovado, como referência, e é conferido contra o original. Logo redesenhado ou deformado pela IA nunca é aceito: corrige-se por edição de um objeto só ou troca-se a rota (seção 9 e `insumos.md`, 2b).
- A voz da marca é criada pelo redator, nunca escrita pelo designer por conta própria.

# Catálogo de pontos de partida para assets

Onde **começar** a busca por ícones, fontes, sons, animações, texturas, ilustrações, fotos, vídeos e componentes de interface quando o design system não tiver o asset. É um ponto de partida, não uma lista fechada:

- **A licença é reconferida a cada uso**, na página oficial do item (processo do `insumos.md`, seção 3). Licença muda: a coluna "Licença" diz o que estava valendo na última conferência, não o que vale hoje.
- **Nada do catálogo serviu?** Faça a busca aberta do `insumos.md`. Achou uma fonte boa e estável? Proponha incluí-la aqui na próxima atualização da skill.
- **A escolha é pela marca**, não pela fonte: um set de ícones só, ajustado ao estilo (`vetores.md`, seção 2.5); fontes que combinam com o território; sons no tom da marca.
- **Projeto corporativo**: banco homologado da empresa vem antes deste catálogo.
- **Fotos e vídeos reais do Pexels são coletados pelo usuário**: eu entrego as buscas prontas e deixo espaço reservado (`insumos.md`).

Última conferência das licenças: dezembro de 2026.

---

## Ícones

| Fonte | Estilo | Licença | Onde baixar | Observação |
|---|---|---|---|---|
| Lucide | Traço, grade 24, cantos arredondados | ISC | npm `lucide-static` / GitHub | Continuação do Feather; boa base para UI |
| Tabler Icons | Traço (e preenchido), grade 24 | MIT | npm `@tabler/icons` / GitHub | Conjunto muito grande |
| Phosphor | 6 pesos (fino a preenchido, duotone) | MIT | npm `@phosphor-icons/core` / GitHub | Bom quando a marca pede um peso específico |
| Heroicons | Traço e sólido, 24 e 20 | MIT | npm `heroicons` / GitHub | Conjunto menor, muito limpo |
| Material Symbols | Variável (peso, preenchimento, grade) | Apache 2.0 | GitHub `google/material-design-icons` | Padrão Android; bom para app Material |
| Iconoir | Traço, grade 24 | MIT | npm `iconoir` / GitHub | Estilo leve |
| Remix Icon | Traço e preenchido, grade 24 | **Remix Icon License v1.0** (própria; trocou a Apache 2.0) | npm `remixicon` | Uso comercial permitido, mas a licença não é aberta: ler os termos antes, sobretudo para redistribuir |
| Simple Icons | Logos de marcas e serviços | CC0 (o desenho) | npm `simple-icons` | Os logos são **marcas registradas** dos donos: só para indicar o serviço (ex.: "entrar com"), seguindo o guia de marca de cada um |
| Bandeiras (flag-icons) | Bandeiras de países | MIT | npm `flag-icons` | — |

## Fontes

| Fonte | O que tem | Licença | Onde baixar | Observação |
|---|---|---|---|---|
| Google Fonts | Catálogo grande, muitas variáveis | SIL OFL (algumas Apache 2.0) | npm `@fontsource/*` (Fontsource) ou o repositório `google/fonts` | Uso em logo permitido pela OFL; não vender a fonte sozinha |
| Fontshare (Indian Type Foundry) | Cerca de 100 famílias de nível comercial | ITF Free Font License (própria, gratuita para uso comercial); parte em OFL | fontshare.com | Proíbe redistribuir e modificar o arquivo da fonte; ler os termos |
| Velvetyne, Collletttivo, The League of Moveable Type | Fontes display e experimentais | Em geral SIL OFL (conferir por família) | Sites das fundições | Boas para territórios ousados |
| Adobe Fonts | Catálogo grande | Licença da assinatura Adobe | Conector do Adobe (ferramentas de fonte) | Só se o usuário tiver assinatura; confira o uso em logo e fora do ecossistema Adobe |

Para logo, a licença precisa permitir uso em logotipo (`identidade-de-marca.md`, seção 7.3). Em `.pptx` e em PDF editável, a licença precisa permitir embutir a fonte.

## Efeitos sonoros e música

| Fonte | Tipo | Licença | Observação |
|---|---|---|---|
| Freesound | Efeitos (comunidade) | **Por item**: CC0, CC BY ou CC BY-NC | Filtre por CC0 ou CC BY; CC BY-NC é recusado (`insumos.md`) |
| Mixkit (Envato) | Efeitos, música, vídeo | Licenças próprias por tipo: a de efeitos e a de música permitem uso comercial sem crédito | Vídeo tem duas licenças: a "Restricted" é só para uso pessoal |
| Pixabay | Efeitos, música, foto, vídeo, vetor | Pixabay Content License (parte em CC0) | Uso comercial sem crédito; proíbe revender o item sem modificação; música pode gerar reclamação de Content ID no YouTube (guardar o comprovante da licença) |
| Kenney | Efeitos de interface e de jogo | CC0 | Ótimo para sons de UI (clique, notificação) |
| YouTube Audio Library | Música e efeitos | Termos do YouTube | Pensada para vídeos no YouTube; conferir antes de usar fora dele |

Trilha e voz gerados por IA continuam só pelo **/gerador**. Este catálogo é para som real.

## Animações (Lottie) e movimento em código

| Fonte | Licença | Observação |
|---|---|---|
| LottieFiles, animações gratuitas | Lottie Simple License (uso comercial permitido) | Proíbe juntar animações para montar um serviço concorrente; premium tem termos próprios |
| Motion (Framer Motion / Motion One) | MIT | Biblioteca de animação para web e React |
| GSAP | Licença própria "Standard No Charge" da Webflow (gratuita, inclusive plugins e uso comercial) | Não é código aberto; restringe uso em ferramentas visuais concorrentes da Webflow; ler os termos se o produto for uma ferramenta de criação |

## Texturas, materiais e fundos

| Fonte | Licença | Observação |
|---|---|---|
| Poly Haven | CC0 | Texturas, HDRIs e modelos 3D |
| ambientCG | CC0 | Materiais e texturas PBR |
| Padrões e grão em código (CSS, SVG) | Próprios | Preferir desenhar (`vetores.md`, seção 5) |

## Ilustrações abertas

| Fonte | Licença | Observação |
|---|---|---|
| unDraw | Licença própria: uso comercial sem crédito | Proíbe redistribuir em pacotes, replicar o serviço e usar em treinamento de IA; estilo muito reconhecível (pode parecer genérico) |
| Open Peeps e Humaaans (Pablo Stanley) | Open Peeps: CC0; Humaaans: conferir a licença atual | Personagens modulares |
| Ilustração própria | — | À mão ou pelo /gerador (`vetores.md`, seção 3) |

## Fotos e vídeos reais

| Fonte | Licença | Quem coleta |
|---|---|---|
| Pexels | Pexels License | **O usuário** (eu entrego as buscas) |
| Unsplash | Unsplash License (uso comercial, sem crédito obrigatório; não vale para montar banco concorrente) | Eu busco e proponho; conferir pessoas, marcas e lugares reconhecíveis |
| Pixabay | Pixabay Content License | Eu busco e proponho |
| Mixkit (vídeo) | Só os itens com a licença Free; "Restricted" é pessoal | Eu busco e proponho |

Pessoa reconhecível, marca à mostra ou obra de arte na foto: confira autorização de uso de imagem, mesmo com a licença do banco.

## Interface: componentes, padrões e referências

Use biblioteca de componentes **só quando a entrega for código para um time ou stack que a usa**. Para mostrar ou validar telas, HTML e CSS próprios com os tokens da marca são mais fiéis ao design.

| Fonte | O que é | Licença | Quando usar |
|---|---|---|---|
| shadcn/ui | Componentes React copiáveis (sobre Radix e Tailwind) | MIT | Time em React + Tailwind; personalizável com os tokens |
| Radix UI (Primitives) | Componentes React sem estilo, acessíveis | MIT | Quando o time quer o comportamento acessível e o visual próprio |
| Headless UI | Componentes sem estilo (React, Vue) | MIT | Idem, ecossistema Tailwind |
| Tailwind CSS | Framework de utilitários CSS | MIT | Se o time já usa; os tokens viram a configuração |
| Open Props | Variáveis CSS prontas (escala, easing, sombras) | MIT | Base de tokens para HTML puro |
| Pico CSS | CSS semântico mínimo | MIT | Protótipo rápido em HTML puro |
| Material Web (Google) | Componentes Material 3 em web components | Apache 2.0 | App que segue o Material |
| GOV.UK Design System | Padrões de formulário e serviço testados com usuários | MIT (código) / OGL (conteúdo) | **Referência de padrão** para formulários, erros e fluxos de serviço |
| Material Design 3 e Apple HIG | Diretrizes oficiais | — | **Referência** de tamanhos, navegação e componentes nativos |
| Bibliotecas de capturas de apps (ex.: Mobbin) | Exemplos reais de telas | Pagas ou com cadastro | **Só referência de padrão** (como outros resolvem um fluxo), nunca para copiar tela |

Antes de usar qualquer biblioteca: confira se é mantida (último lançamento, issues), se tem documentação de acessibilidade e se roda sem dependências que o destino não tem.

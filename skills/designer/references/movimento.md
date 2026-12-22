# Repertório de movimento: técnicas expressivas e filtro de marca

Entrada limpa (deslocamento, fade, easing, stagger) resolve a maior parte das peças. Este é o **movimento base**, e ele não precisa de justificativa. As técnicas daqui dão peso, velocidade ou impacto, e só entram quando a marca e a cena permitem. **Na dúvida, fique no base.** Peça sem nenhuma técnica expressiva é um resultado normal, não uma falha.

Quando ler: na etapa 1 do motion (nível de movimento) e na etapa 2 (mapa de animação). Vale também para grafismos animados em vídeo editado. Microinteração de interface segue `ui.md`, 5.4.

---

## 1. Filtro (nesta ordem; o primeiro "não" encerra)

1. **A marca permite?** Defina o tom de movimento, uma vez por projeto:

   | Tom | Técnicas de uso frequente | Técnicas de uso pontual |
   |---|---|---|
   | **Sóbria** | até sutil | não entram |
   | **Equilibrada** | até médio | até sutil |
   | **Expressiva** | até forte | até forte |

   De onde vem o tom, em ordem: seção de motion do design system ou guia → vídeos que a marca já publicou → tom de voz e proibições → tipo de marca. Proibição escrita no guia vence tudo, inclusive a tabela. O setor sozinho não decide: ele só desempata quando não há mais nada (financeiro, seguros, saúde, jurídico e institucional começam em sóbria). Tom tirado de inferência entra como `Suposição:` no diagnóstico.

   O **assunto** pode baixar o tom, nunca subir: marca expressiva falando de luto, doença, dívida, acidente ou crise vira sóbria naquela peça.

2. **A cena tem uma intenção que a técnica serve?** Escreva a intenção em uma palavra: peso, velocidade, impacto, profundidade, destaque. Sem intenção, base. "Ficar mais dinâmico" não é intenção.

3. **A cena aguenta?** Se já tem outro efeito chamando atenção, a técnica **não entra**, qualquer que seja a marca. Contam como carga: take ou b-roll agitado, partículas, glitch, 3D em movimento, fundo animado, transição marcada, legenda dinâmica palavra por palavra, cortes com menos de 1 s, gráfico se montando.

   **E o vídeo aguenta?** Se metade das cenas ou mais já é carregada, o vídeo inteiro fica no movimento base, mesmo nas cenas calmas: elas são o respiro.

4. **O texto continua legível?** Nada treme, borra ou estica enquanto há texto para ler. O efeito termina antes de a leitura começar.

Passou nos quatro: use o **menor nível que cumpre a intenção**. O nível final é o menor entre o permitido pelo tom, o teto da técnica (seção 3) e o que a cena pede.

## 2. Orçamento

- **Uma técnica por cena.** Duas só em marca expressiva e quando uma apoia a outra no mesmo gesto (esticar + motion blur no mesmo cartão). Motion blur em deslocamento rápido, no nível sutil ou médio, é acabamento e não gasta orçamento, mas ainda depende do guia.
- **Uso pontual: um momento por vídeo** de até 15 s; no máximo dois em vídeo mais longo, nunca em cenas seguidas. O momento é o mais importante do roteiro.
- **Pelo menos metade das cenas no movimento base.** Impacto depende de contraste com o que está calmo.
- **A mesma intenção usa sempre a mesma técnica** no vídeo inteiro.

## 3. Técnicas e valores

Valores para quadro de 1080 px de largura (em outra largura, multiplique os px por largura ÷ 1080). São pontos de partida, não padrão de mercado. **Teto** é o máximo aceito pelo usuário; até ele calibrar, valem os provisórios: médio nas frequentes, sutil nas pontuais.

### Uso frequente

| Técnica | Intenção | Sutil | Médio | Forte | Teto | Não use em |
|---|---|---|---|---|---|---|
| **Esticar** (stretch): alonga na direção do movimento e afina na outra, proporcional à velocidade | velocidade | 6% | 14% | 28% | médio | logo, rosto, foto de produto, texto em leitura |
| **Motion blur** | velocidade | obturador 90° | 180° | 300° | médio | movimento lento |
| **Movimento secundário**: o detalhe preso balança depois que o corpo para | peso | 5° | 12° | 24° | médio | detalhe com preço ou texto a ler na hora |
| **Inércia**: passa do ponto e volta | peso | 2% da distância | 5% | 10% | médio | tema sério: a volta soa brincalhona |
| **Atraso de camadas** (do *camera lag*): imagem, título, apoio e botão chegam em sequência | profundidade | 40 ms entre camadas | 90 ms | 160 ms | médio | quando o botão chegaria tarde demais |
| **Primeiro plano**: algo perto da lente passa mais rápido que o assunto | profundidade | 1,3× o assunto | 1,8× | 2,6× | médio | quando cobre texto ou produto |
| **Reação dos vizinhos** (do *object wake*): o item cresce e os do lado abrem espaço, com 50 ms de atraso por posição | destaque | 8 px | 20 px | 40 px | médio | grade cheia |

### Uso pontual

| Técnica | Intenção | Sutil | Médio | Forte | Teto | Não use em |
|---|---|---|---|---|---|---|
| **Rastro**: cópias atrasadas em 22 ms, cada vez mais transparentes | velocidade | 2 cópias | 4 | 7 | sutil | texto e foto |
| **Giro com arraste** (rotational smearing) | velocidade | arco de 10° | 25° | 50° | sutil | selo com texto |
| **Cadência progressiva** (do *progressive spacing*): cada intervalo é menor que o anterior e o último item é o que importa | velocidade | 12% menor | 25% | 40% | sutil | itens que pedem o mesmo tempo de leitura |
| **Lente que abre** (dynamic FOV): as bordas aceleram e o centro fica firme | impacto | 6% nas bordas | 14% | 28% | sutil | sob texto; peça longa |
| **Linhas radiais** | impacto | 15% de opacidade | 30% | 55% | sutil | linguagem de mangá e jogo: a marca precisa combinar |
| **Tremor de impacto**: só no contato, diminuindo até zero | impacto | 4 px, 0,15 s | 10 px, 0,25 s | 20 px, 0,35 s | sutil | texto em leitura; vezes seguidas |
| **Desfoque nas bordas**: borrão na direção do movimento, centro nítido | velocidade | 30 px | 80 px | 160 px | sutil | logo ou legenda perto da borda |

### Só com pedido ou conceito que justifique
Poeira, câmera baixa, inclinação de câmera, compressão do ambiente, velocidade relativa e tráfego contrário são linguagem de corrida e jogo. Servem a produto que se move (carro, entrega, esporte) ou a conceito de jogo aprovado como direção.

## 4. Proibições que nenhum tom libera

- **Logo não estica, não treme, não borra e não deixa rastro.** Exceção: assinatura animada aprovada no fluxo de identidade.
- **Rosto e corpo de pessoa real não são deformados.**
- **Preço, condição e letra miúda** entram no movimento base e ficam parados.
- **Nada pisca mais de 3 vezes por segundo** (WCAG 2.3.1).
- O **frame de repouso é idêntico à tela aprovada**: todo efeito volta a zero.

## 5. Registro

**Etapa 1**, junto da duração e do fps:
`Movimento: tom sóbrio (seção de motion do DS) · frequentes até sutil, pontuais fora`

**Etapa 2**, coluna **Intenção / técnica** do mapa: `base` ou `peso: inércia sutil, 2%`. Sempre com o número, para o usuário poder discordar. Abaixo do mapa, uma linha: `Técnicas: atraso de camadas na c02. Descartadas: tremor na c04 (tom da marca); primeiro plano na c03 (cena já tem take agitado).`

Ao mostrar, cite as descartadas só quando ajudarem a decidir.

**Aprendizado:** ajuste numa peça fica na peça. "Essa marca pode mais", "nunca use tremor nessa marca" → regra da marca, na seção de motion do design system, pelo fluxo de `design-system.md` (só quando ele pedir; senão, "Candidatos ao design system"). Mudança de teto que vale para tudo → tabela da seção 3, com pedido explícito.

## 6. Como construir

- **Tudo é função do tempo** (`t` → posição). Nada de `Math.random()` nem de estado acumulado entre quadros: o render lê os quadros fora de ordem e o resultado precisa ser sempre igual.
- **Esticar:** `e = nível × |velocidade| / velocidade máxima`; `scale(1+e, 1/(1+e))` no eixo do movimento, com a origem apoiada no chão.
- **Inércia e balanço:** mola amortecida. Para passar `o` do ponto: `ζ = −ln(o) / √(π² + ln²(o))`; `p(t) = 1 − e^(−ζωt)·(cos ω_d t + ζω/ω_d · sen ω_d t)`, com `ω ≈ 13` e `ω_d = ω√(1−ζ²)`.
- **Tremor:** soma de dois senos de frequências diferentes por eixo × `(1 − t/d)²`.
- **Motion blur, giro e bordas:** média de 10 a 20 subquadros dentro da janela do obturador (deslocamento = velocidade × obturador ÷ 360 ÷ fps). Em HTML, para movimento reto, `feGaussianBlur` só no eixo do movimento é uma aproximação mais leve. Confira no `AGENTS.md` do projeto se o HyperFrames já oferece o recurso.
- **Conferência:** antes do render, fotografe o pico do efeito e o repouso de cada técnica usada. No pico, procure corte na borda e cor alterada; no repouso, compare com a tela aprovada.
- **Editável `.jsx`:** esticar, inércia e balanço viram keyframes extras de escala, posição e rotação; motion blur é o da composição; cadência e atraso são só tempos. Rastro, linhas radiais e bordas não cabem no modelo: avise.

---

Origem: repertório montado a partir do quadro de técnicas de sensação de velocidade publicado por Daniel Davis no LinkedIn (https://lnkd.in/p/dBy85uYu), visto por print, sem o texto do post. As adaptações para marketing, os valores, o filtro e o orçamento são desta skill.

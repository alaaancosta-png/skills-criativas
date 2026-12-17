# Vetores: ícones, logos, ilustrações, grafismos e padrões

Vetor é o formato do que precisa escalar sem perder qualidade e ser editado depois: logo, ícone, pictograma, grafismo, padrão, ilustração simples, mapa, diagrama. Ele é **escrito à mão em SVG** (código, coordenadas e caminhos), conferido com `scripts/vetor.py` e entregue em SVG limpo, PNG, PDF e, quando pedido, nos editáveis (`exportacao-editavel.md`).

| O quê | Quem faz | Como |
|---|---|---|
| Ícone, conjunto de ícones, pictograma | Eu, à mão | Seção 2 |
| Logo, símbolo, monograma | Eu, à mão (fluxo de identidade) | `identidade-de-marca.md` (seção 7) + seção 4 daqui |
| Grafismo, padrão, moldura, textura geométrica | Eu, à mão | Seção 5 |
| Ilustração simples (spot, flat, geométrica, poucos elementos) | Eu, à mão | Seção 3 |
| Ilustração complexa (personagem, cena, muitos detalhes) | **/gerador** (Nano Banana 3, SVG Editor), depois da pergunta de modo (`insumos.md`, 2b) | Seção 3, com limpeza e conferência na volta |
| Desenho do usuário em papel, foto ou PNG para virar vetor | Vetorização do **Adobe** (`image_vectorize`, edição, não geração) | Seção 6 |
| Ícone de banco aberto | Busca com licença verificada (`insumos.md`, seção 3) | Ajustado ao estilo do conjunto (seção 2.5) |

---

## 1. Higiene de todo SVG (vale para tudo)

- **`viewBox` justo** e sem `width`/`height` fixos quando o arquivo vai para web ou código (o tamanho vem do CSS). Logo: `viewBox` colado no desenho; a área de proteção é regra de uso, não margem no arquivo. Ícone: `viewBox` igual à grade (`0 0 24 24`).
- **Atributos, não CSS**: `fill`, `stroke`, `stroke-width` direto no elemento. Classe e `<style>` são ignorados por alguns programas e conversores.
- **Texto sempre em contorno** em logo e ícone (`vetor.py contornar`). Texto vivo só aparece certo onde a fonte está instalada. Em ilustração editável, o texto pode ficar vivo, mas é avisado.
- **Nada raster dentro** (`<image>`): SVG com foto embutida não é vetor.
- **Sem efeito na versão principal** (filtro, sombra, máscara, gradiente). Efeito vira variação, porque some na redução, no corte e na gravação.
- **Coordenadas limpas**: inteiras ou de meio ponto em ícone; 2 casas decimais no máximo em logo e ilustração. Nós só onde a curva muda; curva feita com o mínimo de pontos.
- **Ids com sentido** (`simbolo`, `nome`, `folha-esquerda`): o motion e os editáveis usam as camadas pelo nome.
- **Cores dos tokens**: hex da paleta (`vetor.py checar --paleta`). Em ícone para código, `currentColor` (`vetor.py cor --cor currentColor`), para a cor vir do texto em volta.
- **Formas que se sobrepõem**: no arquivo de trabalho, pode. Na entrega para corte, gravação, bordado, vinil ou carimbo, tudo unido num caminho só (`vetor.py unir`).

Antes de mostrar qualquer vetor: `vetor.py limpar` (se veio de editor ou do /gerador) e `vetor.py checar`, com zero falhas e os avisos resolvidos ou justificados.

---

## 2. Ícones

### 2.1 Grade e área viva
- **Grade padrão de UI: 24 × 24**, com respiro de 2 de cada lado (área viva 20 × 20). Use outra grade só se o projeto pedir (16 para interface muito densa, 32 ou 48 para pictograma e sinalização); o respiro é sempre 1/12 da grade.
- **Keylines** (formas-guia que igualam o peso óptico): círculo de diâmetro 20, quadrado de 18, retângulo de 20 × 16 (deitado) e de 16 × 20 (em pé). Ícone redondo ocupa o círculo; quadrado ocupa o quadrado. Assim um círculo e um quadrado parecem do mesmo tamanho.
- `vetor.py folha --grade 24` desenha a grade, a área viva e o círculo-guia atrás de cada ícone ampliado.

### 2.2 Estilo (decidido uma vez para o conjunto todo)
| Decisão | Opções comuns | Regra |
|---|---|---|
| Traço ou preenchido | traço (linear), preenchido (sólido), duotone | Um estilo por conjunto. Para estado ativo e inativo, faça duas versões do mesmo ícone, sem misturar estilos num menu |
| Espessura | 1,5 ou 2 (na grade 24) | Uma só no conjunto inteiro |
| Terminais e cantos | redondo ou reto (`stroke-linecap`, `stroke-linejoin`) | Iguais no conjunto |
| Raio de canto | 0, 1, 2 | Igual no conjunto; derive do logo quando ele tiver cantos característicos |
| Perspectiva | frontal plana | Sem 3D nem perspectiva, salvo pedido |
| Detalhe | 1 ideia por ícone, no máximo 2 ou 3 elementos | Detalhe que vira borrão em 20 px sai |

Na identidade de marca, o estilo dos ícones nasce do logo (peso do traço, raio, terminais, ângulos), para o conjunto parecer da mesma família.

### 2.3 Desenho
- **Metáfora conhecida para função conhecida**: busca é lupa, início é casa, configuração é engrenagem. A personalidade da marca entra no estilo, não numa metáfora nova que o usuário precisa aprender.
- **Alinhamento ao pixel**: traço de 2 com o centro em coordenada inteira; traço de 1 ou 1,5 com o centro em meio ponto (x,5). Linhas retas horizontais e verticais caem inteiras nos pixels e não ficam borradas.
- **Correção óptica**: formas redondas e pontudas passam um pouco da keyline; formas pesadas (cheias) ficam um pouco menores que as leves.
- **Sem texto** dentro do ícone (letras, números), salvo quando a letra é o ícone (ex.: "B" de negrito).
- Construa por formas e operações (círculo, retângulo, união, subtração) em vez de caminhos soltos, e só então converta em caminho limpo.

### 2.4 Tamanhos ópticos
- Confira na folha em 16, 20, 24, 32 e 48 px, no claro e no escuro, e nos pixels ampliados.
- Ícone que empasta em 16 ou 20 px ganha uma **versão pequena** simplificada (menos elementos, vãos maiores), com o mesmo nome e o sufixo `-sm`.

### 2.5 Ícone de banco aberto
Quando um banco aberto com licença comercial verificada (`insumos.md`, seção 3) tem o ícone: ajuste-o ao estilo do conjunto (espessura, terminais, raio, grade) e registre a licença. Misturar ícones de bancos diferentes sem ajuste é a forma mais rápida de um conjunto parecer remendado.

### 2.6 Conferência e entrega
```bash
python scripts/vetor.py checar icones/*.svg --tipo icone --grade 24 --paleta "#..." --relatorio revisao/icones.md
python scripts/vetor.py folha icones/*.svg --grade 24 --saida revisao/icones_folha.png
```
- `checar` aponta, por ícone e no conjunto: `viewBox` fora da grade, desenho invadindo o respiro, ícone pequeno demais na grade, espessuras, terminais e cantos diferentes, mistura de traço com preenchido, texto vivo, raster, cores fora da paleta.
- Leia a folha (uma imagem para o conjunto todo) e corrija antes de mostrar.
- **Entrega** em `icones/`:
  - SVG com nome em kebab-case (`seta-direita.svg`), `currentColor`, traço mantido (editável);
  - versão com o traço convertido em forma, quando o destino for um programa que não escala traço;
  - PNG nos tamanhos de uso, quando pedido;
  - uma folha-índice (PDF ou PNG) com nome e ícone.

---

## 3. Ilustração vetorial

### 3.1 Guia de estilo (antes da primeira ilustração)
Paleta fechada (de 3 a 6 hex dos tokens), traço (sem, fino ou grosso, mesma cor ou mais escura), forma (geométrica ou orgânica), sombra e luz (sem, chapada ou granulada), proporção de pessoas e objetos, nível de detalhe e o que nunca aparece. Na identidade de marca, esse guia entra no design system.

### 3.2 Simples: à mão
Spot illustrations, cenas com poucos elementos, objetos, diagramas ilustrados, mapas estilizados. Desenhe em SVG com formas básicas e caminhos, por camadas nomeadas (fundo, objeto, detalhe), com a paleta fechada.

### 3.3 Complexa: /gerador
Personagem, cena com muitos elementos, estilo pictórico. Peça ao /gerador (depois da pergunta de modo) o SVG pelo Nano Banana 3 (SVG Editor), com o bloco de estilo de ilustração da direção de geração e a paleta em hex. Na volta, sempre:
1. `vetor.py limpar` (tira o excesso de nós, de casas decimais e de dados de editor);
2. `vetor.py checar --tipo ilustracao --paleta "#..."`: texto vivo (o SVG Editor deixa o texto editável, o que pode ser útil), cores fora da paleta, formas ocultas, caminhos fora do `viewBox`;
3. leitura visual: forma derretida, mão errada, detalhe sem sentido. O que estiver errado volta ao /gerador como edição de um objeto só ou é redesenhado à mão;
4. a cor final é trocada pelos tokens (`vetor.py cor --mapa`) quando o gerador entregar tons aproximados.

---

## 4. Logo (parte técnica)

O processo criativo (tipo de assinatura, exploração, construção, versões e testes) está em `identidade-de-marca.md`, seção 7. Aqui fica a parte técnica:
- **Logotipo a partir de fonte**: `vetor.py contornar logo.svg --fonte "Família=arquivo.ttf" [--eixos wght=700]` converte o `<text>` em caminho com o kerning e as ligaduras da fonte (licença da fonte conferida antes). Depois, o ajuste óptico par a par e o desenho próprio são feitos nos caminhos.
- **Versão mono com vazados**: `vetor.py unir logo.svg --vazados "#cor-do-detalhe" --cor "#000000"` funde o logo num caminho só e transforma o detalhe claro em furo, como num carimbo. Confira o resultado: quando o desenho depende de cor para separar partes, a mono precisa de desenho próprio (`teste_logo.py` aponta).
- **Negativo e variações de cor**: `vetor.py cor --mapa "#escura=#FFFFFF,..."`.
- **Corte, gravação, bordado, vinil**: entregue a versão unida (sem sobreposição, sem traço), com espessura mínima conferida para a técnica (a gráfica ou o fornecedor confirma).
- **Exportação**: `vetor.py exportar logo.svg --png 16,32,64,180,192,512,1024 --pdf --ico` gera PNG transparente (tamanho = lado maior), PDF vetorial e `favicon.ico` (16, 32 e 48).
- Depois de cada versão: `vetor.py checar --tipo logo --paleta` e `teste_logo.py`.

---

## 5. Grafismos e padrões

- **Derivados do logo** (recorte do símbolo, ritmo das letras, ângulo característico) ou de uma forma da plataforma. Grafismo genérico (onda, bolinha, triângulo solto) não é da marca.
- **Padrão contínuo**: uma célula que se repete sem emenda visível, entregue como SVG da célula, como `<pattern>` pronto para web e como PNG grande para uso em programas.
- **Regras**: escala mínima e máxima, cores permitidas (de preferência tom sobre tom), onde não usar (atrás de texto pequeno). Contraste conferido quando houver texto por cima.

---

## 6. Vetorização de imagem (desenho do usuário, logo antigo em PNG)

1. Vetorize pelo Adobe (`image_vectorize`). É edição de material do usuário, não geração, então não passa pelo /gerador.
2. O resultado sai com nós demais e curvas tortas: `vetor.py limpar` e `vetor.py checar` (aviso de "traçado automático" acima de 400 comandos em logo).
3. **Logo vetorizado é base, não entrega.** Para logo, redesenhe à mão por cima do traçado (curvas com poucos nós, retas retas, simetria onde houver), mantendo a forma original, a menos que o usuário tenha pedido evolução (`identidade-de-marca.md`, seção 12). Para ilustração, a limpeza pode bastar.
4. Mostre o antes e depois lado a lado.

---

## 7. Onde os vetores entram no resto da skill

- Peças em HTML usam os SVG inline ou por `<img>` (logo e ícones com `id` nas camadas para o motion).
- Motion: as camadas nomeadas do SVG viram os elementos animados no HyperFrames.
- Design system: logo, ícones, grafismos e ilustrações-modelo vão para os grupos de assets do DS, com nota de uso; o estilo de ícone e de ilustração vira seção do DS.
- Editáveis (só a pedido): `.ai`, `.af`, `.vectorcraft`, EPS ou PDF editável, pela tabela de `exportacao-editavel.md`. Envio ao Figma só a pedido, pelo conector, com o SVG limpo.
- Revisão: conjunto de ícones e ilustrações passam pela revisão de design (6b); nos portões, o dossiê dos revisores inclui a folha do `vetor.py folha` e o relatório do `checar`.

# Apresentações (.pptx)

A produção técnica do arquivo segue a skill **pptx**. Este arquivo cobre as decisões de design que ela não toma.

## Primeiro: para que serve o deck

| Uso | Densidade | Consequência |
|---|---|---|
| Projetado com alguém falando | Baixa: 1 ideia por slide, pouco texto | O texto mora nas notas do apresentador |
| Call / tela compartilhada | Média | Fonte um pouco maior que o normal; a tela é pequena |
| Enviado para leitura sem apresentador | Alta | Na prática é um documento em páginas 16:9; diga isso e confirme o formato |

## Sistema (o que as três direções definem)

- **Layouts-mestre** no slide-mestre: capa, divisória de seção, título + conteúdo, dado grande, comparação, imagem cheia, encerramento. O usuário cria slides novos a partir deles; sem mestre ele vai quebrar o padrão no slide 12.
- **Grid**: margens laterais consistentes (~5 a 7% da largura), alinhamentos repetidos entre slides.
- **Tipografia**: título 32 a 44 pt, corpo mínimo 18 pt (24 pt para auditório), legenda e fonte mínimo 12 pt. No máximo 2 famílias.
- **Cor**: tokens da marca nos temas do arquivo (cores do tema), não cor solta em cada forma, para o usuário trocar o tema inteiro de uma vez.

## Conteúdo

- **Título-afirmação**: o título diz a conclusão do slide ("Vendas cresceram 18% no 2º tri"), não o assunto ("Vendas").
- **Gráficos nativos e editáveis**, um destaque por gráfico (a série que importa em cor, o resto neutro). Nada de print de Excel.
- **Tabelas nativas**, poucas colunas, números alinhados à direita.
- **Imagens** com resolução para tela cheia; recorte, não distorça.
- **Notas do apresentador** preenchidas quando o deck for apresentado.
- Dados só do usuário. Sem número, `[INSERIR: dado de X]`.

## Template corporativo

Se o usuário anexar `.potx` ou um `.pptx` da empresa, ele manda: use os layouts e o tema dele, não crie mestre novo. Avise se o template tiver problema sério (contraste, fonte ilegível), sem trocá-lo por conta própria.

## Fontes

Use fontes que a pessoa que vai apresentar tem instaladas ou que o PowerPoint consegue incorporar. Fonte ausente é substituída e o layout quebra. Na dúvida, pergunte ou use uma fonte de sistema da família mais próxima.

## Conferência

Gerar miniaturas de todos os slides e conferir em grade: alinhamento repetido, nada saindo do slide, hierarquia, contraste, ortografia.

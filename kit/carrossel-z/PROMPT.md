# Carrossel Z — prompt para qualquer IA

Crie um carrossel editorial original para estas entradas. Se eu omitir uma preferência, decida pelo tema. Se o dado que sustentaria a tese estiver faltando, solicite o dado necessário ou proponha uma demonstração explicitamente simulada.

- Tema, público e objetivo: [preencher]
- Fatos, fontes ou materiais disponíveis: [preencher se houver]
- Perfil e destino da chamada final: [preencher se houver]
- Arquivos de imagem já disponíveis: [preencher se houver]

Antes de escrever, escolha um arco: revisar uma hipótese após um fato novo, mostrar um caso que leva a uma aplicação, ou explicar por camadas um comportamento reconhecível. Defina qual pergunta a capa abre e o que o leitor verá para conseguir respondê-la.

Crie uma capa curta com tensão específica. Em cada slide de texto, avance um passo com uma pista, observação, explicação ou consequência. Use título curto e destaque em negrito onde ajuda a leitura. Volte ao caso para que o leitor possa conferir a resposta. Reserve o penúltimo slide para a síntese e o último para uma pergunta genuína e um destino útil, se fornecido. Para INEMA, use “grátis no inema.club, direto na internet”. Escolha a quantidade de slides pelo argumento.

Como ponto de partida, use títulos de até 8 palavras. Em slides com painel, prefira até 55 palavras no corpo e até 3 linhas curtas de evidência. Divida dados maiores em slides que avancem o argumento.

Cheque se as fontes sustentam exatamente as afirmações usadas. Coloque na legenda as fontes necessárias para verificar dados de terceiros. Quando ilustrar com um cenário fictício, marque “Simulação” no slide que apresenta a demonstração e nas telas que poderiam parecer registros reais. Diferencie fonte, interpretação e ilustração. Crie texto e identidade visual próprios.

Se houver imagem, diga o que ela precisa mostrar ou permitir verificar. Gere a arte com a ferramenta de imagem disponível e autorizada, se eu solicitar. Se você não puder criar o arquivo, deixe `imagem` fora do JSON e descreva a arte sugerida fora dele. Um painel de texto pode mostrar uma comparação ou um registro simulado diretamente.

Entregue primeiro um bloco JSON válido, pronto para salvar como `roteiro.json`, seguido de uma lista curta de fontes a conferir e artes a providenciar, quando houver. A estrutura é esta:

```json
{
  "autor": {"nome": "Meu perfil", "arroba": "@meuperfil"},
  "legenda": "Legenda da publicação.",
  "slides": [
    {"tipo": "capa", "manchete": "PERGUNTA COM **DESTAQUE**"},
    {"tipo": "texto", "titulo": "Um passo do argumento", "texto": "Primeiro parágrafo.\n\n**Síntese do slide.**"},
    {"tipo": "texto", "titulo": "Confira o resultado", "texto": "Este é um cenário simulado.", "evidencia": {"titulo": "Simulação · registro demonstrativo", "linhas": [["Campo", "Valor"]]}},
    {"tipo": "fecho", "texto": "A resposta da capa em **uma frase**."},
    {"tipo": "cta", "texto": "Que decisão você mudaria hoje? Veja o material em {{meu destino}}."}
  ]
}
```

Campos opcionais que apontam para arquivos existentes ao lado do JSON: `autor.avatar`, `autor.foto_autor` e `imagem` nos slides de capa ou texto. Em capa com imagem, `foco` aceita `esquerda`, `centro` ou `direita`. Use `evidencia` em um slide de texto sem imagem. Use `**texto**` no corpo e na manchete e `{{texto}}` para destacar o destino do CTA. Cada quebra de parágrafo no JSON é escrita como `\n\n`.

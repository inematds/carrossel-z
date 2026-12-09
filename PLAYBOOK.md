# Playbook Carrossel Z

Monte o fluxo em uma pasta nova e gere um carrossel com roteiro, slides 4:5 e legenda. Tenha Git, Python 3.8 ou mais recente e Chromium ou Chrome. O motor roda no computador. A IA que escreve o roteiro é escolhida à parte.

```text
Tema → pedido no chat → roteiro JSON → validação → PNGs e legenda → revisão
```

## Montar a partir de uma pasta nova

1. **Você · Baixar o kit.** Clone o repositório na pasta em que guarda seus projetos.

   ```sh
   git clone https://github.com/inematds/carrossel-z.git
   cd carrossel-z
   ```

2. **O motor · Validar e exportar o caso de exemplo.** Escolha uma pasta de saída nova para comparar com o exemplo versionado.

   ```sh
   python3 motor/carrossel.py exemplos/exemplo-inema.json --validar
   python3 motor/carrossel.py exemplos/exemplo-inema.json --out ./meu-carrossel
   ```

   A validação informa `Roteiro válido: 7 slides.` A exportação cria sete PNGs de 1080 × 1350 e `legenda.txt` em `meu-carrossel/`.

3. **Você e a IA · Criar seu roteiro.** Abra o [pedido completo](kit/carrossel-z/PROMPT.md), preencha tema, público e fatos, e cole a mensagem no chat. Salve o JSON como `roteiro.json`. Se usar Codex ou Claude Code, siga a [instalação da skill](README.md#instalação-técnica) para fazer isso na mesma sessão.
4. **Você · Conferir a entrega.** Repita a validação e a exportação com `roteiro.json` e uma pasta nova. Abra o primeiro e o último slide para verificar se a resposta fecha a pergunta. Confira fontes, enquadramento e legenda antes de publicar.

## Escolher como a história anda

| Pauta | Sequência |
|---|---|
| Um fato mudou uma conclusão anterior | Hipótese → fato novo → releitura do caso → conclusão revisada |
| Um caso tem um resultado observável | Expectativa → resultado → explicação → aplicação |
| Um comportamento conhecido pede explicação | Pergunta → mecanismo → exemplo → implicação |

Escreva primeiro a pergunta da capa e a resposta do fecho. Preencha o miolo com o que o leitor precisa saber para passar de uma à outra. Identifique quais afirmações dependem de fonte, quais são interpretações e quais telas simulam uma situação. No exemplo do kit, a agenda vazia e a agenda preenchida mostram a mesma data, horário e contexto.

## Arquivos

```text
carrossel-z/
├── kit/carrossel-z/
│   ├── PROMPT.md           Pedido completo para colar em um chat
│   └── SKILL.md            Instruções para agentes que usam arquivos e o terminal
├── motor/carrossel.py      Validação do roteiro e exportação com o navegador
├── exemplos/
│   ├── exemplo-inema.json  Roteiro executável do caso simulado
│   └── assets/            Imagens usadas no roteiro de exemplo
├── saida/exemplo-inema/   PNGs e legenda de referência
└── guia/                  Roadmap e exemplo nos três idiomas
```

## Formato do roteiro

| Tipo | Campos |
|---|---|
| `capa` | `manchete` com destaque `**assim**`, `imagem` e `foco` opcionais |
| `texto` | `titulo`, `texto` e uma imagem ou painel `evidencia` opcional |
| `fecho` | `texto` com a resposta da capa |
| `cta` | `texto` com `{{destaque}}` opcional. Pode usar `autor.foto_autor` |

O objeto `autor` aceita `nome`, `arroba`, `avatar` e `foto_autor`. Caminhos de imagem são relativos ao JSON. Em `texto` use uma linha em branco entre parágrafos, escrita como `\n\n` no JSON. A string `legenda` vira `legenda.txt`. O painel `evidencia` recebe `titulo` e `linhas` no formato `[["Campo", "Valor"]]`. Ele mostra os dados fornecidos pelo autor do roteiro. Identifique simulações na própria tela.

## Rodar e conferir

1. Valide o exemplo ou o seu roteiro com `python3 motor/carrossel.py roteiro.json --validar`.
2. Renderize com `python3 motor/carrossel.py roteiro.json --out ./meu-carrossel`. A renderização acusa conteúdo fora do quadro e pede que você encurte o texto ou divida o slide. Para inspecionar apenas HTML, acrescente `--so-html`.
3. Abra os PNGs e verifique se os textos cabem, os visuais continuam claros e as telas são legíveis no celular. Confira se a conclusão resolve a abertura e se fontes e destino da chamada sustentam o roteiro.
4. Para lotes, dê uma pasta de saída diferente a cada carrossel. O mesmo comando pode rodar em uma automação que já tenha o JSON e o Chromium disponíveis.

Se o motor apontar uma imagem ilegível, confirme o arquivo e o caminho em relação ao JSON. Se apontar texto que ultrapassa o quadro, encurte o slide ou divida seu argumento. O motor escreve o erro no terminal e sai com código diferente de zero. Em um lote, use esse código para separar os itens que precisam de revisão.

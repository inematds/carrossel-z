# Playbook Carrossel Z

## Escolher como a história anda

| Pauta | Sequência |
|---|---|
| Um fato mudou uma conclusão anterior | Hipótese → fato novo → releitura do caso → conclusão revisada |
| Um caso tem um resultado observável | Expectativa → resultado → explicação → aplicação |
| Um comportamento conhecido pede explicação | Pergunta → mecanismo → exemplo → implicação |

Escreva primeiro a pergunta da capa e a resposta do fecho. Preencha o miolo com o que o leitor precisa saber para passar de uma à outra. Identifique quais afirmações dependem de fonte, quais são interpretações e quais telas simulam uma situação. No exemplo do kit, a agenda vazia e a agenda preenchida mostram a mesma data, horário e contexto.

## Arquivos

- `kit/carrossel-z/PROMPT.md` pode ser colado em qualquer chat.
- `kit/carrossel-z/SKILL.md` orienta agentes que conseguem gravar arquivos e executar o motor.
- `motor/carrossel.py` valida o roteiro e usa o navegador em modo headless para exportar PNG.
- `exemplos/exemplo-inema.json` é o modelo executável, com imagens em `exemplos/assets/`.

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

# Carrossel Z

[Guia](https://inematds.github.io/carrossel-z/guia/) · [English](README.en.md) · [Español](README.es.md)

Um kit para transformar um assunto em carrossel editorial 4:5. A capa abre uma pergunta, o roteiro traz os elementos para respondê-la e o fecho entrega a resposta. O motor local lê JSON e exporta PNGs de 1080 × 1350 px e uma legenda.

## O processo, do início ao fim

1. **Escrever com qualquer IA.** Cole o [prompt do kit](kit/carrossel-z/PROMPT.md) no chat, informe o tema e salve o JSON devolvido como `roteiro.json`. Com Codex ou Claude Code, use a skill abaixo para automatizar também a renderização.
2. **Preparar os visuais.** Se houver imagens, salve-as ao lado do roteiro e use caminhos relativos. O painel `evidencia` incorpora comparações ou registros em texto. O caso incluído de agendamento é identificado como simulação.
3. **Validar e gerar com o motor.** Rode os dois comandos abaixo a partir da raiz do projeto.
4. **Conferir antes de publicar.** Leia os PNGs no tamanho do celular, confirme as alegações e revise o enquadramento das artes.

```sh
python3 motor/carrossel.py roteiro.json --validar
python3 motor/carrossel.py roteiro.json --out ./meu-carrossel
```

**Requisitos:** Python 3.8+ e Chromium ou Chrome para renderizar. O motor também detecta o Chromium instalado pelo Playwright. A validação roda sem navegador. O motor funciona localmente sem API. O chat ou agente que escreve o roteiro é escolhido por você.

## Automatizar com uma skill

Com o repositório clonado, rode a linha correspondente ao seu agente a partir da raiz. Reinicie a sessão para carregar a skill.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$(pwd)/kit/carrossel-z" ~/.agents/skills/carrossel-z

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$(pwd)/kit/carrossel-z" ~/.claude/skills/carrossel-z
```

Mantenha o clone nesse local. No Codex, chame `$carrossel-z`. No Claude Code, use `/carrossel-z`. Dê um tema e, se houver, fatos, arquivos e destino. Agentes que executam comandos podem entregar o JSON, os PNGs e a legenda na mesma sessão.

## Rodar o exemplo

```sh
python3 motor/carrossel.py exemplos/exemplo-inema.json --out ./saida/exemplo-inema
```

A [simulação do agendamento](exemplos/exemplo-inema.json) mostra uma confirmação no chat, um horário vazio e o resultado que o leitor teria de verificar. Veja os [slides no guia](https://inematds.github.io/carrossel-z/guia/#exemplo). O [playbook](PLAYBOOK.md) cobre o formato dos dados, os três arcos editoriais e a revisão da entrega.

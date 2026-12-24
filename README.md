# Carrossel Z

[![Carrossel Z](guia/assets/banner.jpg)](https://inematds.github.io/carrossel-z/guia/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

[Copiar o pedido e começar](https://inematds.github.io/carrossel-z/guia/#comecar) · [Ver os 7 slides](https://inematds.github.io/carrossel-z/guia/#exemplo) · [Playbook de implementação](PLAYBOOK.md)

## O que é

Você escolhe uma ideia e usa a IA para escrever um carrossel que responde à pergunta da capa. O kit traz um pedido reutilizável, uma skill para Codex e Claude Code e um motor local para exportar slides de 1080 × 1350 pixels e a legenda.

[Vídeo · Assista ao explicativo do Carrossel Z](https://inematds.github.io/carrossel-z/guia/#video)

## Quanto custa

O guia e o kit são gratuitos. Você só precisa de um chat de IA para escrever o roteiro: o uso conta no limite do seu plano. Gerar os slides no computador não custa nada. Se for assinar uma IA, confira o preço no site oficial.

- **🧠 IA:** Escreve o roteiro dos slides e a legenda. Com a skill, também roda o programa e confere as imagens. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Valida o roteiro e gera os slides em PNG e a legenda no seu computador, com Python e Chromium ou Chrome. Não gasta IA.

## O que vem no kit

Este kit serve para transformar um tema em um carrossel que responde à pergunta da capa, com roteiro, slides prontos para conferir e legenda. Para isso, você recebe:

**As peças principais**

- **[Pedido pronto para a IA](kit/carrossel-z/PROMPT.md)**: orienta a IA do seu chat a escrever os slides e a legenda a partir do seu tema, público e fatos.
- **[Skill para Codex e Claude Code](kit/carrossel-z/SKILL.md)**: ensina o agente (IA que usa arquivos e comandos) a escrever o roteiro, gerar os slides e conferir o resultado.
- **[Programa que gera os slides](motor/carrossel.py)**: transforma o roteiro em imagens de 1080 × 1350 pixels e salva a legenda em um arquivo de texto.
- **[Conferência automática](motor/carrossel.py)**: aponta campo vazio e imagem que falta no roteiro; ao gerar os slides, também avisa se o texto não coube.

**O que vem junto**

- **[Playbook de implementação](PLAYBOOK.md)**: mostra como montar tudo em uma pasta nova, escolher a sequência da história e revisar a entrega.
- **[Roteiro de exemplo](exemplos/exemplo-inema.json)**: traz um caso simulado de agendamento por IA, com as imagens usadas, para você testar o programa.
- **[Carrossel de exemplo pronto](saida/exemplo-inema)**: mostra os sete slides e a legenda gerados com o roteiro de exemplo, para comparar com o seu teste.

## O processo, do início ao fim

1. **Você e a IA** · **Escrever com qualquer IA.** Cole o [prompt do kit](kit/carrossel-z/PROMPT.md) no chat, informe o tema e salve o JSON devolvido como `roteiro.json`. Com Codex ou Claude Code, use a skill abaixo para automatizar também a renderização.
2. **Você** · **Preparar os visuais.** Se houver imagens, salve-as ao lado do roteiro e use caminhos relativos. O painel `evidencia` incorpora comparações ou registros em texto. O caso incluído de agendamento é identificado como simulação.
3. **O motor** · **Validar e gerar com o motor.** Rode os dois comandos abaixo a partir da raiz do projeto.
4. **Você** · **Conferir antes de publicar.** Leia os PNGs no tamanho do celular, confirme as alegações e revise o enquadramento das artes.

```sh
python3 motor/carrossel.py roteiro.json --validar
python3 motor/carrossel.py roteiro.json --out ./meu-carrossel
```

**Requisitos:** Python 3.8+ e Chromium ou Chrome para renderizar. O motor também detecta o Chromium instalado pelo Playwright. A validação roda sem navegador. O motor funciona localmente sem API. O chat ou agente que escreve o roteiro é escolhido por você.

## Instalação técnica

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

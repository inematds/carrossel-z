# Carrossel Z

[Guide](https://inematds.github.io/carrossel-z/guia/en/) · [PT](README.md) · [EN](README.en.md) · [ES](README.es.md)

A kit for turning a topic into a 4:5 editorial carousel. The cover poses a question, the script builds toward the answer, and the closing slide delivers it. The local engine reads JSON and exports 1080 × 1350 px PNGs and a caption.

## The process from start to finish

1. **Write with any AI.** Paste the [kit prompt](kit/carrossel-z/PROMPT.md) into your chat, provide a topic, and save the returned JSON as `roteiro.json`. In Codex or Claude Code, use the skill below to automate rendering as well.
2. **Prepare the visuals.** If you have images, save them alongside the script and use relative paths. The `evidencia` panel displays comparisons or records as text. The included scheduling case is labeled as a simulation.
3. **Validate and render with the engine.** Run both commands below from the project root.
4. **Review before publishing.** Read the PNGs at phone screen size, verify the claims, and check how the artwork is framed.

```sh
python3 motor/carrossel.py roteiro.json --validar
python3 motor/carrossel.py roteiro.json --out ./meu-carrossel
```

**Requirements** include Python 3.8+ and Chromium or Chrome for rendering. The engine also detects Chromium installed by Playwright. Validation runs without a browser. The engine runs locally without an API. You choose which chat or agent writes the script.

## Automate with a skill

After cloning the repository, run the commands for your agent from the project root. Restart the session to load the skill.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$(pwd)/kit/carrossel-z" ~/.agents/skills/carrossel-z

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$(pwd)/kit/carrossel-z" ~/.claude/skills/carrossel-z
```

Keep the clone in the same location. In Codex, invoke `$carrossel-z`. In Claude Code, use `/carrossel-z`. Provide a topic and any available facts, files, and output destination. Agents that can run commands can deliver the JSON, PNGs, and caption in one session.

## Run the example

```sh
python3 motor/carrossel.py exemplos/exemplo-inema.json --out ./saida/exemplo-inema
```

The [scheduling simulation](exemplos/exemplo-inema.json) shows a chat confirmation, an empty time slot, and the result the reader would need to verify. The [example slides in the guide](https://inematds.github.io/carrossel-z/guia/en/#exemplo) are in Portuguese. The [playbook](PLAYBOOK.md) covers the data format, the three editorial arcs, and how to review the finished carousel.

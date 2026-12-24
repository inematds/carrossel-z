# Carrossel Z

[![Carrossel Z](guia/assets/banner-en.jpg)](https://inematds.github.io/carrossel-z/guia/en/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

[Copy the request and start](https://inematds.github.io/carrossel-z/guia/en/#comecar) · [See all 7 slides](https://inematds.github.io/carrossel-z/guia/en/#exemplo) · [Implementation playbook (Portuguese)](PLAYBOOK.md)

## What it is

Choose an idea and use AI to write a carousel that answers the question on the cover. The kit includes a reusable prompt, a skill for Codex and Claude Code, and a local renderer that exports 1080 × 1350 pixel slides and a caption.

[Video · Watch the Carrossel Z explainer](https://inematds.github.io/carrossel-z/guia/en/#video)

## How much it costs

The guide and the kit are free. You only need an AI chat to write the script: usage counts toward your plan's limit. Generating the slides on your computer costs nothing. If you decide to subscribe to an AI, check the price on the official website.

- **🧠 AI:** Writes the slide script and the caption. With the skill, it also runs the program and checks the images. Uses your plan's limit.
- **⚙️ Software, no AI:** Validates the script and generates the PNG slides and the caption on your computer, with Python and Chromium or Chrome. Uses no AI.

## What’s in the kit

This kit helps you turn an idea into a carousel that answers the question on the cover, with a script, slides ready to review, and a caption. Here’s what you get:

**Main components**

- **[Reusable AI prompt (in Portuguese)](kit/carrossel-z/PROMPT.md)**: guides the AI in your chat to write the slides and caption based on your topic, audience, and facts.
- **[Skill for Codex and Claude Code (in Portuguese)](kit/carrossel-z/SKILL.md)**: shows the agent, which can work with files and run commands, how to write the script, render the slides, and review the result.
- **[Local renderer](motor/carrossel.py)**: exports the script as 1080 × 1350 pixel slides and saves the caption in a text file.
- **[Automatic checks](motor/carrossel.py)**: flags empty fields and missing images in the script and warns you if the text doesn't fit when it renders the slides.

**What else is included**

- **[Implementation playbook (in Portuguese)](PLAYBOOK.md)**: shows you how to set up the kit in a new folder, choose a story structure, and review the finished carousel.
- **[Sample script](exemplos/exemplo-inema.json)**: includes a fictional AI scheduling scenario and the images it uses so you can test the renderer.
- **[Finished sample carousel](saida/exemplo-inema)**: shows the seven slides and caption generated from the sample script so you can compare them with your test results.

## The process, from start to finish

1. **You and AI** · **Write with any AI.** Paste the [kit prompt](kit/carrossel-z/PROMPT.md) into your chat, provide a topic, and save the returned JSON as `roteiro.json`. In Codex or Claude Code, use the skill below to automate rendering as well.
2. **You** · **Prepare the visuals.** If you have images, save them alongside the script and use relative paths. The `evidencia` panel displays comparisons or records as text. The included scheduling case is labeled as a simulation.
3. **The renderer** · **Validate and render with the engine.** Run both commands below from the project root.
4. **You** · **Review before publishing.** Read the PNGs at phone screen size, verify the claims, and check how the artwork is framed.

```sh
python3 motor/carrossel.py roteiro.json --validar
python3 motor/carrossel.py roteiro.json --out ./meu-carrossel
```

**Requirements** include Python 3.8+ and Chromium or Chrome for rendering. The engine also detects Chromium installed by Playwright. Validation runs without a browser. The engine runs locally without an API. You choose which chat or agent writes the script.

## Technical installation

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

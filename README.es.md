# Carrossel Z

[Guía](https://inematds.github.io/carrossel-z/guia/es/) · [PT](README.md) · [EN](README.en.md) · [ES](README.es.md)

Un kit para convertir un tema en un carrusel editorial en formato 4:5. La portada plantea una pregunta, el guion aporta los elementos para responderla y el cierre da la respuesta. El motor local lee el JSON y exporta imágenes PNG de 1080 × 1350 px y el texto de la publicación.

## El proceso de principio a fin

1. **Escribe con cualquier IA.** Pega el [prompt del kit](kit/carrossel-z/PROMPT.md) en el chat, indica el tema y guarda el JSON que recibas como `roteiro.json`. Con Codex o Claude Code, usa la skill de abajo para automatizar también el renderizado.
2. **Prepara las imágenes.** Si vas a incluir imágenes, guárdalas junto al guion y usa rutas relativas. El panel `evidencia` permite incorporar comparaciones o registros en texto. El caso de agendamiento incluido está identificado como una simulación.
3. **Valida y genera con el motor.** Ejecuta los dos comandos de abajo desde la raíz del proyecto.
4. **Revisa antes de publicar.** Lee los PNG al tamaño en que se verán en el móvil, verifica las afirmaciones y revisa el encuadre de las imágenes.

```sh
python3 motor/carrossel.py roteiro.json --validar
python3 motor/carrossel.py roteiro.json --out ./meu-carrossel
```

Para renderizar, necesitas Python 3.8+ y Chromium o Chrome. El motor también detecta el Chromium instalado por Playwright. La validación se ejecuta sin navegador. El motor funciona localmente sin API. Tú eliges el chat o agente que escribe el guion.

## Automatizar con una skill

Una vez clonado el repositorio, ejecuta los comandos correspondientes a tu agente desde la raíz. Reinicia la sesión para cargar la skill.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$(pwd)/kit/carrossel-z" ~/.agents/skills/carrossel-z

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$(pwd)/kit/carrossel-z" ~/.claude/skills/carrossel-z
```

Mantén el repositorio clonado en esa ubicación. En Codex, invoca `$carrossel-z`. En Claude Code, usa `/carrossel-z`. Indica el tema y, si los tienes, los datos, los archivos y el destino. Los agentes que pueden ejecutar comandos pueden entregar el JSON, los PNG y el texto de la publicación en la misma sesión.

## Ejecutar el ejemplo

```sh
python3 motor/carrossel.py exemplos/exemplo-inema.json --out ./saida/exemplo-inema
```

La [simulación de agendamiento](exemplos/exemplo-inema.json) muestra una confirmación en el chat, una franja horaria vacía y el resultado que el lector tendría que verificar. Las [diapositivas del ejemplo en la guía](https://inematds.github.io/carrossel-z/guia/es/#exemplo) están en portugués. El [manual](PLAYBOOK.md) describe el formato de los datos, los tres arcos editoriales y cómo revisar la entrega.

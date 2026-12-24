# Carrossel Z

[![Carrossel Z](guia/assets/banner-es.jpg)](https://inematds.github.io/carrossel-z/guia/es/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

[Copiar el pedido y empezar](https://inematds.github.io/carrossel-z/guia/es/#comecar) · [Ver las 7 diapositivas](https://inematds.github.io/carrossel-z/guia/es/#exemplo) · [Playbook de implementación (portugués)](PLAYBOOK.md)

## Qué es

Elige una idea y usa la IA para escribir un carrusel que responda a la pregunta de la portada. El kit incluye un pedido reutilizable, una skill para Codex y Claude Code y un motor local que exporta diapositivas de 1080 × 1350 píxeles y el texto de la publicación.

[Video · Mira el video de Carrossel Z](https://inematds.github.io/carrossel-z/guia/es/#video)

## Cuánto cuesta

La guía y el kit son gratuitos. Solo necesitas un chat de IA para escribir el guion: el uso cuenta en el límite de tu plan. Generar las diapositivas en la computadora no cuesta nada. Si vas a suscribirte a una IA, consulta el precio en el sitio oficial.

- **🧠 IA:** Escribe el guion de las diapositivas y el texto de la publicación. Con la skill, también ejecuta el programa y revisa las imágenes. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Valida el guion y genera las diapositivas en PNG y el texto de la publicación en tu computadora, con Python y Chromium o Chrome. No gasta IA.

## Qué incluye el kit

Este kit te ayuda a convertir un tema en un carrusel que responde a la pregunta de la portada, con un guion, diapositivas listas para revisar y el texto de la publicación. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Pedido reutilizable para la IA (en portugués)](kit/carrossel-z/PROMPT.md)**: guía a la IA de tu chat para que escriba las diapositivas y el texto de la publicación a partir de tu tema, tu público y los datos que le des.
- **[Skill para Codex y Claude Code (en portugués)](kit/carrossel-z/SKILL.md)**: enseña al agente (una IA que usa archivos y comandos) a escribir el guion, generar las diapositivas y revisar el resultado.
- **[Motor local para generar las diapositivas](motor/carrossel.py)**: convierte el guion en imágenes de 1080 × 1350 píxeles y guarda el texto de la publicación en un archivo de texto.
- **[Validación automática](motor/carrossel.py)**: señala los campos vacíos y las imágenes que faltan en el guion. Al generar las diapositivas, también te avisa si el texto no cabe.

**Qué más incluye**

- **[Playbook de implementación (en portugués)](PLAYBOOK.md)**: te muestra cómo preparar todo en una carpeta nueva, elegir la estructura narrativa y revisar el resultado final.
- **[Guion de ejemplo](exemplos/exemplo-inema.json)**: incluye un caso simulado en el que se usa la IA para hacer una reserva, junto con las imágenes del ejemplo, para que puedas probar el motor.
- **[Carrusel de ejemplo listo](saida/exemplo-inema)**: muestra las siete diapositivas y el texto de la publicación que se generaron con el guion de ejemplo, para que puedas compararlos con los resultados de tu prueba.

## El proceso, de principio a fin

1. **Tú y la IA** · **Escribe con cualquier IA.** Pega el [prompt del kit](kit/carrossel-z/PROMPT.md) en el chat, indica el tema y guarda el JSON que recibas como `roteiro.json`. Con Codex o Claude Code, usa la skill de abajo para automatizar también el renderizado.
2. **Tú** · **Prepara las imágenes.** Si vas a incluir imágenes, guárdalas junto al guion y usa rutas relativas. El panel `evidencia` permite incorporar comparaciones o registros en texto. El caso de agendamiento incluido está identificado como una simulación.
3. **El motor** · **Valida y genera con el motor.** Ejecuta los dos comandos de abajo desde la raíz del proyecto.
4. **Tú** · **Revisa antes de publicar.** Lee los PNG al tamaño en que se verán en el móvil, verifica las afirmaciones y revisa el encuadre de las imágenes.

```sh
python3 motor/carrossel.py roteiro.json --validar
python3 motor/carrossel.py roteiro.json --out ./meu-carrossel
```

Para renderizar, necesitas Python 3.8+ y Chromium o Chrome. El motor también detecta el Chromium instalado por Playwright. La validación se ejecuta sin navegador. El motor funciona localmente sin API. Tú eliges el chat o agente que escribe el guion.

## Instalación técnica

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

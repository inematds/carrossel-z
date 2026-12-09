# carrossel-z

Motor local que transforma um roteiro em JSON num **carrossel 4:5 (1080x1350)** no formato "tese": capa, slides de texto com título e frase final em negrito, fecho escuro e CTA. Sem API, sem modelo: JSON → HTML → Chromium headless → PNG.

Veja a análise do formato, do layout e do conteúdo do carrossel de referência em [ANALISE.md](ANALISE.md).

## O processo, do início ao fim

1. 🧠 **Tema e chamada** (sessão com o Nei): dor ou desejo de quem lê, em "você". Regra: `inema-design/regras/chamada.md`.
2. 🧠 **Roteiro em JSON**: copie `exemplos/exemplo-inema.json`. Um slide = uma ideia, título curto, 2 a 3 parágrafos, frase final em **negrito**.
3. 🧠 **Imagens**: coloque em `exemplos/assets/` (ou ao lado do JSON) e aponte em `"imagem"`. Use só imagem com direito de uso.
4. ⚙️ **Renderizar**: `python3 motor/carrossel.py meu.json` → `saida/meu/slide-01.png …` e `legenda.txt`.
5. 🧠 **Conferir** cada PNG (texto cabe, número com fonte, sem erro de grafia).
6. ⚙️ **Publicar** (git → portal; Telegram INEMA.VIBE pela skill `postar-telegram`; Instagram/TikTok pelo Metricool).

## Tipos de slide

| tipo | campos | resultado |
|---|---|---|
| `capa` | `manchete` (use `**destaque**`), `imagem` opcional | foto + degradê preto + manchete branca/amarela |
| `texto` | `titulo`, `texto`, `imagem` opcional | fundo branco, título serifado, foto arredondada na base |
| `fecho` | `texto` | fundo preto com faixas amarelas |
| `cta` | `texto` (`{{destaque}}`), `autor.foto_autor` | fundo preto com retrato e chamada |

`autor`: `nome`, `arroba`, `avatar`, `foto_autor`. `legenda` vira `legenda.txt`.

## Requisitos

Python 3 e um Chromium (o do Playwright em `~/.cache/ms-playwright` é achado sozinho). Teste: `python3 motor/carrossel.py exemplos/exemplo-inema.json`.

## Limites

- O motor não confere fatos. Conteúdo com números ou pessoas reais precisa de fonte.
- Fontes: usa Playfair/Open Sans/Montserrat se instaladas; senão cai em DejaVu.

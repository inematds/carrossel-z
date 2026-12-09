#!/usr/bin/env python3
"""carrossel-z: spec JSON -> slides PNG 1080x1350 (formato "carrossel de tese").

Uso:
  python3 motor/carrossel.py exemplos/exemplo-inema.json [--out saida/] [--so-html]

Tipos de slide (campo "tipo"):
  capa    foto (opcional) em cima, manchete grande embaixo, destaque amarelo com **palavra**
  texto   titulo serifado + corpo (paragrafos separados por linha em branco, **negrito**) + foto opcional na base
  fecho   fundo escuro, frase de fechamento
  cta     fundo escuro com foto do autor e chamada final

Imagens: caminho relativo ao JSON, opcional. Sem imagem, o bloco da foto some e o texto ocupa o espaco.
Renderiza com o Chromium headless (sem API, 100% local).
"""
import argparse
import html
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

W, H = 1080, 1350
CHROME_GLOB = Path.home() / ".cache/ms-playwright"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%dpx;height:%dpx}
body{font-family:'Open Sans','Inter','DejaVu Sans',sans-serif;color:#0c0c10}
.s{position:relative;width:%dpx;height:%dpx;overflow:hidden;display:flex;flex-direction:column}
.claro{background:#fff}
.escuro{background:#000;color:#fff}
.perfil{display:flex;align-items:center;justify-content:center;gap:18px;padding:46px 0 0}
.perfil img,.perfil .av{width:104px;height:104px;border-radius:50%%;object-fit:cover;background:#FACC15;
  display:flex;align-items:center;justify-content:center;font:800 44px Montserrat,sans-serif;color:#0c0c10}
.perfil .nome{font:italic 400 25px Montserrat,sans-serif;letter-spacing:.2px;line-height:1.2}
.perfil .arroba{font:800 27px Montserrat,sans-serif}
.perfil .t{text-align:left}
.seta{position:absolute;top:50px;right:46px;width:170px;height:42px;border:2.5px solid #0c0c10;border-radius:22px}
.seta:after{content:"";position:absolute;left:30px;right:24px;top:19px;height:2.5px;background:#0c0c10}
.seta:before{content:"";position:absolute;right:24px;top:12px;width:12px;height:12px;border:solid #0c0c10;
  border-width:2.5px 2.5px 0 0;transform:rotate(45deg)}
.escuro .seta{display:none}
.barra{position:absolute;background:#FACC15;height:20px}
.corpo{padding:30px 66px 0;flex:1;display:flex;flex-direction:column}
.titulo{font:700 62px/1.12 'Playfair Display','DejaVu Serif',Georgia,serif;text-transform:uppercase;letter-spacing:.5px;margin-top:22px}
.texto{margin-top:58px;font:400 38px/1.42 'Open Sans','DejaVu Sans',sans-serif}
.texto p{margin-bottom:34px}
.texto b{font-weight:800}
.foto{margin:0 46px 46px;height:400px;border-radius:22px;background-size:cover;background-position:center top}
.evidencia{flex:none;margin:0 66px 60px;padding:30px 34px;border:2px solid #d6dce8;border-radius:20px;background:#f2f5fa}
.evidencia h2{font-size:30px;margin-bottom:18px}
.evidencia .linha{display:grid;grid-template-columns:1fr 2fr;gap:16px;padding:12px 0;border-top:2px solid #d6dce8;font-size:28px}
.capa{background:#000;color:#fff}
.capa .fundo{position:absolute;inset:0;background-size:cover;background-position:center}
.capa .veu{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,0) 38%%,rgba(0,0,0,.92) 72%%,#000 100%%)}
.capa .manchete{position:absolute;left:66px;right:66px;bottom:210px;font:800 72px/1.16 Montserrat,'DejaVu Sans',sans-serif}
.capa .manchete em{font-style:normal;color:#FACC15}
.capa .perfil{position:absolute;bottom:46px;left:0;right:0;padding:0}
.capa .perfil .t{color:#fff}
.fecho .frase{padding:150px 66px 0;font:500 50px/1.38 Poppins,Montserrat,'DejaVu Sans',sans-serif}
.fecho .frase b{font-weight:800}
.fecho .frase p{margin-bottom:46px}
.cta .foto-autor{flex:1;margin:34px 90px 0;background-size:cover;background-position:center top;border-radius:10px}
.cta .chamada{padding:44px 66px 90px;font:400 36px/1.4 'Open Sans','DejaVu Sans',sans-serif}
.cta .chamada em{font-style:normal;font-weight:800;color:#FACC15}
.sem-foto .texto{margin-top:70px}
""" % (W, H, W, H)

# O Chromium avalia o espaço com as fontes realmente disponíveis na máquina.
CHECAR_LAYOUT = """<script>
const slide = document.querySelector('.s');
for (const fundo of slide.querySelectorAll('.fundo,.foto,.foto-autor')) {
  const imagem = new Image();
  imagem.hidden = true;
  imagem.src = fundo.style.backgroundImage.slice(5, -2);
  document.body.append(imagem);
}
window.addEventListener('load', () => {
  if ([...document.images].some(imagem => !imagem.naturalWidth)) {
    document.body.dataset.layout = 'imagem-invalida';
    return;
  }
  const area = slide.getBoundingClientRect();
  const blocos = slide.querySelectorAll('.manchete,.titulo,.texto,.evidencia,.frase,.chamada');
  const cortado = slide.scrollHeight > slide.clientHeight || slide.scrollWidth > slide.clientWidth
    || [...blocos].some(bloco => {
      const caixa = bloco.getBoundingClientRect();
      return caixa.left < area.left || caixa.top < area.top || caixa.right > area.right || caixa.bottom > area.bottom;
    });
  document.body.dataset.layout = cortado ? 'cortado' : 'ok';
});
</script>"""


def md(txt):
    t = html.escape(txt)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t


def paragrafos(txt):
    return "".join("<p>%s</p>" % md(p.strip()) for p in re.split(r"\n\s*\n", txt.strip()) if p.strip())


def uri(base, p):
    if not p:
        return None
    f = (base / p).resolve()
    if not f.is_file():
        raise ValueError("imagem não encontrada: %s" % f)
    return html.escape(f.as_uri(), quote=True)


def perfil(conf, base):
    av = uri(base, conf.get("avatar"))
    img = '<img src="%s">' % av if av else '<div class="av">%s</div>' % html.escape(conf.get("nome", "?")[:1])
    return ('<div class="perfil">%s<div class="t"><div class="nome">%s</div><div class="arroba">%s</div></div></div>'
            % (img, html.escape(conf.get("nome", "")), html.escape(conf.get("arroba", ""))))


def slide(sl, conf, base):
    tipo = sl.get("tipo", "texto")
    foto = uri(base, sl.get("imagem"))
    if tipo == "capa":
        m = html.escape(sl["manchete"])
        m = re.sub(r"\*\*(.+?)\*\*", r"<em>\1</em>", m)
        foco = {"esquerda": "left", "centro": "center", "direita": "right"}.get(sl.get("foco", "centro"))
        if not foco:
            raise ValueError("'foco' deve ser esquerda, centro ou direita")
        fundo = '<div class="fundo" style="background-image:url(%s);background-position:%s"></div>' % (foto, foco) if foto else ""
        return '<div class="s capa">%s<div class="veu"></div><div class="manchete">%s</div>%s</div>' % (fundo, m, perfil(conf, base))
    if tipo == "fecho":
        return ('<div class="s escuro fecho"><div class="barra" style="top:0;right:0;width:150px"></div>%s'
                '<div class="frase">%s</div><div class="barra" style="bottom:0;left:0;width:220px"></div></div>'
                % (perfil(conf, base), paragrafos(sl["texto"])))
    if tipo == "cta":
        fa = uri(base, conf.get("foto_autor")) or foto
        bloco = '<div class="foto-autor" style="background-image:url(%s)"></div>' % fa if fa else '<div style="flex:1"></div>'
        return ('<div class="s escuro cta"><div class="barra" style="top:0;right:0;width:150px"></div>%s%s'
                '<div class="chamada">%s</div><div class="barra" style="bottom:0;left:0;width:220px"></div></div>'
                % (perfil(conf, base), bloco, md(sl["texto"]).replace("{{", "<em>").replace("}}", "</em>")))
    if tipo != "texto":
        raise ValueError(f"tipo desconhecido: {tipo}")
    painel = sl.get("evidencia")
    classe = "s claro" + ("" if foto or painel else " sem-foto")
    bloco_foto = '<div class="foto" style="background-image:url(%s)"></div>' % foto if foto else ""
    if painel is not None:
        if foto or not isinstance(painel, dict):
            raise ValueError("'evidencia' precisa ser um objeto em slide sem imagem")
        if not isinstance(painel.get("titulo"), str) or not painel["titulo"].strip():
            raise ValueError("'evidencia.titulo' precisa ser preenchido")
        linhas = painel.get("linhas")
        if not isinstance(linhas, list) or not linhas or any(
            not isinstance(linha, list) or len(linha) != 2
            or not all(isinstance(celula, str) and celula.strip() for celula in linha)
            for linha in linhas
        ):
            raise ValueError("'evidencia.linhas' precisa de pares [rótulo, valor] preenchidos")
        html_linhas = "".join(
            '<div class="linha"><b>%s</b><span>%s</span></div>' % (html.escape(rotulo), html.escape(valor))
            for rotulo, valor in linhas
        )
        bloco_foto = '<aside class="evidencia"><h2>%s</h2>%s</aside>' % (html.escape(painel["titulo"]), html_linhas)
    return ('<div class="%s">%s<div class="seta"></div><div class="corpo"><div class="titulo">%s</div>'
            '<div class="texto">%s</div></div>%s</div>'
            % (classe, perfil(conf, base), html.escape(sl["titulo"]), paragrafos(sl["texto"]), bloco_foto))


def achar_chrome():
    layouts = ("chrome-linux*/chrome", "chrome-win*/chrome.exe", "chrome-mac*/*.app/Contents/MacOS/*")
    for cache in sorted(CHROME_GLOB.glob("chromium-*"), reverse=True):
        for layout in layouts:
            for executavel in sorted(cache.glob(layout)):
                if executavel.name in ("chrome", "chrome.exe", "Chromium", "Google Chrome for Testing") and executavel.is_file():
                    return str(executavel)
    for nome in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        if executavel := shutil.which(nome):
            return executavel
    chrome_mac = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if chrome_mac.is_file():
        return str(chrome_mac)
    sys.exit("Chromium não encontrado")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default=None)
    ap.add_argument("--so-html", action="store_true")
    ap.add_argument("--validar", action="store_true", help="valida o roteiro e a existência dos arquivos de imagem")
    a = ap.parse_args()
    spec_path = Path(a.spec).resolve()
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        documentos = montar_documentos(spec, spec_path.parent)
        if a.validar:
            print(f"Roteiro válido: {len(documentos)} slides.")
            return
        out = Path(a.out).resolve() if a.out else spec_path.parent.parent / "saida" / spec_path.stem
        renderizar(out, documentos, spec.get("legenda", ""), None if a.so_html else achar_chrome())
    except (OSError, ValueError, subprocess.SubprocessError) as erro:
        ap.exit(1, f"carrossel-z: {erro}\n")


def montar_documentos(spec, base):
    if not isinstance(spec, dict) or not isinstance(spec.get("slides"), list) or not spec["slides"]:
        raise ValueError("o roteiro precisa de uma lista 'slides' preenchida")
    conf = spec.get("autor", {})
    if not isinstance(conf, dict) or any(
        not isinstance(conf.get(campo, ""), str) for campo in ("nome", "arroba", "avatar", "foto_autor")
    ):
        raise ValueError("'autor' precisa ser um objeto com campos de texto")
    if not isinstance(spec.get("legenda", ""), str):
        raise ValueError("'legenda' precisa ser texto")
    documentos = []
    for i, item in enumerate(spec["slides"], 1):
        try:
            if not isinstance(item, dict):
                raise ValueError("o slide precisa ser um objeto")
            tipo = item.get("tipo", "texto")
            campos = ("manchete",) if tipo == "capa" else ("titulo", "texto") if tipo == "texto" else ("texto",)
            for campo in campos:
                valor = item.get(campo)
                if not isinstance(valor, str) or not valor.strip():
                    raise ValueError(f"'{campo}' precisa ser texto preenchido")
            conteudo = slide(item, conf, base)
        except (KeyError, TypeError, AttributeError, ValueError) as erro:
            raise ValueError(f"slide {i}: {erro}") from erro
        documentos.append(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{conteudo}{CHECAR_LAYOUT}</body>")
    return documentos


def renderizar(out, documentos, legenda, chrome):
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".carrossel-", dir=out) as temporario:
        area = Path(temporario)
        for i, doc in enumerate(documentos, 1):
            hp = area / f"slide-{i:02}.html"
            hp.write_text(doc, encoding="utf-8")
            if not chrome:
                continue
            png = hp.with_suffix(".png")
            resultado = subprocess.run(
                [chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                 "--force-device-scale-factor=1", "--allow-file-access-from-files", "--dump-dom",
                 f"--window-size={W},{H}", f"--screenshot={png}", hp.as_uri()],
                capture_output=True, timeout=90,
            )
            if resultado.returncode or not png.is_file():
                detalhe = resultado.stderr.decode(errors="replace").strip().splitlines()
                raise ValueError(f"falha ao renderizar o slide {i}" + (f": {detalhe[-1]}" if detalhe else ""))
            if b'<body data-layout="imagem-invalida">' in resultado.stdout:
                raise ValueError(f"slide {i}: Chromium não conseguiu abrir uma imagem")
            if b'<body data-layout="ok">' not in resultado.stdout:
                raise ValueError(f"slide {i}: conteúdo cortado ou layout indisponível. Encurte o texto ou divida o slide.")
            with png.open("rb") as imagem:
                cabecalho = imagem.read(24)
            if cabecalho[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" or cabecalho[16:24] != struct.pack(">II", W, H):
                raise ValueError(f"PNG inválido ou fora de 1080 × 1350 no slide {i}")
        (area / "legenda.txt").write_text(legenda, encoding="utf-8")
        for arquivo in area.iterdir():
            arquivo.replace(out / arquivo.name)
        extensoes = {"html", "png"} if chrome else {"html"}
        for arquivo in out.iterdir():
            antigo = re.fullmatch(r"slide-(\d{2,})\.(html|png)", arquivo.name)
            if antigo and int(antigo[1]) > len(documentos) and antigo[2] in extensoes and arquivo.is_file():
                arquivo.unlink()
    print("pronto:", out)


if __name__ == "__main__":
    main()

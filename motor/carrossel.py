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
import argparse, html, json, re, subprocess, sys, tempfile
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
.foto{margin:0 46px 46px;height:%dpx;border-radius:22px;background-size:cover;background-position:center top}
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
""" % (W, H, W, H, 0)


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
    if not f.exists():
        sys.exit("imagem nao encontrada: %s" % f)
    return f.as_uri()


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
        fundo = '<div class="fundo" style="background-image:url(%s)"></div>' % foto if foto else ""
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
    # texto
    classe = "s claro" + ("" if foto else " sem-foto")
    bloco_foto = '<div class="foto" style="background-image:url(%s);height:400px"></div>' % foto if foto else ""
    return ('<div class="%s">%s<div class="seta"></div><div class="corpo"><div class="titulo">%s</div>'
            '<div class="texto">%s</div></div>%s</div>'
            % (classe, perfil(conf, base), html.escape(sl["titulo"]), paragrafos(sl["texto"]), bloco_foto))


def achar_chrome():
    for c in sorted(CHROME_GLOB.glob("chromium-*/chrome-linux/chrome"), reverse=True):
        return str(c)
    for n in ("chromium", "chromium-browser", "google-chrome"):
        r = subprocess.run(["which", n], capture_output=True, text=True)
        if r.stdout.strip():
            return r.stdout.strip()
    sys.exit("Chromium nao encontrado")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default=None)
    ap.add_argument("--so-html", action="store_true")
    a = ap.parse_args()
    spec_path = Path(a.spec).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    base = spec_path.parent
    out = Path(a.out) if a.out else base.parent / "saida" / spec_path.stem
    out.mkdir(parents=True, exist_ok=True)
    conf = spec.get("autor", {})
    chrome = None if a.so_html else achar_chrome()
    for i, sl in enumerate(spec["slides"], 1):
        doc = "<!doctype html><meta charset=utf-8><style>%s</style><body>%s</body>" % (CSS, slide(sl, conf, base))
        hp = out / ("slide-%02d.html" % i)
        hp.write_text(doc, encoding="utf-8")
        if a.so_html:
            continue
        png = out / ("slide-%02d.png" % i)
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--allow-file-access-from-files",
                        "--window-size=%d,%d" % (W, H), "--screenshot=%s" % png, hp.as_uri()],
                       capture_output=True, timeout=90)
        if not png.exists():
            sys.exit("falhou ao renderizar slide %d" % i)
        print("ok", png)
    (out / "legenda.txt").write_text(spec.get("legenda", ""), encoding="utf-8")
    print("pronto:", out)


if __name__ == "__main__":
    main()

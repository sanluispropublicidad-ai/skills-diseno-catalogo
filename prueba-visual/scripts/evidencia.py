#!/usr/bin/env python3
"""evidencia.py — motor de evidencia visual.

Toma capturas, las anota (paso, hora, veredicto) y arma un EVIDENCIA.html
autocontenido: el par antes/despues arriba, la secuencia de pasos abajo y el
video de muestra cuando el flujo es de clics. Un solo archivo que se abre en
cualquier navegador, sin depender de que GitHub renderice nada.

Uso:
  evidencia.py init  --dir <proyecto>/evidencia/2026-10-21-algo --titulo "Que se probo"
  evidencia.py shot  --dir <mismo> --paso "Abri el panel" --url http://localhost:3000
  evidencia.py shot  --dir <mismo> --paso "Compila" --cmd "npm run build" --estado ok
  evidencia.py shot  --dir <mismo> --paso "Estado final" --archivo /tmp/final.png
  evidencia.py video --dir <mismo> --archivo /tmp/demo.webm --paso "Recorrido completo"
  evidencia.py index --dir <mismo>
"""

from __future__ import annotations

import argparse
import base64
import html as _html
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ANCHO = 1280
BANDA_SUP = 62
BANDA_INF = 64
MARGEN = 16
MAX_PESO_KB = 400

COLORES = {
    "ok": (22, 122, 62),
    "falla": (168, 32, 38),
    "no-probado": (90, 90, 96),
}


def _fuente(tam: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for ruta in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans.ttf",
    ):
        if os.path.exists(ruta):
            return ImageFont.truetype(ruta, tam)
    return ImageFont.load_default()


def _slug(texto: str, n: int) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", texto.lower().strip())
    base = re.sub(r"-{2,}", "-", base).strip("-")[:42]
    return f"{n:02d}-{base or 'paso'}"


def _estado_dir(d: Path) -> dict:
    meta = d / "evidencia.json"
    if meta.exists():
        return json.loads(meta.read_text(encoding="utf-8"))
    return {"titulo": d.name, "creado": datetime.now().isoformat(timespec="seconds"), "pasos": []}


def _guardar(d: Path, meta: dict) -> None:
    (d / "evidencia.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def _captura_url(url: str, destino: Path) -> Path:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--no-sandbox"])
        pag = nav.new_page(viewport={"width": ANCHO, "height": 800}, device_scale_factor=1)
        pag.goto(url, wait_until="networkidle", timeout=45000)
        pag.wait_for_timeout(600)
        pag.screenshot(path=str(destino), full_page=False)
        nav.close()
    return destino


def _captura_cmd(cmd: str, destino: Path) -> Path:
    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
    crudo = (proc.stdout or "") + (proc.stderr or "")
    lineas = crudo.strip().splitlines() or ["(sin salida)"]
    lineas = lineas[:40]
    fuente = _fuente(15)
    alto = 40 + len(lineas) * 20 + 20
    img = Image.new("RGB", (ANCHO, max(alto, 200)), (12, 12, 14))
    dib = ImageDraw.Draw(img)
    for i, linea in enumerate(lineas):
        color = (210, 210, 214)
        if "error" in linea.lower() or "fail" in linea.lower():
            color = (240, 120, 120)
        dib.text((MARGEN, 22 + i * 20), linea[:150], font=fuente, fill=color)
    img.save(destino)
    return destino


def _normalizar(img: Image.Image) -> Image.Image:
    if img.width != ANCHO:
        alto = round(img.height * ANCHO / img.width)
        img = img.resize((ANCHO, alto), Image.LANCZOS)
    return img


def _anotar(base: Path, paso: str, numero: int, estado: str, nota: str | None) -> Path:
    cuerpo = _normalizar(Image.open(base).convert("RGB"))
    total = BANDA_SUP + cuerpo.height + BANDA_INF
    lienzo = Image.new("RGB", (ANCHO, total), (250, 250, 248))
    lienzo.paste(cuerpo, (0, BANDA_SUP))

    dib = ImageDraw.Draw(lienzo)
    f_tit = _fuente(20)
    f_chico = _fuente(15)

    dib.rectangle([0, 0, ANCHO, BANDA_SUP], fill=(14, 14, 16))
    dib.text((MARGEN, 12), f"PASO {numero:02d}", font=f_tit, fill=(255, 255, 255))
    dib.text((MARGEN + 150, 16), f"{datetime.now():%Y-%m-%d %H:%M}", font=f_chico, fill=(150, 150, 155))
    recorte = paso if len(paso) <= 74 else paso[:71] + "..."
    dib.text((MARGEN + 340, 16), recorte, font=f_chico, fill=(230, 230, 232))

    color = COLORES.get(estado, COLORES["no-probado"])
    dib.rectangle([0, total - BANDA_INF, ANCHO, total], fill=color)
    etiqueta = {"ok": "OK", "falla": "FALLA", "no-probado": "NO PROBADO"}.get(estado, "NO PROBADO")
    dib.text((MARGEN, total - BANDA_INF + 20), etiqueta, font=f_tit, fill=(255, 255, 255))
    if nota:
        dib.text((MARGEN + 170, total - BANDA_INF + 24), nota[:90], font=f_chico, fill=(245, 245, 245))

    lienzo.save(base, optimize=True)
    return base


def _b64(ruta: Path) -> str:
    return base64.b64encode(ruta.read_bytes()).decode("ascii")


def _index(d: Path, meta: dict) -> Path:
    pasos = meta["pasos"]
    marca = {"ok": "OK", "falla": "FALLA", "no-probado": "NO PROBADO"}
    clase = {"ok": "ok", "falla": "falla", "no-probado": "np"}
    n_ok = sum(1 for p in pasos if p["estado"] == "ok")
    n_falla = sum(1 for p in pasos if p["estado"] == "falla")
    n_np = sum(1 for p in pasos if p["estado"] == "no-probado")

    def img_tag(p: dict) -> str:
        src = _b64(d / p["archivo"])
        return f'<img alt="paso {p["numero"]:02d}" src="data:image/png;base64,{src}">'

    par = ""
    if len(pasos) >= 2:
        a, b = pasos[0], pasos[-1]
        par = f"""
  <section class="par">
    <figure><figcaption>ANTES — paso {a['numero']:02d} · {_html.escape(a['paso'])}</figcaption>{img_tag(a)}</figure>
    <figure><figcaption>DESPUÉS — paso {b['numero']:02d} · {_html.escape(b['paso'])}</figcaption>{img_tag(b)}</figure>
  </section>"""

    video = ""
    v = meta.get("video")
    if v:
        vruta = d / v["archivo"]
        if vruta.exists():
            mime = "video/mp4" if vruta.suffix.lower() == ".mp4" else "video/webm"
            if vruta.stat().st_size <= 6 * 1024 * 1024:
                vsrc = f"data:{mime};base64,{_b64(vruta)}"
            else:
                vsrc = v["archivo"]
            video = f"""
  <section class="video">
    <h2>Video de muestra — {_html.escape(v.get('paso') or 'el recorrido')}</h2>
    <video controls preload="metadata" src="{vsrc}"></video>
  </section>"""

    tarjetas = []
    for p in pasos:
        nota = f"<p class='nota'>{_html.escape(p['nota'])}</p>" if p.get("nota") else ""
        tarjetas.append(f"""
    <article class="paso">
      <header><span class="num">PASO {p['numero']:02d}</span><span class="hora">{p['hora']}</span>
      <span class="veredicto {clase[p['estado']]}">{marca[p['estado']]}</span></header>
      <h3>{_html.escape(p['paso'])}</h3>
      {img_tag(p)}{nota}
    </article>""")

    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Evidencia — {_html.escape(meta['titulo'])}</title>
<style>
  body{{margin:0;font-family:system-ui,sans-serif;background:#101014;color:#eee}}
  main{{max-width:1100px;margin:0 auto;padding:20px 16px 48px}}
  h1{{font-size:22px;margin:0 0 4px}} .sub{{color:#9a9aa2;font-size:13px;margin-bottom:18px}}
  .resumen{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px}}
  .chip{{padding:4px 12px;border-radius:20px;font-size:12.5px;font-weight:600}}
  .chip.ok{{background:#167a3e}} .chip.falla{{background:#a82026}} .chip.np{{background:#5a5a60}}
  .par{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:26px}}
  @media (max-width:700px){{.par{{grid-template-columns:1fr}}}}
  figure{{margin:0}} figcaption{{font-size:13px;font-weight:700;margin-bottom:6px;color:#f0b429}}
  img{{width:100%;border:1px solid #2c2c33;border-radius:8px;display:block}}
  .video video{{width:100%;border-radius:8px;border:1px solid #2c2c33}}
  .paso{{background:#17171c;border:1px solid #2c2c33;border-radius:10px;padding:14px;margin-bottom:16px}}
  .paso header{{display:flex;gap:10px;align-items:center;font-size:12.5px;color:#9a9aa2}}
  .paso h3{{margin:6px 0 10px;font-size:16px}}
  .veredicto{{margin-left:auto;padding:2px 10px;border-radius:12px;color:#fff;font-weight:700}}
  .veredicto.ok{{background:#167a3e}} .veredicto.falla{{background:#a82026}} .veredicto.np{{background:#5a5a60}}
  .nota{{color:#c9c9cf;font-size:13.5px}}
</style></head><body><main>
  <h1>Evidencia — {_html.escape(meta['titulo'])}</h1>
  <div class="sub">Creado: {meta['creado']} · {len(pasos)} paso(s) · carpeta {d.name}</div>
  <div class="resumen"><span class="chip ok">{n_ok} OK</span><span class="chip falla">{n_falla} FALLA</span><span class="chip np">{n_np} NO PROBADO</span></div>
  {par}{video}
  <section class="pasos">{''.join(tarjetas)}
  </section>
</main></body></html>"""

    ruta = d / "EVIDENCIA.html"
    ruta.write_text(doc, encoding="utf-8")
    viejo = d / "EVIDENCIA.md"
    if viejo.exists():
        viejo.unlink()
    return ruta


def cmd_init(args) -> int:
    d = Path(args.dir)
    d.mkdir(parents=True, exist_ok=True)
    meta = {"titulo": args.titulo, "creado": datetime.now().isoformat(timespec="seconds"), "pasos": []}
    _guardar(d, meta)
    _index(d, meta)
    print(f"ok: {d}/EVIDENCIA.html")
    return 0


def cmd_shot(args) -> int:
    d = Path(args.dir)
    if not (d / "evidencia.json").exists():
        print("error: corre init primero", file=sys.stderr)
        return 2
    meta = _estado_dir(d)
    numero = len(meta["pasos"]) + 1
    crudo = d / f".tmp-{numero:02d}.png"

    if args.url:
        _captura_url(args.url, crudo)
    elif args.cmd:
        _captura_cmd(args.cmd, crudo)
    elif args.archivo:
        Image.open(args.archivo).convert("RGB").save(crudo)
    else:
        print("error: falta --url, --cmd o --archivo", file=sys.stderr)
        return 2

    destino = d / f"{_slug(args.paso, numero)}.png"
    crudo.rename(destino)
    _anotar(destino, args.paso, numero, args.estado, args.nota)

    peso = destino.stat().st_size // 1024
    if peso > MAX_PESO_KB:
        print(f"aviso: {destino.name} pesa {peso}KB (tope {MAX_PESO_KB}KB)", file=sys.stderr)

    meta["pasos"].append(
        {
            "numero": numero,
            "paso": args.paso,
            "estado": args.estado,
            "hora": f"{datetime.now():%H:%M:%S}",
            "archivo": destino.name,
            "nota": args.nota,
        }
    )
    _guardar(d, meta)
    _index(d, meta)
    print(f"ok: {destino} ({peso}KB)")
    return 0


def cmd_video(args) -> int:
    d = Path(args.dir)
    if not (d / "evidencia.json").exists():
        print("error: corre init primero", file=sys.stderr)
        return 2
    origen = Path(args.archivo)
    if not origen.exists():
        print("error: el video no existe", file=sys.stderr)
        return 2
    destino = d / f"demo{origen.suffix.lower()}"
    shutil.copyfile(origen, destino)
    meta = _estado_dir(d)
    meta["video"] = {"archivo": destino.name, "paso": args.paso}
    _guardar(d, meta)
    _index(d, meta)
    print(f"ok: {destino} ({destino.stat().st_size // 1024}KB)")
    return 0


def cmd_index(args) -> int:
    d = Path(args.dir)
    meta = _estado_dir(d)
    print(_index(d, meta))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="evidencia")
    sub = ap.add_subparsers(dest="cmd", required=True)

    i = sub.add_parser("init")
    i.add_argument("--dir", required=True)
    i.add_argument("--titulo", required=True)
    i.set_defaults(func=cmd_init)

    s = sub.add_parser("shot")
    s.add_argument("--dir", required=True)
    s.add_argument("--paso", required=True)
    s.add_argument("--url")
    s.add_argument("--cmd")
    s.add_argument("--archivo")
    s.add_argument("--estado", default="ok", choices=list(COLORES))
    s.add_argument("--nota")
    s.set_defaults(func=cmd_shot)

    v = sub.add_parser("video")
    v.add_argument("--dir", required=True)
    v.add_argument("--archivo", required=True)
    v.add_argument("--paso")
    v.set_defaults(func=cmd_video)

    x = sub.add_parser("index")
    x.add_argument("--dir", required=True)
    x.set_defaults(func=cmd_index)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

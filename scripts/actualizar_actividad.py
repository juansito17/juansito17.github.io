"""Actualiza la sección «Actividad en GitHub» de index.html.

Consulta con `gh` el calendario de contribuciones del último año de la cuenta
con la que está iniciada la sesión (incluye los repositorios privados, que
GitHub solo cuenta, sin mostrar su contenido) y reescribe lo que hay entre
<!-- actividad:inicio --> y <!-- actividad:fin -->: las cifras, el calendario
en SVG y la tabla por mes. La página no hace ninguna petición a GitHub.

Uso, desde la raíz del repositorio:
    python scripts/actualizar_actividad.py
    python scripts/actualizar_actividad.py --json datos.json   # sin red
"""
import argparse
import datetime as dt
import html
import json
import subprocess
import sys
from collections import OrderedDict
from pathlib import Path

PAGINA = Path(__file__).resolve().parent.parent / "index.html"
INICIO, FIN = "<!-- actividad:inicio -->", "<!-- actividad:fin -->"

CONSULTA = """query { viewer { login createdAt contributionsCollection {
  startedAt endedAt contributionCalendar { totalContributions
    weeks { contributionDays { date contributionCount } } } } } }"""

# Límite inferior de cada nivel del calendario (0 es «sin contribuciones»).
NIVELES = [1, 3, 7, 15]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago",
                "sep", "oct", "nov", "dic"]

CELDA, PASO, IZQ, ARRIBA = 11, 14, 30, 18


def miles(n):
    return f"{n:,}".replace(",", ".")


def fecha_larga(d):
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def nivel(n):
    return sum(n >= x for x in NIVELES)


def rangos():
    textos = ["0"]
    for i, ini in enumerate(NIVELES):
        if i + 1 < len(NIVELES):
            fin = NIVELES[i + 1] - 1
            textos.append(str(ini) if ini == fin else f"{ini}–{fin}")
        else:
            textos.append(f"{ini} o más")
    return textos


def consultar():
    salida = subprocess.run(["gh", "api", "graphql", "-f", f"query={CONSULTA}"],
                            check=True, capture_output=True, text=True, encoding="utf-8")
    return json.loads(salida.stdout)


def contribuciones(n):
    if n == 0:
        return "Sin contribuciones"
    return "1 contribución" if n == 1 else f"{miles(n)} contribuciones"


def armar(datos):
    viewer = datos["data"]["viewer"]
    calendario = viewer["contributionsCollection"]["contributionCalendar"]
    dias = [(dt.date.fromisoformat(d["date"]), d["contributionCount"])
            for semana in calendario["weeks"] for d in semana["contributionDays"]]
    total = calendario["totalContributions"]
    activos = sum(1 for _, n in dias if n)
    racha = mejor = 0
    for _, n in dias:
        racha = racha + 1 if n else 0
        mejor = max(mejor, racha)
    por_mes = OrderedDict()
    for d, n in dias:
        por_mes[(d.year, d.month)] = por_mes.get((d.year, d.month), 0) + n
    (anio_top, mes_top), n_top = max(por_mes.items(), key=lambda kv: kv[1])
    desde = viewer["createdAt"][:4]
    primero, ultimo = dias[0][0], dias[-1][0]

    # Calendario: columnas por semana (domingo a sábado), como en GitHub.
    domingo0 = primero - dt.timedelta(days=(primero.weekday() + 1) % 7)
    celdas = []
    for d, n in dias:
        col = (d - domingo0).days // 7
        fila = (d.weekday() + 1) % 7
        x, y = IZQ + col * PASO, ARRIBA + fila * PASO
        texto = f"{contribuciones(n)} el {fecha_larga(d)}"
        celdas.append(f'<rect class="a{nivel(n)}" x="{x}" y="{y}" width="{CELDA}" height="{CELDA}" rx="2">'
                      f"<title>{html.escape(texto)}</title></rect>")
    columnas = (dias[-1][0] - domingo0).days // 7 + 1
    ancho, alto = IZQ + columnas * PASO, ARRIBA + 7 * PASO
    # Un mes se rotula en la primera semana que empieza en él; el primero se
    # quita si no deja espacio para el texto antes del siguiente.
    marcas, mes_previo = [], None
    for col in range(columnas):
        ref = max(domingo0 + dt.timedelta(days=7 * col), primero)
        if ref.month != mes_previo:
            marcas.append((col, ref.month))
            mes_previo = ref.month
    if len(marcas) > 1 and marcas[1][0] - marcas[0][0] < 3:
        marcas.pop(0)
    etiquetas_mes = "".join(f'<text x="{IZQ + c * PASO}" y="11">{MESES_CORTOS[m - 1]}</text>'
                            for c, m in marcas)
    dias_semana = "".join(f'<text x="0" y="{ARRIBA + f * PASO + 9}">{t}</text>'
                          for f, t in ((1, "lun"), (3, "mié"), (5, "vie")))
    resumen = (f"{miles(total)} contribuciones entre el {fecha_larga(primero)} y el {fecha_larga(ultimo)}, "
               f"en {activos} días. El mes con más fue {MESES[mes_top - 1]} de {anio_top}, con {miles(n_top)}.")

    leyenda = "".join(f'<li><span class="muestra a{i}" aria-hidden="true"></span>{t}</li>'
                      for i, t in enumerate(rangos()))
    filas = "".join(f"<tr><th scope=\"row\">{MESES[m - 1].capitalize()} de {a}</th>"
                    f"<td>{miles(n)}</td></tr>" for (a, m), n in por_mes.items())

    return f"""{INICIO}
      <p>Contribuciones del último año en mi cuenta: commits, pull requests e issues. Incluyen las de repositorios privados, que GitHub cuenta sin mostrar su contenido. Datos al {fecha_larga(ultimo)}.</p>
      <ul class="cifras">
        <li><span class="cifra">{miles(total)}</span><span class="cifra-texto">contribuciones en el último año</span></li>
        <li><span class="cifra">{activos}</span><span class="cifra-texto">días con actividad</span><span class="cifra-nota">de {len(dias)}</span></li>
        <li><span class="cifra">{mejor}</span><span class="cifra-texto">días seguidos, la racha más larga</span></li>
        <li><span class="cifra">{desde}</span><span class="cifra-texto">año en que abrí mi cuenta</span></li>
      </ul>
      <figure class="calendario">
        <div class="cal-desliza" tabindex="0" role="group" aria-label="Calendario de contribuciones; en pantallas pequeñas se desliza a los lados">
          <svg viewBox="0 0 {ancho} {alto}" role="img" aria-labelledby="act-resumen" focusable="false">
            <g class="etiquetas-cal">{etiquetas_mes}{dias_semana}</g>
            <g>{"".join(celdas)}</g>
          </svg>
        </div>
        <figcaption id="act-resumen">{html.escape(resumen)} Pasa el cursor por un día para ver su número.</figcaption>
      </figure>
      <ul class="leyenda-cal" aria-label="Contribuciones por día, de menos a más">{leyenda}</ul>
      <details class="por-mes">
        <summary>Ver contribuciones por mes</summary>
        <table>
          <thead><tr><th scope="col">Mes</th><th scope="col">Contribuciones</th></tr></thead>
          <tbody>{filas}</tbody>
        </table>
      </details>
      <p><a href="https://github.com/{viewer['login']}">Mi perfil en GitHub</a></p>
      {FIN}"""


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--json", help="usar esta respuesta guardada de la API en vez de consultar")
    args = p.parse_args()
    datos = json.load(open(args.json, encoding="utf-8")) if args.json else consultar()
    bloque = armar(datos)
    texto = PAGINA.read_text(encoding="utf-8")
    if texto.count(INICIO) != 1 or texto.count(FIN) != 1:
        sys.exit(f"{PAGINA} debe tener una vez cada marca {INICIO} y {FIN}")
    a, b = texto.index(INICIO), texto.index(FIN) + len(FIN)
    PAGINA.write_text(texto[:a] + bloque + texto[b:], encoding="utf-8", newline="\n")
    print("Actividad actualizada:", bloque.count("<rect"), "días")


if __name__ == "__main__":
    main()

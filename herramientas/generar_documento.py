"""Genera los diagramas PNG y el Word de revisión de un documento funcional.

Las fuentes de verdad son los archivos Markdown de `modulos/<módulo>/documento/`.
El script:
1. Extrae cada bloque Mermaid de las partes numeradas (00_ a 99_) y lo renderiza a PNG
   en `modulos/<módulo>/documento/diagramas/mermaid/` si existe esa subcarpeta,
   o en `diagramas/` para módulos con la estructura anterior.
2. Ensambla las partes en orden, reemplaza cada bloque Mermaid por su imagen e incorpora
   los PNG externos ya exportados (por ejemplo, BPMN y Draw.io).
3. Da formato a las tablas del Word (bordes y encabezado sombreado) y ajusta las imágenes
   al área utilizable de la página.

Uso:
    python3 herramientas/generar_documento.py <módulo> [--version 0.1] [--titulo "..."]

Ejemplo:
    python3 herramientas/generar_documento.py acr --version 0.1

Requisitos: ver herramientas/INSTALACION.md.
"""
import argparse
import glob
import os
import re
import subprocess
import sys

import docx
import pypandoc
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser("~")
MMDC = os.environ.get("NOVA_MMDC", os.path.join(HOME, ".local/mermaid/node_modules/.bin/mmdc"))
PUPPETEER = os.environ.get("NOVA_PUPPETEER", os.path.join(HOME, ".local/mermaid/puppeteer-config.json"))
LIBS = os.environ.get("NOVA_CHROMELIBS", os.path.join(HOME, ".local/chromelibs"))
PATRON = re.compile(r"```mermaid\n(.*?)```", re.S)
IMAGEN_EXTERNA = re.compile(r"!\[[^\]\n]*\]\(((?:diagramas|capturas)/[^)\n]+\.png)\)")
MARCA_INDICE = "[[INDICE_WORD]]"


def entorno():
    """Agrega las librerías y fuentes del navegador solo si existen en el perfil del usuario."""
    variables = dict(os.environ)
    if os.path.isdir(os.path.join(LIBS, "root")):
        variables["LD_LIBRARY_PATH"] = f"{LIBS}/root/usr/lib64:{LIBS}/root/lib64"
    if os.path.isfile(os.path.join(LIBS, "fonts.conf")):
        variables["FONTCONFIG_FILE"] = f"{LIBS}/fonts.conf"
    return variables


def partes(carpeta):
    return sorted(glob.glob(os.path.join(carpeta, "[0-9][0-9]*.md")))


def renderizar(carpeta_diagramas, nombre, codigo):
    """Renderiza un bloque Mermaid; devuelve la ruta del PNG o None si falla."""
    mmd = os.path.join(carpeta_diagramas, nombre + ".mmd")
    png = os.path.join(carpeta_diagramas, nombre + ".png")
    with open(mmd, "w", encoding="utf-8") as archivo:
        archivo.write(codigo)
    try:
        resultado = subprocess.run(
            [MMDC, "-i", mmd, "-o", png, "-p", PUPPETEER, "-s", "2", "-b", "white"],
            capture_output=True, text=True, env=entorno(), timeout=180,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"ERROR al renderizar {nombre}: {error}", file=sys.stderr)
        return None
    if resultado.returncode != 0 or not os.path.exists(png):
        print(f"ERROR al renderizar {nombre}: {(resultado.stderr or resultado.stdout)[-400:]}", file=sys.stderr)
        return None
    return png


def ensamblar(carpeta):
    ruta_mermaid = "diagramas"
    if os.path.isdir(os.path.join(carpeta, "diagramas", "mermaid")):
        ruta_mermaid = "diagramas/mermaid"
    carpeta_mermaid = os.path.join(carpeta, ruta_mermaid)
    os.makedirs(carpeta_mermaid, exist_ok=True)
    textos, fallidos, total, renderizados = [], [], 0, 0
    for ruta in partes(carpeta):
        base = os.path.basename(ruta)[:-3]
        contenido = open(ruta, encoding="utf-8").read().strip()
        for imagen in IMAGEN_EXTERNA.findall(contenido):
            if not os.path.isfile(os.path.join(carpeta, imagen)):
                fallidos.append(imagen)
                print(f"ERROR: falta exportar {imagen} (referenciada en {base}.md)", file=sys.stderr)
        contador = 0

        def reemplazo(coincidencia):
            nonlocal contador, total, renderizados
            contador += 1
            total += 1
            nombre = f"{base}_d{contador:02d}"
            if renderizar(carpeta_mermaid, nombre, coincidencia.group(1)) is None:
                fallidos.append(nombre)
                return coincidencia.group(0)
            renderizados += 1
            return f"![Figura: {nombre}]({ruta_mermaid}/{nombre}.png)"

        textos.append(PATRON.sub(reemplazo, contenido))
    print(f"Mermaid: {renderizados} de {total} renderizados")
    if fallidos:
        print("Fallidos:", ", ".join(fallidos), file=sys.stderr)
    return "\n\n".join(textos), fallidos


def generar_word(carpeta, markdown, salida, titulo):
    argumentos_indice = ["--toc-depth=3"]
    if MARCA_INDICE in markdown:
        argumentos_indice = ["--toc-depth=2", "--metadata", "toc-title=Índice"]
    argumentos_titulo = ["--metadata", f"title={titulo}"] if titulo else []
    pypandoc.convert_text(
        markdown, "docx", format="markdown+pipe_tables", outputfile=salida,
        extra_args=[
            "--toc", *argumentos_indice, f"--resource-path={carpeta}",
            *argumentos_titulo, "--metadata", "lang=es-PE",
        ],
    )


def colocar_indice(documento):
    marcas = [p for p in documento.paragraphs if p.text == MARCA_INDICE]
    if not marcas:
        return
    cuerpo = documento.element.body
    indices = [
        bloque for bloque in cuerpo.findall(qn("w:sdt"))
        if any(campo.text and campo.text.lstrip().startswith("TOC ")
               for campo in bloque.iter(qn("w:instrText")))
    ]
    if len(marcas) != 1 or len(indices) != 1:
        raise ValueError("Se necesita una sola marca y un solo índice de Word.")
    marca, = marcas
    indice, = indices
    primero = next((p for p in documento.paragraphs
                    if p.style and p.style.style_id == "Heading1"), None)
    titulo = indice.find(f"{qn('w:sdtContent')}/{qn('w:p')}")
    if primero is None or titulo is None:
        raise ValueError("No se encontró el título del índice o del primer capítulo.")

    marca._p.addnext(indice)
    cuerpo.remove(marca._p)
    titulo.get_or_add_pPr().get_or_add_pageBreakBefore().val = True
    primero.paragraph_format.page_break_before = True
    configuracion = documento.settings.element
    actualizar = configuracion.find(qn("w:updateFields"))
    if actualizar is None:
        actualizar = OxmlElement("w:updateFields")
        configuracion.insert_element_before(actualizar, "w:hdrShapeDefaults", "w:footnotePr")
    actualizar.set(qn("w:val"), "true")


def formatear_caratula(documento):
    inicio = documento.paragraphs[:3]
    if [p.style.style_id for p in inicio] != ["Title", "Subtitle", "Date"]:
        return
    for i, parrafo in enumerate(inicio):
        parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        formato = parrafo.paragraph_format
        formato.space_before = Pt(19 if i == 0 else 0)
        formato.space_after = Pt(13 if i < 2 else 9)
        formato.keep_with_next = True
        for texto in parrafo.runs:
            texto.font.size = Pt(28 if i == 0 else 14)
            texto.font.color.rgb = RGBColor.from_string("1F4E79" if i == 0 else "595959")
            texto.bold = i == 0
            texto.italic = False


def formatear_word(salida):
    documento = docx.Document(salida)
    if any(p.text == MARCA_INDICE for p in documento.paragraphs):
        formatear_caratula(documento)
    colocar_indice(documento)
    for tabla in documento.tables:
        bordes = OxmlElement("w:tblBorders")
        for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
            linea = OxmlElement(f"w:{lado}")
            for atributo, valor in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "9CA3AF")):
                linea.set(qn(f"w:{atributo}"), valor)
            bordes.append(linea)
        tabla._tbl.tblPr.append(bordes)
        for celda in tabla.rows[0].cells:
            sombra = OxmlElement("w:shd")
            sombra.set(qn("w:val"), "clear")
            sombra.set(qn("w:color"), "auto")
            sombra.set(qn("w:fill"), "E8EDF2")
            celda._tc.get_or_add_tcPr().append(sombra)
            for parrafo in celda.paragraphs:
                for texto in parrafo.runs:
                    texto.bold = True
        for fila in tabla.rows:
            for celda in fila.cells:
                for parrafo in celda.paragraphs:
                    for texto in parrafo.runs:
                        texto.font.size = Pt(8.5)
    seccion = documento.sections[0]
    if seccion.page_width and seccion.left_margin and seccion.right_margin:
        ancho = seccion.page_width - seccion.left_margin - seccion.right_margin
    else:
        ancho = Inches(6.3)
    if seccion.page_height and seccion.top_margin and seccion.bottom_margin:
        alto = seccion.page_height - seccion.top_margin - seccion.bottom_margin - Inches(0.55)
    else:
        alto = Inches(8)
    for forma in documento.inline_shapes:
        proporcion = min(1, ancho / forma.width, alto / forma.height)
        if proporcion < 1:
            forma.width = int(forma.width * proporcion)
            forma.height = int(forma.height * proporcion)
    documento.save(salida)
    print(f"Word: {salida} · {len(documento.tables)} tablas · {len(documento.inline_shapes)} imágenes")


def main():
    parser = argparse.ArgumentParser(description="Genera diagramas y Word de un documento funcional.")
    parser.add_argument("modulo", help="Carpeta del módulo dentro de modulos/, por ejemplo acr")
    parser.add_argument("--version", default="0.1", help="Versión del documento, por ejemplo 0.2")
    parser.add_argument("--titulo", default=None, help="Título del Word")
    argumentos = parser.parse_args()

    carpeta = os.path.join(RAIZ, "modulos", argumentos.modulo, "documento")
    if not os.path.isdir(carpeta):
        sys.exit(f"No existe la carpeta del documento: {carpeta}")
    if not partes(carpeta):
        sys.exit(f"No hay partes numeradas (00_ a 99_) en {carpeta}")
    version = argumentos.version.replace(".", "_")
    salida = os.path.join(carpeta, f"Documento_Funcional_Estructura_-_Modulo_{argumentos.modulo.upper()}_v{version}.docx")

    texto, errores = ensamblar(carpeta)
    if errores:
        sys.exit(1)
    titulo = argumentos.titulo
    if titulo is None and not texto.startswith("---\ntitle:"):
        titulo = f"Documento Funcional Estructura – Módulo {argumentos.modulo.upper()}"
    generar_word(carpeta, texto, salida, titulo)
    formatear_word(salida)


if __name__ == "__main__":
    main()

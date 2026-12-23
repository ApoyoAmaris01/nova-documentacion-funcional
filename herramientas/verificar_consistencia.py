"""Verifica la consistencia interna de un documento funcional.

Comprueba, con la convención de identificadores del repositorio:
1. Cada regla de negocio definida en el capítulo 3 tiene al menos un escenario de aceptación.
2. Cada regla aparece en la matriz de reglas del capítulo 7.
3. Cada regla está citada en al menos un caso de uso del capítulo 5.
4. Toda regla citada en casos de uso, escenarios o matriz existe en el capítulo 3.
5. No quedan marcas de trabajo prohibidas (TBD, [PENDIENTE], puntos suspensivos, "p. ej.").

Uso:
    python3 herramientas/verificar_consistencia.py <módulo> [--prefijo RN-ACR]

La convención de archivos es la de modulos/_plantilla/README.md:
- capítulo 3: partes que empiezan por 03
- capítulo 5: partes que empiezan por 05; los escenarios en la parte que contiene "criterios"
- capítulo 7: partes que empiezan por 07
"""
import argparse
import glob
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARCAS = [r"\bTBD\b", r"\[PENDIENTE", r"\[HIPÓTESIS", r"\[verificar", r"…", r"\.\.\.", r"\bp\. ej\."]


def leer(archivos):
    return "".join(open(ruta, encoding="utf-8").read() for ruta in archivos)


def main():
    parser = argparse.ArgumentParser(description="Verifica la consistencia de un documento funcional.")
    parser.add_argument("modulo")
    parser.add_argument("--prefijo", default=None, help="Prefijo de reglas, por defecto RN-<MÓDULO>")
    argumentos = parser.parse_args()
    carpeta = os.path.join(RAIZ, "modulos", argumentos.modulo, "documento")
    prefijo = argumentos.prefijo or f"RN-{argumentos.modulo.upper()}"
    patron_regla = re.compile(re.escape(prefijo) + r"(?:-[A-Z]{2,4})?-\d+")

    cap3 = sorted(glob.glob(os.path.join(carpeta, "03*.md")))
    cap5 = sorted(glob.glob(os.path.join(carpeta, "05*.md")))
    cap7 = sorted(glob.glob(os.path.join(carpeta, "07*.md")))
    criterios = [ruta for ruta in cap5 if "criterios" in os.path.basename(ruta)]
    casos = [ruta for ruta in cap5 if ruta not in criterios]
    if not (cap3 and casos and criterios and cap7):
        sys.exit("Faltan partes de los capítulos 3, 5 (casos y criterios) o 7.")

    definidas = set()
    for linea in leer(cap3).splitlines():
        coincidencia = re.match(r"\| (" + patron_regla.pattern + r") \|", linea)
        if coincidencia:
            definidas.add(coincidencia.group(1))

    escenarios = [linea for linea in leer(criterios).splitlines() if linea.startswith("| CA-")]
    cubiertas = set()
    for linea in escenarios:
        celdas = linea.split("|")
        if len(celdas) > 2:
            cubiertas |= set(patron_regla.findall(celdas[2]))

    matriz = set(re.findall(r"^\| (" + patron_regla.pattern + r") \|", leer(cap7), re.M))
    citadas_cu = set(patron_regla.findall(leer(casos)))
    citadas_todas = cubiertas | matriz | citadas_cu

    problemas = []
    for titulo, conjunto in (
        ("Reglas sin escenario", definidas - cubiertas),
        ("Reglas fuera de la matriz del capítulo 7", definidas - matriz),
        ("Reglas sin caso de uso", definidas - citadas_cu),
        ("Reglas citadas que no existen en el capítulo 3", citadas_todas - definidas),
    ):
        if conjunto:
            problemas.append(f"{titulo}: {', '.join(sorted(conjunto))}")

    for ruta in sorted(glob.glob(os.path.join(carpeta, "[0-9][0-9]*.md"))):
        texto = open(ruta, encoding="utf-8").read()
        for marca in MARCAS:
            for coincidencia in re.finditer(marca, texto):
                linea = texto.count("\n", 0, coincidencia.start()) + 1
                problemas.append(f"Marca de trabajo '{coincidencia.group(0)}' en {os.path.basename(ruta)}:{linea}")

    casos_de_uso = set(re.findall(r"#### (CU(?:-[A-Z]+)+-\d+)", leer(casos)))
    print(f"Reglas definidas: {len(definidas)} · Escenarios: {len(escenarios)} · Casos de uso: {len(casos_de_uso)}")
    if problemas:
        print("\n".join(problemas))
        sys.exit(1)
    print("Sin problemas de consistencia.")


if __name__ == "__main__":
    main()

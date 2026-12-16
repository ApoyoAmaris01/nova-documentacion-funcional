# Instalación de las herramientas

Las herramientas se instalan en el perfil del usuario. No requieren permisos de administrador.

## Python

```bash
python3 -m pip install --user -r herramientas/requirements.txt
```

Incluye `pypdf` (leer PDF de referencia), `python-docx` (formato del Word) y `pypandoc_binary` (convertir Markdown a Word, con pandoc incluido).

## Diagramas Mermaid

```bash
npm install --prefix ~/.local/mermaid @mermaid-js/mermaid-cli
cd ~/.local/mermaid && npx puppeteer browsers install chrome-headless-shell
```

Crear `~/.local/mermaid/puppeteer-config.json` con la ruta del navegador descargado:

```json
{
  "executablePath": "<ruta que muestra el comando anterior>",
  "args": ["--no-sandbox", "--disable-setuid-sandbox"]
}
```

## Diagramas externos

El generador incorpora las imágenes PNG enlazadas desde `documento/diagramas/`, pero no exporta las fuentes BPMN ni Draw.io. Tras modificar un `.bpmn` en un editor compatible con BPMN 2.0 o un `.drawio` en diagrams.net, exportar su PNG con el mismo nombre base y revisar las etiquetas y relaciones antes de generar el Word. Si falta un PNG enlazado, el ensamblado se detiene.

ACR usa solo figuras externas en su documento vigente, por lo que este módulo ya no requiere el renderizador de Mermaid. Para los módulos que aún usan bloques Mermaid, el generador escribe los archivos y sus imágenes en `documento/diagramas/mermaid/` si existe la subcarpeta, o en `documento/diagramas/` en caso contrario.

## Librerías y fuentes del navegador (solo si faltan)

En servidores sin entorno gráfico el navegador puede necesitar librerías y fuentes. En Amazon Linux se descargan como paquetes y se extraen en el perfil, sin instalarlas en el sistema:

```bash
mkdir -p ~/.local/chromelibs/rpms ~/.local/chromelibs/root && cd ~/.local/chromelibs/rpms
dnf download --resolve atk at-spi2-atk at-spi2-core libX11 libXcomposite libXdamage libXext \
  libXfixes libXrandr mesa-libgbm libxcb libxkbcommon alsa-lib dejavu-sans-fonts \
  dejavu-sans-mono-fonts fontconfig freetype
for f in *.rpm; do rpm2cpio "$f" | (cd ../root && cpio -idmu --quiet); done
chmod -R u+rwX ../root
```

Y crear `~/.local/chromelibs/fonts.conf` que apunte a `~/.local/chromelibs/root/usr/share/fonts`. El generador detecta esta carpeta y la usa si existe.

Sin las fuentes, los diagramas de entidad-relación y de clases fallan con "svg element not in render tree".

## Rutas configurables

| Variable | Valor por defecto |
|---|---|
| `NOVA_MMDC` | `~/.local/mermaid/node_modules/.bin/mmdc` |
| `NOVA_PUPPETEER` | `~/.local/mermaid/puppeteer-config.json` |
| `NOVA_CHROMELIBS` | `~/.local/chromelibs` |

## PDF

El PDF se exporta desde Word. Para generarlo aquí se requiere LibreOffice, que no se incluye.

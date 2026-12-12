from pathlib import Path
from urllib.parse import quote
from zipfile import ZipFile, ZIP_DEFLATED
import json
import re
import sys
import xml.etree.ElementTree as ET

from faces import face
from reactions import reaction

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "lib"
TABLER = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT / "node_modules/@tabler/icons"


def read(path):
    return path.read_text(encoding="utf-8-sig").strip()


def icon_source(name, source):
    local = LIB / "icons" / f"{name}.svg"
    if local.exists():
        return read(local)
    for style in ["filled", "outline"]:
        path = TABLER / "icons" / style / f"{source}.svg"
        if path.exists():
            svg = re.sub(r'\s+class="[^"]+"', "", read(path))
            return re.sub(r"\s+", " ", svg)
    raise ValueError(f"SVG manquant pour {name}")


def image_url(svg):
    svg = re.sub(r">\s+<", "><", svg)
    ET.fromstring(svg)
    encoded = quote(svg, safe=" /:=-.,()")
    return f'url("data:image/svg+xml,{encoded}")'


def catalog(kind):
    folder = {"icon": "icons", "emoji": "emojis"}[kind]
    names = set()
    for line in read(LIB / folder / "catalog.txt").splitlines():
        if line.startswith("["):
            group = line[1:-1]
            continue
        key, label = line.split(" ", 1)
        label, _, aliases = label.partition(" | ")
        name, _, source = key.partition("=")
        if name in names or not re.fullmatch("[a-z0-9-]+",name):
            raise ValueError(key)
        names.add(name)
        details = ""
        if kind == "emoji":
            draw = face if group == "Expressions" else reaction
            svg, overlay, glass = draw(name)
            details = f" --lf-features: {image_url(overlay)}; --lf-pane: {image_url(glass)};"
        else:
            svg = icon_source(name, source or name)
        selector = f".lf-{kind}.lf-{name}"
        if kind == "icon":
            selector += "::before"
        rule = f'{selector} {{ --lf-symbol: ""; --lf-mask: {image_url(svg)};{details} }}'
        yield [kind, group, name, label, aliases], rule


def build():
    if json.loads(read(TABLER / "package.json"))["version"] != "3.34.1":
        raise ValueError("Installer @tabler/icons@3.34.1")
    license_text = read(LIB / "icons/LICENSE-Tabler.txt")
    styles = ["/* Généré par tools/build.py */", "/*! Tabler Icons\n"+license_text+"\n*/"]
    styles.extend(read(LIB / path).replace("\n\n", "\n") for path in [
        "effects/glass.css","animations/motion.css","core/base.css"
    ])
    for size in range(2,11):
        styles.append(f":is(.lf,.lf-icon,.lf-emoji).lf-{size}x {{ font-size: {size}em; }}")
    data = []
    for kind in ["icon","emoji"]:
        for item,rule in catalog(kind):
            data.append(json.dumps(item,ensure_ascii=False))
            styles.append(rule)
    (LIB / "liquidfont.css").write_text("\n".join(styles)+"\n",encoding="utf8")
    index = "// Généré par tools/build.py\nconst liquidCatalog = [\n" + ",\n".join(data) + "\n];\n"
    index += "const tablerLicense = " + json.dumps(license_text,ensure_ascii=False) + ";\n"
    (ROOT / "demo/catalog-data.js").write_text(index,encoding="utf8")
    with ZipFile(ROOT / "downloads/LiquidFont.zip","w",ZIP_DEFLATED) as archive:
        for path in ["liquidfont.css","liquidfont.js","icons/LICENSE-Tabler.txt"]:
            archive.write(LIB / path,Path(path).name)
        archive.write(ROOT / "docs/installation.md","README.md")


if __name__ == "__main__":
    build()

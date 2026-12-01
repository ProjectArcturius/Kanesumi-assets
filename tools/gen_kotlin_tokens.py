"""tokens/*.json -> Kotlin 常量。

真源是 `tokens/`；本文件产出 `generated/kotlin/MetroTokens.kt`，sec-a 用 Gradle
`srcDir` 直编即可。改值先改 tokens/，再跑 `python3 tools/gen_kotlin_tokens.py`。
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = os.path.join(ROOT, "tokens")
OUT = os.path.join(ROOT, "generated", "kotlin", "MetroTokens.kt")

PACKAGE = "io.github.takahashirinta.kanesumi.tokens"

HEADER = """// 由 tools/gen_kotlin_tokens.py 从 tokens/*.json 生成，勿手改。
// 真源：ProjectArcturius/Kanesumi-assets。改值请改 tokens/，再跑生成器。
package %s
""" % PACKAGE


def load(name):
    with open(os.path.join(TOKENS, name), encoding="utf-8") as handle:
        return json.load(handle)


def snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def pascal(name):
    return name[:1].upper() + name[1:]


def kotlin_float(value):
    text = "%.6f" % float(value)
    text = text.rstrip("0").rstrip(".")
    return text + "f"


def argb(hex_text):
    digits = hex_text.lstrip("#")
    if len(digits) == 6:
        return 0xFF000000 | int(digits, 16)
    if len(digits) == 8:
        return int(digits, 16)
    raise ValueError("color must be #RRGGBB or #AARRGGBB: %s" % hex_text)


def render():
    color = load("color.json")
    typography = load("typography.json")
    layout = load("layout.json")
    easing = load("easing.json")
    motion = load("motion.json")

    lines = [HEADER, "object MetroTokens {"]
    lines.append("    const val VERSION = %d" % color["version"])
    lines.append("")
    lines.append("    // motion：毫秒")
    for name, value in motion["durationsMs"].items():
        lines.append("    const val DURATION_%s_MS = %d" % (snake(name).upper(), value))
    lines.append("")
    lines.append("    // easing：cubic-bezier(x1, y1, x2, y2)")
    for name, value in easing["curves"].items():
        points = ", ".join(kotlin_float(point) for point in value)
        lines.append("    val CURVE_%s = floatArrayOf(%s)" % (snake(name).upper(), points))
    lines.append("")
    lines.append("    // color：ARGB")
    for scheme in ("dark", "light"):
        for name, value in color[scheme].items():
            lines.append(
                "    const val COLOR_%s_%s = 0x%08XL"
                % (scheme.upper(), snake(name).upper(), argb(value))
            )
    lines.append("")
    lines.append("    // typography：字号 / 行高 / 字重")
    for name, value in typography["styles"].items():
        lines.append(
            "    val TYPE_%s = intArrayOf(%d, %d, %d)"
            % (
                snake(name).upper(),
                value["size"],
                value["lineHeight"],
                value["weight"],
            )
        )
    lines.append("")
    lines.append("    // layout：几何")
    lines.append("    const val CORNER_RADIUS = %s" % layout["cornerRadius"])
    for name, value in layout["spacing"].items():
        lines.append("    const val SPACING_%s = %d" % (name.upper(), value))
    for name, value in layout["iconSizes"].items():
        lines.append("    const val ICON_%s = %d" % (name, value))
    for name in (
        "listRowMinHeight",
        "sidebarRowHeight",
        "sidebarSelectionBarWidth",
        "formColumnWidth",
        "formRelatedWidth",
        "buttonPaddingTop",
        "buttonPaddingBottom",
    ):
        lines.append("    const val %s = %d" % (snake(name).upper(), layout[name]))
    lines.append("}")
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render())
    print("wrote", os.path.relpath(OUT, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

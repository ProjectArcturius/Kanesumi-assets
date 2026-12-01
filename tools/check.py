"""规格校验 —— 本仓唯一的「能不能进库」判据。

校验四类：
1. 名单与文件双向相等（漏一件、多一件都红）；
2. 每枚 SVG 符合 §规格（32×32 母版、无宽高、单色、描边宽 2、无渐变/滤镜/蒙版/透明度/文字）；
3. 生成物与真源同步（改了 SVG 忘跑 gen_kotlin 就红）；
4. 图形对得齐（每枚至少有落笔、坐标落在安全边距内）—— 只做能机械化判定的部分，
   形状好不好看由 `tools/sheet.py` 的人眼判。
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_kotlin  # noqa: E402  —— 复用同一个解析器，避免两处解析口径不一

ROOT = gen_kotlin.ROOT
GLYPH_DIR = gen_kotlin.GLYPH_DIR

FORBIDDEN = [
    "linearGradient",
    "radialGradient",
    "<filter",
    "filter=",
    "<mask",
    "mask=",
    "clipPath",
    "clip-path",
    "opacity",
    "<text",
    "<image",
    "<use",
    "<style",
    "transform=",
]
SAFE_MIN = 2.0
SAFE_MAX = 30.0
NUMBER_RE = re.compile(r"-?\d+(?:\.\d+)?")

errors = []
checks = 0


def fail(message):
    errors.append(message)


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        fail(message)
    return condition


def parse_viewbox(source):
    match = re.search(r'viewBox\s*=\s*"([^"]*)"', source)
    return match.group(1).strip() if match else None


def svg_tag(source):
    match = re.search(r"<svg\b([^>]*)>", source, re.S)
    return match.group(1) if match else ""


def check_file(name):
    path = os.path.join(GLYPH_DIR, name + ".svg")
    if not check(os.path.exists(path), "%s：文件不存在" % name):
        return
    with open(path, encoding="utf-8") as handle:
        source = handle.read()

    if not check(parse_viewbox(source) == "0 0 32 32", "%s：viewBox 必须是 0 0 32 32（实为 %s）" % (name, parse_viewbox(source))):
        return

    tag = svg_tag(source)
    check(not re.search(r"\bwidth\s*=", tag), "%s：<svg> 上不许写 width" % name)
    check(not re.search(r"\bheight\s*=", tag), "%s：<svg> 上不许写 height" % name)

    for token in FORBIDDEN:
        check(token not in source, "%s：出现禁用构造 %s" % (name, token))

    paths = gen_kotlin.parse_svg(name)
    check(len(paths) >= 1, "%s：至少一条 <path>" % name)

    for index, path in enumerate(paths):
        where = "%s[%d]" % (name, index)
        check(path["d"].startswith(("M", "m")), "%s：d 必须以 M/m 起手（实为 %r）" % (where, path["d"][:12]))
        if path["filled"]:
            check(path["stroke_width"] is None, "%s：填充路径不许同时描边" % where)
        else:
            check(path["stroke_width"] is not None, "%s：描边路径缺 stroke-width" % where)
            if path["stroke_width"] is not None:
                check(abs(path["stroke_width"] - 2.0) < 1e-6, "%s：描边宽必须 2（实为 %s）" % (where, path["stroke_width"]))

    # 安全边距：只查 M/L 之后的绝对坐标（相对坐标 a/c/l 的参量不是位置，跳过）。
    for command in re.finditer(r"\b([ML])\s*((?:-?\d+(?:\.\d+)?[\s,]*)+)", source):
        for number in NUMBER_RE.findall(command.group(2)):
            value = float(number)
            if not (SAFE_MIN <= value <= SAFE_MAX):
                fail("%s：坐标 %s 越出安全边距 [%g, %g]" % (name, number, SAFE_MIN, SAFE_MAX))
                return


def main():
    names = gen_kotlin.manifest_names()
    check(len(names) > 0, "GLYPHS.txt 是空的")
    check(len(set(names)) == len(names), "GLYPHS.txt 有重复项")

    on_disk = sorted(
        os.path.splitext(entry)[0] for entry in os.listdir(GLYPH_DIR) if entry.endswith(".svg")
    )
    check(
        sorted(names) == on_disk,
        "名单与文件不一致：只在名单 %s；只在盘上 %s"
        % (sorted(set(names) - set(on_disk)), sorted(set(on_disk) - set(names))),
    )

    for name in names:
        check_file(name)

    # 生成物同步：重新渲染到内存再比对，不落盘。
    if os.path.exists(gen_kotlin.OUT):
        with open(gen_kotlin.OUT, encoding="utf-8") as handle:
            current = handle.read()
        check(
            current == gen_kotlin.render(),
            "kotlin/MetroGlyphs.kt 与真源不同步 —— 跑 `python3 tools/gen_kotlin.py`",
        )
    else:
        fail("kotlin/MetroGlyphs.kt 不存在 —— 跑 `python3 tools/gen_kotlin.py`")

    if errors:
        print("check 失败（%d 项检查，%d 处问题）：" % (checks, len(errors)))
        for message in errors:
            # 前缀用 ASCII：控制台默认 GBK 时打不出 ✗ 会掩盖真正的失败原因。
            print("  [x] " + message)
        return 1
    print("check 全绿：%d 枚图形，%d 项检查。" % (len(names), checks))
    return 0


def main_all():
    """一条命令跑全部判据：图形规格 + 设计 token。"""
    glyph_rc = main()
    import check_tokens

    token_rc = check_tokens.main()
    return 1 if (glyph_rc or token_rc) else 0


if __name__ == "__main__":
    sys.exit(main_all())

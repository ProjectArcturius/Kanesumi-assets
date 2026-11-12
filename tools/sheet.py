"""拼版预览 —— 无依赖，出一张 HTML，人眼判形状用。

为什么不直接出 PNG：本仓不装图形库（引一个 SVG 光栅库只为看图不值当），
而 `<img src="*.svg">` 由浏览器光栅，缩放与 1×/2× 的表现跟真实渲染器足够接近。
真值判据仍在 Rust/Kotlin 两侧的渲染测试，这里只解决「画歪了没人看见」。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_kotlin  # noqa: E402

ROOT = gen_kotlin.ROOT
OUT = os.path.join(ROOT, "out", "sheet.html")
SIZES = [12, 16, 24, 32, 48]


def cell(name):
    sizes = "".join(
        '<img src="../glyphs/%s.svg" width="%d" height="%d" alt="%s">' % (name, size, size, name)
        for size in SIZES
    )
    return (
        '<tr><td class="name">%s</td>'
        '<td class="light">%s</td>'
        '<td class="dark">%s</td></tr>' % (name, sizes, sizes)
    )


def main():
    names = gen_kotlin.manifest_names()
    rows = "\n".join(cell(name) for name in names)
    heads = "".join("<th>%d</th>" % size for size in SIZES)
    html = """<!doctype html>
<meta charset="utf-8">
<title>Kanesumi 控件底纹图形 —— 拼版</title>
<style>
  body {{ font: 13px/1.5 system-ui, sans-serif; margin: 24px; background: #f5f5f5; }}
  h1 {{ font-size: 18px; }}
  table {{ border-collapse: collapse; }}
  th, td {{ padding: 6px 10px; border-bottom: 1px solid #ddd; vertical-align: middle; }}
  td.name {{ font-family: ui-monospace, monospace; white-space: nowrap; }}
  td.light {{ background: #fff; }}
  td.dark {{ background: #1e1e1e; }}
  td.dark img {{ filter: invert(1); }}
  img {{ margin-right: 8px; vertical-align: middle; }}
</style>
<h1>Kanesumi 控件底纹图形（{count} 枚）</h1>
<p>同一枚在 12 / 16 / 24 / 32 / 48 pt 下的样子，深浅两底色各一行。
  判据：不糊、不歪、不越格；描边在 16 pt 下应恰为 1 px。</p>
<table>
<tr><th>名字</th>{heads}</tr>
{rows}
</table>
""".format(count=len(names), heads=heads, rows=rows)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(html)
    print("拼版：%s（%d 枚）" % (os.path.relpath(OUT, ROOT), len(names)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

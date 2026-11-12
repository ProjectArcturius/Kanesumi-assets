"""SVG → Compose ImageVector 生成器。

真源是 `glyphs/*.svg`；本文件是唯一的转换实现，产出 `kotlin/.../MetroGlyphs.kt`。
不引第三方依赖：SVG 只允许 `<path>`，属性集固定，正则解析足够且比引 XML 库更容易校验。
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLYPH_DIR = os.path.join(ROOT, "glyphs")
MANIFEST = os.path.join(ROOT, "GLYPHS.txt")
OUT = os.path.join(
    ROOT, "kotlin", "io", "github", "takahashirinta", "kanesumi", "core", "glyphs", "MetroGlyphs.kt"
)

PATH_RE = re.compile(r"<path\b([^>]*?)/?>", re.S)
ATTR_RE = re.compile(r'([\w:-]+)\s*=\s*"([^"]*)"')

# 每枚一句话：为什么控件需要它（进 Kotlin 文档注释；也是「这枚该不该存在」的判据）。
DESC = {
    "chevron-down": "下向三角，用于 ComboBox / DropdownMenu / Selector 的展开指示。",
    "chevron-up": "上向三角，用于 Expander 展开态与 PipsPager 翻页。",
    "chevron-left": "左向三角，用于分页上一页、日历上月与标题栏返回。",
    "chevron-right": "右向三角，用于导航子项、面包屑与树节点的展开指示。",
    "check": "勾选标记，用于菜单勾选列、复选框与 InfoBar 成功态。",
    "minus": "减去标记，用于复选框的不确定态。",
    "close": "关闭叉，用于 InfoBar 关闭、输入框清空、通知卡关闭与页签关闭。",
    "hamburger": "三条线，用于 NavigationView 的面板开合键。",
    "more-horizontal": "横向三点，用于 CommandBar / MenuFlyout 的溢出。",
    "more-vertical": "纵向三点，用于列表行尾随与紧凑态命令。",
    "search": "放大镜，用于 AutoSuggestBox 的查询键与搜索变体输入框。",
    "add": "加号，用于 CommandBar 与页签的新增。",
    "star": "星形，用于 RatingControl（空星用 alpha、半星用裁剪复用同一枚）。",
    "info": "信息圆，用于 InfoBar 的提示态与 OSD 文本档。",
    "warning": "警告三角，用于 InfoBar 的警告态。",
    "error": "圆形叉，用于 InfoBar 的错误态（与裸叉 close 区分语义）。",
}

HEADER = '''// 由 tools/gen_kotlin.py 从 glyphs/*.svg 生成，勿手改。
// 真源：ProjectArcturius/Kanesumi-assets。改图形请改 SVG，再跑 `python3 tools/gen_kotlin.py`。
package io.github.takahashirinta.kanesumi.core.glyphs

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.addPathNodes
import androidx.compose.ui.unit.dp

/**
 * Kanesumi 控件底纹图形（{count} 枚）。
 *
 * 全部 32×32 母版、单色。调用方经 `MetroIcon` 的 tint 染色，故这里一律黑色；
 * 形状是唯一真源，颜色不承载语义。
 *
 * 每枚 `by lazy`：首次取用时才建 vector，未用到的图不占内存。
 */
object MetroGlyphs {{
    private const val VIEWPORT = 32f

    private fun icon(name: String, block: ImageVector.Builder.() -> Unit): ImageVector =
        ImageVector.Builder(
            name = name,
            defaultWidth = VIEWPORT.dp,
            defaultHeight = VIEWPORT.dp,
            viewportWidth = VIEWPORT,
            viewportHeight = VIEWPORT,
        ).apply(block).build()

'''


def manifest_names():
    names = []
    with open(MANIFEST, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if line and not line.startswith("#"):
                names.append(line)
    return names


def pascal(name):
    return "".join(part.capitalize() for part in name.split("-"))


def parse_svg(name):
    with open(os.path.join(GLYPH_DIR, name + ".svg"), encoding="utf-8") as handle:
        source = handle.read()
    paths = []
    for match in PATH_RE.finditer(source):
        attrs = dict(ATTR_RE.findall(match.group(1)))
        stroke_width = attrs.get("stroke-width")
        paths.append(
            {
                "d": attrs.get("d", "").strip(),
                "filled": attrs.get("fill", "") not in ("", "none"),
                "stroke_width": float(stroke_width) if stroke_width else None,
                "linejoin": attrs.get("stroke-linejoin"),
            }
        )
    return paths


def render_icon(name, paths):
    out = []
    out.append("    /** %s —— %s */\n" % (name, DESC.get(name, "")))
    out.append("    val %s: ImageVector by lazy {\n" % pascal(name))
    out.append('        icon("%s") {\n' % name)
    for index, path in enumerate(paths):
        out.append("            addPath(\n")
        # `name` 兼两个作用：路径可追溯，且把已弃用的旧重载排除掉（旧重载没有 name 参数）。
        out.append('                name = "%s-%d",\n' % (name, index))
        out.append('                pathData = addPathNodes("%s"),\n' % path["d"])
        if path["filled"]:
            out.append("                fill = SolidColor(Color.Black),\n")
        else:
            out.append("                stroke = SolidColor(Color.Black),\n")
            width = path["stroke_width"] or 2.0
            out.append("                strokeLineWidth = %sf,\n" % _fnum(width))
            if (path["linejoin"] or "").lower() == "round":
                out.append("                strokeLineJoin = StrokeJoin.Round,\n")
        out.append("            )\n")
    out.append("        }\n")
    out.append("    }\n\n")
    return "".join(out)


def _fnum(value):
    if float(value).is_integer():
        return str(int(value))
    return repr(float(value))


def render():
    names = manifest_names()
    body = [HEADER.format(count=len(names))]
    for name in names:
        body.append(render_icon(name, parse_svg(name)))
    body.append("}\n")
    return "".join(body)


def write(path=None):
    target = path or OUT
    text = render()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return len(manifest_names())


def main():
    count = write()
    print("生成 %s（%d 枚）" % (os.path.relpath(OUT, ROOT), count))
    return 0


if __name__ == "__main__":
    sys.exit(main())

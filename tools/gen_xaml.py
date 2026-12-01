"""tokens/*.json -> XAML / C# 资源。

真源是 `tokens/`；本文件产出 `generated/xaml/` 下的资源字典与动效常量，
供 sec-w（UWP + WinUI2 Version1）直接用。改值先改 tokens/，再跑生成器。
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = os.path.join(ROOT, "tokens")
OUT_DIR = os.path.join(ROOT, "generated", "xaml")

WEIGHT_NAME = {100: "Thin", 200: "ExtraLight", 300: "Light", 400: "Normal",
               500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}


def load(name):
    with open(os.path.join(TOKENS, name), encoding="utf-8") as handle:
        return json.load(handle)


def pascal(name):
    return name[:1].upper() + name[1:]


def snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def xaml_color(hex_text):
    digits = hex_text.lstrip("#")
    if len(digits) == 6:
        return "#FF" + digits.upper()
    if len(digits) == 8:
        return "#" + digits.upper()
    raise ValueError("color must be #RRGGBB or #AARRGGBB: %s" % hex_text)


def render_colors():
    color = load("color.json")
    lines = [
        '<!-- 由 tools/gen_xaml.py 从 tokens/color.json 生成，勿手改。 -->',
        '<ResourceDictionary',
        '    xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"',
        '    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">',
        '    <ResourceDictionary.ThemeDictionaries>',
    ]
    for scheme in ("Dark", "Light"):
        lines.append('        <ResourceDictionary x:Key="%s">' % scheme)
        for name, value in color[scheme.lower()].items():
            key = "K%sColor" % pascal(name)
            lines.append('            <Color x:Key="%s">%s</Color>' % (key, xaml_color(value)))
        for name in color[scheme.lower()]:
            key = "K%sColor" % pascal(name)
            brush = "K%sBrush" % pascal(name)
            lines.append(
                '            <SolidColorBrush x:Key="%s" Color="{StaticResource %s}" />'
                % (brush, key)
            )
        lines.append('        </ResourceDictionary>')
    lines += [
        '    </ResourceDictionary.ThemeDictionaries>',
        '    <!-- 强调色是运行时值：sec-w 由 KanesumiAccent 读系统强调色写回此画刷。 -->',
        '    <SolidColorBrush x:Key="KPrimaryBrush" Color="%s" />' % xaml_color(color["defaultAccent"]),
        '    <SolidColorBrush x:Key="KOnPrimaryBrush" Color="#FFFFFFFF" />',
        '</ResourceDictionary>',
    ]
    return "\n".join(lines) + "\n"


def render_typography():
    typography = load("typography.json")
    lines = [
        '<!-- 由 tools/gen_xaml.py 从 tokens/typography.json 生成，勿手改。 -->',
        '<ResourceDictionary',
        '    xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"',
        '    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">',
    ]
    for name, value in typography["styles"].items():
        key = "K%sTextStyle" % pascal(name)
        weight = WEIGHT_NAME.get(value["weight"])
        if weight is None:
            raise ValueError("unsupported weight: %s" % value["weight"])
        lines += [
            '    <Style x:Key="%s" TargetType="TextBlock">' % key,
            '        <Setter Property="FontSize" Value="%d" />' % value["size"],
            '        <Setter Property="LineHeight" Value="%d" />' % value["lineHeight"],
            '        <Setter Property="LineStackingStrategy" Value="BlockLineHeight" />',
            '        <Setter Property="FontWeight" Value="%s" />' % weight,
            '    </Style>',
        ]
    lines.append('</ResourceDictionary>')
    return "\n".join(lines) + "\n"


def render_motion_cs():
    motion = load("motion.json")
    lines = [
        "// 由 tools/gen_xaml.py 从 tokens/motion.json 生成，勿手改。",
        "namespace Kanesumi.Xaml.Motion",
        "{",
        "    /// <summary>Kanesumi 动画时长（毫秒）。</summary>",
        "    public static class KanesumiMotionTokens",
        "    {",
    ]
    for name, value in motion["durationsMs"].items():
        lines.append("        public const int %sMs = %d;" % (pascal(name), value))
    lines += ["    }", "}", ""]
    return "\n".join(lines)


def render_easing_cs():
    easing = load("easing.json")
    lines = [
        "// 由 tools/gen_xaml.py 从 tokens/easing.json 生成，勿手改。",
        "namespace Kanesumi.Xaml.Motion",
        "{",
        "    /// <summary>Kanesumi cubic-bezier 曲线（x1, y1, x2, y2）。</summary>",
        "    public static class KanesumiEasingTokens",
        "    {",
    ]
    for name, value in easing["curves"].items():
        points = ", ".join("%sf" % repr(float(point)) for point in value)
        lines.append("        public static readonly float[] %s = { %s };" % (pascal(name), points))
    lines += ["    }", "}", ""]
    return "\n".join(lines)


def render_all():
    return {
        "Colors.xaml": render_colors(),
        "Typography.xaml": render_typography(),
        "KanesumiMotionTokens.cs": render_motion_cs(),
        "KanesumiEasingTokens.cs": render_easing_cs(),
    }


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, text in render_all().items():
        with open(os.path.join(OUT_DIR, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print("wrote", os.path.relpath(os.path.join(OUT_DIR, name), ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

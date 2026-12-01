"""设计 token 校验。

五类判据：
1. tokens/VERSION 与各文件 version 一致；
2. 颜色 / 排版 / 几何 / 缓动 / 时长 的必填项与取值域；
3. overlays 可解析；
4. 生成物与真源同步（漏跑生成器就红）；
5. 生成物覆盖 Rust / Kotlin / XAML 三出口。

只做能机械化判定的部分；「这个值好不好看」归设计正典，不进这里。
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gen_kotlin_tokens  # noqa: E402
import gen_rust  # noqa: E402
import gen_xaml  # noqa: E402

ROOT = gen_rust.ROOT
TOKENS = gen_rust.TOKENS

WEIGHTS = {100, 200, 300, 400, 500, 600, 700, 800, 900}
COLOR_KEYS = {
    "background",
    "surface",
    "surfaceVariant",
    "divider",
    "onBackground",
    "onSurface",
    "onSurfaceVariant",
    "controlFill",
    "controlStroke",
    "controlStrokeStrong",
    "pressTint",
}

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


def load(name):
    with open(os.path.join(TOKENS, name), encoding="utf-8") as handle:
        return json.load(handle)


def is_hex(text):
    if not isinstance(text, str) or not text.startswith("#"):
        return False
    digits = text[1:]
    return len(digits) in (6, 8) and all(c in "0123456789abcdefABCDEF" for c in digits)


def check_version(files):
    expected = int(open(os.path.join(TOKENS, "VERSION"), encoding="utf-8").read().strip())
    for name, data in files.items():
        check(
            data.get("version") == expected,
            "%s: version %r != VERSION %d" % (name, data.get("version"), expected),
        )
    return expected


def check_color(data):
    check(is_hex(data.get("defaultAccent", "")), "color: defaultAccent 非法")
    for scheme in ("dark", "light"):
        block = data.get(scheme)
        if not check(isinstance(block, dict), "color: 缺 %s" % scheme):
            continue
        for key in COLOR_KEYS:
            check(key in block, "color.%s: 缺 %s" % (scheme, key))
        for key, value in block.items():
            check(is_hex(value), "color.%s.%s: 颜色格式非法 %r" % (scheme, key, value))


def check_typography(data):
    styles = data.get("styles")
    if not check(isinstance(styles, dict) and styles, "typography: 缺 styles"):
        return
    for name, style in styles.items():
        check(isinstance(style.get("size"), (int, float)) and style["size"] > 0,
              "typography.%s: size 非法" % name)
        check(isinstance(style.get("lineHeight"), (int, float)) and style["lineHeight"] > 0,
              "typography.%s: lineHeight 非法" % name)
        check(style.get("weight") in WEIGHTS, "typography.%s: weight 非法" % name)


def check_layout(data):
    check(isinstance(data.get("cornerRadius"), (int, float)), "layout: cornerRadius 非法")
    spacing = data.get("spacing", {})
    for key in ("s4", "s8", "s12", "s16", "s24", "s32"):
        check(key in spacing, "layout.spacing: 缺 %s" % key)
    for key in ("listRowMinHeight", "sidebarRowHeight", "sidebarSelectionBarWidth",
                "formColumnWidth", "formRelatedWidth", "buttonPaddingTop", "buttonPaddingBottom"):
        check(isinstance(data.get(key), (int, float)), "layout: 缺 %s" % key)


def check_easing(data):
    curves = data.get("curves")
    if not check(isinstance(curves, dict) and curves, "easing: 缺 curves"):
        return
    for name, value in curves.items():
        check(isinstance(value, list) and len(value) == 4,
              "easing.%s: 必须是 4 个数" % name)
        if isinstance(value, list):
            check(all(isinstance(v, (int, float)) for v in value),
                  "easing.%s: 含非数字" % name)


def check_motion(data):
    durations = data.get("durationsMs")
    if not check(isinstance(durations, dict) and durations, "motion: 缺 durationsMs"):
        return
    for name, value in durations.items():
        check(isinstance(value, int) and value > 0, "motion.%s: 时长必须是正整数" % name)


def check_overlays():
    for name in ("android.json", "windows.json"):
        path = os.path.join(TOKENS, "overlays", name)
        if not check(os.path.exists(path), "overlays/%s: 不存在" % name):
            continue
        try:
            load(os.path.join("overlays", name))
        except Exception as exc:  # noqa: BLE001
            fail("overlays/%s: 解析失败 %s" % (name, exc))


def check_generated(module, path, label):
    if not check(os.path.exists(path), "%s: 生成物不存在，先跑生成器" % label):
        return
    with open(path, encoding="utf-8") as handle:
        current = handle.read()
    check(current == module.render(), "%s: 生成物与真源不同步，重跑生成器" % label)


def main():
    files = {
        "color.json": load("color.json"),
        "typography.json": load("typography.json"),
        "layout.json": load("layout.json"),
        "easing.json": load("easing.json"),
        "motion.json": load("motion.json"),
    }
    check_version(files)
    check_color(files["color.json"])
    check_typography(files["typography.json"])
    check_layout(files["layout.json"])
    check_easing(files["easing.json"])
    check_motion(files["motion.json"])
    check_overlays()

    check_generated(gen_rust, gen_rust.OUT, "generated/rust/tokens_generated.rs")
    check_generated(gen_kotlin_tokens, gen_kotlin_tokens.OUT, "generated/kotlin/MetroTokens.kt")
    for name, text in gen_xaml.render_all().items():
        path = os.path.join(gen_xaml.OUT_DIR, name)
        if not check(os.path.exists(path), "generated/xaml/%s: 生成物不存在" % name):
            continue
        with open(path, encoding="utf-8") as handle:
            current = handle.read()
        check(current == text, "generated/xaml/%s: 生成物与真源不同步" % name)

    if errors:
        print("token check FAILED (%d checks, %d problems)" % (checks, len(errors)))
        for message in errors:
            print("  [x] " + message)
        return 1
    print("token check OK (%d checks)" % checks)
    return 0


if __name__ == "__main__":
    sys.exit(main())

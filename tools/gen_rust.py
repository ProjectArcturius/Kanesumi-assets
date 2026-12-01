"""tokens/*.json -> Rust 参考常量。

真源是 `tokens/motion.json` 与 `tokens/easing.json`；本文件是唯一转换实现，
产出 `generated/rust/tokens_generated.rs`，供各扇区做「常量 == 真源」对拍。
不引第三方依赖：JSON 用标准库解析，输出是纯常量。
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = os.path.join(ROOT, "tokens")
OUT = os.path.join(ROOT, "generated", "rust", "tokens_generated.rs")

HEADER = """// 由 tools/gen_rust.py 从 tokens/*.json 生成，勿手改。
// 真源：ProjectArcturius/Kanesumi-assets。改值请改 tokens/，再跑 `python3 tools/gen_rust.py`。
"""


def load(name):
    with open(os.path.join(TOKENS, name), encoding="utf-8") as handle:
        return json.load(handle)


def snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def fmt_float(value):
    text = repr(float(value))
    return text if "." in text else text + ".0"


def render():
    motion = load("motion.json")["durationsMs"]
    easing = load("easing.json")["curves"]

    lines = [HEADER.rstrip(), ""]
    for name, value in motion.items():
        lines.append("pub const DURATION_%s_MS: u32 = %d;" % (snake(name).upper(), value))
    lines.append("")
    for name, value in easing.items():
        points = ", ".join(fmt_float(point) for point in value)
        lines.append("pub const CURVE_%s: [f32; 4] = [%s];" % (snake(name).upper(), points))
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render())
    print("wrote", os.path.relpath(OUT, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

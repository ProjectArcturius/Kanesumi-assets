# 设计 token（真源与消费契约）

> 真源在本仓 `tokens/`。本文只写字段、生成物与各扇区怎么用；取值的出处写在每个 JSON 的
> `$source` 与逐项注释里。改值只改 JSON，再跑生成器，禁止手改生成物。

## §Ⅰ 文件与轴

| 文件 | 内容 | 单位 |
|---|---|---|
| `tokens/color.json` | 语义色（dark / light）+ 默认强调色 | `#RRGGBB` 或 `#AARRGGBB` |
| `tokens/typography.json` | 语义与尺度两套字号 | 有效像素（epx / dp / sp 1:1） |
| `tokens/layout.json` | 间距网格、图标尺寸、行高、表单宽度 | 有效像素 |
| `tokens/easing.json` | cubic-bezier 曲线 | 控制点 `(x1, y1, x2, y2)` |
| `tokens/motion.json` | 动画时长 | 毫秒 |
| `tokens/overlays/{android,windows}.json` | 平台稀疏覆盖 | 同上 |
| `tokens/VERSION` | 资源版本 | 整数 |

**覆盖规则**：公共表是默认值；`overlays/<平台>.json` 只写与公共表不同、或公共表没有的平台专属键。
应用自己的调色板（例如 Ncrust 的品牌色）属于应用主题，不得写进公共表。

## §Ⅱ 真源方向

数值以 **Ether 主仓 Rust 的一手源**为准：

- 颜色 / 排版 / 几何：`kanesumi-core/src/{colors,typography,sizes,tokens}.rs`
- 缓动 / 时长：`kanesumi-anim/src/{easings,presets}.rs`

`Ncrust/spec/design/tokens.json` 是历史消费方副本，已退役为指针；发现分叉时改本仓，
不反向改主仓。UWP / WinUI 的一手源引用留在 Rust 常量注释里，本仓 JSON 的 `$source` 只记落点。

## §Ⅲ 生成物

| 生成器 | 产出 | 消费方 |
|---|---|---|
| `gen_rust.py` | `generated/rust/tokens_generated.rs` | 主仓 `kanesumi-anim/tests/tokens_match_assets.rs` 做「常量 == 真源」对拍 |
| `gen_kotlin_tokens.py` | `generated/kotlin/MetroTokens.kt` | sec-a Gradle `srcDir` |
| `gen_xaml.py` | `generated/xaml/Colors.xaml`、`Typography.xaml`、`KanesumiMotionTokens.cs`、`KanesumiEasingTokens.cs` | sec-w（UWP + WinUI2 Version1） |

生成物一律不带手写值。`tools/check.py` 会重新渲染到内存比对，产出过期即红。

## §Ⅳ 各扇区门

- Rust：`cargo test -p kanesumi-anim --test tokens_match_assets`（submodule 未初始化时编译失败，属有意）。
- Kotlin：把 `generated/kotlin/` 加入 `srcDir`，并用 `MetroTokens` 常量替换控件里的手写值。
- XAML：资源字典直接 `MergedDictionaries` 引入 `generated/xaml/`；`ResourceAudit.ps1` 零未定义键。

## §Ⅴ 版本

`tokens/VERSION` 随契约变更递增。应用启动时记录编译期所需版本，与运行时资源版本对位；
不满足时给明确报错，不静默降级。当前为 `1`。

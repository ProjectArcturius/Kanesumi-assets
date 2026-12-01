# Kanesumi-assets —— Kanesumi 元件层的共用资产与设计 token 真源

本仓装**扇区无关的 L0 资产**：控件底纹图形（`glyphs/`）与设计 token（`tokens/`）。
各扇区谁也不抄谁的，改值只改这里，再用生成器产出各语言可编译的常量。

| 扇区 | 仓 | 消费方式 |
|---|---|---|
| Ether 扇区（Rust / Linux） | `ProjectArcturius/Kanesumi` | submodule 挂到 `assets/kanesumi-assets`；glyph 用 `include_str!` 直读 SVG，token 用生成物做对拍测试 |
| Android 扇区（Kotlin） | `GuitaristRin/Kanesumi-sec-a` | submodule 挂到 `third_party/kanesumi-assets`；Gradle `srcDir` 指 `generated/kotlin/`，**零拷贝** |
| Windows 扇区（UWP + WinUI2） | `ProjectArcturius/kanesumi-sec-w` | submodule 挂到 `assets/kanesumi-assets`；XAML/C# 取 `generated/xaml/` |

## 指针（2026-12-01）

| 宿主 | 子模块路径 | 当前钉 |
|---|---|---|
| `ProjectArcturius/Kanesumi` | `assets/kanesumi-assets` | `b05370d` |
| `ProjectArcturius/kanesumi-sec-w` | `assets/kanesumi-assets` | `b05370d` |
| `GuitaristRin/Kanesumi-sec-a` | `third_party/kanesumi-assets` | `b05370d` |

升级顺序：先推本仓 `main`，再逐宿主 `checkout` 新提交并 `git add` 子模块，所有宿主钉**同一**提交。
宿主钉的是**内容提交**；本仓 `main` 上之后的纯文档提交不必逐宿主跟进。任何时刻以
`git submodule status` 为准，三处必须一致。跨仓规矩与常见跑错见
`ProjectArcturius/Kanesumi` 的 `docs/REPO_MAP.md`。

## 边界（先读这条）

- **L0 只放控件自身构图与设计语言需要的东西**：兼容性底纹图形、颜色、排版、几何、缓动、动画时长。
- **L1 语义图标不在这里**：文件、文件夹、设备、电量、网络、位置、应用图标属于**宿主主题**——
  Ether 的在 `ProjectArcturius/ether-theme`；Android 侧由调用方提供；Windows 用 Segoe MDL2。
- 判据：**缺了它控件就不成立** → 归本仓；**换个应用就该换一张** → 宿主的事。

跨层归属与禁令的正典：Kanesumi 主仓 `docs/GLYPH_ASSETS.md` 与 Ether 仓
`docs/KANESUMI_ASSET_LAYERS.md`。token 的字段与消费方式见 `docs/TOKENS.md`。

## 目录

```
glyphs/*.svg                真源。32×32 母版，单色 #000，描边宽 2
GLYPHS.txt                  名单（顺序即拼版顺序）
tokens/                     真源。color / typography / layout / easing / motion
  overlays/                 平台稀疏覆盖（android / windows）
  VERSION                   资源版本，供各扇区启动时对位
generated/                  生成物（勿手改）
  rust/tokens_generated.rs
  kotlin/MetroTokens.kt
  xaml/Colors.xaml · Typography.xaml · KanesumiMotionTokens.cs · KanesumiEasingTokens.cs
kotlin/…/MetroGlyphs.kt     生成物：Compose ImageVector，供 sec-a 直接编译
tools/check.py              全部判据（图形 + token）
tools/check_tokens.py       token 判据
tools/gen_kotlin.py         SVG → ImageVector
tools/gen_rust.py           token → Rust 常量
tools/gen_kotlin_tokens.py  token → Kotlin 常量
tools/gen_xaml.py           token → XAML / C#
tools/sheet.py              拼版预览（无依赖，出 HTML）
```

## 命令

```bash
python3 tools/check.py               # 必须全绿；一条命令跑图形 + token 全部判据
python3 tools/gen_kotlin.py          # 改完 SVG 必须跑
python3 tools/gen_rust.py            # 改完 tokens/ 必须跑
python3 tools/gen_kotlin_tokens.py   # 同上
python3 tools/gen_xaml.py            # 同上
python3 tools/sheet.py               # 出 out/sheet.html，浏览器打开看形状
```

## 规矩

- **改图形只改 `glyphs/*.svg`，改值只改 `tokens/*.json`**；`generated/` 与 `kotlin/` 下的生成物一律不手改。
- 加一枚图：加 SVG → 加 `GLYPHS.txt` 一行 → 跑 `gen_kotlin.py` → 到 Kanesumi 加 `GlyphName`
  变体与 `include_str!`（那边的测试会双向校验，漏一边就红）。
- 改一条 token：改 JSON → 跑三个 token 生成器 → 各扇区跑自己的对拍测试。
  逐行复核 `generated/` 的 diff；这是跨扇区契约变更，不是单仓改动。
- 提交规范：Conventional Commits，正文中文、句号结尾（与 Kanesumi 同规）。

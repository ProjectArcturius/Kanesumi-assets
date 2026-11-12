# Kanesumi-assets —— Kanesumi 元件层的共用资产

本仓装**扇区无关的元件资产**。现在只有一样东西：控件底纹图形（`glyphs/`）。

两个扇区共用同一份真源，谁也不抄谁的：

| 扇区 | 仓 | 消费方式 |
|---|---|---|
| Ether 扇区（Rust） | `ProjectArcturius/Kanesumi` | submodule 挂到 `assets/kanesumi-assets`；`include_str!` 直读 SVG，resvg 光栅，**无生成物** |
| Android 扇区（Kotlin） | `GuitaristRin/Kanesumi-sec-a` | submodule 挂到 `third_party/kanesumi-assets`；Gradle `srcDir` 指 `kotlin/`，**零拷贝** |

## 边界（先读这条）

- **这里只放控件自身构图需要的东西**（chevron / 勾 / 关闭 / 汉堡 / 更多 / 搜索 / 星 / 严重度）。
- **语义图标不在这里**：文件、文件夹、设备、电量、网络、位置、应用图标属于**宿主主题**——
  Ether 的在 `ProjectArcturius/ether-theme`，Android 侧由调用方提供。
- 判据：**缺了它控件就不成立** → 归本仓；**换个应用就该换一张** → 宿主的事。

跨层归属与禁令的正典：Kanesumi `docs/GLYPH_ASSETS.md`（Ether 主仓另有
`docs/KANESUMI_ASSET_LAYERS.md` 记三层划分）。

## 目录

```
glyphs/*.svg          真源。32×32 母版，单色 #000，描边宽 2
GLYPHS.txt            名单（顺序即拼版顺序）
kotlin/…/MetroGlyphs.kt   生成物：Compose ImageVector，供 sec-a 直接编译
tools/check.py        规格校验 + 生成物是否同步
tools/gen_kotlin.py   SVG → ImageVector
tools/sheet.py        拼版预览（无依赖，出 HTML）
```

## 命令

```bash
python3 tools/check.py         # 必须全绿；CI 与人工都用这一条
python3 tools/gen_kotlin.py    # 改完 SVG 必须跑，否则 check 报生成物过期
python3 tools/sheet.py         # 出 out/sheet.html，浏览器打开看形状
```

## 规矩

- 改图形只改 `glyphs/*.svg`，**不手改** `kotlin/` 下的生成物。
- 加一枚图：加 SVG → 加 `GLYPHS.txt` 一行 → 跑 `gen_kotlin.py` → 到 Kanesumi 加 `GlyphName`
  变体与 `include_str!`（那边的测试会双向校验，漏一边就红）。
- 提交规范：Conventional Commits，正文中文、句号结尾（与 Kanesumi 同规）。

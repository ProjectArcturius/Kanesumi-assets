# 控件底纹图形规范（本仓是真源）

> **裁定 2026-11-13（用户）**：Kanesumi 的控件底纹图形归 Kanesumi 资产，独立成仓
> `ProjectArcturius/Kanesumi-assets`，两个扇区以 submodule 共用同一份真源：
> Rust 扇区 `ProjectArcturius/Kanesumi`、Android 扇区 `GuitaristRin/Kanesumi-sec-a`。
> 语义图标（文件 / 文件夹 / 设备 / 电量 / 网络 / 位置 / 应用）**不归本仓**，归宿主主题。

---

## §Ⅰ 为什么要有独立仓（不是「放 Kanesumi 里也行」）

若真源留在 Rust 主仓，sec-a 为了拿 16 个 SVG 就得把整个 Rust workspace 当 submodule 拖进
Android 工程，或者退化成抄一份副本 —— 两种都是架构错误。独立仓让「一份真源、两端零拷贝」成立，
且生成器不再寄生在任何一家的构建链里。

---

## §Ⅱ 词表（16 枚 + 4 枚预留）

判据：**控件自身的构图需要它**，缺了控件就不成立。调用方想换图（给菜单项配自定义图标）仍走
`Icon` 注入，不属本层。

| # | 名字 | 用在哪 | 为什么不能没有 |
|---|---|---|---|
| 1 | `chevron-down` | ComboBox / DropdownMenu / Selector / DropDownButton / Expander | 展开指示 |
| 2 | `chevron-up` | Expander 展开态、PipsPager | 收合指示 |
| 3 | `chevron-left` | Pager、CalendarView、TitleBar 返回、BreadcrumbBar 溢出 | 上一页 / 返回 |
| 4 | `chevron-right` | NavigationView 子项、BreadcrumbBar、TreeView、子菜单 | 层级指示 |
| 5 | `check` | DropdownMenu 勾选列、CheckBox 选中、InfoBar Success | 选中态 |
| 6 | `minus` | CheckBox 不确定态 | 半选态 |
| 7 | `close` | InfoBar 关闭、TextBox 清空、通知卡关闭、TabRow 关闭 | 撤销 / 关闭 |
| 8 | `hamburger` | NavigationView 面板开合 | 导航入口 |
| 9 | `more-horizontal` | CommandBar / MenuFlyout 溢出 | 溢出入口 |
| 10 | `more-vertical` | ListRow 尾随、紧凑命令条 | 行级命令 |
| 11 | `search` | AutoSuggestBox 查询键、搜索变体输入框 | 查询入口 |
| 12 | `add` | CommandBar、TabRow 新增 | 新建入口 |
| 13 | `star` | RatingControl（空星用 alpha、半星用裁剪复用同一枚） | 评分 |
| 14 | `info` | InfoBar 提示态、OSD 文本档 | 提示 |
| 15 | `warning` | InfoBar 警告态 | 警告 |
| 16 | `error` | InfoBar 错误态 | 错误（圆形叉，与裸叉 `close` 区分语义） |

**预留 4 枚**（合成器 SSD 走元件层时才建，现在不存在，`GLYPHS.txt` 里以注释登记）：
`window-close` / `window-minimize` / `window-maximize` / `window-restore`。

**明确不归本层的名字**：`osd.rs` 里 `volume` / `mute` / `brightness` / `play` / `pause` / `caps`
六个是设备与媒体语义，归 `ether-theme`（`audio-volume-*` / `display-brightness` / `caps-lock-*` /
`media-playback-*` 都已有）；只有 `info` 进本层。

---

## §Ⅲ SVG 规格（`tools/check.py` 逐条机械化判定）

1. `viewBox="0 0 32 32"`，**不写** `width` / `height` —— 32 母版与 `ether-theme` 的图标正典同源；
2. **单色**：填充用 `fill="#000"`；描边用 `fill="none" stroke="#000"`，且**描边宽必须是 2**
   （呈现在 16 pt 时恰为 1 px）；填充与描边不得同时出现在同一条路径上；
3. 直角几何、圆角 0；`stroke-linejoin="round"` 仅允许出现在锐角闭合形上（警示三角），
   避免 miter 尖刺穿过视图框；
4. 禁止 `linearGradient` / `radialGradient` / `filter` / `mask` / `clipPath` / `opacity` /
   `<text>` / `<image>` / `<use>` / `<style>` / `transform` —— 违者是 Kanesumi 铁律 6（纯色无渐变），
   或者会让 resvg 与 Compose 两端出图不一致；
5. 只允许 `<path>`（生成器只认这一种，也便于校验）；
6. 坐标落 [2, 30] 安全边距内（16 pt 下不被裁）；只查 `M` / `L` 的绝对坐标，`a`/`c` 的参量不算位置。

---

## §Ⅳ 双出口

| 出口 | 产物 | 谁用 | 有生成物吗 |
|---|---|---|---|
| Rust | 无 —— `include_str!` 直读 `glyphs/*.svg`，`kanesumi-canvas` 用 resvg 光栅 | Kanesumi | **没有**（少一层过期风险） |
| Kotlin | `kotlin/…/MetroGlyphs.kt`（`ImageVector`，32×32 viewport） | sec-a，Gradle `srcDir` 直编 | 有，入库 |

指令：

```bash
python3 tools/check.py        # 唯一判据：名单/规格/生成物同步，全绿才算数
python3 tools/gen_kotlin.py   # 改完 SVG 必须跑
python3 tools/sheet.py        # 出 out/sheet.html，人眼看形状
```

`check.py` 对四类问题都咬得住（已实测）：描边宽不对、出现 `opacity`、名单与文件不一致、
生成物与真源不同步。

---

## §Ⅴ 加一枚图要动的地方

1. 加 `glyphs/<name>.svg`（照 §Ⅲ）；
2. `GLYPHS.txt` 加一行（顺序 = 拼版顺序）；
3. `python3 tools/gen_kotlin.py`；
4. 到 Kanesumi 加 `GlyphName` 变体与 `include_str!`（那边的测试**双向校验**文件名集合与枚举，
   漏一边就红）。

---

## §Ⅵ 验收判据

1. `python3 tools/check.py` 全绿（388+ 项检查）；
2. `kotlin/MetroGlyphs.kt` 与真源同步（check 的一部分，不是人肉核对）；
3. Kanesumi 侧：`cargo test -p kanesumi-canvas --lib` 里 16 枚逐枚「落格 / 染色 / 缓存」全绿，
   且「枚举 ↔ 文件」双向相等的测试绿；
4. `out/sheet.html` 人眼过一遍：不糊、不歪、不越格。

---

## §Ⅶ 不做的事

- 不搬 `ether-theme` 的 191 枚（那是 Ether 的系统图标库，含 OS 概念）；
- 不引第三方图标集（Material / Segoe MDL2 / Font Awesome）—— 那正是这次要摆脱的；
- 不手改 `kotlin/` 下的生成物；
- 不把语义图标塞进来，哪怕「顺手」；
- 不加第二种母版尺寸：32 一个就够，缩放由消费者做。

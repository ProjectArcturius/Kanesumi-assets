// 由 tools/gen_kotlin.py 从 glyphs/*.svg 生成，勿手改。
// 真源：ProjectArcturius/Kanesumi-assets。改图形请改 SVG，再跑 `python3 tools/gen_kotlin.py`。
package io.github.takahashirinta.kanesumi.core.glyphs

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.addPathNodes
import androidx.compose.ui.unit.dp

/**
 * Kanesumi 控件底纹图形（16 枚）。
 *
 * 全部 32×32 母版、单色。调用方经 `MetroIcon` 的 tint 染色，故这里一律黑色；
 * 形状是唯一真源，颜色不承载语义。
 *
 * 每枚 `by lazy`：首次取用时才建 vector，未用到的图不占内存。
 */
object MetroGlyphs {
    private const val VIEWPORT = 32f

    private fun icon(name: String, block: ImageVector.Builder.() -> Unit): ImageVector =
        ImageVector.Builder(
            name = name,
            defaultWidth = VIEWPORT.dp,
            defaultHeight = VIEWPORT.dp,
            viewportWidth = VIEWPORT,
            viewportHeight = VIEWPORT,
        ).apply(block).build()

    /** chevron-down —— 下向三角，用于 ComboBox / DropdownMenu / Selector 的展开指示。 */
    val ChevronDown: ImageVector by lazy {
        icon("chevron-down") {
            addPath(
                name = "chevron-down-0",
                pathData = addPathNodes("M8 12 L24 12 L16 22 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** chevron-up —— 上向三角，用于 Expander 展开态与 PipsPager 翻页。 */
    val ChevronUp: ImageVector by lazy {
        icon("chevron-up") {
            addPath(
                name = "chevron-up-0",
                pathData = addPathNodes("M8 20 L24 20 L16 10 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** chevron-left —— 左向三角，用于分页上一页、日历上月与标题栏返回。 */
    val ChevronLeft: ImageVector by lazy {
        icon("chevron-left") {
            addPath(
                name = "chevron-left-0",
                pathData = addPathNodes("M20 8 L20 24 L10 16 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** chevron-right —— 右向三角，用于导航子项、面包屑与树节点的展开指示。 */
    val ChevronRight: ImageVector by lazy {
        icon("chevron-right") {
            addPath(
                name = "chevron-right-0",
                pathData = addPathNodes("M12 8 L12 24 L22 16 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** check —— 勾选标记，用于菜单勾选列、复选框与 InfoBar 成功态。 */
    val Check: ImageVector by lazy {
        icon("check") {
            addPath(
                name = "check-0",
                pathData = addPathNodes("M7 17 L13 23 L25 9"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** minus —— 减去标记，用于复选框的不确定态。 */
    val Minus: ImageVector by lazy {
        icon("minus") {
            addPath(
                name = "minus-0",
                pathData = addPathNodes("M8 16 L24 16"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** close —— 关闭叉，用于 InfoBar 关闭、输入框清空、通知卡关闭与页签关闭。 */
    val Close: ImageVector by lazy {
        icon("close") {
            addPath(
                name = "close-0",
                pathData = addPathNodes("M9 9 L23 23"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "close-1",
                pathData = addPathNodes("M23 9 L9 23"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** hamburger —— 三条线，用于 NavigationView 的面板开合键。 */
    val Hamburger: ImageVector by lazy {
        icon("hamburger") {
            addPath(
                name = "hamburger-0",
                pathData = addPathNodes("M8 10 L24 10"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "hamburger-1",
                pathData = addPathNodes("M8 16 L24 16"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "hamburger-2",
                pathData = addPathNodes("M8 22 L24 22"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** more-horizontal —— 横向三点，用于 CommandBar / MenuFlyout 的溢出。 */
    val MoreHorizontal: ImageVector by lazy {
        icon("more-horizontal") {
            addPath(
                name = "more-horizontal-0",
                pathData = addPathNodes("M8 16 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 Z"),
                fill = SolidColor(Color.Black),
            )
            addPath(
                name = "more-horizontal-1",
                pathData = addPathNodes("M14 16 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 Z"),
                fill = SolidColor(Color.Black),
            )
            addPath(
                name = "more-horizontal-2",
                pathData = addPathNodes("M20 16 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** more-vertical —— 纵向三点，用于列表行尾随与紧凑态命令。 */
    val MoreVertical: ImageVector by lazy {
        icon("more-vertical") {
            addPath(
                name = "more-vertical-0",
                pathData = addPathNodes("M14 10 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 Z"),
                fill = SolidColor(Color.Black),
            )
            addPath(
                name = "more-vertical-1",
                pathData = addPathNodes("M14 16 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 Z"),
                fill = SolidColor(Color.Black),
            )
            addPath(
                name = "more-vertical-2",
                pathData = addPathNodes("M14 22 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** search —— 放大镜，用于 AutoSuggestBox 的查询键与搜索变体输入框。 */
    val Search: ImageVector by lazy {
        icon("search") {
            addPath(
                name = "search-0",
                pathData = addPathNodes("M6 14 a8 8 0 1 0 16 0 a8 8 0 1 0 -16 0"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "search-1",
                pathData = addPathNodes("M20 20 L26 26"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** add —— 加号，用于 CommandBar 与页签的新增。 */
    val Add: ImageVector by lazy {
        icon("add") {
            addPath(
                name = "add-0",
                pathData = addPathNodes("M16 8 L16 24"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "add-1",
                pathData = addPathNodes("M8 16 L24 16"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** star —— 星形，用于 RatingControl（空星用 alpha、半星用裁剪复用同一枚）。 */
    val Star: ImageVector by lazy {
        icon("star") {
            addPath(
                name = "star-0",
                pathData = addPathNodes("M16 5 L19.06 12.79 L27.41 13.29 L20.95 18.61 L23.05 26.71 L16 22.2 L8.95 26.71 L11.05 18.61 L4.59 13.29 L12.94 12.79 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** info —— 信息圆，用于 InfoBar 的提示态与 OSD 文本档。 */
    val Info: ImageVector by lazy {
        icon("info") {
            addPath(
                name = "info-0",
                pathData = addPathNodes("M5 16 a11 11 0 1 0 22 0 a11 11 0 1 0 -22 0"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "info-1",
                pathData = addPathNodes("M14.4 10.6 a1.6 1.6 0 1 0 3.2 0 a1.6 1.6 0 1 0 -3.2 0 Z"),
                fill = SolidColor(Color.Black),
            )
            addPath(
                name = "info-2",
                pathData = addPathNodes("M16 14.6 L16 21.6"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

    /** warning —— 警告三角，用于 InfoBar 的警告态。 */
    val Warning: ImageVector by lazy {
        icon("warning") {
            addPath(
                name = "warning-0",
                pathData = addPathNodes("M16 5 L28 26 L4 26 Z"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
                strokeLineJoin = StrokeJoin.Round,
            )
            addPath(
                name = "warning-1",
                pathData = addPathNodes("M16 12 L16 19"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "warning-2",
                pathData = addPathNodes("M14.4 22.5 a1.6 1.6 0 1 0 3.2 0 a1.6 1.6 0 1 0 -3.2 0 Z"),
                fill = SolidColor(Color.Black),
            )
        }
    }

    /** error —— 圆形叉，用于 InfoBar 的错误态（与裸叉 close 区分语义）。 */
    val Error: ImageVector by lazy {
        icon("error") {
            addPath(
                name = "error-0",
                pathData = addPathNodes("M5 16 a11 11 0 1 0 22 0 a11 11 0 1 0 -22 0"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "error-1",
                pathData = addPathNodes("M12 12 L20 20"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
            addPath(
                name = "error-2",
                pathData = addPathNodes("M20 12 L12 20"),
                stroke = SolidColor(Color.Black),
                strokeLineWidth = 2f,
            )
        }
    }

}

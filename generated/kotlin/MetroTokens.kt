// 由 tools/gen_kotlin_tokens.py 从 tokens/*.json 生成，勿手改。
// 真源：ProjectArcturius/Kanesumi-assets。改值请改 tokens/，再跑生成器。
package io.github.takahashirinta.kanesumi.tokens

object MetroTokens {
    const val VERSION = 1

    // motion：毫秒
    const val DURATION_STANDARD_MS = 250
    const val DURATION_SHEET_APPEAR_MS = 300
    const val DURATION_SHEET_DISMISS_MS = 260
    const val DURATION_QUICK_SWITCH_MS = 167
    const val DURATION_COVER_FADE_MS = 400
    const val DURATION_COLOR_TRANSITION_MS = 300
    const val DURATION_TOGGLE_FLIP_MS = 150
    const val DURATION_INDETERMINATE_MS = 2000
    const val DURATION_OVERLAY_OPEN_MS = 383
    const val DURATION_OVERLAY_CLOSE_MS = 216
    const val DURATION_DIALOG_ENTER_MS = 500
    const val DURATION_DIALOG_FADE_IN_MS = 167
    const val DURATION_DIALOG_FADE_OUT_MS = 83
    const val DURATION_EXPANDER_EXPAND_MS = 333
    const val DURATION_EXPANDER_COLLAPSE_MS = 167
    const val DURATION_EXPANDER_CHEVRON_MS = 100

    // easing：cubic-bezier(x1, y1, x2, y2)
    val CURVE_UWP_OPEN = floatArrayOf(0.1f, 0.9f, 0.2f, 1f)
    val CURVE_UWP_CLOSE = floatArrayOf(0.7f, 0f, 1f, 0.5f)
    val CURVE_EASE_OUT_CUBIC = floatArrayOf(0.33f, 1f, 0.68f, 1f)
    val CURVE_METRO_DEFAULT = floatArrayOf(0.333333f, 0.666667f, 0.666667f, 1f)
    val CURVE_METRO_CUBIC = floatArrayOf(0.333333f, 1f, 0.666667f, 1f)
    val CURVE_STANDARD = floatArrayOf(0.2f, 0f, 0f, 1f)
    val CURVE_LINEAR = floatArrayOf(0f, 0f, 1f, 1f)

    // color：ARGB
    const val COLOR_DARK_BACKGROUND = 0xFF000000L
    const val COLOR_DARK_SURFACE = 0xFF171717L
    const val COLOR_DARK_SURFACE_VARIANT = 0xFF333333L
    const val COLOR_DARK_DIVIDER = 0xFF333333L
    const val COLOR_DARK_ON_BACKGROUND = 0xFFFFFFFFL
    const val COLOR_DARK_ON_SURFACE = 0xFFFFFFFFL
    const val COLOR_DARK_ON_SURFACE_VARIANT = 0xFF9AA0A6L
    const val COLOR_DARK_CONTROL_FILL = 0xFF333333L
    const val COLOR_DARK_CONTROL_STROKE = 0xFF333333L
    const val COLOR_DARK_CONTROL_STROKE_STRONG = 0xFF9AA0A6L
    const val COLOR_DARK_PRESS_TINT = 0x22FFFFFFL
    const val COLOR_LIGHT_BACKGROUND = 0xFFFAFAFAL
    const val COLOR_LIGHT_SURFACE = 0xFFFFFFFFL
    const val COLOR_LIGHT_SURFACE_VARIANT = 0xFFF0F0F0L
    const val COLOR_LIGHT_DIVIDER = 0xFFD6D6D6L
    const val COLOR_LIGHT_ON_BACKGROUND = 0xFF1A1A1AL
    const val COLOR_LIGHT_ON_SURFACE = 0xFF1A1A1AL
    const val COLOR_LIGHT_ON_SURFACE_VARIANT = 0xFF5A5F66L
    const val COLOR_LIGHT_CONTROL_FILL = 0x33000000L
    const val COLOR_LIGHT_CONTROL_STROKE = 0x66000000L
    const val COLOR_LIGHT_CONTROL_STROKE_STRONG = 0xCC000000L
    const val COLOR_LIGHT_PRESS_TINT = 0x14000000L

    // typography：字号 / 行高 / 字重
    val TYPE_HEADER = intArrayOf(46, 56, 300)
    val TYPE_SUBHEADER = intArrayOf(34, 42, 300)
    val TYPE_TITLE = intArrayOf(22, 28, 300)
    val TYPE_HEADLINE_MEDIUM = intArrayOf(28, 36, 300)
    val TYPE_TITLE_LARGE = intArrayOf(22, 28, 300)
    val TYPE_TITLE_MEDIUM = intArrayOf(16, 24, 300)
    val TYPE_SUBTITLE = intArrayOf(20, 28, 400)
    val TYPE_BASE = intArrayOf(15, 22, 800)
    val TYPE_BODY = intArrayOf(15, 22, 400)
    val TYPE_CAPTION = intArrayOf(13, 18, 400)
    val TYPE_LABEL = intArrayOf(11, 14, 400)
    val TYPE_BODY_LARGE = intArrayOf(16, 24, 400)
    val TYPE_BODY_MEDIUM = intArrayOf(14, 20, 400)
    val TYPE_BODY_SMALL = intArrayOf(12, 16, 400)

    // layout：几何
    const val CORNER_RADIUS = 0
    const val SPACING_S4 = 4
    const val SPACING_S8 = 8
    const val SPACING_S12 = 12
    const val SPACING_S16 = 16
    const val SPACING_S24 = 24
    const val SPACING_S32 = 32
    const val ICON_12 = 12
    const val ICON_16 = 16
    const val ICON_20 = 20
    const val ICON_24 = 24
    const val ICON_32 = 32
    const val ICON_48 = 48
    const val LIST_ROW_MIN_HEIGHT = 40
    const val SIDEBAR_ROW_HEIGHT = 32
    const val SIDEBAR_SELECTION_BAR_WIDTH = 4
    const val FORM_COLUMN_WIDTH = 600
    const val FORM_RELATED_WIDTH = 240
    const val BUTTON_PADDING_TOP = 5
    const val BUTTON_PADDING_BOTTOM = 6
}

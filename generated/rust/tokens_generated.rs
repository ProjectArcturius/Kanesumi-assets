// 由 tools/gen_rust.py 从 tokens/*.json 生成，勿手改。
// 真源：ProjectArcturius/Kanesumi-assets。改值请改 tokens/，再跑 `python3 tools/gen_rust.py`。

pub const DURATION_STANDARD_MS: u32 = 250;
pub const DURATION_SHEET_APPEAR_MS: u32 = 300;
pub const DURATION_SHEET_DISMISS_MS: u32 = 260;
pub const DURATION_QUICK_SWITCH_MS: u32 = 167;
pub const DURATION_COVER_FADE_MS: u32 = 400;
pub const DURATION_COLOR_TRANSITION_MS: u32 = 300;
pub const DURATION_TOGGLE_FLIP_MS: u32 = 150;
pub const DURATION_INDETERMINATE_MS: u32 = 2000;
pub const DURATION_OVERLAY_OPEN_MS: u32 = 383;
pub const DURATION_OVERLAY_CLOSE_MS: u32 = 216;
pub const DURATION_DIALOG_ENTER_MS: u32 = 500;
pub const DURATION_DIALOG_FADE_IN_MS: u32 = 167;
pub const DURATION_DIALOG_FADE_OUT_MS: u32 = 83;
pub const DURATION_EXPANDER_EXPAND_MS: u32 = 333;
pub const DURATION_EXPANDER_COLLAPSE_MS: u32 = 167;
pub const DURATION_EXPANDER_CHEVRON_MS: u32 = 100;

pub const CURVE_UWP_OPEN: [f32; 4] = [0.1, 0.9, 0.2, 1.0];
pub const CURVE_UWP_CLOSE: [f32; 4] = [0.7, 0.0, 1.0, 0.5];
pub const CURVE_EASE_OUT_CUBIC: [f32; 4] = [0.33, 1.0, 0.68, 1.0];
pub const CURVE_METRO_DEFAULT: [f32; 4] = [0.333333, 0.666667, 0.666667, 1.0];
pub const CURVE_METRO_CUBIC: [f32; 4] = [0.333333, 1.0, 0.666667, 1.0];
pub const CURVE_STANDARD: [f32; 4] = [0.2, 0.0, 0.0, 1.0];
pub const CURVE_LINEAR: [f32; 4] = [0.0, 0.0, 1.0, 1.0];
